H, M = map(int, input().split())
dt = int(input())

tt = 60*H + M

NH = (tt + dt) // 60
NM = (tt + dt) % 60

if NH > 23:
    NH = NH - 24

print(NH, NM)
