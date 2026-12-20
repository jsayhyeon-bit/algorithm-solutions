T = int(input())
data = [[0] * (31) for _ in range(31)] # list comprehension, 0부터 30까지 열과 행 생성

# DP top-down
def nCr(n, r):
    if r == 0 or n == r:    # 종료 조건
        return 1
    if data[n][r]:  # 메모에 있다면 바로 호출
        return data[n][r]
    data[n][r] = nCr(n-1,r-1) + nCr(n-1,r)  #메모에 없으면 점화식 값을 넣음. 재귀.
    return data[n][r]   # 최종적으로 메모의 값을 가져옴

for _ in range (T):
    n, m = map(int, input().split())
    print(nCr(m,n))