"""Enumerate unitary perfect n by v_2(n) and its odd repeated prime powers.

Run with Python 3 and SymPy. Factorizations are verified. Lucas's criterion
certifies every prime above the direct trial-division cutoff.
"""
from collections import Counter, defaultdict
from functools import cache
from math import isqrt, prod

from sympy import factorint

MAX_BINARY_EXPONENT = 96
MAX_REPEATED_PART = 10**9


@cache
def certified_prime(p):
    if p < 2:
        return False
    if p < 10**7:
        return all(p % d for d in range(2, isqrt(p) + 1))
    factors = dict(factorization(p - 1))
    # A residue of order p-1 proves primality, since a composite has phi(p)<p-1.
    for witness in range(2, p):
        if not pow(witness, p - 1, p) == 1:
            continue
        if all(pow(witness, (p - 1) // q, p) != 1 for q in factors):
            return True
    return False


@cache
def factorization(n):
    pairs = tuple((int(p), int(e)) for p, e in factorint(n).items())
    assert all(e > 0 and certified_prime(p) for p, e in pairs)
    assert prod(p**e for p, e in pairs) == n
    return pairs


@cache
def weight(n):
    # w(2)=1 and w(p)=w(p+1) for odd primes. Every odd factor of p+1 is <p.
    return sum(e * (1 if p == 2 else weight(p + 1)) for p, e in factorization(n))


def repeated_parts(limit):
    # Every powerful odd c has a unique u^2 v^3 with v odd and squarefree.
    v = 1
    while v**3 <= limit:
        odd_exponents = factorization(v)
        if all(e == 1 for _, e in odd_exponents):
            for u in range(1, isqrt(limit // v**3) + 1, 2):
                factors = Counter({p: 2 * e for p, e in factorization(u)})
                for p, _ in odd_exponents:
                    factors[p] += 3
                yield factors
        v += 2


def completion(a, repeated):
    supply = Counter(dict(factorization(2**a + 1)))
    for q, e in repeated.items():
        supply.update(dict(factorization(q**e + 1)))
    # Repeated primes already supplied their factors. All remaining odd
    # primes must occur with multiplicity one and generate smaller children.
    support = {p for p in supply if p != 2 and p not in repeated}
    simple = []
    while support:
        p = max(support)
        support.remove(p)
        if supply[p] != 1:
            return None
        simple.append(p)
        for child, e in factorization(p + 1):
            supply[child] += e
            if child != 2 and child not in repeated:
                support.add(child)
    if supply[2] != a + 1 or any(supply[q] != e for q, e in repeated.items()):
        return None
    components = [2**a, *(q**e for q, e in repeated.items()), *simple]
    n = prod(components)
    assert prod(v + 1 for v in components) == 2 * n
    return n


def main():
    binary = defaultdict(list)
    for a in range(1, MAX_BINARY_EXPONENT + 1):
        binary[weight(2**a + 1) - a - 1].append(a)
    tested = matched = 0
    survivors = []
    for repeated in repeated_parts(MAX_REPEATED_PART):
        tested += 1
        required = sum(e * weight(p) - weight(p**e + 1) for p, e in repeated.items())
        for a in binary[required]:
            matched += 1
            n = completion(a, repeated)
            if n is not None:
                survivors.append(n)
    print(f'{tested} odd repeated parts, {tested * MAX_BINARY_EXPONENT} pairs')
    print(f'{matched} pairs passed the weight filter')
    print(sorted(survivors))


if __name__ == '__main__':
    main()
