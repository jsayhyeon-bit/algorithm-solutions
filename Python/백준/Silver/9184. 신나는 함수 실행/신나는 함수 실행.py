# 9184 신나는 함수 실행

board = [[[1] * 21 for _ in range(21)] for _ in range(21)]

for a in range(1, 21):
    for b in range(1, 21):
        for c in range(1, 21):
            if a < b < c:
                board[a][b][c] = board[a][b][c-1] + board[a][b-1][c-1] - board[a][b-1][c]
            else:
                board[a][b][c] =  board[a-1][b][c] + board[a-1][b-1][c] + board[a-1][b][c-1] - board[a-1][b-1][c-1]

def w(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return 1
    elif a > 20 or b > 20 or c > 20:
        return board[20][20][20]
    return board[a][b][c]

while True:
    a, b, c = map(int,input().split())
    if a == b == c == -1:
        break
    print(f"w({a}, {b}, {c}) = {w(a, b, c)}")
