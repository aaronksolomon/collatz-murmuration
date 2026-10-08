# HERON12 CR12-A3 bounded arithmetic audit

- **Purpose:** independently certify only the fixed integer/rational constants
  used in the finite rare-return uniqueness chain I42/I47.
- **No search:** no rows, words, cycles, states, profiles, or random samples are
  enumerated.
- **Environment:** Python 3 standard integer / Decimal arithmetic only.
- **Checks:**
  1. verify
     \[
     P\cdot753110839881-Q\cdot1193652440098=11
     \]
     for
     \(P=10439860591,\ Q=6586818670\);
  2. use that determinant to certify
     \(\gamma<11/753110839881\) and hence \(1/\gamma-1>68\cdot10^9\)
     via exact rational comparison;
  3. verify the coarse powers used in I42:
     \(Q<2^{33}\), the stated return upper bound implies
     \(U=(\ell-1)Q<2^{70}\) at
     \(\ell<160217820495\), and
     \(13.3\cdot0.46057<9\ln2\);
  4. verify the elementary domination used in I47 at its worst declared
     endpoint:
     \(482+13.3\log_2L<L\) for \(L\ge1024\) by checking the endpoint and
     monotonicity of \(L-13.3\log_2L\).
- **Evidence role:** arithmetic certification of displayed constants only.
  CC-R11 itself is a reviewed imported theorem and is audited by checking that
  its positive-integer/positive-linear-form hypotheses match the substitutions.

Status: preregistered; not yet executed.


## Second bounded check — preregistration

Purpose: verify the scope-critical row-independent return ceiling used by I42
without importing the \(J=2\) hypothesis.

Fixed integers:
\[
B=2^{71},\quad Q=6{,}586{,}818{,}670,\quad
Q_+=72{,}057{,}431{,}991.
\]
Define exactly
\[
\eta_0=\frac{2B-QQ_+}{2BQ_+}.
\]

Checks:
1. verify \(2B-QQ_+>0\);
2. verify \(137{,}500{,}000{,}000\,\eta_0>1\);
3. verify
   \[
   \frac2{\eta_0}<160{,}217{,}820{,}495.
   \]
Together with the analytic inequalities
\(\eta_*>\eta_0\) and \(1+\gamma<2\), this certifies the general implication
\[
\ell<\frac{1+\gamma}{\eta_*}
<\frac2{\eta_0}
<160{,}217{,}820{,}495
\]
for every rare return, independently of \(J\).

Environment and limits: Python 3 standard integer arithmetic only; three
cross-multiplied integer comparisons; no search.

Status: preregistered; not yet executed.
