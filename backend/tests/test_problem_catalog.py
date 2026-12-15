import ast
import sys
from collections import Counter
from pathlib import Path

from fastapi.testclient import TestClient

backend_dir = str(Path(__file__).resolve().parent.parent)
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from main import app
from problems.catalog import PROBLEM_CATALOG
from problems.definitions import get_problem


EXPECTED_TITLES = {
    "Find the Largest Element in an Array",
    "Find the Second Largest Element",
    "Reverse an Array",
    "Check Whether an Array Is Sorted",
    "Remove Duplicates from a Sorted Array",
    "Move All Zeros to the End",
    "Find the Missing Number",
    "Two Sum",
    "Check Whether a String Is a Palindrome",
    "Reverse Words in a String",
    "Find the First Non-Repeating Character",
    "Binary Search",
    "Implement Bubble Sort",
    "Valid Parentheses",
    "Implement a Queue Using an Array",
    "Maximum Subarray Sum",
    "Sort an Array of 0s, 1s and 2s",
    "Longest Substring Without Repeating Characters",
    "Subarray Sum Equals K",
    "Merge Overlapping Intervals",
    "Search in a Rotated Sorted Array",
    "Reverse a Linked List",
    "Detect a Cycle in a Linked List",
    "Implement a Stack Using Queues",
    "Next Greater Element",
    "Generate All Subsets",
    "Level Order Traversal of a Binary Tree",
    "Validate Binary Search Tree",
    "Number of Islands",
    "Climbing Stairs",
    "Median of Two Sorted Arrays",
    "Trapping Rain Water",
    "Merge K Sorted Linked Lists",
    "Largest Rectangle in Histogram",
    "Word Search II",
    "Word Ladder",
    "Dijkstra's Shortest Path",
    "Longest Increasing Subsequence",
    "Edit Distance",
    "N-Queens Problem",
}

CONCEPTS = {
    "Arrays",
    "Strings",
    "Linked Lists",
    "Stacks",
    "Queues",
    "Searching and Sorting",
    "Trees",
    "Recursion and Backtracking",
    "Hashing",
    "Dynamic Programming",
}


def test_catalog_has_exact_phase_two_bank_and_distribution():
    assert len(PROBLEM_CATALOG) == 40
    assert {problem["title"] for problem in PROBLEM_CATALOG} == EXPECTED_TITLES
    assert len({problem["id"] for problem in PROBLEM_CATALOG}) == 40
    assert len({problem["slug"] for problem in PROBLEM_CATALOG}) == 40
    assert Counter(problem["difficulty"] for problem in PROBLEM_CATALOG) == {
        "Easy": 15,
        "Medium": 15,
        "Hard": 10,
    }
    assert {problem["concept"] for problem in PROBLEM_CATALOG} == CONCEPTS
    for concept in CONCEPTS:
        for difficulty in ("Easy", "Medium", "Hard"):
            assert any(
                problem["concept"] == concept
                and problem["difficulty"] == difficulty
                for problem in PROBLEM_CATALOG
            ), f"No problems for {concept} · {difficulty}"

    for problem in PROBLEM_CATALOG:
        starter_tree = ast.parse(problem["starter_code"], filename=f"{problem['slug']}.py")
        evaluator_problem = get_problem(problem["slug"])
        assert evaluator_problem is not None, problem["slug"]
        assert evaluator_problem.title == problem["title"]
        starter_symbols = {
            node.name
            for node in starter_tree.body
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
        }
        assert evaluator_problem.entrypoint in starter_symbols, (
            f"{problem['slug']} starter does not define "
            f"evaluator entrypoint {evaluator_problem.entrypoint}"
        )


def test_reused_problem_ids_and_legacy_evaluation_definitions_are_preserved():
    problems_by_slug = {problem["slug"]: problem for problem in PROBLEM_CATALOG}
    retained_ids = {
        "valid-parentheses": 1,
        "two-sum": 34,
        "reverse-word-order": 11,
        "binary-search": 25,
        "merge-overlapping-intervals": 8,
        "longest-unique-substring": 12,
        "reverse-linked-list": 15,
        "power-set": 32,
        "binary-tree-level-order": 29,
        "climbing-stairs": 37,
        "largest-rectangle-histogram": 20,
        "edit-distance": 40,
        "n-queens-count": 33,
    }
    for slug, problem_id in retained_ids.items():
        assert problems_by_slug[slug]["id"] == problem_id

    for slug in ("valid-parentheses", "min-stack", "daily-temperatures", "evaluate-rpn"):
        assert get_problem(slug) is not None


def test_get_problems_returns_frontend_compatible_payload():
    with TestClient(app) as client:
        response = client.get("/problems")

    assert response.status_code == 200
    payload = response.json()
    assert set(payload) == {"problems"}
    assert len(payload["problems"]) == 40
    assert {problem["title"] for problem in payload["problems"]} == EXPECTED_TITLES
    assert Counter(problem["difficulty"] for problem in payload["problems"]) == {
        "Easy": 15,
        "Medium": 15,
        "Hard": 10,
    }

    for problem in payload["problems"]:
        assert {
            "id",
            "slug",
            "title",
            "category",
            "concept",
            "difficulty",
            "description",
            "constraints",
            "examples",
            "starter_code",
        } <= problem.keys()
        assert isinstance(problem["category"], str) and problem["category"]
        assert problem["examples"]
        assert all(
            isinstance(example.get("input"), str)
            and isinstance(example.get("output"), str)
            for example in problem["examples"]
        )
        assert "test_cases" not in problem
        assert "tests" not in problem
