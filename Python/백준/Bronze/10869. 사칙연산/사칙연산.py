A, B = map(int, input().split())
sum = A + B 
diff = A - B
mult = A * B
div = int(A / B)
mod = A % B

ans = list([sum, diff, mult, div, mod])
for i in ans:
    print(i)