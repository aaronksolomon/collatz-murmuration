#!/usr/bin/env python3
import math

certs=[3,4,5,6,7,8,9,10]
u,n,z=19,31,12
eps=n-u*math.log2(3.0)
lhs2=2.0**(6.0*eps)
rhs2=1.0+u/3.0
lhs8=2.0**(9.0*eps)
rhs8=1.0+2.0*u/3.0
print(f"row=({n},{u},{z}) epsilon={eps:.17g}")
print(f"AOP_R2 lhs={lhs2:.17g} rhs={rhs2:.17g} log_margin={math.log(lhs2/rhs2):.17g} survives={lhs2<rhs2}")
print(f"AOP_R8 lhs={lhs8:.17g} rhs={rhs8:.17g} log_margin={math.log(lhs8/rhs8):.17g} survives={lhs8<rhs8}")
for s in certs:
    print(f"s={s} survives_R2={lhs2<rhs2} survives_R8={lhs8<rhs8}")
