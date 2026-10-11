#!/usr/bin/env python3
"""Reproduce the exact second preregistered probe variant from the first source.

Run in the same folder as rp01_dense_nonunit_probe.py, then execute:
    python3 rp01_dense_nonunit_probe_gadgets.py

This builder is a verbatim code-level record of the bounded source
transformations made before the second run; the first script remains unchanged.
"""
from pathlib import Path

p=Path("rp01_dense_nonunit_probe_gadgets.py")
s=Path("rp01_dense_nonunit_probe.py").read_text()
s=s.replace('target=u//1000','target=u//200')
s=s.replace("rows=upper_rows()\n    outputs=[]", """from decimal import ROUND_CEILING
    with localcontext() as ctx:
        ctx.prec=70
        lam=Decimal(3).ln()/Decimal(2).ln()
        rows=[]
        for u in (1009,2017,3001):
            n=int((lam*Decimal(u)).to_integral_value(rounding=ROUND_CEILING))
            if gcd(n,u)==1:
                rows.append((n,u))
    outputs=[]""")
s=s.replace("'program':'rp01_dense_nonunit_probe.py'", "'program':'rp01_dense_nonunit_probe_gadgets.py'")
s=s.replace("'upper_convergent_rows':rows", "'near_ceiling_coprime_rows':rows")
s=s.replace('keep those strictly above the constant with coprime (n,u), 100 <= u <= 5000. At most eight rows.', 'use nearest strict ceiling to log2(3)*u on u in {1009,2017,3001}; only coprime. At most three rows.')
s=s.replace('<= floor(u/1000)', '<= floor(u/200)')
p.write_text(s)
