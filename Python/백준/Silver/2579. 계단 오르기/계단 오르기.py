# 2579 계단 오르기
import sys

input= sys.stdin.readline

def solve(N):

    lst = [0]+[int(input()) for _ in range(N)]
    if N == 1:
        return lst[1]
    dp = [0 for _ in range(N+1)]
    dp[1] = lst[1]; dp[2] = lst[2]+lst[1]
    for i in range(3, N+1):
        best = dp[i-2] + lst[i]
        if best < dp[i-3] + lst[i-1] + lst[i]:
            best = dp[i-3] + lst[i-1] + lst[i]
        dp[i] = best
    return dp[N]

def main():
    N = int(input())
    print(solve(N))

if __name__ == "__main__":
    main()
