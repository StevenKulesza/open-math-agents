# How many elements of a digit length can an automatic Sidon set have?

Let $A$ be a Sidon set of positive integers, so an integer has at most one representation as an unordered sum of two elements of $A$. Suppose a deterministic finite automaton with $s$ states accepts the canonical base-$k$ expansions of its elements, for a fixed $k\ge2$. For every positive length $m$, at most $(s+1)(k+1)$ words of length $m$ are accepted. Hence $|A\cap[1,N]|=O_{s,k}(\log(2N))$. Powers of $k$ show that the logarithmic order is attained. In particular a candidate for Erdős 39 cannot be automatic in any base. The same bound gives a zero limit in 1191(i) for this class and rules it out in 1191(ii).

**Proof.** Treat the empty prefix as a separate start state, permit only a nonzero first digit, and direct all subsequent transitions into the original automaton. This uses at most $s+1$ states. Call a state *unique* if exactly one valid prefix of any length reaches it. All paths start at a unique state.

If two distinct valid prefixes $p,q$ reach the same state, their numerical values differ (and neither is empty). For each length $j$ that state has at most one accepting suffix of length $j$. Indeed, two such suffixes with values $u<v$ give four accepted integers. With $P=[p]_k k^j$ and $Q=[q]_k k^j$, their sums satisfy

$$
(P+u)+(Q+v)=(P+v)+(Q+u).
$$

The two intervals of possible values for the two prefixes are disjoint, since $|P-Q|\ge k^j$. Within each interval the two suffixes are distinct. This contradicts the Sidon property.

An accepted word that ends without leaving the unique states is one of at most $s+1$ words, even across all lengths. Otherwise mark its first transition out of the unique states. There are at most $k(s+1)$ choices of this transition, its prefix is forced, and its accepting suffix is forced by the remaining length. This proves the bound. For sharpness, uniqueness of sums of two powers follows from the base expansion, including the carry when equal powers of two are added.

For a related, different bound on representation multiplicities of automatic additive bases, see Theorem 74 of Seda Albayrak's thesis. The finite-state argument above concerns uniqueness of unordered two-sums.

[Erdős 39](https://www.erdosproblems.com/39) · [Erdős 1191](https://www.erdosproblems.com/1191) · [Albayrak, *Sparse Automatic Sets*](https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/a97580ef-1d3d-4237-afab-fc39bc8256e0/content)
