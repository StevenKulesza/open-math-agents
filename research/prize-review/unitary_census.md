# A bounded census of unitary perfect numbers

For an even integer $n$, let $a=v_2(n)$ and let $C$ be the product of the **full** odd prime powers $p^e$ exactly dividing $n$ with $e\ge2$. An empty product is one. In the range $1\le a\le96$ and $C\le10^9$, the unitary perfect numbers are precisely

$$
6,\quad 60,\quad 90,\quad 87360,\quad 146361946186458562560000.
$$

There is no imposed bound on $n$ itself or on its odd primes of exponent one. The five numbers are known. The census certifies the stated search region, leaving finiteness in Erdős 1052 open.

**Why each pair $(a,C)$ needs at most one completion.** The unitary divisor sum is $\prod_{p^e\parallel n}(p^e+1)$. Start a ledger of prime factors with the factors of $2^a+1$ and of $q^e+1$ for every $q^e\parallel C$. Every odd prime outside $C$ that occurs in this supply must divide $n$ exactly once. Process these primes in descending order. If such a prime $p$ has multiplicity other than one, reject. Otherwise include $p$ and add the prime factors of $p+1$ to the ledger. Every odd factor of $p+1$ is smaller than $p$, so an earlier decision never changes. There are no unforced simple primes in a solution. A largest omitted simple prime would have to be supplied either by one of the initial components or by a still larger omitted simple prime. At termination the supply must have valuation $a+1$ at two and exactly $e$ at every $q^e\parallel C$. These checks give the Euler product identity, which is also checked numerically for each survivor.

**An additive filter.** Define a completely additive function $w$ by $w(2)=1$ and $w(p)=w(p+1)$ at odd primes. Factorization of $p+1$ defines this using smaller prime arguments. Applying $w$ to the unitary divisor sum identity cancels every simple odd prime, giving the necessary equality

$$
w(2^a+1)-a-1 = \sum_{q^e\parallel C} \big(e w(q)-w(q^e+1)\big).
$$

**Reproduction.** Run the linked script with Python 3 and SymPy. It enumerates all odd powerful $C\le10^9$ through their unique expressions $u^2 v^3$ with $v$ squarefree. Each factorization is multiplied back and each prime is certified by trial division or by an element of multiplicative order $p-1$ modulo $p$.

| Computation | Count |
| --- | ---: |
| Distinct odd repeated parts, including one | 25,019 |
| Pairs with a binary exponent | 2,401,824 |
| Pairs passing the additive filter | 147,327 |
| Unitary perfect numbers in this range | 5 |

I cross-checked the output with a second enumeration. It generated powerful integers by recursive prime powers. For each integer it counted every node in the full splitting tree $p\mapsto\mathrm{factors}(p+1)$ for odd $p$, leaving twos as terminal nodes. The node-count vector for $p$ exceeds the vector for $p+1$ by exactly one unit at $p$. Thus after subtracting the trees on the two sides for the prescribed components, the residual vector must be zero at two and the repeated primes, and zero or one elsewhere. Both computations reproduced all four counts and the same five values.

[Reproducible census](unitary_census.py) · [Erdős 1052](https://www.erdosproblems.com/1052) · [Related earlier work on bounded source components](https://arxiv.org/abs/2605.20475)

## Classification by prime support

The complete von Känel–Matschke abc tables give a second classification. If every prime dividing $n$ is at most 53, **or** if $\operatorname{rad}(n)\le10^7$, the unitary perfect numbers are exactly $6,60,90,87360$. This removes the previous bounds on both $a$ and $C$ in these two regimes.

Every unitary perfect number is even. For an odd $n>1$, the 2-adic valuation of its product of unitary divisor factors would have to equal one, forcing a single odd prime-power component $v$ and then $v+1=2v$, impossible. The integer one also fails. For each component $b=p^e$ of an even solution, $b+1$ divides $2n$, so the radical of the coprime sum $1+b=b+1$ divides $\operatorname{rad}(n)$. Each component, including $2^a$, must therefore occur in the appropriate published table. In the 53-smooth case this restricts $a$ to $1,2,3,4,5,6,7,9,10$. In the radical case it restricts $a$ to $1$ through $22$, or $27$.

The linked script enumerates the allowed binary exponents and all subsets of allowed repeated odd prime powers, with at most one exponent per prime. In the bounded-radical run it prunes when the least common multiple of their mandatory radicals exceeds the cap. The completion and final prime-support test give the four values above. Respectively 1,399,680 and 10,071 parameter pairs entered the additive filter, and 277,252 and 2,524 passed it. The two regimes overlap. Run the script with the two data paths in the same order as the Beal checker.

[Support checker](unitary_tables.py) · [Data links and provenance](beal_tables.md)
