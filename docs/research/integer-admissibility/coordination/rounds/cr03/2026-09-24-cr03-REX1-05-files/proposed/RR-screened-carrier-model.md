# Screened common carrier: frozen CR03-R1 model

Date: 2026-09-24. Status: proposed canonical model definition for phase-2 integration; no theorem ID. Source: RABT1/03 Entry 1, independently reviewed in cr03/REX1/05.

This file is the exact shared comparator used by the second CR03 wave. It preserves every CR03-R0 clause and adds one common distribution on same-record legal profiles which simultaneously obey the original state-conditioned height supports and the explicitly imported global screens.

## Definition

Import unchanged from CR03-R0 the positive coprime domain, all-rise/mechanical record policy, all terminal-gap strata, candidate set (J_\theta), complete old common-source relation, original integer anchors/segments/injections, predecessor source supports and one-generation successor source equalities/screens.

For a legal profile (L\in\mathscr C_\theta), let (chi(L)=\operatorname{chg}(L)), let (H) be the record maximum height, and let (N_h(L)) be DX-R17's effective physical low-height count. Put
[
b=\min\{j\ge1:2^j\ge3m_{\rm mech}+1/2\},qquad
\ell_H=\min\{j\ge1:2^j\ge3\,2^H m_{\rm mech}+1/2\}.
]

The per-profile screen (G(\theta,x;L)) consists of the applicable imported conditions
[
\ell_H<n\Rightarrow
n\le \ell_H+1+R+(\ell_H-1)\chi(L),
]
[
N_h(L)\le h+b+1+R+(h+b-1)\chi(L)
\qquad(0\le h\le H),
]
and, when (2(h+b)<n),
[
N_h(L)\le(2(h+b)+1)
2^{(h+b)\operatorname{EditEnt}(R/N_h(L))}.
]
For (g=1) and (n/u<5/3), also impose the applicable DX-R25 terminal two-edge floor at the supplied root class. Outside its hypotheses no six-class table is imposed.

For (y\in\mathscr R^{\rm CR03-R0}(\theta,x)), derive the original anchor tuple (x_A(y)). Let (F_i(x_A)) be the exact original-carrier height projection intersected with every original DX-R24 predecessor support, every original one-generation successor singleton, and the fixed anchor height when applicable. No second generation is taken.

Define
[
\mathscr C^{\rm scr}_\theta(x,x_A)
=
\{L\in\mathscr C_\theta:
G(\theta,x;L), L_i\in F_i(x_A)\ \forall i\}.
]

Then
[
\boxed{
\mathscr R^{\rm CR03-R1}(\theta,x)
=
\left\{
y\in\mathscr R^{\rm CR03-R0}(\theta,x):
y\in\operatorname{conv}\{2^{-L}:L\in\mathscr C^{\rm scr}_\theta(x,x_A(y))\}
\right\}.}
]

Each positive-weight support profile passes all listed gates simultaneously. The profile's own root need not equal (x), and its unobserved states need not be integers. Separate supported marginals or separate legal allocations are insufficient.

## Soundness

Every genuine positive coprime zero selects its usual all-rise/mechanical record and belongs to CR03-R1 by the point mass on its actual legal profile: CR03-R0 soundness supplies the old relation; its actual neighbor heights supply the (F_i); and the imported DX global conditions hold on that same profile.

Thus CR03-R1 is a sound strengthening of CR03-R0. It proves no converse, nonemptiness, row exclusion, signed/noncoprime transfer or neutral descent.

## Boundary

The model still omits unobserved integer trajectories, further neighbor generations, discrete middle attainment, basin floors, full factor-injectivity words and other repository theorems not listed in the frozen comparator ledger. It is a research comparator, not every known necessary condition.
