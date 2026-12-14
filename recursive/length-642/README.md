# The five-colour weak Schur number is at most 641

**207 ≤ WS(5) ≤ 641.** No colouring of `[1,642]` with five
colours avoids a monochromatic `a,b,a+b` with positive distinct
`a,b`. The result is unrestricted; it assumes no delayed fifth
colour, periodicity, or previously known colouring. It is an upper
bound, not a determination of the exact weak Schur number.

[Preprint (PDF)](paper.pdf) · [Searchable text](paper.md) ·
[MathML HTML](paper.html) · [Verification record](verification.txt) ·
[Proof release and checksums](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/tag/v1.3.0).

The reconstruction uses 123 endpoint sites and 329,460 recursive cuts.
Two reconstruction routes agree on the 401,932-variable formula.
After dependency trimming, two different verifiers independently
accepted the *same* 4,771,994-addition RUP/LRAT trace. One is a
small strict checker; the other is CakeML's formally verified checker.

## Replay

Download the raw `canopy-642-41-53-g4.proof.gz` from the release.
Then, from this directory:

    CAKE_LPR=/absolute/path/to/cake_lpr \
      bash replay.sh /path/to/canopy-642-41-53-g4.proof.gz /path/to/work

Use Python 3.11+, a C++17 compiler, gzip, SHA-256 tools, libzstd headers
and library, and [cake_lpr at 033aad5](https://github.com/tanyongkiam/cake_lpr/tree/033aad53d1733bd4b8ca41cf6f1b5fb5d84f8de2).
Run `make` in that upstream checkout to build `cake_lpr`.
The replay rebuilds the fixed CNF and verifies its checksum. It
generates resumable compressed linear-hint blocks, traces the empty
clause backwards, and streams the retained ASCII proof to both
checkers. No SAT solver is needed for replay. Allow roughly 4 GiB
of free disk at the start (including room for the proof download)
and 6 GiB of available RAM; these are conservative reproduction
recommendations, not measured minimum requirements. The reference
hint-generation pass took about 57 minutes on two workers; the
final checks took about five minutes. Times depend on hardware.
Re-running with the same tools and work directory reuses completed
blocks.

For the simpler backward path, a RUP-only DRAT checker can read the
original archive; the reference result reported here uses the
strict/CakeML chain shown above. The optional
`recreate-proof.sh` reproduces the solver run, using
`python-sat==1.9.dev27` (Glucose 4.1 / `g4`); rerunning the
search is unnecessary if the release archive is available.

中文：长度 642 的全部五色弱 Schur 染色均被排除。证书通过严格 RUP
和 CakeML 形式化校验，所以上界由 642 降为 641；207 的下界未变。
