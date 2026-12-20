# 16922 로마 숫자 만들기
N = int(input())
dp = [set() for _ in range(N)]
lst = [1,5,10,50]
dp[0].update(lst)

for i in range(1,N):
    for x in dp[i-1]:
        for y in lst:
            dp[i].add(x+y)
print(len(dp[N-1]))