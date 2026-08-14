# Unbounded Trajectories — Results

Date: 2026-08-02

Last updated: 2026-08-12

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

Namespace: canonical exact result codes are `UT-R1`--`UT-R31`. The former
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

8. CRF-R6, CRF-R10, and CRF-R47 give the exact legal maximum-rooted
   bridge language, direct mechanical-floor envelope, and coprime Knight
   Laurent section.
9. SDP-R18g.1--SDP-R18g.4 and SDN-R3a.5--SDN-R3a.7 give, without any
   closure or divisibility hypothesis, the positive row-weight lift of
   mechanical rooted loss. SDP-R18h is imported only on its stated coprime
   no-wrap domain.
10. The arithmetic-ground argument of SDP-R18j.3, the positive-filter
    valuation argument of SDP-R18k, and the bottom-predecessor argument of
    SDP-R18l.7--SDP-R18l.8 are closure-free. Their cycle-facing atom and
    support-floor conclusions are not imported.
11. SDN-R3b.5, SDN-R3c, SDN-R7a.1/IA-R3.29, and SDN-R7d contain
    respectively an unconditional bottom-seam-antichain exclusion, a
    positive seam-mass budget, the mechanical cofactor factorization, and a
    prefix-local seam-carry identity. Only those closure-free parts are
    imported; the cofactor-admissible SDN-R7c oscillation floor is not.
12. The local positive-filter valuations of SDN-R7f and the temporal
    predecessor/classification arguments of SDN-R7g do not require full-zero
    content. Their fixed-charge forms are proved locally below. SDN-R7e's
    cofactor content and the principal SDN-R7h--SDN-R7i conclusions remain
    full-zero statements and are not imported.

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

## 9. Charged First-Crossing SDP Structure

Throughout this section, put

```math
U_t=\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
a_t=U_{t+1}-U_t
\quad(0\le t<u).
```

Thus $(a_t)$ is the mechanical gap-increment word. For a legal bridge $L$,
$I(L)$ denotes its positive cell ideal in the coprime SDP model or its typed
sheet ideal in the noncoprime lift, according to the stated result scope.

### UT-R13 — Open Loss Balance, Physical Rung, And Row Budget

**Status: Proved, using the closure-free positive lifts in SDP-R18g and
SDN-R3a.**

Let $m$ be a suffix-minimum root on the hypothetical orbit of UT-R6. Let
$n$ be the first time for which $D=2^n-3^u>0$, and assume that the endpoint
rises. Put

```math
e=x_n-m>0,
\qquad
z=n-u,
\qquad
\varepsilon=\varepsilon_{n,u}=n-u\lambda_3.
```

By UT-R9,

```math
n=\lceil u\lambda_3\rceil,
\qquad
0<\varepsilon<1,
\qquad
0<z<u.
```

The initial phase is the unique minimum of the rational shadow. Indeed, for
every $0<t<n$, first-crossing minimality gives $D_t<0$, and hence

```math
2^t(X_t-X_0)=\rho_t-D_tX_0>0.
\tag{UT-R13.1}
```

