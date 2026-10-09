"""Bounded a=3 absorption/entropy pilot (FALCON13/04 prerecord).

CPython 3.12+ standard library, no network, packages or external jobs.
Parameter scan 516<=u<=12000 step 6, k=ceil((log_2 3-1)u/3).
At most four full big-integer numerator calculations, exact 3^s bound.
For finite *calibration only*, not generic cycle exclusion.
"""
from decimal import Decimal, ROUND_CEILING, localcontext
from math import gcd

with localcontext() as ctx:
    ctx.prec = 70
    alpha = Decimal(3).ln() / Decimal(2).ln()
    rows = []
    examined = 0
    for u in range(516, 12001, 6):
        examined += 1
        k = int((((alpha - 1) * u) / 3).to_integral_value(
            rounding=ROUND_CEILING))
        n = u + 3 * k
        eps = Decimal(n) - Decimal(u) * alpha
        ueps = Decimal(u) * eps
        if Decimal(1) <= ueps < Decimal(6) and gcd(u, k) == 1:
            rows.append((u, n, k, eps, ueps))
    print("examined", examined, "qualifiers", len(rows))
    print([(u, n, k, str(ueps)[:17])
           for u, n, k, _, ueps in rows])

    for u, n, k, eps, ueps in rows[:4]:
        D = 2**n - 3**u
        assert D > 0 and D % 7 == 0
        mech = sum(2**(t*n//u) * 3**(u-1-t) for t in range(u))
        s = 1
        while 3**s * D < 8 * mech:
            s += 1  # true ordinary L_max<=2
        p = Decimal(k) / u
        entropy = -p*p.ln()-(1-p)*(1-p).ln()
        margin = Decimal(s)*entropy-Decimal(u).ln()
        b = [((t+1)*k//u)-(t*k//u) for t in range(u)]
        rho = 0
        E = 0
        for t in range(u):
            rho += 2**E * 3**(u-1-t)
            E += 1 + 3*b[t]
        assert E == n
        print(dict(u=u, n=n, k=k, u_epsilon=str(ueps),
                   s_bound_L2=s, entropy=str(entropy),
                   margin_sH_minus_lnu=str(margin),
                   actual_max_r=max(
                     t*3*k//u-3*(t*k//u) for t in range(u)),
                   D_divisible_7=D%7==0,
                   full_endpoint_divisible=rho%D==0))
