import itertools
from collections import Counter

def unary_count(f):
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
    return len(gens)

def vorder_pres(f):
    for i in range(3):
        def le(a,b):
            return a==i or a==b
        if all(le(F(f,x,y),F(f,x2,y2))
               for x in range(3) for x2 in range(3) if le(x,x2)
               for y in range(3) for y2 in range(3) if le(y,y2)):
            return True
    return False

def t_pres(f):
    for x1 in range(3):
     for x2 in range(3):
      for x3 in range(3):
       if len({x1,x2,x3})>2:
           continue
       for y1 in range(3):
        for y2 in range(3):
         for y3 in range(3):
          if len({y1,y2,y3})>2:
              continue
          out={F(f,x1,y1),F(f,x2,y2),F(f,x3,y3)}
          if len(out)>2:
              return False
    return True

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

def ineq_pres(f):
    return all(F(f,x1,y1)!=F(f,x2,y2)
               for x1 in range(3) for x2 in range(3) if x1!=x2
               for y1 in range(3) for y2 in range(3) if y1!=y2)

#def central_pres(f,a):
#    return all((F(f,x1,y1),F(f,x2,y2))!=(a,a)
#               for x1 in range(3) for x2 in range(3) if (x1,x2)!=(a,a)
#               for y1 in range(3) for y2 in range(3) if (y1,y2)!=(a,a))
def central_pres(f,a):
    others=[v for v in range(3) if v!=a]
    b=others[0]
    c=others[1]
    def inrel(p,q):
        return (p,q)!=(b,c) and (p,q)!=(c,b)
    return all(inrel(F(f,x1,y1),F(f,x2,y2))
               for x1 in range(3) for x2 in range(3) if inrel(x1,x2)
               for y1 in range(3) for y2 in range(3) if inrel(y1,y2))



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

extra=Counter()
examples={}
for code in range(19683):
    f=[]
    c=code
    for i in range(9):
        f.append(c%3)
        c=c//3
    f=tuple(f)
    if F(f,0,0)==0 or F(f,1,1)==1 or F(f,2,2)==2:
        continue
    if closing(f) or subst(f) or tclose(f):
        continue
    extra['ours']+=1
    tests={}
    tests['ineq']=ineq_pres(f)
    tests['central']=central_pres(f,0) or central_pres(f,1) or central_pres(f,2)
    tests['cosubst']=cosubst(f)

    tests['vorder']=vorder_pres(f)
    tests['t_rel']=t_pres(f)
    tests['unary_not_full']=unary_count(f)<27

    for k in tests:
        if tests[k]:
            extra[k]+=1
            if k not in examples:
                examples[k]=f
    #if tests['ineq'] or tests['central'] or tests['cosubst']:
    #    extra['any_extra']+=1
    if any(tests.values()):
        extra['any_extra']+=1

print(extra)
print(examples)
