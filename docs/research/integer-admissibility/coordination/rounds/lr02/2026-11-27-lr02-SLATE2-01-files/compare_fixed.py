"""Summarize one preregistered fixed-window comparison; no candidate search."""
import json
import math
from fractions import Fraction as F
from pathlib import Path

p = Path(__file__).resolve().parent
h = json.loads((p/"joined-histories.json").read_text())[2]
z = h["fixed_windows"][0]
r = [json.loads(x) for x in (p/"fixed-windows.jsonl").read_text().splitlines()][3]["least"]
w = r["word"][:r["minimum_observed_at"]][::-1]
blocks = [w[j:j+16] for j in range(0,len(w),16)]
e = z["sparse_envelope"]
q = F(z["q"])
m = int(z["first_minimum"])
Y = int(z["Y"])
d = z["depth"]
xlo = q*(m-F(e["b_hi"]))
xhi = q*(m-F(e["b_lo"]))
zlo = xlo-3**d*Y
zhi = xhi-3**d*Y
v = {
    "fixed_history":h["label"],"shift":36,"own_row":[62,32],"base_row":[62,39],
    "first_minimum":47,"minimum_at":62,"endpoint":47,"depth":7,
    "reverse_blocks":[{"length":len(b),"odds":b.count("1"),"evens":b.count("0")} for b in blocks],
    "raw_binary_orders":str(math.prod(math.comb(len(b),b.count("1")) for b in blocks)),
    "X_interval":[str(xlo),str(xhi)],"Z_interval":[str(zlo),str(zhi)],
    "positive_crossing_requires":"0 < Z < 729",
    "debt_interval":[e["b_lo"],e["b_hi"]],"debt_strip":z["positive_crossing_strip"],
    "prior_debt_upper":e["prior_b_hi"],
    "prior_passes_strip":F(e["prior_b_hi"])>F(z["positive_crossing_strip"][0]),
    "envelope_rejects_strip":F(e["b_hi"])<=F(z["positive_crossing_strip"][0]),
    "observed_X":r["start"],"observed_Z":z["Z"],
    "qualifier":"Raw binary-order count is not a count of native or attained completions.",
}
with (p/"crossing-comparison.json").open("x") as f:
    json.dump(v,f,indent=2)
    f.write("\n")
print(json.dumps(v,indent=2))
