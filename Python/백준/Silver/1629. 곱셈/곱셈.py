def power(a, b, mod):
    if b == 0:
        return 1 % mod
    half = power(a, b //2, mod)
    res = half**2 % mod
    if b % 2 == 1:
        res = res * a % mod
    return res

A, B, C = map(int, input().split())
r = power(A, B, C)
print(r)