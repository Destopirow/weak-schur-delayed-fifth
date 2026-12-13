# A conditional upper bound of 128 on the colour class of 1

In any weak five-colouring of an integer interval $[1,N]$, if 1 and 2 have different colours, at most **128** sites have the colour of 1. No tightness assertion is made. This is a bound on one colour class, and it does not improve the unrestricted $WS(5)$ numerical bound.

[Proof and the finite window reduction](paper.md)

Verification needs only Python 3 and its standard library. The first command checks the short search over possible colour masks. The second independently constructs the SAT encoding from shift tests and verifies the six-line RUP refutation by reverse unit propagation in Python, with no solver dependency.

    python3 -B origin_pure.py
    python3 -B check_rup.py shift-tests.json origin2.rup /tmp/first-colour-128.cnf

The CNF has 1,697 variables and 5,630 clauses. Its SHA-256 is 1901e545a77043a6dc69d0010fc2ef5789c61381b1e064f21d7b946dd8380e38.

Search terms: weak Schur number WS(5); first colour size; positions 1 and 2 have different colours; size at most 128; endpoint deficit; six-step RUP.
