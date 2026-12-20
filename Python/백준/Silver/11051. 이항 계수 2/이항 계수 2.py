# 11051 이항 계수 2

# 이항 계수 계산
memo = [[0] * 1001 for _ in range(1001)]

for i in range(1001):
    for j in range(i+1):
        if i == j or j == 0:
            memo[i][j] = 1
        else: 
            memo[i][j] = (memo[i-1][j-1] + memo[i-1][j]) % 10007

# N과 K 입력
N, K = map(int, input().split())

# 10007로 나눈 나머지 프린트
print( memo[N][K] )