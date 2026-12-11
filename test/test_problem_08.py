import random

from problem_08 import medal_table


def test_예시():
    results = [(1, 2, 0, 1), (2, 3, 1, 0), (3, 2, 1, 0), (4, 2, 1, 0)]
    assert medal_table(results) == [2, 3, 4, 1]


def test_동메달까지_본다():
    results = [(1, 1, 1, 0), (2, 1, 1, 2), (3, 1, 1, 1)]
    assert medal_table(results) == [2, 3, 1]


def test_모두_같으면_반_번호순():
    results = [(5, 0, 0, 0), (2, 0, 0, 0), (7, 0, 0, 0)]
    assert medal_table(results) == [2, 5, 7]


def test_금메달이_먼저():
    results = [(1, 0, 9, 9), (2, 1, 0, 0)]
    assert medal_table(results) == [2, 1], "은·동이 아무리 많아도 금메달 1개가 앞섭니다"


def test_입력을_바꾸지_않는다():
    results = [(1, 0, 0, 1), (2, 1, 0, 0)]
    medal_table(results)
    assert results == [(1, 0, 0, 1), (2, 1, 0, 0)]


def test_무작위():
    rng = random.Random(9)
    for _ in range(100):
        classes = rng.sample(range(1, 13), rng.randint(0, 12))
        results = [(c, rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3)) for c in classes]
        expected = [r[0] for r in sorted(results, key=lambda r: (-r[1], -r[2], -r[3], r[0]))]
        assert medal_table(results) == expected, f"results = {results}"
