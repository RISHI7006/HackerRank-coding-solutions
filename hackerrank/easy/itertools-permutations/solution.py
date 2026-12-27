from itertools import permutations

S, K = input().split()

for p in permutations(sorted(S), int(K)):
    print(''.join(p))
