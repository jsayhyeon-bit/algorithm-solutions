H, M = map(int, input().split())
if M - 45 >= 0:
    print(H, M-45)
elif H-1 < 0:
    print(H+23, M+15)
else:
    print(H-1, M+15)