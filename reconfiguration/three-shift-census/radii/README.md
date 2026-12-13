# Distances 5 and 26 to saturation in the labelled 207 component

Use graph distance under legal single-position recoloring within the [known length-207 component](../../README.md). For each component word consider its distance to:

1. the set of words realizing **at least one** of the 672 known three-shift profiles;
2. the set of words realizing **all 672** profiles at the same time.

The two maximum distances are **5** and **26**, respectively. The same [valid word](witness.txt) attains both. These are restricted distances in this component, not the component diameter and not an unrestricted bound on WS(5).

A specified saturation profile pins some positions to their safe default colors. Its intersection with any other such constraints is nonempty (the normal form belongs) and geodesically convex as in the [census](../README.md). Resetting the pinned sites to default one at a time is legal; any path to the set must change every initially mismatched pinned site. Thus the exact distance is simply the number of mismatched pinned sites.

For the first maximum, the base progression needs only the potentially varying site 52 to match its default. The color-0 and color-4 tracks are disjoint from the base and each other, so the distance is the mismatch at 52 (0 or 1) plus the minimum mismatch over a color-0 window and the minimum over a color-4 window. To refute distance at least six, enumerate allocations of six among those three nonnegative terms, require at least each chosen threshold, and require every window of the corresponding track to meet that threshold. If a window has m variable positions and its threshold is a, add clauses denying any subset of m+1−a matches. Inactivated thresholds contribute no restriction. For the second maximum, use a unary prefix counter to require at least 27 mismatches on the union of all prescribed sites. Both formulations also require the ordinary weak Schur constraints and the verified component domains.

## Replay

Use Python 3, Bash, gzip, and [drat-trim at 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985):

    sha256sum -c SHA256SUMS
    bash replay.sh

The script directly checks the extremizer against all weak Schur triples and all component constraints, then checks two small RUP certificates. It requires no SAT solver.
