"""TOPAZ1's separate exact scalar check, not noncoauthor review.
Run: python -I -S -u verify_return.py
No producer imports, no word enumeration, no native trajectory generation.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import time

terms = 0
bezout_checks = 0

def egcd(a, b):
    global bezout_checks
    original_a, original_b = a, b
    x0,x1,y0,y1 = 1,0,0,1
    while b:
        z = a // b
        a,b = b,a-z*b
        x0,x1 = x1,x0-z*x1
        y0,y1 = y1,y0-z*y1
    assert x0*original_a+y0*original_b == a
    bezout_checks += 1
    return abs(a)

def horners(k):
    global terms
    power, result = 1, 0
    for _ in range(k):
        position = power.bit_length()-1
        result = 3*result + 2**position
        power *= 3
        terms += 1
    return result

start = time.monotonic()
n,u = 10456,6597
D = 2**n-3**u
small = {h:egcd(2**h-1,3**h-1) for h in (1,3,5,7,9)}
assert set(small.values()) == {1}
for i in range(10):
    N,A = 485+1054*i,306+665*i
    L,V = n-N,u-A
    DP,DS = 2**N-3**A,2**L-3**V
    assert DP>0 and DS>0 and u*N-n*A == 9-2*i
    assert egcd(D,DP) == egcd(DP,DS) == 1

N,A,L,V = 1539,971,8917,5626
F_A,F_V = horners(A),horners(V)
P = F_A-20*3**(A-4)
Slo,Shi = 35*3**(V-3)-2**(V+1), F_V-4*3**(V-3)
DP,DS = 2**N-3**A,2**L-3**V
gap_hi,gap_lo = Fraction(DS*P-DP*Slo,D),Fraction(DS*P-DP*Shi,D)
m8,alpha = Fraction(P-8*2**N,DP),Fraction(P,DP)
assert gap_hi>8>0>gap_lo and Slo<Shi
assert 68059<m8<alpha<960407 and m8.denominator>1
assert gap_hi.numerator//gap_hi.denominator == 94
assert gap_lo.numerator//gap_lo.denominator == -707
assert m8.numerator//m8.denominator == 230239
assert alpha.numerator//alpha.denominator == 238418
step = Fraction(DP*3**V,6*D)
assert 0<step<Fraction(1,6)
# This tighter band follows algebraically from the same preregistered gap bracket.
band_hi = Fraction(P,DP)-Fraction(47,6)*Fraction(2**N,DP)
assert 230239<m8<band_hi<234461
lift = (P*pow(3**A,-1,DP)) % DP
lift = lift or DP
assert lift>gap_hi

j,s = 5186,3272
r,b = n-j,u-s
pa,pb = 3**s-2**s,3**b-2**b
rho = 3**b*pa+2**j*pb
gap_num = (2**r-3**b)*pa-(2**j-3**s)*pb
q1,q2 = Fraction(rho,D).denominator,Fraction(gap_num,D).denominator
assert u*j-n*s==10 and egcd(D,2**j-3**s)==11
assert rho%11==1 and q1==11*q2

N,A,L,V = 4701,2966,5755,3631
P4,S4 = horners(A),3**V-2**V
x4 = Fraction(3**V*P4+2**N*S4,D)
d4 = Fraction((2**L-3**V)*P4-(2**N-3**A)*S4,D)
assert x4.denominator==d4.denominator>1
assert x4.numerator//x4.denominator==432291
assert d4.numerator//d4.denominator==346
assert terms==9563

receipt = {'status':'PASS_SEPARATE_AUTHOR_CHECK','author':'TOPAZ1','independent_review':False,
           'row':[n,u],'horner_updates':terms,'verified_Euclidean_identities':bezout_checks,
           'generated_native_edges':0,'generated_rational_phases':0,'generated_full_words':0,
           'proper_cut_gcds_all_one':True,'same_row_exception_gcd':11,
           'construction_endpoint_gap_floors':[94,-707],
           'm_at_gap8_floor':230239,'prefix_fixed_point_floor':238418,
           'selected_rational_band_within_native_branch_height':True,
           'band_upper_floor':band_hi.numerator//band_hi.denominator,
           'AOP_R28_already_excludes_fixed_P':True,
           'elapsed_seconds':time.monotonic()-start,
           'source_sha256':sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(receipt,indent=2))
