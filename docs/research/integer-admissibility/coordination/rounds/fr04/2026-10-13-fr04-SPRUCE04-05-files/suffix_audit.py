#!/usr/bin/env python3
"""SPRUCE04/05 R2 preregistered complete-word suffix inventory and proper-pair counts.
Exact finite arithmetic over original captured cone parameters only. No path search.
"""
from fractions import Fraction as F
from math import comb
import json

u,z=137528045312,80448749305
S=F(1023,512)
T=20000000
q=(u-1)//T
lost=56*S*(1+q)
rows=[]
for ell in range(27,45):
    pairs=[]
    for r in range(max(1,47-ell),48):
        m=(3*r+29-2*ell)//5
        pairs.extend((r,Q) for Q in range(3,m+1))
    assert len(pairs)<=356
    counts={k:sum(comb(k+Q-1,Q) for r,Q in pairs) for k in range(1,7)}
    for k in range(1,7):
        assert counts[k] <= len(pairs)*comb(k+22,k-1)
    def forced(M,k):
        rem=F(M-counts[k])-lost
        return (rem.numerator//(1120*rem.denominator)+1) if rem>0 else 0
    rows.append({"ell":ell,"earlier_rq_labels":len(pairs),
                 "suffix_only_word_caps":counts,
                 "H8_CB10_forced_proper_pairs":{k:forced(3269110,k) for k in range(1,7)},
                 "H7_S47_forced_proper_pairs":{k:forced(1753171,k) for k in range(1,7)} if ell>=32 else None,
                 "H8_CB10_early_weight_lower":{k:3269110-counts[k] for k in range(1,7)}})
assert len(rows)==18 and q==6876
assert all(x["suffix_only_word_caps"][4] <=925600 for x in rows)
assert all(x["H8_CB10_forced_proper_pairs"][4]>0 for x in rows)
assert all(x["H7_S47_forced_proper_pairs"][4]>0 for x in rows if x["ell"]>=32)
summary={"status":"PASS","scope":"finite source word inventories and conditional cell-pair constants; original/capture theorems imported",
         "T":T,"qT":q,"cell_first_long_gap_weight_upper":str(lost),
         "max_suffix_caps":{k:max(x['suffix_only_word_caps'][k] for x in rows) for k in range(1,7)},
         "argmax_suffix":{k:[x['ell'] for x in rows if x['suffix_only_word_caps'][k]==max(r['suffix_only_word_caps'][k] for r in rows)] for k in range(1,7)},
         "minimum_H8_proper_pairs":{k:min(x['H8_CB10_forced_proper_pairs'][k] for x in rows) for k in range(1,7)},
         "minimum_H7_32plus_proper_pairs":{k:min(x['H7_S47_forced_proper_pairs'][k] for x in rows if x['ell']>=32) for k in range(1,7)},
         "rows":rows}
print(json.dumps(summary,indent=2))
