import sys

N = int(sys.stdin.readline())
for i in range(1, N+1):
    for k in range(N-i):
        print(" ", end='')
    for j in range(i):
        print("*", end='')
    print()