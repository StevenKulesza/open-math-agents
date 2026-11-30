# Homogeneous subspaces for polynomial Ramsey colorings

Consider a binary coloring of the $r$-subsets of $\mathbb F_2^m$. Suppose a Boolean polynomial $P(x_1,\ldots,x_r)$ of total degree at most $d$ gives the color on distinct arguments in every order. Its values on repeated arguments can be arbitrary. A subspace $U$ on which $P$ is constant on $U^r$ gives a homogeneous set of $2^{\dim U}$ vertices.

A sufficient condition to extend such a $t$-dimensional $U$ by one dimension, preserving the same color, is

$$
m-t>(2^r-1)\sum_{j=0}^{d-1}(d-j)\binom{rt}{j}.
$$

The argument is a product-subspace application of Chevalley–Warning, related to the flat arguments for low-degree polynomials of Cohen and Tal.

Choose a basis of $U$. Write each $x_i$ as a linear combination of it, with $rt$ independent scalar coordinates in total. Seek $v$ in a fixed linear complement of $U$. For each nonzero mask $e\in\mathbb F_2^r$, expand

$$
P(x_1+e_1v,\ldots,x_r+e_rv)-P(x_1,\ldots,x_r)
$$

in multilinear monomials in the scalar coordinates of the $x_i$. Each term in the difference contains a coordinate of $v$ before Boolean reduction. The coefficient of a degree-$j$ scalar monomial is a polynomial in $v$ of degree at most $d-j$, vanishing at zero. Thus only $j\le d-1$ can contribute. The displayed bound is an upper bound for the sum of degrees of all the nonzero coefficient equations. If it is less than the complement dimension, Chevalley–Warning gives an even number of common zeros. Zero is one of them, so a nonzero common zero extends $U$ as required. The induction starts at $U=\{0\}$ with color $P(0,\ldots,0)$.

**Graphs, Erdős 78.** If $r=2$ and $d\le(\log_2 m)/10$, this procedure produces a homogeneous set of size at least $m^2$ for all sufficiently large $m$. Put $T=\lceil2\log_2 m\rceil$ and use the extension test up to $t<T$. Its cost is at most $3d\sum_{j=0}^{d}\binom{2T}{j}\le3d(2eT/d)^d$ for $1\le d\le2T$. The last expression increases with $d$ in this range. At $d=(\log_2m)/10$ it is at most $m^{0.7+o(1)}$, which is less than $m-T$. Degree zero is immediate. Consequently a family on $N=2^m$ with all homogeneous sets of size $O(\log N)$ must eventually have degree greater than $0.1\log_2\log_2 N$. The coefficients may vary freely with $m$.

**Triple colorings, Erdős 564.** If $H$ is the maximum size of a homogeneous set, then

$$
m\le\log_2 H+7d H^3.
$$

Take a largest constant product-subspace through zero, of dimension $t$. If the extension test held it would extend. Its cost is at most $7d\,2^{3t}$. Since $2^t\le H$, the inequality follows, also when $t=m$. Thus for configurations on $N=2^m$ achieving homogeneous size $H=O(\log m)$, the adjacency polynomial must have degree $\Omega(m/(\log m)^3)$. This applies to polynomials of the three vertex labels jointly. Neither degree condition gives the requested Ramsey construction.

[Cohen and Tal, *Two Structural Results for Low Degree Polynomials and Applications*](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.680) · [Erdős 78](https://www.erdosproblems.com/78) · [Erdős 564](https://www.erdosproblems.com/564)
