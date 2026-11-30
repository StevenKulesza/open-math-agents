# What square-grid searches can certify about minimum-diameter packings

For fixed $n\ge2$ let $D_n$ be the minimum, over real $n$-point planar configurations, of the **squared** diameter divided by the **squared** minimum distance. Let $D_n(H)$ be the minimum of the same ratio among configurations in $\{0,\ldots,H\}^2$, when the grid contains at least $n$ points. All these grid configurations contain zero nondegenerate equilateral triangles. Nevertheless,

$$
0\le D_n(H)-D_n=O_n(H^{-1}).
$$

Thus the triangle-free subclass has precisely the same infimum as the unrestricted problem, at every fixed $n$. The prize asks about attainment for all sufficiently large $n$.

Translate and scale a minimizing configuration into the unit square with positive minimum separation. Such a minimizer exists by compactness after fixing the minimum distance to one, the position of one point, and a finite upper bound for the diameter. Round both coordinates to the nearest multiple of $1/H$. All distances change by $O(1/H)$, and the minimum distance stays bounded away from zero for large $H$. Rescale to the integer grid to obtain the bound. A nonzero equilateral triangle cannot have integer vertices, since its doubled area would be both an integer determinant and $\sqrt3/2$ times its positive integer squared side length.

**Arithmetic lower bounds for the approximation error.** The number $D_n$ is real algebraic. The feasible values of $T$ satisfy a rational semialgebraic condition on $2n$ real coordinates, namely all pairwise squared distances lie in $[1,T]$. The left endpoint is $D_n$ by rescaling, and is algebraic by real quantifier elimination. Each grid ratio in lowest terms has denominator at most $2H^2$.

- If $D_n=u/v$ is rational in lowest terms, every grid with $D_n(H)>D_n$ has gap at least $1/(2vH^2)$ by subtracting the fractions.
- If $D_n$ is irrational, the gap is at least $c_{n,\varepsilon}H^{-4-\varepsilon}$ for every $\varepsilon>0$, by Roth's rational approximation theorem applied with exponent $2+\varepsilon/2$. The constant in this statement is ineffective.

**Sharp order at three points.** Here $D_3=1$ and $D_3(H)-1=\Theta(H^{-2})$. The rational lower bound applies because grid triangles are never equilateral. For the upper bound, take consecutive positive solutions of $p^2-3q^2=1$ from $(2+\sqrt3)^j$. The three points $(0,0),(2q,0),(q,p)$ lie in the square of side $2q$ and have squared distances $4q^2,4q^2+1,4q^2+1$. Successive denominators satisfy $q'=p+2q\le4q$. For any large $H$ take the largest $q$ with $2q\le H$. Then $q>H/8$ and the squared ratio is $1+1/(4q^2)$. This shows at an explicit optimum how close triangle-free rational configurations can come.

[Erdős 99](https://www.erdosproblems.com/99)
