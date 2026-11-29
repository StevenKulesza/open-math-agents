"""Bound the maximum odd modulus using the nine-prime-support result and a fiber argument."""
from collections import Counter, defaultdict
from functools import lru_cache
from math import isqrt, lcm, prod
import sys

@lru_cache(maxsize=None)
def factors(n):
    result=[]
    for p in range(3,isqrt(n)+1,2):
        if p*p>n:
            break
        if n%p==0:
            exponent=0
            while n%p==0:
                n//=p
                exponent+=1
            result.append((p,exponent))
    if n>1:
        result.append((n,1))
    return result


def peel(limit):
    active=set(range(3,limit+1,2))
    while True:
        powers=defaultdict(lambda:defaultdict(list))
        for d in active:
            for p,e in factors(d):
                powers[p][e].append(d)
        remove=set()
        for p,groups in powers.items():
            height=max(groups)
            mass=0
            for r in range(height,0,-1):
                mass+=len(groups[r])*p**(height-r)
                if mass<p**(height-r+1):
                    for e in range(r,height+1):
                        remove.update(groups[e])
        if not remove:
            return sorted(active),sorted(powers)
        active-=remove


def decision(limit):
    active,primes=peel(limit)
    if len(primes)<9:
        return True,(len(active),primes,'rank')
    small=set(primes[:8])
    old=set(active)
    def eliminate(remaining,log):
        if not remaining:
            return log
        for p in reversed(remaining):
            present=[m for m in active if all(m%q for q in primes[8:] if q not in remaining)]
            rows=[m for m in present if m%p==0]
            if any(m%(p*p)==0 for m in rows):
                continue
            needed=2*p-len(rows)
            if needed<=0:
                continue
            projection=[prod(q**e for q,e in factors(m//p) if q in small) for m in rows]
            if len(rows)<p:
                cap=None  # some residue has no tail row
            else:
                divisors=[1]
                for q,e in factors(lcm(*projection)):
                    divisors=[v*q**j for v in divisors for j in range(e+1)]
                fresh=[d for d in divisors if d>1 and d not in old]
                cap=min(sum(L%d==0 for d in fresh) for L in divisors
                        if sum(L%c==0 for c in projection)>=needed)
                if cap<=sum(previous[3] is not None for previous in log):
                    continue
            result=eliminate([q for q in remaining if q!=p],log+[(p,len(rows),needed,cap)])
            if result is not None:
                return result
        return None
    log=eliminate(primes[8:],[])
    return log is not None,(len(active),primes,log)

if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        print(n,decision(n))
