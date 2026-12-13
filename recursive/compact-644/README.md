# Smaller replay for the 644-element weak Schur exclusion

This is an alternative refutation for length 644, by the same recursive shift method. It does **not** change the bound **WS(5) ≤ 643**. It uses 8,344 pair tests and 13,661 recursive tests. The public encoder derives a formula with **56,661 variables and 276,168 clauses**, compared with 191,414 variables and 951,457 clauses in the initial length-644 package.

Using [drat-trim at 2e3b2dc](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985), run from this directory:

    sha256sum -c SHA256SUMS
    work=$(mktemp -d)
    gzip -dc instance.json.gz > "$work/instance.json"
    python3 -B ../sum_cert.py "$work/instance.json" "$work/instance.cnf"
    cat proof/part-* | gzip -dc |
      drat-trim "$work/instance.cnf" -I -w -U

The decompressed JSON SHA-256 is `20cfe75c3b67ff2dd6edb688210ad77177aa52aadf516fc9d6cf99409a69368f`. The rebuilt DIMACS SHA-256 is `a5c8283a73866ff0ba396340226011da2e96d3d77ad80074a82b5e454a5e2b6b`. The concatenated compressed proof SHA-256 is `c01dd9ca8bacc3ca8b15f519832ace810250160fd51e78a15b64c632d72a9955`. This is a reverse-unit-propagation-only refutation.

## Optional LRAT conversion and faster repeat checks

Generate the LRAT hints once, then verify the resulting file with [the independent lrat-check program from the same pinned revision](https://github.com/marijnheule/drat-trim/blob/2e3b2dc0ecf938addbd779d42877b6ed69d9a985/lrat-check.c). Here the first command replaces the ordinary drat-trim replay above; it performs the replay while generating the LRAT file.

    cat proof/part-* | gzip -dc |
      drat-trim "$work/instance.cnf" -I -w -U -L "$work/replay.lrat"
    python3 -B normalize_dimacs.py "$work/instance.cnf" "$work/normalized.cnf"
    lrat-check "$work/normalized.cnf" "$work/replay.lrat"

The normalization removes 2,603 repeated literals without changing clause order or numbering. It is needed because the strict LRAT checker treats duplicate unassigned entries as multiple entries in a hint. Normalized formula SHA-256: `ec3f8dbb45b82021c9d05821ee242a5615d4a68d211fab620b2ecc307c55398c`. LRAT SHA-256 from the pinned conversion: `4723ff6f393cb1f0978652b2ed305882345b7f0e59b351c774215b846a87b532`. The derived LRAT is about 203 MB and is not committed. Conversion takes longer than checking; the independent LRAT check took about 11 seconds on one internal rerun.
