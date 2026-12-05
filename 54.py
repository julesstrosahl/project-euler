from collections import Counter


with open('p054_poker.txt') as f:
    lines = f.read().split('\n')[:-1]

ranks_map = {
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14
}
def rank_to_num(rank):
    return ranks_map[rank] if rank in ranks_map else int(rank)
lines = [[[rank_to_num(card[:-1]), card[-1:]] for card in line.split(" ")] for line in lines]
lines = [[line[:5], line[5:]] for line in lines]


def score_hand(hand):
    ranks = Counter(card[0] for card in hand)
    suits = set(card[1] for card in hand)
    is_flush = len(suits) == 1
    is_straight = len(ranks) == 5 and min(ranks.keys()) == max(ranks.keys()) - 4
    max_oak = max(ranks.values())
    if is_flush and all(rank in ranks for rank in range(10,15)):
        return 10, hand, []
    if is_flush and is_straight:
        return 9, hand, []
    if max_oak >= 4:
        this_rank = None
        other_rank = None
        for rank, count in ranks.items():
            if count >= 4:
                this_rank = rank
            if count != 4:
                other_rank = rank
        return 8, [this_rank]*4,[other_rank]
    if max_oak == 3 and min(ranks.values()) == 2:
        return 7, hand, []
    if is_flush:
        return 6, hand, []
    if is_straight:
        return 5, hand, []
    if max_oak == 3:
        this_rank = None
        other_cards = []
        for rank, count in ranks.items():
            if count == 3:
                this_rank = rank
            if count != 3:
                other_cards.extend([rank]*count)
        return 4, [this_rank]*3, other_cards
    if Counter(ranks.values())[2] == 2:
        this_cards = []
        other_cards = []
        for rank, count in ranks.items():
            if count == 2:
                this_cards.extend([rank]*count)
            if count != 2:
                other_cards.extend([rank]*count)
        return 3, this_cards, other_cards
    if max_oak == 2:
        this_cards = []
        other_cards = []
        for rank, count in ranks.items():
            if count == 2:
                this_cards.extend([rank]*count)
            if count != 2:
                other_cards.extend([rank]*count)
        return 2, this_cards, other_cards
    max_rank = max(ranks.keys())
    this_cards = []
    other_cards = []
    for rank, count in ranks.items():
        if rank == max_rank:
            this_cards.extend([rank]*count)
        else:
            other_cards.extend([rank]*count)
    return 1, this_cards, other_cards

def compare_cards(cardsa, cardsb):
    cardsa = sorted(cardsa, reverse=True)
    cardsb = sorted(cardsb, reverse=True)
    for i in range(len(cardsa)):
        a = cardsa[i]
        b = cardsb[i]
        if a == b:
            continue
        if a > b:
            return 1
        else:
            return -1
    return 0
    
ans = 0
for line in lines:
    handa, handb = line
    scorea, thisa, othera, = score_hand(handa)
    scoreb, thisb, otherb = score_hand(handb)
    if scorea > scoreb:
        ans += 1
    elif scorea == scoreb:
        comp_this = compare_cards(thisa,thisb)
        if comp_this != 0:
            if comp_this > 0:
                ans += 1
            continue
        comp_other = compare_cards(othera,otherb)
        if comp_other != 0:
            if comp_other > 0:
                ans += 1
            continue
        print("Tie")

print(ans)