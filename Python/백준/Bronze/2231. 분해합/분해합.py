# 2231 분해합
N = int(input())
start = max(1, N - len(str(N)) * 9)
# 생성자의 조건 : 자릿수가 6 이하이므로 자릿수합은 45 이하. 
for gen in range(start, N):
    digit_sum = sum(map(int, str(gen)))
    if gen + digit_sum == N:
        ans = gen
        print(ans)
        break
else: 
    print(0)

    