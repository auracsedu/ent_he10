"""
문제 7. 100m 결승 진출자 (fastest)

100m 예선 기록이 (이름, 기록) 튜플의 리스트로 왔습니다. 기록은 초 단위 실수이고
작을수록 빠릅니다. 가장 빠른 k명의 "이름"을 빠른 순서로 담은 리스트를 돌려주는
함수 fastest(records, k)를 작성하세요.

    - 기록이 같으면 records 에서 먼저 나온 사람이 앞에 옵니다.
    - k 가 사람 수보다 크면 모두 돌려줍니다. k 가 0이면 빈 리스트입니다.
    - records 는 바꾸지 않습니다.
    - 이번 문제와 8번은 sorted() 를 써도 됩니다. 수업 문제 6처럼 key 를 쓰세요.

예시
    records = [("가온", 13.2), ("나래", 12.8), ("다온", 13.2), ("라희", 14.0)]
    fastest(records, 2)     -> ["나래", "가온"]
    fastest(records, 3)     -> ["나래", "가온", "다온"]    # 13.2 가 둘이면 먼저 나온 가온
    fastest(records, 10)    -> ["나래", "가온", "다온", "라희"]

힌트
    - sorted(records, key=lambda r: r[1]) 로 기록순 정렬을 하고, 앞의 k 개를 자릅니다.
    - 파이썬의 sorted 는 안정 정렬(교재 4.5)이라 같은 기록이면 원래 순서가 유지됩니다.
    - 이름만 꺼내는 것은 리스트 컴프리헨션 [r[0] for r in ...] 로 씁니다.
"""


def fastest(records: list, k: int) -> list:
    raise NotImplementedError
