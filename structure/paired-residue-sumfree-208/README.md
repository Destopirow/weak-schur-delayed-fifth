# Paired residues in a 208-term weak Schur colouring

Let [208] have a weak five-colouring with two of its names designated ordinary and the other three special. Fix d in {21,22,23}. Suppose **all multiples of d** are special. Form P from the nonzero residues whose entire physical signed pair of residues ±r modulo d is special, taking only 1≤r<d/2 and putting both r and d−r into P. In particular do not put the even half-period into P. Then P is strongly sum-free in Z/dZ, including the equal-addend modular prohibition.

**中文摘要。** 对假设存在的长度 208 五色弱 Schur 染色，当模数 $d=21,22,23$ 的全部倍数只用指定三色时，完整落在这三色中的非自反成对余类 $\pm r$ 必构成模 $d$ 强无和集，即连模加倍也禁止。无须任何颜色类具有周期性；这项结构限制不改变 $207\le WS(5)\le641$，也不排除任意长度 208 染色。

No assumption of periodicity is made about any colour class. If P is nonempty, the multiples word W and the widths of its paired rows must additionally obey the distance-code constraints below. For a fixed weak W, strong modular sum-freeness of P is conversely sufficient for the absence of extra constraints between different fully paired rows: arbitrary compatible row words give a valid special colouring of the partial domain comprising the multiples and those signed rows. This does not complete the other residues or show that any [208] colouring exists.

## 1. Exactly the small tables needed

The multiples of d give a weak three-word W of length 9 under division by d. For each r chosen above put its signed row in order |r+dj|. For opposite signs a lag k gives the sum kd of distinct sites; for like signs it gives the positive difference, distinct from the smaller site which is not a multiple of d. Thus these are the three-colour distance-track conditions with W. The signed row lengths are 19 or 20 at d=21, 19 at d=22, and 18 or 19 at d=23.

If there is any paired row, normalize the labels of W by order of first appearance. Exactly these three W can support even a length-18 row:

    W0 = 001011102
    W1 = 001011120
    W2 = 001111022

Only W0 can support length 19 or 20. The following table gives all allowed six-letter central projections at j=−3,−2,−1,0,1,2. The column “start” is the zero-based offset in the full track word, so the length-20 entry is correctly shifted by one.

    W   length  start  allowed projections
    W0     18     6    022220 022222 122202 202202 202221 202222
                       220222 222022 222202 222220 222222
    W0     19     6    022222 122202 220222 222022 222202
    W0     20     7    220222 222022
    W1     18     6    022022 022220 220220 220222 222022 222222
    W2     18     6    220222 222022 222222

These small tables can be checked without a solver: generate the length-9 weak W in first-appearance order (525), and for each target track length assign a site with the fewest available colours and try all available colours. Assigning c forbids c at a partner site precisely when W at the connecting lag equals c. Collect the six positions in the table for each full legal track. There are no other length-19 or length-20 cases.

Write ̅x=d−x for the opposing residue in [1,d−1]. For x∈P put L(x)=χ(x), H(x)=χ(x+d), T(x)=χ(x+2d). In the projection for positive r the six letters are

    T(̅r), H(̅r), L(̅r), L(r), H(r), T(r).

The table gives three immediate local rules.

1. L and H for both residues take only 0 or 2. If L(x)=0, then L(̅x),H(x),H(̅x),T(x) are all 2.
2. Under W0, if either low value is 0, then **both** top values are 2.
3. If H(x)=H(̅x)=0 then the projection must be 202202, possible only under W0. Both low and both top values are then 2.

## 2. Three distinct signed pairs cannot be related by a modular sum

Suppose r+s=t modulo d among P and the three opposite-residue pairs are distinct. Negate all residues if necessary to arrange r+s=t as a positive integer equality in [1,d−1]. Then also r+̅t=̅s and s+̅t=̅r. All sums below have distinct physical addends: the two different signed pairs give unequal low sites, and adding d to one low site makes it higher than any low site.

