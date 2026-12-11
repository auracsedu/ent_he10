"""
문제 1. 기록표가 정렬되어 있나요? (is_sorted)

체육대회 줄넘기 기록표가 리스트로 왔습니다. 기록이 작은 것부터 차례로
적혀 있는지(오름차순인지) 확인하는 함수 is_sorted(arr)를 작성하세요.

    - 앞의 값이 뒤의 값보다 큰 곳이 한 군데라도 있으면 False, 없으면 True 입니다.
    - 같은 값이 이웃해 있는 것은 괜찮습니다. [3, 3, 5] 는 True 입니다.
    - 빈 리스트와 원소가 하나인 리스트는 True 입니다.
    - arr 는 바꾸지 않습니다.

예시
    is_sorted([1, 2, 3, 5, 8])  -> True
    is_sorted([5, 3, 8, 1, 2])  -> False
    is_sorted([3, 3, 5])        -> True
    is_sorted([])               -> True

힌트
    - 이웃한 두 칸 arr[i] 와 arr[i + 1] 만 비교하면 됩니다. i 는 0 부터 len(arr) - 2 까지.
    - 문제가 생긴 곳을 찾자마자 return False 해도 됩니다.
    - sorted(arr) == arr 처럼 쓰면 간단하지만, 이번 숙제 1~6번은 sorted() 와
      .sort() 를 쓰지 않습니다. 테스트가 확인합니다.
"""


def is_sorted(arr: list) -> bool:
    raise NotImplementedError
