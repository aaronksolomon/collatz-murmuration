# Screened common carrier: frozen CR03-R1 model

Date: 2026-09-24. Status: Canonical definition and imported-proved soundness
composition; frozen CR03-R1. This comparator receives no theorem ID.

This file follows the [results standard](../../../../results-file-standard.md).
[Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-05-rev.md).

Source: RABT1/03 Entry 1, blob
`414c4dbf738dc0a59852ddca13b0f50b03c6eaaf`; screened-response proof blob
`4db821113cca2a16ad75b1639555aeec9ce1f260`. The latter is preserved at that
reviewed revision; its canonical checkout has only a later Markdown-link repair.

## Common Result Context

Import unchanged from the [frozen CR03-R0 model](RR-saturated-carrier-model.md)
the positive coprime domain, all-rise/mechanical record policy, all terminal-gap
strata, candidate set $J_\theta$, complete old common-source relation, original
integer anchors/segments/injections, predecessor source supports and
one-generation successor source equalities/screens.

For a legal profile $L\in\mathscr C_\theta$, let
$\chi(L)=\operatorname{chg}(L)$, let $H$ be the record maximum height, and let
$N_h(L)$ be DX-R17's effective physical low-height count. Put

```math
b=\min\{j\ge1:2^j\ge3m_{\rm mech}+1/2\},\qquad
\ell_H=\min\{j\ge1:2^j\ge3\,2^H m_{\rm mech}+1/2\}.
\tag{RR-SCR.1}
```

## Screened legal profiles

The per-profile screen $G(\theta,x;L)$ consists of the applicable imported
conditions

```math
\ell_H<n\Longrightarrow
n\le \ell_H+1+R+(\ell_H-1)\chi(L),
\tag{RR-SCR.2}
```

```math
N_h(L)\le h+b+1+R+(h+b-1)\chi(L)
\qquad(0\le h\le H),
\tag{RR-SCR.3}
```

and, when $2(h+b)<n$,

```math
N_h(L)\le(2(h+b)+1)
2^{(h+b)\operatorname{EditEnt}(R/N_h(L))}.
\tag{RR-SCR.4}
```

For $g=1$ and $n/u<5/3$, also impose the applicable DX-R25 terminal two-edge
floor at the supplied root class. Outside its hypotheses no six-class table is
imposed.

For $y\in\mathscr R^{\rm CR03-R0}(\theta,x)$, derive the original anchor tuple
$x_A(y)$. Let $F_i(x_A)$ be the exact original-carrier height projection
intersected with every original DX-R24 predecessor support, every original
one-generation successor singleton, and the fixed anchor height when
applicable. No second generation is taken. Define

```math
\mathscr C^{\rm scr}_\theta(x,x_A)
=
\{L\in\mathscr C_\theta:
G(\theta,x;L),\ L_i\in F_i(x_A)\ \forall i\}.
\tag{RR-SCR.5}
```

The frozen screened relation is

```math
\boxed{
\mathscr R^{\rm CR03-R1}(\theta,x)
=
\left\{
y\in\mathscr R^{\rm CR03-R0}(\theta,x):
y\in\operatorname{conv}\{2^{-L}:L\in\mathscr C^{\rm scr}_\theta(x,x_A(y))\}
\right\}.}
\tag{RR-SCR.6}
```

Each positive-weight support profile passes all listed gates simultaneously.
The profile's own root need not equal $x$, and its unobserved states need not be
integers. Separate supported marginals or separate legal allocations are
insufficient.

## Zero-soundness and boundary

**Status: Imported proved / composition.** Every genuine positive coprime zero
selects its usual all-rise/mechanical record and belongs to CR03-R1 by the point
mass on its actual legal profile:

```math
L\in\mathcal Z_{u,z}\Longrightarrow
2^{-L}\in\mathscr R^{\rm CR03-R1}(\theta(L),x_L).
\tag{RR-SCR.C6}
```

**Proof.** CR03-R0 soundness supplies the old relation; the actual neighbor
heights supply the sets $F_i$; and the imported DX global conditions hold on
that same profile. Its point mass therefore satisfies (RR-SCR.6).

The model proves no converse, nonemptiness, row exclusion, signed/noncoprime
transfer or neutral descent. It still omits unobserved integer trajectories,
further neighbor generations, discrete middle attainment, basin floors, full
factor-injectivity words and repository theorems not listed in the frozen
comparator ledger. It is a research comparator, not every known necessary
condition.
