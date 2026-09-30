from fractions import Fraction
import json

u,z=56,33
n=u+z
L=[0,0,1,1,2,0,1,1,0,0,0,0,1,0,1,1,1,1,0,1,1,1,1,1,2,0,1,1,2,1,1,2,0,1,2,1,1,1,1,0,1,1,1,2,0,1,1,1,1,1,1,1,1,2,0,1,0]
D=2**n-3**u
Q=2**n

a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
g=[a[t]+L[t]-L[t+1] for t in range(u)]
assert min(g)>=0 and sum(g)==z
U=[t*z//u for t in range(u)]
r=[(t*z)%u for t in range(u)]
j=[t+U[t]-L[t] for t in range(u)]

cells=[]
for t in range(1,u):
    for h in range(1,L[t]+1):
        label=r[t]+u*(h-1)
        weight=2**(j[t]-2)*3**(u-1-t)
        # height-h cell has the extra geometric factor 2^{-(h-1)}
        weight//=2**(h-1)
        cells.append((label,t,h,weight))
labels={c[0] for c in cells}
mins=[c for c in cells if c[0]-u not in labels and c[0]-z not in labels]
S=sum(c[3] for c in cells)
E=S-min(c[3] for c in mins)
assert (E//D,(E-Q)//D,Q//D)==(8,2,6)
assert S%8==1  # u even: OAC-R14 parent seam h_2=3

# CBR-R29 context: first firing factor depth is 6 and all 56 factors are distinct.
omega=[3**(u-1-t)*2**(t+U[t]) for t in range(u)]
m_mech=Fraction(sum(omega),D)
M=max(L[:-1])
first_k=None
for k in range(1,u):
    if 3**k >= 2**M*m_mech:
        first_k=k
        factors={tuple(g[(t+i)%u] for i in range(k)) for t in range(u)}
        assert len(factors)==u
        break
assert first_k==6

targets={
 "P2":2*D+Q,
 "N7":7*D-Q,
 "N8":8*D-Q,
}

def vp(x,p):
    e=0
    while x%p==0:
        x//=p; e+=1
    return e

assert L[55]==1 and L[54]==0 and j[55]==86
assert vp(targets["P2"],3)==1
assert vp(targets["N7"],3)==1
assert vp(targets["N8"],3)==0

# RR-R14 exact filter-mass expansion:
# S_+(F)=sum_t 2^(j_t(L)-2) 3^(u-1-t) (2^k_t-1).
# If k_55=1, the terminal term has v3=0. If k_55=0, L_54=0
# makes every possible nonzero last term divisible by 3^2.
# Hence v3=1 is impossible for any literal filter.
# For v3=0, k_55=1 is forced and the mass residue is 2^(86-2)=1 mod3.
assert pow(2,j[55]-2,3)==1
assert targets["N8"]%3==2

out={
 "row":{"u":u,"z":z,"n":n,"D":D,"Q":Q},
 "L":L,"g":g,
 "ideal":{"S":S,"E":E,"seam_h2":3,"cells":len(cells)},
 "RR_R61":{"qstar":6,"R":2,"A":2,"forced_plus":[2],"forced_minus":[7,8]},
 "CBR_R29":{"first_k":first_k,"factor_count":u},
 "forced_masses":targets,
 "v3":{name:vp(value,3) for name,value in targets.items()},
 "terminal":{"L55":L[55],"L54":L[54],"j55":j[55],"terminal_nonzero_residue_mod3":1},
 "disposition":{
   "P2":"NO_LITERAL_FILTER: v3(target)=1 impossible",
   "N7":"NO_LITERAL_FILTER: v3(target)=1 impossible",
   "N8":"NO_LITERAL_FILTER: v3=0 forces terminal edit but target residue 2 != 1 mod3"
 }
}
print(json.dumps(out,indent=2))
