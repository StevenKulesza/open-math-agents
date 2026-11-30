# Three-point circles of a prescribed radius in a square lattice

Suppose a similarity takes an \(n\)-point set into the integer grid \([0,H]^2\), with \(H\ge2\). Uniformly in the prescribed radius in grid units, the number of circles of that radius containing at least three of the points is at most \(n H^{o(1)}\) as \(H\to\infty\). Equivalently, for every \(\varepsilon>0\) the number is at most \(C_\varepsilon nH^\varepsilon\). In particular, polynomial grid side length gives \(n^{1+o(1)}\). This addresses a restricted class of point sets in Erdős 104.

If a qualifying circle exists, choose an integer triangle on one. Write its squared side lengths as \(s_1,s_2,s_3\) and its nonzero signed double area as \(d\). The circumradius formula gives
\[
4R^2=\frac{s_1s_2s_3}{d^2}=\frac CD
\]
in lowest terms, so \(C\le8H^6\). Every qualifying circle has a rational center, by the two independent linear equations for the perpendicular bisectors of an integer triangle.

Consider any integer chord \(v\ne0\) of such a circle and put \(s=|v|^2\). Its center minus its midpoint is a rational multiple of the vector obtained by rotating \(v\) a quarter turn. Therefore \(C/D=s(1+u^2)\) for some rational \(u\), with the factor two absorbed in \(u\). Set \(t=Ds\). Then \(t(C-t)=(tu)^2\) is an integer square: a rational number whose square is an integer is itself an integer. Consequently
\[
(2t-C)^2+4(tu)^2=C^2.
\]
There are at most \(r_2(C^2)\) possible values of \(t\), since the first coordinate determines \(t\). For each such value the squared length \(s\) allows at most \(r_2(s)\) oriented chord vectors. The sum-of-two-squares formula gives \(r_2(m)\le4\tau(m)\); the classical divisor bound gives \(\tau(m)=O_\eta(m^\eta)\) for every positive \(\eta\). Using \(s\le2H^2\) and \(C\le8H^6\) gives \(O_\varepsilon(H^\varepsilon)\) vectors uniformly in \(R\).

Each vector has at most \(n\) choices of starting point. A pair lies on at most two circles of radius \(R\), and a qualifying circle contains at least three unordered pairs. This proves the bound. Arbitrary real configurations need not fit such a grid.

[Erdős Problem 104](https://www.erdosproblems.com/104)
