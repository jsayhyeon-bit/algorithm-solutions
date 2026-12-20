# 10870 피보나치 수 5
def fib(N):
    if N == 0:
        return 0
    if N == 1:
        return 1
    return fib(N-1)+fib(N-2)

n = int(input())
print(fib(n))