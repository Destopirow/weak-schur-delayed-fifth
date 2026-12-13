# Exact affine-fold ceilings for five-color weak Schur partitions

Independent colour choices from nonidentity affine-antipodal folds
of a known 207-colouring component have exact maximum length
**201** for the specified range of moduli. Allowing one arbitrary
site to violate its palette raises the exact maximum to **202**.
For pure shifts alone, without exceptions, the exact maximum is
**134**. These are restricted results, not bounds on unrestricted WS(5).

## The restricted family

For each source index j = 1,…,207, let D(j) be the set of colours
that occur there in the [known single-site recolouring component](../README.md),
using the original colour labels. All other indices have empty palette.
The file `component.json` contains 145 singleton and 62 nonsingleton
palettes. The family is determined by these palettes, not by assuming
that independently selected colours occur together in one source colouring.

For a modulus M = 208,…,415, a unit u modulo M, and any phase v,
write r = (ui + v) mod M for the residue of site i. If r ≠ 0, allow
colours D(r) ∪ D(M−r); for r = 0, permit all five colours. Thus each
site can independently choose either sign lift, where available, and
need not use the same source colouring as any other site. Simultaneously
negating u and v leaves those palettes unchanged. Use the unique
representative 0 < 2u < M and omit the identity (u,v) = (1,0).
At each site solve the ordinary **integer** weak Schur constraints:
same-colour a, b, a+b are forbidden for a < b. The constraints are
not interpreted modulo M.

## Lower witness and exhaustive upper proof

The length-201 word in `witness-201.txt` uses (M,u,v) = (220,109,0).
It can be checked directly against all site palettes and all triples.
The upper check tries every one of 6,365,971 nonidentity parameter
choices at length 202: 6,301,387 with u ≠ 1 and 64,584 pure shifts
with u = 1 and v ≠ 0.

For each parameter choice, begin with its exact site domains. If two
sites of a weak-sum triple are both assigned one colour, remove that
colour from the third site. If any domain is emptied, reject the
branch. Otherwise branch on every member of a remaining non-singleton
domain. All propagated assignments are consequences of single
weak-sum triples, and every remaining choice is traversed. The proof
needs no SAT solver or heuristic time limit. A longer valid prefix
would restrict to a valid length-202 prefix, so the latter exhaustion
is sufficient.

At length 201, the same exhaustive scan finds exactly one admissible
parameter triple, the witness triple (220,109,0). In these fixed
colour labels its full fibre has 443,625,727,968 legal words. Keeping
the palettes on the first 201 sites but allowing **every** colour at
site 202 leaves 2,318,855,872 words. Allowing every colour at site 203
as well still gives no legal 203-word; propagation alone proves that.
The first count concerns a fixed set of site domains, not a single
connected recolouring component. The second does not contradict the
201 ceiling since its appended site is no longer folded.

## Reproduce

Run `bash replay.sh` with Python 3 and a C++17 compiler. It verifies
all three witnesses and the input palettes, then repeats the parameter
searches and the exact counts. The two length-202 exclusion/classification
checks use separate implementations in each of the zero- and one-exception
settings. The independent enumerators index explicit weak-sum triples
where the reference implementation generates sums and differences
dynamically. The exact counter reduces forbidden assignments and factors
disconnected constraint components. The explicit one-exception length-202
replay is the longest step. `VERIFICATION.md` records the checked totals.
A further independent direct length-203 run can be enabled with
`WS5_DIRECT_203=1 bash replay.sh`; the default already checks the stronger
local propagation contradiction used in the length-203 argument.

### One arbitrary palette exception

The same family with one exceptional site has maximum 202, and there
is only one parameter-and-site quadruple attaining that maximum:
(M,u,v,site) = (220,109,0,202). At that site every solution uses label
4 in the fixed zero-based labels. Therefore the preceding exact
one-site extension count is also the count of **all** extremal words
with one exception. The witness is `witness-one-exception-202.txt`.

An exhaustive check statically starts from domains with no exception.
Its search can also record a sufficient subset of domain restrictions
for each refutation: the support of a propagated deletion consists of
the supports of its two antecedent assignments and the domain being
reduced. At a branch, union the refutations for every allowed colour
and the restrictions justifying the omitted colours. If the exception
is outside this support, the contradiction persists. For every site
in the support test the corresponding relaxed instance from scratch.
The 203 exclusion also follows from the 202 classification: any
one-exception length-203 word has a length-202 prefix with an
exception, since there are no exception-free length-202 words.
The classification forces the first 201 folded domains and puts
the exception at 202. Even freeing both final sites then gives a
unit-propagation contradiction. A direct length-203 run confirms
the exclusion. In the second
implementation, only explicit singleton conflicts and a single
unit-propagation contradiction may shrink the set of retests; an
inconclusive preprocessing run keeps every permissible exception.

### Pure shifts

In the subfamily u = 1 and v ≠ 0, the exact ceiling is 134. The only
parameter triple attaining it is (263,1,55), checked by exhaustive
search over 64,584 parameters at length 134 and 135.
See `witness-pure-shift-134.txt`.

## Relation to other work

The palette input depends on the reconstruction of a specific
recolouring component of the 207 witnesses discussed by
[Vicenzi et al.](https://arxiv.org/abs/2611.22032), following a
construction credited to Fred Rowley. Modular Schur numbers impose
an equation in a residue ring; see [*Modular Schur Numbers*](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i2p61).
Here modular arithmetic only specifies an optional palette at an
integer site. The ceiling concerns this documented candidate family
and is not an unrestricted numerical bound on WS(5).
