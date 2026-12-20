import sys
T = int(input())
for i in range(T):
    A, B = map(int, sys.stdin.readline().split())
    ans = A + B
    print("Case #", end='')
    print(i + 1, end='')
    print(":", ans)
