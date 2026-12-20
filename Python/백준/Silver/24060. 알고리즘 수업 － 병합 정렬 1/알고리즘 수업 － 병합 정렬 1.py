# 24060 알고리즘 수업 - 병합 정렬 1
import sys
count = 0   # 초기화는 필수
def merge_sort(a, p ,r):
    if (p < r):
        q = (p+r) // 2
        merge_sort(a, p, q)
        merge_sort(a, q+1, r)
        merge(a, p, q, r)

    
def merge(a, p, q, r):
    global count
    i = p; j = q+1
    merged = []
    while i <= q and j <= r:
        if a[i] <= a[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(a[j])
            j += 1
    while i <= q:
        merged.append(a[i])
        i += 1
    while j <= r:
        merged.append(a[j])
        j += 1
    i = p; t = 0;
    while i <= r:
        count += 1
        a[i] = merged[t]
        if count == K:
            print(a[i])
            sys.exit()
        i += 1
        t += 1

N, K = map(int,input().split())
a = list(map(int, input().split()))
merge_sort(a, 0, N-1)
print(-1)