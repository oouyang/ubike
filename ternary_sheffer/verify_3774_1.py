import itertools
pairs=[(x,y) for x in range(3) for y in range(3)]
idx={p:i for i,p in enumerate(pairs)}
def closing(f):
    for r in (1,2):
        for X in itertools.combinations(range(3),r):
            s=set(X)
            if all(f[idx[(x,y)]] in s for x in X for y in X):
                return True
    return False
def subst(f):
    for a in range(3):
        b=[0 if v==a else 1 for v in range(3)]
        if all(b[f[idx[(x1,x2)]]]==b[f[idx[(x3,x4)]]]
               for x1 in range(3) for x2 in range(3)
               for x3 in range(3) for x4 in range(3)
               if b==b and b==b):
            return True
    return False
def tclose(f):
    return all(f[idx[((x+1)%3,(y+1)%3)]]==(f[idx[(x,y)]]+1)%3
               for x,y in pairs)
from collections import Counter
cnt=Counter()
for code in range(3**9):
    f=[];c=code
    for i in range(9): f.append(c%3);c//=3
    f=tuple(f)
    if any(f[idx[(x,x)]]==x for x in range(3)): continue
    d=len({f[idx[(x,x)]] for x in range(3)})
    cl,su,tc=closing(f),subst(f),tclose(f)
    cnt[('delta',d)]+=1
    if d==2:
        cnt['d2_closing']+=cl; cnt['d2_subst']+=su
        cnt['d2_both']+=cl and su
    if not cl and not su and not tc:
        cnt[('gen',d)]+=1
for k in sorted(cnt,key=str): print(k,cnt[k])
