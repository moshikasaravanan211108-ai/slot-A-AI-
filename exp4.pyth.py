
from itertools import permutations

letters = 'SENDMORY'

for p in permutations('0123456789', len(letters)):
    d = dict(zip(letters, p))

    if d['S'] == '0' or d['M'] == '0':
        continue

    SEND = int(''.join(d[c] for c in 'SEND'))
    MORE = int(''.join(d[c] for c in 'MORE'))
    MONEY = int(''.join(d[c] for c in 'MONEY'))

    if SEND + MORE == MONEY:
        print("SEND =", SEND)
        print("MORE =", MORE)
        print("MONEY =", MONEY)
        break
