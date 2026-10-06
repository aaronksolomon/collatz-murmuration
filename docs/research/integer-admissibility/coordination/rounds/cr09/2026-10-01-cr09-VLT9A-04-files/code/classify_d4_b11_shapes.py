from itertools import product
MOD=2048
counts=[1,1,1,2,2,2,3,3,4,4,4]
cells=[(a,A-a,A) for A,n in enumerate(counts) for a in range(1,n+1)]
def leq(x,y): return x[0]>=y[0] and x[1]<=y[1]
def is_down(S,U):
    S=set(S); return all(y in S for x in S for y in U if leq(y,x))
def wt(x):
    a,d,A=x; return (-pow(2,A,MOD)*pow(3,-(d+4),MOD))%MOD
def mass(F): return sum(wt(x) for x in F)%MOD
B6={x for x in cells if x[2]<6}
P6={(1,-1,0),(1,0,1),(1,1,2),(2,1,3),(2,2,4),(2,3,5)}
F6={(1,0,1),(1,1,2),(2,2,4),(2,3,5)}
C6={30:{(2,3,5)},62:set()}
GEN=(4,4,8)
qs=[q for q in range(MOD) if q%32==30]

parents_all=[]
for T2 in range(3,9):
  for T3 in range(2,8):
    for T4 in range(3,7):
      S=set()
      for x in cells:
        a,d,A=x
        if a==1 and d<=1:S.add(x)
        elif a==2 and d<=T2:S.add(x)
        elif a==3 and d<=T3:S.add(x)
        elif a==4 and d<=T4:S.add(x)
      if S&B6!=P6 or not is_down(S,cells) or GEN not in S: continue
      parents_all.append(frozenset(S))
parents_all=sorted(set(parents_all),key=lambda s:(len(s),sorted(s)))

def child_ideals(P):
    by={a:sorted(x[1] for x in P if x[0]==a) for a in range(1,5)}
    choices=[]
    for a in range(1,5):
      ds=by[a]; choices.append(([min(ds)-1]+ds) if ds else [-2])
    out=[]
    for th in product(*choices):
      J={x for x in P if x[1]<=th[x[0]-1]}
      if is_down(J,P):out.append(frozenset(J))
    return sorted(set(out),key=lambda s:(len(s),sorted(s)))

def Hshape(r0,m4,m3=0,m2=0):
    H={(4,4+t,8+t) for t in range(m4)}
    if r0>=2:H|={(3,4+t,7+t) for t in range(m3)}
    if r0>=3:H|={(2,4+t,6+t) for t in range(m2)}
    return H

# Generate unique clipped shapes from representative lengths 1..5;
# caps make larger lengths equivalent at B11.
shape_set=set()
for r0 in (1,2,3):
  for l1 in range(1,6):
    if r0==1:
      shape_set.add((1,min(l1,3),0,0)); continue
    for l2 in range(1,l1+1):
      if r0==2:
        shape_set.add((2,min(l1,3),min(l2,4),0)); continue
      for l3 in range(1,l2+1):
        shape_set.add((3,min(l1,3),min(l2,4),min(l3,5)))
shapes=sorted(shape_set)

for shape in shapes:
    r0,m4,m3,m2=shape
    Htar=Hshape(r0,m4,m3,m2)
    parents=[P for P in parents_all if {x for x in P if leq(GEN,x)}==Htar]
    qhits={}
    for P in parents:
      children=child_ideals(P); Fs=[]; Cs={30:[],62:[]}
      for J in children:
        F=set(P)-set(J)
        if not Htar<=F: continue
        low=F&B6; m=mass(F)
        if low==F6 and m==2:Fs.append(frozenset(F))
        for q64 in (30,62):
          if low==C6[q64]:Cs[q64].append((frozenset(F),m))
      for q in qs:
        if Fs and any(m==(q+2)%MOD for F,m in Cs[q%64]):
          qhits[q]=qhits.get(q,0)+1
    print("shape",shape,"parents",len(parents),"q_hits",sorted(qhits.items()))
