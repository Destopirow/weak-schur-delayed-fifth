# A One-Conflict Barrier to Extending a 207-Element Weak Schur Coloring

From **Rowley's 207-coloring with label 3 appended** (the fourth color in the fixed labeling), single-position recoloring **cannot reach a valid 208-coloring if each intermediate word has at most one conflict**. The obstruction holds regardless of the number of recoloring steps. A conflict means a monochromatic triple (a,b,a+b) with distinct summands a<b; equal summands do not count.

The direct Vicenzi extension by label 3 has two conflicts, not one: (12,196,208) and (74,134,208). Recoloring either 74 or 134 from label 3 to label 0 yields a one-conflict word in the Rowley component. Both corrections are checked by the verifier.

[Proof note (PDF)](note.pdf) · [LaTeX](note.tex) · [Data and proof hashes](data/SHA256SUMS)

## Exactly which search does this rule out?

There is a closed region defined by 77 fixed coordinates; fixing them is a consequence of the allowed moves from these seeds, not an extra restriction imposed on the moves. Each word in the region has one of twelve listed colored conflicts. Contract connected pieces at fixed conflict, then connect the pieces using single-position moves that change the conflict. The quotient has **16 vertices, 17 edges, and three components of sizes 1, 3, and 12**; the largest quotient component contains all twelve conflict types. Those sizes count quotient vertices, not 208-position colorings. The corresponding exact labeled sizes (in quotient size order 3, 12, 1) are **7,900,076,005,028,858**, **1,923,534,126,318,298**, and **8,207,284,438,880**. The Rowley component is the second one and has exactly 92 frozen positions. The particular 77-point set remains the certified closure rule; the fact that another 15 coordinates are frozen in this component is a separate claim.

Allowing a **second** simultaneous conflict is enough to pass between any pair of the three components. Label them 0 for the three-vertex quotient part, 1 for Rowley, and 2 for the one-vertex quotient part. The exact shortest distances between the sets with conflict budget two are 2 for 0–1, 2 for 0–2, and 4 for 1–2. None of these paths reaches zero conflicts.

The obstruction to a valid 208-coloring is proved only for a conflict budget of one. The exact five-color weak Schur number is not determined.

## All one-conflict extensions of the earlier 207-component

Exactly **6,098,963,691,356** words of the [earlier closed 207-component](../README.md) admit a length-208 extension with at most one conflict. Each has a unique such extension: append label 3. All these extensions lie in the Rowley one-conflict component. This follows by counting the fixed-color pairs of the 145 anchors that sum to 208 and identifying the one possible fiber. The final counts command below checks the pair counts and reproduces the exact extension count.

## Replay

From the repository root, use Python 3, gzip and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    p=reconfiguration/one-defect
    python3 "$p/cert.py" escape /tmp/ws-escape.cnf
    gzip -dc "$p/data/defect-escape.core.gz" | drat-trim /tmp/ws-escape.cnf -I -U -w
    python3 "$p/cert.py" fibre /tmp/ws-fibre.cnf
    gzip -dc "$p/data/defect-fibre.core.gz" | drat-trim /tmp/ws-fibre.cnf -I -U -w
    python3 "$p/quotient.py"
    python3 "$p/bridges.py"

The first proof excludes any word with exactly one disagreement on the protected positions and at most one conflict. The second excludes words in the region that are absent from the union of the twelve certified fibers. The final script enumerates kernels and checks all seventeen cross-fiber edge witnesses; no SAT solver is involved in these commands.

## Reproduce the exact counts and frozen sites

Use Python 3 and a C++17 compiler with unsigned 128-bit integer support:

    p=reconfiguration/one-defect
    python3 "$p/cert.py" main /tmp/ws-main.cnf
    gzip -dc "$p/data/defect-main.core.gz" | drat-trim /tmp/ws-main.cnf -I -U -w
    python3 "$p/audit_counts.py" frozen
    d=$(mktemp -d)
    python3 "$p/audit_counts.py" "$d"
    g++ -O3 -std=c++17 "$p/count_sets.cc" -o "$d/ws-count"
    for j in $(seq 0 11); do "$d/ws-count" "$j" <"$d/count-$j.in" >"$d/count-$j.log"; done
    python3 "$p/audit_counts.py" totals "$d"

The third RUP proof certifies sharper domains after pinning position 18 to its value in the Rowley component. The frozen-site checker verifies 27 movable-site witnesses and checks that the other 92 sites have fixed values under those domains. The count uses the original 77-site region, with no extra pins, and assigns every counted word to its precise quotient component.

Optional modes independent-escape and independent-zero give separately encoded Boolean inputs for a fresh proof of closure and the absence of zero-conflict words. The alternate closure construction requires python-sat; the alternate zero-conflict input uses only standard Python. Both were independently refuted and replayed.

中文：从指定的 208 起点出发，若每次只改一项、始终最多容许一个违例，无论走多少步都不能得到合法染色。它排除的是这类局部搜索，不是 208 染色本身。
