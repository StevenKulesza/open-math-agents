# An approximation obstruction to a finite derivative of the totient distribution

Let $F$ be the limiting distribution function of $\varphi(n)/n$, and take $x\in(0,1)$. If $F$ has a finite derivative at $x$, then

$$
\liminf_{\substack{m\to\infty\\m\ \mathrm{squarefree}}}
    (\log m)\,|mx-\varphi(m)|>0.
$$

In particular, a sequence of totient ratios approximating $x$ to $o(1/(m\log m))$ forces infinite upper symmetric density at $x$. This supplies an arithmetic restriction on possible positive-derivative points in Erdős 50.

Use the independent-prime model for this distribution. Include each prime $p$ independently with probability $1/p$ and take the product of the selected factors $1-1/p$. Independence on each finite set of primes follows from the Chinese remainder theorem. The expected tail loss past $y$ is at most $\sum_{p>y}p^{-2}$ both in the random model and in the integer averages (the proportion of multiples of $p$ up to a given bound is at most $1/p$). This justifies passage to the limiting distribution.

For squarefree $m$, put $r=\varphi(m)/m$ and take an integer $y\ge\max(2,P^+(m))$. The event that the selected primes up to $y$ are exactly the divisors of $m$ has probability

$$
\frac1{\varphi(m)}\prod_{p\le y}(1-1/p)\gg\frac1{\varphi(m)\log(2y)}
$$

by Mertens' product theorem. Independently, the expected decrease from the tail is at most $\sum_{k>y}k^{-2}\le1/y$, since the decrease of a product of numbers in $[0,1]$ is at most the sum of the individual decreases. Hence with probability at least $1/2$ the final value is in $[r-2/y,r]$. This gives a uniform lower bound for the mass of that interval.

Suppose along a sequence of squarefree $m$ the claimed liminf is zero, passing to a subsequence where $(\log m)|mx-\varphi(m)|\to0$. Set $h=\max(|x-r|,1/(m(\log m)^2))$ and $y=\lceil2/h\rceil$. Then $m h\log m\to0$, $y\ge m$ eventually, and $\log(2y)=O(\log m)$. The preceding interval fits inside $[x-2h,x+2h]$. Its mass divided by $4h$ is $\gg1/(m h\log m)\to\infty$. Continuity of $F$ identifies this with a lower bound on the symmetric difference quotient. Finite differentiability is impossible.

For example, choose distinct increasing primes with $m_j=\prod_{i\le j}p_i$ and $p_{j+1}>m_j^{j+2}$. At $x=\prod_i(1-1/p_i)$ the error of the $j$th totient ratio is positive and at most $\sum_{i>j}1/p_i\ll1/p_{j+1}$. These give explicit prescriptions for transcendental examples by Liouville's theorem and the unbounded approximation exponents. The general positive-derivative question is still open.

[Erdős 50](https://www.erdosproblems.com/50)
