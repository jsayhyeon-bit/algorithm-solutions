# 1495 기타리스트
N, S, M = map(int, input().split())
V = [0]+list(map(int, input().split()))
dp = [set() for _ in range(N+1)]
dp[0].add(S)
for i in range(1, N+1):
    for x in dp[i-1]:
        if x+V[i] <= M:
            dp[i].add(x+V[i])
        if x-V[i] >= 0:
            dp[i].add(x-V[i])
lst = list(dp[N])
if len(lst) != 0:
    print(max(lst))
else:
    print(-1)