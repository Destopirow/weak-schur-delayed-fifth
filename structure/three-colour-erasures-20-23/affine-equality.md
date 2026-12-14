# Exactly which erasure budgets attain the sharp affine bounds at lags 20–23?

Research note, 14 December 2026 · MSC 05D10, 11B75

**Abstract.** We classify the blank counts attaining equality in the sharp **unrounded** affine bounds for three-colour weak Schur distance tracks at lags 20–23. The possibilities are all multiples of five, zero only, six only, and all multiples of eight except eight, respectively. Explicit concatenation families prove the infinite attainments. Saturated counter states give finite certificates for the exclusions at lags 21 and 22.

**中文摘要。** 三色差距码在 20 至 23 阶达到最优仿射上界等号的空位数分别为：所有 5 的倍数、仅 0、仅 6、所有 8 的倍数但不含 8。这里是取整前的等号，并不等于给出了所有空位预算下的精确最大跨度。

Let W be a weak three-word on [m], disallowing W_i=W_j=W_{i+j} only for distinct positive addends. A track V of length L, with b actual blanks and otherwise the same three labels, disallows V_i=V_j=W_{j−i} for occupied i<j at lag j−i≤m. Blanks keep their places.

Use the [sharp affine erasure bounds](sharp-affine.md) verified separately in this same project. This note classifies equality in the unrounded inequalities pL−qb≤K of that result.

    lag m         (p,q,K)         all b for which equality is attainable
     20           (5,23,90)       0,5,10,15,... 
     21           (5,23,90)       0 only
     22           (7,26,124)      6 only
     23           (8,27,136)      0,16,24,32,...  (all multiples of 8 except 8)

Thus the 20- and 21-lag problems have identical sharp affine bounds yet differ on every positive possible equality budget. We do not classify equality after flooring the expression (qb+K)/p. For instance these results do not determine every J₃⁽ʰ⁾(m).

## Existence

The isolated finite witnesses in the upstream result give b=0 at m=20,21,23 and b=6 at m=22. At m=20 and m=23 the following unbounded families use the track A B^t C for each integer t≥1.

    m=20
    W=00111102222022201110
    A=01110
    B=2220222201110---0-1110-
    C=2202222201110

    m=23
    W=00101110220222202212101
    A=011122222221
    B=2101-0--0--0--0110-20220220
    C=2-0110--0--0--0-1012122222221110

For m=20 this gives (L,b)=(18+23t,5t). For m=23 it gives (44+27t,8+8t). In each case the repeated part B has length q>m and p blanks. Direct checks of A B C and B B suffice: every relevant pair lies within a block or crosses one adjoining boundary. In particular t=0 is **not** inferred by deleting the middle word. The m=23 length-44 candidate with eight blanks is actually impossible.

## Exclusion

The equality congruence qb≡−K (mod p) requires b≡0 (mod 5) for m=20,21, b≡6 (mod 7) for m=22, and b≡0 (mod 8) for m=23. Three finite checks finish the result.

1. At m=23 exclude a track of length 44 with at most eight blanks. Reverse if necessary so that its first 22 positions have at most four blanks. Search those positions, retaining every prohibition crossing the cut, and then search the other 22 with the entire remaining budget. The verifier branches on every unbarred colour and each allowed blank. The three normalized W require 53,341, 65,843 and 85,075 recursive visits.
2. At m=21 exclude score K at any b≥1.
3. At m=22 exclude score K at any b≥7. Together with the congruence this leaves just b=6.

For the last two tests augment the upstream transfer state with an exact saturated counter z=min(b,H), taking H=1 or 7 respectively. A blank replaces z by min(z+1,H); an occupied symbol leaves it alone. This tag is part of the exact key, not a worklist round number. Two prefixes with the same tag still have equal tags after appending any common legal suffix. Thus attainment above the chosen threshold is preserved by higher-score substitution.

**Nonnegative, not positive.** Any equality word has all prefix scores nonnegative: deleting a negative-score prefix would leave a legal suffix scoring strictly above the verified upper bound K. Zero prefix scores must be retained. The worklist checks for score K with z=H, and treats any score above K as an error. A prefix of score K with z<H is *not* an error and may be extended.

As before, bit d−1 of a colour mask marks a forbidden future letter at offset d. Appending a blank shifts all masks right; appending an unbarred colour also inserts all its lag bits. For mandatory blank offsets d_j in increasing order, put v_j=S+p d_j−q(j−1), where S is the current score. The maximum score before the j-th such blank, since the preceding mandatory one, is bounded by v_j−p. If this is at least K, stop the lookahead without pruning. Otherwise a negative upper bound v_j−q at that mandatory blank excludes the branch, as no earlier endpoint could have reached K and a negative prefix is impossible.

Use the same monotone worklist rule as for the affine bound. The maximum recorded score for each mask-and-tag key is attained by an actual legal prefix. On first insertion and every strict improvement queue the key for the next round, suppressing duplicates within that queue. Queued items read their latest scores. Every final score is expanded before exhaustion. Following a hypothetical equality word from blank to blank, each final record along it is at least as high as the required prefix score. Higher scores preserve suffix legality and the tag threshold, and cannot overshoot K by the upstream theorem. The nonnegative lookahead permits this continuation. Its final score and tag would therefore trigger an error. Finite key space and integer scores in [0,K] ensure termination; storage exhaustion is an error, not an exclusion.

## Verification

Run `node verify-affine-equality.js` ([source](verify-affine-equality.js)) in Node.js, without external packages. The first output contains rows (lag, normalized W, distinct emitted keys summed over W, occupied-recursion visits summed over W, largest queue, largest number of expanded rounds). The second is the list of length-44 visit counts. Expected:

    [[[21,151,1939379,8057966,11183,12],[22,32,2702590,9585872,47854,44]],[53341,65843,85075]]

## Independent checks

A separate FIFO search used the saturated tag but no mandatory-blank lookahead. It examined all 151 lag-21 and 32 lag-22 normalized words, explicitly retaining noninitial zero-score states, and found no forbidden equality. The pumping checks used the literal lag rules at both seams. A separate unsplit sequential search also excluded length 44 at lag 23 and budget eight.
