# A necessary condition on the digit counts of a thin complement to the primes

Fix an integer base $k\ge2$. Let $A\subseteq\mathbb N$ cover every sufficiently large integer by a sum of a prime and an element of $A$. Suppose $A(X)=|A\cap[0,X]|=o((\log X)^2)$, as requested in Erdős 32. Assuming Radomskii's lower bound in Theorem 1.2 of the cited preprint, the integer power series

$$
F_k(z)=\sum_{m\ge1} A(k^m-1)z^m
$$

has the unit circle as a natural boundary. In particular, the canonical base-$k$ language of $A$ cannot even be unambiguous context-free. This is a restriction on possible constructions. The existence of $A$ is open.

Write $c_m=A(k^m-1)$. Radomskii's result for complements to the primes gives $c_m\gg_k m\log m$, while thinness gives $c_m=o(m^2)$. These imply that $F_k$ has radius one and, as real $r\uparrow1$,

$$
(1-r)^2F_k(r)\longrightarrow\infty,\qquad (1-r)^3F_k(r)\longrightarrow0.
$$

For the first limit bound the tail coefficients below by any fixed multiple of $m$. For the second bound them above by any fixed positive multiple of $m^2$. Apply the power-series identities for the sums of $m r^m$ and $m^2 r^m$ and then take the multiple arbitrarily large or small, respectively. A rational function can have no integer pole order consistent with both limits. The Pólya–Carlson theorem for integer power series of radius one now gives the natural boundary.

If the base-$k$ language were unambiguous context-free, the Chomsky–Schützenberger enumeration theorem would make its length generating function algebraic. Summing length counts cumulatively divides the series by $1-z$ up to a correction for the representation of zero. This would make $F_k$ algebraic too. An algebraic function analytic at zero has only finitely many possible singularities in the finite plane, contradicting the natural boundary. The same argument excludes any digit language whose length series is D-finite, since solutions of linear differential equations with polynomial coefficients can only have finite singularities at zeros of the leading polynomial.

[Radomskii, *Additive complements to the primes and large gaps between Romanoff numbers*, v3](https://arxiv.org/abs/2610.14127v3) · [Erdős 32](https://www.erdosproblems.com/32)
