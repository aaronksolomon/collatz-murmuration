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


## Outcome

Executed exactly the preregistered standard-library diagnostic. No grid
enlargement, optimization library, row generation, word generation, or
randomness was used.

### Two-state validation

The dynamic-programming construction was checked at the declared fixed
phases and \(\lambda\) values against ZI1's explicit two-state matrices.
The maximum absolute entry error was
\[
\boxed{
5.551115123125783\times10^{-17}<10^{-12}.}
\]
Thus the three-state diagnostic was allowed to proceed.

### Declared three-state grid

The best point on the exact declared grid was
\[
\boxed{
\lambda=5.5,\qquad
R_1=1.3,\qquad
R_2=1.5.}
\]
Its trapezoidal pressure estimate was
\[
I_2
=
0.11099735175730646,
\]
giving
\[
\boxed{
Q_{\min}
=
0.22634280091426637.}
\]
The full-\(D\) information rate is
\[
\frac{25}{128}
=
0.1953125,
\]
so the declared proof form misses by
\[
\boxed{
\frac{25}{128}-Q_{\min}
=
-0.031030300914266368.}
\]

For diagnostic context, the best \(Q\) at each declared \(\lambda\) was:

| \(\lambda\) | best \(Q\) |
|---:|---:|
| 2.5 | 0.3150983110880579 |
| 3.0 | 0.2825058514775631 |
| 3.5 | 0.25868930512625066 |
| 4.0 | 0.24173178537280757 |
| 4.5 | 0.23388662187059597 |
| 5.0 | 0.22697745893821059 |
| 5.5 | 0.22634280091426637 |

The minimum occurs at the upper edge of the declared \(\lambda\) grid, but
the miss is large compared with the ZI1 strict margin. Per preregistration,
**no larger \(\lambda\), vector, or phase grid is being tried automatically**.

Disposition: scoped negative evidence for the simple global three-state
common-vector extension. It does not prove that every height-two pressure
argument fails, nor that a different state compression or target-specific
selector cannot close the class.


---

## Preregistered finite ZR4 attachment sanity check

Preregistered: 2026-10-18, America/Los_Angeles, after FUJI2/13 Entry 10 and
before executing this check.

Purpose: test only the finite combinatorial attachment used by candidate ZR4:
open-arc localization, the temporal-span inequality, and the claim that any
temporal indices entering the actual factor beyond the cleaned factor belong
to the terminal bad component. This is **not** a full-\(D\) search, pressure
calculation, threshold optimization, or evidence for asymptotic truth.

### Declared finite domain

Enumerate exactly:
- \(3\le u\le8\);
- \(1\le z<u\) with \(\gcd(u,z)=1\);
- every rooted legal height vector
  \[
  L_0=L_u=0,\qquad L_t\ge0,\qquad
  L_{t+1}\le L_t+a_t,
  \]
  where
  \[
  a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor;
  \]
- every physical factor length
  \[
  2\le b\le\min(6,n-1),\qquad n=u+z;
  \]
- every physical start outside the union \(B\) of open arcs of bad
  components, with bad/good exactly as in FUJI2/12.

No \(D>1\), integer-admission, cost, prime, or Wu--Wang condition is imposed:
the checked statements are purely legal/coordinate claims.

### Checks

For every enumerated object:

1. Construct the actual and cleaned physical words from
   \(j_t=t+\lfloor tz/u\rfloor-L_t\). Verify they agree outside \(B\).
2. Verify
   \[
   |B|\le3S_{\rm bad}.
   \]
3. Unwrap cyclic odd positions through one extra lap. For each selected start,
   let \(m\) be the number of forward temporal transitions through the last
   actual odd origin lying in the length-\(b\) factor, and \(k\) the number
   of bad positive temporal sites among those \(m\) forward indices. Verify
   \[
   m<b+k+3.
   \]
4. Let \(m_{\rm clean}\) be the last temporal index whose cleaned odd origin
   lies in the same physical factor. Verify that every forward temporal index
   strictly after \(m_{\rm clean}\) and through \(m\) is bad support. This is
   the terminal-component assertion used to avoid an unpriced cleaned
   continuation.
5. Independently enumerate the relaxed positive profiles of lengths
   \(1\le\ell\le8\) satisfying
   \[
   L_1=1,\quad L_i>0,\quad L_{i+1}\le L_i+1
   \]
   and verify their counts equal the Catalan numbers \(C_\ell\).

### Outcome rule

- Any counterexample to checks 1--5 is a **failure signal**: record the first
  exact row/height/start and treat FUJI2/13 ZR4 as requiring correction.
- If all checks pass, record only a finite sanity check. It does not upgrade
  ZR4's candidate status or replace independent semantic review.

### Limits

Python standard library only. No randomness, packages, network, parameter
extension, optimization, full-\(D\) filtering, or larger \(u\).


### Outcome — finite ZR4 attachment sanity check

Executed exactly the preregistered finite check. No randomness, packages,
network access, optimization, full-\(D\) filtering, or parameter extension was
used.

Declared-domain totals:

- coprime \((u,z)\) rows checked: **20**;
- legal rooted height vectors checked: **866**;
- selected physical start/factor checks: **20,253**.

All five preregistered checks passed. In particular:

1. every actual/cleaned word pair agreed outside the declared bad open arcs;
2. every object satisfied \(|B|\le3S_{\rm bad}\);
3. every selected factor satisfied the span inequality
   \[
   m<b+k+3;
   \]
4. every temporal index extending beyond the cleaned factor through the last
   actual odd origin belonged to bad support, so no finite counterexample to
   the terminal-component attachment was found;
5. the relaxed positive-profile counts were exactly the Catalan numbers:
   \[
   \begin{array}{c|rrrrrrrr}
   \ell&1&2&3&4&5&6&7&8\\ \hline
   \#&1&2&5&14&42&132&429&1430.
   \end{array}
   \]

**Disposition:** finite sanity check **PASS** on the complete declared domain.
No failure witness was found. This does not prove the asymptotic ZR4 encoding,
does not replace independent semantic review, and does not authorize a larger
enumeration automatically.
