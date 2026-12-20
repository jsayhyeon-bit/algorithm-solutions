# 2294 동전 2
n, k = map(int, input().split())
coin = set()
for _ in range(n):
    coin.add(int(input()))

dp = [0]+[10**6]*k 

for value in range(1,k+1):
    for c in coin:
        if c <= value:
            dp[value] = min(dp[value], dp[value-c]+1)

if dp[k] < 10**6:
    print(dp[k])
else:
    print(-1)