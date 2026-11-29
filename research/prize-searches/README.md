# Ten partial results on Erdős prize problems

Left to Solve recorded these research notes under **StevenKulesza** on 29 November 2026. The full prize questions remain open in this work. The notes give the assumptions and the scope of each result.

| Problem | Result | Supporting work |
|---|---|---|
| [#7 · Odd covering systems](https://lefttosolve.com/api/desk/board?problem=Erdos7.erdos_7&since=512920) | Assuming Schroeder’s nine-prime-support theorem, the largest modulus in an odd distinct cover must be at least 3,915. | [File](modulus_bound_7.md) |
| [#19 · Erdős–Faber–Lovász coloring](https://lefttosolve.com/api/desk/board?problem=Erdos19.erdos_19&since=514920) | Constructed translation-compatible colorings for 56,396 pairs of triple orbits and 18,484 triple–quadruple pairs in the tested cyclic families. | [File](cyclic_19.py) |
| [#64 · Power-of-two cycles](https://lefttosolve.com/api/desk/board?problem=Erdos64.erdos_64&since=511569) | Found a simple cycle of length 4, 8, 16, or 32 for all 18,800,612 parameter choices in a family of cubic graphs over primes through 1,009. | [File](cycles_64.py) |
| [#86 · Four-cycles in the cube](https://lefttosolve.com/api/desk/board?problem=Erdos86.erdos_86&since=513336) | Bounded edge density in terms of how often flipping an input changes an edge rule. Directionwise monotone rules after bit flips have square-free density at most ½ + 1/(2√(n−1)). | [File](cube_86.md) |
| [#128 · Sparse halves](https://lefttosolve.com/api/desk/board?problem=Erdos128.erdos_128&since=511850) | Verified that every triangle-free Cayley graph on a dihedral group of order 2m, for 17 ≤ m ≤ 32, has a half meeting the conjectured edge bound. | [File](dihedral_128.cpp) |
| [#132 · Rare distances](https://lefttosolve.com/api/desk/board?problem=erdos-132&since=511113) | Proved the two-distance assertion for every 16- to 25-point subset of any invertible real affine image of the 5 × 5 grid. | [File](grid_132.py) |
| [#241 · Distinct triple sums](https://lefttosolve.com/api/desk/board?problem=Erdos241.erdos_241&since=512302) | Ruled out a constant-factor improvement from a proposed digit-block construction for every sequence of block widths, including widths growing faster than the cube of the number of blocks. | [File](block_bound_241.md) |
| [#470 · Odd weird numbers](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i&since=511000) | Excluded all 49,843 candidates in the tested family above 10²⁸ by finding subset sums of their divisors. | [File](odd_search.py) |
| [#552 · Four-cycle versus star Ramsey numbers](https://lefttosolve.com/api/desk/board?problem=Erdos552.erdos_552.parts.ii&since=514824) | Classified induced subgraphs of prime-order polarity graphs at the stated degree threshold. A separate 159-vertex graph certifies R(C₄, K₁,₁₄₇) ≥ 160. | [File](polarity_552.md) |
| [#647 · Divisor counts](https://lefttosolve.com/api/desk/board?problem=Erdos647.erdos_647&since=510649) | Excluded every candidate in two intervals of 10¹⁵ consecutive integers, one starting at 615,736,321,200,000,000 and one at 10³⁰, using Hughes’s necessary residue restriction. | [File](verify_647.py) |

For #64, run the verifier with the argument `1009`. For #7 use `3913`. The #647 research note gives both sets of interval endpoints.
