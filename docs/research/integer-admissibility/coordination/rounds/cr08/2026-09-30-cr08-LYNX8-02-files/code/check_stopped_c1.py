from fractions import Fraction
from math import ceil
import json

u,z=44,27
n=u+z
L=[0,0,1,1,2,3,3,4,3,4,5,5,5,4,4,5,3,4,5,4,5,5,5,5,4,5,4,5,4,4,5,6,5,5,5,5,6,5,6,5,5,6,5,6,0]
D=2**n-3**u
a=[((t+1)*z)//u-(t*z)//u for t in range(u)]
g=[a[t]+L[t]-L[t+1] for t in range(u)]
assert min(g)>=0 and sum(g)==z and L[0]==L[u]==0

U=[t*z//u for t in range(u)]
r=[(t*z)%u for t in range(u)]
cells=[]
for t in range(1,u):
    for h in range(1,L[t]+1):
        label=r[t]+u*(h-1)
        weight=2**(t+U[t]-h-2)*3**(u-1-t)
        cells.append((label,weight))
labels={q for q,_ in cells}
mins=[(q,w) for q,w in cells if q-u not in labels and q-z not in labels]
S=sum(w for _,w in cells)
E=S-min(w for _,w in mins)

b=2
G=2**(b-2)
Q=2**n*G
mstar=E//D
qstar=Q//D
R=mstar-qstar
assert Q <= E < 2*Q
assert (mstar,qstar,R)==(2,1,1)

# The exploratory aggregate C1 point used U=V=1,F=0.
# Reviewed L23-C3 applies on this cycle-facing contained-child strip.
M_formal=2
M_seam_cap=mstar//2
assert M_formal > M_seam_cap

# Parent seam: u even and S mod 8 == 1 means h_2=3 by OAC-R14.
assert u%2==0 and S%8==1
h2=3

# Context check: the candidate also passes the CBR-R29 uniqueness implication.
omega=[3**(u-1-t)*2**(t+U[t]) for t in range(u)]
m_mech=Fraction(sum(omega),D)
M=max(L[:-1])
first_k=None
factor_count=None
for k in range(1,u):
    if 3**k >= 2**M*m_mech:
        first_k=k
        fac={tuple(g[(t+i)%u] for i in range(k)) for t in range(u)}
        factor_count=len(fac)
        assert factor_count==u
        break

out={
 "row":{"u":u,"z":z,"n":n,"D":D},
 "L":L,"g":g,"M":M,
 "ideal":{"cells":len(cells),"S":S,"E":E,"min_cell_weight":min(w for _,w in mins),"seam_h2":h2},
 "transition":{"b":b,"G":G,"Q":Q,"mstar":mstar,"qstar":qstar,"R":R},
 "stopped_C1":{"formal_U":1,"formal_V":1,"formal_F":0,"formal_M":M_formal,
                "L23_C3_M_cap":M_seam_cap,"rejected":True},
 "CBR_R29_context":{"first_k":first_k,"factor_count":factor_count}
}
print(json.dumps(out,indent=2))
