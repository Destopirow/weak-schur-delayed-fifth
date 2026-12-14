# At most 85 sites in any colour class of a putative weak Schur five-colouring of [208]

**Theorem.** If the interval [1,208] is weakly Schur five-coloured, no colour occurs more than **85** times. Weak sum-freeness forbids a monochromatic triple x,y,x+y only when x and y are distinct. The cap applies to every class, without assumptions on its period, parity pattern, or the first occurrence of any colour.

**中文摘要。** 如果 1 到 208 能进行五色弱 Schur 染色，那么每种颜色最多出现 85 次。这里禁止同色的 x、y、x+y，其中 x≠y。不预设周期或颜色顺序。结果只是一条必要条件，并没有证明长度 208 是否可染。全局数值界仍是 207≤WS(5)≤641。

The proof combines residue tracks, a positive-difference bound, and a cyclic quotient controlled by Kneser's theorem. No SAT or colouring search is involved. The finite work consists of small AP-free-set censuses and bounded integer profiles.

1. [The cap of 87 by hand](CAP-87.md): doubled bases, dense residue tracks, and difference sets.
2. [The cap of 86](CAP-86.md): a 19-site census and the exclusion of equality.
3. [The cap of 85](CAP-85.md): a 20-site census, reflection, host holes, and the cyclic Kneser bound.
4. [Independent replay](check-class-cap.js): run `node check-class-cap.js`. It scans complete bit masks for the two censuses and uses exact pair counts to give an alternative check of the final modular case.

This is not a sharpness claim or a new bound for WS(5). It uses the established WS(4)=66, the exact Deshouillers–Freiman–Sós–Temkin theorem, the Lev–Smeliansky difference bound, and Kneser's addition theorem. For the length-207 constructions and structured SAT context, see [Vicenzi et al.](https://arxiv.org/abs/2611.22032).

Developed with publicly accessible GPT-6.3 Astra and checked separately by a proof reviewer and an independently written replay. Research note; not peer reviewed.

Keywords: five-colour weak Schur number, WS(5), length 208, largest colour class, weakly sum-free, difference set, Kneser theorem, 五色弱 Schur 数, 单色容量, 弱无和集.
