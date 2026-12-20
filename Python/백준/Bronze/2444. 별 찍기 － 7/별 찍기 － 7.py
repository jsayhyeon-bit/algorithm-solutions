# 2444 별 찍기7
N = int(input())

for i in range(2*N-1):
    print(abs(N-1-i)*" ", end = "")
    print((-2*abs(i-N+1)+2*N-1)*"*", end = "")
    print()