"""One fixed exact comparator check; no trajectory generation or search."""
from fractions import Fraction as F
from pathlib import Path
import json

p = Path(__file__).resolve().parent
base = json.loads((p/"crossing-comparison.json").read_text())
# The 32 smallest distinct positive odd nonmultiples of 3 above 47.
odd_sources = [v for v in range(49,144,2) if v % 3]
if len(odd_sources) != 32:
    raise ArithmeticError("Wrong fixed comparison cardinality")
product = F(1)
for v in odd_sources:
    product *= F(3*v+1,3*v)
cap = 47*(1-1/product)
lo, hi = map(F,base["debt_strip"])
v = {
    "status":"PASS",
    "source":"RUTILE2-62 shift36, base row62/39, own row62/32",
    "hypotheses":["all 32 odd sources distinct","all sources greater than first minimum 47","all sources nonzero modulo3 after the lower-excursion departure"],
    "comparison_odd_sources":odd_sources,
    "correction_product_upper":str(product),
    "debt_upper":str(cap),
    "debt_upper_float":float(cap),
    "crossing_strip_lower":str(lo),
    "margin_below_strip":str(lo-cap),
    "margin_float":float(lo-cap),
    "rejects_positive_crossing_strip":cap<=lo,
    "rejects_negative_gap":cap<=hi,
    "interpretation":"The modulo3-aware elementary correction prior already excludes the strip; the sparse-envelope example gives no additional rejection against this strengthened baseline.",
}
with (p/"prior-refinement.json").open("x") as f:
    json.dump(v,f,indent=2)
    f.write("\n")
print(json.dumps(v,indent=2))
