# Directional influence and squares in the hypercube

Take any subgraph of the \(n\)-cube, \(n\ge2\). Write its edge density as \(p\). For direction \(i\), let \(f_i\) be the Boolean indicator of the edge, considered as a function of the other \(n-1\) bits under uniform measure. Write \(I(f_i)\) for the sum over those bits of their flip probabilities. Let \(s\) be the fraction of two-dimensional faces with all four edges present. Then

\[
p\le \tfrac12 + \frac{\sum_i I(f_i)}{2n(n-1)} + \tfrac12 s.
\]

Fix two directions \(i,j\), then fix the remaining bits. Let \(a,b\in\{0,1,2\}\) be the numbers of present edges in each direction on that square. Pointwise,
\[
a+b\le 2+\mathbf1_{a=1}+\mathbf1_{b=1}+2\mathbf1_{a=b=2}.
\]
Indeed the only totals above two are three (one direction contributes exactly one) and four. On averaging, the left side is twice the sum of the two directional densities. The two flip terms are precisely the corresponding cross-influences. Summing over unordered pairs gives the claimed inequality.

In particular a square-free subgraph of density \(1/2+\varepsilon\) requires mean total influence at least \(2\varepsilon(n-1)\). This applies to arbitrary, separately chosen edge rules. In the special case where each direction's rule is unate (monotone after its own subset of input bits is complemented), the density is at most \(1/2+1/(2\sqrt{n-1})\). This includes arbitrary direction-specific linear threshold rules. To check the bound, complement the appropriate coordinates, use independent signs \(X_j\), and let \(g=2f-1\). Monotonicity gives \(\mathrm{Inf}_j(f)=\mathbb E[gX_j]\) by conditioning on all other coordinates. Cauchy–Schwarz and \(g^2=1\) give \(I(f)\le\sqrt{n-1}\). Similarly, a direction rule depending on at most \(k\) other bits has influence at most \(k\), giving \(p\le1/2+k/(2(n-1))\) in a square-free graph.

The unrestricted case allows direction rules of linear total influence. The estimate does not bound such rules by the conjectured density.

[Erdős Problem 86](https://www.erdosproblems.com/86)
