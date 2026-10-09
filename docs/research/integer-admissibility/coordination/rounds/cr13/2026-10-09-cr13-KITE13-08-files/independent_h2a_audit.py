"""KITE13/08 independent exact-factor audit of RAVEN13-H2A.
Recorded before execution in adjacent run.md. Standard-library only.
This uses direct start-state DP rather than RAVEN's matrix multiplier.
"""
from fractions import Fraction
from hashlib import sha256
import json, sys
L=60
LOW,HIGH=Fraction(73,125),Fraction(293,500)

def cut_slopes():
    found={LOW,HIGH}
    for d in range(1,L+1):
        lo=d*LOW.numerator//LOW.denominator
        hi=d*HIGH.numerator//HIGH.denominator+2
        for a in range(lo,hi):
            f=Fraction(a,d)
            if LOW<=f<=HIGH: found.add(f)
    return sorted(found)

def factors(p):
    breaks=sorted({Fraction((-t*p.numerator)%p.denominator,p.denominator)
                   for t in range(L+1)})
    xs=breaks+[(a+b)/2 for a,b in zip(breaks,breaks[1:])]
    xs.append((breaks[-1]+1)/2)
    words=set()
    for x in xs:
        last=x.numerator//x.denominator
        w=[]
        for t in range(1,L+1):
            nxt=x+t*p
            value=nxt.numerator//nxt.denominator
            assert value-last in (0,1)
            w.append(str(value-last))
            last=value
        words.add(''.join(w))
    return words

def count_paths(word):
    rows=[]
    for initial in range(3):
        state=[int(initial==i) for i in range(3)]
        for symbol in word:
            new=state.copy()
            if symbol=='1':
                for h in (0,1): new[h+1]+=state[h]
            else:
                for h in (1,2): new[h-1]+=state[h]
            state=new
        rows.append(state)
    return rows

def main():
    cuts=cut_slopes()
    samples=sorted(set(cuts+[(a+b)/2 for a,b in zip(cuts,cuts[1:])]))
    assert len(samples)<=200
    union=set()
    per_sample={}
    for p in samples:
        fs=factors(p)
        union.update(fs)
        per_sample[str(p)]=len(fs)
    assert len(union)<=130
    row_min=(10**100,None,None)
    cell_min=(10**100,None,None)
    for word in sorted(union):
        matrix=count_paths(word)
        row=min(sum(row) for row in matrix)
        entry=min(min(row) for row in matrix)
        if row<row_min[0]:row_min=(row,word,matrix)
        if entry<cell_min[0]:cell_min=(entry,word,matrix)
    print(json.dumps(dict(python=sys.version.split()[0],
        cuts=list(map(str,cuts)),factors_by_sample=per_sample,
        distinct_factors=len(union),checksum_sha256=
        sha256('\n'.join(sorted(union)).encode('ascii')).hexdigest(),
        min_row_sum=row_min[0],min_entry=cell_min[0],
        greater_than_3_to_30=row_min[0]>3**30,
        row_witness_word=row_min[1],row_witness_matrix=row_min[2],
        entry_witness_word=cell_min[1],entry_witness_matrix=cell_min[2]
        ),indent=2))
if __name__=="__main__":main()
