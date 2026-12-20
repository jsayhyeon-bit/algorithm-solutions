# 1157 단어 공부
word = input().upper()
letters = []
nums = []


for ch in word:
    if ch not in letters:
        letters.append(ch)
        nums.append(word.count(ch))

top = max(nums)

if nums.count(top) > 1:
    print("?")
else:
    print(letters[nums.index(top)])
