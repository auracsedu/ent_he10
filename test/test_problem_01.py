import ast
import inspect
import random

import problem_01
from problem_01 import is_sorted


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_01))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"


def test_예시():
    assert is_sorted([1, 2, 3, 5, 8]) is True
    assert is_sorted([5, 3, 8, 1, 2]) is False
    assert is_sorted([3, 3, 5]) is True
    assert is_sorted([]) is True
    assert is_sorted([9]) is True


def test_끝에서_어긋나도_찾는다():
    assert is_sorted([1, 2, 3, 4, 0]) is False
    assert is_sorted([2, 1, 3, 4, 5]) is False


def test_입력을_바꾸지_않는다():
    arr = [3, 1, 2]
    is_sorted(arr)
    assert arr == [3, 1, 2]


def test_무작위():
    rng = random.Random(1)
    for _ in range(200):
        arr = [rng.randint(0, 5) for _ in range(rng.randint(0, 8))]
        assert is_sorted(arr) == (arr == sorted(arr)), f"arr = {arr}"
