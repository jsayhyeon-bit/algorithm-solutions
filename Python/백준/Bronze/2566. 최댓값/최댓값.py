# 2566 최댓값

A = []
max = 0
x = 1
y = 1
for i in range(9):
    A.append(list(map(int, input().split())))

for i in range(9):
    for j in range(9):
        if max < A[i][j]:
            max = A[i][j]
            x = i+1
            y = j+1


print(max)
print(x,y)
