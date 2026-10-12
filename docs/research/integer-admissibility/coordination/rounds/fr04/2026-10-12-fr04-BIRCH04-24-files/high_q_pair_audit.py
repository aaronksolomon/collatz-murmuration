#!/usr/bin/env python3
"""BIRCH04/24 bounded exact arithmetic: captured Q>=3 and head-attained surplus pair types."""
from fractions import Fraction
from math import comb
import json

U=137528045312
Z=80448749305
HEAD_CUTOFF=18000
T_VALUES=(350000000,400000000,450000000,500000000,550000000,600000000)


def counts(ell):
    v=0
    m=0
    count_by_small_q={}
    for q in range(3):
        nr=sum(1 for r in range(1,48) if r+ell>=47 and 2*ell+5*q<=3*r+29)
        count_by_small_q[str(q)]=nr
        m+=nr*comb(ell+q-1,q)
    for r in range(1,48):
        if r+ell<47:continue
        qmax=(3*r+29-2*ell)//5
        if qmax>=3:v+=qmax-2
    return v,m,count_by_small_q


def frac(x):
    if isinstance(x,Fraction):return str(x)
    return str(Fraction(x))


def bound(ell,T,v,m):
    H=8 if ell==26 else 6
    W=642837 if ell==26 else 443629
    C=1+(U-1)//T
    cap=Fraction(2**(H+1)-1,2**H)
    source_surplus=Fraction(W-HEAD_CUTOFF-m)
    lost=C*2*v*cap
    rem=source_surplus-lost
    half=rem/2
    pairs=half.numerator//half.denominator+1 if half>0 else 0
    max_types=(H+1)*2*v
    oneclass=half.numerator//(half.denominator*max_types)+1 if half>0 and max_types else 0
    return dict(T=T,charged_early_or_Q_weight_bound=HEAD_CUTOFF+m,
      positive_Q_type_labels=v,including_C_label_budget=2*v,
      within_type_long_gap_cap=(U-1)//T,
      within_type_deleted_source_weight_upper=frac(lost),
      same_source_retained_weight_strict_lower=frac(rem),
      same_type_matching_later_weight_strict_lower=frac(half),
      guaranteed_endpoint_disjoint_pairs=pairs,
      guaranteed_one_identical_type_pairs=oneclass,
      fires=bool(half>0))

rows={}
for ell in range(26,45):
    v,m,small=counts(ell)
    cases={str(T):bound(ell,T,v,m) for T in T_VALUES}
    rows[str(ell)]={'ell':ell,'v_Q_ge3':v,'M_Q_lt3':m,'r_counts_Q0_Q1_Q2':small,'tests':cases}

uniform={}
for T in T_VALUES:
    tests=[(int(key),v['tests'][str(T)]) for key,v in rows.items() if int(key)>=27]
    e,obj=min(tests,key=lambda p:Fraction(p[1]['same_type_matching_later_weight_strict_lower']))
    uniform[str(T)]={'minimum_matching_later_weight_strict_lower':obj['same_type_matching_later_weight_strict_lower'],
                     'worst_selected_length':e,
                     'minimum_guaranteed_pair_count':min(item['guaranteed_endpoint_disjoint_pairs'] for _,item in tests),
                     'every_length_fires':all(item['fires'] for _,item in tests)}
assert len(rows)==19
assert rows['26']['v_Q_ge3']<443
result=dict(status='PASS exact bounded 19-row arithmetic',u=U,z=Z,
 source_scope='one hypothetical genuine FR04 original ARR selection on one licensed head/root',
 author_mass_inputs='BIRCH04 HM26/16 and HM4/15 author-candidate conditional captured low-branch masses',
 retained_predicates='actual outgoing Q>=3 and physical head-to-incoming54-oldest Gamma>=10 for actual sources s>=18000',
 rows=rows,uniform_ell27_to_44=uniform,
 run_qualifiers='no independent selected populations/roots/words, no interval surplus addition, no orbit simulations; independent semantic review pending')
print(json.dumps(result,sort_keys=True,indent=2))
