# 11729 하노이 탑 이동 순서
def hanoi(n,start, end):
    if n <= 1:
        result.append(str(start) + " " + str(end))
        return
    temp = 6-start-end
    hanoi(n-1, start, temp)  # 윗더미를 보조 고리에 보낸다
    result.append((str(start) + " " + str(end)))    # 바닥을 목적지로 보낸다
    hanoi(n-1, temp, end)    # 보조

        

# 하노이는 뭘 줘야할까? [1 1, 2 1]
N = int(input())
result = []
hanoi(N, 1, 3)
ans = len(result)
print(ans)
for x in result:
    print(x)

