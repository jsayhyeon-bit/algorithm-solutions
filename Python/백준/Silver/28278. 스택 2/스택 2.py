# 28278 스택 2
import sys
from collections import deque

input = sys.stdin.readline

def solve():
    dq = deque()
    N = int(input())
    out = []
    for i in range(N):
        ans = input().split()
        if ans[0] == "1":
            dq.append(ans[1])
        elif ans[0] == "2":
            if dq:
                out.append(dq.pop())
            else:
                out.append(-1)
        elif ans[0] == "3":
            out.append(len(dq))
        elif ans[0] == "4":
            if not dq:
                out.append(1)
            else: 
                out.append(0)
        elif ans[0] == "5":
            if dq:
                k = dq.pop()
                dq.append(k)
                out.append(k)
            else:
                out.append(-1)
    
    print("\n".join(map(str, out)))

def main():
    solve()

if __name__ == "__main__":
    main()