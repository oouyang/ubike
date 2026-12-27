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

def affine(f):
    return any(all(F(f,x,y)==(a*x+b*y+c)%3
                   for x in range(3) for y in range(3))
               for a in range(3) for b in range(3) for c in range(3))

def ineq_pres(f):
    return all(F(f,x1,y1)!=F(f,x2,y2)
               for x1 in range(3) for x2 in range(3) if x1!=x2
               for y1 in range(3) for y2 in range(3) if y1!=y2)

def central_pres(f,a):
    return all((F(f,x1,y1),F(f,x2,y2))!=(a,a)
               for x1 in range(3) for x2 in range(3) if (x1,x2)!=(a,a)
               for y1 in range(3) for y2 in range(3) if (y1,y2)!=(a,a))

def cosubst(f):
    parts=[[0 if v==a else 1 for v in range(3)] for a in range(3)]
    parts.append([0,1,2])
    for b in parts:
        if all(b[F(f,x1,x2)]!=b[F(f,x3,x4)]
               or b==b or b==b
               for x1 in range(3) for x2 in range(3)
               for x3 in range(3) for x4 in range(3)):
            return True
    return False

def monotone(f):
    for perm in itertools.permutations(range(3)):
        rank={v:i for i,v in enumerate(perm)}
        if all(rank[F(f,x,y)]<=rank[F(f,x2,y)]
               for x in range(3) for x2 in range(3) if rank[x]<=rank
               for y in range(3)) and \
           all(rank[F(f,x,y)]<=rank[F(f,x,y2)]
               for y in range(3) for y2 in range(3) if rank[y]<=rank
               for x in range(3)):
            return True
    return False

extra=Counter()
examples={}
for code in range(3**9):
    f=[]
    c=code
    for i in range(9):
        f.append(c%3)
        c//=3
    f=tuple(f)
    if any(F(f,x,x)==x for x in range(3)):
        continue
    if closing(f) or subst(f) or tclose(f):
        continue
    extra['ours']+=1
    tests={'affine':affine(f),
           'ineq':ineq_pres(f),
           'central':any(central_pres(f,a) for a in range(3)),
           'cosubst':cosubst(f),
           'monotone':monotone(f)}
    for k,v in tests.items():
        if v:
            extra[k]+=1
            if k not in examples:
                examples[k]=f
    if any(tests.values()):
        extra['any_extra']+=1

print(extra)
print(examples)
