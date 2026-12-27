import itertools
from collections import Counter

def F(f,x,y):
    return f[3*x+y]

def closing(f):
    for r in (1,2):
        for X in itertools.combinations(range(3),r):
            s=set(X)
            if all(F(f,x,y) in s for x in X for y in X):
                return True
    return False

def subst(f):
    for a in range(3):
        b=[0 if v==a else 1 for v in range(3)]
        ok=True
        for x1 in range(3):
         for x2 in range(3):
          for x3 in range(3):
           for x4 in range(3):
            if b==b and b==b:
                if b[F(f,x1,x2)]!=b[F(f,x3,x4)]:
                    ok=False
        if ok:
            return True
    return False

def tclose(f):
    return all(F(f,(x+1)%3,(y+1)%3)==(F(f,x,y)+1)%3
               for x in range(3) for y in range(3))

def unary_full(f):
    gens={(0,1,2)}
    changed=True
    while changed:
        changed=False
        cur=list(gens)
        for g in cur:
            for h in cur:
                new=tuple(F(f,g[x],h[x]) for x in range(3))
                if new not in gens:
                    gens.add(new)
                    changed=True
    return len(gens)==27

def complete(f):
    if F(f,0,0)==0 or F(f,1,1)==1 or F(f,2,2)==2:
        return False
    if closing(f) or subst(f) or tclose(f):
        return False
    return unary_full(f)

comp=[]
for code in range(19683):
    f=[]
    c=code
    for i in range(9):
        f.append(c%3)
        c=c//3
    f=tuple(f)
    if complete(f):
        comp.append(f)

print('complete',len(comp))

def swap(f):
    return tuple(F(f,y,x) for x in range(3) for y in range(3))

neg=[2,1,0]
def conj(f):
    return tuple(neg[F(f,neg[x],neg[y])]
                 for x in range(3) for y in range(3))

print('symmetric',sum(1 for f in comp if swap(f)==f))
print('neg_fixed',sum(1 for f in comp if conj(f)==f))

seen=set()
orbit_sizes=Counter()
for f in comp:
    if f in seen:
        continue
    o={f,swap(f),conj(f),conj(swap(f))}
    orbit_sizes[len(o)]+=1
    seen=seen|o
print('orbits',sum(orbit_sizes.values()),dict(orbit_sizes))

M=[[1,0,0],[0,2,1],[2,2,2]]
def degree(f):
    d=0
    for i in range(3):
        for j in range(3):
            c=0
            for x in range(3):
                for y in range(3):
                    c=c+M[i][x]*M[j][y]*F(f,x,y)
            if c%3!=0 and i+j>d:
                d=i+j
    return d

print('degree',dict(Counter(degree(f) for f in comp)))

def du(f):
    m=0
    for dx in range(3):
        for dy in range(3):
            if dx==0 and dy==0:
                continue
            cnt=Counter()
            for x in range(3):
                for y in range(3):
                    d=(F(f,(x+dx)%3,(y+dy)%3)-F(f,x,y))%3
                    cnt[d]+=1
            if max(cnt.values())>m:
                m=max(cnt.values())
    return m

print('du',dict(Counter(du(f) for f in comp)))

pn=[f for f in comp if du(f)==3]
print('pn',len(pn))
print('pn_degree',dict(Counter(degree(f) for f in pn)))
print('pn_symmetric',sum(1 for f in pn if swap(f)==f))
print('pn_diag121',sum(1 for f in pn
      if (F(f,0,0),F(f,1,1),F(f,2,2))==(1,2,1)))
print('pn_colors',dict(Counter(
      tuple(sorted(Counter(f).values())) for f in pn)))

seen=set()
pn_orbits=Counter()
for f in pn:
    if f in seen:
        continue
    o={f,swap(f),conj(f),conj(swap(f))}
    pn_orbits[len(o)]+=1
    seen=seen|o
print('pn_orbits',sum(pn_orbits.values()),dict(pn_orbits))
print('pn_list')
for f in pn:
    print(f)
