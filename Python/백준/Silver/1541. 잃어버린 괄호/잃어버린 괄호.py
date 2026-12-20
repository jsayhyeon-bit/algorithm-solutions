# 1541 잃어버린 괄호

eq = "0"+input()
pin = -1
total = 0

eq = eq.split("-")
for i, chunk in enumerate(eq):
    chunk = chunk.split("+")
    if i == 0:
        total += sum(map(int, chunk))
    else:
        total -= sum(map(int, chunk))
print(total)