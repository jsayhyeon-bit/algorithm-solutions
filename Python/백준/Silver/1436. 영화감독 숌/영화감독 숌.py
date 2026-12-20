N = int(input())
dev = []
count = 666

while len(dev) <= N:
    for i in range(len(str(count))-2):
        if str(count)[i:i+3] == "666":
           dev.append(count)
           break
    count += 1
print(dev[N-1])
