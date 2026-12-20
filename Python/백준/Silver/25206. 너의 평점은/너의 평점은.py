# 25206 너의 평점은
data = []
accualSc = []
cell = {"A+" : 4.5, "A0": 4.0, "B+"	: 3.5, "B0" : 3.0, "C+" : 2.5, "C0" : 2.0, "D+" : 1.5, "D0" : 1.0, "F" : 0.0}
for i in range(20):
    data.append(list(input().split()))

credits = 0
j = 0
while j < 20:
    if data[j][2] == "P":
        j += 1
    else:
        accualSc.append(float(data[j][1]) * cell[data[j][2]])
        credits += float(data[j][1])
        j += 1

print(sum(accualSc)/credits)
