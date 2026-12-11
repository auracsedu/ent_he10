import ast
import inspect
import random

import problem_04
from problem_04 import insert_sorted


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_04))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"


class H:
    """키(h)로만 비교되는 선수. 누가 먼저 섰는지 tag 로 구별합니다."""

    def __init__(self, h, tag):
        self.h = h
        self.tag = tag

    def __lt__(self, o):
        return self.h < o.h

    def __gt__(self, o):
        return self.h > o.h

    def __le__(self, o):
        return self.h <= o.h

    def __ge__(self, o):
        return self.h >= o.h

    def __repr__(self):
        return f"{self.h}{self.tag}"


def test_예시():
    a = [1, 3, 5, 8]
    assert insert_sorted(a, 4) is None
    assert a == [1, 3, 4, 5, 8]
    b = [2, 2, 6]
    insert_sorted(b, 2)
    assert b == [2, 2, 2, 6]
    c = []
    insert_sorted(c, 7)
    assert c == [7]


def test_맨_앞과_맨_뒤():
    a = [3, 4]
    insert_sorted(a, 1)
    assert a == [1, 3, 4]
    insert_sorted(a, 9)
    assert a == [1, 3, 4, 9]


def test_키가_같으면_뒤에_선다():
    line = [H(150, "가"), H(160, "나"), H(160, "다"), H(170, "라")]
    late = H(160, "늦")
    insert_sorted(line, late)
    assert [p.tag for p in line] == ["가", "나", "다", "늦", "라"], "같은 키의 선수들 뒤에 서야 합니다"


def test_무작위():
    rng = random.Random(5)
    for _ in range(200):
        arr = sorted(rng.randint(0, 10) for _ in range(rng.randint(0, 10)))
        x = rng.randint(-1, 11)
        a = arr[:]
        insert_sorted(a, x)
        assert a == sorted(arr + [x]), f"arr = {arr}, x = {x}"
