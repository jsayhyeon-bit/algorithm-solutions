# 1699 제곱수의 합
k = int(input())
sq = [r**2 for r in range(1, int(k**0.5)+1)]
dp = [_ for _ in range(k+1)]
for i in range(1, k+1):
    for x in sq:
        if x > i:
             break 
        min = dp[i]
        if min > dp[i-x]+1:   
            dp[i] = dp[i-x]+1
print(dp[k])    
