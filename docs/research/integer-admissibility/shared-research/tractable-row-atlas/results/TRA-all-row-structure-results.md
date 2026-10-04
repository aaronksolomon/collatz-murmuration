# All-row state windows, support and local placement

Date: 2026-10-03. Status: proved structural consequences; no cycle exclusion.
This file follows the [results standard](../../../../results-file-standard.md).
[Work ledger](../work/tractable-row-atlas-work-02.md).

## Common Result Context

Let $n=u+z$, $0<z<u$, and $D=2^n-3^u>0$, with no coprimality assumption.
Root a binary cyclic word at a maximum-walk cut, so its prefix one-count
$N(j)$ satisfies $nN(j)-uj\ge0$. Write

```math
U_t=\lfloor tz/u\rfloor,\quad m_t=t+U_t,\quad
j_t=m_t-L_t,\quad a_t=U_{t+1}-U_t,\quad
g_t=a_t+L_t-L_{t+1}\ge0,\quad L_0=L_u=0,
\tag{TRA-AS.1}
```

where $j_t$ are the one-positions, $j_u=n$ and $L_t\ge0$.
Every cyclic word has such a cut; ties are allowed. Let

```math
\rho(L)=\sum_{t=0}^{u-1}2^{m_t-L_t}3^{u-1-t},\quad
M=\rho(0)/D,\quad \Lambda=2^n/3^u,\quad
2^{1+g_t}X_{t+1}=3X_t+1.
\tag{TRA-AS.2}
```

$X_t$ denotes the positive rational periodic solution. From TRA-S136 onward
assume these are the odd states of an actual least-period positive integer
cycle; hence they are pairwise distinct. No minimum-state rooting is assumed.
Define $C=\#\{t:L_t\ne L_{t+1}\}$, $H=\max_t L_t$,
$\sigma=\#\{t:L_t>0\}$ and $\operatorname{rise}(L)=\sum_t(L_{t+1}-L_t)_+$.

