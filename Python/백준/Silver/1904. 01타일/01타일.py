# 1904 01타일
N = int(input())
a = 1 ; b=2
for i in range(N-2):
    a, b = b, (a+b)%15746
print(1 if N == 1 else b)