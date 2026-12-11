import random

from problem_07 import fastest

RECORDS = [("가온", 13.2), ("나래", 12.8), ("다온", 13.2), ("라희", 14.0)]


def test_예시():
    assert fastest(RECORDS, 2) == ["나래", "가온"]
    assert fastest(RECORDS, 3) == ["나래", "가온", "다온"]
    assert fastest(RECORDS, 10) == ["나래", "가온", "다온", "라희"]


def test_k가_0이거나_기록이_없을_때():
    assert fastest(RECORDS, 0) == []
    assert fastest([], 3) == []


def test_입력을_바꾸지_않는다():
    records = list(RECORDS)
    fastest(records, 2)
    assert records == RECORDS, "records가 바뀌었습니다"


def test_무작위():
    rng = random.Random(8)
    for _ in range(100):
        records = [(f"학생{i}", rng.choice([12.5, 12.8, 13.0, 13.2, 14.1])) for i in range(rng.randint(0, 15))]
        k = rng.randint(0, 17)
        expected = [r[0] for r in sorted(records, key=lambda r: r[1])][:k]
        assert fastest(records, k) == expected, f"records = {records}, k = {k}"
