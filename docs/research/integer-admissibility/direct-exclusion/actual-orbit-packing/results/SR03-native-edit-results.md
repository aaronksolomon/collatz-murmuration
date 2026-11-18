# SR03 — Native signed merger mass

2026-11-18. Canonical integration of independently reviewed SR03 statements.
This file follows the [Research Results File Standard](../../../../results-file-standard.md).
Principal ONYX3 signed-pair theorem with finite recovery and general initial clocks.
Source-preserving equation tags are retained; theorem IDs below are canonical.
[Adoption, independent reviews and dispositions](../../../coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

## Common Result Context

Use the positive integer shortcut map and accelerated odd map, with each
odd transition divided by its exact power of two. Division sums measure
shortcut time; odd depth is a different index. The imported finite
correction gate is [SRRP-R1](SR02-return-precision-results.md).
All below uses one actually supplied pair, not separate feasible profiles.

<a id="sr03-edit1"></a>
## SR03-EDIT1 — Signed-mass premerger law

**Status: Proved.** **Bound Result.**

Fix two distinct positive *odd* sources
$x<x+g$ with $g\ge2$ even.
Let their actual accelerated odd paths
have equal matched odd depth $r$,
equal total division counts, and a common
odd endpoint. Before their first common
matched odd state at depth $r_0$,
write the exact division sums $A_i,B_i$,
$\delta_i=A_i-B_i$, and

```math
q_i=\frac{2^{A_i}}{3^i},\quad
q_i'=\frac{2^{B_i}}{3^i},\quad
\mathcal M=\frac13\sum_{i<r}(q_i-q_i')_+,
\quad
\mathcal N=\frac13\sum_{i<r}(q_i'-q_i)_+.
\tag{T3.INT.22}
```

Here $\mathcal M,\mathcal N$ are **paired division-budget
masses**, not TOPAZ's height product $P$, the
actual minimum, an arithmetic rank or a source
probability. The exact comparison potential
$P_i=q_i'x_i'-q_i x_i$ satisfies

```math
P_{i+1}=P_i-\tfrac13(q_i-q_i'),\quad
P_0=g,\quad P_r=0,\quad
\mathcal M-\mathcal N=g.
\tag{T3.INT.23}
```

The integer/parity cases at each premerger odd
state give $q_i,q_i'\le4\mathcal M$.
The positive-offset identities
$q_i x_i=x+\tfrac13\sum_{j<i}q_j$
and the rival analogue give

```math
\boxed{
x_i\ge\frac{x}{4\mathcal M},\qquad
x_i'\ge\frac{x+g}{4\mathcal M}
\quad(i<r_0).
}
\tag{T3.INT.24}
```


**Proof of the native floor.** From the potential recurrence,
$-\mathcal N\le P_i\le\mathcal M$, hence $|P_i|\le\mathcal M$.
Write $P_i=q_i(2^{-\delta_i}x_i'-x_i)$. Before merger, for
$\delta_i<0$ the bracket is a nonzero odd integer; for $\delta_i=0$
a nonzero even integer; for $\delta_i=1$ a nonzero half-integer.
These cases give respectively $q_i\le\mathcal M,\mathcal M/2,2\mathcal M$.
If $\delta_i\ge2$, the single positive summand
$(q_i-q_i')/3\ge q_i/4$ is part of $\mathcal M$.
Thus always $q_i\le4\mathcal M$. Swap the paths; the opposite
positive mass is $\mathcal N\le\mathcal M$, giving the same bound
for $q_i'$. The positive-offset identities prove T3.INT.24.
The finite low-source gate follows from adopted SRRP-R1 on the original
path, since no premerger odd input lies below the stated floor.
Every intervening even input is larger than the following odd state;
initial halvings likewise descend toward the first odd state. Thus the
input minima are on the shared suffix (including its first odd input).

This is the principal native same-pair dependence;
the factor four is optimal. The older ordered source-gap
statement is $\mathcal N=0,\ \mathcal M=g$.

Append the two paths' **actual common continuation**
from the common odd state to a selected $Y$,
*either even or odd*. Their complete shortcut time
$n$ and complete odd-source count $u$ agree;
the first common odd state occurs at a synchronized
shortcut time $j_0$ because incoming total divisions
are equal. The finite condition

```math
\frac{|Y-x|}{x}<\frac d4,\quad
|\ n\ln2-u\ln3\ |\ge d,\quad
8u\mathcal M\le3dx,\quad 0<d\le1
\tag{T3.INT.25}
```

forces, by **the earlier SRRP-R1.3 finite gate**, an
actually visited odd input
$m_{\rm low}<2u/(3d)\le x/(4\mathcal M)$.
Thus it occurs on the common suffix, *possibly at*
its first common odd state; both paths' input minima
and recovery to $Y$ are shared. This claim
requires no upper attaining-time assumption.
It does not say that a low state must occur
*strictly after* this odd merger.

For general positive sources with initial even
halving strings, ONYX/03 §10.1 independently
establishes the analogous signed law by including
those initial division counts in $A_i,B_i$;
the corresponding source floors are
$s/(4\mathcal M)$ and $(s+g)/(4\mathcal M)$.
Keep that general-entrance extension in EDIT1
with its *actual initial clocks*. Do not
retroactively apply the two-odd-root proof
to an even padded source.


### Explicit initial clocks

Let distinct positive sources s<s+g have equal-length native shortcut prefixes with equal odd count k, ending at the same odd state. Write e=v_2(s), f=v_2(s+g), and use their first odd states x_0=s/2^e, y_0=(s+g)/2^f. Let a_i,b_i be the following exact odd-step exponents, and define

```math
A_i=e+\sum_{j<i}a_j,\qquad
B_i=f+\sum_{j<i}b_j,\qquad
A_k=B_k,\qquad
\delta_i=A_i-B_i,\qquad
q_i=2^{A_i}/3^i,\quad q_i'=2^{B_i}/3^i.
\tag{W3.52}
```

Now q_0 need not be 1. Nevertheless

```math
P_0=q_0'y_0-q_0x_0=g,\qquad P_k=0,\qquad
q_i x_i=s+\frac13\sum_{j<i}q_j.
\tag{W3.53}
```

The potential recurrence, M-N=g, native parity cases and all count/clock inductions are unchanged. Thus the premerger odd floors are s/(4M) and (s+g)/(4M), with the one-unit count and division-time consumers whenever their hypotheses hold. Initial even states halve toward their respective first odd states, so they do not create a new smaller input minimum. Equal remaining itineraries at a common odd state still synchronize the original shortcut clocks.

A distinct equal-count/equal-time pair cannot already have the same first odd state: determinism would make the remaining division totals equal, hence e=f and the original roots equal. Nor can k=0 occur for a distinct pair. These observations remove the degenerate initial cases. The finite recovery gate $8u\mathcal M\le3ds$ forces s>2 even when g=1.


### Native sharpness of the constant

Choose integers s>=2 with s congruent to 2 modulo 6 and t>=0. Put

```math
m=7+36t,\qquad
d=\frac{2^{s+1}+1}{9},\qquad
g=2d,\qquad
x=\frac{2^{s+4}m-7}{9},\qquad y_0=x+g.
\tag{W3.9}
```

These are positive odd roots and a positive even gap. Their exact exponent words are

```math
a=(2,s+2,1),\qquad b=(1,s+1,3),
\qquad A_3=B_3=s+5.
\tag{W3.10}
```

The matched odd states are

```math
\begin{array}{c|ccc}
 &i=1&i=2&i=3\\ \hline
x_i&(2^{s+2}m-1)/3&m&(3m+1)/2\\
y_i&2x_1+3d&4m+1&(3m+1)/2 .
\end{array}
\tag{W3.11}
```

All displayed intermediate states are odd. Substitution into 3x_i+1 gives exactly the valuations in (W3.10): in particular 3m+1=2(11+54t). The first common odd index is 3, and the division-sum difference is $\delta_i=A_i-B_i=(0,1,2,0)$; hence $\mathcal N=0$ and $\mathcal M=g$.

Moreover,

```math
\frac{g m}{x}
=\frac{(2^{s+2}+2)m}{2^{s+4}m-7}
\longrightarrow\frac14\qquad(s\to\infty).
\tag{W3.12}
```

Hence no constant C<4 can replace 4 uniformly in the premerger floor T3.INT.24. Taking m to grow also gives g/x->0. For example t=2^(s^2) makes g=x^(o(1)), while retaining the same limiting ratio.

This optimality concerns the general native pair-level class. The reference exponent s+2 is larger than 2; no optimality within a particular gate-free language in {1,2} is asserted.

This is a sharpness control for the depth/gap law. Its three-odd-step selected endpoint is far below x as s grows. It supplies no positive-precision return. Its shortcut duration is within SRRP-R2's asymptotically controlled start/time scale, and its fixed odd depth is not a hard cycle adversary.


## Open boundary

A source gap does not bound signed mass in general. The one-unit reversal
bounds and the deficit-two counterfamily remain at their reviewed source with
explicit count/clock guards; neither is imported as a universal precision law.
This theorem requires an actual coalescing pair and does not supply one for an
arbitrary path. The general-entrance floor does not generalize REC3 automatically.

## Source and review map

Derived from [2026-11-16-sr03-TOPAZ3-04-prop.md](../../../coordination/rounds/sr03/2026-11-16-sr03-TOPAZ3-04-prop.md), with exact source
pins, independent delta review and integration changes recorded in the adoption
receipt above. Historical proposals and reviews remain frozen. No external
priority claim or generic cycle exclusion is asserted.
