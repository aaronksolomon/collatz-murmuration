#!/usr/bin/env python3
"""PINE03/16: bounded T94 residual language and exact local phase/path construction.
Preregistered in matching run.md; this is a scoped scalar-root control, not a cycle.
"""
import json
from math import comb
from decimal import Decimal, localcontext

N, U, Z = 217976794617, 137528045312, 80448749305
a, b = 53*Z-31*U, 24*U-41*Z
assert (a,b)==(414308493,2274365983)
assert 12*Z-7*U == a+b
assert 89*Z-52*U == 4*a+3*b
assert 94*Z-55*U == a-b
assert 0<4*a+3*b<U and 0<a<b

# Exact finite language counts, independently by first-block renewal decomposition.
def single_block(d,h):
    if d<2 or h<1:return 0
    return sum(comb(h-1,l-1) for l in range(1,min(h,d-1)+1))

dp=[[0]*7 for _ in range(23)]
for d in range(2,23):
    for h in range(1,7):
        ans=single_block(d,h)
        for firstd in range(2,d-1):
            for firsth in range(1,h):
                ans+=single_block(firstd,firsth)*dp[d-firstd][h-firsth]
        dp[d][h]=ans
        assert ans==comb(d+h-3,h-1), (d,h,ans)

for d in range(2,23):
    word=[1]*(d-1)+[2]
    rho=0;bits=0
    for e in word:
        rho=3*rho+(1<<bits)
        bits+=e
    assert bits==d+1 and rho==3**d-2**d

# A sector of nonseam original mechanical phase labels, not an ARR selection.
zinverse=pow(Z,-1,U)
chosen=None
for k in range(1,513):
    q_s=U-k
    s=(q_s*zinverse)%U
    if 129<=s<=U-125:
        chosen=(s,q_s)
        break
assert chosen is not None
s,q_s=chosen
w,t=s+89,s+94
q_w=(w*Z)%U
q_t=(t*Z)%U
assert U-a<=q_s<U
assert U-b<=q_t<q_s<U
assert q_t-q_s==a-b
assert q_w==q_s+4*a+3*b-U
assert (U+q_s+89*Z)//U-(U+q_s)//U==53 or ((s+89)*Z)//U-(s*Z)//U==53
assert ((s+89)*Z)//U-(s*Z)//U==53
assert ((s+94)*Z)//U-((s+89)*Z)//U==2

# Residual word (1,1,1,1,2), then thirty exponent-one letters.
word=[1]*4+[2]+[1]*30
assert len(word)==35 and sum(word)==36
heights=[8]
height=8
for j,e in enumerate(word):
    mech=((w+j+1)*Z)//U-((w+j)*Z)//U
    height+=mech-(e-1)
    assert height>=0
    heights.append(height)
assert heights[5]==9
assert heights[-1]>=9

D,E=len(word),sum(word)
M=1<<(E+2)
rho=0;cum=0
for e in word:
    rho=3*rho+(1<<cum)
    cum+=e
assert cum==E
residue=((1<<E)-rho)*pow(pow(3,D),-1,M)%M

with localcontext() as ctx:
    ctx.prec=105
    ln2=Decimal(2).ln()
    ln3=Decimal(3).ln()
    ln_lambda=Decimal(N)*ln2-Decimal(U)*ln3
    Lambda=ln_lambda.exp()
    delta=Lambda-1
    assert 0<delta<Decimal(2)**(-40)
    root=(1<<72)+1 # odd scalar control, not a certified S129 head
    A=((Decimal(8)+Decimal(q_w)/Decimal(U))*ln2-
       Decimal(w)*ln_lambda/Decimal(U)).exp()
    price=Decimal(0)
    current_A=A
    for e in word:
        price+=1/(3*current_A)
        current_A=current_A*3/Decimal(1<<e)
    Bstar=Decimal(21218888209)/Decimal(10)
    assert delta*Decimal(root)>Bstar
    lo=A*Decimal(root)
    hi=A*(Lambda*Decimal(root)-price)
    assert hi-lo>M and (Decimal(256)/Lambda)*(Bstar-Decimal(35)/3)>M
    X=residue+((int(lo)-residue)//M+1)*M
    assert Decimal(X)>lo and Decimal(X)<hi
    initial=X
    minstate=X
    cur_A=A
    min_slack=Decimal(10)**50
    states=[X]
    for j,e in enumerate(word):
        norm=Decimal(X)/cur_A-Decimal(root)
        min_slack=min(min_slack,norm,delta*Decimal(root)-norm)
        assert 0<norm<delta*Decimal(root)
        assert X>=(1<<71)
        v=3*X+1
        assert v%(1<<e)==0 and (v//(1<<e))%2==1,(j,e)
        X=v//(1<<e)
        states.append(X)
        minstate=min(minstate,X)
        cur_A=cur_A*3/Decimal(1<<e)
    norm=Decimal(X)/cur_A-Decimal(root)
    min_slack=min(min_slack,norm,delta*Decimal(root)-norm)
    assert 0<norm<delta*Decimal(root)
    assert X>=(1<<71) and X%4==1 # next positive exponent >=2
    Xt=states[5]
    assert (Xt+1)&(-(Xt+1))==1<<31
    # Following thirty odd accelerated exponents are exactly one.
    assert all(((3*states[5+j]+1)//2)%2==1 for j in range(30))
    out={
        "id":"PINE03/16","row":[N,U,Z],
        "a":a,"b":b,"rightmost_phase_sector_size":a,
        "selected_nonseam_source_phase":s,
        "q_s":q_s,"q_w":q_w,"q_t":q_t,
        "phases":{"w":w,"t":t,"last":t+30},
        "residual_words_checked":126,
        "max_residual_words":dp[22][6],
        "h_source_proposed":9,"h_w":heights[0],
        "h_t":heights[5],"h_last":heights[-1],
        "scalar_root_not_S129_certified":str(root),
        "source_residue":str(residue),"parity_modulus":str(M),
        "word":"1^4,2,1^30",
        "X_w":str(initial),"X_t":str(Xt),
        "X_t_plus_30":str(X),
        "min_state":str(minstate),
        "Lambda_minus_one":str(delta),
        "clock_price":str(price),
        "source_interval_width":str(hi-lo),
        "minimum_clock_slack":str(min_slack),
        "physical_complete_word_verified":True,
        "later_renewal_r":30,
        "unverified_gates":[
          "preceding original selected full (r,ell,Q) reset block",
          "same integer X_w equals preceding actual F_{R,G} image",
          "later selected complete positive run and incoming ARR genealogy",
          "licensed S129 root head and global cyclic closure"
        ]
    }
print(json.dumps(out,indent=2))
