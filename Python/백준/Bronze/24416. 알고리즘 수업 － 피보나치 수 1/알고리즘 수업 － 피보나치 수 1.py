# 24416 알고리즘 수업 - 피보나치 수 1
# def fib(n):
#     if n == 1 or n == 2:
#         count[0] += 1
#         return 1
#     else:
#         return fib(n-1)+fib(n-2)

def fibonacci(n):
    f = [0 for _ in range(n+1)]
    f[1] = 1; f[2] = 1
    for i in range(3,n+1):
        f[i] = f[i-1] + f[i-2]
        count[0] += 1
    return f[n]

count = [0]
N = int(input())


print(fibonacci(N), count[0])
