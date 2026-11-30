# Rich lines on polynomial graphs with integer abscissae

Let $f$ be a real polynomial of degree $k\ge4$, and take $n$ points on its graph with distinct integer abscissae in $[0,H]$, where $H\ge2$. The number of lines containing $k$ of the points is at most

$$
O_{k,\varepsilon}(nH^{1/2+\varepsilon}).
$$

For $k=4$ the stronger bound $O_\varepsilon(nH^\varepsilon)$ holds. In particular the first bound is subquadratic when $H\le n^{2-\delta}$ for a fixed $\delta>0$, and the quartic bound is almost linear for any polynomial span. The same conclusions hold after an invertible affine change of coordinates. The polynomial and its real coefficients can vary with the configuration.

**All degrees.** Fix an abscissa $a$ from the set and put $h_a(X)=(f(X)-f(a))/(X-a)$, a polynomial of degree $k-1$. If a $k$-point line passes through $(a,f(a))$, its other $k-1$ abscissae have the same $h_a$-value, equal to its slope. Consider the plane curve $h_a(U)=h_a(V)$. Besides the diagonal, at most one real line is a component. Indeed, neither a horizontal nor a vertical line qualifies. A further line would give an identity $h_a(U)=h_a(uU+v)$. Comparing leading terms yields $u^{k-1}=1$. A translation preserving a nonconstant polynomial is trivial. There is at most one reflection because the composition of two distinct reflections is a nontrivial translation.

Among the $k-1\ge3$ other abscissae choose one as $U$. At least two choices of $V\ne U$ remain, so at least one pair avoids both the diagonal and the possible reflection line. The number of integer pairs off the line components in $[0,H]^2$ is $O_{k,\varepsilon}(H^{1/2+\varepsilon})$. Apply the uniform Bombieri–Pila bound $O_{d,\varepsilon}(H^{1/d+\varepsilon})$ to each absolutely irreducible real component of degree $d\ge2$. A non-real component has real points only on its intersection with its distinct conjugate, of bounded size by Bézout. Each pair determines the slope $h_a(U)$, hence at most one line through the fixed point. Summing over $a$ proves the claim.

**Quartics.** On any four-point line the abscissae are all four roots of $f(X)-mX-b$. Their sum and the sum of their squares are independent of the line by the top three coefficients and Viète's relations. After fixing one abscissa $a$, the three remaining roots $b<c<d$ have a fixed sum $S$ and squared sum $T$. Their positive gaps $u=c-b$ and $v=d-c$ satisfy

$$
u^2+uv+v^2=(3T-S^2)/2=:N.
$$

Here $1\le N\le3H^2$, and $S$ and the gaps recover the triple. The classical Eisenstein norm formula bounds the number of integer pairs with that norm by $6\tau(N)$, which is $O_\varepsilon(H^\varepsilon)$ by the divisor bound. This counts the lines through $a$ and proves the stronger estimate. An unrestricted real configuration need not admit these arithmetic coordinates.

[Pila, *Density of integer points on plane algebraic curves*](https://people.maths.ox.ac.uk/pila/alcurves.pdf) · [Erdős 588](https://www.erdosproblems.com/588) · [Erdős 101](https://www.erdosproblems.com/101)
