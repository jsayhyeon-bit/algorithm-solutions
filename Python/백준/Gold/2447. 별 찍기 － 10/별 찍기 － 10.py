def stars(r, c, size):
    if size == 1:
        board[r][c] = "*"
        return 
    s = size // 3
    
    for i in range(3):
        for j in range(3):
            if i == 1 and j == 1:
                continue
            stars(r+i*s, c+j*s, s)

N = int(input())
board = [[" "] * N for _ in range(N)]
stars(0, 0, N)
for row in board:
    print("".join(row))