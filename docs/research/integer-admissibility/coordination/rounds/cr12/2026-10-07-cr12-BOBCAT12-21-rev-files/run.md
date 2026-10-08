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


## Outcomes

Executed exactly the preregistered rational replay with Python 3 standard-library
\`fractions.Fraction\`. No floating-point value was used for a decision.

### Log enclosure integrity

For both \(a=2,3\),

\[
0<L_a<U_a.
\]

The quotient orientation is exactly

\[
\boxed{
\lambda_-=\frac{L_3}{U_2}
<
\lambda_3=\frac{\ln3}{\ln2}
<
\lambda_+=\frac{U_3}{L_2}.
}
\]

Thus the I37/CB-R6 lower gap

\[
\frac nu-\lambda_+
<
\frac nu-\lambda_3
\]

has the correct direction whenever the left side is positive.

### Primary I37 row

For

\[
(n,u)=(238856515799,150701682652)
\]

the exact checks give

\[
\gcd(n,u)=1,\qquad d=u=150701682652>100,
\]

\[
\frac32<\frac nu<2,
\qquad
\frac nu-\lambda_+>0,
\]

and

\[
\frac{u}{3\cdot2^{71}}<\frac14.
\]

The last comparison has integer margin

\[
3\cdot2^{71}-4u
=
7083549723701661089936>0.
\]

The reproduced certificate is

\[
C_1=
3\cdot2^{71}L_2
\left(\frac nu-\lambda_+\right)
\]

with

\[
\boxed{C_1>\frac{73}{75}.}
\]

The exact reduced numerator of

\[
C_1-\frac{73}{75}
\]

is

\[
\boxed{
412951365979909547013949306433940692608426541119046498110122914857875175125673
>0,
}
\]

with positive denominator

\[
20088574398476551818736311250987974300607892079229653449366693982339351895147200.
\]

This matches the IBEX12/14 receipt exactly.

### Four supplied \(J=2\) rows

Using

\[
P=10439860591,\qquad Q=6586818670,
\]

\[
(P_+,Q_+)=(114208327604,72057431991),
\]

every supplied row satisfies exactly

\[
Pu-Qn=2
\]

and

\[
(n,u)=(2P_++Pk,\ 2Q_++Qk)
\]

for its displayed \(k=-1,0,1,2\).

The replay of the older direct-envelope quantity

\[
3\cdot2^{71}L_2\left(\frac nu-\lambda_+\right)-1
\]

reproduces the owner signs and exact numerators:

\[
\begin{array}{c|c|l}
k&\text{sign}&\text{exact numerator}\\ \hline
-1&-&
-3369311341192556425753976528757226469988648270602014165788089314740207968663161\\
0&-&
-7664109455382875038820398387658507583387158503361042244760161631093569125963399\\
1&-&
-122743951312798501485685660259071955407783914327077593872988924671174208744919\\
2&+&
2319718677337912820805320092427217931089950378993703688320188197038899607372311
\end{array}
\]

Thus the original direct certificate excludes \(k=2\) only, while the I36/I37
fractional refinement removes the \(k=1\) near miss.

The row gcds are respectively

\[
1,\ 2,\ 1,\ 2.
\]

No other row was generated or tested.

## Replay disposition

All preregistered checkpoints passed.  There was no certificate mismatch,
orientation reversal, row-arithmetic mismatch, or out-of-domain evaluation.
