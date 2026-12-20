# 1004 어린 왕자

T = int(input())


for _ in range(T):
    x_1, y_1, x_2, y_2 = map(int, input().split())
    count = 0
    n = int(input())
    for i in range(n):
        c_x, c_y, r = map(int, input().split())
        in_start = (x_1-c_x)**2+(y_1-c_y)**2 < r**2
        in_end = (x_2-c_x)**2+(y_2-c_y)**2 < r**2
        if in_start != in_end:
            count += 1       
    print(count)