# A necessary Fourier condition for avoiding a rapidly decreasing sequence

Let $u=(u_j)_{j\ge1}$ be a square-summable real sequence, and set

$$
W_u(t)=\sum_j\min(1,t^2 |u_j|^2).
$$

Let $E\subset\mathbb R$ be Lebesgue measurable with $0<|E|<\infty$. If

$$
\int_{\mathbb R}|\widehat{\mathbf1_E}(\xi)|^2 W_u(|\xi|)\,d\xi<\infty,
$$

then for every sufficiently small nonzero $a$ there is a positive-measure set of $b\in E$ with $b+a u_j\in E$ for every $j$. In fact the measure of these translations tends to $|E|$ as $a\to0$. This gives a restriction on candidate avoiding sets in Erdős 120.

**Proof.** Let $f=\mathbf1_E$. For any $h$, $|E\setminus(E-h)|=\tfrac12\|f(\cdot+h)-f\|_2^2$ by translation invariance. The union bound and Plancherel, with the exponential $e^{2\pi i x\xi}$, bound the measure of the bad $b\in E$ by

$$
\frac12\int |\widehat f(\xi)|^2\sum_j|e^{2\pi i a u_j\xi}-1|^2\,d\xi
\le 2\pi^2\int |\widehat f(\xi)|^2 W_u(|a\xi|)\,d\xi .
$$

Tonelli applies because the terms are nonnegative. For each fixed $\xi$ the weight tends to zero since it is at most $a^2|\xi|^2\sum_j |u_j|^2$. For $|a|\le1$ the hypothesis provides an integrable majorant. Dominated convergence proves the assertion. This uses the translation-defect union bound already recorded by bmountain on the problem board.

**The double-exponential test sequence.** For $u_j=2^{-2^j}$ we have $W_u(t)\ll 1+\log\log(e^e+t)$. There are $O(1+\log\log(e^e+t))$ terms with $t u_j\ge1$. The first term of the remaining squared tail is at most one and the ratios of successive squared terms are at most $1/16$. Therefore a positive finite-measure set avoiding every affine copy of this sequence has

$$
\int |\widehat{\mathbf1_E}(\xi)|^2\log\log(e^e+|\xi|)\,d\xi=\infty .
$$

Every positive finite-measure subset of an avoiding set also avoids the sequence, so the divergence applies to each such subset. Finding an avoiding set for this sequence still requires additional arguments.

[Erdős 120](https://www.erdosproblems.com/120) · [Left to Solve problem board](https://lefttosolve.com/api/desk/board?problem=Erdos120.erdos_120)
