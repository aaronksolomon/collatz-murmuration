#!/usr/bin/env python3
"""ASPEN04/13: independently preregistered exact fixed CB10/HF11 arithmetic.

Analytic original-cycle/source inclusion not checked by this script.
"""
from fractions import Fraction as Fr
from math import ceil, comb
import json, sys

U=137528045312
Z=80448749305
F=Fr(145893750,17)
H3=Fr(39975191,1088)
M_C8=Fr(8732286107,2176)
S=Fr(1023,512)


def cdiv(a,b): return -((-a)//b)
def n_ell(ell):
    return sum(max(0,(3*R+29)//5-ell-2) for R in range(47,48+ell))
def n_all(ell):
    return sum(max(0,(3*R+29)//5-ell+1) for R in range(47,48+ell))

def as_fraction(x): return f'{x.numerator}/{x.denominator}'


def main():
    checks={}
    hf11=95*sum((Fr(8,5)**j for j in range(11)),Fr(0))
    checks['HF11_fraction']=hf11==Fr(162281022873,5859375)
    checks['HF11_threshold']=27695 < hf11 < 27696 and 27783-87>=27696
    cost_early_all=cdiv(27783,2)
    cost_early_long=cdiv(27783,13)
    upper_high=Fr(9888767,512)
    low_all=H3-cost_early_all-upper_high
    low_long=H3-cost_early_long-upper_high
    checks['HF11_early']=cost_early_all==13892 and cost_early_long==2138
    checks['HF11_low_all_fraction']=low_all==Fr(30776521,8704)
    checks['HF11_low_long_fraction']=low_long==Fr(133083337,8704)
    checks['HF11_matched_weak_count']=low_all-2751 > 784
    checks['HF11_matched_long_count']=low_long-6877 > 8412

    early_captured=cdiv(8000000,47)
    low_Q=39+38*44+36*comb(45,2)
    budget_2z=2*Z
    count_strict_high_c=budget_2z//300001
    count_weak_high_c=budget_2z/300000
    checks['CB10_early_captured']=early_captured==170213
    checks['CB10_low_Q_word_count']=low_Q==37351
    checks['CB10_high_C_budget']=count_strict_high_c < 536325 and budget_2z < 536325*300000
    mandatory=M_C8 - (early_captured+low_Q+536325)
    checks['CB10_compulsory_lower']=mandatory > 3269110 and Fr(4012999)-(early_captured+low_Q+536325)==Fr(3269110)
    checks['CB10_head_gamma']=((7*8000000)//12)-34-9-300000==4366623
    counts={ell:n_ell(ell) for ell in range(27,45)}
    checks['CB10_n27']=n_all(27)==440 and counts[27]==356
    checks['CB10_n_bound']=all(n<=356 for n in counts.values())
    checks['CB10_n_monotone']=all(counts[ell+1]<counts[ell] for ell in range(27,44))
    forbidden=(907337+224*9*356)*S
    checks['CB10_forbidden_matching_cap']=forbidden<3269110
    checks['CB10_n_per_label_uniform_cone']=all(
        counts[ell]==sum(max(0, (3*r+29-2*ell)//5-2)
                         for r in range(max(1,47-ell),48))
        for ell in range(27,45))
    summary={'python':sys.version.split()[0],
             'source':'ELM04/10 at Git blob 463144ca684b5d364c08abd7e58ac8cb1ed72dae',
             'hf11_fraction':as_fraction(hf11),
             'hf11_low_all':as_fraction(low_all),
             'hf11_low_long':as_fraction(low_long),
             'early_captured':early_captured,'low_Q_count':low_Q,
             'strict_C_sources_max':count_strict_high_c,
             'captured_deducted':as_fraction(mandatory),
             'n27_all':n_all(27),'n27_Qge3':counts[27],
             'forbidden_weight_cap':as_fraction(forbidden),
             'margin_3269110_minus_forbidden':as_fraction(3269110-forbidden),
             'checks':checks}
    print('SUMMARY '+json.dumps(summary,sort_keys=True))
    print('ELL,N_Q_GE3')
    for ell in counts: print(f'{ell},{counts[ell]}')
    print('END: '+('PASS' if all(checks.values()) else 'FAIL'))
    if not all(checks.values()): sys.exit(1)

if __name__ == '__main__': main()
