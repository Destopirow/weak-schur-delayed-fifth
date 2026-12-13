# Independent verification record

Read the [theorem and completeness argument](paper.md) before treating
the finite replay as a proof. The checked objects are positive
differences on a set of points, not colorings of an initial interval.

## Geometry and partition of cases

The compiled search was replayed with signed-overflow checking. The
separately grouped double-translated branches and the three other
C++ modes were compared with the reference. The double-translated
raw record stream has 3,273,252 lines. For an independent check of
the reduction of these records, `verification/split_pure_geometry.py`
regenerates the finite and affine lists; the replay compares both
lists byte-for-byte with `src/dpfilter.py`.

| Reference object | Count | SHA-256 |
| --- | ---: | --- |
| Raw double-translated record stream | 3,273,252 | `c130f526ca82dc42fb1fab4f949841b5cd72e0e4b6ba6b37b9a9f08188b784ae` |
| Numerically fixed double-translated records | 893 | `fc72b84a5f1cc701b940679d13282db5a2b4922c8f39ac24a22682a5c176f905` |
| Affine templates after filtering | 6,439 | `699333d41bfbdb0463518cf54b1df1d85c5081780c4864349daa7a953ac6b3fb` |

## Colour contradictions

The independent exact finite verifier checked the 893 fixed cases and
209 cases with one translated pure packet, using 2,001 branch visits.
The two separate translated-ray line families have a short direct
proof at the end of [the arrangement guide](arrangement.md).

The independent affine verifier uses rational row reduction and exact
linear forms. It canonicalizes 6,439 templates to 159 distinct
families, 107 of which have positive solutions of the geometry
constraints. Direct left-end contradictions eliminate 65 of those
families; the other 42 have an explicitly validated symbolic set of
17 points with no three-term arithmetic progression outside the
listed roots. Across these cases, 9,740 roots were examined before
deduplication and rejection of nonphysical configurations. Of the
9,212 distinct positive numerical configurations reached by the
verifier, 9,206 have directly validated progression-free sets
of 17 points; the remaining six fail an exact three-colour search.
These figures count candidates in the proof, not valid colourings.
