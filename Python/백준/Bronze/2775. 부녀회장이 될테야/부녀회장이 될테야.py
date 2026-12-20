# 2775 부녀회장이 될테야

memo = [[0]*15 for _ in range(15)]



for i in range(15):
    for j in range(1, 15):
        if i == 0:
            memo[i][j] = j
        else:
            memo[i][j] = memo[i][j-1] + memo[i-1][j]

T = int(input())
for _ in range(T):
    k = int(input())
    n = int(input())
    print(memo[k][n])