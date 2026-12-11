import ast
import inspect
import random

import problem_03
from problem_03 import min_index


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_03))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "min", "min()을 쓰지 말고 반복문으로 찾아보세요"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            assert node.func.attr != "index", ".index()를 쓰지 말고 반복문으로 찾아보세요"


def test_예시():
    assert min_index([5, 3, 8, 1, 2], 0) == 3
    assert min_index([5, 3, 8, 1, 2], 4) == 4
    assert min_index([5, 3, 8, 1, 2], 1) == 3
    assert min_index([4, 2, 7, 2], 0) == 1


def test_같은_값이면_앞의_위치():
    assert min_index([1, 1, 1], 0) == 0
    assert min_index([3, 1, 1, 1], 2) == 2


def test_입력을_바꾸지_않는다():
    arr = [3, 1, 2]
    min_index(arr, 0)
    assert arr == [3, 1, 2]


def test_무작위():
    rng = random.Random(4)
    for _ in range(200):
        arr = [rng.randint(0, 9) for _ in range(rng.randint(1, 10))]
        start = rng.randint(0, len(arr) - 1)
        rest = arr[start:]
        expected = start + rest.index(min(rest))
        assert min_index(arr, start) == expected, f"arr = {arr}, start = {start}"
