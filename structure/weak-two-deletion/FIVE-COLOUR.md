# Two named classes in a complete weak five-colouring

Suppose $[1,N]$ admits a weak five-colouring, and let $H$ be the positions outside two fixed colour names. Then
\[
  |H|\geq \left\lceil\frac{N-37}{4}\right\rceil.
\]
Together with the [exact two-colour deletion number](README.md) this implies $|H|\geq\max\{0,\lfloor(N-3)/5\rfloor,\lceil(N-37)/4\rceil\}$. In particular, at $N=208$ **any two named classes occupy at most 165 positions**; the other three occupy at least 43. Attainment is not asserted at lengths where existence is itself open.

**Proof.** Write $h=|H|$. Suppose $4h<N-37$. Apply the greedy four-anchor argument in [the tail proof](TAIL.md) to the two-colouring outside $H$. It gives at least $N+1-4(h+1)-6=N-4h-9>28$ distinct one-point extensions of the same four anchors, each satisfying the same edge constraints. All positive differences among the extensions lie in $H$. In a full five-colouring, however, $H$ is itself weakly three-coloured. Its restricted colouring of those positive differences would contradict the [unbounded 28-point difference theorem](../../three-color-differences/unbounded-28/README.md).

**Scope.** The 28-point difference theorem is a prior independently checked result in this repository, used only for this corollary. Neither this corollary nor the separate exact deletion theorem changes the unrestricted numerical bounds for $WS(5)$.
