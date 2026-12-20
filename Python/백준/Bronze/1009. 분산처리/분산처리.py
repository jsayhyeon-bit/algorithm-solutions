def power(a, b, mod):
    if b == 0:
        return 1 % mod
    half = power(a, b //2, mod)
    res = half**2 % mod
    if b % 2 == 1:
        res = res * a % mod
    return res

T = int(input())

for _ in range(T):
    a, b = map(int, input().split())
    r = power(a, b, 10)
    print(r if r != 0 else 10)