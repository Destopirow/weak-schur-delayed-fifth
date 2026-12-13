# A Boundary Certificate for WS(5) at Most 647

**207 ≤ WS(5) ≤ 647.** A subsequent [recursive certificate](../recursive/README.md) gives **WS(5) ≤ 645**. The 647 result in this note is an unconditional, computer-assisted upper bound. The number 647 is an upper bound, not a claimed construction or exact value. The [separate elementary proof](note.pdf) gives 649.

[Paper and counting argument (PDF)](computational.pdf) · [LaTeX source](computational.tex)

The certificate keeps only the first 60 and last 30 positions of a hypothetical 648-element coloring. Shifted-intersection counts constrain all deficit patterns, and the resulting endpoint formula is unsatisfiable. No assumption is made about the fifth color's first position or about proximity to a 207-element construction.

## Replay

Using Python 3, gzip, and [drat-trim](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985), run from the repository root:

    python3 upper-bound/computational/make_boundary_cnf.py upper-bound/computational/boundary-648-30.json /tmp/ws-648.cnf
    gzip -dc upper-bound/computational/boundary-648-30.core.gz | drat-trim /tmp/ws-648.cnf -I -w -U

The intermediate 649 contradiction can be replayed with boundary-649-16.json and boundary-649-16.core.gz. The generator does not require the discovery solver. The companion independent_encoder.py optionally rebuilds the same necessary conditions using different auxiliaries, then searches for its own refutation (install python-sat==1.9.dev27 for that script). Pass a manifest and an output prefix, then verify its .cnf and .drat with drat-trim.

中文摘要：利用两端窗口内的移位交集计数，排除长度 649 和 648 的五色弱 Schur 染色。经独立编码和证书复核，得到无条件上界 647。当前范围为 **207 ≤ WS(5) ≤ 647**。
