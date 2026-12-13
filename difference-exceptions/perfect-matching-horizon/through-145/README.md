# Exact perfect-matching extension profile through position 145

This extends the [125-position result](../README.md). In a valid five-colour weak Schur colouring of [1,N], let ten common starts support three differently coloured translates. An old edge joins two starts whose positive difference has one of those three colours. Suppose five disjoint old edges cover the ten starts, and all three translates lie in the first H positions. Then the largest N is:

| Cutoff H for all translated positions | Exact largest N |
| --- | --- |
| H < 80 | No instance |
| 80–105 | 121 |
| 106–139 | 144 |
| 140–145 | 146 |

For H at most 145, the unique geometry supporting length 146 has offsets (0,9,12) and starts (17,22,23,43,53,58,59,64,127,128). Its last translated position is 140. An explicit colouring is [witness146.txt](witness146.txt).

**Consequence for WS(5):** In any valid interval of length N at least 147, ten common starts of three differently coloured translates can occur entirely in the first 145 positions only in one of the [two known shapes](../../matching-two/README.md). Apply the [matching-four theorem](../../matching-four-300/README.md) to the restriction to [1,145], then use the extension profile to exclude a perfect matching in the larger interval. The result holds on d·[1,145] whenever N is at least 147d, by rescaling the restriction to multiples of d. This does not exclude other supports or determine WS(5).

## Certificate and replay

The [same exact geometry reduction](../README.md#enumeration-and-proof) now checks all 9,045 shift choices through cutoff 145. The two shards have 204,034,462 and 187,559,735 compatible full matchings before the fresh-difference two-colour test. The test leaves 38,908 and 33,976 records respectively. The part with all positions at most 125 agrees exactly with the separately generated earlier catalogue of 5,884 matchings.

For every record a full interval witness is checked directly when it exists; 52 and 37 records have such witnesses. For each of the 72,884 records the program independently checks absence of a colouring of the next length by exact constraint propagation and complete branching. A smaller endpoint that is impossible at the very first supported interval is recorded with a sentinel (one less than that first length) and no witness. The two exact verification runs took 797,236 and 684,743 branch nodes respectively. This check does not use a SAT solver. As in the 125-position result, only an ordered shift pair and the five disjoint pairs are encoded; the maximum is taken over all compatible colours of the entire interval.

    sha256sum -c SHA256SUMS
    bash replay.sh
    bash replay.sh --full     # also regenerates all geometric candidates

Requires standard Python 3, Bash, gzip and a GNU C++17 compiler. The full regeneration can take appreciably longer than replay of the impossibility certificates.
