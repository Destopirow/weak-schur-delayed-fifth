"""Direct verification of a length-44 realization of the three-shift shape."""
from itertools import combinations

WORD = "00101110220222222232333333333343444444444444"
X = (0,1,3,4,5,6,7,8,9,11)
STARTS = tuple(9+x for x in X)
OFFSETS = (0,12,24)
OLD = (2,3,4)

def main():
    chi = dict(enumerate(map(int, WORD),1))
    assert len(chi)==44
    for a,b in combinations(chi,2):
        assert not (chi[a]==chi[b]==chi.get(a+b))
    assert {x for x in range(1,45-24) if tuple(chi[x+s] for s in OFFSETS)==OLD}==set(STARTS)
    exceptional = [(x,y,chi[y-x]) for x,y in combinations(X,2) if chi[y-x] in OLD]
    assert exceptional==[(0,9,2),(1,11,2)]
    print('verified',len(chi),'positions;',len(STARTS),'starts;',exceptional)

if __name__=='__main__': main()
