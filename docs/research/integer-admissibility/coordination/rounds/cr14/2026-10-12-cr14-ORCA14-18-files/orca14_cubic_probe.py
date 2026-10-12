#!/usr/bin/env python3
"""ORCA14/18 exact single-word plane-cubic calibration (pre-registered)."""
from hashlib import sha256
from pathlib import Path
from math import prod
import sympy as sp

x, z = sp.symbols('x z')
c = (sp.Rational(3,2), sp.Rational(3,4), sp.Rational(3,4))
beta = (sp.Rational(1,2), sp.Rational(1,4), sp.Rational(1,4))
a = tuple(ci - 1 for ci in c)
m = -a[0]/a[1]
h = -(a[2]*z + sum(beta))/a[1]
y = m*x + h
L = c[2]*z + beta[2]
F = sp.expand((c[0]*x + beta[0])*(c[1]*y+beta[1])*L - x*y*z)
poly_x = sp.Poly(F, x)
A = sp.factor(poly_x.coeff_monomial(x**2))
B = sp.factor(poly_x.coeff_monomial(x))
C = sp.factor(poly_x.coeff_monomial(1))
quartic = sp.factor(sp.expand(B**2 - 4*A*C))
quartic_p = sp.Poly(quartic, z)
assert sp.Poly(F,x,z).total_degree() == 3
assert sp.simplify(F-(A*x*x+B*x+C)) == 0
assert quartic_p.degree() == 4
cprod = sp.prod(c)
h1 = sp.diff(h,z)
leading_square = sp.expand((h1*(cprod-1))**2)
assert quartic_p.LC() == leading_square
fac_F = sp.factor_list(F)
gcd_poly = sp.gcd(quartic_p, quartic_p.diff())
quartic_disc = sp.factor(sp.discriminant(quartic_p.as_expr(), z))
reference = (sp.Rational(23,5), sp.Rational(37,5), sp.Rational(29,5))
swapped = (sp.Rational(23,5), sp.Rational(29,5), sp.Rational(37,5))

def check_point(v):
    xx,yy,zz = v
    outputs = tuple(ci*ri+bi for ci,ri,bi in zip(c,v,beta))
    psum = sp.factor(sum(oi-ri for oi,ri in zip(outputs,v)))
    pdiff = sp.factor(sp.prod(outputs)-sp.prod(v))
    ferr = sp.factor(F.subs({x:xx,z:zz}))
    merr = sp.factor(yy-y.subs({x:xx,z:zz}))
    return outputs, psum, pdiff, ferr, merr

for v in (reference,swapped):
    o, sm, pr, fr, mr = check_point(v)
    assert sm==0 and pr==0 and fr==0 and mr==0

print('EXECUTED_SOURCE_SHA256', sha256(Path(__file__).read_bytes()).hexdigest())
print('WORD e=(1,2,2), u=3, n=5, D=5, blocks all singleton')
print('c=',c,'beta=',beta,'m=',m,'h(z)=',sp.factor(h))
print('F(x,z)=',sp.factor(F))
print('F_POLYNOMIAL_EXPANDED=',F)
print('F_FACTORIZATION_COUNT=',len(fac_F[1]), 'FACTORS=',fac_F)
print('A(z)=',A)
print('B(z)=',B)
print('C(z)=',C)
print('QUARTIC=',quartic)
print('QUARTIC_DEGREE=',quartic_p.degree())
print('QUARTIC_LEADING_COEFF=',quartic_p.LC(),'SQUARE=',leading_square)
print('GCD_QUARTIC_DERIVATIVE=',gcd_poly.as_expr(), 'GCD_DEGREE=',gcd_poly.degree())
print('QUARTIC_DISCRIMINANT=',quartic_disc)
for name, v in [('reference',reference),('swap',swapped)]:
    o, sm, pr, fr, mr=check_point(v)
    print(name,'starts=',v,'outputs=',o,'moment=',sm,'product_diff=',pr,'F=',fr,'y_relation=',mr)
print('RESULT', 'SMOOTH_GENUS_ONE_QUARTIC' if gcd_poly.degree()==0 and quartic_disc!=0 else 'SINGULAR_OR_UNRESOLVED', 'ALL_ASSERTIONS_PASSED')
