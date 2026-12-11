"""
문제 5. 높은 점수부터 (selection_sort_desc)

반별 응원 점수를 "높은 점수부터"(내림차순) 정렬하는 선택 정렬
selection_sort_desc(arr)를 작성하세요.

    - arr 를 제자리에서 내림차순으로 바꾸고, 돌려주는 값은 없습니다.
    - 수업 문제 2의 선택 정렬에서 "가장 작은 것"을 "가장 큰 것"으로 바꾸면 됩니다.
    - sorted() 와 .sort() 는 쓰지 않습니다.

예시
    a = [5, 3, 8, 1, 2]
    selection_sort_desc(a)
    a                       -> [8, 5, 3, 2, 1]

    b = [70, 90, 70, 100]
    selection_sort_desc(b)
    b                       -> [100, 90, 70, 70]

힌트
    - i = 0, 1, ..., len(arr) - 2 회전마다
        1. arr[i:] 에서 가장 큰 값의 위치 m 을 찾고
        2. arr[i] 와 arr[m] 을 교환합니다.
    - 문제 3의 min_index 를 "max_index" 로 바꿔 쓰면 1번이 됩니다.
"""


def selection_sort_desc(arr: list) -> None:
    raise NotImplementedError
