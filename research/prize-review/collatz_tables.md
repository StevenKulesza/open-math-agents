# Two arithmetic conditions that certify a Collatz trajectory reaches one

For positive odd $u$, let $v=(3u+1)/2^{v_2(3u+1)}$ be the next odd term. If a trajectory ever contains an edge $u\to v$ satisfying **either** of the following conditions, it reaches one.

- All the prime factors of $uv$ are at most 53.
- $\operatorname{rad}(6uv)\le10^7$, where the radical is the product of distinct prime factors.

Indeed, $1+3u=2^k v$ is a coprime sum and its radical is exactly $\operatorname{rad}(6uv)$. Conversely, each table row $1+b=c$ with $b\equiv3\pmod 6$ gives one odd source $u=b/3$ and its next odd term. The complete von Känel–Matschke abc tables therefore enumerate **every** source in either regime, with no preliminary bound on $u$. Direct integer iteration from each source then gives the following results.

| Condition on the edge | Distinct sources | Largest source | Maximum odd steps to one | A source attaining it |
| --- | ---: | ---: | ---: | ---: |
| All prime factors at most 53 | 447 | 21,309,175,125 | 111 | 7,569,397 |
| Radical at most 10,000,000 | 2,389 | 100,442,349 | 122 | 2,722,815 |
| Either condition | 2,592 | 21,309,175,125 | 122 | 2,722,815 |

Odd steps omit the intervening halvings and stop on first reaching one. The result relies on the published tables for completeness. The starting values themselves are within previously explored finite ranges. The point of the calculation is that every possible nonconvergent trajectory must avoid **each individual** edge of both arithmetic types forever. A single smooth odd term can still have a successor with a large prime factor.

Run the linked Python 3 checker with the two data files from the Beal note as its arguments.

[Checker](collatz_tables.py) · [Data links and provenance](beal_tables.md) · [Source paper](https://arxiv.org/abs/1605.06079)
