# 5557 1학년
N = int(input())
dp = [{0}]+[set() for _ in range(N-1)]
chk = [[0]*21 for i in range(N)]
k = [0] + list(map(int, input().split()))
chk[1][k[1]] = 1
for i in range(1, N):
    for x in dp[i-1]:
        plus = x+k[i]
        minus = x-k[i] 
        if plus <= 20:
            dp[i].add(plus)
            chk[i][plus] += chk[i-1][x]
        if minus >= 0:
            dp[i].add(minus)
            chk[i][minus] += chk[i-1][x]
print(chk[N-1][k[N]])

