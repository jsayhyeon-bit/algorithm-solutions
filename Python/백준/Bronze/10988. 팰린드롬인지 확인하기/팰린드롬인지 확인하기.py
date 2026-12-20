# 팰린드롬인지 확인하기
word = list(input())
data = []
for i in range(len(word)):
    data.append(word[len(word)-i-1])
    # print(len(word))   3
    # print(word[len(word)-i-1] , end='')
if data == word:
    print(1)
else:
    print(0)