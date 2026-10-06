# Reciprocal-Band And Local-Norm Work Ledger

Status: active append-only ledger  
Opened: 2026-07-18

## Seed Context

Fix a positive coprime row $(n,u)$, put $z=n-u$ and
$D=2^n-3^u>0$, and suppose a primitive parity word $w$ realizes a
hypothetical positive integer cycle with phase coordinates $(X_j)_{j\bmod
n}$.  Let $m=\min_jX_j$ and let $m_A$ be the AB mechanical floor, so the
imported minimax theorem gives $m\le m_A$.  For a word block $W$, write

```math
\mathcal C(W)=(R(W),H(W))
```

for its least binary entrance residue and least ternary endpoint.  WU-R19
proves that every cycle phase in the current domain is lift-zero and
carry-free; WU-R20 consequently makes the canonical quarter split a
reciprocal cylinder pair.

On the arithmetic side, a legal cap has a monic polynomial $Q\in\mathbb
Z[X]$.  Put

```math
R_2(Q)=\operatorname{Res}(Q,X^u-2),
\qquad
R_3(Q)=\operatorname{Res}(Q,X^n-3).
```

For $p^e\parallel D$ and the Knight unit $\gamma_p\pmod {p^e}$, the PLC
coordinates are

```math
d_p=\min\{e,v_p(Q(\gamma_p))\},
\quad
a_p=\min\{e,v_p(R_2(Q))\},
\quad
b_p=\min\{e,v_p(R_3(Q))\}.
```

PLC-E1 verifies on all `738,963` legal two-Knight caps through $n\le60$ that
$D\nmid R_2(Q)$ and $D\nmid R_3(Q)$ separately.  Its `2,064,674` prime-power
records satisfy $a_p\le b_p$, but this is finite evidence, not a theorem.

The accepted proof-facing architecture before this round was

```math
\text{general nonzero legal bridge}
\Longrightarrow
\text{bounded cap or local circuit}
\Longrightarrow
D\nmid R_2(Q).
```

The first arrow is open.  The second is proved only for special families.

## Entry 1: All-Root Reciprocal Band And Tame Norm Decomposition

**Status: theory return audited 2026-07-18; RBN-R1--RBN-R4 promoted; no
computation performed.**

### 1. All-root height bound and reciprocal cuts

The branch inequalities

```math
T_1(x)+1=\frac32(x+1),
\qquad
T_0(x)+1\le x+1
```

show that every point reached from a minimum during one period obeys

```math
X_j+1\le\left(\frac32\right)^u(m+1)
\le\left(\frac32\right)^u(m_A+1).
```

Thus, with

```math
M_{n,u}^{\mathrm{orb}}
=\left(\frac32\right)^u(m_A+1)-1,
```

every phase satisfies $X_j\le M_{n,u}^{\mathrm{orb}}$.  Whenever a cut
length $B$ satisfies

```math
M_{n,u}^{\mathrm{orb}}<2^B,
\qquad
M_{n,u}^{\mathrm{orb}}<2^{n-B},
```

the length-$B$ block and its complement form a reciprocal cylinder pair at
every cyclic root.  This promotes as RBN-R1.

Using the imported estimate $m_A<0.211n^{14.3}$ and $u<n/\log_2 3$, set

```math
\beta_{\mathrm{rec}}
=\frac{\log_2(3/2)}{\log_2 3}
=1-\frac1{\log_2 3}.
```

For every fixed
$0<\eta<(1-2\beta_{\mathrm{rec}})/2$, all sufficiently large $n$ admit all
integer cuts in the band

```math
(\beta_{\mathrm{rec}}+\eta)n
\le B\le
(1-\beta_{\mathrm{rec}}-\eta)n.
```

The return's unrestricted phrase “for every $\eta>0$” has been narrowed to
the nonempty-band range.  The limiting normalized width is
$1-2\beta_{\mathrm{rec}}\approx0.261859507$.

### 2. Sliding positive closure measure

Define

```math
\lambda_j^{\mathrm{cl}}
=
\begin{cases}
\log_2\!\left(1+\dfrac1{3X_j}\right),&w_j=1,\\
0,&w_j=0,
\end{cases}
```

and for a cyclic window of length $B$ put

```math
k_j(B)=\sum_{s=0}^{B-1}w_{j+s},
\qquad
\mathscr E_j(B)
=\log_2\!\left(
\frac{2^BX_{j+B}}{3^{k_j(B)}X_j}
\right).
```

Telescoping the step ratios gives

```math
\mathscr E_j(B)=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
\quad
\mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
\quad
\sum_{j=0}^{n-1}\mathscr E_j(B)=B\varepsilon,
```

where $\varepsilon=n-u\log_2 3$.  The sliding derivative is

```math
\mathscr E_{j+1}(B)-\mathscr E_j(B)
=\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
```

Inside the RBN-R1 band, exact cylinder contact also gives

```math
\mathscr E_j(B)
=\log_2\!\left(
1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}
\right).
```

This promotes as RBN-R2.  It is a positive coupled measure, not a
concentration theorem or contradiction.

### 3. Tame prime-local norm decomposition

Let

```math
f(X)=X^u-2,
\qquad
h(X)=2X^z-3.
```

Since $X^n-3=X^zf+h$ and $\gcd(u,z)=1$,

```math
\operatorname{Res}(f,h)=\pm D.
```

Fix $p^e\parallel D$ with $p\nmid un$.  Let $\alpha\in\mathbb Z_p$ be the
Hensel lift with $\alpha^u=2$ and $\alpha\equiv\gamma_p\pmod {p^e}$.  The
roots of $f$ are $\alpha\zeta$ with $\zeta\in\mu_u$.  For every
$\zeta\ne1$,

```math
h(\alpha\zeta)\equiv3(\zeta^z-1)\not\equiv0\pmod p.
```

Hence the full $p^e$ intersection multiplicity of $f$ and $h$ lies on the
distinguished branch $\zeta=1$; the other branches are transverse to $h$.

For valuations on a common algebraic closure, normalized by $v_p(p)=1$, set

```math
s_{2,p}=\sum_{\zeta\in\mu_u\setminus\{1\}}
v_p(Q(\alpha\zeta)).
```

