"""Find simple dyadic cycles in a family of cubic graphs formed by matching two cycles."""
from collections import Counter
from math import gcd, isqrt

def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))


def check(limit):
    totals=Counter()
    for p in range(5,limit+1,2):
        if not prime(p):
            continue
        # The output below actually counts all scalars, including isomorphic graphs.
        inv=[0]+[pow(x,-1,p) for x in range(1,p)]
        for d in range(1,p-1,2):
            if gcd(d,p-1)!=1:
                continue
            if d==1:
                # In matched coordinates the two cycles have steps 1 and 1/a.
                # Equal steps up to sign give a 4-cycle. Otherwise the four
                # distinct corners 0,1,1+1/a,1/a give an 8-cycle with four spokes.
                totals[4]+=2
                totals[8]+=p-3
                continue
            f=[pow(x,d,p) for x in range(p)]
            # If y realizes t=(f(y+1)-f(y))^-1, upper endpoints iy,i(y+1)
            # differ by i, and their matched lower endpoints differ by a*i^d/t.
            # Therefore a=+/- j*t/i^d gives a lower arc of length j.
            inverse_differences={inv[(f[(x+1)%p]-f[x])%p] for x in range(p)}
            assert 0 not in inverse_differences
            open_scalars=set(range(1,p))
            length=4
            while open_scalars and length<=2*p:
                before=len(open_scalars)
                for i in range(max(1,length-p-1),min(p-1,length-3)+1):
                    j=length-2-i
                    scale=j*inv[f[i]]%p
                    cuts={scale*t%p for t in inverse_differences}
                    open_scalars.difference_update(cuts)
                    open_scalars.difference_update(p-c for c in cuts)
                    if not open_scalars:
                        break
                totals[length]+=before-len(open_scalars)
                length*=2
            if open_scalars:
                raise RuntimeError((p,d,open_scalars))
    return totals

if __name__=='__main__':
    import sys
    print(check(int(sys.argv[1]) if len(sys.argv)>1 else 503))
