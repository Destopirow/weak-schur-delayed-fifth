# Sharp affine erasure bounds and exact infinite densities at three-colour lags 20 through 23

Research note, 14 December 2026 · MSC 05D10, 11B75

**Abstract.** We give optimal affine bounds on the span of three-colour weak Schur distance tracks with blanks at lag lengths 20 through 23. Their exact limiting occupied densities are respectively 18/23, 18/23, 19/26, and 19/27. A finite-state dominance certificate proves the upper bounds for all lengths, without setting a blank-count horizon. Explicit periodic tracks and finite tracks show the rates and intercepts are optimal. The result extends the [exact finite table for four to eight blanks](README.md); it does not determine the optimum at each larger budget or improve the global bound on WS(5).

**中文摘要。** 三色差距码允许擦除空位时，20、21、22、23 阶的最大占位密度分别为 18/23、18/23、19/26、19/27。上界对任意长度、任意空位数成立，并且斜率和常数项都最优；这不是五色弱 Schur 数的新数值界。

**Keywords:** weak Schur distance codes, three-colour erasures, exact occupied density, optimal affine upper bound, finite-state certificate, periodic witnesses, lags 20–23.

## Theorem

A weak three-word W on [m] forbids W_i=W_j=W_{i+j} for **distinct** positive i,j with i+j≤m. A track V is a word of length L over the same three letters and a blank symbol. For occupied i<j with j−i≤m require that V_i=V_j=W_{j−i} never holds. Blanks do not compress the indexing. Let b be the actual number of blanks, and J₃⁽ʰ⁾(m) the largest possible span with at most h blanks. Write ρ(m) for the supremum of upper occupied densities on infinite tracks, allowing all such W.

For every finite track the following sharp inequalities hold:

    m=20 or 21      5L − 23b ≤  90       ρ(m) = 18/23
    m=22            7L − 26b ≤ 124       ρ(m) = 19/26
    m=23            8L − 27b ≤ 136       ρ(m) = 19/27.

More precisely, write each inequality as pL−qb≤K. The coefficient q/p is the smallest slope permitting any uniform finite bound L≤(q/p)b+C, and K/p is the smallest constant term at that slope. Consequently J₃⁽ʰ⁾(m)≤floor((qh+K)/p) and J₃⁽ʰ⁾(m)/h tends to q/p as h tends to infinity. The affine bounds are **not** a claim of pointwise equality for every budget h, nor do they give counts of extremal words. The [equality supplement](affine-equality.md) classifies the budgets attaining equality in the unrounded affine inequality. These are distance-code results, not numerical bounds on WS(5).

## Sharpness

Here are exact constant-term witnesses, using the lag-21 word also at lag 20 after truncation. A dash denotes one blank.

    m=21 W=001011120222202221110     V=011120222222021110
    m=22 W=0010111220222222021110    V=1110222222021110--0--0--0111202222220111
    m=23 W=00101110220222202212101   V=01102202222220111

Their (L,b) are (18,0), (40,6), (17,0), respectively. For the slope and density use the following infinite repetitions, again truncating the first W for m=20:

    m=21 W=001101210222022201110     period=01110222022201110--0---
    m=22 W=0010111220222222021110    period=-0111222222220--0111-0--0-
    m=23 W=00101110220222202212101   period=-0110-202202202-0-101-0--0-

Each period has length q and exactly p blanks. Since q>m, checking two periods proves legality for all repetitions. Arbitrarily many periods rule out any smaller slope, and a budget h allows floor(h/p) complete periods. Conversely the finite inequalities on all intervals give upper occupied density at most 1−p/q. No external lower-bound table is used.

## A finite-state certificate for all lengths

The lag-21 upper bound follows from the lag-20 bound by taking the prefix of W. For the three remaining cases fix W, p, q, K. Use the score

    S(V) = p·length(V) − q·number of blanks(V).

Scores add under concatenation. The search decides whether **any** finite track can exceed K. It need not preserve an individual length or a prescribed number of blanks.

### Exact future state

For a prefix of length t store three m-bit masks A_c. Bit d−1, for 1≤d≤m, is set exactly when a previously occupied site of colour c forbids putting c at t+d. These masks contain all constraints from the past to any future extension: pairs entirely in the prefix have already been checked, crossing pairs use precisely the recorded prohibitions, and the suffix's internal tests depend only on its own letters and W. Equality of the three masks is therefore an equivalence for all future legality, including blanks and stopping immediately.

Let M_c have bit d−1 set when W_d=c. Appending a blank shifts each mask one bit right and changes the score by p−q. Appending c is legal when the low bit of A_c is clear; it shifts all masks right, then takes the union of the new A_c with M_c, and adds p to the score. The initial state consists of three zero masks and score zero.

