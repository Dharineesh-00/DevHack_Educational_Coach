import asyncio
import json
import sqlite3
import sys
from pathlib import Path

backend_dir = str(Path(__file__).resolve().parent.parent)
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

import orchestrator
from db.mock_repo import MockMetricsRepository
from db.sql_repo import SQLMetricsRepository
from problems.catalog import get_catalog_problem
from problems.definitions import get_problem
from services.test_runner import (
    ExecutionDetail,
    TestResults as ProblemTestResults,
    TestSummary as ProblemTestSummary,
)


class RecordingRepository(MockMetricsRepository):
    def __init__(self):
        super().__init__()
        self.mastery_updates = []

    async def update_user_mastery(self, user_id, concept, score):
        self.mastery_updates.append((user_id, concept, score))


def test_catalog_slug_selects_matching_evaluator_and_agent_context(monkeypatch):
    selected_problems = []
    prompts = []
    problem_id = "find-largest-element"
    code = "def largest_element(nums):\n    return max(nums)\n"

    async def fake_run_deterministic_tests(*, piston_client, problem, code, language):
        selected_problems.append(problem)
        total = len(problem.test_cases)
        return ProblemTestResults(
            problem_id=problem.problem_id,
            status="passed",
            reason="all_tests_passed",
            passed=total,
            total=total,
            failed=0,
            summary=ProblemTestSummary(passed=total, total=total, failed=0),
            execution=ExecutionDetail(
                success=True,
                stdout="",
                stderr="",
                exit_code=0,
            ),
        )

    async def fake_safe_generate(prompt, options=None, fallback="", usage_sink=None, system=""):
        prompts.append(prompt)
        if "Choose exactly ONE misconception category" in prompt:
            return json.dumps({"id": "loop_boundary_error", "confidence": 0.9})
        return "Review response."

    monkeypatch.setattr(orchestrator, "run_deterministic_tests", fake_run_deterministic_tests)
    monkeypatch.setattr(orchestrator, "_safe_generate", fake_safe_generate)
    monkeypatch.setattr(orchestrator, "format_test_evidence", lambda _: "all expected outputs matched")

    repo = RecordingRepository()
    result = asyncio.run(
        orchestrator.run(
            code=code,
            problem_id=problem_id,
            repo=repo,
            eval_mode="multi",
        )
    )

    selected = selected_problems[0]
    catalog_problem = get_catalog_problem(problem_id)
    assert selected is get_problem(problem_id)
    assert selected.problem_id == "largest_element"
    assert [case.expected for case in selected.test_cases] == [7, -1, 42, 1]
    assert catalog_problem is not None
    assert all("DSA topic: Arrays" in prompt for prompt in prompts)
    assert all(catalog_problem["description"] in prompt for prompt in prompts)
    assert any(code in prompt for prompt in prompts)
    assert any("Detected misconception: loop_boundary_error" in prompt for prompt in prompts)
    assert any("Problem-specific fallback hint" in prompt for prompt in prompts)
    assert repo._misconception_events[-1]["problem_id"] == problem_id
    assert repo.mastery_updates == [("anonymous", "Arrays", 100)]
    assert result.test_results.problem_id == selected.problem_id


def test_sql_repository_adds_problem_id_without_losing_existing_progress(tmp_path):
    database_path = tmp_path / "existing-metrics.db"
    connection = sqlite3.connect(database_path)
    connection.executescript(
        """
        CREATE TABLE mastery (
            user_id TEXT NOT NULL,
            concept TEXT NOT NULL,
            score INTEGER NOT NULL,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (user_id, concept)
        );
        CREATE TABLE misconception_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            misconception_id TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TEXT NOT NULL
        );
        INSERT INTO mastery VALUES ('learner', 'arrays', 80, 'existing-time');
        INSERT INTO misconception_events
            (id, user_id, misconception_id, confidence, created_at)
        VALUES (7, 'learner', 'loop_boundary_error', 0.75, 'existing-time');
        """
    )
    connection.commit()
    connection.close()

    repo = SQLMetricsRepository(database_path)
    first_problem_prior_count = asyncio.run(
        repo.record_misconception(
            "learner",
            "loop_boundary_error",
            0.9,
            problem_id="find-largest-element",
        )
    )
    second_same_problem_prior_count = asyncio.run(
        repo.record_misconception(
            "learner",
            "loop_boundary_error",
            0.9,
            problem_id="find-largest-element",
        )
    )
    other_problem_prior_count = asyncio.run(
        repo.record_misconception(
            "learner",
            "loop_boundary_error",
            0.9,
            problem_id="reverse-array",
        )
    )

    connection = sqlite3.connect(database_path)
    try:
        mastery = connection.execute(
            "SELECT user_id, concept, score FROM mastery"
        ).fetchall()
        events = connection.execute(
            "SELECT id, problem_id FROM misconception_events ORDER BY id"
        ).fetchall()
        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(misconception_events)")
        }
    finally:
        connection.close()

    assert mastery == [("learner", "arrays", 80)]
    assert events == [
        (7, None),
        (8, "find-largest-element"),
        (9, "find-largest-element"),
        (10, "reverse-array"),
    ]
    assert "problem_id" in columns
    assert first_problem_prior_count == 0
    assert second_same_problem_prior_count == 1
    assert other_problem_prior_count == 0
