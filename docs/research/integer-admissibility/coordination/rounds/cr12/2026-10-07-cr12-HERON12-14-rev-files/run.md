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


## Execution results

Both preregistered bounded checks were executed using only standard integer
arithmetic plus elementary fixed-constant evaluations. No row, word, orbit,
state or profile search was performed.

### First check

With
\[
P=10{,}439{,}860{,}591,\quad
Q=6{,}586{,}818{,}670,
\]
\[
q_-=753{,}110{,}839{,}881,\quad
p_-=1{,}193{,}652{,}440{,}098,
\]
the exact cross-determinant is
\[
\boxed{Pq_- - Qp_-=11.}
\]

Thus
\[
\gamma=P-Q\lambda_3<\frac{11}{q_-}
\]
and exact integer comparison gives
\[
q_- - 11(68{,}000{,}000{,}001)
=
5{,}110{,}839{,}870>0,
\]
so
\[
\boxed{1/\gamma-1>68{,}000{,}000{,}000.}
\]

Also
\[
Q<2^{33},
\]
and at the strict return ceiling
\[
\ell<160{,}217{,}820{,}495,
\]
\[
U=(\ell-1)Q
<
1{,}055{,}325{,}731{,}296{,}587{,}822{,}980
<2^{70},
\]
with margin
\[
2^{70}-1{,}055{,}325{,}731{,}296{,}587{,}822{,}980
=
125{,}265{,}889{,}420{,}823{,}480{,}444.
\]

For the fixed CC-R11 constant,
\[
13.3\cdot0.46057=6.125581
<
\frac{56}{9}
<
9\ln2,
\]
using the repository's reviewed \(\ln2>56/81\).

For the I47 polynomial/exponential comparison, at \(L=1024\),
\[
L-\bigl(482+13.3\log_2L\bigr)
=
1024-(482+133)=409>0.
\]
The derivative of
\[
L-13.3\log_2L
\]
is positive for every \(L\ge1024\), already from \(\ln2>1/2\). Hence the
declared domination holds for all \(L\ge1024\).

### Second check

Let
\[
B=2^{71},\quad Q_+=72{,}057{,}431{,}991,
\qquad
\eta_0=\frac{2B-QQ_+}{2BQ_+}.
\]
The exact numerator is
\[
2B-QQ_+
=
4{,}247{,}737{,}244{,}519{,}071{,}141{,}726>0.
\]

The two cross-multiplied margins are
\[
137{,}500{,}000{,}000(2B-QQ_+)-2BQ_+
=
243{,}782{,}269{,}445{,}414{,}955{,}483{,}126{,}818{,}251{,}264>0,
\]
and
\[
160{,}217{,}820{,}495(2B-QQ_+)-4BQ_+
=
367{,}809{,}780{,}794{,}608{,}976{,}898>0.
\]

Therefore
\[
137{,}500{,}000{,}000\,\eta_0>1,
\qquad
\boxed{\frac2{\eta_0}<160{,}217{,}820{,}495.}
\]

This confirms that I42's numerical return ceiling is genuinely row-independent:
\[
\ell
<
\frac{1+\gamma}{\eta_*}
<
\frac2{\eta_0}
<
160{,}217{,}820{,}495,
\]
and does not import the \(J=2\) hypothesis from the surrounding I34 discussion.

Status: completed; exact bounded arithmetic only.
