import sys

input = sys.stdin.readline



def solve(n):
    INF = 10**6
    dp = [INF for _ in range(n+1)]
    dp[0] = -1
    for i in range(1,n+1):
            lst = [dp[i-1]]
            if i % 3 == 0:
                lst.append(dp[i//3])
            if i % 2 == 0:
                lst.append(dp[i//2])
            dp[i] = min(lst) + 1
    return dp[n]
    


def main():
    n = int(input())
    print(solve(n))


if __name__ == "__main__":
    main()
