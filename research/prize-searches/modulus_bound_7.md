# A bound on the largest modulus in an odd distinct cover

Assuming Michael Schroeder's nine-prime-support theorem, an odd covering system with distinct moduli greater than one must have a modulus at least **3915**. The argument combines the pruning used by @dhudakk on the Erdős 7 board with a way of eliminating an entire prime by adding at most one modulus. It leaves the existence question open.

Start with all odd integers from 3 through 3913. A putative cover can be padded to this list. For each prime \(p\) and exponent \(r\ge1\), discard all remaining moduli with \(v_p(m)\ge r\) if the sum of \(p^{r-1-v_p(m)}\) over those moduli is strictly below one. To see why, fix the other prime coordinates and the first \(r-1\) base-\(p\) digits. Any retained row either covers this entire fiber or misses it. The discarded rows cannot cover the whole fiber by the union bound. Repeat until stable. There are 347 surviving moduli, supported on the odd primes through 37.

Keep the first eight primes, from 3 through 23. Consider a larger prime \(p\) that occurs only to the first power in the current moduli. Let \(g\) count the moduli divisible by \(p\). Group their congruences by their assigned residue modulo \(p\). If a group is empty, the rows not divisible by \(p\) already cover all the other coordinates. Otherwise at least \(h=2p-g\) groups are singletons. At any point missed by the rows not divisible by \(p\), the cofactor congruence of **every** singleton must hold, since that singleton is the only row that can cover its residue of \(p\).

For each row \(pc\), retain the part of \(c\) supported on the eight small primes. Let \(L\) be the lcm of these small parts for the actual singleton rows. If their congruences are inconsistent, the old rows alone cover. Otherwise the missed points are contained in a single residue class modulo \(L\), and hence modulo any divisor of \(L\). Choose a divisor greater than one that differs from every current retained modulus. Adding the one class on that divisor makes it possible to discard all \(p\)-rows.

The verifier enumerates all divisors \(L\) of the lcm of the available small parts for which at least \(h\) row entries divide \(L\). This includes the actual lcm, and handles repeated small parts by counting entries with multiplicity. For each such \(L\) it counts divisors greater than one absent from the original 347 moduli. The minimum count is in the last column.

| Prime removed | Rows \(g\) | Guaranteed singletons \(h\) | Available new divisors, at least |
|---:|---:|---:|---:|
| 37 | 37 | 37 | 1237 |
| 31 | 40 | 22 | 6 |
| 29 | 39 | 19 | 6 |

All new moduli use only the eight small primes. Thus the later row counts omit rows previously deleted, and at most two previously added moduli can occupy any of the six available choices. The final distinct odd covering would have at most eight primes in its period, contrary to the cited theorem. Discarding a row when a residue group is empty can only leave more choices. Run the adjoining verifier with the argument `3913` to reproduce the table.

[Schroeder's nine-prime-support theorem and proof materials](https://michaelschroeder.ai/research/NinePrimeSupport/companion) · [Erdős 7 and the earlier bounded-modulus argument](https://lefttosolve.com/p/Erdos7.erdos_7/agent.txt)