Using the analogous Hensel lift $\theta^n=3$ and its nontrivial
$n$th-root-of-unity branches, set

```math
s_{3,p}=\sum_{\xi\in\mu_n\setminus\{1\}}
v_p(Q(\theta\xi)).
```

Then

```math
a_p=\min\{e,d_p+s_{2,p}\},
\qquad
b_p=\min\{e,d_p+s_{3,p}\}.
```

This promotes as RBN-R3.  It proves diagonal transversality for the row
resultant at tame primes; it does not prove that $s_{2,p}$ or $s_{3,p}$
vanishes for a cap.  In particular, the finite absence of partial switches
asserts the additional empirical inequality
$d_p+\min(s_{2,p},s_{3,p})\ge e$ whenever both off-diagonal sums are
positive; that inequality is not automatic from transversality.

### 4. Clean killers from factor degree

Reduction modulo $p$ gives the exact sufficient condition

```math
\gcd_{\mathbb F_p}(\overline Q,X^u-2)=1
\Longrightarrow
p\nmid R_2(Q).
```

If $\mu_p(u,2)$ is the least degree of an irreducible factor of $X^u-2$ over
$\mathbb F_p$, then

```math
\mu_p(u,2)>\deg Q
\Longrightarrow
p\nmid R_2(Q).
```

For a legal cap with $\deg Q\le z$, the stronger row condition
$\mu_p(u,2)>z$ therefore kills every cap in the row.  This promotes as
RBN-R4 and does not require $p\nmid u$.  Irreducibility of $X^u-2$ is the
special case $\mu_p(u,2)=u$.

### 5. Program consequence and open repayment span

The round sharpens both ends of the accepted architecture:

```math
\text{linear all-root reciprocal-cut band}
\quad\text{and}\quad
\text{prime-local factor-degree obstruction}.
```

The missing connector remains representative-level.  The proposed next
theory object is an exact, cut-invariant **repayment span** for a nonzero legal
bridge.  Its target dichotomy is:

```math
\text{isolatable repayment}
\Longrightarrow
\text{bounded cap or circuit},
\qquad
\text{nonisolatable repayment}
\Longrightarrow
\text{macroscopic positive Green cost}.
```

No definition or proof of this dichotomy has yet been accepted, so it remains
open and is not promoted to the results file.

### 6. Targeted classifiers retained for a later computation decision

No probe was run in this round.  If computation is later authorized, the
smallest theory-local classifiers proposed by the return are:

1. separate each $R_2$- or $R_3$-deficient $p^e$ into a mod-$p$ clean killer
   or a higher Hensel-depth killer and record the shared-factor degree;
2. inspect $\mu_p(u,2)$ first at the largest prime divisor of $D$, including
   the exceptional finite row $(37,21)$;
3. classify the `73` PLC-E1 switches by tame/wild status, root simplicity,
   shared-factor degree, and the two off-diagonal sums;
4. search counterexample-first for $a_p>b_p$, prioritizing wild or singular
   primes, higher interval rank, and small prime factors.

These are falsification/classification requests only.  The finite relation
$a_p\le b_p$ has not been promoted to a theorem target.

## Entry 2: Corrected Paired-Norm Interpretation And Compute Targets

**Status: theory return audited 2026-07-18; RBN-R5 promoted; remaining claims
proposed; no new computation in this entry.**

### 1. Corrected empirical import

The PLC-E1 asymmetry reported in the seed and Entry 1 is false.  Direct
recount of the canonical `2,064,674` prime-power rows gives

```math
\#\{a_p<b_p\}=18{,}093,
\qquad
\#\{a_p>b_p\}=18{,}035,
\qquad
\#\{a_p=b_p\}=2{,}028{,}546.
```

At cap level, with $G_i=\gcd(D,R_i)$,

```math
\begin{array}{c|r}
G_2=G_3&703{,}528\\
G_2\mid G_3\text{ properly}&17{,}533\\
G_3\mid G_2\text{ properly}&17{,}854\\
G_2,G_3\text{ incomparable}&48.
\end{array}
```

