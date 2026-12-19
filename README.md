# Delaying the Fifth Color in Weak Schur Partitions

**Current status: 207 ≤ WS(5) ≤ 641. The exact value is open.** The upper bound is unrestricted. A weak Schur coloring forbids a monochromatic triple of distinct integers $a,b,a+b$ with $a<b$; equal addends are allowed.

| Read first | Claim and boundary |
| --- | --- |
| [Unrestricted range and certificate](#unconditional-upper-bound-ws5--641) | The length-642 exclusion is unrestricted. It does not settle any length from 208 through 641. |
| [Delayed fifth color: exact maximum 196](#delayed-fifth-color-exact-maximum-196) | Only when the first **62** positions use at most four colors. |
| [208: structural constraints](#structure-at-length-208-and-related-lengths) | Necessary conditions or restricted exclusions; these do not settle whether 208 is possible. |
| [Reconfiguration at 207](#a-closed-recoloring-component-of-207-element-weak-schur-partitions) | The known component cannot be extended to 208; this does not classify all 207-colorings. |
| [All results and search barriers](RESULTS.md) · [Reproduce and verify](#reproduce-and-verify) | Detailed scopes, witnesses, proof artifacts, and replay commands. |

## Unconditional upper bound: WS(5) ≤ 641

The [length-642 certificate](recursive/length-642/README.md) excludes every five-colour weak Schur colouring of [1,642]. Strict reverse-unit-propagation checking and the formally verified CakeML checker independently accepted the same proof, giving **207 ≤ WS(5) ≤ 641**. [Research preprint (PDF)](recursive/length-642/paper.pdf) · [Full certificate release](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/v1.3.0) · [Previous length-643 proof](recursive/length-643/README.md). The exact value is not determined.

**What the checks cover.** The reduction specifies how a hypothetical coloring produces a satisfying Boolean assignment. The independent proof checkers address a different question: whether the reconstructed formula is unsatisfiable. See the [reduction and replay](recursive/length-642/README.md) and its [verification record](recursive/length-642/verification.txt). Neither proof checking nor the earlier prefix result turns this interval into an exact value.

## Delayed fifth color: exact maximum 196

**If the first 62 integers use at most four colors, a weak Schur partition into five colors has length at most 196. The bound is attained.**

A weak Schur coloring forbids a monochromatic triple of distinct integers \(a,b,a+b\), with \(a<b\). The hypothesis concerns only the first use of the fifth color. The rest of the coloring is not prescribed. This is a restricted exact maximum, not a solution of the unrestricted five-color weak Schur number \(WS(5)\). The independently checked current bounds are \(207\leq WS(5)\leq641\).

[Results and excluded search regions](RESULTS.md) · [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [196 witness](witnesses/eliahou-et-al-196.json)

## What is new

Eliahou, Marín, Revuelta, and Sanz (2012) ruled out a coloring of [197] that keeps a particular entire fifth color class fixed. The new computational result covers every five-coloring subject to the single prefix hypothesis. The existing 196-element construction, whose fifth color first occurs at 67, shows sharpness. Earlier results for special sets impose a different restriction.

The upper-bound proof consists of a complete enumeration of color-permutation orbits of four-color prefixes and proof certificates for Boolean formulas covering all groups. The verifier reconstructs the formulas from the mathematical definition and checks the certificates, without trusting the SAT solver that found them.

## 中文摘要

对五色弱 Schur 染色，禁止不同整数 \(a<b\) 与 \(a+b\) 同色。若前 62 项只用至多四色，可染的最长初始区间恰为 \([1,196]\)。这是对第五色出现位置有约束时的精确值，不是无约束 \(WS(5)\) 的答案。上界由完整前缀枚举与可复核的 SAT 不可满足证书给出；196 的可行染色取自 Eliahou 等人的公开论文。

另有[奇偶限制下的精确值](parity/two-odd-colours/README.md)：奇数至多两色时，最长能到 133；如果奇数上的颜色也必须见于偶数，最长是 98。两种情形的极值构造均已分类和计数。

## Structure at length 208 and related lengths

The implications here are local, structural, or conditional. They do not narrow the unrestricted interval.

**Four-defect-robust mod-13 obstruction at length 208:** [proof and replay](structure/ws208-mod13-robust-cut/README.md). The pattern remains nonextendible after at most four changes away from multiples of 13, [without prescribing those multiples](structure/ws208-mod13-robust-cut/FREE-MULTIPLES.md). No unrestricted WS(5) bound changes.

**At most 64 odd sites in any one colour at length 208:** [proof and short exact replay](structure/odd-class-cap64-208/README.md). Earliest even anchors and a 1,458-case enumeration exclude a 65-odd colour; this does not change $WS(5)$ numerically.

**A single colour has at most 85 sites at length 208:** [proof and independent replay](structure/class-size-208/README.md), with no periodicity assumption. This is a necessary condition, not a resolution of WS(5).

**Eleven-hole structural addendum at length 208:** [new mandatory residue hits](structure/eleven-hole-residue-hits/README.md) prove four additional necessary conditions in the weak three-colour deletion problem and record a failed ten-lag route. No change to the unrestricted WS(5) interval.

**New conditional residue restriction at length 208:** [paired residues at moduli 21–23](structure/paired-residue-sumfree-208/README.md). When all multiples use only three specified colours, the fully retained non-self-opposite residue pairs form a strongly sum-free set, without a periodicity assumption. No change to unrestricted WS(5).

**Sharper structure at length 208:** [any three named classes occupy at least 56 positions](structure/three-names-56/README.md), hence any two occupy at most 152. Proof and independent replays; no change to unrestricted WS(5).

**Exact two-colour deletion law and a new five-colour constraint:** [proof and replays](structure/weak-two-deletion/README.md) give $\lfloor(n-3)/5\rfloor$ deletions for all $n\geq9$. At length 208, [the full five-colour corollary](structure/weak-two-deletion/FIVE-COLOUR.md) limits every two classes to at most 165 sites, without changing the unrestricted WS(5) bounds.

**Delayed pair at length 208:** [nine dilated-prefix obstructions](structure/delayed-pair-d23/README.md). If a pair of colours is absent from the first 23 sites, it has at least 54 occupied sites in total. The extension to dilations $d=2,\ldots,9$ uses disjoint physical tracks. These are conditional structure bounds, not a new bound on WS(5).

**Every two colours occupy at least eleven positions at length 208:** [the deletion theorem](structure/rare-pair-eleven/README.md) rules out weak three-colourability after deleting ten or fewer arbitrary sites of [1,208]. It uses disjoint signed residue tracks, a doubling restriction, and 29-point difference packings. The [earlier ten-position theorem](structure/rare-pair-ten/README.md) remains available. This is a necessary structure condition, not an unrestricted WS(5) bound.

**Exact AP59 structure at lengths 202–231:** [per-length four-colour reductions](structure/ap59-202-231/README.md). An AP of 59 terms can have only step 1 or the unique step-2 block; at length 208 there are 74 precisely specified residual tests. No test has been decided by this theorem.

**Global AP60 reduction:** [39 candidate lengths and 81 exact global tests](structure/ap60-global-reduction/REFINEMENT3.md). No terminal solution is claimed.

**Order-62 mirror extension:** [verified proofs and smaller induced obstruction](structure/mirror62/README.md). The order-62 through 66 rule gives a 123-point five-colour obstruction inside `[186]` and removes 12 of the 125 AP60 tests. The [two-wing companion](structure/mirror62/WINGS.md) leaves 104 tests in total. Neither is a WS(5) numerical bound.

**Four-colour mirror exclusion:** [the 126-point obstruction inside `[195]`](structure/mirror65/README.md) needs five colours when 193 is present and four without it. It proves the order-65 and order-66 mirror property, not the order-59 version.

**Anchor saturation:** [B33 finite classification and 465 obstructions](structure/b33-saturation) imply that no colour in a putative 208-word uses 33 of the 35 fixed anchors.

**Sharper local structural bound:** [all same-colour APs have ≤59 terms at 207≤N≤236](structure/ap60-local), in particular at 208.

**New structural bound:** [all same-colour APs have ≤60 terms at N≥197](structure/ap61-global), regardless of step; a 60-term contiguous block can only be [59,118]. This does not improve the numerical bounds on WS(5).

[Maximum monochromatic progressions](structure/longest-monochromatic-block-196/README.md): the unique 65-term maximum at length 196 is [70,134]; no 65-term progression occurs at lengths 197 through 258.

[Global progression obstruction](structure/progression-thresholds/README.md): any weak five-colouring of length at least 197 has no 65-term monochromatic progression. The exact maxima at lengths 194, 195 and 196 are 68, 67 and 65, respectively.

[No 64-term progression](structure/no-64-progressions/README.md): the upper bound on the length of any monochromatic arithmetic progression improves to 63 when the weak five-colouring reaches 197. This does not improve the unrestricted numerical bound on WS(5).

[No 61-term monochromatic progression at length 208](structure/no-61-progression-208/README.md): every progression has at most 60 terms, and steps 2 and 3 allow at most 59. The W59/V69 certificate excludes [60,120], the only placement left by the earlier long-interval lemma. No new unrestricted WS(5) bound.

[The earlier long-interval reduction to one placement at length 208](structure/only-long-interval/README.md): it would have to be the interval [60,120], as three exact induced-gap checks rule out the other cases. Any weak five-colouring of length at least 197 has at most 61 consecutive monochromatic sites.

[465 minimal obstructions to joining 33 of 35 anchors](structure/local-obstructions-33/README.md): each obstruction on the explicit 207 anchor set uses at most four points; a sharp general theorem gives six points for arbitrary anchors at deletion budget two.

[Fourth-site gap](structure/fourth-site-gap/README.md): the exact four-colour maximum with site 4 omitted is 107. Filling site 4 as the sole occurrence of a fifth colour in the first 104 positions gives exact full maximum 111. A length-208 word cannot have site 8 as its colour's only even occurrence.

[Exact one-hole census](structure/any-single-gap/README.md): the four-colour maximum over every possible hole is 107. Every length-208 weak five-colouring would use each colour at least twice both in the first 104 positions and among the first 104 even positions. A colour appearing exactly twice has only 527 candidate position pairs.

[Repair horizons after erasing one colour](structure/one-gap-repair/README.md): the exact maxima are 119 and 127 if the first 104 sites, after removal of one hole and erasure of a colour, can be filled with the remaining four colours using zero or one charged change.

The [two-block rigidity theorem](reconfiguration/anchor-blocks/README.md) shows that a hypothetical length-208 coloring can keep at most one of the five fixed-coordinate color blocks monochromatic, and [any two blocks together must have at least two off-majority positions](reconfiguration/anchor-blocks/one-exception/README.md).

The [stronger two-block test](reconfiguration/protected-blocks/README.md) allows one exception in each of the two blocks. A possible 208 coloring therefore has at least four blocks with two or more off-majority positions each.

- **[A 37-anchor obstruction to extending toward 208](structure/ws5-208-37-anchors/README.md).** Those 37 fixed labels already force a contradiction for a particular partial assignment on [208], even though the other 171 positions are not fixed. Includes a static independently checked certificate; no change to the overall bound.

## A Closed Recoloring Component of 207-Element Weak Schur Partitions

A companion result classifies the component containing both public 207-element seed colorings under valid single-position recoloring: **7,291,238,011,864** labeled colorings, **145 fixed positions**, and no extension from this component to 208. The component has diameter exactly 52; the [stronger separation result](reconfiguration/protected-blocks/README.md) shows that a coloring outside its orbit differs on at least 21 fixed positions under every global relabeling. [Technical note (PDF)](reconfiguration/note.pdf) · [Exact count and replay](reconfiguration/README.md).

两份公开 207 染色之间可以合法地逐点换色，所在分量共有约 7.29 万亿个方案；但 145 处始终固定，整个分量都不能直接延拓到 208。

A separate [affine-fold exhaustion](reconfiguration/affine-folds/README.md) rules out length 208 for nonidentity affine-antipodal folds of the 207 component palettes, even allowing one arbitrary exception. The restricted maxima are exactly 201 without exceptions and 202 with one. This does not bound unrestricted WS(5).

[Single-block recognition and a 21-position obstruction to length 208](reconfiguration/single-block/README.md): if the specified 21 sites have one colour, the prefix of length 207 belongs to the known component up to relabeling. Hence every possible 208 witness must split that set and use five colours on the specified 165-site projection.

A [local-word recognition theorem](reconfiguration/windows/README.md) identifies this component among valid colorings via a position-independent dictionary of seven-letter windows. No length-208 coloring can be built solely from that dictionary.

A separate [two-periodic-window theorem](reconfiguration/periods/README.md) proves a restricted maximum of 207 for period four on [48,71] and [102,125], and counts the resulting colorings up to label permutation.

The [one-conflict barrier](reconfiguration/one-defect/README.md) rules out reaching a valid 208-coloring by single-position moves from the specified almost-valid extension while permitting at most one monochromatic triple at a time. The starting component has 1,923,534,126,318,298 labeled states.

[Nine-site relaxation of the 207 single-block recognizer](reconfiguration/nine-site-halo/README.md): in a full weak five-colouring of length 208, the specified 156-site set must already use all five colours, and at most 33 of the 35 designated B sites can share a colour.

[Progression spectrum inside the known 207 component](reconfiguration/progression-spectrum/README.md): the possible longest lengths are 11 through 35 and 37, with exact edit distances to the reset word.

An [exact three-shift census](reconfiguration/three-shift-census/README.md) counts the 672 possible saturated profiles inside the known 207 component, including 106 words realizing all of them.

[The delayed-fifth component at length 196](reconfiguration/closed-196-prefix/README.md): a complete restricted classification, exact census, and proof that no legal one-site recolouring leaves the component.

## Parity restrictions and erasure codes

**Mod-41 parity certificates:** [71 templates in five scalar classes](structure/tight-mod41-parity/README.md) already preclude [164] under their exact even-prefix conditions; neither this nor the verified limits of the same criterion at moduli 35–40 settle any unrestricted coloring.

[Odd-subsequence structure](parity/seven-odd-runs/README.md): seven runs allow at most 170 sites; exactly four odd templates attain it.

[Delayed-even extremizers](parity/even-prefix-equality/README.md): the 65-even and 66-even restrictions give exactly the same extremal family at 190.

The [sharp odd-palette thresholds](parity/two-odd-colours/README.md) are 133 when at most two colours may occur on odd sites, and 98 if every odd colour must also occur on an even site. A single independently checked refutation, matching witnesses, and exact censuses prove both thresholds and classify the extremizers. These are restricted results, not bounds on unrestricted WS(5).

[Odd-site erasure robustness](parity/odd-erasures/README.md): the two-odd-colour threshold stays exactly 133 even when up to two odd sites may be erased. Requiring both retained odd colours also on evens, the one-erasure maximum is 104, with a complete extremal classification and count. These results do not narrow the unrestricted WS(5) interval.

**Sharp infinite erasure densities for 20–23 lags:** [the all-length certificate](structure/three-colour-erasures-20-23/sharp-affine.md) gives occupied densities 18/23, 18/23, 19/26, and 19/27, with affine bounds optimal in both slope and intercept. [An exact equality classification](structure/three-colour-erasures-20-23/affine-equality.md) gives all budgets attaining the unrounded affine bound. The [exact finite table](structure/three-colour-erasures-20-23/README.md) still gives every optimum from four to eight blanks. This is a distance-code result, not a new bound on WS(5).

**Two competing periods at 17–18 lags:** [the exact finite and infinite profiles](structure/three-colour-erasures-17-18/README.md) take the larger of two explicit period formulas, with a single 17-lag, two-blank exception. The sharp occupied density is 17/20.

**Exact arbitrary-erasure profile at 19 lags:** [period four and all extremal counts](structure/three-colour-erasures-19/README.md). Every four extra blanks allow 23 extra sites; the sharp occupied density is 19/23. An exact seam graph explains the isolated 36 exceptions at seven blanks.

**A second exact arbitrary-erasure profile:** [orders 14–16](structure/three-colour-erasures-14-16/README.md) have maxima 18, 19, 34, 37 at zero to three blanks, then exact parity-dependent formulas and sharp occupied density 8/9. All even-erasure extremizers are classified.

**Three-colour distance codes with arbitrarily many blanks:** [exact span `14h+13` and all extremizers](structure/three-colour-arbitrary-erasures/README.md) for every `h>=1` at orders 9–13. A sharp one-erasure transition at order 14 drops the maximum span from 27 to 19. The proof uses short finite replays and general gap bounds, not a separate search for each h.

**Sharp one-erasure distance codes:** [span 62 at all orders 64–66](structure/one-erasure64/README.md), certified by four solver-free portable proofs. The earlier [order-65 proofs and AP59 classification for lengths 197–201](structure/ap59-197-201/README.md) remain available. No change to WS(5).

**Truncated three-colour lag codes:** [exact profile, mirror structure, and diagonal blocks](structure/truncated-three-mirror/README.md). With `[10,20]` monochromatic a weak four-colouring can reach 56; with `[11,22]` monochromatic it can reach only 40. This does not change WS(5).

[Exact order-59 distance code](structure/exact-distance59/README.md): V has maximum length 60, and a prescribed monochromatic block [a,2a] extends exactly to 2a+60 for a=60,…,67.

## Difference palettes and matching obstructions

The [current upper bound of 28 points](three-color-differences/unbounded-28/README.md) excludes every 29-point set of integers whose distinct positive differences can be split into three weakly sum-free classes. It applies at unbounded diameter; sharpness and a new global upper bound for WS(5) do not follow.

The earlier [29-point upper bound on three-coloured positive differences](three-color-differences/unbounded-complete/README.md) rules out every 30-point integer set, with no restriction on diameter, when the set of positive distances splits into three weakly sum-free classes. It completes the earlier [finite-diameter exclusion](three-color-differences/diameter-643/README.md) using [endpoint packet rigidity](three-color-differences/no-endpoint-exception/README.md), the [singleton branch](three-color-differences/unbounded-singleton/README.md), and a complete enumeration of the remaining alternating doubling paths. That theorem did not assert sharpness at 29 or improve the numerical bound on unrestricted WS(5).

The [two-exception theorem](difference-exceptions/README.md) proves that eleven points need at least three pairs outside two fresh weakly sum-free difference palettes. It classifies all ten-point cases with two exceptional pairs, including the only possible three-shift shape, with a verified interval witness.

The [first perfect old-colour matching](difference-exceptions/first-perfect-matching/README.md) occurs at length 80 in a unique three-shift geometry, with 301,861,160 colourings up to relabeling. It is a local structure result, not a change to the numerical bounds on WS(5).

The [matching-four exclusion](difference-exceptions/matching-four-300/README.md) shows that through length 300, ten common starts of three differently colored shifts outside the two known shapes must contain five disjoint old-color edges. This applies to a hypothetical length-208 coloring without assuming it exists.

The [perfect-matching extension profile](difference-exceptions/perfect-matching-horizon/README.md) gives exact maxima 121 and 144 for early fixed positions. In any valid coloring of length at least 145, three differently colored translates of ten starts supported in the first 125 positions must have one of the two known shapes. In particular this constrains a hypothetical length-208 coloring; it does not settle its existence.

The [145-position extension](difference-exceptions/perfect-matching-horizon/through-145/README.md) makes the same two-shape restriction apply in the first 145 positions of any valid interval of length at least 147. Its exact matching profile attains 146 at cutoff 140.

A [matching refinement](difference-exceptions/matching-two/README.md) covers three shifts with ten common starts: if the old-color pairs have no three disjoint edges, only two position templates occur.

A [bounded matching refinement](difference-exceptions/matching-three-643/README.md) excludes maximum old matching size three for ten common starts of three shifts. Outside the two known shapes there must be four pairwise disjoint old edges.

## Research and citation

Original computational exploration: GPT-6.3 Astra. Independent enumeration and certificate audit: 德谬蕾 (ChatGPT). Public artifact: Destopirow. See CITATION.cff for citation metadata.

Keywords: weak Schur number, WS(5), weakly sum-free partitions, fifth color, delayed color, Schur triples, SAT certificates, DRAT, Ramsey theory, 五色弱 Schur 数, 弱无和集.

## Reproduce and verify

Use Python 3.12 and a C++17 compiler with unsigned 128-bit integer support (tested with GCC 14). No SAT solver is needed to replay the archived proofs.

1. Extract at the repository root:
   - The two delayed-prefix archives of [v1.0.0](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/v1.0.0), checked against [SHA256SUMS](SHA256SUMS).
   - The five delayed-prefix archives of [v1.1.0](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/v1.1.0), checked against [SHA256SUMS-v1.1.0](SHA256SUMS-v1.1.0).

   These supply the 46 delayed-prefix proof files. The sixth v1.1.0 archive contains the reconfiguration proofs and is needed only for [geometry replay](reconfiguration/README.md#diameter-and-anchor-separation).
2. Run the verifier from the repository root:

       python3 src/verify.py --prefix 62 --jobs 3

   This regenerates the group masks, pair exclusions, and Boolean inputs before reading the proof files. It covers the length-64 prefix restriction and then all groups at lengths 63 and 62. Proof replay can take several minutes. The checker bundled here implements reverse unit propagation (RUP). For an independent implementation, pass a path to [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) with the option --drat.

3. To regenerate rather than download, install python-sat==1.9.dev27 and build drat-trim. Then run:

       python3 src/regenerate.py --drat /path/to/drat-trim
       python3 src/verify.py --prefix 62 --jobs 3 --drat /path/to/drat-trim

   The solver stage can take longer than verification. Its proofs use the same reconstructed formulas; gzip bytes need not match the archived original. See [cover62.json](cover62.json) for the proof artifacts and SHA-256 hashes. Use --case with a cover identifier to regenerate just one case.

The two independent prefix implementations are under src/ and audit/. To reproduce the independent catalogue and compare with the archived table:

    g++ -O3 -std=c++17 audit/enumerate_prefixes.cc -o /tmp/ws-enumerate
    /tmp/ws-enumerate 63 4 16 > /tmp/ws-groups63
    cmp /tmp/ws-groups63 out/group63
    /tmp/ws-enumerate 62 4 16 > /tmp/ws-groups62
    cmp /tmp/ws-groups62 out/group62
    python3 audit/check_coloring.py witnesses/eliahou-et-al-196.json --n 196

The seeded audit for the two difficult groups is audit/enumerate_pairs_seeded.cc. The hard groups have canonical first-16 words read by converting the singleton hex masks 1, 2, 4, 8 to the color digits 1, 2, 3, 4, respectively. Both enumerators derive exclusions from all valid prefixes, not from a selection of witness colorings.
