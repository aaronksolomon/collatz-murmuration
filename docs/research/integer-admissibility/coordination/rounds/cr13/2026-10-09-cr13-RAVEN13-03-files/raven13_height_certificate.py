"""RAVEN13/03: exact finite 60-step height-two language certificate.

Two independent enumerations of every lower-mechanical length-60 factor
for rational slopes spanning [73/125, 293/500], and integer transfer products.
No external dependencies or random samples.
"""
from fractions import Fraction
from math import gcd
import hashlib
import json

L = 60
LO, HI = Fraction(73, 125), Fraction(293, 500)

def slope_samples():
    cuts = {LO, HI}
    for d in range(1, L + 1):
        low = LO.numerator * d // LO.denominator
        high = HI.numerator * d // HI.denominator + 1
        for a in range(low, high + 1):
            q = Fraction(a, d)
            if LO <= q <= HI:
                cuts.add(q)
    cuts = sorted(cuts)
    return sorted(set(cuts) | {(a + b)/2 for a,b in zip(cuts, cuts[1:])})

def by_rotation(p):
    a,b = p.numerator,p.denominator
    assert gcd(a,b) == 1 and 0 < a < b
    word = ''.join(str((j+1)*a//b - j*a//b) for j in range(b))
    repeated = word * (2 + L//b)
    return {repeated[t:t+L] for t in range(b)}

def by_intercept(p):
    a,b = p.numerator,p.denominator
    cuts = sorted({Fraction(0),Fraction(1)}
                  | {Fraction((-i*a)%b,b) for i in range(1,L+1)})
    xs = set(cuts[:-1]) | {(l+r)/2 for l,r in zip(cuts,cuts[1:])}
    out = set()
    for x in xs:
        prev = x.numerator // x.denominator
        letters=[]
        for j in range(1,L+1):
            nex = (x.numerator*b + j*a*x.denominator)//(x.denominator*b)
            c = nex-prev
            assert c in (0,1)
            letters.append(str(c))
            prev = nex
        out.add(''.join(letters))
    return out

def transfer(word):
    # Rows index initial height, columns final height.
    out=[[1,0,0],[0,1,0],[0,0,1]]
    for c in word:
        for row in out:
            old=row.copy()
            if c=='1':
                row[1] += old[0]
                row[2] += old[1]
            else:
                row[0] += old[1]
                row[1] += old[2]
    return out

def main():
    all_words = set()
    per_slope = []
    samples=slope_samples()
    assert len(samples)==7, samples
    for p in samples:
        F=by_rotation(p)
        assert F==by_intercept(p), (p, sorted(F ^ by_intercept(p))[:3])
        all_words |= F
        per_slope.append((str(p),len(F)))
    assert len(all_words)==89, len(all_words)
    wrow = (None,None,None)
    wentry = (None,None,None)
    for word in sorted(all_words):
        mat=transfer(word)
        rs=min(sum(v) for v in mat)
        me=min(min(v) for v in mat)
        if wrow[0] is None or rs < wrow[0]:
            wrow=(rs,word,mat)
        if wentry[0] is None or me < wentry[0]:
            wentry=(me,word,mat)
    A, wA, matA = wrow
    mu, wmu, matmu = wentry
    assert A==234181462823043
    assert mu==25644026406001
    assert A>3**30
    checksum=hashlib.sha256('\n'.join(sorted(all_words)).encode('ascii')).hexdigest()
    print(json.dumps({
      'word_length':L,'slope_interval':[str(LO),str(HI)],
      'sample_factors':per_slope,'distinct_words':len(all_words),
      'checksum_sha256':checksum,'min_row_sum':A,'min_matrix_entry':mu,
      'three_to_30':3**30,'certificate_A_gt_3pow30':A>3**30,
      'row_witness':wA,'row_matrix':matA,
      'entry_witness':wmu,'entry_matrix':matmu},indent=2))
if __name__=='__main__':
    main()
