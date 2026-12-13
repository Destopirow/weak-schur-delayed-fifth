# Local Word Recognition of a 207-Element Weak Schur Component

The known component of **7,291,238,011,864 labeled five-color weak Schur colorings** is recognized exactly **among valid colorings** by a vocabulary of **1,682 seven-letter words**, without attaching a start position to any word. With separate dictionaries for start residues modulo four, length five suffices. This rules out reaching length 208 by recombining only these words. It does not rule out unrestricted length 208.

[Proof note (PDF)](note.pdf) · [LaTeX](note.tex) · [Component](../README.md) · [Exact position domains](../component.json)

Use the fixed labels in the component data. Let D_i be the exact color domain of position i. Put each tuple from the product D_j × … × D_(j+w−1) into the dictionary for residue j mod m. The dictionary includes individually allowed colors that need not actually co-occur in a component coloring. A candidate window starting at i can match any source of the right residue, independently of how other windows match.

| Modulus | Width | Words by residue 0, 1, … | Length-207 words passing the dictionary alone |
|---:|---:|---|---|
| 1 | 7 | 1682 | 27214706525087827351186094967000500627702812237770865867398691808008 |
| 1 | 8 | 2574 | 511104857826180869057137927999027365363717517590848052385660 |
| 4 | 5 | 115, 141, 162, 140 | 74012721668947157320946222174955563680743161643333918515280298997259 |

## Replay

From the repository root, use Python 3, gzip and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985). The smaller eight-letter and phase-five certificates are tracked in Git, and the seven-letter certificate is a [v1.2.0 release asset](https://github.com/Destopirow/weak-schur-delayed-fifth/releases/download/v1.2.0/recognition-1-7.core.gz). All [have SHA-256 checksums](SHA256SUMS).

Download the seven-letter proof from the release link and put it in the current directory. Then run:

    python3 reconfiguration/windows/build_cnf.py 1 7 /tmp/ws-rec-1-7.cnf
    gzip -dc ./recognition-1-7.core.gz | drat-trim /tmp/ws-rec-1-7.cnf -I -U -w

For the two smaller proofs run:

    python3 reconfiguration/windows/build_cnf.py 1 8 /tmp/ws-rec-1-8.cnf
    gzip -dc reconfiguration/windows/recognition-1-8.core.gz | drat-trim /tmp/ws-rec-1-8.cnf -I -U -w
    python3 reconfiguration/windows/build_cnf.py 4 5 /tmp/ws-rec-4-5.cnf
    gzip -dc reconfiguration/windows/recognition-4-5.core.gz | drat-trim /tmp/ws-rec-4-5.cnf -I -U -w

The independent script computes the dictionary and accepted-word counts using only the Python standard library:

    python3 reconfiguration/windows/audit_windows.py 1 7
    python3 reconfiguration/windows/audit_windows.py 1 8
    python3 reconfiguration/windows/audit_windows.py 4 5

Install python-sat==1.9.dev27 and append an output stem such as /tmp/ws-rec-audit to either the 1/8 or 4/5 count command to regenerate a fresh refutation. Pass the resulting .cnf and .drat files to drat-trim with options -I -U -w. This implementation uses different clauses and a different deviation condition.

中文：已知两份 207 染色所在分量，在**合法染色**中可以用不带绝对位置的七格词表精确识别；按起点模四分表时，五格就够。任何长度 208 的合法染色（如果存在）必须在前 207 项中引入词表以外的局部模式。没有断言词长最短，WS(5) 的精确值未定。
