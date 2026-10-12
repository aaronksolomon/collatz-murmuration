"""FIR04 independent exact arithmetic for CHNEAR and head-surplus near pairs.
Preregistered in FR04 FIR04/10-files/run.md. Python 3 stdlib only.
"""
from fractions import Fraction

U=137_528_045_312
F=Fraction(145_893_750,17)
E=Fraction(39_975_191,1088)

def case(label,T, source_bound,claimed=None):
    Q=(U-1)//T
    L=source_bound-1-Q
    required=int(L/2) + 1 if L>0 else 0 # exact positive L if >0; use integer rational truncation
    if L>0:
        required=(L.numerator//(2*L.denominator))+1
    print(f'{label}: T={T} floor={(U-1)//T}, later_weight>{L.numerator}/{L.denominator} (approx {float(L):.6f}), endpoint_disjoint_pairs> {L.numerator}/{2*L.denominator} => at least {required}')
    if claimed is not None:
        assert required==claimed,(label,required,claimed)
    return L, required

# CHNEAR itself
case('CN7 all-length ELM union',4_000_000,E-180,1090)
case('CN9 captured H9 ell26+',300_000,Fraction(5_615_742_899,8704),93383)
case('CN9 captured H8 ell27+',60_000,Fraction(8_732_286_107,2176),860433)
case('CN9 captured H7 ell32+',100_000,Fraction(31_515_795,17),239295)
case('CN10 all-length head-interior',20_000,F-180,852702)
# New common-head HG20 controlled sets: one early s<1920000, one clock prefix P_s<=30 (<91)
G20=F-1_920_000-91
assert G20>0
case('FIR NS20 gamma>=20, T=21000',21_000,G20)
case('FIR NS20 gamma>=20, T=25000',25_000,G20)
# Check 20 threshold from cited HG bounds: 95 * sum (8/5)^j j 0..19 < 1920000 - 87
assert 95*sum((Fraction(8,5)**j for j in range(20)),Fraction(0)) < 1_920_000-87
print('PASS: 5 CHNEAR and 2 new HG20 near-pair exact arithmetic cases; cutoff check PASS')
