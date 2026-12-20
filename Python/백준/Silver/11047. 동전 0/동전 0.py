# 11047 동전 0
N, K = map(int, input().split())
coinValue = []
for i in range(N):
    coinValue.append(int(input()))
coinValue.reverse()
coinCount = 0
for j in coinValue:
    quo = K // j
    if quo >= 1:
        K = K - quo*j
        coinCount += quo
print(coinCount)
    