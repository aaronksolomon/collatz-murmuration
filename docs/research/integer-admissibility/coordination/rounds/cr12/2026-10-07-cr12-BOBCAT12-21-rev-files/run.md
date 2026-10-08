# BOBCAT12 / 21 — CR12-A7 bounded exact certificate preregistration

Status: preregistered before execution.

## Purpose

Independently reproduce the exact rational certificate used in IBEX12-I37 and
check the supplied four-row \(J=2\) arithmetic.  This is a replay/audit of
named inputs only, not a row search.

## Fixed domain

Primary certificate row only:
\[
(n,u)=(238856515799,150701682652).
\]

Supplied I34 rows only:
\[
\begin{array}{c|r|r}
k&n&u\\ \hline
-1&217976794617&137528045312\\
0&228416655208&144114863982\\
1&238856515799&150701682652\\
2&249296376390&157288501322.
\end{array}
\]

No other row will be generated or tested.

## Exact log enclosure

Python 3 standard library \`fractions.Fraction\` only.

For \(a=2,3\), put
\[
y=(a-1)/(a+1)
\]
and exactly 40 terms:
\[
L_a=
2\sum_{j=0}^{39}\frac{y^{2j+1}}{2j+1},
\]
\[
U_a=
L_a+
\frac{2y^{81}}{81(1-y^2)}.
\]

Set
\[
\lambda_-=\frac{L_3}{U_2},
\qquad
\lambda_+=\frac{U_3}{L_2}.
\]

For the primary row compute
\[
C_1=3\cdot2^{71}L_2\left(\frac nu-\lambda_+\right)
\]
and compare exactly with \(73/75\).  Record the numerator and denominator of
\(C_1-73/75\).

## Exact arithmetic checks

For the primary row:

- \(\gcd(n,u)\);
- \(d=u/\gcd(n,u)\);
- \(3/2<n/u<2\);
- \(u/(3\cdot2^{71})<1/4\);
- \(n/u-\lambda_+>0\).

For the four supplied \(J=2\) rows, verify exactly
\[
Pu-Qn=2
\]
with
\[
P=10439860591,\qquad Q=6586818670,
\]
and verify that they correspond to
\[
u=2Q_++Qk,\qquad n=2P_++Pk,
\]
where
\[
(P_+,Q_+)=(114208327604,72057431991),
\]
for \(k=-1,0,1,2\).

Also reproduce the older direct-envelope sign
\[
3\cdot2^{71}L_2(n/u-\lambda_+)-1
\]
on these four rows solely to distinguish the inherited direct certificate
from the I36 refinement; no new survivor claim is inferred from decimals.

## Limits and checkpoints

- exactly 40 atanh terms for each logarithm;
- five named row evaluations at most (one primary plus the supplied table;
  duplicate primary is reused);
- exact integers/rationals only;
- no float used for any decision;
- no package installation, network, external job or search.

Checkpoints:

1. \(L_a<U_a\) and all values positive;
2. verify algebraically in code that
   \(L_3/U_2<U_3/L_2\);
3. compare the primary exact numerator with the owner receipt;
4. stop on any mismatch in named row arithmetic or certificate numerator;
5. append exact outcomes here before issuing the audit disposition.
