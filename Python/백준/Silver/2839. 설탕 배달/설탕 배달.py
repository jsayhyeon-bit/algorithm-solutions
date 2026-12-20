# 2839 설탕 배달
N = int(input())
if N == 4 or N == 7:
    print(-1)
else:
    max_5 = N // 5
    bags = [] 
    for i in range(max_5, -1, -1):
        j = 0
        est = 0
        while est < N: 
            est =  3 * j + 5 * i
            if est == N:
                bags.append(j+i)
                break
            j += 1
    print(min(bags))