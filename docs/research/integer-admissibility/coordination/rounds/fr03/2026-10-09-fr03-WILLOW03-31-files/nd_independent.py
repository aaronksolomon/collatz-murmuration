"""WILLOW03/31 noncoauthor exact arithmetic challenge of MAPLE03 ND1.
The bounded run was preregistered in FR03 WILLOW03/31-files/run.md.
"""
from fractions import Fraction
import json

A=3**94
EXPECTED={
    47:[0,1,3,3,7,16,33,64,128,257],
    48:[2,3,4,9,18,35,65,129,258,511],
    49:[2,3,5,9,16,32,64,128,257,512],
    50:[2,4,6,10,17,33,64,127,256,512],
    51:[4,8,12,20,36,67,129,258,513,1028],
}
EXPECTED_WEIGHT={47:Fraction(2345,512),48:Fraction(6079,512),
 49:Fraction(3041,256),50:Fraction(1643,128),51:Fraction(6627,256)}

def ceildiv(a:int,b:int)->int:
    return -(-a//b)

def floor_sum(n:int,m:int,a:int,b:int)->int:
    """Iterative Euclidean floor sum, no external library or source code."""
    assert n>=0 and m>0 and a>=0 and b>=0
    ans=0
    while True:
        q,a=divmod(a,m)
        ans+=q*n*(n-1)//2
        q,b=divmod(b,m)
        ans+=q*n
        y=a*n+b
        if y<m:
            return ans
        n,b=divmod(y,m)
        m,a=a,m

def count(N:int,m:int,c:int,b:int)->int:
    return floor_sum(N,m,A,b+c)-floor_sum(N,m,A,b)

def check_local_controls():
    checks=0
    for m in [2,4,5,7,9,16,31,64,127,256]:
        for n in [1,2,5,10]:
            for k in [1,3]:
                c=min(k,m)
                a=k*3+1
                b=(k*2+7)%m
                left=floor_sum(n,m,a,b+c)-floor_sum(n,m,a,b)
                right=sum((a*j+b)%m>=m-c for j in range(n))
                assert left==right, (m,n,k,left,right)
                checks+=1
    return checks

def main():
    small_checks=check_local_controls()
    data=[]
    for ell in range(47,52):
        r=94-ell
        r0=ceildiv(2*ell-9,3)
        M=2**(149-r)
        K=2**r0
        mod=M*K//2
        c=M//2
        b=(A-1)//2
        vals=[]
        for h in range(10):
            N=2**(h+75-r)
            vals.append(count(N,mod,c,b))
        assert vals==EXPECTED[ell],(ell,vals,EXPECTED[ell])
        weight=sum((Fraction(v,2**h) for h,v in enumerate(vals)),Fraction())
        assert weight==EXPECTED_WEIGHT[ell],(ell,str(weight),str(EXPECTED_WEIGHT[ell]))
        assert weight<26
        data.append(dict(ell=ell,r=r,r0=r0,counts=vals,weighted=str(weight),
                         exact_weight_below_26=True))
    print(json.dumps(dict(small_direct_modular_controls=small_checks,rows=data,
          domain='true source and image implication only; actual existence not asserted',
          note='semantic review of matching and original selected population is separate'),indent=2))

if __name__=='__main__':main()
