"""Independent exact arithmetic review of BISON14-C1; one fixed case only."""
from fractions import Fraction
from functools import reduce
from math import gcd, prod
import json
import platform

X = [175,263,395,593,445,167,251,377,283,221,83,125,47,71,107,161,121]
E = [1,1,1,2,3,1,1,2,1,3,1,3,1,1,1,2,2]

def rho(word):
    prefix = 0
    out = 0
    for j, exponent in enumerate(word):
        out += (1 << prefix) * 3 ** (len(word) - 1 - j)
        prefix += exponent
    return out

def rotate(seq, amount):
    return seq[amount:] + seq[:amount]

def valuation2(value):
    return (value & -value).bit_length() - 1

def block_data(start, word):
    power = 1 << sum(word)
    multiplier = 3 ** len(word)
    numerator = rho(word)
    endpoint = Fraction(multiplier * start + numerator, power)
    assert endpoint.denominator == 1 and endpoint.numerator % 2 == 1
    return dict(length=len(word), exponent_sum=sum(word), P=power, A=multiplier,
                B=numerator, start=start, endpoint=int(endpoint))

def past_pin(word, phase, depth):
    past = [word[(phase-depth+j) % len(word)] for j in range(depth)]
    modulus = 3 ** depth
    return rho(past) * pow(1 << sum(past), -1, modulus) % modulus

u, n = len(X), sum(E)
D = (1 << n) - 3 ** u
assert all(x > 0 and x % 2 == 1 and x % 3 for x in X)
out = [(3*x+1) // (1 << e) for x,e in zip(X,E)]
assert [valuation2(3*x+1) for x in X] == E
broken = [t for t in range(u) if out[t] != X[(t+1) % u]]
assert broken == [8,16]
assert prod(3*x+1 for x in X) == (1 << n) * prod(X)

shift = 12
xc, ec = rotate(X,shift), rotate(E,shift)
actual = [(3*x+1) // (1 << e) for x,e in zip(xc,ec)]
m = [t*n // u for t in range(u+1)]
prefix = [sum(ec[:t]) for t in range(u+1)]
L = [a-b for a,b in zip(m,prefix)]
assert L == [0,0,1,1,1,0,1,2,2,2,0,1,2,1,2,0,1,0]
mechanical = [m[t+1]-m[t] for t in range(u)]
mechanical_rho = rho(mechanical)
caps = [Fraction((1 << (h+1))*mechanical_rho,D) for h in L[:-1]]
margins = [cap.numerator * (D // cap.denominator) - D*x
           for cap,x in zip(caps,xc)]
# Equivalent unsimplified integer margins, independent of Fraction normalization.
raw_margins = [(1 << (L[t]+1))*mechanical_rho - D*xc[t] for t in range(u)]
assert margins == raw_margins and min(margins) > 0
assert mechanical_rho == 548440271
assert min(raw_margins) == 208306667

reference_num = [rho(rotate(ec,t)) for t in range(u)]
displacement_num = [D*x-r for x,r in zip(xc,reference_num)]
assert sum(v>0 for v in displacement_num) == 9
assert sum(v<0 for v in displacement_num) == 8

b1 = block_data(X[0], E[:9])
b2 = block_data(X[9], E[9:])
d1 = b2["P"]*b1["start"] - b2["A"]*b1["endpoint"]
d2 = b1["P"]*b2["start"] - b1["A"]*b2["endpoint"]
assert (d1,d2) == (78775,19279)
assert d1*d2 == b1["B"]*b2["B"]
congruences = [(b1["P"]*d1+b2["A"]*b1["B"]) % D,
               (b2["P"]*d2+b1["A"]*b2["B"]) % D]
assert congruences == [0,0]
transfer = Fraction(b1["endpoint"], b2["start"])
assert transfer == Fraction(b1["start"], b2["endpoint"])
assert b1["B"] % transfer.numerator == 0
assert b2["B"] % transfer.denominator == 0

depths = []
for t in range(u):
    required = 1
    while 3 ** required < caps[t]:
        required += 1
    assert required < u
    passing = [h for h in range(1,u) if xc[t] % (3**h) == past_pin(ec,t,h)]
    assert passing == list(range(1,max(passing)+1))
    pin = past_pin(ec,t,required)
    depths.append(dict(phase=t,state=xc[t],required_depth=required,
                       largest_passing_depth=max(passing),pin=pin,
                       matches_assigned_state=(pin == xc[t]),
                       pin_positive_odd_under_cap=(0<pin<caps[t] and pin%2==1)))

root_defect = D*xc[0]-reference_num[0]
assert root_defect == -61502976
moment_defect = sum(actual)-sum(xc)
assert moment_defect == 120
eta_below_reciprocal_u = (1 << (n*u-1)) < 3 ** (u*u)
assert eta_below_reciprocal_u
word_primitive = all(rotate(ec,t)!=ec for t in range(1,u))
assert word_primitive
report = dict(
    source_blob="369f9f5f10d2cdee7209b6b6d0c685d2581aa940",
    python=platform.python_version(), cases=1, u=u,n=n,D=D,
    canonical_rotation=shift, canonical_states=xc, canonical_exponents=ec,
    ordinary_heights=L, primitive_exponent_word=word_primitive,
    gap_gcd=reduce(gcd,(e-1 for e in ec)), quotient_gcd=gcd(u,n-u),
    distinct_states=(len(set(X))==u), all_outgoing_valuations_correct=True,
    broken_edges_unrotated=broken,
    broken_edges_canonical=[t for t in range(u) if actual[t]!=xc[(t+1)%u]],
    true_indexed_edges=u-len(broken), product_balanced=True,
    mechanical_rho=mechanical_rho, minimum_cap_numerator_margin=min(raw_margins),
    all_phase_caps=True, tighter_root_cap=(D*xc[0]<mechanical_rho),
    canonical_root_is_unique_minimum=(xc[0]==min(xc) and xc.count(min(xc))==1),
    minimum_state=min(xc), large_basin_pass=all(x>2**71 for x in xc),
    large_period_pass=(u>=512), canonical_rho=reference_num[0],
    root_endpoint_defect_Dx_minus_rho=root_defect,
    positive_displacements=sum(v>0 for v in displacement_num),
    negative_displacements=sum(v<0 for v in displacement_num),
    first_moment_defect=moment_defect,
    eta_less_than_one_over_u=eta_below_reciprocal_u,
    eta_test_exact="2^(n*u-1) < 3^(u*u)",
    block_data=[b1,b2], reduced_divisors=[d1,d2],
    determinant_congruences=congruences,
    reduced_seam_transfer=[transfer.numerator,transfer.denominator],
    pin_checks=depths,
    full_precision_pins_match_all=all(row["matches_assigned_state"] for row in depths),
    full_precision_occupancy_pass_all=all(row["pin_positive_odd_under_cap"] for row in depths),
    first_mismatching_phase=next(row["phase"] for row in depths if not row["matches_assigned_state"]),
    scope="One fixed finite vector only; no search, generic exclusion or hard-family transport."
)
print(json.dumps(report,indent=2))
