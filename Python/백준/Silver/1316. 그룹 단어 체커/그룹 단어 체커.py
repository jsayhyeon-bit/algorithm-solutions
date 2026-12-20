# 1316 그룹 단어 체커
N = int(input())
data = []
for i in range(N):
    data.append(input())

discount = 0
for word in data:
    letters = []
    for i in range(len(word)):
        if word[i] in letters:
            discount += 1
            break   
        if i < len(word)-1:
            if word[i] != word[i+1]:
                letters.append(word[i])

print(N-discount)

                
