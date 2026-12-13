# Rigidity at two small weak Schur difference saturations

- Nine points whose positive differences have a valid weak two-coloring admit exactly two shapes up to translation and positive scaling.
- Ten monochromatic positive points in a valid three-coloring of themselves and their differences either split into five doubling pairs or fall into two explicit exceptional shapes.
- As a consequence, 31 points with three weakly sum-free colors on their differences must have diameter divisible by three. After orientation, their point set contains one of the exceptional shapes plus its anchor. This is a structural necessary condition, not a new numerical bound on WS(5).

[Short proof and references (PDF)](note.pdf) · [LaTeX](note.tex)

## Reproduce from this directory

    python3 nine.py
    g++ -O3 -std=c++17 -ftrapv ten.cc -o /tmp/ten-weak-schur
    /tmp/ten-weak-schur > /tmp/ten-weak-schur.log
    python3 verify_ten.py /tmp/ten-weak-schur.log

The first check prints two valid shapes and tests the overlapping eight-point deletions. The corrected ten-point enumeration does not apply a left-neighbour degree limit. It emits nine unpaired survivors; the independent exact checker confirms two actual shapes and rules out the other seven by distinct-summand equations. The C++ enumeration takes roughly one to two minutes on the tested machine. There is no SAT solver or external package dependency.

The second exceptional set itself already appears within the construction in Table 2 of [Le Bras et al.](https://cdn.aaai.org/ojs/8147/8147-13-11674-1-2-20201228.pdf). The result classifies all exceptions under the stated assumptions and does not claim discovery of the example.
