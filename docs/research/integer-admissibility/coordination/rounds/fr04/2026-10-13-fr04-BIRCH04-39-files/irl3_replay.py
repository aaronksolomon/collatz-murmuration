"""BIRCH04/39: exact one-fixture OAK04/15 independent 54-back/59-forward audit.
NO SEARCH. Python 3.12+ standard library only. Input bytes from the published
OAK04-IRL3 fixed one-source certificate. Decimal checks are supporting;
analytic exact integer and physical floor checks are decisive.
"""
from decimal import Decimal, localcontext
from math import gcd
import json

u=137528045312
z=80448749305
n=u+z
s=65470613333
source=6957576226317295540153343
back=[2,5,2,4,5,3,2,5,2,4,2,5,3,2,4,5,2,5,3,2,4,3,3,2,5,2,4,3,2,4,2,3,3,2,2,5,2,5,2,4,3,3,2,2,3,2,4,2,5,3,2,5,3,3]
forward=[1]*9+[2,2,6]+[1]*38+[23,2,2]+[1]*3+[2,5,3]
assert len(back)==54 and len(forward)==59
assert source%3 != 0 and source%2==1

def v2(k):
    assert k>0
    return (k & -k).bit_length()-1

def U(t):return (t*z)//u

def q(t):return (t*z)%u

def odd_step(x):
    v=3*x+1
    e=v2(v)
    y=v>>e
    assert y>0 and y%2==1
    return y,e

# Reconstruct actual predecessors independently.
X=[source]
for e in reversed(back):
    y=X[-1]
    t=(1<<e)*y-1
    assert t%3==0
    x=t//3
    assert x>0 and x%2==1 and x%3!=0
    Y,E=odd_step(x)
    assert (Y,E)==(y,e)
    X.append(x)
oldest=X[-1]
assert oldest==358128989068058569242131844501582035242512981774577
states=list(reversed(X))
es=list(back)
assert states[54]==source
for e in forward:
    y,E=odd_step(states[-1]);assert E==e
    states.append(y);es.append(E)
assert len(states)==114 and len(es)==113
end_marker=odd_step(states[-1])[1]
assert end_marker==1 and es[53]==3
assert all(odd_step(states[j])==(states[j+1],es[j]) for j in range(113))

# All indexed canonical heights; compute from exact source L_s=9.
heights=[None]*114
heights[54]=9
start=s-54
for j in range(53,-1,-1):
    t=start+j
    heights[j]=heights[j+1]-(U(t+1)-U(t))+(es[j]-1)
for j in range(54,113):
    t=start+j
    heights[j+1]=heights[j]+(U(t+1)-U(t))-(es[j]-1)
assert min(heights)>=0
assert all(0<=heights[j]<=U(start+j) for j in range(114))
assert [heights[j] for j in (54,66,107,113)]==[9,9,9,5]
assert min(heights[54:])==5 and max(heights[54:])==31
assert heights[0]==94 and max(heights[:55])==94
assert states[54]==source
assert [states[j] for j in (54,66,107,113)]==[
    6957576226317295540153343,
    7052500280933932989415423,
    6972119745595093929115567,
    620443761540383724893219]
assert min(states[54:])==620443761540383724893219
assert max(states[54:])==34658595244359685744906829387093
assert min(states)>2**71

# Strict original local packet tests at three actual reset phases.
packets=[]
for phase_offset,r,ell,Q,R,G in [(0,9,3,4,12,7),(12,38,3,21,41,24),(53,3,3,4,6,7)]:
    j=54+phase_offset
    assert es[j-1]>=2 and all(e==1 for e in es[j:j+r])
    pos=es[j+r:j+R]
    assert len(pos)==ell and all(e>=2 for e in pos)
    assert sum(e-2 for e in pos)==Q and sum(e-1 for e in es[j:j+R])==G
    assert r+ell==R and 2*ell+5*Q<=3*r+29 and 64*3**R>2**(R+G)
    assert es[j+R]==1 if j+R<113 else end_marker==1
    assert heights[j]==9
    packets.append(dict(source_phase=s+phase_offset,r=r,ell=ell,Q=Q,
                        image_phase=s+phase_offset+R,source_integer=str(states[j]),
                        image_integer=str(states[j+R])))

