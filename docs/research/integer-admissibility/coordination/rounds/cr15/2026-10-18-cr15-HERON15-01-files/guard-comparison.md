# H15C1 — H15-PIN1 versus ENV1: exact guard comparison

Author: **H15C1**, internal analytic comparison requested by HERON15.
Status: **ACCEPT the guard implication; exact nonempty separation derived below.**
No repository or remote writes, numerical searches, code experiments, external
models, installations or formal checks were used. Arithmetic below was derived
analytically. Tool execution was limited to source inspection and document hashing.

Sources:

- H15-PIN1.1–2 in HERON15/01, Git blob
  `8c7e309b4fa78514875e98bbe653e598dacd0c2c`, SHA-256
  `09633545962a15437fc322cb6badbcd950f4f17f738adf1f9e7138cdfbb9f736`.
- ENV1.1–7 in OTTER15/01, remote Git blob
  `dd595e7e937be78037bf370c2d89170a9327f945`.
  The local mirror's SHA-256 is
  `173fb832012ed0849ac59155450df64b3aff022e245783fbf727df15b8aa40de`;
  removing exactly one final LF reproduces the cited remote Git blob.

## 1. Shared domain and implication

The two gluing statements have the same underlying local domain: one original
canonical legal word, one proper positive odd native integer segment from an
original source under its physical cap, and one positive odd receiver under
its own cap in the exact past class of that same segment. Neither imposes
the source's own past PIN, every interior physical cap, the full rooted
endpoint, both scalars or a closing cyclic vector.

Put

```math
C=2^{L_v}M=U_v/2>0,\qquad K=2^\Delta,\qquad
A=3^s,\qquad R=X_v^{\rm mech}/X_t^{\rm mech}>0.
```

The printed guards are

```math
\begin{aligned}
\mathrm{H15}:&\quad A\ge C\ \text{and}\ K\ge C,\\
\mathrm{ENV1}:&\quad A\ge C\max\{1,R\}.
\end{aligned}
```

The mechanical segment itself has a strictly positive chronological numerator
`B_mech`, so

```math
KX_v^{\rm mech}=AX_t^{\rm mech}+B_{\rm mech},\qquad
R=\frac{A}{K}+\frac{B_{\rm mech}}{KX_t^{\rm mech}}>\frac{A}{K}.
```

Consequently ENV1 gives `A >= C` and

```math
A\ge CR>C\frac{A}{K}\quad\Longrightarrow\quad K>C.
```

**Therefore ENV1's displayed seam guard always implies H15-PIN1's
displayed seam guard on the shared domain.** No coprimality, determinant
factorization, height bound or detuning restriction is added. The inequality
for `K` is strict even when ENV1's guard holds at equality.

This comparison concerns the sufficient **gluing selectors**. It does not
absorb or supersede ENV1.A's separate envelope for positive real trajectories.
It also does not assert that either selector is necessary for a particular
local seam to close.

## 2. An exact mechanical family for checking nonemptiness

Use the words

```math
W=(1,2,1,2,2,1,2,2),\qquad V=(1,2,2).
```

For each positive integer `k`, the mechanical word on

```math
(u_k,n_k)=(8k+3,13k+5)
```

is exactly `W^k V`. To check this directly, write

```math
\frac{13k+5}{8k+3}=\frac{13}{8}+\frac{1}{8(8k+3)}.
```

For `0 <= j < u_k`, the added term `j/(8u_k)` is below `1/8`.
The fractional part of `13j/8` is a multiple of `1/8`, at most `7/8`.
Thus

```math
\left\lfloor\frac{n_kj}{u_k}\right\rfloor
=\left\lfloor\frac{13j}{8}\right\rfloor\quad(0\le j<u_k).
```

The final endpoint floor is `n_k`; the trailing three increments are
`(1,2,2)`. The length-eight increments of `floor(13j/8)` are `W`,
which proves the claimed full mechanical word. All physical heights are zero.

The exact affine data are

```math
(P_W,A_W,B_W)=(8192,6561,14501),\qquad
(P_V,A_V,B_V)=(32,27,23).
```

For the first block, `W=(1,2,1,2,2)V`, and
`B_W=27*319+256*23=14501`; the five-step numerator is
`319=81+54+72+48+64`. Composition therefore gives

