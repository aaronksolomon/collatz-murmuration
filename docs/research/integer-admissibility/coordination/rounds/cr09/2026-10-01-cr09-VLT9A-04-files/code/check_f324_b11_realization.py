from itertools import product

MOD = 2048
counts = [1,1,1,2,2,2,3,3,4,4,4]
cells = []
for A,n in enumerate(counts):
    for a in range(1,n+1):
        d=A-a
        cells.append((a,d,A))

def leq(x,y):
    return x[0] >= y[0] and x[1] <= y[1]

def is_down(S, universe):
    S=set(S)
    return all(y in S for x in S for y in universe if leq(y,x))

def wt(cell):
    a,d,A=cell
    return (-pow(2,A,MOD)*pow(3,-(d+4),MOD)) % MOD

def mass(F):
    return sum(wt(x) for x in F) % MOD

B6={x for x in cells if x[2] < 6}
P6={(1,-1,0),(1,0,1),(1,1,2),(2,1,3),(2,2,4),(2,3,5)}
F6={(1,0,1),(1,1,2),(2,2,4),(2,3,5)}
C6={(2,3,5)}
TARGET_H={
    (3,5,8),(3,6,9),(3,7,10),
    (4,5,9),(4,6,10),
}
GEN=(4,5,9)
Q=158
TARGET_C=(Q+2)%MOD

parents=[]
for T2 in range(3,9):
  for T3 in range(2,8):
    for T4 in range(3,7):
      S=set()
      for x in cells:
        a,d,A=x
        if a==1 and d<=1: S.add(x)
        elif a==2 and d<=T2: S.add(x)
        elif a==3 and d<=T3: S.add(x)
        elif a==4 and d<=T4: S.add(x)
      if (S & B6) != P6: continue
      if not is_down(S,cells): continue
      H={x for x in S if leq(GEN,x)}
      if H != TARGET_H: continue
      parents.append(frozenset(S))
parents=sorted(set(parents), key=lambda s:(len(s),sorted(s)))

def all_child_ideals(parent):
    by_a={a:sorted([x[1] for x in parent if x[0]==a]) for a in range(1,5)}
    choices=[]
    for a in range(1,5):
        ds=by_a[a]
        lo=min(ds)-1 if ds else -2
        choices.append([lo]+ds)
    out=[]
    for th in product(*choices):
        J={x for x in parent if x[1] <= th[x[0]-1]}
        if is_down(J,parent):
            out.append(frozenset(J))
    return sorted(set(out), key=lambda s:(len(s),sorted(s)))

checks=0
survivors=[]
for P in parents:
    H=TARGET_H
    children=all_child_ideals(P)
    Fs=[]
    Cs=[]
    for J in children:
        F=set(P)-set(J)
        if not H <= F:
            continue
        low=F & B6
        m=mass(F)
        if low==F6 and m==2:
            Fs.append(frozenset(F))
        if low==C6 and m==TARGET_C:
            Cs.append(frozenset(F))
    for F in Fs:
        for C in Cs:
            checks += 1
            survivors.append((P,F,C))
            if len(survivors) >= 20:
                break
        if len(survivors) >= 20: break
    if len(survivors) >= 20: break

print("target_q",Q,"target_C_mod",TARGET_C)
print("parents_with_exact_H",len(parents))
print("filter_pair_checks",checks)
print("survivors_stored",len(survivors))
if survivors:
    P,F,C=survivors[0]
    print("parent",sorted(P))
    print("H",sorted(TARGET_H))
    print("F",sorted(F))
    print("C",sorted(C))
    print("mass_F_mod",mass(F),"mass_C_mod",mass(C))
