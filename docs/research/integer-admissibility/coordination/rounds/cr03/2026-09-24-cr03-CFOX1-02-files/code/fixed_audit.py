#!/usr/bin/env python3
"""Independent direct-sum check of one already supplied CR03-R0 certificate."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json, math, resource, sys, time
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parents[1]
start=time.process_time()
receipt=json.loads((HERE/'data/receipt.json').read_text())
rec=next(r for row in receipt['rows'] for r in row['recipes'] if r.get('status')=='exact-CR03-R0-witness')
n,u,s,d=rec['n'],rec['u'],rec['s'],rec['d']
A1,A2,B1,B2=rec['block_starts'];x=rec['certificate']['root'];Y=rec['certificate']['interior_state']
D=(1<<n)-3**u
m=[t*n//u for t in range(u)]
L=[]
for b1,b2 in ((0,0),(1,0),(0,1),(1,1)):
    cuts=(A1+b1*d,A2+b2*d,B1+(1-b1)*d,B2+(1-b2)*d)
    a,b,c,e=cuts
    heights=[]
    for t in range(u):
        if t<=6: h=m[t]-t
        elif t<a: h=3
        elif t<b: h=2
        elif t<=s: h=1
        elif t==s+1: h=2
        elif t<c: h=3
        elif t<e: h=2
        elif t<u-1: h=1
        else: h=0
        heights.append(h)
    L.append(heights)
terms=0
def direct(H,t):
    global terms
    p=3**(u-1);total=0
    for j in range(u):
        k=(t+j)%u
        mm=m[k]+(n if t+j>=u else 0)
        exp=mm-m[t]+H[t]-H[k]
        if exp<0: raise ArithmeticError('negative rotated position')
        total+=(1<<exp)*p
        p//=3;terms+=1
        if j%2048==0 and time.process_time()-start>45: raise TimeoutError('fixed-audit CPU')
    return total
N=[direct(h,0) for h in L];Z=[direct(h,s) for h in L]
if [hashlib.sha256(str(v).encode()).hexdigest() for v in N]!=rec['source_numerator_sha256']:
    raise ArithmeticError('direct root sum hash mismatch')
p,q=N[1]-N[0],N[2]-N[0];r,t=Z[1]-Z[0],Z[2]-Z[0];det=p*t-q*r
alpha=F((D*x-N[0])*t-q*(D*Y-Z[0]),det)
beta=F(p*(D*Y-Z[0])-(D*x-N[0])*r,det)
weights=[(1-alpha)*(1-beta),alpha*(1-beta),(1-alpha)*beta,alpha*beta]
if not all(w>0 for w in weights): raise ArithmeticError('weights')
if sum(weights)!=1 or sum(w*v for w,v in zip(weights,N))!=D*x or sum(w*v for w,v in zip(weights,Z))!=D*Y:
    raise ArithmeticError('moment equations')
# One additional forward generation, using the already certified new state at phase 7.
x7=rec['certificate']['local_states']['7'];v=3*x7+1;e=(v & -v).bit_length()-1
a7=m[8]-m[7]-1;predicted=3+1+a7-e
if (x7,v,e,predicted)!=(494543029,1483629088,5,-1): raise ArithmeticError('forward failing clause')
# Independent mechanical numerator and existing DX-R1.2 ceiling.
mech=direct([0]*u,0)
ell=1
while (1<<ell)*D < 24*mech+F(D,2): ell+=1
out={'status':'passed','direct_sum_terms':terms,'root':x,'interior_state':Y,
     'tau_approx':[float(alpha),float(beta)],'positive_four_source_weights':True,
     'root_and_middle_exact':True,'root_hashes_match':True,
     'second_generation':{'phase':7,'height':3,'state':x7,'three_x_plus_one':v,'valuation':e,'a':a7,'predicted_height':predicted},
     'omitted_DX_R1':{'ell':ell,'n':n,'necessary_upper':11*ell-4,'violated':n>11*ell-4},
     'cpu_seconds':time.process_time()-start,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
(HERE/'data/fixed-audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
