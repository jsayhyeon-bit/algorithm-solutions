# 1780 종이의 개수
import sys

def paper(r, c, size):
    if size <= 1 :
        val = board[r][c]
        if val == -1:
            cnt[0] += 1
            return
        elif val == 0:
            cnt[1] += 1
            return
        elif val == 1:
            cnt[2] += 1
            return
    is_same = 1
    check = board[r][c]
    for i in range(r, r+size):
        for j in range(c, c+size):
            if check != board[i][j]:
                is_same = 0
    if not is_same:    # 같은 수로 안 되어있음
        for i in range(3):
            for j in range(3):
                paper(r+size//3*i, c+size//3*j, size//3) 
    else:   # 같은 수로 되어있음
        cnt[check+1] += 1
        return 

N = int(input())
board = []
cnt = [0,0,0]
for _ in range(N):
    board.append(list(map(int, sys.stdin.readline().split())))
paper(0, 0, N)
print(cnt[0])
print(cnt[1])
print(cnt[2])