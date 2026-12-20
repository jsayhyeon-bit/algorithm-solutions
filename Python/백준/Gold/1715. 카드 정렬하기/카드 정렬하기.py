# 1715 카드 정렬하기
import sys
input = sys.stdin.readline
import heapq

N = int(input())
lst = [int(input()) for _ in range(N)]
heapq.heapify(lst)

total = 0 ; merge = 0
for i in range(len(lst)-1):
    merge = heapq.heappop(lst) + heapq.heappop(lst)
    total += merge
    lst.append(merge)
print(total)
        