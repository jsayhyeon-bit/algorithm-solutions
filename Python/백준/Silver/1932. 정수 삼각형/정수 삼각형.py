# 1932 정수 삼각형
n = int(input())
dp = [[0]*(i+1) for i in range(n)]

for i in range(n):
    if i == 0:
        dp[0][0] = int(input())
        continue
    lst = list(map(int, input().split()))   #i번째 줄 입력받기
    dp[i][0] = dp[i-1][0] + lst[0]
    dp[i][i] = dp[i-1][i-1] + lst[i]
    for j in range(1,i):
        dp[i][j] = max(dp[i-1][j-1] + lst[j], dp[i-1][j] + lst[j])

print(max(dp[n-1]))