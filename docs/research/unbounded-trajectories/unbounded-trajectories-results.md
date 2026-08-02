# Unbounded Trajectories — Results

Date: 2026-08-01

Status: active standalone theorem-facing results file; no exclusion of all
unbounded Collatz trajectories is claimed

This file follows
[`docs/research/results-file-standard.md`](../results-file-standard.md),
including its stable-label, status, standalone-scope, derivation, and
reusable-named-subresult rules. Empirical findings are separated into
[`unbounded-trajectories-emp-results.md`](./unbounded-trajectories-emp-results.md),
external imports are mapped in [`sources.md`](./sources.md), and chronological
development is preserved in
[`unbounded-trajectories-work-02.md`](./unbounded-trajectories-work-02.md).

Namespace: canonical exact result codes are `UT-R1`--`UT-R12`. The former
codes `U-R1`--`U-R5` remain legacy aliases for the namespace-migrated July
results. Historical computation codes are retained in the empirical-results
file as `UT-C1`--`UT-C5`, with `U-C1`--`U-C5` as legacy aliases.

## 1. Problem Setting And Notation

Use the positive accelerated binary Collatz branches

```math
T_0(x)=\frac x2,
\qquad
T_1(x)=\frac{3x+1}{2},
```

where the branch bit is the parity of the current integer. For a realized word
$w=w_0\cdots w_{n-1}$, let

```math
u_t=\sum_{q<t}w_q,
\qquad
u=u_n,
\qquad
D_t=2^t-3^{u_t},
\qquad
D=D_n.
```

Define the translation numerator by

```math
\rho_0=0,
\qquad
\rho_{t+1}=3^{w_t}\rho_t+2^tw_t.
```

Then

```math
2^tx_t=3^{u_t}x_0+\rho_t.
```

For $D>0$, the cyclicized rational shadow has initial coordinate

```math
X_0=\frac{\rho_n}{D}
```

and phase coordinates $X_t=T_{w[:t]}(X_0)$. Put

```math
m(w)=\min_{0\le t<n}X_t,
\qquad
M(n,u)=\max_{\substack{|w|=n\\\sum w_t=u}}m(w),
\qquad
\lambda_3=\log_2 3.
```

The shadow is a rational comparison cycle. It is not asserted to be integral,
and the actual finite trajectory is not closed.

## 2. Imported Foundations

The following facts are imported under their exact stated hypotheses:

1. AB-R8 gives the fixed-row rational-cycle minimax theorem in the AB strip.
2. CB-R1--CB-R3 reduce positive rows to the top row
   $u_*(n)=\lfloor n/\lambda_3\rfloor$ and give the direct AB envelope.
3. CC-R11 gives, for
   $\mathcal L=n\log2-u\log3>0$,

   ```math
   \mathcal L>
   \exp[-13.3(0.46057+\log u)],
   ```

   and consequently

   ```math
   2^n-3^u>10^{-3}n^{-13.3}2^n.
   ```

4. CRF-R3, CRF-R6, CRF-R7, and CRF-R14 give the legal bridge support and
   exact rooted-plus-rotation loss identities. Only their finite rational-word
   algebra is used; cyclic divisibility is not imported.
5. SP-R1--SP-R3 give the unique dyadic parity cylinder and the suffix
   singleton upgrade.
6. SDP-R11--SDP-R11a give the exact open signed-descent balance and the
   positive Syracuse embedding.
7. UT-S2, Proposition 31 gives the sign-symmetric absolute lower bound

   ```math
   |u_0+u_1\log2+u_2\log3|\ge H^{-13.3},
   \qquad
   H=\max(|u_1|,|u_2|)\ge2.
   ```

The exact sources, locators, and repository links are in
[`sources.md`](./sources.md).

Compact external bibliography:

