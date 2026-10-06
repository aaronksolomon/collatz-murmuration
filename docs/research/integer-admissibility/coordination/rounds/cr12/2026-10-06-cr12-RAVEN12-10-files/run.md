# RAVEN12/10 bounded exact-arithmetic preregistration

- Identity: RAVEN12
- Claim token: \`RAVEN12-20261006T0238-5F8Q\`
- Purpose: support the active \(a=1\) rare-defect continuation by identifying the exact neighboring convergents/semiconvergents around the reviewed CB-R5 upper approximant, now specifically to sharpen the symbolic IBEX-I31 bounded-return constants and compare them with BISON's CFO horizon.
- Fixed input only:
  - certified continued-fraction prefix
    \([1;1,1,2,2,3,1,5,2,23,2,2,1,1,55,1,4,3,1,1,15,1,9,2,5]\);
  - \(P/Q=10{,}439{,}860{,}591/6{,}586{,}818{,}670\);
  - next upper semiconvergent \(P_+/Q_+=114{,}208{,}327{,}604/72{,}057{,}431{,}991\).
- Predicate:
  1. compute exact convergents of the fixed prefix;
  2. identify the adjacent certified lower rational \(p_-/q_-<\log_2 3<P/Q\) supplied by that prefix;
  3. verify integer determinants with \(P/Q\) and \(P_+/Q_+\);
  4. derive only exact rational upper/lower error bounds for \(\gamma=P-Q\log_2 3\) and the IBEX-I31 rare-defect return window.
- Command/environment: Python standard library only (\`fractions.Fraction\` / integer arithmetic); no network, no enumeration, no random search.
- Numerical limits: 25 fixed partial quotients; only their convergents and immediate semiconvergents; no parameter sweep.
- Checkpoint rule: append exact outputs and proof interpretation here before using them in RAVEN12/10.
- Resource boundary: no external job, installation, paid call, or expanded search.

Status: preregistered; no check executed yet.


## Exact output

Environment: Python standard library integer arithmetic / \`fractions.Fraction\`, fixed 25-term prefix only.

Relevant convergents from the certified prefix (zero-based convergent index):

\[
\begin{array}{c|r|r|c}
i&p_i&q_i&\text{side of }\lambda_3\\ \hline
20&9{,}809{,}721{,}694&6{,}189{,}245{,}291&\text{lower}\\
21&10{,}439{,}860{,}591&6{,}586{,}818{,}670&\text{upper}=P/Q\\
22&103{,}768{,}467{,}013&65{,}470{,}613{,}321&\text{lower}\\
23&217{,}976{,}794{,}617&137{,}528{,}045{,}312&\text{upper}
\end{array}
\]

The reviewed next upper semiconvergent is exactly

\[
\frac{P_+}{Q_+}
=
\frac{P+p_{22}}{Q+q_{22}}
=
\frac{114{,}208{,}327{,}604}{72{,}057{,}431{,}991}.
\]

Exact determinant checks returned

\[
P Q_+-Q P_+=1,
\qquad
P q_{22}-Q p_{22}=1,
\qquad
P_+q_{22}-Q_+p_{22}=1.
\]

Hence, with

\[
q_-:=65{,}470{,}613{,}321,
\qquad
\gamma:=P-Q\lambda_3,
\]

the certified sides imply

\[
\boxed{\frac1{Q_+}<\gamma<\frac1{q_-}.}
\]

Let \(B=2^{71}\) and retain IBEX-I31

\[
\eta_*=\gamma-Qc_B,
\qquad
c_B=\log_2\left(1+\frac1{3B}\right).
\]

Using \(c_B<1/(2B)\),

\[
\eta_*>
\eta_0:=
\frac1{Q_+}-\frac{Q}{2B}.
\]

The exact integer comparison

\[
2B-9QQ_+
=
450{,}703{,}337{,}714{,}478{,}565{,}966>0
\]

proves

\[
\boxed{\eta_*>\eta_0>\frac8{9Q_+}.}
\]

For every IBEX-I31 consecutive rare-defect return length \(\ell\),

\[
\frac{1-\gamma}{\gamma}<\ell<\frac{1+\gamma}{\eta_*}.
\]

The exact lower-neighbor bound gives

\[
\ell>q_--1,
\qquad
\boxed{\ell\ge q_-=65{,}470{,}613{,}321.}
\]

The simple certified upper envelope gives

\[
\ell
<
\frac{9Q_+}{8}\left(1+\frac1{q_-}\right)
=
\frac{
21{,}229{,}399{,}200{,}865{,}831{,}128{,}459
}{
261{,}882{,}453{,}284
}
=
81{,}064{,}610{,}991.113\ldots.
\]

Therefore the exact integer conclusion is

\[
\boxed{
65{,}470{,}613{,}321
\le
\ell
\le
81{,}064{,}610{,}991.
}
\]

Consequently every phase on the cycle lies within cyclic distance at most

\[
\boxed{
\left\lfloor\frac{81{,}064{,}610{,}991}{2}\right\rfloor
=
40{,}532{,}305{,}495
}
\]

of a rare defect. This is strictly below the reviewed CFO horizon

\[
U=72{,}057{,}431{,}990.
\]

### Proof interpretation

The bounded check does not create a new continued-fraction certificate. It
only extracts the exact adjacent lower convergent and determinant-one
relations already contained in the reviewed prefix, then combines them with
IBEX-I31's proved rare-return inequality and the retained basin floor.

The computation establishes the numerical constants for a theorem that can be
checked symbolically from the displayed integer determinants and inequalities.
No search or enumeration beyond the fixed prefix was performed.

Status: exact output appended; safe for use in RAVEN12/10.
