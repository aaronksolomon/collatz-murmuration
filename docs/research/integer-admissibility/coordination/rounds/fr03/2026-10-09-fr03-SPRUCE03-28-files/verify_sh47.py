#!/usr/bin/env python3
"""SPRUCE03/28: independent direct-sum / weak-composition audit of OAK-SH47."""
from math import comb
from fractions import Fraction
import json

H, R, ELL, B = 85, 47, 47, 8
MOD = 1 << H
LOW = (1 << 71) - (1 << 31)
LIFT2 = 1 << 45
UPPER = [(1 << (76+h)) + (1 << (36+h)) for h in range(10)]
NUM_EXPECTED = comb(22, 8)
MAX_CODES = 319770
POW3 = [pow(3, i) for i in range(16)]
RHO47 = pow(3, R) - (1 << R)
INV = pow(pow(3, R+15, MOD), -1, MOD)
assert (pow(3, R+15, MOD) * INV) % MOD == 1
F = Fraction(145893750, 17)
BNC = Fraction(
  98364933254824358543730625386330794967033101785906813,
  11417981541647679048466287755595961091061972992,
)
F8 = Fraction(pow(3, 94), 1<<149)
assert Fraction(1,2) < F8 < 1

hist = [0]*10
count = [0]
second_lift = [0]
rejected = [0]
sample_h0 = [None]
first_reject = [None]
sumd_hist = [0]*9

def check_code(d):
    s = sum(d)
    assert 0 <= s <= 8 and len(d) == 14
    # First 14 positive letters are exact and do not cross H.
    p=47
    rho = POW3[15]*RHO47
    for i in range(15):
        assert p < H
        rho += POW3[14-i]*(1 << p)
        if i<14:
            p += 2+d[i]
    assert p == 75+s < H
    assert p+2+(8-s)==H
    a = (-INV * rho) % MOD
    assert a & 1
    count[0]+=1
    assert count[0] <= MAX_CODES
    sumd_hist[s]+=1
    if a>=LOW:
        h = next((i for i in range(10) if a<UPPER[i]), None)
        assert h is not None
        hist[h]+=1
        if h==0 and sample_h0[0] is None:
            sample_h0[0] = {"d":d[:], "a":a, "rho":rho}
    elif a<LIFT2:
        second_lift[0]+=1
    else:
        rejected[0]+=1
        if first_reject[0] is None:
            first_reject[0] = {"d":d[:],"a":a}

d=[0]*14
def visit(i, remaining):
    if i==14:
        check_code(d)
        return
    for v in range(remaining+1):
        d[i]=v
        visit(i+1, remaining-v)
    d[i]=0

visit(0,B)
assert count[0]==NUM_EXPECTED
assert sum(hist)+second_lift[0]+rejected[0]==count[0]
assert sumd_hist == [comb(13+s,13) for s in range(9)]
h0=hist[0]
new=BNC - (NUM_EXPECTED-h0)*(F8-Fraction(1,2))
result={
  "source": "SPRUCE03 independent OAK03/12 r=47 ell=47 q0=8 audit",
  "domain": {"H":H,"r":R,"ell":ELL,"q0":B},
  "code_count":count[0], "expected":NUM_EXPECTED,
  "prefix_excess_hist":sumd_hist,
  "height_lower_bound_hist":hist,
  "height_zero_eligible":h0,
  "second_lift_possible":second_lift[0],
  "physically_below_source_min":rejected[0],
  "first_h0_example":sample_h0[0],
  "first_rejected_example":first_reject[0],
  "NC85_B47":[BNC.numerator,BNC.denominator],
  "f8":[F8.numerator,F8.denominator],
  "OAK_SH47_replaced_cap":[new.numerator,new.denominator],
  "mandatory_mass":[F.numerator,F.denominator],
  "NC85_surplus":[(BNC-F).numerator,(BNC-F).denominator],
  "replacement_slack":[(F-new).numerator,(F-new).denominator],
  "strict_exclusion_if_semantics_audited":new<F
}
print(json.dumps(result,indent=2,sort_keys=True))
