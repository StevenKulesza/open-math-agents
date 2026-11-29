"""Check a contiguous window of Erdos 647 on Scott D. Hughes's 41-class frontier.

Source of the necessary residue restriction (for n > 84):
https://github.com/scottdhughes/erdos647-proof-chain/tree/be657cf1b89aebb98bbb8117f29c0456a8435ac6/frontier-certificate

No third-party Python packages or primality tests are required.
"""
from argparse import ArgumentParser
from collections import Counter
from math import isqrt

BASE = 2520
MODULUS = 46189
STRIDE = BASE * MODULUS
RESIDUES = (
    0, 858, 1287, 1716, 2431, 2574, 4862, 5291, 6149, 8151, 9009, 9867,
    10582, 12155, 12584, 13013, 13442, 16302, 17017, 17160, 18733,
    19877, 20306, 20735, 21164, 24310, 24453, 25168, 27170, 28028,
    28457, 29315, 29601, 31603, 32032, 32461, 35321, 36608, 37752,
    38896, 44187,
)
SHIFTS = (1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 18, 20, 24)
OLD_BOUND = 615_736_321_200_000_000


def primes_to(limit):
    primes = []
    for n in range(2, limit + 1):
        if all(n % p for p in primes if p * p <= n):
            primes.append(n)
    return primes


def tau(n):
    return sum(2 if d*d < n else 1 for d in range(1, isqrt(n)+1) if n % d == 0)


def witness(n, primes):
    # A factorization of part of n-k gives an unconditional lower bound on tau(n-k).
    for k in range(1, 257):
        remaining, count = n-k, 1
        for p in primes:
            exponent = 0
            while remaining % p == 0:
                exponent += 1
                remaining //= p
            count *= exponent + 1
            if count * (2 if remaining > 1 else 1) > k+2:
                return k
            if p*p > remaining:
                break
    return None


def check(lo, hi, prime_limit=251, block=1_000_000):
    if not (84 < lo < hi and (max(SHIFTS)*prime_limit)**2 < lo-max(SHIFTS)):
        raise ValueError("window does not justify complementary divisor disjointness")
    assert all(BASE % k == 0 and 4*tau(k) > k+2 for k in SHIFTS)
    sieve_primes = [p for p in primes_to(prime_limit) if STRIDE % p]
    witness_primes = primes_to(2000)
    totals = Counter()
    for r in RESIDUES:
        offset = BASE*r
        first = (lo-offset)//STRIDE + 1
        stop = (hi-offset)//STRIDE + 1
        totals['candidates'] += stop-first
        rules = []
        for p in sieve_primes:
            inverse = pow(STRIDE, -1, p)
            for root in sorted({(k-offset)*inverse % p for k in SHIFTS}):
                rules.append((p, root))
        for start in range(first, stop, block):
            length = min(block, stop-start)
            alive = bytearray(b'\x01')*length
            for p, root in rules:
                # For each struck index, k*p divides n-k for a k in SHIFTS.
                # Every divisor e of k*p and its partner (n-k)/e are distinct:
                # e <= k*p < sqrt(n-k). This gives at least 4*tau(k) divisors.
                i = (root-start) % p
                if i < length:
                    alive[i::p] = bytes((length-1-i)//p+1)
            i = alive.find(1)
            while i >= 0:
                n = STRIDE*(start+i)+offset
                k = witness(n, witness_primes)
                if k is None:
                    raise RuntimeError(f"unresolved candidate {n}")
                totals[f'offset {k}'] += 1
                i = alive.find(1,i+1)
    return totals


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--lo', type=int, default=OLD_BOUND)
    parser.add_argument('--hi', type=int, default=OLD_BOUND + 10**15)
    parser.add_argument('--prime-limit', type=int, default=251)
    args = parser.parse_args()
    print(f'Checked ({args.lo}, {args.hi}]: {dict(check(args.lo,args.hi,args.prime_limit))}')
