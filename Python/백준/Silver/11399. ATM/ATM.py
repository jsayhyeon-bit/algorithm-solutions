# 11399 ATM
N = int(input())
wait = list(map(int, input().split()))
wait.sort()
eachwait = 0
totalwait = 0
for t in wait:
    eachwait += t
    totalwait += eachwait
print(totalwait)