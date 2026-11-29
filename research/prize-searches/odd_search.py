"""Test deficient odd cores completed by a prime just below their abundance threshold."""
from collections import Counter
from itertools import accumulate, combinations, product
from bisect import bisect_right
from functools import lru_cache
from math import prod
from sympy import nextprime, prevprime

CAP = 2**63
counts = Counter()
examples = []
largest = 0


@lru_cache(maxsize=3000)
def small_sums(values):
    bits = 1
    for d in values:
        bits |= bits << d
    return bits


def exact_subset(values, target):
    prefix = [0, *accumulate(values)]
    split = bisect_right(prefix, 15000)-1
    bits = small_sums(tuple(values[:split]))

    @lru_cache(maxsize=None)
    def visit(size, goal):
        if goal < 0 or goal > prefix[size]:
            return False
        goal = min(goal, prefix[size]-goal)
        # All values are positive. Removing terms larger than the goal preserves feasibility.
        size = bisect_right(values, goal, 0, size)
        if size <= split:
            # Any term removed here was larger than the goal.
            # If a recursion branch excluded a small term, sum exactly the remaining prefix.
            small = bits if size == split else small_sums(tuple(values[:size]))
            return bool((small >> goal) & 1)
        return visit(size-1,goal-values[size-1]) or visit(size-1,goal)

    return visit(len(values),target)


def check(core, sigma, factors, divisors, biggest, depth):
    global largest
    deficiency = 2*core - sigma
    if deficiency <= 0:
        return
    boundary = (sigma-1)//deficiency
    if not biggest < boundary < CAP-1:
        return
    p = int(prevprime(boundary+1))
    for _ in range(3):
        if p <= biggest:
            break
        n = core*p
        excess = sigma-deficiency*p
        if n > 10**28 and 0 < excess < p:
            counts['eligible'] += 1
            largest = max(largest,n)
            # A subset of the core's divisors summing to the excess proves pseudoperfection.
            rem = excess
            usable = [d for d in divisors if d <= excess]
            for d in reversed(usable):
                if rem >= d:
                    rem -= d
            if rem == 0:
                counts['greedy witnesses'] += 1
            elif exact_subset(usable,excess):
                counts['exact subset witnesses'] += 1
            else:
                examples.append(('ODD WEIRD',n,excess,factors,p))
        p = int(prevprime(p))
    if depth:
        q = max(biggest,sigma//deficiency)
        for _ in range(4):
            q = int(nextprime(q))
            if q >= CAP:
                break
            check(core*q, sigma*(q+1),factors+[(q,1)],
                  sorted(divisors+[d*q for d in divisors]),q,depth-1)


for others in combinations((5,7,11,13,17,19,23),2):
    primes = (3,)+others
    for exps in product(range(1,4),range(1,3),range(1,3)):
        factors = list(zip(primes,exps))
        core = prod(p**e for p,e in factors)
        divisors = sorted(prod(p**a for p,a in zip(primes,x))
                          for x in product(*(range(e+1) for e in exps)))
        check(core,sum(divisors),factors,divisors,max(primes),5)
print(counts, 'largest',largest,'examples',examples)
