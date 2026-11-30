"""Verify the perfect-power filter on two published abc tables (Python 3).

Run with paths to the first-16-prime and radical-at-most-10^7 text files,
in that order. The pinned upstream sources are in beal_tables.md.
"""
from functools import cache, lru_cache
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from sys import argv

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53)
TABLES = (
    (1_663_449, '80f3cd4e2535285f9a5c5811d9646b60523f7caef6fb0506202af761a743da98'),
    (432_408, 'c28a87a2015c987d6665647117094cab4e9072a7d23301c5d89f892d3d2b2fb3'),
)


@cache
def radical_primes(rad):
    factors = []
    remaining = rad
    for p in range(2, isqrt(rad) + 1):
        if p * p > remaining:
            break
        if remaining % p == 0:
            factors.append(p)
            remaining //= p
    if remaining > 1:
        factors.append(remaining)
    return tuple(factors)


def is_higher_power(n, primes):
    if n == 1:
        return True
    common = 0
    for p in primes:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        common = gcd(common, e)
        if common == 1:
            return False
        if n == 1:
            return common >= 3
    raise ValueError('Table prime support does not cover a term')


@lru_cache(maxsize=100_000)
def is_smooth_power(n):
    return is_higher_power(n, SMALL)


def audit(path, first_primes, expected_count, expected_hash):
    digest = sha256()
    count = candidates = 0
    matches = []
    with path.open('rb') as rows:
        for row in rows:
            digest.update(row)
            if row.startswith(b'#'):
                continue
            r, a, plus, b, eq, c, _quality = row.split()
            rad = int(r[:-1])
            a, b, c = int(a), int(b), int(c)
            assert plus == b'+' and eq == b'=' and 0 < a <= b and a + b == c
            assert gcd(a, b) == 1
            count += 1
            if first_primes:
                flags = [is_smooth_power(n) for n in (a, b, c)]
            else:
                assert rad <= 10**7
                primes = radical_primes(rad)
                flags = [is_higher_power(n, primes) for n in (a, b, c)]
            candidates += sum(flags) >= 2
            if all(flags):
                matches.append((a, b, c))
    assert digest.hexdigest() == expected_hash and count == expected_count
    print(f'{count} triples, {candidates} with at least two higher powers, {len(matches)} with three')
    print(matches)


if __name__ == '__main__':
    if len(argv) != 3:
        raise SystemExit('Pass paths to the first-16-prime table and the radical table.')
    for i, ((count, digest), filename) in enumerate(zip(TABLES, argv[1:])):
        audit(Path(filename), i == 0, count, digest)
