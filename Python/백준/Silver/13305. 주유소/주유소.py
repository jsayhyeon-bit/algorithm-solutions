# 13305 주유소
N = int(input())
road = list(map(int, input().split()))
gascost = list(map(int, input().split()))

i = N-1
total = 0
while i > 0:
    target = gascost[:i]
    im = target.index(min(target))
    total += sum(road[im:i]) * min(target)
    i = im
print(total)
    