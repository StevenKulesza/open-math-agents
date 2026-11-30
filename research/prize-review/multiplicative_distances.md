# Distinct distances from a set of bounded multiplicative rank

Identify the Euclidean plane with $\mathbb C$. Suppose that after a similarity one color class $A$ of $n$ points lies in a multiplicative group $\Gamma\subset\mathbb C^\times$ of torsion-free rank $r$. The other color is arbitrary. From **each nonzero pin** $b$ one sees at least $n/M(r)$ distinct distances to $A$, where one may take

$$
M(r)=2+\exp(18^9(r+1)).
$$

The pin at the origin can be exceptional. A second color with at least two distinct points always contains a nonzero pin in the chosen coordinates. In particular ranks $r=o(\log\log n)$ cannot yield the construction in Erdős 661. This also gives a restriction for the one-color problem 89.

**Proof.** Fix a circle of radius $R$ centered at $b\ne0$. For $z\in\Gamma$ on this circle write $D=R^2-|b|^2$. If $D\ne0$, its equation is

$$
(z\bar z-\bar b z-b\bar z)/D=1 .
$$

The triples $(z\bar z,z,\bar z)$ form the image of $\Gamma$ under an injective group homomorphism and have rank $r$, even if conjugation does not preserve $\Gamma$. By the Evertse–Schlickewei–Schmidt unit-equation theorem with three variables, the nondegenerate solutions number at most $\exp(18^9(r+1))$. A vanishing subsum of the first two or the first and third terms forces $z=b$, possible only for the singleton circle $R=0$. Cancellation of the last two puts $z$ on the line $\Re(\bar b z)=0$, which meets the circle in at most two points. Individual terms are nonzero. This proves the bound in this case.

If $D=0$, division by $z\bar z$ gives $\bar b/\bar z+b/z=1$. The pairs $(1/\bar z,1/z)$ again form a rank-$r$ group. There are no vanishing proper subsums, so the same theorem with two variables gives at most $\exp(12^6(r+1))$ solutions.

Count points on each distinct distance circle to get the pinned bound. When $r=o(\log\log n)$ the denominator is $(\log n)^{o(1)}$. The argument permits arbitrary torsion, arbitrary complex generators and arbitrary heights.

[Evertse, Schlickewei and Schmidt, Theorem 1.1](https://annals.math.princeton.edu/2002/155-3/p04) · [Erdős 661](https://www.erdosproblems.com/661) · [Erdős 89](https://www.erdosproblems.com/89)
