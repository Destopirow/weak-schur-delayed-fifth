# Recursive Shift Certificates for the Five-Colour Weak Schur Number

**Current checked bounds: 207 ≤ WS(5) ≤ 641.** See the [length-642 certificate and paper](length-642/README.md), checked by strict RUP and CakeML, and the [previous length-643 proof](length-643/README.md). The preceding certificates on this page rule out lengths 647, 646, 645, and 644. The method propagates deficits through nested shifts; it does not restrict the first appearance of the fifth color or assume any particular coloring template.

[Mathematical argument and certificate specification (PDF)](../upper-bound/recursive.pdf) · [LaTeX](../upper-bound/recursive.tex)

## Replay length 644 with shared thresholds

The 7.6 MiB compressed length-644 proof is kept in [ordered Git parts](proof-644/). Use Python 3, gzip and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). From the repository root:

    (cd recursive && sha256sum -c SHA256SUMS-644)
    python3 recursive/sum_cert.py recursive/instance-644.json.gz /tmp/ws-n644.cnf
    cat recursive/proof-644/part-* | gzip -dc | drat-trim /tmp/ws-n644.cnf -I -w -U

The SHA-256 of the concatenated compressed proof is fecb349a62eb8a0431411aff91f8668b9c0c965438f37b43f8ca51ee160eea5c. Replaying this larger proof on the reference machine took about 23 minutes.

This instance uses 31,565 improved pair tests and 44,595 recursive tests, with 214,221 RUP additions in the distributed trace. It excludes length 644 without any additional condition on the underlying coloring. The alternate encoder described below was used for the three earlier instances.

## Replay lengths 645–647 without the discovery solver

[SHA-256 checksums for the length-645 artifacts](SHA256SUMS-645). The distributed proof is about 1.6 MB compressed.

Use Python 3, gzip, and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). Run from the repository root:

    python3 recursive/combo_cert.py recursive/instance-645.json.gz /tmp/ws-n645.cnf
    gzip -dc recursive/instance-645.core.gz | drat-trim /tmp/ws-n645.cnf -I -w -U

The same commands with 646 or 647 replay the preceding cutoffs. The 645 endpoint instance has 1,727 pair tests and 13,114 recursive tests; the checked trimmed proof has 45,207 RUP additions. These tests affect only the first 60 and final 30 positions. A satisfying endpoint relaxation at some other length would not be a valid coloring of the full interval.

For a second implementation, install python-sat==1.9.dev27. This program independently enumerates and sorts possible exceptional events, uses a different cardinality encoding and generates its own refutation:

    python3 recursive/independent_encoder.py recursive/instance-645.json.gz /tmp/ws-n645-independent
    drat-trim /tmp/ws-n645-independent.cnf /tmp/ws-n645-independent.drat -I -w -U

The exact endpoint reduction is explained in the paper. It is essential to retain the first-appearance convention on color labels; this is a renaming with no loss of generality, not a constraint on when any color must first occur.

[Smaller 644 replay with optional LRAT verification](compact-644/README.md): 276,168 derived clauses, no change to the numerical bound.

中文：通过递归移位缺额的可重放计算证书，排除长度 647、646、645 和 644 的五色弱 Schur 染色，先前的无条件上界是 643；[排除长度 643](length-643/README.md) 后降至 642；现已[排除长度 642](length-642/README.md)，上界为 641。精确值未定。
