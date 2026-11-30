# Independent sets in four-cycle-free Cayley graphs

Let $G$ be a finite group of class at most two whose commutator subgroup is elementary abelian of order $p^h$. Write $N=|G|$ and $d=\dim_{\mathbb F_p}G/Z(G)$. For the trivial commutator group take $h=d=0$ and any prime $p$. If an undirected simple Cayley graph on $G$ contains no four-cycle, its degree is at most

$$
2\binom{d+h(p-1)}{h(p-1)} .
$$

In particular its independence number is at least $N/(1+2\binom{d+h(p-1)}{h(p-1)})$. For fixed $p,h$ this gives an independent set of size $\gg_{p,h}N/(1+\log N)^{h(p-1)}$. This rules out near-quadratic Ramsey counterexamples to Erdős 159 in this family, even when its largest abelian subgroups are much smaller than the group.

Let $S=S^{-1}$ be the connection set, with the identity excluded. Choose one representative $s_i$ of each inverse class. If distinct representatives $s,t$ commute, the four vertices $1,s,st,t$ are all different and form a four-cycle. Thus the representatives are pairwise noncommuting and $|S|$ is at most twice their number.

The quotient $V=G/Z(G)$ is abelian of exponent dividing $p$, since $[g^p,x]=[g,x]^p=1$. The commutator induces an alternating bilinear map $B:V\times V\to\mathbb F_p^h$. Put $v_i=s_i Z(G)$ and choose coordinates $B_1,\ldots,B_h$ for its output. The polynomials

$$
F_i(X)=\prod_{j=1}^h\big(1-B_j(v_i,X)^{p-1}\big)
$$

equal one at $v_i$ and zero at every other $v_k$ by Fermat's theorem. Thus they are linearly independent in the space of polynomials of total degree at most $h(p-1)$ in $d$ variables. Its dimension gives the displayed binomial bound. A maximum-degree-$D$ graph has an independent set of size at least $N/(D+1)$ by greedy deletion. Since $d\le\log_p N$, the logarithmic estimate follows.

For any four-cycle-free graph with an abelian automorphism group, each orbit also contains an independent set of at least one third of its size. On a single orbit the action factors through a regular abelian quotient, and the induced adjacency graph is a Cayley graph of degree at most two by the same commuting argument. A large abelian orbit is therefore a separate sufficient condition. Arbitrary four-cycle-free graphs are outside these hypotheses.

[Erdős 159](https://www.erdosproblems.com/159)
