# HERON12/08 bounded arithmetic preregistration

- Identity: HERON12
- Purpose: certify the finite combinatorial constants in the analytic
  short-block distinct-pattern cost lemma.
- Mathematical domain: positive integer words of lengths \(1,\ldots,5\);
  cost is the sum of gap symbols; cost shells only through 167.
- Predicate / formulas:
  \[
  N(H)=\sum_{\ell=1}^5\binom H\ell,
  \qquad
  C(H)=\sum_{\ell=1}^5 \ell\binom{H+1}{\ell+1}.
  \]
  Here \(N(H)\) counts all positive words of length at most five and total
  cost at most \(H\); \(C(H)\) is their total cost.
- Fixed threshold inputs:
  \(u_0=137500000000\) (licensed CB-R11 odd-period floor rounded down from the
  strict \(1.375\times10^{11}\) bound),
  \(c_0=3/400\), and
  \(M_0=1031249999\).
- Check:
  compute \(N(166)\), \(C(166)\), the size of the cost-167 shell, the exact
  minimum cost of \(M_0\) distinct words, and verify that its average cost
  exceeds 139.
- Numerical limits: five binomial terms per formula; no word enumeration,
  orbit search, state search, random sampling, or expanded panel.
- Environment: Python 3 standard integer arithmetic, \`math.comb\`.
- Reproducible command shape: evaluate the displayed closed formulas and
  \(C_{\min}(M_0)=C(166)+167(M_0-N(166))\).
- Evidence role: arithmetic certification only. The proof that RAVEN Branch B
  has \(M>3u/400-2\) and that total block surplus is \(<u\) is analytic and
  independent of this check.

Status: preregistered; execution not yet performed.


## Execution outcome

Executed exactly the preregistered closed-form arithmetic with Python 3
standard integers and \`math.comb\`; no words or cycles were enumerated.

\[
N(166)=\sum_{\ell=1}^5\binom{166}{\ell}
=1{,}019{,}726{,}214,
\]
\[
C(166)=\sum_{\ell=1}^5
\ell\binom{167}{\ell+1}
=141{,}731{,}261{,}563.
\]
The cost-167 shell has
\[
\sum_{\ell=1}^5\binom{166}{\ell-1}
=31{,}270{,}417
\]
words, which exceeds
\[
M_0-N(166)
=1{,}031{,}249{,}999-1{,}019{,}726{,}214
=11{,}523{,}785.
\]
Therefore the exact minimum cost of \(M_0=1{,}031{,}249{,}999\) distinct
length-at-most-five positive words is
\[
C_{\min}(M_0)
=C(166)+167(M_0-N(166))
=143{,}655{,}733{,}658.
\]
Finally
\[
C_{\min}(M_0)-139M_0
=311{,}983{,}797>0.
\]
So the minimum average cost is \(>139\), as preregistered.

Status: completed; exact arithmetic only.


### Additional preregistered shell value used in H21b

The original domain covered all cost shells through 167. Evaluating the same
closed formula at \(H=82\) gives
\[
N(82)=\sum_{\ell=1}^5\binom{82}{\ell}
=29{,}126{,}359.
\]
No additional search or enumeration was performed.


## Pre-execution addendum

One analytic constant in RAVEN12-RB2 is also certified in the same bounded
integer-arithmetic run:

- with \(K=2^{71}\) and
  \(q_*=2-\log_2(3+K^{-1})\), verify
  \[
  q_*/2-1/5>3/400.
  \]
- Exact integer predicate: after clearing the \(2^{-71}\) denominator, verify
  \[
  (3\cdot2^{71}+1)^{200}<2^{14517}.
  \]
  This is equivalent to \(3+2^{-71}<2^{317/200}\), which implies the displayed
  \(q_*\) margin.
- Numerical limits: one comparison of two positive integers below 3,000 bits.

The addendum changes no mathematical search domain and is recorded before
execution.
