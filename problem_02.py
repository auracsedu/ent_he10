"""
문제 2. 버블 정렬 한 회전 (bubble_one_pass)

키 순서대로 줄을 세우려고 합니다. 버블 정렬의 "한 회전"만 하는 함수
bubble_one_pass(arr)를 작성하세요.

    - j = 0, 1, ..., len(arr) - 2 순서로 arr[j] 와 arr[j + 1] 을 비교해서,
      앞이 더 크면 둘을 교환합니다.
    - arr 를 제자리에서 바꾸고, 교환한 횟수를 돌려줍니다.

예시
    a = [5, 3, 8, 1, 2]
    bubble_one_pass(a)  -> 3
    a                   -> [3, 5, 1, 2, 8]     # 가장 큰 8이 맨 뒤로 갔습니다

    b = [1, 2, 3]
    bubble_one_pass(b)  -> 0                   # 교환이 없으면 이미 정렬된 것
    b                   -> [1, 2, 3]

    교재 4.1의 그림과 같습니다. (5,3) 교환, (5,8) 그대로, (8,1) 교환, (8,2) 교환.

힌트
    - 두 값 교환은 arr[j], arr[j + 1] = arr[j + 1], arr[j] 로 한 줄에 씁니다.
    - 이 함수를 "교환이 0번일 때까지" 되풀이하면 버블 정렬 전체가 됩니다.
      while bubble_one_pass(a) > 0: pass 로 직접 확인해 보세요.
"""


def bubble_one_pass(arr: list) -> int:
    raise NotImplementedError
