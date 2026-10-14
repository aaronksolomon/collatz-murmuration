"""BIRCH04/37 independent exact arithmetic check of OAK04-RNC1 and P0108.
Fixed, bounded arithmetic only: R=2..91; selected ell=25..44; one
saved actual three-edge packet; no seed search or cycle simulation.
"""
from fractions import Fraction
from math import comb, floor
import json

u=137528045312
z=80448749305
a=53*z-31*u
b=24*u-41*z
d=12*z-7*u
assert (a,b,d)==(414308493,2274365983,2688674476)
assert 53*(d+a)+91*a < 2*u
rnear=[]; exterior=[]
for R in range(2,92):
    # nearest G only, with neighbor guards; any other G is farther
    center=(R*z)//u
    for G in range(center-2,center+4):
        v=abs(G*u-R*z)
        if v<=d:rnear.append((R,G,v))
        elif v<d+a: exterior.append((R,G,v))
assert sorted(rnear)==sorted([(12,7,d),(41,24,b),(53,31,a)])
assert not exterior
assert abs(38*u-65*z)==d+a
assert 53*(d+a)+91*a==202160170220

# Exactly the adopted FR04-R6 near later-weight numerators, before exceptional deletion.
L25=Fraction(7529450987,8704)
Lother=Fraction(8467384893,4352)
Lfull=Fraction(3440044857,1088)
rows=[]
for ell in range(25,45):
    Q=31-ell
    N=comb(30,Q) if Q>=3 else 0
    base=L25 if ell==25 else (Lfull if ell>=32 else Lother)
    upper=base-N
    pairs=upper.numerator//(upper.denominator*1120)+1
    row={'ell':ell,'Q_exception':Q if Q>=3 else None,'exceptional_count':N,'near_weight_remaining_lower':str(upper),'forced_one_cell_pairs':pairs}
    rows.append(row)
assert [rows[i]['forced_one_cell_pairs'] for i in range(9)]==[243,1610,1713,1734,1738,1738,1738,2824,2824]

# Fully observed P0108 packet s=98; direct odd-to-odd and exact FR04 heights.
x=35884800136485096159799
start=x
steps=[]
for e in (1,1,3):
    n=3*x+1
    v=(n & -n).bit_length()-1
    assert v==e,(v,e)
    x=n>>e
    steps.append((e,x))
assert x==30277800115159299884831
assert (1+1+3)==5
assert (98+98*z//u-155)==0
assert (101+101*z//u-160)==0
assert (101*z//u)-(98*z//u)==2
assert 32*x == 27*start + 19
# Constant is 3-step affine offset; independent source-to-end integer check.
assert x > 2**71
assert start > 2**71
root=28620478945370358832123
assert root<start<2*root and root<x<2*root
assert 2*u-3*z == 33709842709 > 0
# Positive log defect iff 32/27>1, while height credit is 0.
assert 2*u-3*z>0
assert start%2==x%2==1
assert (3*start+1)%2==0
result={'status':'PASS','R_G_resonance':rnear,'near_exterior_counterexamples':exterior,
        'distance_margin':d+a,'RNC1_source_exception_and_matching':rows,
        'P0108_phase98':{'numerical_root':str(root),'first_head_k':23,'phase_s':98,'phase_v':101,
        'incoming54_range':[44,98],'actual_e':[1,1,3],
        'states':[str(start),str(x)],'U':[98*z//u,101*z//u],
        'B':[155,160],'L':[0,0],'full_next_marker':1,
        'normal_weight_ratio':'32/27','log_defect_sign':'positive','height_credit':0},
        'interpretation':'RNC opposite signed logarithmic deficit does not force canonical-height supplier; finite actual after-head P0108 controls that transfer. No global original ARR or S129 license.'}
print(json.dumps(result,indent=2))
