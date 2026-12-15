"""
Problem and test case definitions for deterministic DSA code evaluation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TestCase:
    """Represents a single deterministic test case."""
    test_id: int
    args: list[Any]
    expected: Any


@dataclass(frozen=True)
class ProblemDefinition:
    """Represents a problem configuration for the test runner."""
    problem_id: str
    title: str
    entrypoint: str
    test_cases: list[TestCase]
    # "function": call entrypoint(*args).  "design": entrypoint is a class;
    # args = [operations, arguments] in LeetCode style and expected is the
    # list of return values (None for the constructor / void methods).
    kind: str = "function"
    # Problem-specific Socratic hint used when no LLM is reachable.
    offline_hint: str = "What must stay true after each step of your loop, and which edge case breaks it?"


# Test Cases
TEST_CASES: dict[str, list[dict[str, Any]]] = {
    # ── EASY 1-15 ────────────────────────────────────────────────────────────
    "largest_element": [
        {"test_id": 1, "args": [[3, 1, 7, 2, 5]], "expected": 7},
        {"test_id": 2, "args": [[-4, -1, -9]], "expected": -1},
        {"test_id": 3, "args": [[42]], "expected": 42},
        {"test_id": 4, "args": [[1, 1, 1]], "expected": 1},
    ],
    "second_largest_element": [
        {"test_id": 1, "args": [[3, 1, 7, 2, 5]], "expected": 5},
        {"test_id": 2, "args": [[10, 10, 9]], "expected": 9},
        {"test_id": 3, "args": [[1, 2]], "expected": 1},
        {"test_id": 4, "args": [[-5, -1, -3]], "expected": -3},
    ],
    "reverse_array": [
        {"test_id": 1, "args": [[1, 2, 3, 4, 5]], "expected": [5, 4, 3, 2, 1]},
        {"test_id": 2, "args": [[7]], "expected": [7]},
        {"test_id": 3, "args": [[]], "expected": []},
        {"test_id": 4, "args": [[1, 2]], "expected": [2, 1]},
    ],
    "check_sorted_array": [
        {"test_id": 1, "args": [[1, 2, 2, 4, 5]], "expected": True},
        {"test_id": 2, "args": [[3, 1, 2]], "expected": False},
        {"test_id": 3, "args": [[]], "expected": True},
        {"test_id": 4, "args": [[5]], "expected": True},
    ],
    "remove_duplicates_sorted": [
        {"test_id": 1, "args": [[1, 1, 2, 3, 3, 4]], "expected": [1, 2, 3, 4]},
        {"test_id": 2, "args": [[5, 5, 5]], "expected": [5]},
        {"test_id": 3, "args": [[1, 2, 3]], "expected": [1, 2, 3]},
        {"test_id": 4, "args": [[]], "expected": []},
    ],
    "move_zeros_end": [
        {"test_id": 1, "args": [[0, 1, 0, 3, 12]], "expected": [1, 3, 12, 0, 0]},
        {"test_id": 2, "args": [[0, 0, 1]], "expected": [1, 0, 0]},
        {"test_id": 3, "args": [[1, 2, 3]], "expected": [1, 2, 3]},
        {"test_id": 4, "args": [[0, 0, 0]], "expected": [0, 0, 0]},
    ],
    "missing_number": [
        {"test_id": 1, "args": [[3, 0, 1]], "expected": 2},
        {"test_id": 2, "args": [[0, 1]], "expected": 2},
        {"test_id": 3, "args": [[0]], "expected": 1},
        {"test_id": 4, "args": [[1, 0, 3, 4]], "expected": 2},
    ],
    "palindrome_string": [
        {"test_id": 1, "args": ["A man a plan a canal Panama"], "expected": True},
        {"test_id": 2, "args": ["race a car"], "expected": False},
        {"test_id": 3, "args": [""], "expected": True},
        {"test_id": 4, "args": ["Was it a car or a cat I saw"], "expected": True},
    ],
    "reverse_words_string": [
        {"test_id": 1, "args": ["  the sky is blue  "], "expected": "blue is sky the"},
        {"test_id": 2, "args": ["hello world"], "expected": "world hello"},
        {"test_id": 3, "args": ["a good   example"], "expected": "example good a"},
        {"test_id": 4, "args": ["  Bob    Loves  Alice   "], "expected": "Alice Loves Bob"},
    ],
    "first_non_repeating_char": [
        {"test_id": 1, "args": ["leetcode"], "expected": "l"},
        {"test_id": 2, "args": ["aabb"], "expected": ""},
        {"test_id": 3, "args": ["loveleetcode"], "expected": "v"},
        {"test_id": 4, "args": ["aabbcc"], "expected": ""},
    ],
    "bubble_sort": [
        {"test_id": 1, "args": [[5, 3, 8, 1, 2]], "expected": [1, 2, 3, 5, 8]},
        {"test_id": 2, "args": [[1]], "expected": [1]},
        {"test_id": 3, "args": [[]], "expected": []},
        {"test_id": 4, "args": [[3, 1, 2]], "expected": [1, 2, 3]},
    ],
    "queue_using_array": [
        {
            "test_id": 1,
            "args": [
                ["ArrayQueue", "enqueue", "enqueue", "front", "dequeue", "front"],
                [[], [1], [2], [], [], []],
            ],
            "expected": [None, None, None, 1, 1, 2],
        },
        {
            "test_id": 2,
            "args": [
                ["ArrayQueue", "enqueue", "dequeue"],
                [[], [5], []],
            ],
            "expected": [None, None, 5],
        },
        {
            "test_id": 3,
            "args": [
                ["ArrayQueue", "enqueue", "enqueue", "enqueue", "dequeue", "dequeue"],
                [[], [10], [20], [30], [], []],
            ],
            "expected": [None, None, None, None, 10, 20],
        },
    ],
    "valid_parentheses": [
        {
            "test_id": 1,
            "args": ["()"],
            "expected": True,
        },
        {
            "test_id": 2,
            "args": ["()[]{}"],
            "expected": True,
        },
        {
            "test_id": 3,
            "args": ["(]"],
            "expected": False,
        },
        {
            "test_id": 4,
            "args": ["([)]"],
            "expected": False,
        },
        {
            "test_id": 5,
            "args": [""],
            "expected": True,
        },
        {
            "test_id": 6,
            "args": ["]"],
            "expected": False,
        },
    ],
    "daily_temperatures": [
        {"test_id": 1, "args": [[73, 74, 75, 71, 69, 72, 76, 73]], "expected": [1, 1, 4, 2, 1, 1, 0, 0]},
        {"test_id": 2, "args": [[30, 40, 50, 60]], "expected": [1, 1, 1, 0]},
        {"test_id": 3, "args": [[30, 60, 90]], "expected": [1, 1, 0]},
        {"test_id": 4, "args": [[90, 80, 70]], "expected": [0, 0, 0]},
        {"test_id": 5, "args": [[50]], "expected": [0]},
        {"test_id": 6, "args": [[70, 70, 71]], "expected": [2, 1, 0]},
    ],
    "evaluate_rpn": [
        {"test_id": 1, "args": [["2", "1", "+", "3", "*"]], "expected": 9},
        {"test_id": 2, "args": [["4", "13", "5", "/", "+"]], "expected": 6},
        {
            "test_id": 3,
            "args": [["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]],
            "expected": 22,
        },
        {"test_id": 4, "args": [["3", "4", "-"]], "expected": -1},
        {"test_id": 5, "args": [["-7", "2", "/"]], "expected": -3},
        {"test_id": 6, "args": [["42"]], "expected": 42},
    ],
    "min_stack": [
        {
            "test_id": 1,
            "args": [
                ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
                [[], [-2], [0], [-3], [], [], [], []],
            ],
            "expected": [None, None, None, None, -3, None, 0, -2],
        },
        {
            "test_id": 2,
            "args": [
                ["MinStack", "push", "push", "push", "getMin", "pop", "getMin"],
                [[], [2], [0], [0], [], [], []],
            ],
            "expected": [None, None, None, None, 0, None, 0],
        },
        {
            "test_id": 3,
            "args": [
                ["MinStack", "push", "push", "getMin", "pop", "getMin", "top"],
                [[], [5], [7], [], [], [], []],
            ],
            "expected": [None, None, None, 5, None, 5, 5],
        },
        {
            "test_id": 4,
            "args": [
                ["MinStack", "push", "push", "push", "pop", "pop", "getMin"],
                [[], [3], [1], [2], [], [], []],
            ],
            "expected": [None, None, None, None, None, None, 3],
        },
    ],
    "two_sum": [
        {"test_id": 1, "args": [[2, 7, 11, 15], 9], "expected": [0, 1]},
        {"test_id": 2, "args": [[3, 2, 4], 6], "expected": [1, 2]},
        {"test_id": 3, "args": [[3, 3], 6], "expected": [0, 1]},
        {"test_id": 4, "args": [[-1, -2, -3, -4, -5], -8], "expected": [2, 4]},
    ],
    "binary_search": [
        {"test_id": 1, "args": [[-1, 0, 3, 5, 9, 12], 9], "expected": 4},
        {"test_id": 2, "args": [[-1, 0, 3, 5, 9, 12], 2], "expected": -1},
        {"test_id": 3, "args": [[1], 1], "expected": 0},
        {"test_id": 4, "args": [[1, 3, 5, 7, 9], 7], "expected": 3},
        {"test_id": 5, "args": [[], 5], "expected": -1},
    ],
    "maximum_subarray": [
        {"test_id": 1, "args": [[-2, 1, -3, 4, -1, 2, 1, -5, 4]], "expected": 6},
        {"test_id": 2, "args": [[1]], "expected": 1},
        {"test_id": 3, "args": [[-1, -2, -3]], "expected": -1},
        {"test_id": 4, "args": [[5, 4, -1, 7, 8]], "expected": 23},
    ],
    "climbing_stairs": [
        {"test_id": 1, "args": [1], "expected": 1},
        {"test_id": 2, "args": [2], "expected": 2},
        {"test_id": 3, "args": [3], "expected": 3},
        {"test_id": 4, "args": [5], "expected": 8},
        {"test_id": 5, "args": [10], "expected": 89},
    ],
    "edit_distance": [
        {"test_id": 1, "args": ["horse", "ros"], "expected": 3},
        {"test_id": 2, "args": ["intention", "execution"], "expected": 5},
        {"test_id": 3, "args": ["", "abc"], "expected": 3},
        {"test_id": 4, "args": ["abc", "abc"], "expected": 0},
    ],
    # ── MEDIUM 16-30 ────────────────────────────────────────────────────────
    "sort_012": [
        {"test_id": 1, "args": [[2, 0, 2, 1, 1, 0]], "expected": [0, 0, 1, 1, 2, 2]},
        {"test_id": 2, "args": [[2, 0, 1]], "expected": [0, 1, 2]},
        {"test_id": 3, "args": [[0]], "expected": [0]},
        {"test_id": 4, "args": [[1, 2, 0, 1, 2]], "expected": [0, 1, 1, 2, 2]},
    ],
    "longest_substring_no_repeat": [
        {"test_id": 1, "args": ["abcabcbb"], "expected": 3},
        {"test_id": 2, "args": ["bbbbb"], "expected": 1},
        {"test_id": 3, "args": ["pwwkew"], "expected": 3},
        {"test_id": 4, "args": [""], "expected": 0},
    ],
    "subarray_sum_equals_k": [
        {"test_id": 1, "args": [[1, 1, 1], 2], "expected": 2},
        {"test_id": 2, "args": [[1, 2, 3], 3], "expected": 2},
        {"test_id": 3, "args": [[1], 1], "expected": 1},
        {"test_id": 4, "args": [[-1, -1, 1], 0], "expected": 1},
    ],
    "merge_overlapping_intervals": [
        {"test_id": 1, "args": [[[1, 3], [2, 6], [8, 10], [15, 18]]], "expected": [[1, 6], [8, 10], [15, 18]]},
        {"test_id": 2, "args": [[[1, 4], [4, 5]]], "expected": [[1, 5]]},
        {"test_id": 3, "args": [[[1, 4]]], "expected": [[1, 4]]},
        {"test_id": 4, "args": [[[1, 4], [2, 3]]], "expected": [[1, 4]]},
    ],
    "search_rotated_sorted_array": [
        {"test_id": 1, "args": [[4, 5, 6, 7, 0, 1, 2], 0], "expected": 4},
        {"test_id": 2, "args": [[4, 5, 6, 7, 0, 1, 2], 3], "expected": -1},
        {"test_id": 3, "args": [[1], 0], "expected": -1},
        {"test_id": 4, "args": [[3, 1], 1], "expected": 1},
    ],
    "reverse_linked_list": [
        {"test_id": 1, "args": [[1, 2, 3, 4, 5]], "expected": [5, 4, 3, 2, 1]},
        {"test_id": 2, "args": [[1, 2]], "expected": [2, 1]},
        {"test_id": 3, "args": [[1]], "expected": [1]},
        {"test_id": 4, "args": [[]], "expected": []},
    ],
    "detect_cycle_linked_list": [
        {"test_id": 1, "args": [[3, 2, 0, -4], 1], "expected": True},
        {"test_id": 2, "args": [[1, 2], -1], "expected": False},
        {"test_id": 3, "args": [[1], -1], "expected": False},
        {"test_id": 4, "args": [[1, 2, 3], 0], "expected": True},
    ],
    "stack_using_queues": [
        {
            "test_id": 1,
            "args": [
                ["StackWithQueues", "push", "push", "top", "pop", "empty"],
                [[], [1], [2], [], [], []],
            ],
            "expected": [None, None, None, 2, 2, False],
        },
        {
            "test_id": 2,
            "args": [
                ["StackWithQueues", "push", "pop", "empty"],
                [[], [1], [], []],
            ],
            "expected": [None, None, 1, True],
        },
        {
            "test_id": 3,
            "args": [
                ["StackWithQueues", "push", "push", "push", "pop", "top"],
                [[], [1], [2], [3], [], []],
            ],
            "expected": [None, None, None, None, 3, 2],
        },
    ],
    "next_greater_element": [
        {"test_id": 1, "args": [[4, 5, 2, 10]], "expected": [5, 10, 10, -1]},
        {"test_id": 2, "args": [[3, 2, 1]], "expected": [-1, -1, -1]},
        {"test_id": 3, "args": [[1, 3, 2, 4]], "expected": [3, 4, 4, -1]},
        {"test_id": 4, "args": [[5]], "expected": [-1]},
    ],
    "generate_all_subsets": [
        {"test_id": 1, "args": [[1, 2, 3]], "expected": [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]},
        {"test_id": 2, "args": [[0]], "expected": [[], [0]]},
        {"test_id": 3, "args": [[]], "expected": [[]]},
    ],
    "number_of_islands": [
        {"test_id": 1, "args": [[["1", "1", "0"], ["0", "1", "0"], ["0", "0", "1"]]], "expected": 2},
        {"test_id": 2, "args": [[["1", "1", "1"], ["1", "1", "1"]]], "expected": 1},
        {"test_id": 3, "args": [[["0", "0"], ["0", "0"]]], "expected": 0},
        {"test_id": 4, "args": [[["1", "0", "1"], ["0", "1", "0"], ["1", "0", "1"]]], "expected": 5},
    ],
    # ── HARD 31-40 ─────────────────────────────────────────────────────────
    "median_two_sorted_arrays": [
        {"test_id": 1, "args": [[1, 3], [2]], "expected": 2.0},
        {"test_id": 2, "args": [[1, 2], [3, 4]], "expected": 2.5},
        {"test_id": 3, "args": [[0, 0], [0, 0]], "expected": 0.0},
        {"test_id": 4, "args": [[], [1]], "expected": 1.0},
    ],
    "trapping_rain_water": [
        {"test_id": 1, "args": [[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], "expected": 6},
        {"test_id": 2, "args": [[4, 2, 0, 3, 2, 5]], "expected": 9},
        {"test_id": 3, "args": [[1, 0, 1]], "expected": 1},
        {"test_id": 4, "args": [[3, 0, 2, 0, 4]], "expected": 7},
    ],
    "merge_k_sorted_lists": [
        {"test_id": 1, "args": [[[1, 4, 5], [1, 3, 4], [2, 6]]], "expected": [1, 1, 2, 3, 4, 4, 5, 6]},
        {"test_id": 2, "args": [[[]]], "expected": []},
        {"test_id": 3, "args": [[[]]], "expected": []},
        {"test_id": 4, "args": [[[1], [0]]], "expected": [0, 1]},
    ],
    "largest_rectangle_histogram": [
        {"test_id": 1, "args": [[2, 1, 5, 6, 2, 3]], "expected": 10},
        {"test_id": 2, "args": [[2, 4]], "expected": 4},
        {"test_id": 3, "args": [[1]], "expected": 1},
        {"test_id": 4, "args": [[6, 2, 5, 4, 5, 1, 6]], "expected": 12},
    ],
    "longest_increasing_subsequence": [
        {"test_id": 1, "args": [[10, 9, 2, 5, 3, 7, 101, 18]], "expected": 4},
        {"test_id": 2, "args": [[0, 1, 0, 3, 2, 3]], "expected": 4},
        {"test_id": 3, "args": [[7, 7, 7, 7]], "expected": 1},
        {"test_id": 4, "args": [[1, 3, 6, 7, 9, 4, 10, 5, 6]], "expected": 6},
    ],
    "maximum_subarray_sum": [
        {"test_id": 1, "args": [[-2, 1, -3, 4, -1, 2, 1, -5, 4]], "expected": 6},
        {"test_id": 2, "args": [[1]], "expected": 1},
        {"test_id": 3, "args": [[-1, -2, -3]], "expected": -1},
        {"test_id": 4, "args": [[5, 4, -1, 7, 8]], "expected": 23},
        {"test_id": 5, "args": [[-2, -1]], "expected": -1},
        {"test_id": 6, "args": [[0, 0, 0]], "expected": 0},
    ],
    "level_order_traversal": [
        {"test_id": 1, "args": [[3, 9, 20, None, None, 15, 7]], "expected": [[3], [9, 20], [15, 7]]},
        {"test_id": 2, "args": [[1]], "expected": [[1]]},
        {"test_id": 3, "args": [[]], "expected": []},
        {"test_id": 4, "args": [[1, 2, 3, 4, 5]], "expected": [[1], [2, 3], [4, 5]]},
        {"test_id": 5, "args": [[1, None, 2, None, None, None, 3]], "expected": [[1], [2], [3]]},
    ],
    "validate_bst": [
        {"test_id": 1, "args": [[2, 1, 3]], "expected": True},
        {"test_id": 2, "args": [[5, 1, 4, None, None, 3, 6]], "expected": False},
        {"test_id": 3, "args": [[]], "expected": True},
        {"test_id": 4, "args": [[1]], "expected": True},
        {"test_id": 5, "args": [[10, 5, 15, None, None, 6, 20]], "expected": False},
        {"test_id": 6, "args": [[5, 4, 6, None, None, 3, 7]], "expected": False},
    ],
    "word_search_ii": [
        {
            "test_id": 1,
            "args": [
                [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]],
                ["oath","pea","eat","rain"],
            ],
            "expected": ["eat", "oath"],
        },
        {
            "test_id": 2,
            "args": [[["a","b"],["c","d"]], ["abdc"]],
            "expected": ["abdc"],
        },
        {
            "test_id": 3,
            "args": [[["a"]], ["a"]],
            "expected": ["a"],
        },
        {
            "test_id": 4,
            "args": [[["a","b"],["c","d"]], ["abcd", "dcba"]],
            "expected": [],
        },
    ],
    "word_ladder": [
        {"test_id": 1, "args": ["hit", "cog", ["hot","dot","dog","lot","log","cog"]], "expected": 5},
        {"test_id": 2, "args": ["hit", "cog", ["hot","dot","dog","lot","log"]], "expected": 0},
        {"test_id": 3, "args": ["a", "c", ["a","b","c"]], "expected": 2},
        {"test_id": 4, "args": ["hot", "dog", ["hot","dog"]], "expected": 0},
    ],
    "dijkstra_shortest_path": [
        {"test_id": 1, "args": [{0: [[1, 4], [2, 1]], 1: [[3, 1]], 2: [[1, 2], [3, 5]], 3: [], 4: []}, 0], "expected": [0, 3, 1, 4, None]},
        {"test_id": 2, "args": [{0: [[1, 7]], 1: []}, 0], "expected": [0, 7]},
        {"test_id": 3, "args": [{0: [[1, 1]], 1: [[2, 2]], 2: []}, 0], "expected": [0, 1, 3]},
        {"test_id": 4, "args": [{0: [[1, 1], [2, 4]], 1: [[2, 2]], 2: [[3, 1]], 3: []}, 0], "expected": [0, 1, 3, 4]},
    ],
    "n_queens": [
        {"test_id": 1, "args": [1], "expected": 1},
        {"test_id": 2, "args": [4], "expected": 2},
        {"test_id": 3, "args": [2], "expected": 0},
        {"test_id": 4, "args": [3], "expected": 0},
    ],
}


def _cases(key: str) -> list[TestCase]:
    return [
        TestCase(test_id=tc["test_id"], args=tc["args"], expected=tc["expected"])
        for tc in TEST_CASES[key]
    ]


PROBLEMS: dict[str, ProblemDefinition] = {
    "valid_parentheses": ProblemDefinition(
        problem_id="valid_parentheses",
        title="Valid Parentheses",
        entrypoint="is_valid",
        test_cases=_cases("valid_parentheses"),
        offline_hint=(
            "When you meet a closing bracket, what must be true about the most recent "
            "unmatched opening bracket, and what should happen if there is none?"
        ),
    ),
    "min_stack": ProblemDefinition(
        problem_id="min_stack",
        title="Min Stack",
        entrypoint="MinStack",
        test_cases=_cases("min_stack"),
        kind="design",
        offline_hint=(
            "After you pop the current minimum, how would your stack know what the "
            "previous minimum was without scanning every element?"
        ),
    ),
    "daily_temperatures": ProblemDefinition(
        problem_id="daily_temperatures",
        title="Daily Temperatures",
        entrypoint="daily_temperatures",
        test_cases=_cases("daily_temperatures"),
        offline_hint=(
            "Which earlier days are still waiting for a warmer day, and in what order "
            "can a new temperature resolve them?"
        ),
    ),
    "evaluate_rpn": ProblemDefinition(
        problem_id="evaluate_rpn",
        title="Evaluate Reverse Polish Notation",
        entrypoint="eval_rpn",
        test_cases=_cases("evaluate_rpn"),
        offline_hint=(
            "When you pop two operands for '-' or '/', which one came first in the "
            "expression, and which way should division round for negative numbers?"
        ),
    ),
    "two_sum": ProblemDefinition(
        problem_id="two_sum",
        title="Two Sum",
        entrypoint="two_sum",
        test_cases=_cases("two_sum"),
        offline_hint=(
            "For each element, what value would it need to pair with to reach the target? "
            "How can you check in O(1) whether that value has already been seen?"
        ),
    ),
    "binary_search": ProblemDefinition(
        problem_id="binary_search",
        title="Binary Search",
        entrypoint="binary_search",
        test_cases=_cases("binary_search"),
        offline_hint=(
            "After comparing the midpoint to the target, which half of the array "
            "can you safely discard, and how do you update your pointers?"
        ),
    ),
    "maximum_subarray": ProblemDefinition(
        problem_id="maximum_subarray",
        title="Maximum Subarray Sum",
        entrypoint="max_subarray_sum",
        test_cases=_cases("maximum_subarray"),
        offline_hint=(
            "At each position, is it better to extend the existing subarray or start fresh? "
            "What condition tells you to start over?"
        ),
    ),
    "climbing_stairs": ProblemDefinition(
        problem_id="climbing_stairs",
        title="Climbing Stairs",
        entrypoint="climb_stairs",
        test_cases=_cases("climbing_stairs"),
        offline_hint=(
            "How many ways can you reach step n if you know the ways to reach step n-1 "
            "and step n-2? What are the base cases?"
        ),
    ),
    "edit_distance": ProblemDefinition(
        problem_id="edit_distance",
        title="Edit Distance",
        entrypoint="edit_distance",
        test_cases=_cases("edit_distance"),
        offline_hint=(
            "When the last characters match, no operation is needed. When they differ, "
            "which of insert, delete, or replace gives the minimum cost for the remaining subproblem?"
        ),
    ),
    # ── EASY 1-15 ────────────────────────────────────────────────────────────
    "largest_element": ProblemDefinition(
        problem_id="largest_element",
        title="Find the Largest Element in an Array",
        entrypoint="largest_element",
        test_cases=_cases("largest_element"),
        offline_hint="What single value do you need to remember as you scan the array from left to right?",
    ),
    "second_largest_element": ProblemDefinition(
        problem_id="second_largest_element",
        title="Find the Second Largest Element",
        entrypoint="second_largest",
        test_cases=_cases("second_largest_element"),
        offline_hint="If you track both the largest and second-largest, when exactly should the second-largest be updated?",
    ),
    "reverse_array": ProblemDefinition(
        problem_id="reverse_array",
        title="Reverse an Array",
        entrypoint="reverse_array",
        test_cases=_cases("reverse_array"),
        offline_hint="If you place two pointers at opposite ends and move them inward, what swap happens at each step?",
    ),
    "check_sorted_array": ProblemDefinition(
        problem_id="check_sorted_array",
        title="Check Whether an Array Is Sorted",
        entrypoint="is_sorted",
        test_cases=_cases("check_sorted_array"),
        offline_hint="What relationship must hold between every adjacent pair, and what should you return the moment it is violated?",
    ),
    "remove_duplicates_sorted": ProblemDefinition(
        problem_id="remove_duplicates_sorted",
        title="Remove Duplicates from a Sorted Array",
        entrypoint="remove_duplicates",
        test_cases=_cases("remove_duplicates_sorted"),
        offline_hint="Because the array is sorted, duplicates are adjacent. When is it safe to keep an element?",
    ),
    "move_zeros_end": ProblemDefinition(
        problem_id="move_zeros_end",
        title="Move All Zeros to the End",
        entrypoint="move_zeros",
        test_cases=_cases("move_zeros_end"),
        offline_hint="A write pointer tracks where the next non-zero should go. What happens to the positions after the write pointer?",
    ),
    "missing_number": ProblemDefinition(
        problem_id="missing_number",
        title="Find the Missing Number",
        entrypoint="missing_number",
        test_cases=_cases("missing_number"),
        offline_hint="The expected sum of 0..n is n*(n+1)//2. How does comparing that to the actual sum reveal the missing value?",
    ),
    "palindrome_string": ProblemDefinition(
        problem_id="palindrome_string",
        title="Check Whether a String Is a Palindrome",
        entrypoint="is_palindrome",
        test_cases=_cases("palindrome_string"),
        offline_hint="With two pointers moving inward, what characters should you skip, and what comparison decides the result?",
    ),
    "reverse_words_string": ProblemDefinition(
        problem_id="reverse_words_string",
        title="Reverse Words in a String",
        entrypoint="reverse_words",
        test_cases=_cases("reverse_words_string"),
        offline_hint="After splitting on whitespace, what single operation reverses the word order before joining?",
    ),
    "first_non_repeating_char": ProblemDefinition(
        problem_id="first_non_repeating_char",
        title="Find the First Non-Repeating Character",
        entrypoint="first_unique_character",
        test_cases=_cases("first_non_repeating_char"),
        offline_hint="After counting every character's frequency, which is the first position whose count equals exactly one?",
    ),
    "bubble_sort": ProblemDefinition(
        problem_id="bubble_sort",
        title="Implement Bubble Sort",
        entrypoint="bubble_sort",
        test_cases=_cases("bubble_sort"),
        offline_hint="If a full pass makes no swaps, what does that tell you about the remaining elements?",
    ),
    "queue_using_array": ProblemDefinition(
        problem_id="queue_using_array",
        title="Implement a Queue Using an Array",
        entrypoint="ArrayQueue",
        test_cases=_cases("queue_using_array"),
        kind="design",
        offline_hint="Which end of the list should enqueue append to, and which end should dequeue remove from to preserve FIFO order?",
    ),
    # ── MEDIUM 16-30 ────────────────────────────────────────────────────────
    "sort_012": ProblemDefinition(
        problem_id="sort_012",
        title="Sort an Array of 0s, 1s and 2s",
        entrypoint="sort_colors",
        test_cases=_cases("sort_012"),
        offline_hint="With lo, mid, and hi pointers, what swap happens when mid points to 0, and what happens when it points to 2?",
    ),
    "longest_substring_no_repeat": ProblemDefinition(
        problem_id="longest_substring_no_repeat",
        title="Longest Substring Without Repeating Characters",
        entrypoint="longest_unique_length",
        test_cases=_cases("longest_substring_no_repeat"),
        offline_hint="When a repeated character is found inside the window, where exactly should the left pointer jump to?",
    ),
    "subarray_sum_equals_k": ProblemDefinition(
        problem_id="subarray_sum_equals_k",
        title="Subarray Sum Equals K",
        entrypoint="subarray_sum_count",
        test_cases=_cases("subarray_sum_equals_k"),
        offline_hint="If prefix[j] - prefix[i] == k, then prefix[i] == prefix[j] - k. How does a hash map let you count those i values in O(1)?",
    ),
    "merge_overlapping_intervals": ProblemDefinition(
        problem_id="merge_overlapping_intervals",
        title="Merge Overlapping Intervals",
        entrypoint="merge_intervals",
        test_cases=_cases("merge_overlapping_intervals"),
        offline_hint="After sorting by start, when does the current interval overlap the last merged one, and how do you extend it?",
    ),
    "search_rotated_sorted_array": ProblemDefinition(
        problem_id="search_rotated_sorted_array",
        title="Search in a Rotated Sorted Array",
        entrypoint="search_rotated",
        test_cases=_cases("search_rotated_sorted_array"),
        offline_hint="At each midpoint, one half is always sorted. How do you decide which half contains the target?",
    ),
    "reverse_linked_list": ProblemDefinition(
        problem_id="reverse_linked_list",
        title="Reverse a Linked List",
        entrypoint="reverse_list",
        test_cases=_cases("reverse_linked_list"),
        offline_hint="With prev, curr, and next pointers, in what order must you update them to avoid losing the rest of the list?",
    ),
    "detect_cycle_linked_list": ProblemDefinition(
        problem_id="detect_cycle_linked_list",
        title="Detect a Cycle in a Linked List",
        entrypoint="has_cycle",
        test_cases=_cases("detect_cycle_linked_list"),
        offline_hint="If a slow pointer moves one step and a fast pointer moves two, under what condition do they meet, and what does that prove?",
    ),
    "stack_using_queues": ProblemDefinition(
        problem_id="stack_using_queues",
        title="Implement a Stack Using Queues",
        entrypoint="StackWithQueues",
        test_cases=_cases("stack_using_queues"),
        kind="design",
        offline_hint="After pushing a new element, how many rotations bring it to the front so that pop always removes the most recently pushed item?",
    ),
    "next_greater_element": ProblemDefinition(
        problem_id="next_greater_element",
        title="Next Greater Element",
        entrypoint="next_greater_elements",
        test_cases=_cases("next_greater_element"),
        offline_hint="Which elements on the stack are still waiting for a greater element, and when can you resolve them?",
    ),
    "generate_all_subsets": ProblemDefinition(
        problem_id="generate_all_subsets",
        title="Generate All Subsets",
        entrypoint="subsets",
        test_cases=_cases("generate_all_subsets"),
        offline_hint="At each index you make a binary choice: include or skip. How many total subsets does that produce for n elements?",
    ),
    "number_of_islands": ProblemDefinition(
        problem_id="number_of_islands",
        title="Number of Islands",
        entrypoint="num_islands",
        test_cases=_cases("number_of_islands"),
        offline_hint="When you find an unvisited land cell, how do you mark all connected cells so they are not counted again?",
    ),
    # ── HARD 31-40 ─────────────────────────────────────────────────────────
    "median_two_sorted_arrays": ProblemDefinition(
        problem_id="median_two_sorted_arrays",
        title="Median of Two Sorted Arrays",
        entrypoint="find_median_sorted_arrays",
        test_cases=_cases("median_two_sorted_arrays"),
        offline_hint="Binary-search on the shorter array for a partition where every left element is <= every right element across both arrays.",
    ),
    "trapping_rain_water": ProblemDefinition(
        problem_id="trapping_rain_water",
        title="Trapping Rain Water",
        entrypoint="trapped_water",
        test_cases=_cases("trapping_rain_water"),
        offline_hint="The water at any bar is min(max_left, max_right) - height. How do two pointers let you compute that without extra arrays?",
    ),
    "merge_k_sorted_lists": ProblemDefinition(
        problem_id="merge_k_sorted_lists",
        title="Merge K Sorted Linked Lists",
        entrypoint="merge_k_lists",
        test_cases=_cases("merge_k_sorted_lists"),
        offline_hint="A min-heap always gives you the globally smallest remaining element. How do you refill it after each extraction?",
    ),
    "largest_rectangle_histogram": ProblemDefinition(
        problem_id="largest_rectangle_histogram",
        title="Largest Rectangle in Histogram",
        entrypoint="largest_rectangle_area",
        test_cases=_cases("largest_rectangle_histogram"),
        offline_hint="When a shorter bar is encountered, which earlier bars can no longer extend rightward, and how do you compute their areas?",
    ),
    "longest_increasing_subsequence": ProblemDefinition(
        problem_id="longest_increasing_subsequence",
        title="Longest Increasing Subsequence",
        entrypoint="longest_increasing_subsequence",
        test_cases=_cases("longest_increasing_subsequence"),
        offline_hint="The patience-sort array stores the smallest tail of every increasing subsequence of each length. Where does a new element fit?",
    ),
    "maximum_subarray_sum": ProblemDefinition(
        problem_id="maximum_subarray_sum",
        title="Maximum Subarray Sum",
        entrypoint="max_subarray_sum",
        test_cases=_cases("maximum_subarray_sum"),
        offline_hint="At each position, is it better to extend the existing subarray or start fresh? What condition tells you to start over?",
    ),
    "level_order_traversal": ProblemDefinition(
        problem_id="level_order_traversal",
        title="Level Order Traversal of a Binary Tree",
        entrypoint="level_order",
        test_cases=_cases("level_order_traversal"),
        offline_hint="A queue processes nodes level by level. How do you know when one level ends and the next begins?",
    ),
    "validate_bst": ProblemDefinition(
        problem_id="validate_bst",
        title="Validate Binary Search Tree",
        entrypoint="is_valid_bst",
        test_cases=_cases("validate_bst"),
        offline_hint="Each node inherits a valid range from its ancestors. What range does the left child inherit, and what does the right child inherit?",
    ),
    "word_search_ii": ProblemDefinition(
        problem_id="word_search_ii",
        title="Word Search II",
        entrypoint="find_words",
        test_cases=_cases("word_search_ii"),
        offline_hint="A Trie lets you prune DFS paths that cannot lead to any word. When should you stop exploring a cell?",
    ),
    "word_ladder": ProblemDefinition(
        problem_id="word_ladder",
        title="Word Ladder",
        entrypoint="word_ladder_length",
        test_cases=_cases("word_ladder"),
        offline_hint="BFS finds the shortest path. From each word, which one-letter variants are valid next steps, and how do you avoid revisiting words?",
    ),
    "dijkstra_shortest_path": ProblemDefinition(
        problem_id="dijkstra_shortest_path",
        title="Dijkstra's Shortest Path",
        entrypoint="dijkstra",
        test_cases=_cases("dijkstra_shortest_path"),
        offline_hint="A min-heap always gives the node with the smallest tentative distance. Once a node is settled, can its distance ever decrease?",
    ),
    "n_queens": ProblemDefinition(
        problem_id="n_queens",
        title="N-Queens Problem",
        entrypoint="solve_n_queens",
        test_cases=_cases("n_queens"),
        offline_hint="Place one queen per row. Which columns and diagonals are already occupied, and how do you restore state when you backtrack?",
    ),
}


def normalize_problem_id(problem_id: str) -> str:
    """Normalize slugs like 'valid-parentheses' or 'valid_parentheses' to 'valid_parentheses'."""
    return problem_id.strip().lower().replace("-", "_")


PROBLEM_ID_ALIASES: dict[str, str] = {
    "find_largest_element": "largest_element",
    "find_second_largest_element": "second_largest_element",
    "check_array_sorted": "check_sorted_array",
    "remove_duplicates_sorted_array": "remove_duplicates_sorted",
    "move_zeros_to_end": "move_zeros_end",
    "find_missing_number": "missing_number",
    "valid_palindrome": "palindrome_string",
    "reverse_word_order": "reverse_words_string",
    "first_non_repeating_character": "first_non_repeating_char",
    "sort_colors": "sort_012",
    "longest_unique_substring": "longest_substring_no_repeat",
    "linked_list_cycle": "detect_cycle_linked_list",
    "power_set": "generate_all_subsets",
    "binary_tree_level_order": "level_order_traversal",
    "validate_binary_search_tree": "validate_bst",
    "merge_k_sorted_linked_lists": "merge_k_sorted_lists",
    "n_queens_count": "n_queens",
}


def get_problem(problem_id: str) -> ProblemDefinition | None:
    """Look up a problem definition by slug or ID."""
    norm_id = normalize_problem_id(problem_id)
    return PROBLEMS.get(PROBLEM_ID_ALIASES.get(norm_id, norm_id))
