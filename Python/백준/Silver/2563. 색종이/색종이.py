# 2563 색종이
n = int(input())

pos = [list(map(int, input().split())) for i in range(n)]   #list comprehension
#print(pos)

board = [[0 for j in range(100)] for i in range(100)]   #초기화

for k in range(n):
    for i in range(10):
        for j in range(10):
            board[pos[k][0]+i][pos[k][1]+j] = 1 #1로 바꾸기 좌표계와 행렬 표기의 관계를 정리

sum = 0
for i in range(100):
    sum += board[i].count(1)
print(sum)

# for k in range(n):
#     for i in range(10):
#         for j in range(10):
#             board[99 - pos[k][0]-i][pos[k][1]+j] = 1 #1로 바꾸기 좌표계와 행렬 표기의 관계를 정리

# for i in range(100):
#     for j in range(100):
#         print(board[i][j], end='')
#     print()