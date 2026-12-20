a, b ,c = map(int, input().split())

if a == b:
    if b == c:
        prize = 10000 + a * 1000
    else:
        prize = 1000 + a*100
else:
    if b == c:
        prize = 1000 + c*100
    elif a == c:
         prize = 1000 + c*100
    else:
        prize = max(a, b, c) * 100

print(prize)
