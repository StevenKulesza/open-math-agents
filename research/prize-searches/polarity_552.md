# Induced subgraphs of a prime-order orthogonal polarity graph

Let \(p\) be prime. Form the graph on the points of \(\mathrm{PG}(2,p)\) by joining distinct perpendicular points for the standard nondegenerate dot product. Suppose a **nonempty induced subgraph** has minimum degree at least \(p\). If its deletion set \(U\) contains at least four points, then for some point \(c\) it has the form
\[
U=\{c\}\cup T,\qquad T\subseteq c^\perp.
\]

**Proof.** For distinct deleted points \(x,y\), the point \(z=x^\perp\cap y^\perp\) must be deleted. If it survived, it would have lost two neighbors from its original degree of at most \(p+1\). Thus every line spanned by deleted points has its pole in \(U\). The intersection of any two distinct lines spanned by deleted points is also in \(U\), by applying the same rule to their distinct poles.

A projective quadrangle generates the entire prime projective plane by these joins and intersections. To see this, put its four points by a projectivity at the affine origin, the horizontal and vertical points at infinity, and \((1,1)\). The axes, the line at infinity, the points \((1,0),(0,1)\), and the slope-one point at infinity are then constructible. From \((k,0)\), draw a slope-one parallel up to the line \(y=1\), then a vertical to the horizontal axis, obtaining \((k+1,0)\). Do the same with the axes swapped. Since \(p\) is prime, this generates both axes, then the whole affine grid by horizontal and vertical intersections, then all points at infinity. A quadrangle in \(U\) would therefore leave no surviving vertex.

A set without a quadrangle is collinear or contained in a line \(L\) plus one point off it. For a noncollinear set start with a triangle. Every further point must lie on one of its three sidelines. If there were additional points in the interiors of two different sidelines, those two points and the two nonshared corners of the triangle would form a quadrangle. Since \(|U|\ge4\), in the noncollinear case at least three deleted points lie on \(L\). Write \(y\) for the off-line point. The poles of the distinct lines from \(y\) to those three points are three distinct members of \(U\cap y^\perp\). No line other than \(L\) contains three members of \(U\), so \(y^\perp=L\) and \(y\) is the required center. In the collinear case take the pole of the containing line. It belongs to \(U\) by the first paragraph.

**Computation at \(p=13\).** The adjoining C++20 verifier checks every center and every subset of its polar line (with the center handled once). Among deletion sizes at least four, exactly **5, 7, and 9** preserve minimum degree at least 13. In particular an induced \(\mathrm{ER}_{13}\) graph with eight deleted points cannot supply a 175-vertex, minimum-degree-13 witness.

At the lower degree threshold 12, the verifier checks an explicit 159-vertex graph with maximum pairwise common-neighbor count one. It gives \(R(C_4,K_{1,147})\ge160\), since its complement has maximum degree \(159-1-12=146\). The classification above applies to induced subgraphs at the higher degree threshold. General four-cycle-free graphs and the asymptotic prize question remain unrestricted.

[Erdős Problem 552](https://www.erdosproblems.com/552)
