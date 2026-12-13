# Recursive Shift Certificates for WS(5) at Most 644

**207 ≤ WS(5) ≤ 644.** This is an unconditional, computer-assisted upper bound, not a claim that a 644-element coloring exists. The new certificates rule out lengths 647, 646, and 645. The method propagates deficits through nested shifts; it does not restrict the first appearance of the fifth color or assume any particular coloring template.

[Mathematical argument and certificate specification (PDF)](../upper-bound/recursive.pdf) · [LaTeX](../upper-bound/recursive.tex)

## Replay without the discovery solver

[SHA-256 checksums for the length-645 artifacts](SHA256SUMS-645). The distributed proof is about 1.6 MB compressed.

Use Python 3, gzip, and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). Run from the repository root:

    python3 recursive/combo_cert.py recursive/instance-645.json.gz /tmp/ws-n645.cnf
    gzip -dc recursive/instance-645.core.gz | drat-trim /tmp/ws-n645.cnf -I -w -U

The same commands with 646 or 647 replay the preceding cutoffs. The 645 endpoint instance has 1,727 pair tests and 13,114 recursive tests; the checked trimmed proof has 45,207 RUP additions. These tests affect only the first 60 and final 30 positions. A satisfying endpoint relaxation at some other length would not be a valid coloring of the full interval.

For a second implementation, install python-sat==1.9.dev27. This program independently enumerates and sorts possible exceptional events, uses a different cardinality encoding and generates its own refutation:

    python3 recursive/independent_encoder.py recursive/instance-645.json.gz /tmp/ws-n645-independent
    drat-trim /tmp/ws-n645-independent.cnf /tmp/ws-n645-independent.drat -I -w -U

The exact endpoint reduction is explained in the paper. It is essential to retain the first-appearance convention on color labels; this is a renaming with no loss of generality, not a constraint on when any color must first occur.

中文：通过递归移位缺额的可重放计算证书，排除长度 647、646 和 645 的五色弱 Schur 染色，将无条件上界降至 644。精确值未定。