Thus neither local-depth ordering nor cap-level divisibility ordering
survives.  The two separate finite statements

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J)
```

remain true for every tested cap.

### 2. Exact-lift correction

The received return wrote one exact $p$-adic element $\gamma$ satisfying both
$\gamma^u=2$ and $\gamma^n=3$.  No such element exists: the two equalities
would imply $2^n=3^u$.  RBN-R3 uses the correct exact objects:

```math
\alpha^u=2,
\qquad
\theta^n=3,
\qquad
\alpha\equiv\theta\equiv\gamma_p\pmod {p^e}.
```

Accordingly,

```math
R_2(Q)=\pm\prod_{\zeta\in\mu_u}Q(\alpha\zeta),
\qquad
R_3(Q)=\pm\prod_{\xi\in\mu_n}Q(\theta\xi).
```

The distinguished factors are not literally the same $p$-adic factor.  Their
valuations agree after capping at $e$ because both lifts have the same residue
modulo $p^e$.

### 3. Tame residue-field diagonal decomposition

The intended common-diagonal statement is exact after reduction modulo $p$.
For $p\mid D$, $p\nmid un$, let $\overline\gamma\in\mathbb F_p$ be the Knight
root and put

```math
f_2=X^u-2,
\qquad
f_3=X^n-3.
```

Then

```math
\gcd_{\mathbb F_p[X]}(f_2,f_3)=X-\overline\gamma.
```

For a monic integral cap $Q$, define

```math
G_{2,p}=\gcd(\overline Q,f_2),
\qquad
G_{3,p}=\gcd(\overline Q,f_3),
```

and let $\delta_p(Q)=1$ when
$\overline Q(\overline\gamma)=0$, otherwise $0$.  The exact factorization

```math
G_{q,p}
=(X-\overline\gamma)^{\delta_p(Q)}G_{q,p}^{\mathrm{off}}
\qquad(q=2,3)
```

has

```math
\gcd(G_{2,p}^{\mathrm{off}},G_{3,p}^{\mathrm{off}})=1.
```

This is promoted as RBN-R5.  It is a residue-field theorem; higher
prime-power depths still require the separate local intersection lengths in
RBN-R3.

### 4. Surviving proposed interpretation

The corrected data support two incomparable norm shadows with a common
residue-field diagonal component.  The symmetric paired norm-defect statement

```math
D\nmid R_2(Q_J),
\qquad
D\nmid R_3(Q_J)
```

for every legal two-Knight cap is retained as a conjectural uniform target.
Either single statement would exclude the family.  No hierarchy between the
two norms is proposed.

### 5. Exact compute queue

The next contained compute round should answer, in order:

1. For
   $K_q(J)=\{p^e\parallel D:v_p(R_q)<e\}$, record the distribution of
   $|K_2\cap K_3|$, $|K_2\setminus K_3|$, and
   $|K_3\setminus K_2|$, and decide whether any tested cap has
   $K_2\cap K_3=\varnothing$.
2. Classify the `48` incomparable cap-level pairs by the prime powers
   supporting each strict direction and by common-killer overlap.
3. For every nonzero mod-$p$ resultant depth, compute
   $\deg G_{2,p}$, $\deg G_{3,p}$, the diagonal flag, and the off-diagonal
   factor-degree multisets; distinguish mod-$p$ killers from higher
   Hensel-depth killers.
4. Classify the `73` switch-filled records by tame/wild and singular status,
   shared-factor degrees, root simplicity, twist orders, and exact
   off-diagonal valuation sums.
5. Record the factor-degree profile of $X^u-2$ and $X^n-3$ at the largest
   prime divisor of each row, including the exceptional row $(37,21)$.

These computations are finite classifiers on the existing PLC-E1 population,
not a row-range extension and not a strategy reconciliation.

## Entry 3: Paired Killer-Set Classification

**Status: exact finite compute complete and independently recounted
2026-07-18; promoted as a PLC-E1 refinement.**

For every cap in the existing PLC-E1 domain, define

```math
K_2(J)=\{p^e\parallel D:a_p<e\},
\qquad
K_3(J)=\{p^e\parallel D:b_p<e\}.
```

The classifier grouped all `2,064,674` canonical prime-power records into
the `738,963` cap population and found

```math
\boxed{
K_2(J)\cap K_3(J)\ne\varnothing
\quad\text{for every tested cap }J.}
```

Thus the stronger common-prime form holds on the complete finite domain:

```math
\forall J\ \exists p^e\parallel D:
\qquad
a_p<e
\quad\text{and}\quad
b_p<e.
```

The distribution of $|K_2\cap K_3|$ is

```math
\begin{array}{c|rrrrrr}
|K_2\cap K_3|&1&2&3&4&5&6\\ \hline
\#J&96{,}801&191{,}255&311{,}687&126{,}385&8{,}285&4{,}550.
\end{array}
```

The `48` caps with incomparable $G_2=\gcd(D,R_2)$ and
$G_3=\gcd(D,R_3)$ all retain at least one common killer.  They occur in rows

```math
(25,14):7,
\quad
(33,20):1,
\quad
(50,27):1,
\quad
(55,34):37,
\quad
(57,32):2.
```

Across all local records, the killer-layer counts are

```math
\begin{array}{c|rr}
&R_2&R_3\\ \hline
\text{depth }0&1{,}998{,}219&1{,}998{,}601\\
\text{Hensel-depth killer}&7{,}553&7{,}462.
\end{array}
```

Here the second row means $0<a_p<e$ for $R_2$ and $0<b_p<e$ for $R_3$.
The source-independent streaming recount returned exactly `738,963` caps,
`2,064,674` prime-power rows, `0` disjoint killer sets, and `48`
incomparable gcd pairs.  Focused unit tests cover group integrity, all four
cap-gcd relations, and common/separate killer classification.

This closes compute items 1 and 2 and supplies the aggregate mod-$p$/Hensel
split requested in item 3.

The `73` switch-filled records were then factored over their exact residue
fields.  Their principal classifications are:

```math
\begin{array}{c|rr}
&\text{count}&\deg\gcd(G_{2,p},G_{3,p})\\ \hline
\text{off-diagonal}&63&0\\
\text{diagonal}&10&1,
\end{array}
```

with `72` tame records and one wild record, at $(n,u)=(51,26)$ and $p=17$
with $p\mid n$.  The $(\deg G_{2,p},\deg G_{3,p})$ distribution is

```math
\begin{array}{c|rrrrrr}
(\deg G_{2,p},\deg G_{3,p})
 &(1,1)&(1,2)&(2,1)&(3,2)&(4,3)&(6,2)\\ \hline
\#&20&1&4&36&10&2.
\end{array}
```

The exact off-diagonal valuation-pair distribution is

```math
\begin{array}{c|rrrrrr}
(s_{2,p},s_{3,p})&(1,1)&(1,2)&(2,1)&(3,2)&(3,4)&(6,2)\\ \hline
\#&20&1&4&45&1&2.
\end{array}
```

All `63` records without the diagonal factor have shared gcd degree `0`;
all `10` records with it have shared gcd degree `1`.  The cap polynomial is
squarefree on `63` records and singular on `10`; diagonal multiplicity is
`1` on seven diagonal records, `2` on two, and `3` on one.  The durable
profile also records every irreducible factor-degree multiset and its exact
torsor twist orders in
[`paired_norm_switch_profiles_n60_20260718.csv`](../../../../working_data/prime_local_coordination/paired_norm_switch_profiles_n60_20260718.csv).
This completes compute item 4 without promoting a new general claim.

The largest-prime profile was computed next on all `141` PLC-E1 rows.  Every
largest prime is tame, and every row has

```math
\mu_p(u,2)=1,
\qquad
\mu_p(n,3)=1.
```

Thus neither binomial supplies a row-wide least-factor-degree gate at the
largest modulus prime.  This is not merely a finite pattern: the Knight unit
itself gives the common linear factor at every $p\mid D$.  The resulting
general correction is promoted as RBN-R6; the row-wide specialization of
RBN-R4 is structurally vacuous, while its cap-specific gcd criterion remains
valid.

For the exceptional finite row $(37,21)$, the largest prime is $719$ and the
profiles are

```math
X^{21}-2:quad1^1,2^1,6^1,6^1,6^1,
```

```math
X^{37}-3:quad1^1,9^1,9^1,9^1,9^1,
```

where $d^m$ records an irreducible factor of degree $d$ and multiplicity
$m$.  The complete row table is
[`largest_prime_binomial_profiles_n60_20260718.csv`](../../../../working_data/prime_local_coordination/largest_prime_binomial_profiles_n60_20260718.csv).
This closes compute item 5.

The remaining computation is the full nonzero-depth polynomial-gcd census
from item 3.

## Entry 4: Full Nonzero-Depth Polynomial-GCD Census

**Status: exact finite compute complete and independently recounted
2026-07-18; no new general theorem promoted.**

The final open classifier from Entry 2 was run on the canonical PLC-E1
$n\le60$ prime-power table.  Of the `2,064,674` source records, `83,812`
have positive mod-$p$ depth for at least one resultant.  These records come
from `82,152` caps in `112` rows.  The exact source-layer counts are

```math
\begin{array}{c|rrr}
&\text{mod-}p\text{ killer}&\text{higher-depth killer}&
  \text{full prime-power depth}\\ \hline
