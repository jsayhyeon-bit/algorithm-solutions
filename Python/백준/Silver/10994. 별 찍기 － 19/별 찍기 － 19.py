#  10994 별 찍기 19

def stars(lay):
    size = lay * 4 - 3
    if lay == 1:
        board[center][center] = "*"
        return 
    stars(lay-1)
    
    for i in range(center-2*(lay-1), center+2*(lay-1)+1):
        for j in range(center-2*(lay-1), center+2*(lay-1)+1):
            if i == center - 2*(lay-1) or i == center + 2*(lay-1):
                board[i][j] = "*"
            elif j == center - 2*(lay-1) or j == center + 2*(lay-1):
                board[i][j] = "*"
    return
    

N = int(input())
board = [[" "] * (4*N-3) for _ in range((4*N-3))]
center = (4*N-3) // 2 
stars(N)
for row in board:
    print("".join(row))