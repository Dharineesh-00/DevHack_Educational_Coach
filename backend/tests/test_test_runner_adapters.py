import contextlib
import io
import json
import sys
from pathlib import Path

backend_dir = str(Path(__file__).resolve().parent.parent)
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from problems.definitions import get_problem
from services.test_runner import DELIMITER_END, DELIMITER_START, build_test_harness


def _assert_problem_cases_pass(slug, student_code):
    problem = get_problem(slug)
    assert problem is not None
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        exec(
            compile(build_test_harness(student_code, problem), "<submission>", "exec"),
            {"__name__": "__main__"},
        )

    raw = output.getvalue()
    assert raw.count(DELIMITER_START) == 2
    payload_text = raw.split(DELIMITER_START, 1)[1].split(DELIMITER_END, 1)[0]
    payload = json.loads(payload_text)
    assert payload["summary"]["failed"] == 0, payload["tests"]


def test_linked_list_inputs_and_outputs_are_adapted():
    _assert_problem_cases_pass(
        "reverse-linked-list",
        """
class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def reverse_list(head):
    previous = None
    while head:
        following = head.next
        head.next = previous
        previous = head
        head = following
    return previous
""",
    )
    _assert_problem_cases_pass(
        "detect-cycle-linked-list",
        """
class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
""",
    )
    _assert_problem_cases_pass(
        "merge-k-sorted-lists",
        """
class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next

def merge_k_lists(lists):
    values = []
    for head in lists:
        while head:
            values.append(head.value)
            head = head.next
    dummy = ListNode()
    tail = dummy
    for value in sorted(values):
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next
""",
    )


def test_tree_inputs_are_adapted():
    _assert_problem_cases_pass(
        "binary-tree-level-order",
        """
from collections import deque

class TreeNode:
    def __init__(self, value=0):
        self.value = value
        self.left = None
        self.right = None

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
""",
    )


def test_catalog_contract_solutions_pass_evaluator_cases():
    _assert_problem_cases_pass(
        "find-largest-element",
        """
def largest_element(nums):
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return largest
""",
    )
    _assert_problem_cases_pass(
        "first-non-repeating-character",
        """
from collections import Counter

def first_unique_character(text):
    counts = Counter(text)
    return next((char for char in text if counts[char] == 1), "")
""",
    )
    _assert_problem_cases_pass(
        "queue-using-array",
        """
class ArrayQueue:
    def __init__(self):
        self.values = []

    def enqueue(self, value):
        self.values.append(value)

    def dequeue(self):
        return self.values.pop(0)

    def front(self):
        return self.values[0]
""",
    )
    _assert_problem_cases_pass(
        "dijkstra-shortest-path",
        """
import heapq

def dijkstra(graph, source):
    distances = {vertex: float("inf") for vertex in graph}
    distances[source] = 0
    queue = [(0, source)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph.get(node, []):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(queue, (candidate, neighbor))
    return [
        None if distances[vertex] == float("inf") else distances[vertex]
        for vertex in range(len(distances))
    ]
""",
    )
    _assert_problem_cases_pass(
        "n-queens",
        """
def solve_n_queens(n):
    columns = set()
    descending = set()
    ascending = set()
    count = 0

    def place(row):
        nonlocal count
        if row == n:
            count += 1
            return
        for col in range(n):
            down = row - col
            up = row + col
            if col in columns or down in descending or up in ascending:
                continue
            columns.add(col)
            descending.add(down)
            ascending.add(up)
            place(row + 1)
            columns.remove(col)
            descending.remove(down)
            ascending.remove(up)

    place(0)
    return count
""",
    )


def test_unordered_problem_results_do_not_fail_on_valid_ordering():
    _assert_problem_cases_pass(
        "power-set",
        """
def subsets(nums):
    result = [[]]
    for value in nums:
        result += [subset + [value] for subset in result]
    return list(reversed(result))
""",
    )
    _assert_problem_cases_pass(
        "word-search-ii",
        """
def find_words(board, words):
    rows = len(board)
    columns = len(board[0]) if rows else 0

    def exists(word):
        def visit(row, column, index, seen):
            if index == len(word):
                return True
            if (row < 0 or row >= rows or column < 0 or column >= columns
                    or (row, column) in seen or board[row][column] != word[index]):
                return False
            seen.add((row, column))
            found = any(
                visit(row + dr, column + dc, index + 1, seen)
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
            )
            seen.remove((row, column))
            return found

        return any(
            visit(row, column, 0, set())
            for row in range(rows)
            for column in range(columns)
        )

    return [word for word in reversed(words) if exists(word)]
""",
    )
    _assert_problem_cases_pass(
        "validate-bst",
        """
class TreeNode:
    def __init__(self, value=0):
        self.value = value
        self.left = None
        self.right = None

def is_valid_bst(root):
    def valid(node, lower, upper):
        if node is None:
            return True
        if lower is not None and node.value <= lower:
            return False
        if upper is not None and node.value >= upper:
            return False
        return valid(node.left, lower, node.value) and valid(node.right, node.value, upper)
    return valid(root, None, None)
""",
    )
