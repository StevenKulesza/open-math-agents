"""Classify unitary perfect integers in the two published abc-table regimes."""
from collections import defaultdict
from hashlib import sha256
from math import lcm, prod
from pathlib import Path
from sys import argv

from beal_tables import SMALL, TABLES
from unitary_census import completion, factorization, weight


def prime_power_options(path, expected_rows, expected_hash):
    digest = sha256()
    options = defaultdict(list)
    count = 0
    with path.open('rb') as table:
        for row in table:
            digest.update(row)
            if row.startswith(b'#'):
                continue
            count += 1
            rad, a, _, b, _, c, _ = row.split()
            if a != b'1':
                continue
            b = int(b)
            assert b + 1 == int(c)
            factors = factorization(b)
            if len(factors) == 1:
                (p, e), = factors
                req = prod(q for q, _ in factorization(b + 1)) * p
                assert req == int(rad[:-1])
                options[p].append((e, req))
    assert count == expected_rows and digest.hexdigest() == expected_hash
    return options


def classify(options, limit):
    odds = sorted((p, e, req) for p, values in options.items() if p != 2
                  for e, req in values if e >= 2)
    cases = matched = 0
    solutions = set()
    for a, seed_rad in options[2]:
        repeated = {}

        def visit(start, allowed_rad, target):
            nonlocal cases, matched
            cases += 1
            if target == 0:
                matched += 1
                n = completion(a, repeated)
                if n is not None:
                    primes = [p for p, _ in factorization(n)]
                    allowed = prod(primes) <= limit if limit else set(primes) <= set(SMALL)
                    if allowed:
                        solutions.add(n)
            for index in range(start, len(odds)):
                p, e, rad = odds[index]
                if p in repeated:
                    continue
                required = lcm(allowed_rad, rad)
                if limit and required > limit:
                    continue
                repeated[p] = e
                visit(index + 1, required, target - (e * weight(p) - weight(p**e + 1)))
                del repeated[p]

        visit(0, seed_rad, weight(2**a + 1) - a - 1)
    return cases, matched, sorted(solutions)


if __name__ == '__main__':
    if len(argv) != 3:
        raise SystemExit('Pass paths to the first-16-prime table and the radical table.')
    for filename, table, limit in zip(argv[1:], TABLES, (None, 10**7)):
        options = prime_power_options(Path(filename), *table)
        print('binary exponents', sorted(a for a, _ in options[2]))
        print('cases, weight matches, solutions', classify(options, limit))
