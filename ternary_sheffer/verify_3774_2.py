

def affine(f):
    # f(x,y)=a*x+b*y+c (mod 3)
    return any(all(f[idx[(x,y)]]==(a*x+b*y+c)%3 for x,y in pairs)
               for a in range(3) for b in range(3) for c in range(3))
def ineq_pres(f):
    # x1!=x2 and y1!=y2  =>  f(x1,y1)!=f(x2,y2)
    return all(f[idx[(x1,y1)]]!=f[idx[(x2,y2)]]
               for x1 in range(3) for x2 in range(3) if x1!=x2
               for y1 in range(3) for y2 in range(3) if y1!=y2)
def central_pres(f,a):
    # relation: all pairs except (a,a)
    return all((f[idx[(x1,y1)]],f[idx[(x2,y2)]])!= (a,a)
               for x1 in range(3) for x2 in range(3) if (x1,x2)!=(a,a)
               for y1 in range(3) for y2 in range(3) if (y1,y2)!=(a,a))
def cosubst(f):
    # exists partition D: f(p)~f(q) => x1~x3 or x2~x4
    parts=[]
    for a in range(3):
        parts.append([0 if v==a else 1 for v in range(3)])
    parts.append([0,1,2])
    for b in parts:
        if all(b[f[idx[(x1,x2)]]]!=b[f[idx[(x3,x4)]]]
               or b==b or b==b
               for x1 in range(3) for x2 in range(3)
               for x3 in range(3) for x4 in range(3)):
            return True
    return False
def monotone(f):
    for perm in itertools.permutations(range(3)):
        rank={v:i for i,v in enumerate(perm)}
        if all(rank[f[idx[(x,y)]]]<=rank[f[idx[(x2,y)]]]
               for x in range(3) for x2 in range(3) if rank[x]<=rank
               for y in range(3)) and \
           all(rank[f[idx[(x,y)]]]<=rank[f[idx[(x,y2)]]]
               for y in range(3) for y2 in range(3) if rank[y]<=rank
               for x in range(3)):
            return True
    return False

extra=Counter()
for code in range(3**9):
    f=[];c=code
    for i in range(9): f.append(c%3);c//=3
    f=tuple(f)
    if any(f[idx[(x,x)]]==x for x in range(3)): continue
    if closing(f) or subst(f) or tclose(f): continue
    extra['ours']+=1
    extra['affine']+=affine(f)
    extra['ineq']+=ineq_pres(f)
    extra['central']+=any(central_pres(f,a) for a in range(3))
    extra['cosubst']+=cosubst(f)
    extra['monotone']+=monotone(f)
print(extra)