### Positive prefixes and a monotone worklist

If any violating track exists, choose one with the fewest blanks. Every nonempty prefix has positive score. A nonpositive prefix must contain a blank; removing it leaves a valid contiguous suffix of score greater than K with fewer blanks. Thus it suffices to detect a violation having all nonempty prefix scores positive. This is the only use of a minimum blank count.

Start at the empty prefix. From each work item, try every permitted sequence of occupied letters, including the empty sequence. At every visited prefix test S>K, including before the next blank. Whenever appending a blank would leave positive score, emit the resulting state and score. This covers arbitrary initial and final runs, consecutive blanks and the case of no blank. An occupied-only recursion either encounters a prohibition or exceeds K after finitely many steps.

For each exact mask triple keep the greatest emitted score so far. Every stored score is attained by some actual legal prefix, by induction from the empty start and the exact transition formulas. When a record is first set or strictly raised, queue its key for the next worklist round, once per key in that round. Expand a queued key at its **latest** score, not a snapshot from the time of insertion. An improvement may be seen by an as-yet-unexpanded item of the current round, and the key is still queued again for the next round. The variable called layer in the verifier is a queue stamp, **not** the number of blanks of the prefix represented by a record.

An equal or greater score at the same mask triple dominates for this test: appending the identical suffix is legal and adds the same amount to the score. In particular every remaining prefix score stays positive whenever it was positive on the discarded path, and an endpoint exceeding K still exceeds K. No ordering of the blank counts, no congruence class and no period assumption is needed. This substitution need not preserve the span or the number of blanks. It is precisely why this is a certificate for a score inequality rather than an exact budget-by-budget profile.

### Optional forced-blank lookahead used in the verifier

The intersection of the three masks gives certain mandatory blank positions in the future, because past prohibitions at those offsets cannot be undone. Order these offsets d₁<d₂<... . At the current score S put

    v_j = S + p d_j − q(j−1).

Until just before d_j, after the previous mandatory site if any, the score is at most v_j−p. Through d_j it is at most v_j−q. If the former exceeds K, **stop this lookahead without pruning**, since an earlier endpoint has not been excluded. Otherwise, if the latter is nonpositive, prune: no endpoint before d_j can violate the inequality, by the preceding comparisons, and reaching d_j would give a nonpositive prefix. If neither condition holds continue to the next mandatory site. This test imposes no condition on a site beyond a possible earlier endpoint.

### Completeness and stopping

Every emitted score is a positive integer at most K, and a record changes only by strict improvement. Since the mask space is finite, the procedure either exposes a violation or exhausts the frontier. At exhaustion every final record has been expanded at its final score: its last improvement guaranteed an expansion in the following round.

For a direct completeness argument, follow a hypothetical violating track with positive nonempty prefix scores, cutting just after each blank. At the start the initial expansion has score zero. Inductively assume the final record at a cut is at least the score of the track there. During an expansion at that final score, replay the next occupied run from the track and then, if present, its next blank. The continuation is legal, has positive subsequent prefix scores and still ends above K if carried through to the end of the track. The forced-blank test cannot prune it. Thus either a violation is already detected, or the next cut has a final record at least as high as the corresponding track score. After the last cut the terminal occupied run forces detection. This proves that exhaustion without an error excludes every violation.

The verifier below reaches an empty frontier for every normalized W. It uses no empirical search horizon. Space exhaustion and any score violation are errors, never successful outcomes.

## Reproduction

Run `node verify-sharp-affine.js` ([source](verify-sharp-affine.js)) in Node.js without external packages. The lag-word recursion normalizes by first appearance and bars precisely colours forming a pair of distinct preceding addends. The verifier checks both the witnesses and the complete transfer searches. The open-addressed hash table compares all three masks exactly; the hash only locates the first candidate bucket. The expected rows list lag, normalized W count, sum of distinct emitted states over W, sum of occupied-recursion visits, maximum worklist width, and maximum number of expanded rounds (including the initial one):

    20   357   3540915   15695849    8815   19
    22    32   1774212    6643569   32214   44
    23     3    781371    3256632   55808   49

The round counts describe the worklist only, not upper bounds on the number of blanks allowed in the theorem.

## Independent checks

An independent single-queue implementation used the high bit for the next site, the reverse mask orientation, no mandatory-blank lookahead, and direct checks of residues on each periodic witness. For the 357, 32, and 3 normalized words at lengths 20, 22, and 23, respectively, its maximum scores were 90, 124, and 136. A separate replay also disabled lookahead and expanded snapshot scores in each round. Both found no excess score.
