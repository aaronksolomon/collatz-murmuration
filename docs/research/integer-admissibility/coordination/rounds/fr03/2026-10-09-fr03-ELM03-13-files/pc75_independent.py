"""ELM03 independent exact-arithmetic audit of SPRUCE03 PC75/22."""
from fractions import Fraction
from math import comb
U=137528045312
Z=80448749305
TARGET=Fraction(583575000,68)

def N(L,q):
    if q<0: return 0
    assert L>0
    total=0
    for j in range((L-q+1)//2,(L+1)//2+1):
        a=min(q,L-2*j+1)
        if j>=1 and a>=0: total+=comb(a+j-1,j-1)
    return total

def beta_upper(tau):
    v=Fraction(tau,U)
    if v<=Fraction(1,2):return 1-Fraction(4,7)*v
    return Fraction(13,14)-Fraction(3,7)*v

def qcaps(r,ell,h):
    R=r+ell
    k=(R*Z)//U
    t=(R*Z)%U
    cone=(3*r+29-2*ell)//5
    return min(cone,h+k-ell),min(cone,h+k+1-ell),U-t

def B(ell,split=True):
    total=Fraction(0)
    for r in range(1,48):
        for h in range(10):
            H=h+75
            low,hi,tau=qcaps(r,ell,h)
            if hi<0:continue
            ni=N(H-r,hi)
            if split:
                nl=N(H-r,low)
                b=beta_upper(tau)
                count=b*ni+(1-b)*nl
            else:count=ni
            total+=count/Fraction(2**h)
    return total

expected={
44:Fraction(634391158453785979889,61612564299776),
45:Fraction(125292584731082421473,15403141074944),
46:Fraction(49363946710860102891,7701570537472),
47:Fraction(308713505614028614579,61612564299776)}
print('target=',TARGET)
for ell in (44,45,46,47):
    x=B(ell)
    v=B(ell,False)
    print('ell',ell,'B=',x,'expected=',expected[ell],
          'matches=',x==expected[ell], 'V=',v,'B+1<target=',x+1<TARGET,
          'slack=',TARGET-(x+1))
assert all(B(k)==expected[k] for k in expected)
assert B(45)+1<TARGET
assert B(46)+1<TARGET
assert B(47,False)+1<TARGET
assert B(44)+1>TARGET
print('V47=',B(47,False),'expected=',Fraction(1419368893,256),
      'matches=',B(47,False)==Fraction(1419368893,256))
assert B(47,False)==Fraction(1419368893,256)
print('PASS: exact rational aggregates match author formula for ell44..47')