```math
\begin{aligned}
D_k&=32\,8192^k-27\,6561^k,\\
\rho_k&=27\cdot14501
\sum_{j=0}^{k-1}8192^j6561^{k-1-j}+23\,8192^k,\\
M_k&=\rho_k/D_k.
\end{aligned}
```

These are finite exact identities for a specified word, not sampled estimates.

## 3. The proposed `(19,31)` calibration does not separate the guards

For `k=2`, the word is `W W V` and

```math
\begin{aligned}
D_2&=985222181,\\
\rho_2&=27\cdot14501(8192+6561)+23\cdot8192^2\\
&=7319701703.
\end{aligned}
```

In particular,

```math
67D_2-9\rho_2=132570800>0.
```

Thus `M_2 < 67/9`. This row is not a separating example: the proposed
two-step local history satisfies both printed guards. Preserve this failed
calibration explicitly; do not cite it as evidence of strictness.

## 4. `(27,44)` gives a nonempty separation

For `k=3`, the canonical mechanical word is `W W W V`, with

```math
\begin{aligned}
D_3&=2^{44}-3^{27}=9966588559429,\\
8192^2+8192\cdot6561+6561^2&=163903297,\\
\rho_3&=27\cdot14501\cdot163903297+23\cdot8192^3\\
&=76816949883943.
\end{aligned}
```

The two exact sign certificates are

```math
\begin{aligned}
9\rho_3-67D_3&=23591115473744>0,\\
8D_3-\rho_3&=2915758591489>0.
\end{aligned}
```

Therefore, with `M=M_3`,

```math
\frac{67}{9}<M<8.
```

Take the original phase-zero two-step prefix `(1,2)`. It is proper since
`2<27`, and its data are

```math
t=0,\quad v=2,\quad s=2,\quad L_t=L_v=0,\quad
\Delta=3,\quad P=8,\quad A=9,\quad B=5.
```

The local history and receiver are

```math
11\longmapsto17\longmapsto13,\qquad y=13.
```

Both outgoing exponents are exact: `3*11+1=2*17` and
`3*17+1=4*13`. The original receiver attachment is exact:

```math
8\cdot13-5=9\cdot11.
```

Both source and receiver meet their strict physical caps since

```math
11<13<\frac{134}{9}<2M=U_0=U_2.
```

Thus the shared local class is genuinely nonempty. The actual join is `z=y=13`.

**H15 fires.** Its guard is

```math
\min(2^\Delta,3^s)=\min(8,9)=8\ge M.
```

**ENV1's printed guard does not fire.** The mechanical prefix identity gives

```math
R=\frac{X_2^{\rm mech}}{X_0^{\rm mech}}
=\frac{9M+5}{8M}>1.
```

Hence ENV1's guard on this same local class is equivalent to

```math
18\ge 2M\frac{9M+5}{8M}
\iff 72\ge9M+5
\iff M\le\frac{67}{9},
```

which fails by the exact sign certificate above.

**Precise conclusion:** H15-PIN1.2 is a strictly less restrictive
sufficient gluing selector than ENV1.6 on their shared declared local
ordinary-integer domain. Strictness is witnessed by an admitted original
word and actual local integer history, rather than an empty cap class.

## 5. Lost gates and review status

The displayed history does not satisfy every genuine-target gate. Its
interior value `17` exceeds the original phase cap, since `2M<16<17`.
The canonical source `11` exceeds the stricter actual rooted bound `M<8`;
indeed the complete mechanical word's rational root is `M`, not `11`.
No full length-27 assignment, both global scalars, large basin, full endpoint,
outside joins or actual least period is supplied. These conditions are
omitted by both local gluing statements, so they do not impair the declared
separation, but they block any transfer to a hard-domain scalar family or
cycle-exclusion claim.

The result is a comparison of two uses of the same cap/native-history
information. ENV1.A's real envelope remains useful and independently typed;
no new conserved scalar or additional determinant resource is claimed.

This comparison and its `(27,44)` calibration are new analytic work by H15C1.
They should receive an independent delta review if incorporated into a new
published compact. H15C1's earlier noncoauthor ACCEPT receipt remains confined
to the original frozen HERON15/01 hash listed above.
