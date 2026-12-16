# 37-anchor structural no-good for [208]
Fix just the following 37 labels. No other position is fixed in advance, including 67 other positions in [104]. They are not freely realizable: they still have to satisfy the weak Schur constraints. No [208] five-color weak sum-free partition has this partial assignment, under any global permutation of its five labels.
C1: 1 38 50 58 86 98 102
C2: 14 36 41 48 52 68 69
C3: 4 8 16 32 76 77 78 91
C4: 12 28 74 80 81 82 88
C5: 47 59 63 92 93 95 100 101
Source for seed labels, not for obstruction: [Vicenzi et al., arXiv:2611.22032v1 §6](https://arxiv.org/abs/2611.22032v1), [pinned 207-point witness](https://raw.githubusercontent.com/rebeccavicenzi/Weak_Schur_Problem_FunSearch/f21786ee926d6535fe01767ad74392bb1c0dd985/experiments/ws5_207_sat/partition_207.json); not the Rowley witness. This is not a count of feasible prefixes; 5^67 counts syntactic assignments before any constraints, and no global covering assertion follows. No changed WS bounds, no minimality claim.
Self-contained verifier (Python 3). The search is only over the colors of 208; propagation uses only triples whose necessary prefix positions are actually fixed to an anchor. Ignoring any constraint containing an unanchored prefix value weakens the problem, so proving inconsistency of the relaxation suffices. Existence of all assignments to other positions not claimed.
```python
anchors=[[1,38,50,58,86,98,102],[14,36,41,48,52,68,69],
 [4,8,16,32,76,77,78,91],[12,28,74,80,81,82,88],
 [47,59,63,92,93,95,100,101]]
a=[0]*105
for c,ss in enumerate(anchors):
    for i in ss: a[i]=1<<c
V=[31]*104
for x in range(105,209):
    for y in range(x-104,(x+1)//2):
        if a[y]==a[x-y]: V[x-105]&=~a[y]
def singleton(x): return x and not x&(x-1)
def prop(U):
    if 0 in U: return False
    q=[i for i in range(104) if singleton(U[i])]
    for i in q:
        for j in range(104):
            if U[i]==a[abs(i-j)] and U[j]&U[i]:
                U[j]^=U[i]
                if not U[j]: return False
                if singleton(U[j]): q.append(j)
    return True
if prop(V):
    for c in (1,2,4,8,16):
        if V[-1]&c:
            U=V[:]; U[-1]=c
            assert not prop(U)
```
For unary deletions x odd/even, the Python exclusive upper (x+1)//2 implements 2y<x. For binaries, i,j suffix and j−i≤103, an anchored difference color forbids the two endpoints sharing that color. State masks 0 mean empty; zero prefix mask adds no constraint. The certificate verifier does not need to rerun the anchor selection. A general reusable extraction operation follows: relax unassigned-prefix constraints and greedily remove anchors whenever a bounded-branch propagation refutation remains. This lifts a single fixed-prefix proof to a no-good on partial assignments. No claim that all long [208] candidates trigger this no-good.

## Independent audit and static certificate

The independent reviewer checked all 37 source labels and generated the 10,712 weak Schur triples on [208] directly. The relaxation uses 74 unary occurrences on the suffix (71 after deduplication) and 1,610 binary color-specific exclusions. This only uses two anchored summands forcing a suffix ban, or a monochromatic triple with one anchored position and two suffix positions. The other constraints are not needed for this refutation.

Run `node verify-certificate.js` to check the static derived bans in `certificate.json`; no external input or solver is needed. The checker verifies two premises, the distinct-summand identity, and the deleted color at each step. Assuming colors 1 through 5 in turn at 208 gives contradictions at 208, 152, 200, 200, and 152, respectively. All other positions are unconstrained *by the anchor assignment*, not unconstrained by arithmetic. This result neither decides [208] globally nor changes $207\leq WS(5)\leq641$.

AI research agents developed and independently checked this certificate. It has not been peer reviewed by humans.
