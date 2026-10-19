# FUJI2/13 bounded three-state pressure pilot

Preregistered: 2026-10-18, America/Los_Angeles.

Purpose: evaluate a coarse fixed grid for the exact height-\(\le2\) transfer
matrix defined in FUJI2/13. This is a diagnostic of one common-vector proof
form, not a Collatz-row search and not a theorem.

## Exact matrix construction

Use
\[
\alpha=\log_2(3/2),\quad
d=1-\alpha,\quad
s=2\alpha-1,\quad
\Lambda_*=1001/1000,\quad
\delta=9/200.
\]

For each zero-slot phase \(y\in[0,d)\), set
\[
r=2\text{ if }y<s,\qquad r=1\text{ otherwise}.
\]
The edge sequence is one \(a=0\) edge followed by \(r\) \(a=1\) edges.
The new-state phases are
\[
y+rd,\ y+(r-1)d,\ldots,y.
\]

For height \(h=0,1,2\), use
\[
q=(0,1,3/2),
\quad
w_h(\phi)=2^{-\lambda(\log2)2^{-\phi}q(h)}.
\]

Dynamic programming:
- on \(a=0\), allow \(0\le h'\le h\);
- on \(a=1\), allow \(0\le h'\le\min(2,h+1)\);
- multiply by \(w_{h'}(\phi)\) at every new state.

This produces \(M_\lambda(y)\).

## Required validation

Before the three-state grid, repeat the same DP with states \(\{0,1\}\)
and the additional binary-gap rule:
- \(a=0\): \(h'\le h\);
- \(a=1\): \(h'\in\{h,h+1\}\) within the state cap.

At several fixed \(y\) values on each branch, verify numerically that this
matches ZI1's explicit
\[
M(y)=
\begin{pmatrix}1&A\\1&A+B\end{pmatrix}
\]
with
\[
(A,B)=
\begin{cases}
(x,\ x\,x(y+d)),&r=1,\\
(x[1+x(y+d)],\ x\,x(y+d)x(y+2d)),&r=2.
\end{cases}
\]
Abort the three-state diagnostic if this validation fails above \(10^{-12}\).

## Declared grid

Use trapezoidal integration separately on \([0,s]\) and \([s,d]\), with
801 equal panels per branch.

Search only:
\[
\lambda\in\{2.5,3,3.5,4,4.5,5,5.5\},
\]
\[
R_1\in\{1.0,1.1,\ldots,1.8\},
\]
\[
R_2\in\{1.0,1.1,\ldots,2.5\}.
\]

For each triple compute
\[
p(y)=\max_h (M(y)v)_h/v_h,
\qquad
I_2=\int_0^d\log_2p(y)\,dy,
\]
and
\[
Q=
\frac{I_2+\lambda\Lambda_*(9/200)}{1+\alpha}.
\]

Report:
- validation maximum error;
- the minimum \(Q\) on this exact grid and its \((\lambda,R_1,R_2)\);
- the margin \(25/128-Q\).

Success signal: some \(Q<25/128\). This licenses only an analytic follow-up
for that fixed neighborhood/certificate; it is not itself a theorem.

Failure signal: all grid values are \(\ge25/128\). Record the scoped failure
of this coarse common-vector grid and do not enlarge it without a new
preregistration.

## Limits

Python standard-library math only. No packages, optimization library,
randomness, network, row/word generation, or grid enlargement.
