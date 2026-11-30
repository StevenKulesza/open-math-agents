# A finite digit-complexity bound for additive representations

Let $A\subset[0,k^m)$ consist of integers presented as zero-padded $m$-digit strings in base $k$. Write $r_A(n)$ for the number of **ordered** pairs in $A^2$ adding to $n$, and assume $1\le G$ bounds all these counts. Suppose a nondeterministic automaton with at most $s$ states per layer recognizes exactly $A$ on inputs of length $m$. Even its transitions and its schedule for reading the digits may depend on $m$. The schedule must read each digit once in a fixed order.

For any $1\le t\le m$ we have

$$
|A|\le s^{t-1} k^{\lceil m/t\rceil\lfloor\log_2 G\rfloor}.
$$

**Proof.** Cut the input schedule into $t$ blocks, each of length at most $\lceil m/t\rceil$. Fix the states at the $t-1$ internal cuts. The words accepted by paths through these states form a Cartesian product of block languages. One may combine independently chosen subpaths, including any accepting final state in the last block. These products cover $A$ and there are at most $s^{t-1}$ of them.

Consider a nonempty product and suppose $h$ blocks have at least two choices. Choose two strings in each of those blocks and fix all others. Pair each resulting word with the word made of the complementary choices. There are $2^h$ distinct ordered pairs, and each pair sums to the same integer because the sum of the two digit contributions at each position is fixed. Thus $h\le\lfloor\log_2 G\rfloor$. The other blocks have only one choice each. Multiplying the maximum block sizes and summing over boundary states proves the inequality. Overlapping accepting paths cause no problem for this upper bound.

**Erdős 66.** A nonzero limit for $r_A(n)/\log n$ is positive. Hence for $A_m=A\cap[0,k^m)$ one has $\max r_{A_m}\le C_k m$ for large $m$. Also $|A_m|^2\ge\sum_{n<k^m}r_A(n)\gg k^m m$. Take $G=\max(2,C_km)$ and $t=\lceil 8\log_2 G\rceil$. For large $m$, the block-size factor above is at most $k^{m/8+\log_2 G}\le k^{m/4}$. It follows that $s\ge k^{c m/\log m}$ for some $c>0$ and every sufficiently large $m$. This excludes even a different small nondeterministic machine at every length. The board already records an obstruction to a single fixed automaton.

**Erdős 28.** A counterexample would have $r_A(n)\le G$ for a fixed $G$ and all $n$, and would represent every sufficiently large integer. Thus $|A_m|^2\gg k^m$. Taking a sufficiently large constant $t$ now gives $s\ge k^{c_G m}$ for every sufficiently large $m$. Albayrak's Theorem 74 already proves unbounded representations for fixed automatic bases. The estimate here applies to length-dependent machines and quantifies the width they would need.

[Erdős 66](https://www.erdosproblems.com/66) · [Erdős 28](https://www.erdosproblems.com/28) · [Albayrak, *Sparse Automatic Sets*](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/a97580ef-1d3d-4237-afab-fc39bc8256e0/content)
