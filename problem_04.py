"""
문제 4. 늦게 온 선수 줄에 끼우기 (insert_sorted)

키 순서대로 이미 줄을 선 리스트 arr 가 있습니다(오름차순). 늦게 온 선수의 키 x 를
알맞은 자리에 끼워 넣는 함수 insert_sorted(arr, x)를 작성하세요.

    - arr 를 제자리에서 바꾸고, 돌려주는 값은 없습니다.
    - 키가 같은 선수가 이미 있으면 그 선수들 "뒤에" 섭니다.
    - 끝나면 arr 는 여전히 오름차순입니다.

예시
    a = [1, 3, 5, 8]
    insert_sorted(a, 4)
    a                       -> [1, 3, 4, 5, 8]

    b = [2, 2, 6]
    insert_sorted(b, 2)
    b                       -> [2, 2, 2, 6]

    c = []
    insert_sorted(c, 7)
    c                       -> [7]

삽입 정렬로 생각하는 법
    일단 맨 뒤에 x 를 append 합니다. 그다음 바로 앞 칸이 x 보다 "크면" 그 값을 한 칸
    뒤로 밀고 한 칸 앞으로 갑니다. 앞 칸이 x 이하이거나 맨 앞에 닿으면 멈추고 그 자리에
    x 를 씁니다. 삽입 정렬(교재 4.3)의 한 회전과 똑같습니다.

힌트
    - "크면" 밀고 "같으면" 멈춰야 같은 키의 선수 뒤에 섭니다.
    - list.insert 와 bisect 를 써도 되지만, 위의 방법으로 한 번 짜 보세요.
"""


def insert_sorted(arr: list, x) -> None:
    raise NotImplementedError