- Georges Rhin, “Approximants de Padé et mesures effectives
  d'irrationalité,” *Séminaire de Théorie des Nombres, Paris 1985–86*,
  Progress in Mathematics **71** (1987), 155–164,
  [DOI 10.1007/978-1-4757-4267-1_11](https://doi.org/10.1007/978-1-4757-4267-1_11).
- Jason Siefken, “A Minimal Subsystem of the Kari–Culik Tilings,” *Ergodic
  Theory and Dynamical Systems* **37**(5) (2017), 1607–1634,
  [DOI 10.1017/etds.2015.118](https://doi.org/10.1017/etds.2015.118),
  [arXiv:1410.1572](https://arxiv.org/abs/1410.1572).
- John Simons and Benne M. M. de Weger, “Theoretical and Computational Bounds
  for $m$-Cycles of the $3n+1$ Problem,” *Acta Arithmetica* **117**(1)
  (2005), 51–70,
  [DOI 10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3),
  [EuDML full text](https://eudml.org/doc/278746).
- Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$ problem,”
  *Acta Arithmetica* **56**(1) (1990), 33–53,
  [DOI 10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53),
  [EuDML full text](https://eudml.org/doc/206298).

## 3. Legacy Finite-Window Algebra

### UT-R1 — Prefix Affine Identity

**Status: Proved. Legacy alias: U-R1.**

For every realized length-$n$ word with $u$ one-bits,

```math
x_n=T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
```

**Proof.** The recurrence defining $\rho_t$ is obtained by substituting
$2x_{t+1}=3^{w_t}x_t+w_t$ into the affine formula at time $t$. Induction from
$t=0$ proves the claim. $\square$

### UT-R2 — Positive-Denominator No-Drop Ceiling

**Status: Proved. Legacy alias: U-R2.**

If $D=2^n-3^u>0$, then

```math
x_n\ge x_0
\quad\Longleftrightarrow\quad
x_0\le\frac{\rho(w)}D.
```

**Proof.** UT-R1 gives
$2^n(x_n-x_0)=\rho(w)-Dx_0$. Division by the positive quantity $2^nD$
proves the equivalence. $\square$

### UT-R3 — Effective No-Drop Ceiling

**Status: Proved. Legacy alias: U-R3. Superseded theorem-facing by the
defect-sensitive lift UT-R7 and the rational shadow UT-R8.**

For a nonempty selected set $\mathcal S(w)$ of prefix times with $D_t>0$, put

```math
F_{\mathrm{eff}}(w)
=
\min_{t\in\mathcal S(w)}\frac{\rho_t}{D_t}.
```

If $x_t\ge x_0$ at every selected time, then
$x_0\le F_{\mathrm{eff}}(w)$.

**Proof.** Apply UT-R2 to every selected prefix and take the minimum.
$\square$

### UT-R4 — Active-Limiter Accounting Identity

**Status: Proved with the displayed shared-domain and sign qualifications.
Legacy alias: U-R4.**

For a same-row comparison word $a_*$, let

```math
F_{\mathrm{AB}}=F_{\mathrm{eff}}(a_*),
\qquad
\mathcal L_{\mathrm{AB}}
=
\left\{t:\frac{\rho(a_*[:t])}{D_t}=F_{\mathrm{AB}}\right\}.
```

Assume $\mathcal L_{\mathrm{AB}}\subseteq\mathcal S(w)$ and define

```math
Q_{\mathrm{act}}(w)
=
\min_{t\in\mathcal L_{\mathrm{AB}}}\frac{\rho(w[:t])}{D_t},
```

```math
\mathcal D_{\mathrm{act}}=F_{\mathrm{AB}}-Q_{\mathrm{act}},
\qquad
\mathcal M_{\mathrm{lim}}=Q_{\mathrm{act}}-F_{\mathrm{eff}}(w).
```

Then

```math
F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
=
\mathcal D_{\mathrm{act}}+\mathcal M_{\mathrm{lim}},
\qquad
\mathcal M_{\mathrm{lim}}\ge0.
```

The first identity is obtained by adding and subtracting $Q_{\mathrm{act}}$.
The second follows because the active set is a subset of the domain minimized
by $F_{\mathrm{eff}}$. The term $\mathcal D_{\mathrm{act}}$ can be negative;
it is nonnegative only when $Q_{\mathrm{act}}\le F_{\mathrm{AB}}$.

### UT-R5 — Prefix Cylinder Pinning

**Status: Imported proved from SP-R1. Legacy alias: U-R5.**

Every length-$n$ parity word determines a unique residue $R(w)\in[0,2^n)$
such that

```math
x_0\text{ realizes }w
\quad\Longleftrightarrow\quad
x_0\equiv R(w)\pmod{2^n}.
```

Compatible prefixes therefore define nested dyadic residue classes. This
alone does not imply state repetition or periodicity.

## 4. Future-Minimum Excursions

### UT-R6 — Least-Unbounded Suffix-Minimum Ladder

**Status: Proved.**

If any positive integer Collatz trajectory is unbounded, there is a least
positive start $m_0$ with an unbounded trajectory. Write $x_0=m_0$. The orbit
has no repeated state and tends to infinity. Define

```math
\tau_0=0,
\qquad
\tau_{j+1}
=
\operatorname*{arg\,min}_{t>\tau_j}x_t,
\qquad
m_j=x_{\tau_j}.
```

Then the minimizer is unique,

```math
m_0<m_1<m_2<\cdots,
\qquad
m_j\longrightarrow\infty,
```

every $m_j$ is odd, and

```math
x_t>m_{j+1}
\qquad
(\tau_j<t<\tau_{j+1}).
```

Consequently every ladder increment
$d_j=m_{j+1}-m_j$ is a positive even integer.

**Proof.** If the orbit of $m_0$ reached a smaller positive integer, that
integer would have the same unbounded tail, contradicting minimality. A
repeated state would make the deterministic orbit periodic and bounded.
Every nonempty tail is a subset of the positive integers and therefore has a
minimum; absence of repetition makes its attaining time unique. Removing the
current minimum leaves a strictly larger next minimum. These strictly
increasing integers tend to infinity, and all later states exceed the current
suffix minimum, so the full orbit tends to infinity. An even suffix minimum
would be followed by half its value, a contradiction. Interior equality with
$m_{j+1}$ would repeat that state. Odd endpoints have a positive even
difference. $\square$

### UT-R7 — Defect-Sensitive Open Floor Lift

**Status: Proved.**

Reindex one ladder excursion as

```math
x_0=m,
\qquad
x_n=m+d,
\qquad
d>0,
```

and put $H_t=x_t-m$. Then

```math
2H_{t+1}-3^{w_t}H_t
=(3^{w_t}-2)m+w_t,
\tag{UT-R7.1}
```

and

```math
\boxed{\rho_t=D_tm+2^tH_t.}
\tag{UT-R7.2}
```

For $1\le t\le n$, $H_t\ge d$, with equality only at $t=n$. More sharply,

```math
H_t\ge d+1+w_t
\qquad(1\le t<n).
\tag{UT-R7.3}
```

Hence every positive-denominator prefix satisfies

```math
\boxed{
m\le\frac{\rho_t-2^td}{D_t}<\frac{\rho_t}{D_t}
}
\qquad(D_t>0),
\tag{UT-R7.4}
```

with the parity-sharp replacement of $d$ from (UT-R7.3) at interior times.
When $D_t<0$, division reverses the corresponding lower-bound inequality.

**Proof.** Substitute $x_t=m+H_t$ into the branch equation to obtain
(UT-R7.1), and into UT-R1 to obtain (UT-R7.2). UT-R6 gives
$x_t>m+d$ in the interior. Since $m+d$ is odd, the least larger integer of
parity $w_t$ is $m+d+1+w_t$, proving (UT-R7.3). Solve (UT-R7.2) for $m$ and
use the height bounds, taking care with the sign of $D_t$. The last strict
inequality follows from $d>0$. $\square$

UT-R7 is the corrected finite-window ceiling: it records the endpoint defect
$d$ and is valid only with the displayed denominator sign.

## 5. Rational Shadow Transfer Of AB Geometry

### UT-R8 — Rational Shadow-Cycle Domination

**Status: Proved using the imported AB/CB/CC results listed in Section 2 for
the polynomial bound.**

Let $x_0,\ldots,x_n$ be a realized finite segment such that

```math
D=2^n-3^u>0,
\qquad
x_t\ge x_0\ (0\le t\le n),
\qquad
x_n>x_0.
```

Define the rational shadow $X_0=\rho(w)/D$ and
$X_t=T_{w[:t]}(X_0)$. Then

```math
\boxed{
X_0-x_0=\frac{2^n(x_n-x_0)}D>0,
}
\tag{UT-R8.1}
```

and, for every $0\le t\le n$,

```math
\boxed{
X_t-x_t
=
\frac{3^{u_t}}{2^t}(X_0-x_0)>0.
}
\tag{UT-R8.2}
```

Therefore

```math
\boxed{x_0<m(w)\le M(n,u).}
\tag{UT-R8.3}
```

For $n\ge4$, this gives the row-uniform exact bound

```math
\boxed{x_0<0.211n^{14.3},}
\tag{UT-R8.4}
```

or equivalently

```math
n>\left(\frac{x_0}{0.211}\right)^{1/14.3}.
\tag{UT-R8.5}
```

**Proof.** Subtract $Dx_0$ from the affine endpoint identity to obtain
(UT-R8.1). Two trajectories following the same affine prefix differ by its
homogeneous multiplier $3^{u_t}/2^t$, which proves (UT-R8.2). The no-drop
hypothesis then gives $X_t>x_0$ at every phase, proving (UT-R8.3).

Since $D>0$, $u\le u_*(n)=\lfloor n/\lambda_3\rfloor$. CB-R1 gives
$M(n,u)\le M(n,u_*(n))$. For $n\ge4$, CB-R2 places the top row in the AB
strip, and AB-R8 identifies its minimax word. The boundary rows
$(n,u_*)=(4,2),(6,3)$ are the all-$A$ rows and have $M(n,u_*)=1$, which
already satisfies (UT-R8.4). Every other top row with $n\ge4$ has
$3/2<n/u_*<2$, so CB-R3 gives the direct envelope. Writing
$\mathcal L=n\log2-u_*(n)\log3>0$, the explicit two-log estimate and
$e^y-1>y$ give there

```math
M(n,u_*(n))
<
\frac{u_*(n)}{3\mathcal L}
<
\frac{e^{13.3\cdot0.46057}}
{3(\log_2 3)^{14.3}}n^{14.3}
<0.211n^{14.3}.
```

This proves (UT-R8.4)--(UT-R8.5). $\square$

#### Bridge-wall consequence

In an AB-strip row, root the cyclicized word at a legal maximum-walk bridge
$L$. Put $m_A=M(n,u)$ and
$\Lambda_{n,u}=2^n/3^u$. CRF-R14 and (UT-R8.3) give

```math
\boxed{
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
+\Delta_{\mathrm{rot}}(L)
<D(m_A-x_0).
}
\tag{UT-R8.6}
```

CRF-R3 therefore gives the exact support budget

```math
\sum_{t:L_t>0}\omega_t
<2Dm_A\left(1-\frac{x_0}{m_A}\right).
\tag{UT-R8.7}
```

If $L\ne0$, CRF-R7 also gives

```math
\boxed{
m_A-x_0>
\frac1{12(\Lambda_{n,u}-1)}.
}
\tag{UT-R8.8}
```

These are open-shadow inequalities. No condition $D\mid\rho(w)$ is used.

## 6. First Positive-Denominator Crossing And Complexity

### UT-R9 — First-Crossing Resonance, Factor Injectivity, And Suffix Pinning

**Status: Proved.**

Let $x$ be a suffix-minimum root on the hypothetical orbit in UT-R6. Suppose
its forward word has a positive-denominator prefix, and let $n$ be the first
such time. If $u=u_n$ and

```math
\varepsilon=n-u\lambda_3,
```

then the last bit is zero and

```math
\boxed{
n=\lceil u\lambda_3\rceil,
\qquad
u=\left\lfloor\frac n{\lambda_3}\right\rfloor,
\qquad
0<\varepsilon<1.
}
\tag{UT-R9.1}
```

Strict endpoint rise forces $n\ge5$: $n=1$ is a halving step,
$n=2$ has the only possible word $10$ with endpoint $(3x+1)/4\le x$, and
$n=3$ is incompatible with (UT-R9.1). At $n=4$, the first-crossing word is
forced to be $1100$, whose endpoint $(9x+5)/16$ is smaller than $x$ for every
positive integer $x$. The only top-row boundary case after $n=4$ is
$(n,u)=(6,3)$, which is incompatible with
$n=\lceil u\lambda_3\rceil$. Thus every rising first crossing lies in the
strict CB-R3 range $3/2<n/u<2$. The direct AB envelope
and UT-R8 imply the exact resonance gate

```math
\boxed{
\frac{\varepsilon}{u}
<
\log_2\left(1+\frac1{3x}\right).
}
\tag{UT-R9.2}
```

If no positive-denominator prefix exists, every prefix is instead strictly
supercritical:

```math
u_t>\frac{t}{\lambda_3}
\qquad(t\ge1).
\tag{UT-R9.3}
```

**Proof.** Before the first crossing, $t-u_t\lambda_3<0$; at time $n$ the
sign is positive. A final one-bit would increase $u$ and make the sign still
negative, so the crossing bit is zero. Hence
$n-1<u\lambda_3<n$, which proves (UT-R9.1). CB-R3 gives

```math
m_A\le\frac1{3(2^{\varepsilon/u}-1)}.
```

Since UT-R8 gives $x<m(w)\le m_A$, rearrangement proves (UT-R9.2). If there
is no crossing, every nonempty denominator is negative, which is exactly
(UT-R9.3). $\square$

#### Exact all-phase height and factor injectivity

For the first-crossing shadow, every phase satisfies

```math
x_t<X_t
\le
H_{\mathrm{orb}}(n,u)
:=
\left(\frac32\right)^u(M(n,u)+1)-1.
\tag{UT-R9.4}
```

Indeed, $T_1(X)+1=\frac32(X+1)$ while
$T_0(X)+1\le X+1$, and a full traversal from a minimum phase uses $u$ odd
branches.

If $2^B>H_{\mathrm{orb}}(n,u)$, all nonwrapping length-$B$ factors

```math
w[t:t+B]
\qquad(0\le t\le n-B)
```

are pairwise distinct. Equal factors would put $x_i$ and $x_j$ in the same
SP-R1 residue modulo $2^B$; both lie strictly between $0$ and $2^B$, so they
would be equal, contradicting UT-R6's no-repetition conclusion.

For a top row, put

```math
\beta_{\mathrm{rec}}
=
\frac{\log_2(3/2)}{\log_2 3},
\qquad
B_n
=
\left\lceil
\beta_{\mathrm{rec}}n
+\log_2(0.211n^{14.3}+1)
\right\rceil.
\tag{UT-R9.5}
```

Then $2^{B_n}>H_{\mathrm{orb}}$. A rational mechanical or Christoffel word
has at most $B+1$ length-$B$ factors: its $B$ intercept cut points partition
the intercept circle into at most $B+1$ coding intervals. The actual segment
has $n-B+1$ distinct factors. Consequently,

```math
\boxed{
n>2B_n
\quad\Longrightarrow\quad
\text{the first-crossing word is not mechanical.}
}
\tag{UT-R9.6}
```

Because $\beta_{\mathrm{rec}}<1/2$, the displayed condition holds beyond an
effective finite onset. A conservative explicit onset is

```math
\boxed{n\ge1400.}
\tag{UT-R9.6a}
```

Indeed, $3^{63}<2^{100}$ gives
$\beta_{\mathrm{rec}}<0.37$. For $n\ge1400$,

```math
0.211n^{14.3}+1<n^{14.5},
```

so

```math
B_n<0.37n+14.5\log_2n+1<\frac n2.
```

The last inequality holds at $n=1400$ because $\log_2n<11$, and its margin
is increasing thereafter since
$0.13-14.5/(n\ln2)>0$. Thus (UT-R9.6) holds for every $n\ge1400$. In legal
bridge coordinates this forces $L\ne0$, so the strict wall (UT-R8.8) applies.

#### Quarter-cut suffix pinning

For $n\ge505$, the imported explicit estimate gives

```math
x<0.211n^{14.3}<2^{n/4}.
```

Put $B=\lceil n/4\rceil$. The actual integer $x<2^B<2^n$ realizes the word,
so it is exactly the least cylinder representative $R(w)$. Since
$n-B>2B$, SP-R1--SP-R3 give

```math
\boxed{x_B=r_2(w[B:n]).}
\tag{UT-R9.7}
```

Thus roughly the final three quarters of every sufficiently long
first-crossing word determine the internal entrance state exactly, not merely
modulo a shallow power of two.

## 7. Positive Syracuse Descent Structure

### UT-R10 — Open $\Psi_+$ Drift Corridor

**Status: Proved, using the imported absolute two-log bound UT-S2.**

For a positive odd $r$, write

```math
r+1=2^pM,
\qquad
h=\nu_2(3^pM-1),
\qquad
\Psi_+(r)=\frac{3^pM-1}{2^h}.
\tag{UT-R10.1}
```

SDP-R11a gives

```math
C_+^q(r)=3^q2^{p-q}M-1>r
\qquad(0<q<p),
```

and $C_+^p(r)=\Psi_+(r)$. It follows that the suffix-minimum ladder in UT-R6
aligns exactly with finite $\Psi_+$ segments: a block contains $p$ odd binary
steps followed by $h$ even binary steps.

For a segment $r_0,\ldots,r_k$, put

```math
P=\sum_{i<k}p_i,
\qquad
H=\sum_{i<k}h_i,
\qquad
N=P+H,
\qquad
\Delta=H-P\log_2\frac32.
```

Then

```math
\boxed{
\log_2\frac{r_k}{r_0}
=-\Delta+\mathcal E,
}
\tag{UT-R10.2}
```

where

```math
\mathcal E
=
\sum_{i=0}^{k-1}
\log_2
\frac{1+1/r_i}{1+1/(2^{h_i}r_{i+1})}.
\tag{UT-R10.3}
```

Every local correction satisfies

```math
0<\mathcal E_i
<\log_2\left(1+\frac1{r_i}\right)
<\frac1{r_i\ln2}.
\tag{UT-R10.4}
```

Therefore, if $r_k\ge r_0$, $\Delta>0$, and
$r_{\min}=\min_{0\le i<k}r_i$, then

```math
0<\Delta\le\mathcal E
<\frac{k}{r_{\min}\ln2}.
\tag{UT-R10.5}
```

The middle inequality is strict when $r_k>r_0$. Applying UT-S2 to

```math
\Delta\ln2=N\ln2-P\ln3
```

with coefficient height $N$ gives

```math
\boxed{
N^{-13.3}
\le\Delta\ln2
<\frac{k}{r_{\min}},
\qquad
r_{\min}<kN^{13.3}.
}
\tag{UT-R10.6}
```

On a suffix-ladder segment, $r_{\min}=m$, $r_k>r_0$, and
$k\le N/2$, so any positive-$D$ ladder segment also obeys

```math
m<\frac12N^{14.3}.
\tag{UT-R10.7}
```

**Proof.** The alignment is the direct positive specialization of SDP-R11a.
From (UT-R10.1), direct cancellation gives

```math
\frac{r_{i+1}}{r_i}
=
\frac{3^{p_i}}{2^{p_i+h_i}}
\frac{1+1/r_i}{1+1/(2^{h_i}r_{i+1})}.
```

Multiplication and logarithms prove (UT-R10.2)--(UT-R10.3). Moreover,

```math
2^{h_i}r_{i+1}-r_i=(3^{p_i}-2^{p_i})M_i>0,
```

which proves positivity and the first upper bound in (UT-R10.4); the last is
$\ln(1+y)<y$. Endpoint no-drop in (UT-R10.2) proves (UT-R10.5). The imported
absolute linear-form theorem proves (UT-R10.6). Finally $p_i,h_i\ge1$, so
$N\ge2k$, proving (UT-R10.7). $\square$

**Scope.** UT-R10 does not guarantee $\Delta>0$. Equivalently, it does not
rule out a segment whose every cumulative bare skeleton remains expanding.

### UT-R11 — Complete Positive-Denominator One-Block Descent

**Status: Computer-assisted proved by the imported absolute two-log bound
UT-S2, an analytic finite reduction, and exact integer enumeration.**

For a single $\Psi_+$ block, let

```math
r=2^pM-1,
\qquad
r'=\frac{3^pM-1}{2^h},
\qquad
D_{p,h}=2^{p+h}-3^p,
```

where $p,h>0$ and $M$ is positive and odd. If
$D_{p,h}>0$ and $r'\ge r$, then

```math
\boxed{(p,h,M,r,r')=(1,1,1,1,1).}
\tag{UT-R11.1}
```

Consequently every $r>1$ satisfies

```math
\boxed{
D_{p,h}>0
\quad\Longrightarrow\quad
\Psi_+(r)<r.
}
\tag{UT-R11.2}
```

Equivalently, every nondecreasing one-block transition from $r>1$ is bare
expanding:

```math
3^p>2^{p+h},
\qquad
h<p\log_2\frac32.
\tag{UT-R11.3}
```

**Analytic reduction.** Rearranging $r'\ge r$ gives the exact necessary gate

```math
D_{p,h}M\le2^h-1.
\tag{UT-R11.4}
```

Positive $D_{p,h}$ implies $h>p\log_2(3/2)$. Since $M\ge1$, (UT-R11.4)
also gives

```math
3^p\ge2^h(2^p-1)+1,
```

and hence

```math
h<p\log_2\frac32-\log_2(1-2^{-p})
\le p\log_2\frac32+1.
```

Thus

```math
h=\left\lceil p\log_2\frac32\right\rceil.
\tag{UT-R11.5}
```

Put $N=p+h$ and

```math
\eta=N\ln2-p\ln3
=(h-p\log_2(3/2))\ln2.
```

By (UT-R11.5), $0<\eta<\ln2<1$. UT-S2 gives
$\eta\ge N^{-13.3}$, while
$1-e^{-\eta}\ge\eta/2$. Therefore

```math
\frac12N^{-13.3}2^N
\le D_{p,h}<2^h,
```

so

```math
2^p<2N^{13.3}\le2(2p)^{13.3}.
\tag{UT-R11.6}
```

At $p=128$, the right side equals
$2(256)^{13.3}=2^{107.4}<2^{128}$. The ratio of the left side to the right
side is increasing for real $p\ge128$, since its logarithmic derivative is
$\ln2-13.3/p>0$. Therefore every candidate has

```math
\boxed{p\le127.}
\tag{UT-R11.7}
```

**Finite certificate.** The exact checker was conservatively run for every
$1\le p\le199$, covering the analytic domain and $72$ additional exponent
rows. For each $p$, it computes
the height in (UT-R11.5), the integer gate

```math
1\le M\le
\left\lfloor\frac{2^h-1}{2^{p+h}-3^p}\right\rfloor,
```

and checks every allowed odd $M$ against the exact valuation and state
inequality. The 199 completed exponent rows leave only $M=1$ at $p=h=1$.

- tool:
  [`tools/probe_syracuse_one_block_classifier.py`](../../../tools/probe_syracuse_one_block_classifier.py)
- focused checker tests:
  [`tests/test_probe_syracuse_one_block_classifier.py`](../../../tests/test_probe_syracuse_one_block_classifier.py)
- command:

  ```bash
  uv run python tools/probe_syracuse_one_block_classifier.py --max-p 199 --output-prefix working_data/unbounded_trajectories/syracuse_one_block_p199_20260801
  ```

- exact exponent rows:
  [`syracuse_one_block_p199_20260801_rows.csv`](../../../working_data/unbounded_trajectories/syracuse_one_block_p199_20260801_rows.csv),
  SHA-256
  `5d6431f384b608c4c41b4f550126e5950f81ccf927404856abfd2495bc9a477e`
- exact solution row:
  [`syracuse_one_block_p199_20260801_solutions.csv`](../../../working_data/unbounded_trajectories/syracuse_one_block_p199_20260801_solutions.csv),
  SHA-256
  `380b1ded9b2cfb6967c902268fec7c2fd5fc95a6ca5fcb07aada1a5047e2a663`

All arithmetic is Python arbitrary-precision integer arithmetic. The finite
certificate alone claims nothing outside $p\le199$; uniformity follows from
the sharper analytic reduction (UT-R11.7).

## 8. Open Descent Chains And The IA Boundary

### UT-R12 — Open-Chain Smith Form, Endpoint Charge, And Two-Sided CRT

**Status: Proved.**

For $k$ positive descent blocks, form the $k\times(k+1)$ path matrix whose
$i$-th row has $-3^{p_i}$ in column $i$ and $2^{p_i+h_i}$ in column $i+1$.
It has full row rank and rectangular Smith form

```math
\boxed{\operatorname{diag}(1,\ldots,1).}
\tag{UT-R12.1}
```

**Proof.** Deleting the first column gives a maximal minor that is a power of
two; deleting the last gives one that is a power of three. Their gcd is one.
The product of the Smith invariant factors is the gcd of all maximal minors,
so every invariant factor is one. $\square$

Thus an open descent chain has no cokernel obstruction. The determinant
$D=2^n-3^u$ and cyclic torsion $\mathbb Z/D\mathbb Z$ appear only after the
last endpoint is identified with the first.

For the physical word, UT-R1 gives the exact endpoint-charge identity

```math
\boxed{
\rho(w)=Dx_0+2^n(x_n-x_0).
}
\tag{UT-R12.2}
```

Since $D$ is odd,

```math
\boxed{
D\mid\rho(w)
\quad\Longleftrightarrow\quad
D\mid(x_n-x_0).
}
\tag{UT-R12.3}
```

Therefore a cyclic IA obstruction vanishes on an open trajectory segment only
when the endpoint displacement vanishes modulo $D$. Universal nonvanishing of
the cyclic obstruction would not by itself force descent. In fact, on the
first-crossing top row, UT-R9 and CC-R11 give

```math
H_{\mathrm{orb}}+1
<2^{\beta_{\mathrm{rec}}n}(0.211n^{14.3}+1),
\qquad
D>10^{-3}n^{-13.3}2^n.
```

Since $\beta_{\mathrm{rec}}<1$, exponential dominance gives an effective
onset after which $H_{\mathrm{orb}}<D$. A rising first-crossing segment there
has $0<x_n-x_0<H_{\mathrm{orb}}<D$, so its cyclic obstruction is
automatically nonzero.

#### Two-sided descent CRT

Put $W_j=(r_j+1)/2$. Exact composition of a backward block ending at $W_j$
and a forward block beginning there has the form

```math
2^{N_-}W_j-3^{P_-}W_{j-a}=Q_-,
```

```math
2^{N_+}W_{j+b}-3^{P_+}W_j=Q_+,
```

where the displayed block words determine $N_\pm,P_\pm,Q_\pm$. Therefore

```math
W_j\equiv2^{-N_-}Q_-\pmod{3^{P_-}},
```

```math
W_j\equiv-3^{-P_+}Q_+\pmod{2^{N_+}}.
```

The centered two-sided descent word pins $W_j$ modulo

```math
\boxed{2^{N_+}3^{P_-}.}
\tag{UT-R12.4}
```

If $0<W_j<2^{N_+}3^{P_-}$, the certificate determines $W_j$ exactly. Equal
centered certificates that resolve two states therefore force exact state
repetition, not merely agreement in a few low bits.

## 9. Exact Consequences And Open Boundary

The established structure reduces a hypothetical unbounded trajectory to the
following exact alternatives:

1. its suffix-minimum ladder has no positive-denominator prefix, so it obeys
   the infinite supercritical ballot condition (UT-R9.3); or
2. its first positive-denominator prefix is a very long, near-resonant top-row
   rational shadow satisfying UT-R8--UT-R9, with pairwise distinct resolved
   factors and a nonzero bridge beyond the effective complexity onset.

UT-R11 eliminates every nontrivial single-block subcritical climb. The
remaining positive-$D$ or subcritical climb mechanism is necessarily
multi-block; a one-block bare-expanding climb is not excluded.

The principal open claims are:

| ID | Exact unresolved statement |
|---|---|
| UT-O1 | Exclude an infinite future-minimum tail satisfying $u_t>t/\lambda_3$ at every prefix. |
| UT-O2 | Prove that every multi-block no-drop $\Psi_+$ prefix eventually has positive total $\Delta$, or otherwise control a state-dependent correction rescue. |
| UT-O3 | Quantify the gap below $M(n,u)$ forced by pairwise distinct length-$B$ factors. |
| UT-O4 | Convert factor injectivity into a bridge-support, coarea, or SDP semimodule lower bound contradicting UT-R8.7. |
| UT-O5 | Manufacture endpoint-charge zero, $D\mid(x_n-x_0)$, or direct descent; cyclic IA nonvanishing alone does neither. |
| UT-O6 | Extend the SDP tight-ray theorem from $M=1$ to generalized rays $2^pM-1$ with controlled quotient $M$. |

No result in this file proves that every positive Collatz trajectory is
bounded.

## 10. Source Map

| Result | Dependencies |
|---|---|
| UT-R1--UT-R4 | Elementary affine composition and order algebra |
| UT-R5 | SP-R1 |
| UT-R6--UT-R7 | Well-ordering, deterministic dynamics, and UT-R1 |
| UT-R8 | UT-R1, AB-R8, CB-R1--CB-R3, CC-R11, CRF-R3, CRF-R6, CRF-R7, CRF-R14 |
| UT-R9 | UT-R5--UT-R8 and SP-R1--SP-R3 |
| UT-R10 | SDP-R11--SDP-R11a and UT-S2, Proposition 31 |
| UT-R11 | UT-S2, Proposition 31 and the exact finite classifier named in the result |
| UT-R12 | Elementary Smith-minor arithmetic, UT-R1, and exact open block composition |

External bibliographic records and exact locators are in
[`sources.md`](./sources.md). Empirical calibration, including the two-panel
first-descent census, is in
[`unbounded-trajectories-emp-results.md`](./unbounded-trajectories-emp-results.md).
