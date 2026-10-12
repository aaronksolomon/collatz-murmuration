#!/usr/bin/env python3
"""Exact standalone reproducer for EIGER01/07's preregistered successful case.
Uses the published winning finite witness, not a new search; Python stdlib only.
"""
import json, math
N,U,Z=485,306,179
D=2**N-3**U
A=[(t+1)*Z//U-t*Z//U for t in range(U)]
omega=[2**(t+t*Z//U)*3**(U-1-t) for t in range(U)]
rho_mech=sum(omega)
B=next(b for b in range(1,N+1) if 2**b*D>rho_mech)
x=32815
v=x; head=[]
for j in range(B):
    head.append(v&1)
    v=(3*v+1)//2 if v&1 else v//2
assert head[0]==head[-1]==1
positions=[j for j,b in enumerate(head) if b]
L=[0]*(U+1)
for t,j in enumerate(positions):L[t]=t*Z//U+t-j
last=len(positions)-1
for t in range(last,U): L[t+1]=max(0,L[t]-1)
start=max(last+L[last]+4,last+4)
ones=[t for t in range(start,U-12) if A[t]==1]
ups=set(ones[:11:2]);peak=max(ups)+1; end=peak+6
assert (peak,end)==(35,41)
h=0
for t in range(start,peak):
    if t in ups:h+=1
    L[t+1]=h
for t in range(peak,end):
    h-=1;L[t+1]=h
assert h==0
GADGET_TOPS=[48,53,65,96,113,125]
for t in GADGET_TOPS:
    assert A[t-2]==A[t-1]==1 and L[t-1]==L[t]==0
    L[t-1],L[t]=1,2
G=[A[t]+L[t]-L[t+1] for t in range(U)]
assert L[0]==L[-1]==0 and all(0<=g<=2 for g in G)
w=''.join('1'+'0'*g for g in G)
assert len(w)==N and w[:B]==''.join(map(str,head))
assert math.gcd(N,U)==1 and sum(G)==Z
run=best=0
for g in G+G:
    run=run+1 if g==0 else 0
    best=max(best,run)
assert best==3
s=pow(Z,-1,U)
H=max(L)
val=[0]*U
for t in range(U):val[t*Z%U]=2**(H-L[t])
q=[2*val[0]-val[-1]]+[val[r]-val[r-1] for r in range(1,U)]
def v3(v):
    n=0
    while v and v%3==0:v//=3;n+=1
    return n
peakq=q[peak*Z%U];gadget_q=[q[t*Z%U] for t in GADGET_TOPS]
assert H==6 and peakq==-63 and v3(peakq)==2
assert gadget_q==[-48]*6 and all(v3(v)==1 for v in gadget_q)
rho=sum(2**(t+t*Z//U-L[t])*3**(U-1-t) for t in range(U))
assert rho%D!=0 and x<=rho_mech//D and x<2**B
# independent affine prefix entrance mod 2^B
k=sum(head)
rb_sum=sum(head[j]*2**j*3**sum(head[j+1:]) for j in range(B))
assert x==(-rb_sum*pow(3**k,-1,2**B))%2**B
# exact low-height odd and full-physical cyclic factor counts
odd_starts=[];j=0
for t,g in enumerate(G):odd_starts.append(j);j+=1+g
assert j==N
p=lambda index,b: ''.join(w[(index+i)%N] for i in range(b))
min_b=lambda c:next(i for i in range(1,N+1) if 2**i*D>c)
b2=min_b(2**4*rho_mech);b6=min_b(2**8*rho_mech)
bfull=min_b(6*2**H*rho_mech+D)
nlow=sum(L[t]<=2 for t in range(U))
cap2=len(set(p(j,b2) for j in range(N)))
local2=len(set(p(odd_starts[t],b2) for t in range(U) if L[t]<=2))
capfull=len(set(p(j,bfull) for j in range(N)))
assert (B,b2,b6,bfull)==(17,21,25,25)
assert (nlow,cap2,local2,capfull)==(291,175,96,198)
print(json.dumps({
 'n':N,'u':U,'z':Z,'B':B,'floor_m_mech':rho_mech//D,'prefix_entrance':x,
 'height':H,'high_peak_time':peak,'high_peak_coefficient':peakq,'high_peak_v3':v3(peakq),
 'gadgets':GADGET_TOPS,'gadget_coefficients':gadget_q,
 'max_gap':max(G),'longest_cyclic_zero_gap_run':best,
 'variation':sum(abs(L[t+1]-L[t]) for t in range(U)),
 'rho_mod_D':str(rho%D),'D':str(D),
 'b2':b2,'low_odd_count':nlow,'p_w_b2':cap2,'low_odd_distinct_factors':local2,
 'bfull':bfull,'p_w_bfull':capfull,
 'full_D_admissible':rho%D==0},indent=2))