* If L(r)=L(s)=0, then L(t)=2 and L,H at both opposite residues ̅r,̅s are 2, as is H(r). The equality (r+d)+̅t=̅s+d forces L(̅t)=0; hence H(̅t)=2. Now ̅r+̅s=d+̅t is monochromatic 2, a contradiction.
* If one low is 0 and the other 2, say L(r)=0,L(s)=2, then L(̅r)=H(̅r)=2. First use s+̅t=̅r to force L(̅t)=0, then s+(̅t+d)=̅r+d is monochromatic 2.
* If both lows are 2, then L(t)=0 and H(t)=L(̅t)=2. The equalities r+̅t=̅s and s+̅t=̅r force L(̅s)=L(̅r)=0 and thus H(r)=2. Now (r+d)+s=t+d is monochromatic 2.

## 3. Modular doubling is also impossible

If the modular sum uses fewer than three signed pairs, it reduces to a modular doubling in P. In fact opposite addends give zero, never in P; equal addends give a doubling; and if the output is the opposite of an input, rearrange x+y=̅x modulo d to x+x=̅y. By symmetry of P, choose the base r<d/2, and write t=2r. First assume t≠̅r.

* If L(r)=0, we have H(r)=L(̅r)=H(̅r)=2. Using (r+d)+̅t=̅r+d forces L(̅t)=0, so T(̅t)=2. Then ̅r+(̅r+d)=̅t+2d is monochromatic 2.
* If L(r)=H(r)=2, use r+(r+d)=t+d to force H(t)=0, hence both L(t) and L(̅t) are 2 by rule 1. Now r+̅t=̅r forces L(̅r)=0, so H(̅r)=2 and (r+d)+̅t=̅r+d gives a contradiction.
* If L(r)=2,H(r)=0, then L(̅r)=2 by rule 1. From r+̅t=̅r obtain L(̅t)=0 and hence H(̅t)=2. The lifted equality r+(̅t+d)=̅r+d forces H(̅r)=0. The two high zeroes trigger rule 3: W0 holds and T(r)=2. Rule 2 on the low zero of ̅t gives T(t)=2. Now r+(r+2d)=t+2d is monochromatic 2.

In the remaining case t=̅r, necessarily d=21,r=7. Its length-20 central projections are only 220222 and 222022, so at least one low is 0. If L(r)=0, use ̅r+(̅r+d)=r+2d, all 2. Otherwise L(̅r)=0 and r+(r+d)=̅r+d is all 2. All sums above lie in [208], and the physical summands used in doubling cases are never equal. This proves strong modular sum-freeness.

## 4. Converse on the partial domain

If P is strongly sum-free modulo d, a triple with two nonzero P addends can stay in the retained domain only when the output is a multiple of d, from an opposite pair. Such triples are precisely among the signed-track tests. A triple with one multiple and one nonzero addend preserves the nonzero residue, and is also an in-track difference test; a triple of multiples is checked by W. No other triples cross retained rows. Consequently the choices on the paired rows are independent once W is fixed and P passes the strong modular condition.

This explains why many signed-row templates either outright fail or allow the Cartesian product of their raw row words. It is a constraint on arbitrary [208] colourings with the specified absence of ordinary colours, not on every weak five-colouring without that hypothesis.

## Prior work and independent replay

The signed-row encoding is the one used in this repository's [rare-colour-pair deletion theorem](../rare-pair-eleven/README.md); the new statement is the exact strong modular criterion for fully retained paired rows at these three moduli, under the stated three-colour hypothesis. For the 207-term lower-bound constructions and the general problem, see [Vicenzi et al., arXiv:2611.22032](https://arxiv.org/abs/2611.22032) and the Rowley construction listed in [Leaps in Bounds](https://leapsinbounds.org/constants/weak-schur-5/).

Run `node check.js` without packages. Independent of the short case proof in Sections 2 and 3, this code regenerates all 525 possible normalized multiples words and all six-site projections. It finds every collection of one, two, or three signed residue pairs that participates in a forbidden modular relation, and tests literal weak Schur triples on its retained central sites and multiples. It rejects all 362, 3,375, and 44,825 partial assignments for moduli 21, 22, and 23 respectively. The replay only concerns these restricted subdomains. Proof and independent replay were developed using AI and are shared as a reproducible research note, not as peer-reviewed work.

Keywords: weak Schur number WS(5), 208 positions, strongly sum-free residues, modular doubling, signed residue tracks, distance codes, five-colour weak Schur partition.
