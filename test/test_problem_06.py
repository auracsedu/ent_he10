import ast
import inspect
import random

import problem_06
from problem_06 import merge_names


def test_sorted나_sort를_쓰지_않는다():
    tree = ast.parse(inspect.getsource(problem_06))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            f = node.func
            assert not (isinstance(f, ast.Name) and f.id == "sorted"), "sorted()를 쓰지 말고 직접 짜 보세요"
            assert not (isinstance(f, ast.Attribute) and f.attr == "sort"), ".sort()를 쓰지 말고 직접 짜 보세요"


def test_예시():
    assert merge_names(["가온", "다온", "마루"], ["나래", "다온"]) == ["가온", "나래", "다온", "마루"]
    assert merge_names([], ["하늘"]) == ["하늘"]
    assert merge_names(["별"], ["별"]) == ["별"]
    assert merge_names([], []) == []


def test_한쪽이_먼저_끝나도_남은_것을_붙인다():
    assert merge_names(["가"], ["나", "다", "라"]) == ["가", "나", "다", "라"]
    assert merge_names(["다", "라", "마"], ["가"]) == ["가", "다", "라", "마"]


def test_입력을_바꾸지_않는다():
    a = ["가", "다"]
    b = ["나"]
    merge_names(a, b)
    assert a == ["가", "다"] and b == ["나"]


def test_새_리스트를_돌려준다():
    a = ["가"]
    out = merge_names(a, [])
    out.append("하")
    assert a == ["가"], "한쪽이 비어 있어도 새 리스트를 돌려줘야 합니다"


NAMES = ["가온", "나래", "다온", "라희", "마루", "바다", "사랑", "아라", "자람", "하늘"]


def test_무작위():
    rng = random.Random(7)
    for _ in range(200):
        a = sorted(rng.sample(NAMES, rng.randint(0, 6)))
        b = sorted(rng.sample(NAMES, rng.randint(0, 6)))
        assert merge_names(a, b) == sorted(set(a) | set(b)), f"a = {a}, b = {b}"
