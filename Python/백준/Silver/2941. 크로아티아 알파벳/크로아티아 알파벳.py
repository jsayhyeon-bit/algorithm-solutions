# 2941 크로아티아 알파벳
word = input()

for alpha in ["c=", "c-", "dz=", "d-", "lj", "nj", "s=", "z="]:
    word = word.replace(alpha, "*")

print(len(word))
        