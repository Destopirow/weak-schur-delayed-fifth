# Delaying the Fifth Color in Weak Schur Partitions

**If the first 62 integers use at most four colors, a weak Schur partition into five colors has length at most 196. The bound is attained.**

A weak Schur coloring forbids a monochromatic triple of distinct integers \(a,b,a+b\), with \(a<b\). The hypothesis concerns only the first use of the fifth color. The rest of the coloring is not prescribed. This is a restricted exact maximum, not a solution of the unrestricted five-color weak Schur number \(WS(5)\). The independently checked current bounds are \(207\leq WS(5)\leq642\).

[Results and excluded search regions](RESULTS.md) · [Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [196 witness](witnesses/eliahou-et-al-196.json)

## Unconditional upper bound: WS(5) ≤ 642

The [length-643 certificate](recursive/length-643/README.md) excludes all five-colour weak Schur colourings of [1,643]. It was checked with both RUP/DRAT and LRAT, giving **207 ≤ WS(5) ≤ 642**. [Research preprint (PDF)](recursive/length-643/note.pdf) · [Prior recursive certificates](recursive/README.md). These bounds are unconditional and distinct from the delayed-fifth-colour theorem above.

## A Closed Recoloring Component of 207-Element Weak Schur Partitions

A separate [affine-fold exhaustion](reconfiguration/affine-folds/README.md) rules out length 208 for nonidentity affine-antipodal folds of the 207 component palettes, even allowing one arbitrary exception. The restricted maxima are exactly 201 without exceptions and 202 with one. This does not bound unrestricted WS(5).

A companion result classifies the component containing both public 207-element seed colorings under valid single-position recoloring: **7,291,238,011,864** labeled colorings, **145 fixed positions**, and no extension from this component to 208. The component has diameter exactly 52; the [stronger separation result](reconfiguration/protected-blocks/README.md) shows that a coloring outside its orbit differs on at least 21 fixed positions under every global relabeling. [Technical note (PDF)](reconfiguration/note.pdf) · [Exact count and replay](reconfiguration/README.md).

两份公开 207 染色之间可以合法地逐点换色，所在分量共有约 7.29 万亿个方案；但 145 处始终固定，整个分量都不能直接延拓到 208。

A [local-word recognition theorem](reconfiguration/windows/README.md) identifies this component among valid colorings via a position-independent dictionary of seven-letter windows. No length-208 coloring can be built solely from that dictionary.

A separate [two-periodic-window theorem](reconfiguration/periods/README.md) proves a restricted maximum of 207 for period four on [48,71] and [102,125], and counts the resulting colorings up to label permutation.

The [one-conflict barrier](reconfiguration/one-defect/README.md) rules out reaching a valid 208-coloring by single-position moves from the specified almost-valid extension while permitting at most one monochromatic triple at a time. The starting component has 1,923,534,126,318,298 labeled states.

The [small difference-set rigidity results](difference-rigidity/README.md) classify two local extremal configurations. The classification is used in the [thirty-point upper bound for three-colored differences](three-color-differences/README.md), which excludes any 31-point configuration regardless of diameter. A [separate diameter-limited result](three-color-differences/diameter-643/README.md) excludes 30 points when the diameter is at most 643.

Two unrestricted-diameter reductions narrow the 30-point case without solving it: [at most one exceptional group can occur at either endpoint](three-color-differences/two-exception-endpoint/README.md), and [the branch with no exceptional groups and a singleton on at least one side is impossible](three-color-differences/unbounded-singleton/README.md).

The stronger [no exceptional endpoint packet theorem](three-color-differences/no-endpoint-exception/README.md) rules out an exceptional ten-point group beside any different-colour ten-point group at the same end. Thus a putative 30-point difference set has all four ten-groups paired by doubling and a nonsingleton remainder in both nine-groups. These are necessary conditions, not a general unbounded exclusion of 30 points.

The [two-exception theorem](difference-exceptions/README.md) proves that eleven points need at least three pairs outside two fresh weakly sum-free difference palettes. It classifies all ten-point cases with two exceptional pairs, including the only possible three-shift shape, with a verified interval witness.

The [first perfect old-colour matching](difference-exceptions/first-perfect-matching/README.md) occurs at length 80 in a unique three-shift geometry, with 301,861,160 colourings up to relabeling. It is a local structure result, not a change to the numerical bounds on WS(5).

The [matching-four exclusion](difference-exceptions/matching-four-300/README.md) shows that through length 300, ten common starts of three differently colored shifts outside the two known shapes must contain five disjoint old-color edges. This applies to a hypothetical length-208 coloring without assuming it exists.

The [perfect-matching extension profile](difference-exceptions/perfect-matching-horizon/README.md) gives exact maxima 121 and 144 for early fixed positions. In any valid coloring of length at least 145, three differently colored translates of ten starts supported in the first 125 positions must have one of the two known shapes. In particular this constrains a hypothetical length-208 coloring; it does not settle its existence.

The [145-position extension](difference-exceptions/perfect-matching-horizon/through-145/README.md) makes the same two-shape restriction apply in the first 145 positions of any valid interval of length at least 147. Its exact matching profile attains 146 at cutoff 140.

The [two-block rigidity theorem](reconfiguration/anchor-blocks/README.md) shows that a hypothetical length-208 coloring can keep at most one of the five fixed-coordinate color blocks monochromatic, and [any two blocks together must have at least two off-majority positions](reconfiguration/anchor-blocks/one-exception/README.md).

The [stronger two-block test](reconfiguration/protected-blocks/README.md) allows one exception in each of the two blocks. A possible 208 coloring therefore has at least four blocks with two or more off-majority positions each.

A [matching refinement](difference-exceptions/matching-two/README.md) covers three shifts with ten common starts: if the old-color pairs have no three disjoint edges, only two position templates occur.

A [bounded matching refinement](difference-exceptions/matching-three-643/README.md) excludes maximum old matching size three for ten common starts of three shifts. Outside the two known shapes there must be four pairwise disjoint old edges.

An [exact three-shift census](reconfiguration/three-shift-census/README.md) counts the 672 possible saturated profiles inside the known 207 component, including 106 words realizing all of them.

## What is new

Eliahou, Marín, Revuelta, and Sanz (2012) ruled out a coloring of [197] that keeps a particular entire fifth color class fixed. The new computational result covers every five-coloring subject to the single prefix hypothesis. The existing 196-element construction, whose fifth color first occurs at 67, shows sharpness. Earlier results for special sets impose a different restriction.

The upper-bound proof consists of a complete enumeration of color-permutation orbits of four-color prefixes and proof certificates for Boolean formulas covering all groups. The verifier reconstructs the formulas from the mathematical definition and checks the certificates, without trusting the SAT solver that found them.

## 中文摘要

对五色弱 Schur 染色，禁止不同整数 \(a<b\) 与 \(a+b\) 同色。若前 62 项只用至多四色，可染的最长初始区间恰为 \([1,196]\)。这是对第五色出现位置有约束时的精确值，不是无约束 \(WS(5)\) 的答案。上界由完整前缀枚举与可复核的 SAT 不可满足证书给出；196 的可行染色取自 Eliahou 等人的公开论文。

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
