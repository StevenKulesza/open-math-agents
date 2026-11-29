"""Certify lower bounds on rare distances in every real affine image of a 5 by 5 grid subset."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, comb


def cross(u,v):
    a,b,c=u
    d,e,f=v
    return (b*f-c*e,c*d-a*f,a*e-b*d)


def primitive(v):
    g=gcd(*v)
    if next((x for x in v if x),0)<0:
        g=-g
    return tuple(x//g for x in v)


def partitions(vectors):
    forms = [(x*x,x*y,y*y) for x,y in vectors]
    lines=set()
    for i,j in combinations(range(len(forms)),2):
        x,y=vectors[i]
        u,v=vectors[j]
        if x*v!=u*y:
            lines.add(primitive(tuple(a-b for a,b in zip(forms[i],forms[j]))))
    # Normalize the positive quadratic form (A,B,C) projectively. Equalities of
    # squared lengths give lines in this two-dimensional parameter space.
    yield tuple(range(len(forms)))
    def partition(keys):
        seen={}
        return tuple(seen.setdefault(k,len(seen)) for k in keys)
    for normal in sorted(lines):
        yield partition(cross(normal,f) for f in forms)
    vertices=set()
    for l,m in combinations(sorted(lines),2):
        a,b,c=cross(l,m)
        if 4*a*c>b*b:
            vertices.add(primitive((a,b,c)))
    for a,b,c in sorted(vertices):
        yield partition(a*x+b*y+c*z for x,y,z in forms)


def verify(width=5,height=5,minimum=16):
    points=[(x,y) for x in range(width) for y in range(height)]
    edges=defaultdict(list)
    for (i,(x,y)),(j,(u,v)) in combinations(enumerate(points),2):
        edges[(u-x,v-y)].append((i,j))
    vectors=list(edges)
    classes=list(partitions(vectors))
    print(len(points),'points,',len(vectors),'displacements,',len(classes),'metric strata')
    for n in range(minimum,len(points)+1):
        pending=[]
        removed=len(points)-n
        for labels in classes:
            groups=defaultdict(list)
            for v,label in zip(vectors,labels):
                groups[label].extend(edges[v])
            # If at most one class is rare, the parent classes with more than n
            # edges must supply at least choose(n,2)-n edges of the subset.
            rich_edges=[edge for pairs in groups.values() if len(pairs)>n for edge in pairs]
            rich_degrees=Counter(i for edge in rich_edges for i in edge)
            rich_upper=min(len(rich_edges),sum(sorted(rich_degrees.values(),reverse=True)[:n])//2)
            if rich_upper < comb(n,2)-n:
                continue
            guaranteed=0
            rare=0
            for pairs in groups.values():
                degrees=Counter(i for pair in pairs for i in pair)
                killed=sum(sorted(degrees.values(),reverse=True)[:removed])
                if len(pairs)>killed:
                    guaranteed+=1
                    rare+=len(pairs)<=n
            # With at most one rare class, each other class has at least n+1 edges.
            if rare>=2 or (guaranteed-1)*(n+1)+1>comb(n,2):
                continue
            pending.append(list(groups.values()))
        print(n, "unresolved metric strata before direct checking:", len(pending), flush=True)
        checked=0
        for groups in pending:
            safe=[g for g in groups if len(g)<=n]
            # A counterexample contains edges from at most one of these parent
            # classes. For each exception, enumerate independent n-sets of all
            # the other safe colors together, pruning if fewer than n remain.
            for omitted in range(max(1,len(safe))):
                adj=[0]*len(points)
                for j,pairs in enumerate(safe):
                    if j!=omitted:
                        for u,v in pairs:
                            adj[u] |= 1<<v
                            adj[v] |= 1<<u
                def search(available, need, mask):
                    nonlocal checked
                    if not need:
                        checked+=1
                        count=0
                        for pairs in groups:
                            w=sum((mask>>u & mask>>v & 1) for u,v in pairs)
                            if 0<w<=n:
                                count+=1
                                if count==2:
                                    return
                        raise ValueError((n,mask,groups))
                    while available.bit_count()>=need:
                        bit=available & -available
                        available ^= bit
                        u=bit.bit_length()-1
                        search(available & ~adj[u],need-1,mask|bit)
                search((1<<len(points))-1,n,0)
        print(n, 'points:',len(pending),'strata needed independent-set search;',checked,'leaves')


if __name__=='__main__':
    verify()
