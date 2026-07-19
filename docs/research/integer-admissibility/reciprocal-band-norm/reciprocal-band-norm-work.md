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
