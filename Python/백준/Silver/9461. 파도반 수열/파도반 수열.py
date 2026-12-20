# 9461 파도반 수열
dp = [0 for _ in range(101)]
dp[1] = dp[2] = dp[3] = 1 ; dp[4] = dp[5] = 2
for i in range(5,101):
    dp[i] = dp[i-1]+dp[i-5]    

T = int(input())
for i in range(T):
    N = int(input())
    print(dp[N])
    