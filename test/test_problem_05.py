import ast
import inspect
import random

import problem_05
from problem_05 import selection_sort_desc


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_05))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"


def test_예시():
    a = [5, 3, 8, 1, 2]
    assert selection_sort_desc(a) is None
    assert a == [8, 5, 3, 2, 1]
    b = [70, 90, 70, 100]
    selection_sort_desc(b)
    assert b == [100, 90, 70, 70]


def test_작은_입력():
    for arr in ([], [1], [1, 2], [2, 1], [3, 3, 3]):
        a = arr[:]
        selection_sort_desc(a)
        assert a == sorted(arr, reverse=True)


def test_무작위():
    rng = random.Random(6)
    for _ in range(100):
        arr = [rng.randint(0, 100) for _ in range(rng.randint(0, 20))]
        a = arr[:]
        selection_sort_desc(a)
        assert a == sorted(arr, reverse=True), f"arr = {arr}"