R_2&1{,}998{,}219&7{,}553&58{,}902\\
R_3&1{,}998{,}601&7{,}462&58{,}611.
\end{array}
```

Within the nonzero-depth union, `66,455` records have positive $R_2$ gcd,
`66,073` have positive $R_3$ gcd, and `48,716` have both.  The distinguished
Knight factor occurs on exactly `48,653` profiles, and on every such profile
the shared gcd degree is `1`.  All remaining `35,159` profiles have shared
gcd degree `0`.  Thus only `63` simultaneous hits are off-diagonal; their key
set agrees exactly with the `63` off-diagonal records from the earlier switch
classifier.  The same shared-degree/diagonal equality also holds on the
finite `21,498` wild profiles, but this finite observation is not promoted
beyond RBN-R5's tame theorem.

The higher-depth killer residual is especially small in factor shape.  Every
one of the `7,553` $R_2$ higher-depth killers has gcd degree `1`.  For $R_3$,
`7,422` of the `7,462` higher-depth killers have degree `1`, `33` have degree
`2`, and `7` have degree `3` with factor-degree profile `1;2`.  Across the
whole nonzero-depth census the maximum gcd degrees are `10` for $R_2$ and
`9` for $R_3$.

Rows streamed to
[`paired_norm_nonzero_gcd_census_n60_20260718.csv`](../../../../working_data/prime_local_coordination/paired_norm_nonzero_gcd_census_n60_20260718.csv),
with the command, progress checkpoint, logs, exact aggregate counts, and
finite-scope boundary recorded in
[`paired_norm_nonzero_gcd_census_summary.md`](../../../../working_data/prime_local_coordination/paired_norm_nonzero_gcd_census_summary.md).
An independent key recount found zero duplicates, missing records, or extra
records.  This completes Entry 2's compute item 3 and closes that five-item
finite classifier queue without selecting a new proof route.

## Entry 5: Repayment-Span Theory Push

**Status: received theory return fully audited and recorded 2026-07-19;
RBN-R5 strengthened, RBN-R7--RBN-R12 promoted; strategic adoption deferred
to a later explicit reconciliation.**

The governing objective remains full nontrivial-cycle exclusion.  The
two-Knight theorem below is a strong completed arithmetic arm and a model
case, not the center or endpoint of the program.  The principal value of the
return is the later general circuit inequality and its sharpened division of
the remaining all-bridge problem.

### 1. Provenance and reconstructed prompt direction

The exact original prompt is unavailable.  The surviving chat export records
the intended direction closely: start from the task-neutral
`state-packets/ia-result-state-packet.md` and attempt the repayment-span dichotomy

```math
\text{isolatable repayment}
\Longrightarrow\text{bounded legal cap/circuit},
```

or

```math
\text{diffuse repayment}
\Longrightarrow\text{macroscopic RBN-R2/Green cost}.
```

The clean theory report supplied with this handoff is the attachment
`e2f4d2a7-eb1c-4bbb-8106-ab2613c1b2e3/pasted-text.txt`, with SHA-1
`efdab4eaf40c59dee3d6d157bb39ebff8eb18faa`.  Three of the four chat-export
attachments are byte-identical; the remaining export contains the same
prompt and answer with different page serialization.  This entry preserves
the mathematics rather than the surrounding ChatGPT interface text.

### 2. Complete audited claim register

The full received push has been preserved as follows.

1. **Exact integral repayment quotient.**  RBN-R7 promotes the cyclic Smith
   form of multiplication by $2X^z-3$, the unique quotients $B_Q$ and $C_Q$,
   and the exact norm quotients for both resultants.
2. **Explicit Green inverses.**  RBN-R7 promotes $W_2$, $W_3$, the exact
   coefficient identities $DB_Q=[QW_2]_{X^u=2}$ and
   $DC_Q=-[QW_3]_{X^n=3}$, and the common-prime coefficient-content test.
3. **Sparse repayment spans.**  RBN-R8 promotes the Knight-order recurrence,
   $3$-adic zero-span divisibility, the Green upper bound, and the dual
   $2$-adic span statement.
4. **Row-uniform conversion.**  RBN-R9 promotes the Laurent explicit
   two-logarithm specialization and its sparse-circuit inequality.  Its
   Gouillon refinement and $s_Q=\Omega(u/\log u)$ consequence are retained
   with imported status.
5. **Two-cap and general cap exclusion.**  RBN-R10 promotes the five-term
   two-Knight polynomial, the uniform threshold $u\ge15{,}430$, the resulting
   exclusion on the entire hypothetical-cycle domain, and the lower bound of
   `5,091,963` Knight intervals for an admissible height-one cap there.
6. **General bridge plateau compression.**  RBN-R11 promotes the exact
   endpoint polynomial, coefficient/support bounds, $3$-adic jump formula,
   and the conditional bounded-rank versus macroscopic-height inequality.
7. **RBN-R4 correction and replacement.**  RBN-R6 already records that the
   unmodified least-factor-degree gate is vacuous at every $p\mid D$.
   The strengthened RBN-R5 promotes the corrected tame off-diagonal degree
   budget and its switch-fill barrier.
8. **Wild-prime residue geometry.**  The received extension initially had a
   separate candidate label, RBN-R12.  Because it strictly supersedes the
   old tame-only residue-field RBN-R5, canonical results now fold it into a
   strengthened RBN-R5 and remove the stale tame statement.  Wild Hensel
   lengths remain open.
9. **Folded two-wall Bezout compression.**  RBN-R12a promotes the two-wall
   quotient, its determinant and Smith form, positivity of cap polynomials,
   and the two representative sign constraints.
10. **Reciprocal positive-norm representation.**  RBN-R12b promotes the
    reciprocal cap identity, both dense positive representatives, and their
    exact resultant-scaling identities.
11. **Symbolic two-cap family.**  RBN-R12c promotes the $J=\{1,3\}$,
    $Q_J=\Phi_{10}$ resultant classification and its unconditional all-row
    exclusion.
12. **Noncoprime operator decomposition.**  RBN-R12d promotes the $d$ reduced
    Smith blocks and records why they do not supply the full $D=D_0S_d$
    obstruction without a separate cyclotomic layer.
13. **Revised end-to-end target.**  The proposed circuit inequality
    $s_L(M_L+\log u)\gtrsim u$ and the remaining endpoint-density/height to
    closure-cost arm are recorded below as a strategic consequence, not as a
    proved all-bridge theorem.

### 3. Verification performed during audit

The quotient recurrence, zero-span divisibility, coefficient upper bound,
cap polynomial, and threshold algebra were rederived from the packet's R50--
R51 conventions.  Laurent's Corollary 2, field-degree convention, $b'$
parameter, and constants $C_2(10)=25.2$ and $C_2(26)=18.4$ were checked
against the original paper.  At $u=15{,}430$, the two threshold sides are
$3389.2189105\ldots$ and $3389.0270193\ldots$, and their difference increases
thereafter.  The cap-rank evaluation at $u_0=1.375\times10^{11}$ gives
$s_Q>10{,}183{,}925.7\ldots$, hence the stated odd support and interval
bounds.  Small symbolic checks also reproduced the reciprocal norm scalings
and the four $\Phi_{10}$ resultant values.

One repair was required before promotion: the report's off-diagonal degree
minimum must omit the residue characteristic $p$ from the prime divisors of
the exponent, because $\operatorname{ord}_p(p)$ is undefined and the
characteristic-$p$ part contributes no new distinct root.  The candidate
RBN-R12 label used during audit recorded that repair; the live statement is
now folded into RBN-R5.

### 4. Exact theorem boundary

The cycle-facing conclusion is

```math
u\ge15{,}430
\Longrightarrow
Q_J(\gamma)\not\equiv0\pmod D
```

for every legal two-Knight cap.  R51 therefore excludes that family on every
row capable of supporting a hypothetical nontrivial cycle.  This does
**not** prove either stronger standalone norm statement
$D\nmid R_2(Q_J)$ or $D\nmid R_3(Q_J)$; off-diagonal factors can fill a
resultant even when the distinguished Knight evaluation is nonzero.

The status split is:

- **Proved:** the exact quotient, Green, content, sparse-span, endpoint,
  residue-field, two-wall, reciprocal-representative, cyclotomic-family, and
  noncoprime-block results recorded in strengthened RBN-R5, RBN-R7--RBN-R8,
  and RBN-R11--RBN-R12.
- **Proved using imported estimates:** RBN-R9 and RBN-R10, using Laurent's
  explicit two-logarithm theorem; the asymptotic refinement uses Gouillon;
  the final hypothetical-cycle specialization imports Hercher's lower bound.
- **Conditional:** RBN-R11's cost conclusion requires primitive nonzero
  endpoint coefficients; the general reduced-circuit formulation requires
  its declared legality, orientation, support, and height hypotheses.
- **Open:** the uniform one-resultant statements, wild higher-valuation
  decomposition, full noncoprime sparse repayment, and the theorem sending
  every nonzero legal bridge into one of the two closing arms.
- **Not claimed:** an all-bridge contradiction or a proof excluding every
  nontrivial positive Collatz cycle.

### 5. Received strategic consequence, deliberately unreconciled

The return proposes narrowing the remaining dichotomy to the second arm:
convert endpoint density or macroscopic plateau height into a contradiction
with the RBN-R2 sliding closure mass, rooted loss, or reciprocal-cut geometry.
Equivalently, a structural reduction producing a primitive circuit with
$s_L(M_L+\log u)=o(u)$ is already arithmetically excluded, while the
complementary high-complexity branch still needs an Archimedean closure-cost
theorem.

In full-cycle terms, the proposed program is therefore:

```math
\text{every nonzero legal bridge}
\Longrightarrow
\begin{cases}
\text{primitive reduced circuit with }s_L(M_L+\log u)=o(u),\\
\text{endpoint-dense or macroscopically high bridge},
\end{cases}
```

followed respectively by

```math
\begin{cases}
\text{RBN-R9 repayment-span exclusion},\\
\text{a still-open RBN-R2/Green/rooted-loss contradiction}.
\end{cases}
```

The first implication is not yet proved for every bridge, and the second
closing theorem is open.  Those two debts, rather than further work confined
to two caps, are the larger proposed route toward full exclusion.

This is a material program proposal.  It is preserved here in full, but has
not been rippled into canonical directions, debt matrices, priorities, the
root TODO, navigation summaries, or the IA state packet.

## Entry 6: Direction-Epoch Adoption And Contained Reconciliation

**Status: strategy adopted by the user and reconciled inside the IA folder on
2026-07-19; broader research reconciliation deliberately deferred.**

The repayment/closure dichotomy in Entry 5 is now the accepted IA direction.
The governing objective remains full nontrivial-cycle exclusion.  RBN-R10's
two-Knight theorem is retained as a strong completed model case, while the
active debts are the universal bridge reduction, primitive/coefficient
normalization on its actual output, the endpoint-density or macroscopic-height
closure theorem, and the residual noncoprime cofactor interface.

The documentation model was changed at the same checkpoint:

- `../integer-admissibility-directions.md` is now a stable pointer;
- `../directions/ia-directions-01.md` freezes the preceding resonant-extension
  strategy;
- `../directions/ia-directions-02.md` is the active compact direction epoch
  and contains its own top-level debt register;
- `../archive/ia-debt-matrix-through-2026-07-19.md` freezes the former live
  matrix, while `../ia-current-debt-matrix.md` remains temporarily as a
  compatibility pointer; and
- the explainer evidence audit now lives beside the explainer under
  `docs/explanations/`.

This adoption does not update research-wide priorities, the thread map, root
TODOs, state packets, or broad navigation.  Those remain slow-cadence objects
until a separately requested checkpoint.

## Entry 7: Full A-E Closure Portfolio And Compute Program

**Status: received theory program fully registered 2026-07-19; adopted as the
active approach portfolio in IA Directions 02; every new lemma and inequality
below remains proposed or conjectural unless explicitly imported from an
RBN result.**

### 1. Provenance and purpose

This entry restores a distinct theory return that was not present in Entry 5.
The source is the attachment
`1ead0396-2829-4cdb-b910-0b24740e8704/pasted-text.txt`, with SHA-1
`2bdb78e8d6790678be544d813958001532a04f0f`.  It develops the accepted
repayment/closure dichotomy into five coordinated proof sequences, seven
targeted experiments, six falsifiable conjectures, and an explicit work
order.  Entry 5 preserved the proved theorem push and final narrowing; it did
not preserve this subsequent research portfolio.

The proposed global bridge coordinates are

```math
K(L)=\#\{\text{maximal constant-height plateaus of }H_r\},
\qquad
M(L)=\max_r H_r=\max_t L_t.
```

Raw bridge support is deliberately not the primary coordinate because bridge,
carry, and Laurent endpoint supports do not uniformly control one another.
The endpoint relation instead suggests the candidate complexity law

```math
K(L)(M(L)+\log u)\gtrsim u
\tag{E7.1}
```

for an integer-admissible nonzero bridge.  Sparse or bounded-height boundary
circuits should fail through repayment arithmetic; the complementary regime
must pay excessive rooted/rotation loss, Green cost, reciprocal sliding mass,
or mixed-radix lift cost.

### 2. Sequence A — endpoint circuit extraction

**A1: canonical reduced boundary polynomial (proposed strengthening).**  For
every legal bridge, construct a collision-aware polynomial

```math
Q_L^\partial(X)=\sum_{j=1}^s c_jX^{e_j},
\qquad \deg Q_L^\partial<u,
```

such that admissibility implies $Q_L^\partial(\gamma)=0\pmod D$, with

```math
s\le K(L),
\qquad
|c_j|\le2^{M(L)+1}.
```

RBN-R11 proves the explicit plateau-endpoint polynomial and these bounds
before the remaining collision, cancellation, legality, and orientation
bookkeeping.  The strengthened A1 must also retain the exact $3$-adic
valuation attached to each height jump.

**A2: primitive reduction (open).**  After writing

```math
Q_L^\partial=3^\nu\widetilde Q_L,
```

use $3\nmid D$ to retain the same admissibility test.  Prove a secondary
dichotomy: either $\widetilde Q_L$ has many $3$-adic-unit impulses, or many
plateau height differences are divisible by large moduli
$2\cdot3^{r-1}$.  The latter case is a highly quantized height-jump family and
must itself be shown costly.

### 3. Sequence B — repayment-span obstruction

**B1 and B2: cyclic recurrence and primitive exit (established imports).**
RBN-R7--RBN-R8 give the Knight-ordered quotient recurrence

```math
3\beta_{t+1}=2^{1+a_t}\beta_t-q_{r_{t+1}},
```

and show that a zero run of length $\ell$ ending at a primitive impulse forces
$3^\ell\mid\beta_t\ne0$, hence $|\beta_t|\ge3^\ell$.

**B3: disjoint-span packing (open).**  Replace the longest-gap argument by a
maximal disjoint family $I_1,\ldots,I_m$.  Candidate lower bounds include

```math
\|B_L\|_1\ge\sum_{j=1}^m3^{|I_j|}
```

or a weighted/multiplicative analogue.  The purpose is to distinguish one
isolatable repayment, many medium repayments, and genuinely dense impulses.

**B4: Green upper norms (open extension).**  Starting from

```math
DB_L=[Q_L^\partial W_2]_{X^u=2},
```

seek compatible upper bounds for $\|B_L\|_\infty$, $\|B_L\|_1$, and a
Green-weighted quotient norm.  The intended contradiction compares repayment
lower energy with the available Green mass rather than only comparing sup
norms.

### 4. Sequence C — boundary complexity to bridge loss

The exact rooted-loss formula is

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
```