D=12*z-7*u
A=53*z-31*u
assert q(s)==D+1 and q(s+53)==D+1+A
cuts=sorted(((k*z)%u for k in range(-1,55)))
assert cuts[cuts.index(D)+1]==2*D
assert D<q(s)<q(s+53)<2*D
assert U(s+53)-U(s)==31
assert sum(e-1 for e in forward[:53])==31
assert gcd(u,z)==1

# Exact 2-adic source cylinder for the prescribed 53-edge word.
C=0
B=0
for e in forward[:53]:
    C=3*C+2**B
    B+=e
assert B==84
mod=2**(B+1)
inv3=pow(pow(3,53,mod),-1,mod)
res=((2**B-C)*inv3)%mod
assert res==source
assert source.bit_length()==83

# Explicit non-search numerical root-band scalar and exact floor checks.
with localcontext() as ctx:
    ctx.prec=145
    ln2=Decimal(2).ln()
    lam=Decimal(n)-Decimal(u)*Decimal(3).ln()/ln2
    assert 0<lam<Decimal(1)/(4*u)
    Lambda=(lam*ln2).exp()
    As=((Decimal(9)+Decimal(q(s))/Decimal(u)-Decimal(s)*lam/Decimal(u))*ln2).exp()
    t=Decimal(source)/As
    delta=(Lambda-1)
    Delta=t-t/Lambda
    assert Delta>Decimal(2_000_000_000)
    left=t/Lambda+Delta/3
    right=t-Delta/3
    candidate=int((left+right)/2)
    candidate += next(i for i in range(10) if (candidate+i)%2 and (candidate+i)%3)
    x=candidate
    assert left<Decimal(x)<right
    assert 2**71+3<=x<2**75 and x%3!=0
    # Exact integer floor test for every observed indexed state.
    for j,Y in enumerate(states):
        h=heights[j]
        assert (1<<h)*x<Y<(1<<(h+1))*x,(j,h,Y)
    # 160-digit high precision supports, but does not replace the analytic clock proof.
    clock_margin=[]
    for j,Y in enumerate(states):
        idx=start+j
        exp=Decimal(heights[j])+Decimal(q(idx))/Decimal(u)-Decimal(idx)*lam/Decimal(u)
        Aj=(exp*ln2).exp()
        P=Decimal(Y)/Aj-Decimal(x)
        M=delta*Decimal(x)-P
        assert P>100_000_000 and M>100_000_000,(idx,P,M)
        clock_margin.append((P,M))
    selected_clock=(str(clock_margin[54][0]),str(clock_margin[107][0]))
    minimum_margin=str(min(min(a,b) for a,b in clock_margin))
    delta_clock=str(delta*Decimal(x))

out=dict(status='PASS fixed OAK IRL3 exact 113 odd-edge audit',
         source=s,source_integer=str(source),oldest_integer=str(oldest),
         forward_exponents=59,backward_exponents=54,total_edges=113,
         all_true_odd_steps=True,all_3unit=True,
         actual_minimum_state=str(min(states)),actual_maximum_state=str(max(states)),
         min_height=min(heights),max_height=max(heights),
         reset_phases=[s,s+12,s+53,s+59],reset_heights=[9,9,9,5],
         same_cell_cut=[str(D),str(2*D)],source_and_return_q=[str(q(s)),str(q(s+53))],
         sum_excess_on_return_53=31,
         exact_53_word_cylinder_least_source=str(res),
         three_complete_selected_shape_packets=packets,
         concrete_numerical_scalar_root=str(x),lambda_decimal=str(lam),
         delta_times_root=str(delta_clock),
         clock_at_source_and_return=selected_clock,min_clock_margin=str(minimum_margin),
         mathematical_scope='Actual local fixed-phase single integer history and valid in-band root scalar; NOT an attained root-to-oldest ancestry, full S129 head, original heavy ARR selection or period.' )
print(json.dumps(out,indent=2,sort_keys=True))
