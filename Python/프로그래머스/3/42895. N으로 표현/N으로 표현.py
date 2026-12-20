def solution(N, number):
    dp = [[] for _ in range(9)]
    for i in range(1,9):
        dp[i].append(int(str(N)*i))
        for j in range(1, i):
            for a in dp[j]:
                for b in dp[i-j]:
                    lst = [a + b, abs(a - b), a*b]
                    if b != 0:
                        lst.append(a//b)
                    if a != 0:
                        lst.append(b//a)
                    for test in lst:
                        if test not in dp[i]:
                            dp[i].append(test)
        if number in dp[i]:
            return i
    return -1