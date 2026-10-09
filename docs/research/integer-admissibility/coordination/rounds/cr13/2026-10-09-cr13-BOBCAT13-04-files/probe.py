#!/usr/bin/env python3
"""BOBCAT13/04 bounded exact audit; writes full spectral certificates."""
from decimal import Decimal, localcontext
from pathlib import Path
from math import gcd
import json

ROWS = [(24,41),(179,306),(55,94),(41,70),(58,99),(17,29),(44,75),
        (27,46),(37,63),(47,80),(57,97),(10,17),(53,90),(43,73),
        (33,56),(56,95),(23,39),(59,100),(36,61),(49,83),(13,22)]
U = ((1,1,0),(0,1,1),(0,0,1))
V = ((1,0,0),(1,1,0),(0,1,1))
I = ((1,0,0),(0,1,0),(0,0,1))

# Row-major matrix multiplication: output[i][j].
def multiply(a,b):
    return tuple(tuple(sum(a[i][h]*b[h][j] for h in range(3))
                       for j in range(3)) for i in range(3))

def mv(a,v):
    return tuple(sum(a[i][j]*v[j] for j in range(3)) for i in range(3))

def test(k,u):
    assert 3<=u<=1500 and gcd(k,u)==1 and 2*k>u and 5*k<3*u
    p=I
    for t in range(u):
        c=((t+1)*k)//u-(t*k)//u
        p=multiply(p,U if c else V)
    v=mv(p,(1,1,1))
    for i in range(4):
        v2=mv(p,v)
        delta=tuple(v2[j]**2-3**u*v[j]**2 for j in range(3))
        if all(x>0 for x in delta) or all(x<0 for x in delta):
            return {'k':k,'u':u,
                    'sign':'greater' if all(x>0 for x in delta) else 'less',
                    'iterations':i+1,
                    'matrix':[[str(x) for x in r] for r in p],
                    'certificate_vector':[str(x) for x in v],
                    'delta_signs':[(x>0)-(x<0) for x in delta],
                    'rooted_paths':str(p[0][0])}
        v=v2
    return {'k':k,'u':u,'sign':'undecided'}

def main():
    with localcontext() as ctx:
        ctx.prec=90
        beta=Decimal(3).ln()/Decimal(2).ln()-1
        assert all(Decimal(k)/Decimal(u)>beta for k,u in ROWS)
    result=[test(k,u) for k,u in ROWS]
    data={'scope':'21 exact coprime mechanical products, max denominator 1500',
          'question':'rho(P) compared with 3^(u/2), sufficient integer certificates',
          'result':result}
    (Path(__file__).parent/'summary.json').write_text(json.dumps(data,indent=2)+'\n')
    for r in result:
        print(f"{r['k']}/{r['u']} : {r['sign']} after {r.get('iterations','-')} iterations")
    assert len(result)<=30

if __name__=='__main__':
    main()
