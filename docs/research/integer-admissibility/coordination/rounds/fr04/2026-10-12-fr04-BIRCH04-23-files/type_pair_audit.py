#!/usr/bin/env python3
"""BIRCH04/23 deterministic, preregistered exact label/count audit.

Proves no theorem without the accompanying mathematical argument.
Hypothesized genuine-cycle conditional mass thresholds are imported author candidates.
"""
from fractions import Fraction
import json

U = 137528045312
Z = 80448749305
F = Fraction(145893750, 17)
T_VALUES = (300000000, 500000000, 600000000, 800000000)


def labels(ell):
    """Conservative (r,Q) count under capture R>=47 and original ARR cone."""
    total = 0
    items = []
    for r in range(1, 48):
        if r + ell < 47:
            continue
        qmax = (3*r + 29 - 2*ell) // 5
        if qmax >= 0:
            total += qmax + 1
            items.extend((r,q) for q in range(qmax+1))
    assert total == len(items) == len(set(items))
    return total


def height_cap(H):
    return Fraction(2**(H+1)-1, 2**H)


def lower(baseline, cap, qmult, T, types):
    """Strict W(nearest) > baseline - cost; strict matching > half."""
    C = 1+(U-1)//T
    cost = C * types * cap
    lower_weight = Fraction(baseline)-cost
    half = lower_weight/2
    if half>0:
        guaranteed = half.numerator//half.denominator + 1
    else:
        guaranteed=0
    return dict(
        period_gap_cap_T=T, long_gaps_per_class=(U-1)//T,
        deleted_source_weight_upper=str(cost),
        retained_later_weight_strict_lower=str(lower_weight),
        matching_later_weight_strict_lower=str(half),
        guaranteed_endpoint_disjoint_pairs=guaranteed,
        assumption='one genuine selected length, one root/head and one actual original low class'
    )


summary = {}
for ell in range(26,45):
    v=labels(ell)
    assert v<=443, (ell,v)
    summary[str(ell)]=v
assert labels(26)==443
assert len(summary)==19
assert max(summary.values())==443

extremes = {}
for label, ell, H, mass in (
    ('ell26',26,8,642837),
    ('ell27',27,6,443629),
    ('ell44',44,6,443629),
    ('uniform_27_to_44',None,6,443629)
):
    v=443 if ell is None else labels(ell)
    result={}
    for T in T_VALUES:
        result[str(T)] = lower(mass,height_cap(H),None,T,2*v)
        # All per-label matchings from different source types have disjoint
        # ENDPOINTS, but their chronological intervals may overlap.
        if result[str(T)]['guaranteed_endpoint_disjoint_pairs']:
            nclasses=(H+1)*2*v
            lower_f=Fraction(result[str(T)]['matching_later_weight_strict_lower'])
            result[str(T)]['guaranteed_single_type_pairs'] = lower_f.numerator//(lower_f.denominator*nclasses) + 1
        else:
            result[str(T)]['guaranteed_single_type_pairs'] = 0
    extremes[label]=result

all_length={}
for label,H in (('ell1_to_11',9),('ell12_to_44',6)):
    all_length[label]={}
    for T in (20000000,40000000):
        all_length[label][str(T)]=lower(17191,height_cap(H),None,T,1)

result = dict(
    u=U,z=Z,source='BIRCH04/23 finite exact certificate; see mathematical text for assumptions',
    label_count_by_selected_ell=summary,
    max_label_count=max(summary.values()),
    max_c_subtypes_per_rq=2,
    captured_low_type_pairs=extremes,
    original_all_length_equal_height=all_length,
    rational_arithmetic='all counts exact Python Fraction',
    review='candidate author arithmetic; theorem and original source lower require independent review',
    test_status='PASS'
)
print(json.dumps(result,indent=2,sort_keys=True))
