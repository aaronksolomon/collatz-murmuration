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
