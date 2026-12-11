import ast
import inspect
import random

import problem_02
from problem_02 import bubble_one_pass


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_02))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"


def test_예시():
    a = [5, 3, 8, 1, 2]
    assert bubble_one_pass(a) == 3
    assert a == [3, 5, 1, 2, 8]
    b = [1, 2, 3]
    assert bubble_one_pass(b) == 0
    assert b == [1, 2, 3]


def test_빈_리스트와_한_개():
    a = []
    assert bubble_one_pass(a) == 0 and a == []
    b = [4]
    assert bubble_one_pass(b) == 0 and b == [4]


def test_같은_값은_교환하지_않는다():
    a = [2, 2, 1]
    assert bubble_one_pass(a) == 1
    assert a == [2, 1, 2]


def test_가장_큰_값이_맨_뒤로():
    rng = random.Random(2)
    for _ in range(100):
        arr = [rng.randint(0, 20) for _ in range(rng.randint(1, 12))]
        a = arr[:]
        bubble_one_pass(a)
        assert a[-1] == max(arr), f"한 회전 뒤 가장 큰 값이 맨 뒤에 있어야 합니다. arr = {arr}"
        assert sorted(a) == sorted(arr), "원소가 사라지거나 생기면 안 됩니다"


def test_되풀이하면_정렬된다():
    rng = random.Random(3)
    for _ in range(50):
        arr = [rng.randint(0, 20) for _ in range(rng.randint(0, 12))]
        a = arr[:]
        while bubble_one_pass(a) > 0:
            pass
        assert a == sorted(arr)