Equivalently, the initial odd-step root is the unique maximum-walk root of
its gap word. Let $L$ be its legal bridge, let
$M_{u,z}=Dm_A$ be the rooted mechanical trough numerator, and put

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=M_{u,z}-\rho(w).
```

For a coprime row write $W_{\mathrm{row}}=W_+$, and for a noncoprime row
write $W_{\mathrm{row}}=W_+^{\mathrm{sh}}$. The closure-free parts of
SDP-R18g and SDN-R3a give

```math
W_{\mathrm{row}}(I(L))
=6\Delta_{\mathrm{AB}}^{\mathrm{root}}(L),
\qquad
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\in4\mathbb Z_{\ge0}.
\tag{UT-R13.2}
```

The endpoint identity $\rho(w)=Dm+2^ne$ therefore gives the exact open loss
balance

```math
\boxed{
m_A-m
=
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D
+\frac{2^ne}D.}
\tag{UT-R13.3}
```

This is an equality at the physical first-crossing root, not merely the
open-shadow inequality UT-R8.6.

The word begins with two one-bits, because a zero at time two would already
make $D_2>0$. Thus $m\equiv3\pmod4$. Define the arithmetic top

```math
X_\star(n,u)
=
\max\left\{
x\in\mathbb Z_{>0}:
x\equiv3\pmod4,
\quad
Dx<M_{u,z}
\right\},
```

and

```math
W_{\mathrm{ground}}(n,u)
=6\left(M_{u,z}-DX_\star(n,u)\right).
```

The set defining $X_\star$ is nonempty because it contains $m$. Hence

```math
0<W_{\mathrm{ground}}(n,u)\le24D,
\qquad
m=X_\star(n,u)-4\ell_{\mathrm{open}}
```

for a unique $\ell_{\mathrm{open}}\in\mathbb Z_{\ge0}$, and

```math
\boxed{
W_{\mathrm{row}}(I(L))+6\cdot2^ne
=
W_{\mathrm{ground}}(n,u)+24D\ell_{\mathrm{open}}.}
\tag{UT-R13.4}
```

Both weights in (UT-R13.4) are divisible by $24$. With

```math
S_{\mathrm{row}}(I):=\frac{W_{\mathrm{row}}(I)}{24},
\qquad
G_0(n,u):=\frac{W_{\mathrm{ground}}(n,u)}{24},
```

the physical rung identity becomes

```math
\boxed{
S_{\mathrm{row}}(I(L))+2^{n-2}e
=G_0(n,u)+D\ell_{\mathrm{open}}.}
\tag{UT-R13.4a}
```

On a coprime row, the closure-free arithmetic part of SDP-R18j also gives

```math
\boxed{
1\le G_0(n,u)\le D-1,
\qquad
\gcd(G_0(n,u),D)=1.}
\tag{UT-R13.4b}
```

This primitivity concerns the arithmetic zero-charge ground residue. It does
not turn the endpoint-charged physical profile into a full-zero cycle.

Consequently,

```math
\boxed{
\ell_{\mathrm{open}}
\ge
\left\lceil\frac{2^ne}{4D}\right\rceil-1.}
\tag{UT-R13.5}
```

If $\ell_{\mathrm{open}}=0$, then necessarily

```math
e=1,
\qquad
\frac D{2^n}\ge\frac14,
\qquad
\varepsilon\ge\log_2\frac43.
\tag{UT-R13.6}
```

Finally, the direct mechanical envelope gives a charged row budget. Since

```math
\frac D{2^n}=1-2^{-\varepsilon},
```

equations (UT-R13.2)--(UT-R13.3) and CRF-R10 imply

```math
\begin{aligned}
\frac D{2^n}m
+e
+\frac{W_{\mathrm{row}}(I(L))}{6\cdot2^n}
&=
\frac D{2^n}m_A\\
&\le
\frac{1-2^{-\varepsilon}}
{3(2^{\varepsilon/u}-1)}\\
&=
\frac13\sum_{k=1}^u2^{-k\varepsilon/u}
<\frac u3.
\end{aligned}
\tag{UT-R13.7}
```

In particular,

```math
\boxed{e<\frac u3.}
\tag{UT-R13.8}
```

Thus a rising first crossing has $u\ge4$ and $n\ge7$, sharpening the small
length exclusion in UT-R9.

The integer endpoint slack $u-3e$ also satisfies

```math
\boxed{
u-3e
>
3\frac D{2^n}m
>
0.003\,m n^{-13.3}.}
\tag{UT-R13.9}
```

The last inequality uses CC-R11. Thus an endpoint rise close to its maximal
value $u/3$ forces a correspondingly long row relative to the start.

**Proof.** Equation (UT-R13.1) proves the unique-shadow-minimum statement.
Writing the rooted word as

```math
1\,0^{\gamma_0}1\,0^{\gamma_1}\cdots1\,0^{\gamma_{u-1}}
```

and $P(t)=\sum_{i<t}\gamma_i$, every proper completed block satisfies

```math
2^{t+P(t)}<3^t,
```

so $P(t)<t(\lambda_3-1)<tz/u$. This is exactly the strict
maximum-walk rooting behind the legal bridge $L$. The rooted-loss identity
then proves (UT-R13.2), while UT-R12.2 proves (UT-R13.3). The mod-$4$
statement and arithmetic definition of $X_\star$ give (UT-R13.4).
Division by $24$ gives (UT-R13.4a). On a coprime row, SDP-R18j.3 proves
(UT-R13.4b) from the unit mechanical residue; that argument does not use a
decoded cycle profile.
Dropping the nonnegative row weight and using
$W_{\mathrm{ground}}\le24D$ proves (UT-R13.5)--(UT-R13.6).
The geometric-sum identity in (UT-R13.7) is

```math
\frac{1-2^{-\varepsilon}}{2^{\varepsilon/u}-1}
=
\sum_{k=1}^u2^{-k\varepsilon/u}.
```

Every summand is strictly below one, proving (UT-R13.7)--(UT-R13.8).
Multiplying (UT-R13.7) by three, dropping the nonnegative row weight, and
using the CC-R11 bound $D/2^n>10^{-3}n^{-13.3}$ proves (UT-R13.9).
$\square$

### UT-R14 — Fixed-Charge Loss Ladder And No-Wrap Trichotomy

**Status: Proved. The fixed-charge ladder holds on every positive row in the
typed SDP/SDN positive lift. The no-wrap trichotomy is proved only on the
coprime SDP-R18h domain.**

Fix a positive row with $u\ge2$, $2\le z<u$, and $D>1$, and a nonempty
residue fiber of nonzero legal profiles.
For a profile $L$, put

```math
c=[\rho(L)]_D,
\qquad
q_c(L)=\frac{\rho(L)-c}{D}\in\mathbb Z_{\ge0}.
```

Because $\rho(L)\equiv3D\pmod4$, the quotients $q_c(L)$ in one fixed
charge fiber occupy one residue class modulo four. Let $q_{\star,c}$ be the
largest integer in that class satisfying

```math
Dq_{\star,c}+c<M_{u,z},
```

and define

```math
\Delta_{\mathrm{ground},c}
=M_{u,z}-(Dq_{\star,c}+c),
\qquad
W_{\mathrm{ground},c}=6\Delta_{\mathrm{ground},c}.
```

Then

```math
0<\Delta_{\mathrm{ground},c}\le4D,
```

and every legal profile in the fiber has a unique charged level
$j_c(L)\in\mathbb Z_{\ge0}$ with

```math
\boxed{
\begin{aligned}
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
&=\Delta_{\mathrm{ground},c}+4Dj_c(L),\\
W_{\mathrm{row}}(I(L))
&=W_{\mathrm{ground},c}+24Dj_c(L),\\
q_c(L)&=q_{\star,c}-4j_c(L).
\end{aligned}}
\tag{UT-R14.1}
```

Each charged rung contains at most one rooted profile. Moreover, a proper
nonzero neutral child exists exactly when there is a contained lower charged
rung:

```math
\boxed{
\exists\,0<L'<L\text{ with }I(L')\subsetneq I(L)
\text{ and neutral }I(L)\setminus I(L')
}
```

if and only if

```math
\boxed{
\exists\,i<j_c(L):
q_c(L')=q_c(L)+4(j_c(L)-i),
\quad
I(L')\subsetneq I(L).}
\tag{UT-R14.2}
```

This is the charged analogue of the full-zero loss ladder. It does not
require $D\mid\rho(L)$.

For the physical endpoint rise $e$ in UT-R13, the same ladder has a more
direct form. Define

```math
X_{\star,e}(n,u)
=
\max\left\{
x\in\mathbb Z_{>0}:
x\equiv3\pmod4,
\quad
Dx+2^ne<M_{u,z}
\right\},
```

```math
\Delta_{\mathrm{ground},e}
=M_{u,z}-2^ne-DX_{\star,e}(n,u).
```

Then

```math
0<\Delta_{\mathrm{ground},e}\le4D,
```

and the actual start and loss satisfy

```math
\boxed{
\begin{aligned}
m&=X_{\star,e}(n,u)-4j_e,\\
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
&=\Delta_{\mathrm{ground},e}+4Dj_e,\\
W_{\mathrm{row}}(I(L))
&=6\Delta_{\mathrm{ground},e}+24Dj_e
\end{aligned}}
\tag{UT-R14.2a}
```

for a unique $j_e\ge0$. This is the specialization of (UT-R14.1) to
$c=[2^ne]_D$; in particular $j_e=j_c(L)$. A neutral child lowers $j_e$ and,
as UT-R15 proves, preserves the exact integer rise $e$, not merely its
residue modulo $D$. If the mechanical zero bridge shares the charge, it is a
separate virtual lower rung described in UT-R19.5.

On a coprime first-crossing row, the bottom-gap weight estimate used by
SDP-R18h combines with the open budget even without a no-wrap hypothesis:

```math
\boxed{
b_{\min}(I)
<
2^{1+z/u+\varepsilon}(u-3e)
<
8(u-3e).}
\tag{UT-R14.2b}
```

Indeed, every bottom gap contributes more than
$2^n/[6\cdot2^{z/u+\varepsilon}]$ to the rooted loss, while
(UT-R13.7) gives

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
<\frac{u-3e}{3}2^n.
```

Now assume the first-crossing row of UT-R13 is coprime and $L\ne0$. Let
$w_{\min}(I)$ be the minimum positive weight among the bottom gaps
$\operatorname{Min}_{\Gamma}(I)$, and let

```math
b_{\min}(I)=|\operatorname{Min}_{\Gamma}(I)|.
```

If

```math
W_+(I)-w_{\min}(I)<24D,
\tag{UT-R14.3}
```

then the proof of SDP-R18h applies unchanged to the charged ladder. If
$b_{\min}(I)\ge2$, it gives

```math
j_c(L)\in\{0,1\},
\tag{UT-R14.4}
```

and

```math
2^\varepsilon-1
>
\frac{b_{\min}(I)2^{-z/u}}{24(j_c(L)+1)}.
\tag{UT-R14.5}
```

Therefore every such first-crossing profile lies in exactly one of the
following three classes:

1. **wrap:**
   $W_+(I)-w_{\min}(I)\ge24D$;
2. **one bottom gap:** (UT-R14.3) holds and $b_{\min}(I)=1$;
3. **exceptional multi-bottom no-wrap:** (UT-R14.3) holds,
   $b_{\min}(I)\ge2$, $j_c(L)\in\{0,1\}$, and

   ```math
   \boxed{
   \varepsilon>\log_2\frac{49}{48},
   \qquad
   u>\frac{3m}{49}+3e.}
   \tag{UT-R14.6}
   ```

In particular, if $\varepsilon\le\log_2(49/48)$, every nonzero no-wrap
first-crossing profile has exactly one bottom gap.

Every nonzero no-wrap first-crossing profile has no proper nonzero
same-charge child. Indeed, the removed neutral filter would have weight at
least $24D$, while the retained child contains a bottom cell of weight at
least $w_{\min}(I)$. This contradicts (UT-R14.3).

**Proof.** Fixed charge and (UT-R13.2) make any two losses in the fiber
congruent modulo both $D$ and $4$, hence modulo $4D$. Maximality of
$q_{\star,c}$ leaves a ground remainder in $(0,4D]$, proving
(UT-R14.1). Fixed-numerator decoding proves rung uniqueness. The positive
filter lift says that a neutral filter has weight $24kD$; subtracting it
changes the loss by $4kD$, proving (UT-R14.2).

For the no-wrap part, every bottom weight exceeds $W_+(I)-24D$. Summing
over the bottom gaps and inserting (UT-R14.1) gives (UT-R14.4), exactly as
in SDP-R18h. Its bottom-gap weight estimate uses only the level upper bound
$\Delta_{\mathrm{AB}}^{\mathrm{root}}\le4D(j_c+1)$ and proves
(UT-R14.5). If $b_{\min}\ge2$ and $j_c\le1$, then

```math
2^\varepsilon-1>\frac1{48},
```

which is the first inequality in (UT-R14.6). It implies
$D/2^n=1-2^{-\varepsilon}>1/49$. Combining this with (UT-R13.7) gives

```math
\frac u3>\frac D{2^n}m+e>\frac m{49}+e,
```

which proves the second inequality. $\square$

**Scope.** The fixed-charge ladder is all-row. The bottom-gap and no-wrap
argument has not been promoted to arbitrary noncoprime sheet profiles; mixed
seam--interior geometry remains a separate debt.

### UT-R15 — Inhomogeneous Knight Equation, Filter Translation, And Ballot Barrier

**Status: Proved on coprime first-crossing rows.**

Retain the coprime first-crossing bridge $L$ of UT-R13 and let $\gamma$ be
the canonical Knight unit, so

```math
\gamma^u=2,
\qquad
\gamma^n=3
\pmod D.
```

CRF-R47 and the open endpoint charge give the inhomogeneous equations

```math
\boxed{
\mathcal P_L(\gamma)\equiv3e\pmod D,}
\tag{UT-R15.1}
```

and, with $\theta_{\mathrm K}=\gamma^{-1}$,

```math
\boxed{
C_L(\theta_{\mathrm K})
\equiv
6e(1-\theta_{\mathrm K})
\pmod D.}
\tag{UT-R15.2}
```

Thus the open path does not lose the SDP arithmetic; it moves from the zero
fiber to an explicit endpoint-charge fiber.

The same charge has an exact sparse boundary form. Let $M(L)$ be the maximum
Knight-order bridge height and let $Q_L^\partial$ be the CBR-R2 canonical
boundary polynomial. CBR-R2.14 and (UT-R15.1) give

```math
\boxed{
Q_L^\partial(\gamma)
\equiv
3\cdot2^{M(L)+1}e(1-\gamma^{-1})
\pmod D,}
\tag{UT-R15.2a}
```

or equivalently

```math
\boxed{
\gamma Q_L^\partial(\gamma)
-3\cdot2^{M(L)+1}e(\gamma-1)
\equiv0
\pmod D.}
\tag{UT-R15.2b}
```

Endpoint charge therefore adds only two signed boundary tokens. In the
height-one consecutive-core normalization

```math
Q_{m,\ell}(X)=2+X^m-X^{m+\ell},
```

the exact charged polynomial is

```math
\boxed{
XQ_{m,\ell}(X)-12e(X-1).}
\tag{UT-R15.2c}
```

Its value at $\gamma$ must vanish modulo $D$. This identifies the precise
inhomogeneous replacement needed for SDP-R18i; the existing zero-target
resultant does not apply unchanged.

There is also an exact dynamical meaning for charged-rung descent. Suppose
$L'<L$ is legal and the removed upper filter

```math
F=I(L)\setminus I(L')
```

is neutral, with

```math
W_+(F)=24kD,
\qquad
k\ge1.
```

Then

```math
\rho(L')=\rho(L)+4kD.
\tag{UT-R15.3}
```

The unique parity-cylinder residue satisfies

```math
R(v)\equiv-3^{-u}\rho(v)\pmod{2^n}.
```

Since $D\equiv-3^u\pmod{2^n}$, (UT-R15.3) gives

```math
R(L')\equiv R(L)+4k\pmod{2^n}.
\tag{UT-R15.4}
```

Consequently $m+4k$ realizes the child word, and its endpoint is translated
by exactly the same amount:

```math
\boxed{
T_{L'}(m+4k)=m+4k+e.}
\tag{UT-R15.5}
```

It remains to decide whether the translated child still has its first
positive denominator at the final time. This has an exact height criterion.
Define the ballot barrier

```math
\mathcal B_{\mathrm{bal}}(n,u)
=
\left\{
1\le t<u:
\left\{\frac{tz}{u}\right\}
\le
\frac{t\varepsilon}{u}
\right\}.
\tag{UT-R15.6}
```

Then a legal bridge $K$ on the first-crossing row has no positive-denominator
proper prefix if and only if

```math
\boxed{
K_t\ge1
\qquad
(t\in\mathcal B_{\mathrm{bal}}(n,u)).}
\tag{UT-R15.7}
```

Therefore a neutral filter is **ballot-safe** precisely when its child
retains every height-one cell indexed by $\mathcal B_{\mathrm{bal}}$.
A ballot-safe child gives another rising first-crossing segment with the same
endpoint rise $e$ and start translated by $4k$. A non-ballot-safe child
exposes an earlier positive-denominator prefix.

**Proof.** UT-R12.2 gives
$\rho(L)\equiv2^ne\pmod D$. CRF-R47 gives

```math
\rho(L)
\equiv
\gamma^{n(u-1)}\mathcal P_L(\gamma)
=3^{u-1}\mathcal P_L(\gamma)
\pmod D.
```

Since $2^n\equiv3^u\pmod D$, division by $3^{u-1}$ proves
(UT-R15.1). SDP-R18.2 and SDP-R18.9 give

```math
\operatorname{Core}_{\mathrm{desc}}(L;\gamma)
=(\gamma-1)\mathcal P_L(\gamma),
```

```math
C_L(\gamma^{-1})
=\gamma^{u-1}\operatorname{Core}_{\mathrm{desc}}(L;\gamma),
```

and $\gamma^{u-1}=2\gamma^{-1}$, proving (UT-R15.2).

The filter identity and UT-R13.2 prove (UT-R15.3). The cylinder congruence
then proves (UT-R15.4), and substitution in the affine endpoint identity
proves (UT-R15.5).

Finally, write the gap-prefix count of $K$ as

```math
P_K(t)=\left\lfloor\frac{tz}{u}\right\rfloor-K_t.
```

The last prefix with $t$ one-bits has negative denominator exactly when

```math
t+P_K(t)<t\lambda_3,
```

or equivalently

```math
K_t>
\frac{t\varepsilon}{u}
-\left\{\frac{tz}{u}\right\}.
```

The right side lies in $(-1,1)$. Since $K_t$ is a nonnegative integer, this
is precisely (UT-R15.7). Earlier prefixes inside the same zero gap contain
fewer zeros and are more supercritical, so checking these completed blocks
is sufficient. $\square$

**Scope.** Translation preserves the row, endpoint rise, and exact cylinder,
but it does not by itself preserve a suffix-minimum tail or unboundedness.
That missing dynamical connector is an open theorem interface.

### UT-R16 — Exact Quarter-Cut No-Lift Contact

**Status: Proved.**

Retain a first-crossing word $w$ from $m$ to $m+e$ as in UT-R13, and assume
$n\ge505$. Put

```math
B=\left\lceil\frac n4\right\rceil,
\qquad
w=UV,
\qquad
|U|=B.
```

For the mixed-radix cylinder pair
$\mathcal C(W)=(R(W),H(W))$ of CRF-R24, one has

```math
\boxed{
\mathcal C(w)=(m,m+e),}
\tag{UT-R16.1}
```

and the quarter cut factors with both composition lifts equal to zero:

```math
\boxed{
\mathcal C(U)=(m,x_B),
\qquad
\mathcal C(V)=(x_B,m+e).}
\tag{UT-R16.2}
```

In particular,

```math
\boxed{H(U)=R(V)=x_B,}
\tag{UT-R16.3}
```

and the exact endpoint gap satisfies

```math
0<H(w)-R(w)=e<\frac u3.
\tag{UT-R16.4}
```

Thus the quarter-cut suffix pin in UT-R9 is an exact two-sided no-lift
contact, not merely a dyadic congruence.

**Proof.** UT-R9 gives

```math
m<0.211n^{14.3}<2^{n/4}\le2^B.
```

Since $m$ realizes $w$, it is therefore the least cylinder representative
of both $w$ and its prefix $U$. Hence

```math
R(w)=R(U)=m,
\qquad
H(w)=m+e,
\qquad
H(U)=x_B.
```

UT-R9.7 gives $x_B=R(V)$. In the CRF-R24 composition formulas, the equality
$H(U)=R(V)$ forces both lift quotients $a=b=0$. Traversing $V$ then gives
$H(V)=m+e$, proving (UT-R16.1)--(UT-R16.3). Equation (UT-R16.4) is
UT-R13.8. $\square$

### UT-R17 — Suffix-Minimum Four-Adic Sieve

**Status: Proved.**

Let $r>1$ be any suffix minimum on the least-unbounded ladder of UT-R6, and
write its first positive Syracuse block as

```math
r=2^pM-1,
\qquad
r'=\Psi_+(r)=\frac{3^pM-1}{2^h},
```

with $M$ odd. Then

```math
\boxed{
r'>r,
\qquad
3^p>2^{p+h},
\qquad
1\le h<p\log_2\frac32.}
\tag{UT-R17.1}
```

In particular,

```math
\boxed{
p\ge2,
\qquad
r\equiv3\pmod4.}
\tag{UT-R17.2}
```

Every suffix-minimum increment is therefore a positive multiple of four.
The odd quotient also obeys the exact local sieve

```math
\boxed{
M
\equiv
3^{-p}(1+2^h)
\pmod{2^{h+1}}.}
\tag{UT-R17.3}
```

**Proof.** Every future state after a suffix minimum is strictly larger than
that minimum, so $r'>r$. UT-R11 says that a positive-denominator one-block
transition from $r>1$ must instead descend. Hence its bare denominator is
negative, which is exactly the middle two inequalities in (UT-R17.1).
Since $h\ge1$, they force $p\ge2$, and $2^p\mid r+1$ gives
$r\equiv3\pmod4$. The same congruence for every ladder point makes their
differences multiples of four. Finally, exact valuation $h$ says

```math
3^pM-1\equiv2^h\pmod{2^{h+1}},
```

and inversion of the odd unit $3^p$ proves (UT-R17.3). $\square$

### UT-R18 — Endpoint-Charge Torsion Order

**Status: Proved.**

For the first-crossing segment of UT-R13,

```math
\boxed{
\gcd(D,\rho(w))=\gcd(D,e).}
\tag{UT-R18.1}
```

Consequently the endpoint-charge class $[\rho(w)]\in\mathbb Z/D\mathbb Z$
has additive order

```math
\boxed{
\operatorname{ord}_D[\rho(w)]
=
\frac D{\gcd(D,e)}
>
\frac{3D}{u}.}
\tag{UT-R18.2}
```

On a coprime row, the inhomogeneous flat-core target in UT-R15.2 has the
same order. Thus the only prime-power torsion on which the open target loses
primitivity is the part shared by $D$ and the small endpoint rise $e$.

**Proof.** UT-R12.2 gives

```math
\rho(w)=Dm+2^ne.
```

Because $D$ is odd, $2^n$ is a unit modulo $D$, proving (UT-R18.1) and the
order formula. UT-R13.8 gives
$\gcd(D,e)\le e<u/3$, proving the strict lower bound. In UT-R15.2, both
$6$ and $1-\theta_{\mathrm K}$ are units modulo $D$, so multiplication by
$6(1-\theta_{\mathrm K})$ preserves additive order. $\square$

### UT-R19 — Charged Ground Residue, Phase Pin, And Atom Threshold

**Status: Proved on coprime first-crossing rows. This is the fixed-charge,
closure-free specialization of the positive mass argument in SDP-R18j.**

Retain the fixed-rise ladder of UT-R14 and put

```math
S_+(I):=\frac{W_+(I)}{24}
=\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}4,
\qquad
G_e:=\frac{\Delta_{\mathrm{ground},e}}4.
```

Then

```math
\boxed{
1\le G_e\le D,
\qquad
S_+(I_j)=G_e+jD
\quad\text{whenever rung }j\text{ decodes}.}
\tag{UT-R19.1}
```

The zero-charge ground is primitive by UT-R13.4b. The exact charged
replacement is

```math
\boxed{
\gcd(G_e,D)
=
\gcd(M_{u,z}-2^ne,D),
\qquad
\gcd\!\left(\gcd(G_e,D),e\right)=1.}
\tag{UT-R19.2}
```

Thus the prime powers responsible for endpoint-target nonprimitivity in
UT-R18 are disjoint from those responsible for charged-ground
nonprimitivity.

Every decoded rung has the same gcd type:

```math
\boxed{
\gcd(G_e+jD,D)=\gcd(G_e,D),
\qquad
\gcd\!\left(\gcd(G_e+jD,D),e\right)=1.}
\tag{UT-R19.2a}
```

If rung $j$ decodes, put

```math
p_j=\min\{t:L_{j,t}>0\},
\qquad
q_j=\max\{t:L_{j,t}>0\}.
```

Its positive expansion pins both temporal ends:

```math
\boxed{
\begin{aligned}
\left\lfloor\frac{p_jn}{u}\right\rfloor
&=\nu_2(G_e+jD)+3,
&a_{p_j-1}&=1,\\
\nu_3(G_e+jD)&\ge u-q_j-1.
\end{aligned}}
\tag{UT-R19.3}
```

The ternary inequality is an equality when the terminal height $L_{j,q_j}$
is odd. In particular,

```math
3\nmid(G_e+jD)
\Longrightarrow
q_j=u-1.
\tag{UT-R19.3a}
```

Failure of either pin excludes decoding of that charged rung before the
remaining profile is reconstructed. The charged-ground pin is the case
$j=0$.

Call a nonzero profile a **charged atom** if it has no proper nonzero legal
subprofile in the same charge fiber. The following are equivalent:

1. every decoded nonzero charged rung $j\ge1$ contains a lower nonzero
   decoded charged rung;
2. every nonzero charged atom lies on rung zero; and
3. every nonzero charged atom $A$ satisfies

   ```math
   \boxed{S_+(A)\le D.}
   \tag{UT-R19.4}
   ```

If $G_e<D$, the last threshold is strict. The exceptional endpoint is

```math
\boxed{
G_e=D
\quad\Longleftrightarrow\quad
2^ne\equiv M_{u,z}\pmod D.}
\tag{UT-R19.5}
```

In that case the mechanical empty ideal shares the charge. If nonzero rung
$j$ decodes, the empty ideal acts as virtual level $-1$, with algebraic skip
$j+1$. This is why a probe that includes the zero bridge must distinguish its
extended ladder from UT-R14's strict nonzero ladder.

By the final conclusion of UT-R14, every nonzero no-wrap first-crossing
profile is a charged atom. This does not assert that it lies on rung zero;
that assertion is one side of the equivalence in (UT-R19.4), not an
unconditional theorem.

**Proof.** UT-R14.2a divided by four proves (UT-R19.1). Modulo $D$,

```math
4G_e\equiv M_{u,z}-2^ne.
```

Since $D$ is odd, this proves the first equality in (UT-R19.2). Any common
prime divisor of $D$, $e$, and $G_e$ would then divide $M_{u,z}$, contrary
to the unit mechanical residue proved in SDP-R18j.3. Adding $jD$ proves
(UT-R19.2a).

At the first occupied phase, the top cell is the unique term of least dyadic
order, so

```math
\nu_2(G_e+jD)=p_j+U_{p_j}-3.
```

This is (UT-R19.3), because
$\lfloor p_jn/u\rfloor=p_j+U_{p_j}$. At the last occupied phase, the
terminal top cell has the least ternary order, which gives the second line;
its coefficient is a ternary unit exactly when the terminal height is odd.
Every nonzero same-charge profile contains a charged atom by finiteness.
Equation (UT-R19.1) places exactly rung zero at normalized mass at most $D$,
proving the atom equivalence and (UT-R19.5). $\square$

### UT-R20 — Charged Comparable-Rung Carry Corridor And Carry Lock

**Status: Proved on coprime first-crossing rows. The entire positive-filter
valuation argument is closure-free; ballot preservation remains a separate
UT-R15 condition.**

Suppose charged rungs $i<j$ are comparable, with child $K$ and parent $L$.
Put

```math
d=j-i,
\qquad
F=I(L)\setminus I(K),
\qquad
S_+(F)=dD,
```

and define

```math
\alpha_t(L)=t+U_t-L_t,
\qquad
p=\min\{t:L_t>K_t\},
\qquad
q=\max\{t:L_t>K_t\}.
```

Then

```math
\boxed{
\nu_2(d)=\alpha_p(L)-2,
\qquad
\nu_3(d)\ge u-q-1.}
\tag{UT-R20.1}
```

The ternary relation is an equality if $L_q-K_q$ is odd. Thus odd $d$
forces

```math
p=2,
\qquad
K_2=0,
\qquad
L_2=1,
\tag{UT-R20.2}
```

while $3\nmid d$ forces $q=u-1$. Every skip prime to six joins both
temporal seams.

With

```math
\lambda=\frac D{3^u}=2^\varepsilon-1,
```

the first-contact cell gives the skip barrier

```math
\boxed{
\operatorname{odd}(d)\lambda
\ge3^{-\nu_2(d)-3},
\qquad
d\ge
\left(\frac1{27\lambda}\right)^{\log_3 2}.}
\tag{UT-R20.3}
```

In particular, adjacent charged-rung comparability requires

```math
\boxed{
\lambda\ge\frac1{27},
\qquad
\varepsilon\ge\log_2\frac{28}{27}.}
\tag{UT-R20.4}
```

Every comparable pair also lies in logarithmic seam windows. With

```math
P(n,u)=1+\frac{250}{3}un^{13.3},
```

one has

```math
\boxed{
p\le2+\log_2P(n,u),
\qquad
q\ge u-1-\log_3P(n,u).}
\tag{UT-R20.5}
```

For the physical parent there is a sharper endpoint-charged bound. If its
neutral child has skip $d$, then UT-R13.7 gives

```math
\boxed{
1\le d
<B_e
:=
\frac{u-3e}{12(1-2^{-\varepsilon})},
\qquad
p\le2+\log_2d,
\qquad
q\ge u-1-\log_3d.}
\tag{UT-R20.6}
```

There is also an exact carry lock. For a parent on charged level $j$, put

```math
r_\star
=\nu_2(S_+(I_j))
=\nu_2(G_e+jD).
```

Every drop to a lower nonzero charged rung is divisible by $2^{r_\star}$.
Hence

```math
\boxed{
j<2^{r_\star}
\Longrightarrow
I_j\text{ contains no lower nonzero charged rung}.}
\tag{UT-R20.7}
```

In the exceptional case $G_e=D$, every decoded nonzero rung $j$ has an
algebraic comparison with
the virtual empty child at level $-1$, with skip $d=j+1$. The corridor
(UT-R20.1)--(UT-R20.4) applies to that comparison. For the decoded ground this
gives $d=1$, hence $p=2$, $q=u-1$, and (UT-R20.4). No such comparison asserts
that the empty child is ballot-safe or itself a first crossing.

**Proof.** The normalized filter mass is $dD$. Its first added top cell is
the unique term of least dyadic order, while its last differing column gives
the least ternary order. This proves (UT-R20.1)--(UT-R20.2). The first cell
is no larger than the whole filter mass, so

```math
\operatorname{odd}(d)D\ge3^{u-1-p}.
```

Use $p\le2+\nu_2(d)$ to obtain (UT-R20.3)--(UT-R20.4). For a parent at
fixed-charge level $j$, the quotient identity

```math
0\le q_c(L)=q_{\star,c}-4j
```

gives

```math
4j\le q_{\star,c}<m_A,
\qquad
d\le j<\frac{250}{3}un^{13.3}<P(n,u).
```

Together with (UT-R20.1), this proves (UT-R20.5). For the physical profile,
$S_+(I)/D<B_e$ by UT-R13.7 and $dD\le S_+(I)$, proving (UT-R20.6).
Finally, every filter cell is divisible by $2^{r_\star}$; $D$ is odd, so
$2^{r_\star}\mid d$. Since a lower nonzero rung has $d\le j$, this proves
(UT-R20.7). $\square$

### UT-R21 — Charged Support Wall And One-Bottom Sparse Reduction

**Status: Proved on coprime first-crossing rows. The cycle-facing support
floor of SDP-R18l is not imported.**

For a charged rung $L_j$, let

```math
\sigma(L_j)=|\{t:L_{j,t}>0\}|.
```

The universal mechanical support wall and UT-R19.1 give

```math
\boxed{
\sigma(L_j)
<48(2^\varepsilon-1)
\left(\frac{G_e}{D}+j\right).}
\tag{UT-R21.1}
```

If the charged ground decodes, then

```math
\boxed{
1\le\sigma(L_0)
<48(2^\varepsilon-1)\frac{G_e}{D}
\le48(2^\varepsilon-1)<48.}
\tag{UT-R21.2}
```

Consequently every decoded charged ground satisfies

```math
\boxed{
\varepsilon>\log_2\frac{49}{48},
\qquad
\sigma(L_0)\le47.}
\tag{UT-R21.2a}
```

To represent a first crossing it must additionally contain the ballot
barrier. Hence

```math
\boxed{
|\mathcal B_{\mathrm{bal}}(n,u)|\le47}
\tag{UT-R21.2b}
```

is necessary for a physical charged-ground crossing. This is a direct
rowwise exclusion test.

The bottom gaps have the exact bridge description

```math
\boxed{
b_{\min}(I(L))
=
\left|
\left\{
1\le t<u:
L_t>0,
\quad
L_{t-1}=0\ \text{or}\ a_{t-1}=1
\right\}
\right|.}
\tag{UT-R21.3}
```

Because $z/u>\log_2(3/2)>1/2$, the mechanical increment word has no
consecutive zeros. Therefore

```math
\boxed{
\sigma(L)\le2b_{\min}(I(L)),
\qquad
b_{\min}(I(L))=1
\Longrightarrow
L=e_p\ \text{or}\ L=e_p+e_{p+1}.}
\tag{UT-R21.4}
```

The singleton has $a_{p-1}=1$; the adjacent two-cell profile additionally
has $a_p=0$. Combining this with UT-R14 gives:

1. every nonzero no-wrap first-crossing profile on charged level $j\ge2$ is
   a singleton or an adjacent two-cell profile;
2. if $\varepsilon\le\log_2(49/48)$, every nonzero no-wrap
   first-crossing profile has one of those two shapes; and
3. any first-crossing profile in either class requires

   ```math
   \mathcal B_{\mathrm{bal}}(n,u)
   \subseteq\{p\}
   \quad\text{or}\quad
   \mathcal B_{\mathrm{bal}}(n,u)
   \subseteq\{p,p+1\}.
   \tag{UT-R21.5}
   ```

For a one-bottom parent on charged level $j$, put
$r_\star=\nu_2(G_e+jD)$. The singleton/adjacent classification shows that
every proper filter leaving a nonempty child has rung drop divisible by
$2^{r_\star+1}$. Hence the strengthened one-bottom carry lock is

```math
\boxed{
j<2^{r_\star+1}
\Longrightarrow
I_j\text{ contains no lower nonzero charged rung}.}
\tag{UT-R21.6}
```

This is the closure-free open replacement for SDP-R18l's cycle-only
higher-rung exclusion: the branch collapses to two sparse charged families,
but UT-R21 alone does not exclude them. UT-R23 below supplies the complete
exclusion.

**Proof.** IA-R2.28 gives

```math
\sigma(L)<12(2^\varepsilon-1)
\frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}D.
```

Insert $\Delta/4=G_e+jD$ to prove (UT-R21.1)--(UT-R21.2). Nonempty support
and integrality give (UT-R21.2a). A first-crossing bridge contains every
ballot-barrier phase, proving (UT-R21.2b). Formula (UT-R21.3) is the
bottom-cell predecessor rule. Any supported phase not
counted there follows a supported phase across a zero increment; the
preceding increment is then one. This injects nonbottom support into bottom
support and proves (UT-R21.4). UT-R14 and UT-R15.7 give the final three
claims. In the two one-bottom shapes, removing a nonempty top filter while
leaving a nonempty child also removes the unique least dyadic cell, so every
remaining filter cell has one additional factor of two. Apply the valuation
argument of UT-R20.7 to prove (UT-R21.6). $\square$

### UT-R22 — Support--Factor Rigidity, Bottom Growth, And No-Wrap Horizon

**Status: Proved on every rising first-crossing row of the hypothetical
least-unbounded ladder. The bottom and no-wrap consequences displayed here
are coprime; the support, endpoint-slack, and rung-level bounds are all-row.**

Let

```math
s=\sigma(L)=|\{t:L_t>0\}|,
\qquad
H_L=\max_tL_t,
```

and define

```math
B_s(n)
=
\left\lceil s+2+14.3\log_2n\right\rceil.
\tag{UT-R22.1}
```

Then every rising first-crossing profile satisfies the exact
support--factor barrier

```math
\boxed{
n\le(2s+2)B_s(n).}
\tag{UT-R22.2}
```

With

```math
A_n=3+14.3\log_2n,
```

this gives the explicit support floor

```math
\boxed{
s>
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{2}.}
\tag{UT-R22.3}
```

On a nonzero coprime first crossing, UT-R14 and UT-R21 therefore give

```math
\boxed{
b_{\min}(I)
>
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{4},}
\tag{UT-R22.4}
```

On every rising first crossing, put $q=D/2^n=1-2^{-\varepsilon}$. The
endpoint slack satisfies the stronger additive bound

```math
\boxed{
u-3e
>
3qm
+
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{8\cdot2^\varepsilon}
>
0.003mn^{-13.3}
+
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{16}.}
\tag{UT-R22.5}
```

If the physical profile occupies fixed-charge level $j$ with normalized
ground mass $0<G_c\le D$, then

```math
\boxed{
j>
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{96(2^\varepsilon-1)}-1.}
\tag{UT-R22.5a}
```

In particular, support, bottom count, and endpoint slack are all
$\Omega(\sqrt n)$ up to the displayed logarithmic correction. These are
open-trajectory conclusions; they do not use SDP-R18l's cycle-only support
floor.

There is also an effective no-wrap horizon:

```math
\boxed{
n\ge65{,}536
\Longrightarrow
\text{every coprime rising first crossing is nonzero, wrap, and on }j\ge2.}
\tag{UT-R22.6}
```

**Proof.** Reaching bridge height $H_L$ from $L_0=0$ requires at least
$H_L$ positive phases, so $H_L\le s$. For a segment of $k$ odd blocks
starting at phase $i$, the gap identity gives

```math
\sum_{t=i}^{i+k-1}\gamma_t
=
\left\lfloor\frac{(i+k)z}{u}\right\rfloor
-\left\lfloor\frac{iz}{u}\right\rfloor
+L_i-L_{i+k}.
```

Since $\lambda_3-1=z/u-\varepsilon/u$, every homogeneous block multiplier
is smaller than $2^{H_L+1}$ and every affine source multiplier is smaller
than $2^{H_L}$. If $Y_i$ denotes an odd-root coordinate of the rational
shadow, summing the affine block sources from the minimum phase gives

```math
Y_i<2^{H_L}(2m_A+u).
```

UT-R8 gives $m_A<0.211n^{14.3}$, and every rising first crossing has
$n\ge5$. Hence every intervening binary shadow phase is smaller than

```math
2^{H_L+1}(2m_A+u)
<2^{H_L+2}n^{14.3}
\le2^{s+2}n^{14.3}
\le2^{B_s(n)}.
\tag{UT-R22.7}
```

UT-R8.2 puts every physical state strictly below its shadow. Thus equal
length-$B_s$ factors would resolve two physical states to the same residue
modulo $2^{B_s}$ and hence to the same state, contrary to UT-R6.

The mechanical one-positions are $t+U_t$, while the bridge positions are
$t+U_t-L_t$. Only the $s$ supported one-positions move, so the candidate and
mechanical words differ in at most $2s$ binary coordinates. At most $2sB_s$
nonwrapping factor starts meet a changed coordinate; every other factor is
one of at most $B_s+1$ mechanical factor types. If $B_s<n$, factor
injectivity therefore gives

```math
n-B_s+1
\le(2s+1)B_s+1,
```

which is (UT-R22.2). If $B_s\ge n$, (UT-R22.2) is immediate. Since
$B_s<s+A_n$, solving

```math
n<2(s+1)(s+A_n)
```

proves (UT-R22.3). The inequality $s\le2b_{\min}(I)$ gives (UT-R22.4).

For the additive slack bound, let
$\Delta=\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)$. Multiplying UT-R13.7 by
three gives

```math
u-3e>3qm+3q\frac\Delta D.
```

The universal support wall is

```math
s<12(2^\varepsilon-1)\frac\Delta D.
```

Since $q=(2^\varepsilon-1)/2^\varepsilon$, the last two displays give

```math
u-3e>3qm+\frac{s}{4\cdot2^\varepsilon}.
```

Combine this with (UT-R22.3), $\varepsilon<1$, and UT-R13.9 to prove
(UT-R22.5). The fixed-charge identity
$\Delta/4=G_c+jD$ and the same support wall give

```math
s<48(2^\varepsilon-1)
\left(\frac{G_c}{D}+j\right).
```

Use (UT-R22.3) and $G_c/D\le1$ to prove (UT-R22.5a).

Finally, a coprime mechanical or no-wrap first crossing has $s\le95$:
one bottom gives $s\le2$, while a multi-bottom no-wrap profile has
$j\in\{0,1\}$ and UT-R21.1 gives $s\le47$ at $j=0$ and $s\le95$ at
$j=1$. Equation (UT-R22.2) would then require

```math
n
\le
192\left\lceil97+14.3\log_2n\right\rceil.
```

At $n=2^{16}$ the right side is at most $192\cdot326<65{,}536$. The
continuous upper envelope
$192(98+14.3\log_2n)$ grows with derivative smaller than one there and
thereafter. The same factor argument excludes every nonzero profile with
$j\le1$, because the universal support wall gives $s<96$ there. This proves
(UT-R22.6). $\square$

### UT-R23 — Complete Coprime One-Bottom First-Crossing Exclusion

**Status: Computer-assisted proved. The analytic tail is proved for all gcd
branches; the one-bottom reduction that invokes it is coprime.**

Every nonzero coprime rising first-crossing profile has at least two bottom
gaps:

```math
\boxed{
b_{\min}(I)\ge2.}
\tag{UT-R23.1}
```

In particular, UT-R14's coprime one-bottom no-wrap branch is empty. The
exclusion itself does not use the no-wrap inequality.

**Analytic tail.** The predecessor classification in SDN-R7g.1--SDN-R7g.2
is charge-free and purely temporal. With ordinary weights on a coprime row
and full-sheet weights otherwise, a bottom is counted exactly when

```math
L_t>0,
\qquad
L_{t-1}=0\ \text{or}\ a_{t-1}=1.
```

Thus a one-bottom support has only one connected component. After its first
phase, any increment $a_{t-1}=1$ would create a second bottom; because the
mechanical word has no consecutive zeros, the component has length at most
two. Legality fixes height one, so the only shapes on every gcd branch are
$L=e_p$ and $L=e_p+e_{p+1}$, with $a_p=0$ in the adjacent case.
Specializing the height proof of UT-R22 gives every physical state the strict
bound

```math
x_t<2^3n^{14.3}.
```

Put

```math
B=\left\lceil3+14.3\log_2n\right\rceil.
\tag{UT-R23.2}
```

The singleton word differs from the mechanical word in exactly two adjacent
binary positions. The adjacent one-bottom word moves one zero across two
consecutive one-bits and differs in exactly two positions at distance two.
Thus at most $B+2$ factor starts meet a changed position, while the remaining
factors have at most $B+1$ mechanical types. UT-R9 factor injectivity forces

```math
n-B+1\le2B+3,
\qquad
n\le3B+2.
\tag{UT-R23.3}
```

For every $n$,

```math
B<4+14.3\log_2n,
\qquad
3B+2<14+42.9\log_2n.
```

Put $g(n)=n-14-42.9\log_2n$. Since $\log_2 505<9$,
$g(505)>104.9$. Moreover,

```math
g'(n)=1-\frac{42.9}{n\ln2}>0
\qquad(n\ge505).
```

Thus $n>3B+2$ throughout $n\ge505$, contradicting (UT-R23.3). Hence
neither sparse shape can be a rising first crossing on that tail.

**Exact finite certificate.** If $n<505$, then $n\le504$ and
$u\log_2 3\le n$. Since $\log_2 3>3/2$, one has $u\le335$.
UT-R9's $n\ge5$ first-crossing onset excludes $u=1,2$, whose top rows have
$n=2,4$. Thus the entire remaining range is $3\le u\le335$. The exact tool
[`tools/probe_ut_sparse_charged.py`](../../../tools/probe_ut_sparse_charged.py)
exhausted every legal singleton and adjacent height-one profile on all rows
$3\le u\le500$, a superset of the required finite domain, using Python
arbitrary-precision integers and no floating-point predicate. It found zero
positive canonical endpoint rises among $145{,}534$ candidates.

The complete runs, literal detached launch commands, metadata, and artifact
paths are recorded in
[`ut_charged_frontier_20260802_summary.md`](../../../working_data/unbounded_trajectories/ut_charged_frontier_20260802_summary.md).
Both metadata files bind source SHA-256
`b3730945b1e820c3949aae044a67115deceffa8f5f8bbb41862c9e17f0010c00`.
The candidate-file SHA-256 checksums are

```text
538576631890c804e30279ef27f34f9b6478ce243fd9a18614be871a2ac309ed  ut_sparse_charged_u250_20260802_candidates.jsonl
d4e540be88479e380892b93e14fce8094f01fc7d0c0c26acf322f7a13598bd4a  ut_sparse_charged_u251_500_20260802_candidates.jsonl
```

and the row-file checksums are

```text
3a46e23d32100ece1938f9c33a84568d9f3e795c544de86fb17ead383a4b4298  ut_sparse_charged_u250_20260802_rows.jsonl
79e8fcb2b1f941a2a6b53c5c7d2a288966ff91810c3f1e09f32f389f28326a75  ut_sparse_charged_u251_500_20260802_rows.jsonl
```

Focused verification of the checker completed with five passing tests and
clean Ruff format/check results. For a later start $R+k2^n$ in the same
parity cylinder, the endpoint rise is $e_k=e_0-kD$. Therefore the least
positive representative decides every positive realization, and the finite
certificate joins the analytic tail without a gap. $\square$

### UT-R24 — Charged Sheet-Seam Budget And Prefix-Carry Pin

**Status: Proved on positive noncoprime rows. The fixed-charge budget is
all-row; the sharper count and no-return carry apply to the physical rising
first crossing.**

Retain UT-R14's decoded fixed-charge ladder on an arbitrary positive
noncoprime row. Let

```math
d=\gcd(n,u)>1,
\qquad
n=dn_0,
\qquad
u=du_0,
\qquad
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_{\mathrm{red}}=\mathsf U-\mathsf V,
\qquad
D_{\mathrm{cof}}
=\frac D{D_{\mathrm{red}}}
=\sum_{r=0}^{d-1}\mathsf U^r\mathsf V^{d-1-r},
\qquad
\varepsilon=n-u\lambda_3,
\qquad
2^\varepsilon=\frac{\mathsf U^d}{\mathsf V^d}.
```

For a decoded profile $L$ on charged level $j$, define its nonzero internal
seams by

```math
\mathcal S_{\mathrm{sh}}(L)
=
\{1\le\ell<d:L_{\ell u_0}>0\}.
```

The closure-free charged seam budget is

```math
\boxed{
\sum_{\ell\in\mathcal S_{\mathrm{sh}}(L)}
\mathsf U^\ell\mathsf V^{d-\ell}
\le
W_+^{\mathrm{sh}}(I(L))
\le24(j+1)D.}
\tag{UT-R24.1}
```

Consequently,

```math
\boxed{
|\mathcal S_{\mathrm{sh}}(L)|
\mathsf U\mathsf V^{d-1}
\le24(j+1)D,}
\tag{UT-R24.2}
```

and a charged ground containing a seam must satisfy

```math
\boxed{
\varepsilon>\log_2\frac{25}{24}.}
\tag{UT-R24.3}
```

For the physical first-crossing parent, the sharper UT-R13 budget gives

```math
\boxed{
|\mathcal S_{\mathrm{sh}}(L)|
<
2(u-3e)2^{\varepsilon(d-1)/d}
<4(u-3e).}
\tag{UT-R24.4}
```

No nonempty neutral charged filter can be supported only on the distinguished
bottom sheet-seam antichain. Thus every proper same-charge descent filter on
a noncoprime row contains a cell outside that antichain: a strict-interior
sheet-gap cell, including any higher cell over a seam column. Pure-interior
and mixed bottom-seam--strict-interior cancellation remain open.

Still specializing to the physical rising first-crossing profile, there is
an exact prefix-carry interpretation of every seam. For $1\le s<d$, put

```math
h_s=L_{su_0},
\qquad
N_s=sn_0-h_s.
```

Let $\rho_{<s}$ be the affine numerator of the prefix ending at that odd
phase and let $y_s$ be the reached physical odd state. Then

```math
\boxed{
\rho_{<s}-(\mathsf U^s-\mathsf V^s)m
=
2^{N_s}(y_s-2^{h_s}m).}
\tag{UT-R24.5}
```

Hence

```math
\boxed{
h_s>0
\Longrightarrow
\nu_2\!\left(
\rho_{<s}-(\mathsf U^s-\mathsf V^s)m
\right)
=sn_0-h_s.}
\tag{UT-R24.6}
```

If $h_s=0$, suffix-minimality gives $y_s>m$, and the same difference is
divisible by at least $2^{sn_0+1}$. Thus seam height is exactly the binary
agreement lost before the formal reduced-block boundary, while a zero seam
forces an extra carry rather than a return.

**Proof.** Each positive seam contains the bottom seam cell of weight
$\mathsf U^\ell\mathsf V^{d-\ell}$. The cells are distinct. UT-R14's
all-row fixed-charge ladder gives

```math
W_+^{\mathrm{sh}}(I(L))
=W_{\mathrm{ground},c}+24jD
\le24(j+1)D,
```

proving (UT-R24.1)--(UT-R24.2). If $j=0$ and a seam is present, put
$r=\mathsf U/\mathsf V>1$. Then
$r\le24(r^d-1)$, so
$2^\varepsilon=r^d>25/24$, proving (UT-R24.3).

UT-R13.7 gives

```math
W_+^{\mathrm{sh}}(I(L))<2^{n+1}(u-3e).
```

Divide by $\mathsf U\mathsf V^{d-1}$ and use
$\mathsf U/\mathsf V=2^{\varepsilon/d}$ to prove (UT-R24.4).
SDN-R3b.5 excludes every nonempty neutral subset of the distinguished bottom
seam antichain without its old reduced-cardinality gate.

Finally, affine composition through the prefix gives

```math
2^{N_s}y_s=\mathsf V^sm+\rho_{<s}.
```

Subtract $(\mathsf U^s-\mathsf V^s)m$ and use
$\mathsf U^s=2^{sn_0}$ to prove (UT-R24.5). If $h_s>0$, the bracket is odd;
if $h_s=0$, both states are odd and UT-R6 excludes equality. This proves
(UT-R24.6) and the zero-seam carry. $\square$

**Nontransfer boundary.** The newer SDN-R7c cofactor-oscillation floor does
not apply to a rising physical endpoint-charge fiber. Its cofactor condition
would require

```math
D_{\mathrm{cof}}\mid
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
\quad\Longleftrightarrow\quad
D_{\mathrm{cof}}\mid e.
```

Indeed, SDN-R7a.1 (equivalently IA-R3.29's mechanical cofactor
factorization) gives $D_{\mathrm{cof}}\mid M_{u,z}$, while
$D_{\mathrm{cof}}\mid D$ and $D_{\mathrm{cof}}$ is odd. The charged identity

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
=M_{u,z}-Dm-2^ne
```

therefore proves the displayed equivalence. But
$D_{\mathrm{cof}}>3^{u_0(d-1)}>u/3>e$. Thus the cycle-facing $55/96$
loss floor and its separation consequences are explicitly unavailable here.

### UT-R25 — Charged Nonterminal Consecutive-Core Resultant Gate

**Status: Proved on the coprime nonterminal consecutive-core domain. The
resultant is nonzero but its present height bound is not an exclusion.**

Retain UT-R15 and suppose the normalized height-one boundary core is

```math
Q(X)=2+X^m-X^{m+\ell},
\qquad
m\ge1,
\qquad
\ell\ge1,
\qquad
m+\ell\le u-1.
```

Define

```math
A(X)=XQ(X)-12e(X-1),
```

and

```math
F(X)
=
X^{u-m}-X^\ell+1
-6eX^{u-m-1}(X-1).
```

Then

```math
\boxed{
0<|\operatorname{Res}(A,F)|,
\qquad
D\mid\operatorname{Res}(A,F).}
\tag{UT-R25.1}
```

The explicit Hadamard bound is

```math
\boxed{
|\operatorname{Res}(A,F)|
\le
(288e^2-48e+6)^{(u-m)/2}
\cdot
(72e^2-12e+3)^{(m+\ell+1)/2}.}
\tag{UT-R25.2}
```

**Proof.** UT-R15.2c gives $A(\gamma)\equiv0\pmod D$, while
$\gamma^u\equiv2\pmod D$. The polynomial identity

```math
X^{u-m-1}A(X)-2F(X)
=(X^u-2)(1-X^\ell)
\tag{UT-R25.3}
```

therefore gives $F(\gamma)\equiv0\pmod D$. The integer resultant is an
integer combination of $A$ and $F$, proving the divisibility in
(UT-R25.1).

If a common complex root $\alpha$ had $\alpha^\ell=1$, then $A(\alpha)=0$
would force

```math
\alpha=\frac{6e}{6e-1}>1,
```

which is not a root of unity. Otherwise (UT-R25.3) forces $\alpha^u=2$.
The polynomial $X^u-2$ is Eisenstein and has degree $u$, whereas
$F\ne0$ and $\deg F=u-m<u$; this is impossible. Hence the resultant is
nonzero. Finally,

```math
\|A\|_2^2=288e^2-48e+6,
\qquad
\|F\|_2^2\le72e^2-12e+3,
```

and the standard Sylvester/Hadamard estimate proves (UT-R25.2). $\square$

### UT-R26 — All-Row Bottom Reduction And Wrap Horizon

**Status: Computer-assisted proved on every rising first-crossing row. The
bottom and rung inequalities are analytic; exclusion of the all-row
one-bottom shapes uses the exact finite certificate already recorded in
UT-R23.**

Retain a nonzero physical first-crossing profile on an arbitrary positive
top row. Use the ordinary coprime weight when $\gcd(n,u)=1$ and the full
sheet weight otherwise, as encoded by $W_{\mathrm{row}}$ in UT-R13. On its
fixed-charge rung write

```math
S_c(I_j)
:=
\frac{W_{\mathrm{row}}(I_j)}{24}
=G_c+jD,
\qquad
0<G_c\le D.
\tag{UT-R26.1}
```

Let $b_{\min}^{\mathrm{row}}(I)$ be the number of global bottom cells in the
ordinary or sheet ideal, and let
$\kappa_{\min}^{\mathrm{row}}(I)$ be the least normalized bottom-cell
weight $\operatorname{wt}_{+}^{\mathrm{row}}(x)/24$. The temporal bottom
formula is all-row:

```math
\boxed{
b_{\min}^{\mathrm{row}}(I(L))
=
\left|
\left\{
1\le t<u:
L_t>0,
\quad
L_{t-1}=0\ \text{or}\ a_{t-1}=1
\right\}
\right|.}
\tag{UT-R26.2}
```

It gives

```math
\boxed{
\sigma(L)\le2b_{\min}^{\mathrm{row}}(I(L)),
\qquad
b_{\min}^{\mathrm{row}}(I(L))\ge2.}
\tag{UT-R26.3}
```

Consequently, with $A_n=3+14.3\log_2n$, every nonzero rising first crossing
on every gcd branch satisfies the all-row bottom floor

```math
\boxed{
b_{\min}^{\mathrm{row}}(I)
>
\frac{
\sqrt{(A_n-1)^2+2n}-(A_n+1)
}{4}.}
\tag{UT-R26.4}
```

Define the typed no-wrap condition by

```math
S_c(I_j)-\kappa_{\min}^{\mathrm{row}}(I_j)<D.
\tag{UT-R26.5}
```

Every nonzero no-wrap physical profile satisfies

```math
\boxed{j\in\{0,1\}.}
\tag{UT-R26.6}
```

At level $j=1$, if $b=b_{\min}^{\mathrm{row}}(I_1)$ and $m_b$ is any
bottom cell, then

```math
\boxed{
(b-1)G_c<D,
\qquad
G_c
<\frac{\operatorname{wt}_{+}^{\mathrm{row}}(m_b)}{24}
<D-(b-2)G_c
\le D.}
\tag{UT-R26.7}
```

The effective horizon is therefore gcd-free:

```math
\boxed{
n\ge65{,}536
\Longrightarrow
\text{every rising first crossing is nonzero, wrap, and on }j\ge2.}
\tag{UT-R26.8}
```

**Proof.** The predecessor rule in SDN-R7g.1 is purely temporal and proves
(UT-R26.2) on every row. Since $z/u>1/2$, the mechanical increment word has
no consecutive zeros. The injection used in UT-R21.4 therefore proves the
first part of (UT-R26.3). With one bottom phase, the same predecessor rule
forces exactly

```math
L=e_p
\qquad\text{or}\qquad
L=e_p+e_{p+1},
```

with $a_p=0$ in the adjacent case. The analytic tail and exact all-row
certificate in UT-R23 exclude both shapes as rising first crossings. This
proves the second part of (UT-R26.3), and UT-R22.3 now gives (UT-R26.4).

Under (UT-R26.5), every one of the $b\ge2$ bottom cells has normalized weight
strictly greater than $S_c-D$. Their sum is at most $S_c$, so

```math
b(S_c-D)<S_c,
\qquad
\frac{S_c}{D}<\frac b{b-1}\le2.
```

Insert $S_c=G_c+jD$ and $G_c>0$ to obtain (UT-R26.6). At $j=1$, the same
inequality gives $(b-1)G_c<D$. Each bottom weight is greater than
$S_c-D=G_c$; subtract the other $b-1$ bottom weights from
$S_c=G_c+D$ to prove (UT-R26.7).

Finally, the universal support wall and (UT-R26.1) give

```math
\sigma(L)
<48(2^\varepsilon-1)
\left(\frac{G_c}{D}+j\right).
\tag{UT-R26.9}
```

Since $0<\varepsilon<1$, every nonzero rung $j\le1$ has
$\sigma(L)<96$, hence $\sigma(L)\le95$. A mechanical profile has support
zero, and every nonzero no-wrap profile has $j\le1$ by (UT-R26.6). The
factor argument in UT-R22.6 excludes every such profile for
$n\ge65{,}536$. Equation (UT-R26.9) also excludes a wrap profile on
$j\le1$ at that horizon. Thus every survivor is nonzero, wrap, and on
$j\ge2$, proving (UT-R26.8). $\square$

### UT-R27 — Bottom--Factor Rigidity And Improved Bottom Floor

**Status: Proved on every nonzero rising first-crossing row, with no
coprimality hypothesis.**

Put

```math
b=b_{\min}^{\mathrm{row}}(I(L)),
\qquad
B_b(n)=\left\lceil b+2+14.3\log_2n\right\rceil.
\tag{UT-R27.1}
```

Then every nonzero rising first crossing satisfies the bottom--factor
barrier

```math
\boxed{
n\le(4b+2)B_b(n).}
\tag{UT-R27.2}
```

With $C_n=3+14.3\log_2n$, this gives the improved all-row bottom floor

```math
\boxed{
b>
\frac{
\sqrt{(2C_n-1)^2+4n}-(2C_n+1)
}{4}
=\frac12\sqrt n-O(\log n).}
\tag{UT-R27.3}
```

On every first crossing, the full-sheet bottom weight gives

```math
\boxed{
u-3e
>
\frac{b}{2^{1+z/u+\varepsilon}}
>
\frac{
\sqrt{(2C_n-1)^2+4n}-(2C_n+1)
}{32}.}
\tag{UT-R27.4}
```

Every nonzero no-wrap first crossing also satisfies the all-row separation

```math
\boxed{
\varepsilon>\log_2\frac{49}{48},
\qquad
u>\frac{3m}{49}+3e.}
\tag{UT-R27.5}
```

The additive support-wall estimate UT-R22.5 is stronger for endpoint slack;
(UT-R27.3) is independent extra information about the number of bottom
components in every gcd branch.

**Proof.** Let $H_L=\max_tL_t$. For each $1\le h\le H_L$, let $t_h$ be the
first phase at which $L_{t_h}=h$. Legality forces
$L_{t_h-1}=h-1$ and $a_{t_h-1}=1$, so (UT-R26.2) counts every distinct
$t_h$ as a bottom phase. Hence

```math
H_L\le b.
```

The shadow-height proof of UT-R22 therefore puts every physical state below
$2^{B_b(n)}$. Also $\sigma(L)\le2b$, so the candidate and mechanical binary
words differ in at most $2\sigma(L)\le4b$ coordinates. At most $4bB_b$
nonwrapping factor starts meet a changed coordinate; all other factors have
at most $B_b+1$ mechanical types. Factor injectivity gives

```math
n-B_b+1\le(4b+1)B_b+1,
```

which is (UT-R27.2). Since $B_b<b+C_n$, solve

```math
n<(4b+2)(b+C_n)
```

for $b$ to obtain (UT-R27.3).

Every global bottom phase has $a_{t-1}=1$: this is explicit in
(UT-R26.2), or follows from legality when $L_{t-1}=0$. The ordinary
bottom-weight argument of UT-R14.2b supplies the coprime case, while
SDN-R3a.5 supplies the full-sheet noncoprime case. Thus every typed bottom
cell has the strict row-weight bound

```math
\operatorname{wt}_{+}^{\mathrm{row}}(t,1)
>
\frac{2^n}{2^{z/u+\varepsilon}}.
```

Sum over the $b$ bottom cells and use UT-R13.7 in the form
$W_{\mathrm{row}}(I)<2^{n+1}(u-3e)$. This proves the first inequality in
(UT-R27.4). Since $z/u<1$ and $0<\varepsilon<1$, its denominator is
strictly smaller than eight; combine this with (UT-R27.3) to prove the
second.

The same bottom sum and $S_c(I_j)\le(j+1)D$ give

```math
2^\varepsilon-1
>
\frac{b\,2^{-z/u}}{24(j+1)}.
```

For no-wrap profiles UT-R26 gives $b\ge2$ and $j\le1$, so the right side is
strictly greater than $1/48$. Hence
$\varepsilon>\log_2(49/48)$. Finally UT-R13.7 gives
$u-3e>3(D/2^n)m>3m/49$, proving (UT-R27.5). $\square$

### UT-R28 — Charged-Level Growth And Wrap Budget

**Status: Proved on every nonzero rising first-crossing row, using the typed
ordinary/full-sheet weights.**

Put

```math
\lambda=2^\varepsilon-1,
\qquad
\eta=\frac D{2^n}=1-2^{-\varepsilon},
\qquad
\delta=u-3e,
\qquad
E=2^{z/u+\varepsilon},
```

and retain $S_c(I_j)=G_c+jD$ from UT-R26. If

```math
N_s(n)
=
\sqrt{(A_n-1)^2+2n}-(A_n+1),
\qquad
A_n=3+14.3\log_2n,
```

then every physical charged level obeys

```math
\boxed{
j+1
>
\frac{\sigma(L)}{48\lambda}
>
\frac{N_s(n)}{96\lambda}.}
\tag{UT-R28.1}
```

Every fixed charged level is therefore confined to an effective horizon. In
the convenient uniform form,

```math
\boxed{
n<65{,}536(j+1)^2,
\qquad
j+1>\frac{\sqrt n}{256}.}
\tag{UT-R28.2}
```

Now assume the typed wrap inequality

```math
S_c(I_j)-\kappa_{\min}^{\mathrm{row}}(I_j)\ge D.
\tag{UT-R28.3}
```

Then

```math
\boxed{
\frac{S_c(I_j)}D
>
\max\left\{
\frac{\sigma(L)}{48\lambda},
\frac{b_{\min}^{\mathrm{row}}(I)}{24\eta E},
1+\frac1{24\eta E}
\right\}.}
\tag{UT-R28.4}
```

In particular,

```math
\boxed{
j>\frac1{24\eta E},
\qquad
j\ge1,}
\tag{UT-R28.5}
```

and the physical budget strengthens to

```math
\boxed{
\delta
>
3\eta m+12\eta+\frac1{2E}.}
\tag{UT-R28.6}
```

The exact shadow identity also places every wrap profile quantitatively below
the mechanical trough:

```math
\boxed{
m_A-m
>
4+\frac1{6\eta E}+\frac e\eta.}
\tag{UT-R28.7}
```

These bounds constrain wrap mass and charged level but do not force a neutral
filter hit.

**Proof.** The universal support wall is

```math
\sigma(L)
<48\lambda\left(\frac{G_c}{D}+j\right)
\le48\lambda(j+1).
```

Combine this with UT-R22.3 to prove (UT-R28.1). More generally, if $j\le k$
and $K=k+1$, then $\sigma(L)<48K$, so UT-R22.2 gives

```math
n
\le
96K
\left\lceil48K+1+14.3\log_2n\right\rceil.
\tag{UT-R28.8}
```

At $n=65{,}536K^2$, use $\log_2K\le K$ to bound the right side by
$29{,}510.4K^2$. The difference from the left side is positive there and
increasing thereafter because

```math
1-\frac{1372.8K}{n\ln2}>0.
```

This proves (UT-R28.2).

Every bottom cell has row weight greater than $2^n/E$ by the proof of
UT-R27.4. Summing bottom cells gives
$S_c/D>b/(24\eta E)$, while the support wall gives the first term in
(UT-R28.4). The least bottom weight satisfies

```math
\kappa_{\min}^{\mathrm{row}}(I)>\frac{2^n}{24E}.
```

Insert this into (UT-R28.3) to obtain the third term in (UT-R28.4). Since
$G_c/D\le1$, (UT-R28.5) follows. UT-R13.7 is equivalent to

```math
\delta>3\eta m+12\eta\frac{S_c}D;
```

the third term of (UT-R28.4) proves (UT-R28.6). Finally UT-R13.3 gives

```math
m_A-m=4\frac{S_c}D+\frac e\eta,
```

which proves (UT-R28.7). $\square$

### UT-R29 — All-Row Fixed-Charge Carry Corridor And Two-Sided Lock

**Status: Proved for every positive fixed-charge row. The ordinary coprime
and full-sheet noncoprime cases use the same positive-filter valuation; no
full-zero content or cycle closure is assumed.**

Retain decoded nonzero charged rungs

```math
S_c(I_j)=G_c+jD,
\qquad
1\le G_c\le D.
```

If rung $j$ decodes and $p_j,q_j$ are its first and last occupied phases,
then the all-row endpoint pins are

```math
\boxed{
\begin{aligned}
\left\lfloor\frac{p_jn}{u}\right\rfloor
&=\nu_2(S_c(I_j))+3,
&a_{p_j-1}&=1,\\
\nu_3(S_c(I_j))&\ge u-q_j-1.
\end{aligned}}
\tag{UT-R29.1}
```

The ternary inequality is equality when $L_{j,q_j}$ is odd.

Suppose $I_i\subsetneq I_j$, put $r=j-i$, and write $M,L$ for the child
and parent profiles. Define

```math
\alpha_t(L)
=t+\left\lfloor\frac{tz}{u}\right\rfloor-L_t,
\qquad
p=\min\{t:L_t>M_t\},
\qquad
q=\max\{t:L_t>M_t\}.
```

Then

```math
\boxed{
\nu_2(r)=\alpha_p(L)-2,
\qquad
\nu_3(r)\ge u-q-1,
\qquad
2^{\alpha_p(L)-2}3^{u-q-1}\mid r.}
\tag{UT-R29.2}
```

Equality holds in the ternary relation when $L_q-M_q$ is odd. In
particular,

```math
\boxed{
\begin{aligned}
r\text{ odd}
&\Longrightarrow p=2,\quad M_2=0,\quad L_2=1,\\
3\nmid r
&\Longrightarrow q=u-1.
\end{aligned}}
\tag{UT-R29.3}
```

With $\operatorname{odd}(r)=r/2^{\nu_2(r)}$ and
$\lambda=2^\varepsilon-1$, the skip barrier is

```math
\boxed{
\operatorname{odd}(r)\lambda
\ge3^{-\nu_2(r)-3},
\qquad
r\ge
\left(\frac1{27\lambda}\right)^{\log_3 2}.}
\tag{UT-R29.4}
```

Thus adjacent comparability requires
$\varepsilon\ge\log_2(28/27)$. With

```math
P(n,u)=1+\frac{250}{3}un^{13.3},
```

every comparable pair lies in the all-row windows

```math
\boxed{
p\le2+\log_2P(n,u),
\qquad
q\ge u-1-\log_3P(n,u).}
\tag{UT-R29.5}
```

For a physical parent with endpoint rise $e$, the sharper form is

```math
\boxed{
1\le r
<\frac{u-3e}{12(1-2^{-\varepsilon})},
\qquad
p\le2+\log_2r,
\qquad
q\ge u-1-\log_3r.}
\tag{UT-R29.6}
```

There is also a two-sided parent lock. Put

```math
r_j^{(2)}=\nu_2(S_c(I_j)),
\qquad
\tau_j=u-q_j-1.
```

Every lower nonzero charged rung has skip $r$ satisfying

```math
\boxed{
2^{r_j^{(2)}}3^{\tau_j}\mid r.}
\tag{UT-R29.7}
```

Consequently,

```math
\boxed{
j<2^{r_j^{(2)}}3^{\tau_j}
\Longrightarrow
I_j\text{ contains no lower nonzero charged rung}.}
\tag{UT-R29.8}
```

An adjacent nonzero drop forces

```math
\boxed{
r_j^{(2)}=\tau_j=0,
\qquad
p_j=2,
\qquad
q_j=u-1,
\qquad
L_{j,2}=1.}
\tag{UT-R29.9}
```

Finally, call a decoded nonzero profile a charged atom when it has no proper
nonzero same-charge subprofile. The following are equivalent on every row:

1. every decoded nonzero rung $j\ge1$ contains a lower nonzero rung;
2. every charged atom lies on rung zero; and
3. every charged atom $A$ satisfies $S_c(A)\le D$.

If $G_c<D$, the last inequality is strict.

**Proof.** The first occupied top cell is the unique term of least dyadic
order in $S_c(I_j)$, and the last occupied column has least ternary order.
This proves (UT-R29.1).

For a comparable pair, the normalized filter mass is $rD$. Its first added
top cell has weight

```math
2^{\alpha_p(L)-2}3^{u-p-1}
```

and is the unique term of least dyadic order. At the last differing phase,
the terms of least ternary order sum to

```math
2^{\alpha_q(L)-2}(2^{L_q-M_q}-1)3^{u-q-1}.
```

Since $\gcd(D,6)=1$, this proves (UT-R29.2)--(UT-R29.3). The first contact is
no larger than the full filter mass, which proves (UT-R29.4). The fixed-charge
quotient bound and CC-R11 give (UT-R29.5), exactly as in SDN-R7f.13. For the
physical parent, UT-R13.7 bounds the filter mass by the displayed endpoint
slack and proves (UT-R29.6).

Every parent cell is divisible by $2^{r_j^{(2)}}3^{\tau_j}$, so every
contained filter mass $rD$ has the same divisor. Again $\gcd(D,6)=1$, which
proves (UT-R29.7)--(UT-R29.9). The fixed-charge ladder and finiteness of the
ideal lattice prove the atom equivalence.

If $G_c=D$, the empty ideal shares the charge as virtual level $-1$. The
lock excludes lower nonzero rungs only; comparison with the empty ideal has
skip $j+1$ and still obeys the carry corridor. No such comparison asserts
ballot preservation or a lower physical first crossing. $\square$

### UT-R30 — Charged Two-Bottom Finite Horizon And Cofactor Gate

**Status: Proved. The two-bottom classification and finite horizon are
all-row. The cofactor clauses apply on positive noncoprime rows and retain
the nonzero endpoint charge explicitly.**

Assume a nonzero physical rising first crossing has exactly two global bottom
cells. Then either:

1. its temporal support is disconnected and consists of exactly two
   height-one components, each a singleton or an adjacent pair across a zero
   mechanical increment; or
2. its support is connected and belongs to the exhaustive list below.

| Internal increment word | Legal heights | Stripped coefficient |
|---|---|---:|
| $1$ | $(1,1)$ | $7$ |
| $1$ | $(1,2)$ | $1$ |
| $10$ | $(1,1,1)$ | $29$ |
| $10$ | $(1,2,1)$ | $35$ |
| $10$ | $(1,2,2)$ | $13$ |
| $01$ | $(1,1,1)$ | $23$ |
| $01$ | $(1,1,2)$ | $1$ |
| $010$ | $(1,1,1,1)$ | $85$ |
| $010$ | $(1,1,2,1)$ | $97$ |
| $010$ | $(1,1,2,2)$ | $35$ |

In either case,

```math
\boxed{
\sigma(L)\le4,
\qquad
H_L\le2.}
\tag{UT-R30.1}
```

Consequently,

```math
\boxed{
b_{\min}^{\mathrm{row}}(I)=2
\Longrightarrow
n<2048.}
\tag{UT-R30.2}
```

Now suppose $d=\gcd(n,u)>1$ and retain the notation of UT-R24. Put

```math
C=D_{\mathrm{cof}},
\qquad
S_c=S_c(I_j).
```

The exact charged cofactor relation is

```math
\boxed{
4S_c\equiv-2^ne\pmod C,
\qquad
\gcd(S_c,C)=\gcd(e,C),
\qquad
C\nmid S_c.}
\tag{UT-R30.3}
```

For a connected two-bottom pattern,

```math
S_c=c2^A3^B,
\qquad
c\in\{1,7,13,23,29,35,85,97\},
```

so the exact endpoint-charge gate is

```math
\boxed{
\gcd(c,C)=\gcd(e,C).}
\tag{UT-R30.4}
```

For two disconnected components, after extracting a $2,3$ monomial $K$,
write

```math
S_c=KN,
\qquad
N=c_{\delta_p}3^B+c_{\delta_q}2^A,
\qquad
c_0=1,
\quad
c_1=5.
```

The exact charged congruence is

```math
\boxed{
C\mid4KN+\mathsf U^de.}
\tag{UT-R30.5}
```

When $d=2$, two equal-type components separated by exactly one reduced sheet
would make $C\mid S_c$ and are therefore excluded by (UT-R30.3).

**Proof.** With two bottom phases, a connected temporal component can contain
only the increment words and legal heights displayed in the table; successive
bottom weights change by $2^{1+a_t}/3$, and a height-two column contributes
$3/2$ times its bottom weight. If the support is disconnected, (UT-R26.2)
makes the first phase of each component a bottom, so the two components each
consume exactly one bottom. Within either component, an internal phase
preceded by $a_{t-1}=1$ would be a second bottom. The mechanical increment
word has no consecutive zeros, so the component has length at most two;
legality fixes height one, and a two-phase component must cross a zero
increment. Thus each component is a singleton or zero-increment domino. This
proves (UT-R30.1).

Use the UT-R22 shadow proof with the safe height cap

```math
B_2(n)=\left\lceil6+14.3\log_2n\right\rceil.
```

The binary word differs from the mechanical word in at most
$2\sigma(L)\le8$ coordinates. If $B_2(n)\ge n$, then
$n\le B_2(n)<10B_2(n)$. If $B_2(n)<n$, at most $8B_2(n)$ nonwrapping factor
starts meet a changed coordinate, while every remaining factor has one of at
most $B_2(n)+1$ mechanical types. Factor injectivity then gives

```math
n-B_2(n)+1\le9B_2(n)+1,
\qquad
n\le10B_2(n).
```

For $n\ge2048$, the right side is smaller than
$10(7+14.3\log_2n)$, which is $1643$ at $n=2048$ and has derivative smaller
than one thereafter. This proves (UT-R30.2).

For the cofactor statements, the endpoint-charge identity is

```math
4S_c=M_{u,z}-Dm-2^ne.
```

The mechanical cofactor factorization gives $C\mid M_{u,z}$ and $C\mid D$,
while $\gcd(C,6)=1$. This proves the congruence and gcd equality in
(UT-R30.3). Since $0<e<u/3<C$, one has $C\nmid e$, hence $C\nmid S_c$.
For a connected pattern, remove the unit $2^A3^B$ to obtain (UT-R30.4).
For disconnected components, substitute $S_c=KN$ and $2^n=\mathsf U^d$
to obtain (UT-R30.5).

The full-zero conclusions SDN-R7h--SDN-R7i do not otherwise transfer. Their
three-bottom floor, last-sheet localization, seam vanishing,
$\varepsilon>\log_2 3$, and first-sheet ground lock all use $C\mid S_c$;
(UT-R30.3) proves the opposite in the physical endpoint-charge fiber. The
nonzero term in (UT-R30.5) can absorb the residue and may not be discarded.
$\square$

### UT-R31 — Cross-Scale Suffix-Minimum Rescue Funnel

**Status: Proved.**

**Bound Result.** Assume a least unbounded trajectory is in the
first-positive-denominator branch at every suffix minimum $m_j$. Extend the
first positive-denominator binary prefix from $m_j$ only through the end of
its containing positive Syracuse block, and write the resulting $k_j$-block
segment as

```math
r_{j,0}=m_j,r_{j,1},\ldots,r_{j,k_j},
```

and let $\Delta_j$, $\mathcal E_j$, and $N_j$ be the UT-R10 bare deficit,
correction sum, and total binary length.  Then, for every $j$,

```math
0<\Delta_j<\mathcal E_j
<\frac{k_j}{m_j\ln2}.
\tag{UT-R31.1}
```

```math
N_j^{-13.3}
\le\Delta_j\ln2
<\frac{k_j}{m_j},
\qquad
m_j<k_jN_j^{13.3}.
\tag{UT-R31.2}
```

Consequently,

```math
0<\frac{\Delta_j}{k_j}
<\frac1{m_j\ln2}
\longrightarrow0.
\tag{UT-R31.3}
```

**Proof.** The first crossing has binary deficit
$t-u_t\log_2 3>0$. Completing its current even run to the next odd state adds
only zero steps, so the completed-block deficit $\Delta_j$ remains positive.
By UT-R6, $m_j$ is the strict minimum of every later state, so
$r_{j,i}\ge m_j$ and $r_{j,k_j}>m_j$. Apply UT-R10.2--UT-R10.5. The strict
endpoint rise gives $\Delta_j<\mathcal E_j$, while the local correction
bounds sum to $\mathcal E_j<k_j/(m_j\ln2)$. UT-R10.6 gives (UT-R31.2). Divide
(UT-R31.1) by $k_j$ and use $m_j\to\infty$ from UT-R6 to obtain
(UT-R31.3). $\square$

**Discussion.** This is an asymptotic funnel, not a boundedness theorem. It
does not control the growth of $k_j$ or $N_j$, or the compatibility of
successive crossings.

## 10. Exact Consequences And Open Boundary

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

UT-R13--UT-R31 sharpen the second branch. The first crossing is rooted at
the unique rational-shadow minimum and obeys an exact endpoint-charged loss
budget. Its SDP profile lies on a fixed-charge $24D$ ladder even though the
cyclic obstruction is nonzero. A neutral charged child translates the
realizing start by a multiple of four and either preserves the first-crossing
ballot barrier or exposes an earlier positive denominator. Every decoded
charged rung has exact first and last phase pins, and every comparable child
lies in a dyadic--ternary carry corridor. UT-R29 makes those phase pins,
carry divisibilities, skip windows, the two-sided parent lock, and the charged
atom criterion valid on every gcd branch.

The cross-program bridge
[`COI-R1--COI-R4`](./charged-order-ideal/charged-order-ideal-results.md)
sharpens the local interpretation without adding a new `UT-R` label. COI-R1
identifies the whole fixed-$e$ leaf by

```math
S(I_j)=G_e+jD,
\qquad
x=X_{\star,e}-4j,
```

so $x+4j$ is invariant. COI-R2 proves the neutral-child translation and
ballot criterion on every gcd row and shows that every internal sheet-seam
bottom cell lies in the protected ballot barrier. Thus a ballot-safe child
cannot remove a distinguished seam-bottom cell; a mixed
bottom-seam--strict-interior filter is necessarily barrier-hitting. COI-R4
also proves that the odd repetition cofactor of any realized proper-power
segment divides its exact endpoint displacement. None of these local facts
transports the original unbounded tail to the child, and a barrier hit exposes
only an earlier positive denominator, not yet a state below the source root.

UT-R22 forces square-root-scale support and an additive endpoint-slack floor.
UT-R26 then transfers the temporal bottom formula to every row, excludes the
one-bottom class on every gcd branch, and proves that typed no-wrap profiles
lie only on levels $0$ and $1$. UT-R27 improves the all-row bottom floor to
$\tfrac12\sqrt n-O(\log n)$, and UT-R28 forces
$j+1>\sqrt n/256$ while quantifying the mass, endpoint slack, and mechanical
trough deficit of every wrap. Consequently every rising first crossing with
$n\ge65{,}536$ is nonzero, wrap, and on charged level at least two. The
mechanical and no-wrap branches are finite in row length. UT-R30 further
classifies every two-bottom support, confines it to $n<2048$, and records the
exact endpoint-charged cofactor gate on noncoprime rows.

On noncoprime rows, UT-R24 bounds the charged seam footprint, excludes every
neutral descent filter supported on the distinguished bottom seam antichain,
and pins the exact binary carry at each sheet seam. It also proves why the
newer cycle-only cofactor oscillation floor
cannot transfer to a rising endpoint-charge fiber. UT-R30 sharpens that
boundary: the charged relation is
$4S_c\equiv-2^ne\pmod {D_{\mathrm{cof}}}$ and in fact
$D_{\mathrm{cof}}\nmid S_c$, so the principal full-zero conclusions of
SDN-R7h--SDN-R7i are unavailable. On coprime nonterminal
consecutive cores, UT-R25 supplies a nonzero charged resultant divisible by
$D$, although its present $e$-dependent height bound is not yet an exclusion.
Beyond $n=505$, the physical start, quarter-cut state, and endpoint also form
an exact two-sided zero-lift mixed-radix contact.
Independently of whether a positive denominator ever appears, every suffix
minimum is $3$ modulo $4$ and starts with a bare-expanding $\Psi_+$ block.
At a first crossing, the endpoint-charge class has order greater than
$3D/u$.

If the first-positive-denominator branch occurs at every suffix minimum,
UT-R31 adds a genuinely cross-scale restriction: every completed-crossing
bare deficit per block tends to zero, and every such rescue must satisfy
$m_j<k_jN_j^{13.3}$. The theorem does not bound the block complexity or
couple successive crossings.

The principal open claims are:

| ID | Exact unresolved statement |
|---|---|
| UT-O1 | Exclude an infinite future-minimum tail satisfying $u_t>t/\lambda_3$ at every prefix. |
| UT-O2 | Turn UT-R31's completed-crossing rescue funnel into a uniform contradiction by controlling $k_j$, $N_j$, or the compatibility of successive suffix-minimum excursions. |
| UT-O3 | Eliminate the all-row charged crossing frontier: wrap/charged-atom profiles (necessarily $j\ge2$ for $n\ge65{,}536$), the mechanical front $n<1400$, and the multi-bottom no-wrap front $n<65{,}536$. One bottom is closed on every row and two bottoms are confined to $n<2048$. |
| UT-O4 | Control charged-rung translation dynamically: prove that a ballot-safe child transports the relevant suffix-minimum/unbounded-tail witness and cannot persist, or that a filter hitting the ballot barrier forces a state below the source root. |
| UT-O5 | Turn the inhomogeneous endpoint-charge equation and nonzero UT-R25 resultant into direct descent, a sharp height contradiction, or exact recurrence. |
| UT-O6 | Extend the SDP tight-ray theorem from $M=1$ to generalized rays $2^pM-1$ with controlled quotient $M$. |
| UT-O7 | Exclude pure-interior neutral filters on noncoprime sheets; make the necessarily barrier-hitting mixed bottom-seam--strict-interior filters dynamically useful; and turn UT-R30's charged cofactor congruence and connected/disconnected two-bottom gates into exclusions. |

No result in this file proves that every positive Collatz trajectory is
bounded.

## 11. Source Map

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
| UT-R13 | UT-R9, UT-R12, CRF-R6, CRF-R10, CC-R11, SDP-R18g.1--R18g.4, the arithmetic part of SDP-R18j.3, and SDN-R3a.5--R3a.7 |
| UT-R14 | UT-R13, fixed-numerator decoding, SDP-R18f--SDP-R18h, and the full-sheet positive lift SDN-R3a |
| UT-R15 | UT-R12--UT-R14, CRF-R47, CBR-R2.14, SDP-R18.2, SDP-R18.9, and parity-cylinder pinning |
| UT-R16 | UT-R9, UT-R13, and CRF-R24 mixed-radix cylinder composition |
| UT-R17 | UT-R6 and UT-R11 |
| UT-R18 | UT-R12--UT-R13 and, for the flat-core restatement, UT-R15 |
| UT-R19 | UT-R14, the unit mechanical residue and first-phase argument of SDP-R18j, and the closure-free terminal-valuation argument of SDP-R18k |
| UT-R20 | UT-R13--UT-R15 and the closure-free positive-filter valuation argument of SDP-R18k |
| UT-R21 | UT-R14--UT-R15, IA-R2.28, and the closure-free bottom-predecessor argument of SDP-R18l.7--SDP-R18l.8 |
| UT-R22 | UT-R6, UT-R8--UT-R9, UT-R13--UT-R14, UT-R21, IA-R2.28, and mechanical factor complexity |
| UT-R23 | UT-R22, the charge-free predecessor classification SDN-R7g.1--SDN-R7g.2, and the exact finite sparse checker, artifacts, and hashes named in the result |
| UT-R24 | UT-R6, UT-R13--UT-R14, SDN-R3b.5, SDN-R3c, SDN-R7a.1/IA-R3.29, and the prefix-local algebra of SDN-R7d |
| UT-R25 | UT-R15.2c, $\gamma^u=2$, elementary resultant algebra, Eisenstein irreducibility, and Hadamard's determinant bound |
| UT-R26 | UT-R13--UT-R14, UT-R21--UT-R23, IA-R2.28, and the charge-free predecessor rules of SDN-R7g.1--SDN-R7g.2 |
| UT-R27 | UT-R22, UT-R26, the ordinary bottom-weight argument of UT-R14.2b, and the full-sheet positive bottom-weight estimate SDN-R3a.5 |
| UT-R28 | UT-R13, UT-R22, UT-R26--UT-R27, and the fixed-charge ladder |
| UT-R29 | UT-R13--UT-R14 and the closure-free positive-filter valuation argument of SDN-R7f; UT-R29.5 additionally uses IA-R7.1/CC-R11 |
| UT-R30 | UT-R22--UT-R24, UT-R26, SDN-R7a.1/IA-R3.29, and the charge-free two-bottom classification inside SDN-R7g |
| UT-R31 | UT-R6, UT-R9, and UT-R10 |
| Section 10 cross-program bridge consequences | COI-R1--COI-R4 |

External bibliographic records and exact locators are in
[`sources.md`](./sources.md). Empirical calibration, including the two-panel
first-descent census and the sparse charged census through $u=500$, is in
[`unbounded-trajectories-emp-results.md`](./unbounded-trajectories-emp-results.md).