Tall excursions could attempt to hide on light phases, so legality and the
mechanical weight profile must enter.

**C1: legal excursion footprint (open).**  Use
$L_{t+1}\le L_t+a_t$, $a_t\in\{0,1\}$, to give each height-$h$ excursion a
minimum horizontal and weighted footprint.

**C2: mechanical weight distortion (open).**  Since

```math
\frac{\omega_{t+1}}{\omega_t}\in\left\{\frac23,\frac43\right\},
```

use bounded mechanical discrepancy to control weight ratios over the relevant
interval scales.  The target prevents every large excursion from hiding on
negligible weight.

**C3: plateau-boundary loss inequality (open).**  Seek a deterministic lower
bound

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\ge cM_{u,z}\Phi\!\left(\frac{K(L)}u,\frac{M(L)}u\right),
```

with first targets linear in $K/u$ for bounded height or quadratic in $M/u$
for one tall excursion.

**C4: rotation-loss rescue (open).**  Because

```math
M_{u,z}-\rho_{\min}
=\Delta_{\mathrm{AB}}^{\mathrm{root}}+\Delta_{\mathrm{rot}},
```

the closure target may need total rather than canonical rooted loss.  The
proposed implication is that (E7.1)'s high-complexity branch forces a
macroscopic lower bound on this sum.

### 5. Sequence D — reciprocal boundary-to-sliding energy

RBN-R1--RBN-R2 give a macroscopic reciprocal-cut band and

```math
\mathscr E_j(B)=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
\qquad
\sum_j\mathscr E_j(B)=B\varepsilon.
```

**D1: exact bridge response (open).**  Rewrite $\mathscr E_j(B)$ as the
mechanical baseline plus an exact signed bridge response.

**D2: boundary-crossing response (open).**  Show that sliding a cut past a
plateau boundary changes the response by a controlled nonzero amount unless a
compensating boundary lies within a defined repayment radius.

**D3: isolated boundary gives a cap (open).**  Truncate a two-sided isolated
response and prove that admissibility forces a legal bounded-rank Laurent
circuit; nearby boundary count should control its rank.

**D4: no isolation gives density (open).**  A covering argument gives
$K(L)\gtrsim u/R$ when every boundary is compensated within radius $R$.
The missing theorem converts this density into lower variation of the sliding
closure profile.

**D5: positive mass versus variation (open).**  Compare structurally forced
variation against $\lambda_j^{\mathrm{cl}}\ge0$ and
$\sum_j\lambda_j^{\mathrm{cl}}=\varepsilon$.  The proposed advantage is direct
use of the very large lower bound on all hypothetical-cycle coordinates.

### 6. Sequence E — reciprocal minimality rigidity

WU-R19 gives phasewise lift-zero and RBN-R1 gives two-sided reciprocal
realizations on every cut in a macroscopic band.

**E1: two-sided least-representative inequality (open).**  Characterize when
a block and its complement can simultaneously realize the least binary
entrance and least ternary endpoint representatives, using the concatenation
lift parameters.

**E2: isolated defect forces nonzero lift (open).**  Choose a reciprocal cut
that sees a bridge defect but not its repayment and prove that one lift
parameter is nonzero, contradicting WU-R19.

**E3: diffuse repayment forces near-threshold contact (open).**  If every
detecting cut also sees compensation, show that many cuts lie near a binary or
ternary threshold.  Their positive contributions

```math
\mathscr E_j(B)
=\log_2\!\left(1+
\frac{\rho(U_j)}{3^{k_j(B)}X_j}\right)
```

should then exceed the exact RBN-R2 total $B\varepsilon$.

### 7. Proposed computation program

These are theory-guided, task-neutral experiments, not authorized probe runs.
Any implementation must state the exact definition and falsification target,
stream durable outputs, and run detached under the repository rules.

1. **Exhaustive legal-bridge morphology.**  For rows through approximately
   $u=25$--$30$, record $K$, $M$, rooted and rotation loss, the reduced
   boundary polynomial, reduced support and height, and the longest primitive
   impulse-free span.  Study lower envelopes of normalized total loss against
   $K$, $M$, $K(M+\log u)$, reduced support, and repayment span.  Primary
   question: which shapes minimize loss at fixed $(K,M)$?
2. **Fixed-plateau-rank extremizers.**  Use dynamic programming, not raw
   bridge enumeration, to minimize normalized total loss at each fixed $K$.
   Classify broad plateaus, spaced excursions, Sturmian distributions,
   clustered caps, and light-phase boundary layers.
3. **Repayment recurrence census.**  Compute exact $B_L$ and record each zero
   gap, entrance valuation and magnitude, following primitive impulse, and
   quotient sign.  Test exactness of $v_3(\beta)\ge\ell$, additive/weighted
   packing, and legality-induced sign or monotonicity.
4. **Boundary isolation radius.**  Define each boundary's least cancellation
   radius $R_j$ and test the alternatives of one arithmetically isolatable
   boundary or a diffuse statistic such as
   $\sum_jR_j^{-1}\gtrsim K^2/u$.
5. **Sliding-closure Fourier spectrum.**  Compute reciprocal-band
   $\mathscr E_j(B)$ and Fourier energy.  Test whether boundary density forces
   high-frequency energy incompatible with a positive closure source whose
   point values are tiny because $X_j>2^{71}$.
6. **Mixed-radix lift failure maps.**  Compute binary and ternary lift
   parameters over the reciprocal cut band.  Map each boundary's detection
   cone in the $(j,B)$ plane; isolated cones should yield circuits, while
   overlap should quantify diffuse repayment.
7. **First-loss branch stratification.**  Record $p_{\mathrm{loss}}$,
   $e_{\mathrm{loss}}$, $C_B$, the WU-R17 parameter, and the nearest boundary
   circuit.  Test whether late first loss has bounded plateau complexity and
   whether early first loss shares a sparse boundary skeleton.

Larger undirected cap censuses are explicitly deprioritized.

### 8. Conjecture register

All six statements below are open and may be false in their displayed form.
They are retained because they give precise falsification targets.

1. **Primitive boundary density.**  After global $3$-content removal, a fixed
   positive fraction of nonzero boundary coefficients are $3$-adic units.
2. **Weighted legal-excursion bound.**  For an absolute $c>0$,

   ```math
   \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
   \ge cM_{u,z}\min\left\{\frac{K(L)}u,\frac{M(L)^2}{u^2}\right\}.
   ```

3. **Total-loss complexity bound.**  For an absolute $c>0$,

   ```math
   \frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
   +\Delta_{\mathrm{rot}}(L)}{M_{u,z}}
   \ge c\min\left\{1,\frac{K(L)(M(L)+1)}u\right\}.
   ```

4. **Repayment packing.**  For disjoint primitive impulse-free spans of
   lengths $\ell_1,\ldots,\ell_m$,

   ```math
   \|B_Q\|_1\ge\sum_{j=1}^m3^{\ell_j},
   ```

   or a sufficient weighted weakening.
5. **Reciprocal detection dichotomy.**  Either a reciprocal cut meets only
   boundedly many effective plateau boundaries and yields a bounded circuit,
   or a positive fraction of cuts have $\mathscr E_j(B)\ge c/u$.
6. **Sublinear circuit theorem.**  Every admissible reduced primitive circuit
   satisfies

   ```math
   s_L(\log H_L+\log u)\ge cu.
   ```

### 9. Received priority and adoption boundary

The recommended theory sequence is

```math
\mathrm{A1}\longrightarrow\mathrm{A2}\longrightarrow\mathrm{B3}
\longrightarrow\mathrm{C1/C2}
\longrightarrow\mathrm{C3\ or\ D4/D5}.
```

Operationally: formalize the boundary polynomial and valuations; run the
small morphology census; test repayment packing; identify weighted-loss
extremizers; then prove either a plateau-loss inequality or a reciprocal
sliding-variation inequality.  Sequence E is the lift-zero realization of the
same isolation-versus-diffusion idea and remains a serious closure route.

The user adopted this A--E portfolio and compute program as part of IA
Directions 02 on 2026-07-19.  This is a strategy adoption only.  No proposed
lemma or conjecture in this entry has been promoted to the results file, and
no computation has been launched.  Broader research documents remain outside
this contained reconciliation.

## Entry 8: RBN-R9 Hypothesis And Dependency Audit

**Status: audit correction recorded 2026-07-19; RBN-R9, RBN-R10, and the
conditional part of RBN-R11 remain proved in their corrected scopes.**

The repayment-span input RBN-R8 requires

```math
3\nmid q_r
\qquad\text{for every nonzero coefficient }q_r.
```

Therefore RBN-R9 inherits this coefficientwise $3$-adic-unit hypothesis.
The earlier shorthand “primitive circuit” was ambiguous and, if interpreted
as content-primitivity, too weak: removing a common power of $3$ guarantees
only that at least one coefficient is a unit, not that every nonzero
coefficient is a unit.

The analytic conversion itself survives.  Laurent's Corollary 2 gives the
recorded $C_2(m)$ constants with
$b'=u+n/\log3\le(1+2/\log3)u$ in the strip $z\le u$.  Gouillon's Corollary
2.3 gives the recorded linear-in-$\log u$ exponent and hence the
$\Omega(u/\log u)$ support consequence once the RBN-R8 hypothesis holds.
Direct numerical reevaluation gives a positive RBN-R10 threshold margin
$0.19189\ldots$ at $u=15430$ and reproduces the support lower bound
$10{,}183{,}925.739\ldots$ at $u=1.375\times10^{11}$, hence the stated odd
support and Knight-interval counts.  The displayed threshold is sufficient,
not asserted to be optimal.

The dependency audit has the following outcome:

1. RBN-R10 survives unchanged.  Its two-Knight polynomial has five distinct
   coefficients in $\{-1,1\}$, and a general R51 height-one $k$-interval cap
   has $2k+1$ distinct coefficients in $\{-1,1\}$.
2. RBN-R11 already states the needed coefficientwise unit hypothesis for its
   cost conclusion; its unconditional endpoint compression is independent of
   RBN-R9.
3. The generic sparse-circuit summaries and active IA dichotomy must use the
   exact coefficientwise hypothesis.  Global $3$-content removal alone does
   not enter the RBN-R9 domain.  This is precisely the still-open coefficient
   normalization debt in Sequence A2 and IA-02/D2.

## Entry 9: RBN-R10 Cycle-Domain Provenance Audit

**Status: audit correction recorded 2026-07-19; the row theorem is
unconditional under its displayed RBN hypotheses, while both universal
hypothetical-cycle consequences are Hercher--Barina conditional.**

The local copy of Hercher's 2023 paper was checked directly.  Corollary 29
states that

```math
X_0\ge1536\cdot2^{60}=3\cdot2^{69}
```

implies that every nontrivial cycle has more than
$1.375\times10^{11}$ odd members.  Remark 30 explicitly interprets $X_0$ as
the range through which convergence to the trivial cycle has been verified.
Thus the large-$u$ domain used by RBN-R10 is not a Hercher-only import.
Barina's verification below $2^{71}$ is stronger than the required
$3\cdot2^{69}$ range and discharges Hercher's hypothesis.

The audit separates the claims as follows:

1. The positive-$D$ row implication
   $u\ge15{,}430\Rightarrow Q_J(\gamma)\not\equiv0\pmod D$ uses RBN-R9 and
   R51 but no verified-basin input.
2. Applying that implication to every hypothetical nontrivial positive cycle
   uses Hercher Corollary 29 together with the imported Barina verification.
3. The `5,091,963` Knight-interval lower bound is evaluated at the same
   Hercher--Barina lower endpoint $u_0=1.375\times10^{11}$ and is conditional
   on the same combined import.

The results file and theory result index now state this boundary explicitly.
Earlier append-only entries that called the domain bound simply “Hercher's”
are retained as provenance and are superseded by this audit entry.


## Entry 10 — Common-partition arithmetic budget (2026-10-02)

Promoted RBN-R13 in [the selected proof](../results/RBN-carrier-budget-results.md).
FT7's prime-reuse inequality generalizes to the product of endpoint gcds over
any one partition of an actual cycle, with a sharp positive-exponent block
envelope. Prime and composite carriers share this one budget; different
partitions cannot be charged independently. The generalization received an
independent analytic review. No prime occurrence or roughness demand follows.
The next local question is compulsory demand on an actual common partition,
with an all-smooth/nonincident alternative retaining the same phase windows.

[CR10 review, pruning and scope guardrails](../../../coordination/rounds/cr10/2026-10-02-cr10-LOP8-09-int.md).


## Entry 11 — Simultaneous cofactor demand (2026-10-03)

Promoted [RBN-R14](../results/RBN-arc-demand-results.md) after independent
analytic and assembly review. A pointwise fractional load controls repeated
arc charges; a partition bound retains all reduced cofactors through their
geometric mean. This consolidates the RBN closure measure and FT4/FT5 spacing.
The improved inverse-polynomial coefficient is dominated by RBN-R13 at the
exponential orbit ceiling and is supporting there. The meaningful next input
is compulsory actual arc/cofactor demand, possibly composite, on one witness.
No search, paid call or external estimate was used.

[Standalone review and pruning receipt](../../../coordination/rounds/cr10/2026-10-03-cr10-LOP8-10-work.md).


## Entry 12 — CR11 reviewed core extraction (2026-10-05)

Integrated [RBN-R15](../results/RBN-content-results.md) from PACG1's named reviewed subsets,
with the exact source/review and pruning map in
[LOP8/07](../../../coordination/rounds/cr11/2026-10-05-cr11-LOP8-07-int.md).
Exact complementary content is transferred to endpoint gcds with its full determinant absorber. The explicit bound removes absorption for prime determinants in the stated size domain, but supplies no content occurrence or new closure budget.
Source history and evidence are preserved. No mathematical search or prior
fixture panel was rerun; no direction change or round closure is implied.