Imported proved foundations: [CC-R11](../../../../cycle-bounds/cycle-bounds-results.md#cc-r11--explicit-two-log-denominator-lower-bound)
gives $D>2^n/(1000n^{13.3})$;
[RWZ-R2/R3](../../../direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md)
supply backward ternary separation and mechanical edit-factor counting;
[DX-R18](../../../direct-exclusion/preimage-cover/results/DX-factor-results.md)
supplies the marker-code argument. The gcd-free version of that coding step
is proved explicitly below, rather than importing DX's coprime common context.

## TRA-S135 — gcd-free mechanical state ceiling

**Status: proved. Bound Result.** For every rational profile in TRA-AS.1,

```math
0<X_t<2^{L_t+1}M,\qquad
M<\frac{1000}{3}u n^{13.3}<\frac{1000}{3}n^{14.3}.
\tag{TRA-S135.1}
```

**Proof.** Extend $m_{t+u}=m_t+n$. At the mechanical profile,

```math
X_t(0)=D^{-1}\sum_{r=0}^{u-1}2^{m_{t+r}-m_t}3^{u-1-r}.
\tag{TRA-S135.2}
```

The floor difference is either $\lfloor rn/u\rfloor$ or
$\lceil rn/u\rceil$, so $M\le X_t(0)<2M$; the $r=0$ summand is never
doubled. Set $Y_t=2^{-L_t}X_t$. The recurrence becomes
$2^{1+a_t}Y_{t+1}=3Y_t+2^{-L_t}$. Its cyclic inverse has positive
coefficients, giving $0<Y_t\le X_t(0)$. Finally each mechanical numerator
summand is less than $2^n/3$, since $2^{n/u}>3$. Thus
$\rho(0)<u2^n/3$; divide by the CC-R11 bound. $\square$

**Scope.** This extends the state-ceiling portion of TRA-S105 to arbitrary
gcd. It does not extend any coprime filter dictionary or grant distinctness
to a repeated rational profile.

## TRA-S136 — low-height factor injection

**Status: proved. Bound Result.** Put

```math
s_h=\min\{s\in\mathbb Z_{\ge1}:3^s\ge2^{h+1}M\},\quad
B_n=\log_3((1000/3)n^{14.3}),\quad a=\log_3 2.
\tag{TRA-S136.1}
```

For $1\le s<u$ with $3^s\ge2^{h+1}M$, and with $p_{\mathbf g}(s)$
the number of cyclic past gap factors of length $s$,

```math
\#\{t:L_t\le h\}\le p_{\mathbf g}(s)
\le\min\{1+s\#\{t:g_t>0\},\ s+1+sC\},\qquad
s_h\le\max\{1,\lceil a(h+1)+B_n\rceil\}.
\tag{TRA-S136.2}
```

**Proof.** Equal past gap factors imply $3^s\mid X_t-X_{t'}$: compose
the common odd-step recurrence and use that powers of two are units modulo
$3^s$. The two distinct low-height states differ by less than $2^{h+1}M$,
contradicting this divisibility. For the first upper bound every factor except
the all-zero factor contains a positive gap, and each such site meets at most
$s$ starts. For the second, the mechanical gap word has at most $s+1$ factors:
its floor-coding thresholds partition the unit interval into at most $s+1$
classes, even when only a subset of rational starts occurs. Each changed edge
alters at most $s$ factors. The depth bound follows from TRA-S135. $\square$

**Discussion.** At height $h=O(\log n)$, positive low-height density forces
$\Omega(u/\log n)$ changed edges. This is a scope extension and reassembly
of RWZ's mechanism, not a second entropy resource.

## TRA-S137 — temporal-change floor

**Status: proved for $u\ge512$. Bound Result.**

```math
u-1\le[a(C+1)+B_n+1](C+1),\qquad
C+1\ge\frac{\sqrt{(B_n+1)^2+4a(u-1)}-(B_n+1)}{2a}.
\tag{TRA-S137.1}
```

Consequently, uniformly along these rows,

```math
C\ge\left(\frac1{\sqrt{\log_3 2}}+o(1)\right)\sqrt u,
\qquad
\operatorname{rise}(L),\sigma\ge
\left(\frac1{2\sqrt{\log_3 2}}+o(1)\right)\sqrt u.
\tag{TRA-S137.2}
```

**Proof.** Positive rises are unit steps, so $H\le\operatorname{rise}(L)\le C$,
and $C\le2\operatorname{rise}(L)$ and $C\le2\sigma$. Also $H\le z-1$.
For $u\ge512$, $s_H<u$: by TRA-S135,
$2^{H+1}M<2^{u-1}(1000/3)(2u)^{15}<3^{u-1}$.
The last comparison at $512$ reduces to $3^{512}>1000\,2^{661}$,
which follows from $3^{504}>2^{798}$; the ratio increases thereafter.
Apply TRA-S136 to all $u$ phases at height $H$:
$u-1\le s_H(C+1)$ and $s_H\le a(C+1)+B_n+1$.
Solve the quadratic and use $B_n=O(\log u)$. $\square$

## TRA-S138 — all-row linear support and numerator headroom

**Status: proved on the actual least-period domain with $\log_2 n>37$.
Bound Result.**

```math
\sigma>u/2048,\qquad
\rho(0)-\rho(L)>u3^u/24576,\qquad
\frac{X_0}{M}<1-\frac1{8192\Lambda}.
\tag{TRA-S138.1}
```

**Proof.** We first extend the selected-start coding inequality of DX-R18.2
without importing its coprime context. A physical mechanical factor of length
$r$ is determined by the floor thresholds of
$\lfloor(k+hu)/n\rfloor$, $1\le h\le r$, on the occurring start residues.
There are at most $r+1$ classes; noncoprimality restricts the starts or merges
thresholds and cannot increase the count.

For $2\ell<n$, let $N$ selected physical starts have distinct length-$\ell$
output factors. The mechanical-to-legal edit has exactly
$\operatorname{rise}(L)$ inserted zeros and the same number of deleted zeros.
Label inserted output zeros $i$, the retained one preceding a deleted zero $d$,
and other retained positions $k$. A length-$2\ell$ mechanical factor and
$\ell$ labels decode the output factor: $i$ consumes no input, $k$ one bit,
$d$ the current one and its following deleted zero. There are at most
$2\ell+1$ mechanical input factors. Each edit marker meets at most $\ell$
selected windows. Assign probabilities $p,p,1-2p$ to the labels, where
$p=\operatorname{rise}(L)/N<1/3$, and uniform input-factor probability.
Distinct codes have total probability at most one. Arithmetic-geometric mean
and the marker incidence bound give

```math
\log_2N\le\log_2(2\ell+1)+\ell\operatorname{EditEnt}(p),\qquad
\operatorname{EditEnt}(p)=-2p\log_2p-(1-2p)\log_2(1-2p).
\tag{TRA-S138.2}
```

At $p=0$ there are at most $2\ell+1$ codes; for $p\ge1/3$ uniform labels
give the same bound with $\operatorname{EditEnt}(p)=\log_2 3$.
This proves the needed gcd-free coding step.

Set $\ell_0=\min\{\ell\ge1:2^\ell\ge2M\}$ and $N_0=u-\sigma$.
Zero-height odd states lie in $(0,2M)$ and are distinct. Equal physical
length-$\ell_0$ parity factors would force their difference divisible by
$2^{\ell_0}$, so the $N_0$ factors are distinct. Suppose
$\sigma\le u/2048$. Then $N_0\ge2047u/2048$ and
$\operatorname{rise}(L)/N_0\le1/2047<1/1024$.
On $0\le p\le1/1024$, the elementary entropy estimate
$\operatorname{EditEnt}(p)\le23/1024$ holds: use
$-2p\log_2p\le20/1024$ and
$-(1-2p)\log_2(1-2p)\le2p/\ln2<3/1024$.
Writing $L_n=\log_2n>37$, TRA-S135 gives
$\ell_0<15L_n$, $2\ell_0<n$ and
$\log_2(2\ell_0+1)<L_n/2$. Thus TRA-S138.2 gives
$\log_2N_0<(857/1024)L_n$, whereas $n<2u$ and $N_0>u/2$ give
$\log_2N_0>L_n-2>(857/1024)L_n$, a contradiction.

Finally,

```math
\rho(0)-\rho(L)=\sum_t2^{m_t}3^{u-1-t}(1-2^{-L_t})
>\sigma3^{u-1}/4.
\tag{TRA-S138.3}
```

Indeed $L_0=0$ and, for supported $t\ge1$, $2^{m_t}3^{u-1-t}>3^{u-1}/2$
and $1-2^{-L_t}\ge1/2$. Insert the support bound, then divide by
$\rho(0)<u2^n/3$ to obtain the headroom claim. $\square$

**Scope.** The explicit size condition avoids silently importing a cycle-size
floor. On coprime rows this is the existing edit-entropy mechanism with an
explicit conservative constant. On other rows it is a state-window/coding
scope extension. Headroom is a corollary, not an independent arithmetic charge;
no noncoprime Ferrers-sheet mass dictionary is asserted.

## TRA-S139 — local low-band placement

**Status: proved. Bound Result.** Let $s=s_h<u$. For a consecutive cyclic
interval $I$ of $R\le u$ vertices with $R\ge s+1$ and $L_t\le h$ on $I$,
let $C_I$ count changed edges internal to that interval. Then

```math
R\le2s+1+sC_I.
\tag{TRA-S139.1}
```

In particular a constant-height plateau at height $h$ has length at most
$2s_h+1$ whenever $s_h<u$; at height $O(\log n)$ this is $O(\log n)$.

**Proof.** Exactly $R-s$ vertices have their past $s$-edge window wholly
inside $I$. TRA-S136 makes their factors distinct. Windows avoiding changed
edges contribute at most $s+1$ mechanical factors; each internal changed edge
meets at most $s$ selected windows. Hence $R-s\le s+1+sC_I$. $\square$

## Boundary and source map

These are necessary structure theorems. Long high-height regions and compatible
weighted placement remain possible; none of these bounds yields exclusion or
an attained child/filter.

- TRA-S135: BISON GCG1, independently accepted by KITE10/15.
- TRA-S136–S139: BISON GPD1–GPD7, independently accepted by HERON10/13;
  the explicit gcd-free marker-code proof above implements its GPD5 repair.
- GPD3 is merged infrastructure; GPD6 is a supporting consequence within
  TRA-S138. Original RWZ/DX mechanisms retain their credit.

Exact source/review pins and pruning dispositions are in the
[CR10 integration receipt](../../../coordination/rounds/cr10/2026-10-03-cr10-LOP8-13-int.md).
