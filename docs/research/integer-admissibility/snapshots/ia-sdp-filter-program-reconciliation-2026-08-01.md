# IA SDP/Filter Program Reconciliation

Date: 2026-08-01

Status: accepted strategy snapshot; theorem status remains governed by the
named results files

## Proved Change

- `SDP-R18c` proves that every legal cap deletion satisfies
  $\delta(L')\ge\delta(L)$; cap descent is height descent, not rank descent.
- `SDP-R18d` identifies every legal child with deletion of an upper filter
  and reduces neutrality to $G_F(\gamma^{-1})=0\pmod{|D|}$.
- `SDP-R18e` writes a $k$-generated filter as an ordered path of at most
  $2k-1$ principal-cone tokens and adjacent joins.
- `CTF-R19b` gives inclusion-minimal projected-zero, projected-cap-primitive
  atoms of unbounded $\delta$ modulo the proper divisor $5$; proper-factor
  rank cannot control the full-$D$ problem.
- `CTF-R19c` gives exact cap endpoint flux, the integral-response return
  criterion, and the split $\delta=f_1+d_-$. Under `SDP-R8`, the open
  rank-$41$ implication `CTF-CF41` is sufficient for positive-cycle
  exclusion.

## Accepted Program Consequence

The lead coprime target is now full-scale neutral-filter existence:

```math
\begin{gathered}
L\ne0,\qquad
C_L(\gamma^{-1})=0\pmod D,\qquad
\delta(L)\ge41
\\
\Longrightarrow
\exists\ \varnothing\ne F\subsetneq I(L)
\text{ an upper filter with }
G_F(\gamma^{-1})=0\pmod D.
\end{gathered}
```

`CTF-CF41` is the cap-ribbon specialization. A general proof may instead
use the principal-cone path valuation of `SDP-R18e`.

## Demotions And Retained Boundaries

- Universal cap descent `CTF-C1` and sharp atomic classification
  `CTF-C2` remain open but are stronger than the positive branch needs.
- Same-bridge rank/acyclicity, peel-debt absorption, height-two neutral
  classification, and uniform tight-ray return remain source-local tools or
  open statements; none is a lead core-spine result.
- Coprime rank three is closed. Prime-power and proper-quotient cancellation
  cannot by themselves supply the required full-$D$ neutral filter.
- The noncoprime finite-map/sheet-semimodule branch remains a separate live
  closure debt.

