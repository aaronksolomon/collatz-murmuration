"""FIR04/14 independent exact arithmetic for high-Q same-subset selected near pairs."""
from fractions import Fraction
u=137528045312
F=Fraction(145893750,17)
B25=Fraction(3154352669,512)
B26=Fraction(311340855,256)

def check(label,B,loss,T):
    q=(u-1)//T
    L=F-B-loss-1-q
    pairs=L.numerator//(L.denominator*2)+1 if L>0 else 0
    print(f'{label}: T={T}, Q={q}, available_later_weight>{L.numerator}/{L.denominator} ≈{float(L):.6f}, disjoint_pairs> {L/2}, min_count={pairs}')
    assert L>0,(label,L)
    return pairs

p1=check('ell25 highQ head-inner',B25,180,100000)
p2=check('ell25 highQ+Gamma20',B25,1920000+91,300000)
p3=check('ell26..44 highQ+Gamma20',B26,1920000+91,30000)
p4=check('ell26..44 highQ head-inner',B26,180,20000)
print('PASS all four high-Q original same-subset near-pair lower certificates')
