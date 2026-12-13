"""Construct and directly check the monochromatic-odds length-133 witness."""
from itertools import combinations
K=5
def var(a, c):
    return K * (a - 1) + c + 1

def witness():
    # The 66-element seed is Example 1 of the INTEGERS paper
    # "Lower bounds on the weak Schur numbers", https://emis.de/ft/19386.
    groups = [
        {1, 2, 4, 8, 11, 22, 25, 50, 63},
        {3, 19, 21, 23, *range(5, 8), *range(51, 54), *range(64, 67)},
        {9, 10, 20, *range(12, 19), *range(54, 63)},
        {24, *range(26, 50)},
    ]
    evens = {x*2: c for c, part in enumerate(groups, 1) for x in part}
    assert len(evens) == sum(map(len, groups)) == 66
    result = tuple(0 if i%2 else evens[i] for i in range(1, 134))
    assert len(set(result)) == 5 and set(result[::2]) == {0}
    for a, b in combinations(range(1, 134), 2):
        if a+b <= 133:
            assert not result[a-1] == result[b-1] == result[a+b-1]
    return ''.join(map(str, result))

