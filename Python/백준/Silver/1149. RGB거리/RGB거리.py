# 1149 RGB거리
N = int(input())
table = []
dp = [[0]*3 for _ in range(N)]


for i in range(N):
    table.append(list(map(int, input().split())))
    for c in range(3):
        if i <= 0:
            dp[i][c] = table[i][c]
        else:
            dp[i][c] = min(dp[i-1][(c+1) % 3],dp[i-1][(c+2)%3]) + table[i][c] 

print(min(dp[N-1]))     