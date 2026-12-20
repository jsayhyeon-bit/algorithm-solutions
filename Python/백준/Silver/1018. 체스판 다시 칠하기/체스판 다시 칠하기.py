# 1018 체스판 다시 칠하기
N,M = map(int, input().split())

board = []
result = [[0]*(M-7) for _ in range(N-7)]

for _ in range(N):
    board.append(input())

for i in range(N-7):
    for j in range(M-7):
        count_1 = 0
        count_2 = 0
        for k in range(8):
            for l in range(4):
                if board[i+k][j + 2 * l + (k % 2)] == "B":
                    # board[i+k][j + 2 * l + (k % 2)] = "W"
                    count_1 += 1
                elif board[i+k][j + 2 * l + (k % 2)] == "W":
                    # board[i+k][j + 2 * l + (k % 2)] = "W"
                    count_2 += 1
                if board[i+k][j + 2 * l + ((k+1) % 2)] == "W":
                    # board[i+k][j + 2 * l + ((k+1) % 2)] = "B"
                    count_1 += 1
                elif board[i+k][j + 2 * l + ((k+1) % 2)] == "B":
                    # board[i+k][j + 2 * l + (k % 2)] = "W"
                    count_2 += 1

        result[i][j] = min(count_1, count_2)

print(min(map(min,result)))

        