# Positive Closure — Theory Prompt

Date: 2026-07-27

Use this prompt after `ia-state-packet-06.md`. The following proved results are
later than that packet.

## Post-packet results

### CTF-R1d — Minimal-height coupled top debt

Under the CTF-R1a minimal-height hypotheses with $H>0$,

```math
D\nmid\operatorname{Char}_a(e^{\mathrm{top}}),
\qquad
[v^-]\ne0,
\qquad
[b^{\mathrm{top}}]\ne0,
\qquad
[v^-]+[b^{\mathrm{top}}]=0.
```

Thus neither
$\mathsf A_a^{\mathrm{br}}X=v^-$ nor
$\mathsf A_a^{\mathrm{br}}Y=b^{\mathrm{top}}$ has an integral solution,
although their coupled sum has the explicit nonnegative integral solution

```math
\mathsf A_a^{\mathrm{br}}\eta'=v^-+b^{\mathrm{top}}.
```

Pure top absorption is therefore unavailable on the minimal-height branch;
any top-peel closure must control the coupled signed debt.

### CTF-R3a — Extremal block and CRT hierarchy

For the CTF-R3 circuit

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i},
```

composition over a consecutive block $I=[p,q)$ gives

```math
A_Ix_q-B_Ix_p=q_I>0.
```

If $x_{i_\star}=\min_i x_i$, then every backward block
$I_r^-=[i_\star-r,i_\star)$ satisfies

```math
A_{I_r^-}>B_{I_r^-},
\qquad
x_{i_\star}\ge
\left\lceil\frac{q_{I_r^-}}{A_{I_r^-}-B_{I_r^-}}\right\rceil,
\qquad
x_{i_\star}\equiv A_{I_r^-}^{-1}q_{I_r^-}\pmod{B_{I_r^-}}.
```

Every supercritical forward block $I_s^+=[i_\star,i_\star+s)$ satisfies

```math
x_{i_\star}\le
\left\lfloor\frac{q_{I_s^+}}{A_{I_s^+}-B_{I_s^+}}\right\rfloor,
\qquad
x_{i_\star}\equiv-B_{I_s^+}^{-1}q_{I_s^+}\pmod{A_{I_s^+}}.
```

The two congruences determine one class modulo
$B_{I_r^-}A_{I_s^+}$, and $x_{i_\star}$ is odd. Full-lap windows are
tautological; the open use is a proper controlled-radius interval/CRT
nonintersection.

### CTF-R3b — Amplitude cap and proper-window dichotomy

Put

```math
\varepsilon_{n,u}=n-u\log_2 3,
\qquad
\alpha=2^{1/u},
\qquad
\vartheta=2^{\varepsilon_{n,u}/u},
```

```math
Y_{n,u,H}
:=
\frac{2^{H-1}}{3(\alpha-1)(\vartheta-1)}.
```

Every first-return entrance amplitude obeys

```math
1\le x_i\le Y_{n,u,H}.
```

For

```math
r_\star
:=
\max\left\{
1,\
1+\left\lfloor\log_6Y_{n,u,H}\right\rfloor
\right\},
```

either $m\le2r_\star$, or every $x_i$ is uniquely determined by its proper
same-bridge radius-$r_\star$ two-sided CRT window. If $\ell_i$ is the distance
to the first positive repayment, then

```math
\ell_i
\le
\left\lfloor
\log_4\left(\frac{3Y_{n,u,H}-1}{2}\right)
\right\rfloor;
```

for an internal repayment, $2$ may be replaced by $5$.

### RE-R4a — Axis collapse and boxed Graver boundary

For every finite exponent set $S$ in the RE-R4 coprime quotient,

```math
\mathcal L_{n,u,S}\cap\mathbb Ze_s=D\mathbb Ze_s.
```

Hence no relation with support of size at least two is support-minimal; under
the lattice-primitive convention the only circuits are $\pm De_s$. The
Graver basis is

```math
\mathcal G(\mathcal L_{n,u,S})
=
\{\pm De_s:s\in S\}\cup\mathcal G_{\mathrm{mix}},
```

where each mixed atom satisfies

```math
|\operatorname{supp}g|\ge2,
\qquad
|g_s|<D.
```

Every positive relation decomposes into minimal positive zero-sum vectors
$h^{(j)}$ with

```math
\sum_{s\in S}h_s^{(j)}\le D.
```

These decompositions preserve box and sign data, but not bridge legality,
cyclic endpoint order, canonical rooting, nested caps, or least period.

### RT-R14a — Fixed-lift cycle reduction

Every edge of the RT-R14 lifted-cylinder map satisfies $k'\le k$, so $k$ is
constant on every directed cycle. At its common value $\bar k$,

```math
R(K')=H(K)-D_0\bar k,
\qquad
x_j\in[\mathsf U\bar k,\mathsf U(\bar k+1)),
```

```math
\bar k\le
\left\lfloor\frac{\mathsf V-4}{D_0}\right\rfloor.
```

Thus the unresolved noncoprime problem reduces to excluding directed cycles
of length at least two in finitely many scalar partial maps

```math
F_{\bar k}(R(K)):=H(K)-D_0\bar k.
```

With $W(K)=R(K)-H(K)$, every length-$p$ cycle satisfies

```math
\sum_{j=0}^{p-1}W(K^{(j)})=-pD_0\bar k.
```

## Task

Using State Packet 06 together with the post-packet results above, pursue the strongest theoretical progress you find promising toward resolving integer admissibility, including new deductions, structural reorganizations, or alternative routes suggested by the present obstruction picture; simple calculations or small tests are welcome when illuminating, but do not undertake complex computation or large-scale search. If valuable larger scale (yet tractable) computation searches would clarify, specific details on searches/compute targets may be returned as recommendations.
