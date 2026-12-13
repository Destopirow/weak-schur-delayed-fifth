# Exact three-shift census in the known length-207 component

A normalized three-shift pattern starts with offset zero and has two positive offsets with distinct colors. Call it saturated if it has ten common starts. We count within the **labeled** [Rowley–Vicenzi recoloring component](../README.md), not over all valid colorings of length 207.

In the entire component the only common starts of a saturated profile are
`36,40,44,48,52,56,60,64,68,72`, in color 1. The other shifts are:

- offset `2,6,…,110`, in color 0 (28 choices);
- offset `11,15,…,55` or `65,69,…,109`, in color 4 (24 choices).

The normal form realizes all 672 profiles simultaneously. Among the 7,291,238,011,864 label-preserving component words, **1,194,109,030,424** realize at least one profile and **106** realize all 672. The total, summing the number of profiles over every word, is **8,400,989,529,401**. These are component statistics, not bounds on unrestricted WS(5).

## Enumeration and exact counting

For each ordered triple of colors and pair of positive offsets, intersect translated marginal color domains. A candidate pair of starts is excluded if the shifts would assign two colors to a common site or no possible color on their distance satisfies the forced old-shift equality. Enumerate every ten-clique in this necessary graph. For each surviving clique, test its 30 prescriptions: keep requested colors, put unspecified ordinary positions at their safe defaults, and try all four choices at the two special positions 192 and 204. A default assignment to an ordinary position is safe within the verified marginal domains because it cannot complete any forbidden triple regardless of the other sites' allowed choices. The generator verifies this directly. This leaves exactly the 672 simultaneously realized profiles above.

Once those profiles are known, a word realizes a number equal to the product of the available color-0 and color-4 window counts, **but only when position 52 also has color 1**. All other starts in the base progression are frozen. The three shifted windows run down disjoint residue tracks. Fix the two special sites and branch on the residual monochromatic-triple constraints over the two nondefault labels. At leaves with no active constraints, the remaining choices factor. A run-length dynamic program on each of the three tracks counts ten-site monochromatic windows, tracking the last run length truncated at nine and the total number of qualifying windows. Convolve the last two tracks and multiply by the independent choices off the tracks. Keep distinct layers for color 1 or 2 at 52. Fixed-color recounts reproduce both layers independently.

The table consists of rows **color at 52, available color-0 shifts, available color-4 shifts, word count**. For the color-2 layer the actual number of saturated profiles is zero even when both shift windows are present. A direct regression check changes only positions 52 and 204 in the archived normal form; the word is valid and has all the shifted windows, but the base progression fails. This is why the color-52 gate must not be dropped.

Each intersection of specified saturation conditions is geodesically convex in the single-site graph. Every required site has its safe default as its prescribed label. Resetting those sites to their defaults maps any coloring in the component back into the intersection. An edge either remains a legal single-site edge or collapses. Any path between intersection members that leaves the intersection changes a pinned site on some edge, which collapses, so such a path cannot be shortest.

The [distance addendum](radii/README.md) gives exact maximum distances 5 to any saturation and 26 to simultaneous saturation of every profile.

## Replay

Run from this directory with Python 3, a C++17 compiler and Bash:

    sha256sum -c SHA256SUMS
    bash replay.sh

The script independently regenerates the finite list, verifies all profiles in the normal form, tests the color-52 counterexample, counts both layers and reruns each fixed-color branch. No SAT solver or network connection is required. The frozen-site data and default word are in the parent directory's [component.json](../component.json).

Related construction: [Vicenzi et al., arXiv:2611.22032](https://arxiv.org/abs/2611.22032). This census concerns profiles within the particular component, not just the supplied example words.
