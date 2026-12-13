# Delaying the Fifth Color in Weak Schur Partitions

**If the first 63 integers use at most four colors, a weak Schur partition into five colors has length at most 196. The bound is attained.**

A weak Schur coloring forbids a monochromatic triple of distinct integers \(a,b,a+b\), with \(a<b\). The hypothesis concerns only the first use of the fifth color. The rest of the coloring is not prescribed. This is a restricted exact maximum, not a solution of the unrestricted five-color weak Schur number \(WS(5)\). The current bounds are \(207\leq WS(5)\leq649\); the upper bound is proved in the note below.

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [196 witness](witnesses/eliahou-et-al-196.json)

## The Five-Color Weak Schur Number Is at Most 649

A new unconditional bound: **207 ≤ WS(5) ≤ 649**. The upper bound is an elementary proof, not a restriction on a prefix or a starting coloring. [Complete proof (PDF)](upper-bound/note.pdf) · [SAT cross-check and Chinese summary](upper-bound/README.md).

## A Closed Recoloring Component of 207-Element Weak Schur Partitions

A companion result classifies the component containing both public 207-element seed colorings under valid single-position recoloring: **7,291,238,011,864** labeled colorings, **145 fixed positions**, and no extension from this component to 208. [Technical note (PDF)](reconfiguration/note.pdf) · [Exact count and replay](reconfiguration/README.md).

两份公开 207 染色之间可以合法地逐点换色，所在分量共有约 7.29 万亿个方案；但 145 处始终固定，整个分量都不能直接延拓到 208。

## What is new

Eliahou, Marín, Revuelta, and Sanz (2012) ruled out a coloring of [197] that keeps a particular entire fifth color class fixed. The new computational result covers every five-coloring subject to the single prefix hypothesis. The existing 196-element construction, whose fifth color first occurs at 67, shows sharpness. Earlier results for special sets impose a different restriction.

The upper-bound proof consists of a complete enumeration of color-permutation orbits of four-color prefixes and proof certificates for Boolean formulas covering all groups. The verifier reconstructs the formulas from the mathematical definition and checks the certificates, without trusting the SAT solver that found them.

## 中文摘要

对五色弱 Schur 染色，禁止不同整数 \(a<b\) 与 \(a+b\) 同色。若前 63 项只用至多四色，可染的最长初始区间恰为 \([1,196]\)。这是对第五色出现位置有约束时的精确值，不是无约束 \(WS(5)\) 的答案。上界由完整前缀枚举与可复核的 SAT 不可满足证书给出；196 的可行染色取自 Eliahou 等人的公开论文。

## Research and citation

Original computational exploration: GPT-6.3 Astra. Independent enumeration and certificate audit: 德谬蕾 (ChatGPT). Public artifact: Destopirow. See CITATION.cff for citation metadata.

Keywords: weak Schur number, WS(5), weakly sum-free partitions, fifth color, delayed color, Schur triples, SAT certificates, DRAT, Ramsey theory, 五色弱 Schur 数, 弱无和集.

## Reproduce and verify

Use Python 3.12 and a C++17 compiler with unsigned 128-bit integer support (tested with GCC 14). No SAT solver is needed to replay the archived proofs.

1. Unpack the two certificate archives from the [v1.0.0 release](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/v1.0.0) into this checkout. Verify the downloads against [SHA256SUMS](SHA256SUMS); each archive already contains the out/ path. The two archives together supply all 18 proofs.
2. Run the verifier from the repository root:

       python3 src/verify.py --prefix 63 --jobs 3

   This regenerates the group masks, pair exclusions, and Boolean inputs before reading the proof files. It first covers the length-64 prefix restriction and then all groups at length 63. Proof replay can take several minutes. The checker bundled here implements reverse unit propagation (RUP). For an independent implementation, pass a path to [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985) with the option --drat.

3. To regenerate rather than download, install python-sat==1.9.dev27 and build drat-trim. Then run:

       python3 src/regenerate.py --drat /path/to/drat-trim
       python3 src/verify.py --prefix 63 --jobs 3 --drat /path/to/drat-trim

   The solver stage can take longer than verification. Its proofs use the same reconstructed formulas; gzip bytes need not match the archived original. See cover63.json for the original artifacts and SHA-256 hashes. Use --case with a cover identifier to regenerate just one case.

The two independent prefix implementations are under src/ and audit/. To reproduce the independent catalogue and compare with the archived table:

    g++ -O3 -std=c++17 audit/enumerate_prefixes.cc -o /tmp/ws-enumerate
    /tmp/ws-enumerate 63 4 16 > /tmp/ws-groups63
    cmp /tmp/ws-groups63 out/group63
    python3 audit/check_coloring.py witnesses/eliahou-et-al-196.json --n 196

The seeded audit for the two difficult groups is audit/enumerate_pairs_seeded.cc. The hard groups have canonical first-16 words read by converting the singleton hex masks 1, 2, 4, 8 to the color digits 1, 2, 3, 4, respectively. Both enumerators derive exclusions from all valid prefixes, not from a selection of witness colorings.
