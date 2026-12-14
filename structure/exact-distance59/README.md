# Exact length 60 for order-59 distance codes

**Theorem.** Let W be a weak Schur four-colouring of [1,59], and let V be a word on those four colours. Whenever two positions i<j in V have the same colour and d=j−i≤59, require that W_d has a different colour. The maximum possible length of V is **60**. This improves the [earlier W59/V69 exclusion](../no-61-progression-208/README.md) and contains a verified attaining pair.

**Block application.** For each a=60,61,…,67, the largest N for which a weak five-colouring of [1,N] has [a,2a] monochromatic is exactly 2a+60:

| Required monochromatic block | Largest N |
|---|---:|
| [60,120] | 180 |
| [61,122] | 182 |
| [62,124] | 184 |
| [63,126] | 186 |
| [64,128] | 188 |
| [65,130] | 190 |
| [66,132] | 192 |
| [67,134] | 194 (previously known) |

A weak Schur colouring forbids monochromatic x<y, x+y=z. This is a restricted sharp result, **not** a new unrestricted numerical bound on WS(5).

## The code proof

The lower bound reuses the earlier W66/V60 example for J(4)=60, restricted to the first 59 positions in W. The literal words are in [verify_lower.py](verify_lower.py), which directly checks 841 weak triples and all 1,770 lag pairs. For the upper bound, constrain a W59 row and a V61 row by the two code conditions above and valid colour naming. Include all previously certified unsupported W single assignments and pairs from the exact [W59 catalogue](../no-61-progression-208/README.md). This yields the same sound projection as for V69 but with 480 variables and 12,624 clauses. The compressed RUP certificate proves this formula unsatisfiable. Longer V-rows cannot exist because taking their first 61 positions preserves the conditions.

The proof does not assume that an assignment satisfying the W support clauses alone extends to a W word, and does not require an exact projection for V: every legal W/V pair would satisfy the formula. The true obstruction is the full refutation, not a failed search or a solver timeout.

## The block proof

Let c be the colour on [a,2a]. Differences of distinct sites in this block exclude c on [1,a−1]. Every site of [2a+1,2a+61] is a sum of two distinct sites in [a,2a] (distinct sums cover [2a+1,4a−1]), so those 61 sites exclude c if all present. Use [1,59] as W and [2a+1,2a+61] as V. A repeated colour at distance d≤59 in V forbids that colour at d in W, since the lower V point is larger than 59. This contradicts the code theorem and gives N≤2a+60.

Conversely, take the first a−1 symbols of the W66 example, append a+1 copies of a fifth colour, and then append V60. The resulting length is 2a+60. The block [a,2a] is weakly sum-free. Within the old-colour symbols, two prefix positions cannot sum to a suffix position and two suffix positions sum outside the full interval; the only possible cross-sums are covered by the lag constraints. The eight complete words are also checked directly by enumerating every actual distinct-addend triple. The endpoint a=67 recovers [Eliahou et al., Computational Theorem 2.3](https://idus.us.es/server/api/core/bitstreams/92f73bd8-e7ff-4877-925d-4652c2eca02b/content#page=4); it is not claimed new. That article includes the earlier [67,134] construction. The method above gives a single certificate for the code and the entire displayed interval of block starts.

## Reproduction

The [certificate release](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/w59-exact) contains `w59-v61-certificate.zip`. Unzip it in this directory. The three verified files are the W59 support catalogue, DIMACS input, and the complete compressed RUP trace. Their SHA-256 values are recorded in `ASSET-SHA256SUMS`. Use GNU C++17, Python 3, and [drat-trim](https://github.com/marijnheule/drat-trim):

```sh
DRAT_TRIM=/path/to/drat-trim bash replay.sh
```

The verifier independently regenerates the W59 catalogue from literal triples (same command used in the earlier result), rebuilds all 12,624 input clauses, checks the eight examples, and checks the compressed proof by RUP. The RUP replay uses 627,917 core lemmas and zero RAT lemmas. There is no paid computation, network requirement after downloading the bundle, or Lean-formalization claim.
