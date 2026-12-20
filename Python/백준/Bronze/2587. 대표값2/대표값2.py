#2587 대표값2
data = []
for i in range(5):
    data.append(int(input()))

data.sort()
mid = len(data) // 2
avg = sum(data) / 5
print(int(avg))
print(data[mid])
 