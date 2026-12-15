# Each colour has at most 64 odd sites at length 208

In every hypothetical five-colour weak Schur partition of [1,208], each colour contains **at most 64 odd sites**. Weak Schur here forbids a monochromatic triple x+y=z with x<y.

The published first-65-even restriction forces each colour to occur among the first 65 even positions. Conditioning on such an anchor turns the odd sites into short disjoint paths. Only the anchor at the 65th even site can allow an independent set of 65 odds. An exact enumeration of 1,458 candidates, combined with published early-occurrence and late-deletion results, excludes this last case.

- [Proof, independent audit, and pinned dependencies](PROOF.md)
- Main replay: `node audit-ws5-parity-cap64.js`
- Larger diagnostic replay for the weaker constraint: `node audit-ws5-parity-anchors-independent.js`

The new replays require Node.js and no external packages. They check the new finite enumeration; upstream RUP certificates are separate and linked in the proof. The previous sole 65-site pattern from a weaker filter is not a realizable equality case. The standalone three-hole four-colour instance is not decided by this argument.

This neither decides colourability of [1,208] nor changes **207 ≤ WS(5) ≤ 641**.

中文索引：弱 Schur 数、五色弱无和分割、第 208 项、单色奇数上限、偶位锚点。
