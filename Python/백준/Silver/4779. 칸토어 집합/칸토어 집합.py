# 4779 칸토어 집합
import sys

def cantour(N):
    if N == 0:
        return "-"
    temp = cantour(N-1)    
    return temp + " " * len(temp) + temp

for line in sys.stdin:
    N = int(line)
    print(cantour(N))