"""Construct equivariant EFL colorings by giving mutually disjoint orbit representatives."""
from itertools import combinations
from math import isqrt

def check(p, sizes):
    pbits=(1<<p)-1
    def translate(mask,k):
        return ((mask<<k)|(mask>>(p-k))) & pbits
    def orbits(k):
        blocks={}
        for rest in combinations(range(1,p),k-1):
            base=(0,*rest)
            distances=[min((v-u)%p,(u-v)%p) for u,v in combinations(base,2)]
            if len(set(distances))!=len(distances):
                continue
            mask=sum(1<<x for x in base)
            representative=min(translate(mask,(-x)%p) for x in base)
            # A least rotation contains bit zero, since right-shifting a nonzero
            # even mask produces a smaller cyclic translate.
            if representative!=mask:
                continue
            orbit=[translate(mask,k) for k in range(p)]
            blocks[mask]=(mask,frozenset(distances),orbit)
        return list(blocks.values())

    shapes={k:orbits(k) for k in set(sizes)}
    half=pow(2,-1,p)
    pair={}
    for d in range(1,(p+1)//2):
        x=d*half%p
        home=(1<<x)|(1<<((-x)%p))
        pair[d]=(home,[translate(home,k) for k in range(p)])
    def finish(used,todo):
        if not todo:
            return []
        avail,d=min((([m for m in pair[d][1] if not used&m],d) for d in todo),
                    key=lambda z:len(z[0]))
        for m in avail:
            answer=finish(used|m,todo-{d})
            if answer is not None:
                return [(d,m)]+answer
        return None

    checked=0
    for first in shapes[sizes[0]]:
        for second in shapes[sizes[1]]:
            if sizes[0]==sizes[1] and first[0]>=second[0]:
                continue
            if first[1]&second[1]:
                continue
            lanes=set(pair)-first[1]-second[1]
            solved=False
            for first_rep in first[2]:
                if solved:
                    break
                for second_rep in second[2]:
                    if first_rep&second_rep:
                        continue
                    used=first_rep|second_rep
                    fixed={}
                    missing=set()
                    for d in sorted(lanes):
                        home=pair[d][0]
                        if used&home:
                            missing.add(d)
                        else:
                            fixed[d]=home
                            used|=home
                    extra=finish(used,missing)
                    if extra is None:
                        continue
                    fixed.update(extra)
                    assert set(fixed)==lanes
                    assert all(m in pair[d][1] for d,m in fixed.items())
                    assert first_rep in first[2] and second_rep in second[2]
                    reps=[first_rep,second_rep,*fixed.values()]
                    occupied=0
                    for m in reps:
                        assert m&occupied==0
                        occupied|=m
                    solved=True
                    break
            if not solved:raise RuntimeError((p,sizes,first[0],second[0]))
            checked+=1
    return checked

if __name__=='__main__':
    for p in range(7,44,2):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):continue
        for sizes in ((3,3),(3,4)) if p<=31 else ((3,3),):
            print(p,sizes,check(p,sizes),flush=True)
