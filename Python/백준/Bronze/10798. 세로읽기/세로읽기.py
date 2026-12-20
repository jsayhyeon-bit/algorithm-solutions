# 10798 세로읽기

A = []
max = 1
for i in range(5):
    A.append(list(input()))


for k in range(5):
    if len(A[k]) > max:
        max = len(A[k])

for i in range(max):
    for j in range(5):
        if i+1 <= len(A[j]):    #i는 0부터, len은 1부터. 열>문자열 길이면 넘기기
            print(A[j][i], end='')
        else:
            print("",end='')
