# A closed recoloring component of 207-element weak Schur partitions

The two public five-color weak Schur colorings of [1,207] by Fred Rowley and by Vicenzi et al. lie in the same connected component under single-position recoloring. With labeled colors, that component has **7,291,238,011,864** colorings. All share **145 fixed positions**. None extends to a valid coloring of [1,208] by appending one color.

[Technical note (PDF)](note.pdf) · [Source](note.tex) · [Machine-checkable component data](component.json)

This does not prove that a coloring of [1,208] is impossible. It proves that a sequence of valid single-position changes to either seed cannot produce a coloring that extends to [1,208]. Reaching a different component would require a move changing more than one position at once, or passing through an invalid coloring.

## Reproduce

From the repository root, run:

    python3 reconfiguration/verify.py

The script uses only Python's standard library. It checks the two input witnesses, proves that changing a single one of the 145 anchors is impossible by unit propagation, calculates the exact permitted colors of the other 62 positions by a complete local search, verifies connectivity by normalization, checks the five pairs preventing extension, and counts all colorings in the component. It compares its result with component.json.

A second count uses a separate C++ program with unit propagation and hypergraph decomposition:

    c++ -O3 -std=c++17 reconfiguration/audit/count_recolor.cc -o /tmp/count-recolor
    /tmp/count-recolor < reconfiguration/audit/count_recolor.in

The compact count instance can be regenerated from component.json by running:

    python3 reconfiguration/audit/make_count_input.py | diff -u reconfiguration/audit/count_recolor.in -

The corresponding weak Schur hypergraph uses only triples a < b, a+b = c, with three distinct positive positions. A color label is part of a vertex of the reconfiguration graph. The displayed count does not multiply by 5!.

## Input provenance

- Fred Rowley's 207-element partition: [author's announcement](https://sites.google.com/view/fredrowley/maths-papers), [plain-text certificate](https://raw.githubusercontent.com/daniel-munro/leaps-in-bounds/main/certificates/weak-schur/weak-schur-5-lower-207.txt) (also listed in OEIS A072842). The staged data file is the same digit word with normalized whitespace.
- [Vicenzi et al., arXiv:2611.22032, §6](https://arxiv.org/html/2611.22032v1#S6), [pinned JSON](https://github.com/rebeccavicenzi/Weak_Schur_Problem_FunSearch/blob/f21786ee926d6535fe01767ad74392bb1c0dd985/experiments/ws5_207_sat/partition_207.json). They already report the 191-position best agreement; the 145 fixed positions and component count are the results here.

中文摘要：两份公开的 207 染色在单点改色图里属于同一个连通分量。该分量包含 7,291,238,011,864 种带标签的染色，145 处始终固定。五种颜色各有一对已固定的同色数，相加为 208，因此这个分量的任何染色都无法直接延拓至 208。这并未确定无约束 WS(5) 的值。

To reproduce the distance table and its maxima, compile the weighted counter:

    c++ -O3 -std=c++17 reconfiguration/audit/count_layers.cc -o /tmp/count-layers
    for pair in 22 23 32 33; do
        python3 reconfiguration/audit/make_count_input.py --pair "$pair" | /tmp/count-layers
    done

The centers with last-normalized pair (2,2) and (2,3) have eccentricities 32 and 31, respectively. The diameter of this component is at most 62.
