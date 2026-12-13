# Affine-fold verification record

All lengths below are for the specified palette family, not unrestricted WS(5).
Counts use the fixed source color labels. Simultaneously negated parameters
are identified as specified in the note.

| Test | Parameter triples | Result |
| --- | ---: | --- |
| 202, no exception | 6,365,971 | none, in both enumerators |
| 201, no exception | 6,365,971 | only (220,109,0) |
| 135, pure shift, no exception | 64,584 | none |
| 134, pure shift, no exception | 64,584 | only (263,1,55) |
| 202, at most one exception | 6,365,971 | only (220,109,0,202), in both enumerators |
| 203, at most one exception | 6,365,971 | none, in the reference enumeration |

The independent one-exception scan performed 2,456,943 explicit relaxed
tests after sound conflict filtering. Its final lines were:

```text
FOUND 202 220 109 0 202
TOTAL 202 6365971 1 2456943 11056852
```

With fixed parameters (220,109,0), the independent counter returned
443,625,727,968 words of length 201 with no relaxation and 2,318,855,872
of length 202 with only site 202 free. Only label 4 extends a valid
201-word to 202 in this calculation. With both sites 202 and 203 free,
propagation rejects length 203 before branching. This last check also
proves the global one-exception length-203 statement **within the family**:
any such word must have a classified length-202 prefix.
