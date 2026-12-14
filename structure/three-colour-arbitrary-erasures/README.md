# Arbitrarily many erasures in three-colour weak Schur distance codes

## Main result

Write [n]={1,...,n}. W is a weak three-word of length m: W_i=W_j=W_{i+j} is forbidden only for positive **distinct** i,j with i+j≤m. A track V has L indexed positions, of which at most h are blank. Its other symbols come from the same three labels. It is a distance code against W when, for occupied i<j with j−i≤m, we never have V_i=V_j=W_{j−i}. The indices are not compressed at blanks. Let J₃⁽ʰ⁾(m) be the maximum span L over the joint choices of W, blank sites and V. Identify solutions under simultaneous renaming of the three labels only, and normalize by order of first appearance in W.

For every integer **h≥1 and 9≤m≤13**,

    J₃⁽ʰ⁾(m) = 14h+13.

There are exactly 3^(h+2) normalized pairs attaining it. Set

    X_t = 011022t220110  for t=0,1,2.

W is the length-m prefix of one X, and V consists of h+1 independent choices of X separated by single blanks. All h+2 choices are free. In particular, the blanks are forced to be exactly 14,28,...,14h. The three words X are themselves exactly the normalized extremal **strong** Schur three-words on [13], where equal addends are also forbidden. Their classical three-solution enumeration is prior work (see [Heule, *Schur Number Five*, AAAI 2018](https://ojs.aaai.org/index.php/AAAI/article/view/12209)); the present result identifies them as the forced blocks in the erasure problem. The weak condition on W is not strengthened as a hypothesis.

For a single erasure the complete profile, allowing any blank position, is

    m = 1,...,8      unbounded
    m = 9,...,13     27
    m = 14,...,23    19
    m ≥ 24           no W.

Thus advancing from 13 to 14 lags costs eight track positions in the one-erasure problem. In the 14–23 range, every 39 consecutive track positions require at least four blanks. We do not claim the sharp arbitrary-h formula there.

## Proof

The following finite base checks have a short exhaustive verifier below. No SAT solver or external word table is used.

1. At m=9 and L=27 with one blank, precisely the 27 normalized pairs
   (prefix₉(X_s), X_t blank X_u) occur. This also proves that a blank-free track of length 27 is impossible: erasing its first position would contradict the forced position 14. At length 28 with at most one blank both overlapping 27-windows would require a blank at different positions. Thus 27 is the one-erasure upper bound. At every m=10,...,13 the same 27 pairs with the extended prefixes are valid. There is no freedom in extending the W symbols: for each d from 10 through 13 and each wrong candidate symbol, some two entries of V at gap d both have that symbol.
2. At m=9 there is no track of length 41 with at most two blanks and both its first 14 and last 14 positions occupied.
3. At m=14 no track of length 20 has at most one blank. It suffices to try a single blank: erasing a position of a full track preserves validity.

The first two checks also hold as upper restrictions for all larger m by truncating W. For a track with b actual blanks at positions u₁<...<u_b, adjoin u₀=0 and u_{b+1}=L+1, and put g_i=u_i−u_{i−1} for i=1,...,b+1. Each adjacent pair of gaps has sum at most 28: the open interval between the exterior marks is a one-blank track of length g_i+g_{i+1}−1. Equality forces both gaps to be 14 by the first check.

For a two-blank track of length 41 the three gaps sum to 42. Adjacent pair bounds force both outer gaps to be at least 14. If either equals 14 the opposite pair has sum 28, forcing all three to be 14. Otherwise both outer gaps are at least 15, contrary to check 2. No track of that length can have fewer than two blanks, and no length-42 track with at most two blanks can exist since its two length-41 windows would force incompatible blank positions. Applying this argument to every three consecutive gaps gives

    g_i+g_{i+1}+g_{i+2} ≤ 42,

with equality only for three 14s.

For b≥1 partition the b+1 gaps into adjacent pairs and, if necessary, one triple. The sum L+1 is at most 14(b+1). Equality forces every gap to be 14. Each consecutive pair then forces the displayed X-block structure and the prefix of W. If b=0 even 27 occupied positions are impossible. Consequently for at most h≥1 blanks the maximum can occur only with exactly h blanks. Conversely any adjacent two full X blocks separated by one blank pass every lag test through 13, and nonadjacent blocks have nearest entries at gap 16. This proves the construction and the full census. Distinct choices remain distinct already at the seventh symbol of each block or W. For the strong Schur interpretation the verifier enumerates all normalized 13-letter weak words and disallows the six possible doubled pairs. Each X has no strong extension at 14: the pairs (1,13), (2,12), (5,9) already block all three labels.

For m≤8 use a prefix of the weak two-word 00101110 and an arbitrarily long constant track on symbol 2. For m≥24 there is no weak three-word, checked directly. For 14≤m≤23 the third finite check gives the one-blank upper bound, and the following example at m=23 works after truncating W as needed:

    W = 00101110220222202212101
    V = 0-11102222022220111

Here "-" is the single blank. For the 39-position assertion, if there were at most three blanks, erase additional positions as needed to have exactly three. Each adjacent pair of the four gaps now has sum at most 20 by the one-blank bound 19. The total is 40, so the first and last pairs each sum to 20. The middle blank is forced at 20. Both halves of length 19 must themselves be one-blank optima at m=14 for the same W. The final finite check enumerates all such halves up to reversal and tests all 7,840 ordered joins for common W after reinstating both orientations. Every join violates some lag across the middle blank.

## Consequences

On an infinite track against any W of length 9 through 13, the upper density of occupied sites is at most 13/14, attained for each listed X-prefix W by repeating X blocks with single blanks, even when the choices of central symbol vary arbitrarily; no attainment is asserted for other W. This follows by applying the bound to each finite interval; no periodicity is inferred from density alone. For 14≤m≤23 the 39-window obstruction gives the upper density bound 35/39.

In a weak Schur colouring, if the first m≥9 multiples of d use at most three colours, take them as W and treat every other colour on a track as a blank. On signed tracks |r+dj| whose physical positions all belong to the word and with d not dividing 2r, index gap k yields a sum or difference dk of distinct physical points, with the smaller point not a multiple of d. Therefore the distance-code constraints apply. They also apply on one-sided positive tracks of any nonzero residue. In particular any 27-or-longer track needs at least floor(L/14) sites of the other colours. If m≥14, each 20-window needs at least two and each 39-window at least four. For 9≤m≤13 the lower bound at L=14h+13 is sharp on the induced set d[1,m] union (r+d[0,L−1]) for 1≤r<d with d not dividing 2r: the second-row sums are in neither occupied residue. Assign the blank sites a fourth colour. This assertion of sharpness concerns the induced set, not extension to the full ambient interval.

A separate exact application concerns a weak four-word with [a,2a] monochromatic, allowing at most one deleted site strictly after 2a. For 15≤a≤24 the maximum N is 2a+19. Differencing forces the first a−1 positions to avoid the block colour. Distinct sums of block members force the same on the first 20 occupied-or-deleted tail indices when [1,2a+20] is present. Thus m=a−1 and the one-blank bound applies. Conversely concatenate the witness W truncated to a−1, the block of a+1 copies of a new colour and the 19-position V. Low-low sums cannot reach the tail, and tail-tail sums exceed N. This does not give a full-word lower bound after restoring the deleted site.

## Reproducible finite checks

Run `node verify.js` with ordinary Node.js, no packages. The expected line is

    525 485469 27 525 724072 2856 837980 0 845807 158 18 7840

The routine weakWords generates every normalized W by sequential insertion, forbidding just the colours on distinct summand pairs already present at that sum. For one blank choose the first half of possible positions including the centre, since reversal is a symmetry. For each label and each position store as a bit mask the other positions barred in that same label by the prescribed W lag. The recursive search picks an unassigned position with fewest available choices and tries every legal symbol. All these position masks have fewer than 31 bits. In two() the chronological search instead remembers the last nine occupied-or-blank positions by three rolling masks; bit d−1 means a previous occurrence at distance d. Only these nine low bits are read, so discarding older bits is exact. The first and last 14 positions must not be blank. The optional early check stops with an error if even a single candidate reaches length 41. The final join check includes both orientations and only needs to inspect pairs crossing the central blank of two already valid halves.

A slower independent verifier (`node verify-sequential.js`) uses chronological placement and actual lag comparisons, without the fast verifier's bit masks or variable ordering. It regenerates the 525 and 2,856 normalized prefix catalogues, 27 forced patterns, and 7,840 failed 39-position joins.

**中文摘要：**在三色距离码中，只看 9–13 个距离时，任意允许 h 个空位（h≥1）的最大跨度恰为 14h+13；每个最优解的空位都必须间隔 14，所有块可完整分类。第 14 个距离使单空位的最大跨度从 27 降到 19。该结果不改变五色弱 Schur 数的界。

Keywords: three-colour weak Schur, arbitrary erasures, exact lag-code length, extremal block rigidity, 14h+13, strong Schur three-word, ordered joins.
