#!/usr/bin/env python3
"""FR04 OAK04/09: exact deterministic 56-cut source-oriented residue-width audit."""
from math import gcd
import json
import platform

U=137528045312
Z=80448749305
JS=range(-1,55)  # -1,0,...,54 inclusive =56 indices
assert gcd(U,Z)==1, "FR04 coprimality failure"
cuts=sorted((((j*Z)%U,j) for j in JS))
assert len(cuts)==56 and len({x for x,_ in cuts})==56, "source-cell cuts collide"
widths=[]
for k,(start,j) in enumerate(cuts):
    end=cuts[(k+1)%len(cuts)][0]
    d=(end-start)%U
    assert d>0
    widths.append({"start":start,"end":end,"start_j":j,"end_j":cuts[(k+1)%56][1],"width":d})
assert len(widths)==56 and sum(c["width"] for c in widths)==U
ma=max(d["width"] for d in widths)
mi=min(d["width"] for d in widths)
assert ma*10<U, "max width is not below u/10"
print(json.dumps({
    "python":platform.python_version(),"u":U,"z":Z,"count":56,"sum":sum(d["width"] for d in widths),
    "min_width":mi,"max_width":ma,"max_over_u_reduced":__import__("fractions").Fraction(ma,U).__str__(),
    "max_lt_u_over_10": ma*10<U,
    "max_cells":[d for d in widths if d["width"]==ma],
    "min_cells":[d for d in widths if d["width"]==mi],
    "all_widths_ordered":[d["width"] for d in widths],
    "all_cuts_ordered":[d["start"] for d in widths]
},indent=2))
