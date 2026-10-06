from itertools import product

MOD=2048
K=11
# Universal CR09 low geometry: A=0..10.
counts=[1,1,1,2,2,2,3,3,4,4,4]
cells=[]
for A,n in enumerate(counts):
    for a in range(1,n+1):
        d=A-a
        cells.append((a,d,A))

def leq(x,y):
    # reverse-product order in (a,d): x <= y iff a_x>=a_y and d_x<=d_y
    return x[0]>=y[0] and x[1]<=y[1]

def is_down(S, universe):
    S=set(S)
    for x in S:
        for y in universe:
            if leq(y,x) and y not in S:
                return False
    return True

def filt_is_upper(F,parent):
    F=set(F); parent=set(parent)
    for x in F:
        for y in parent:
            if leq(x,y) and y not in F:
                return False
    return True

def wt(cell):
    a,d,A=cell
    inv=pow(3, -(d+4), MOD)
    return (-pow(2,A,MOD)*inv) % MOD

# Fixed B6 parent/filter data.
B6={x for x in cells if x[2] < 6}
P6={(1,-1,0),(1,0,1),(1,1,2),(2,1,3),(2,2,4),(2,3,5)}
F6={(1,0,1),(1,1,2),(2,2,4),(2,3,5)}
C6_by_q64={
    30:{(2,3,5)},
    62:set(),
}
assert P6 <= B6 and F6 <= P6

# Enumerate all projected parent downsets by threshold choices.
parents=[]
for T2 in range(3,9):
  for T3 in range(2,8): # 2 means no a=3 cell; P6/downset will force >=3
    for T4 in range(3,7): # 3 means no a=4 cell
      S=set()
      for x in cells:
        a,d,A=x
        if a==1:
          if d<=1: S.add(x)
        elif a==2:
          if d<=T2: S.add(x)
        elif a==3:
          if d<=T3: S.add(x)
        elif a==4:
          if d<=T4: S.add(x)
      if (S & B6) != P6: continue
      if not is_down(S,cells): continue
      parents.append(frozenset(S))
parents=sorted(set(parents), key=lambda s:(len(s),sorted(s)))

def all_child_ideals(parent):
    # Threshold enumeration for a=1..4; validate directly.
    by_a={a:sorted([x[1] for x in parent if x[0]==a]) for a in range(1,5)}
    choices=[]
    for a in range(1,5):
        ds=by_a[a]
        lo=min(ds)-1 if ds else -2
        vals=[lo]+ds
        choices.append(vals)
    out=[]
    for th in product(*choices):
        J={x for x in parent if x[1] <= th[x[0]-1]}
        if is_down(J,parent):
            out.append(frozenset(J))
    return sorted(set(out), key=lambda s:(len(s),sorted(s)))

def mass(F):
    return sum(wt(x) for x in F)%MOD

qs=[q for q in range(MOD) if q%32==30]
results={}
for d0 in (4,5,6):
    generator=(4,d0,4+d0)
    pc=0; checks=0; surv=[]
    for P in parents:
        if generator not in P: continue
        pc+=1
        H={x for x in P if leq(generator,x)}
        M=set(P)-H
        childs=all_child_ideals(P)
        Fs=[]; Cs={30:[],62:[]}
        for J in childs:
            F=set(P)-set(J)
            if not H <= F: continue
            if (F & B6)==F6 and mass(F)==2:
                Fs.append((J,frozenset(F)))
            for q64,C6 in C6_by_q64.items():
                if (F & B6)==C6:
                    Cs[q64].append((J,frozenset(F),mass(F)))
        for JF,F in Fs:
            for q in qs:
                q64=q%64
                for JC,C,cm in Cs[q64]:
                    checks += 1
                    if checks>pc*10000:
                        raise RuntimeError("child-pair limit exceeded")
                    if cm==(q+2)%MOD:
                        surv.append((P,frozenset(H),F,C,q))
                        if len(surv)>=20:
                            break
                if len(surv)>=20: break
            if len(surv)>=20: break
    results[d0]=(pc,checks,surv)

print("parents_total",len(parents))
for d0,(pc,checks,surv) in results.items():
    print("d0",d0,"parents",pc,"checks",checks,"survivors_stored",len(surv))
    if surv:
        P,H,F,C,q=surv[0]
        print(" example_q",q)
        print(" parent",sorted(P))
        print(" H",sorted(H))
        print(" F",sorted(F))
        print(" C",sorted(C))
