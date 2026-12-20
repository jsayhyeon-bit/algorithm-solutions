# 25305 커트라인
N, k = map(int, input().split())
score = []
score = list(map(int, input().split()))
score.sort(reverse=True)
print(score[k-1])