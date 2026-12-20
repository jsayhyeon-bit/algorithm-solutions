# 2798 블랙잭
N, M = map(int,input().split())
cards = list(map(int,input().split()))

best = 0
for card_1 in range(len(cards)-2):
    for card_2 in range(card_1 + 1, len(cards)-1):
        for card_3 in range(card_2 + 1 , len(cards)):
            val = cards[card_1] + cards[card_2] + cards[card_3]
            if val <= M and val > best:
                best = val
            else:
                continue
print(best)
