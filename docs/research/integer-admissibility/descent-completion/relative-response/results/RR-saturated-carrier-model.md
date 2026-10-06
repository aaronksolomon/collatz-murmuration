# Saturated all-rise carrier: frozen CR03-R0

Date: 2026-09-24. Status: Canonical definition and imported-proved soundness composition; unchanged CR03-R0.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

Source: RABT1/01 Entry 2, frozen at `32d5e452228f845071ddcc066934bcf8dd2f1ed1`, original blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`; reviewed in REX1/02. The restatement below preserves that exact mathematical object. It receives no new theorem number.

## Common Result Context

Import the complete [canonical CR02-R0 definition](RR-common-carrier-model.md), including RR-CAR.1–.16 and its C6 inclusion. In particular

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,
\quad m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad\omega_t=2^{m_t}3^{u-1-t}.
\tag{RR-SAT.1}
```

The legal bridges satisfy $L_0=L_u=0$, $L_t\ge0$, $L_{t+1}\le L_t+a_t$; their gaps are $g_t=a_t+L_t-L_{t+1}$ and physical odd positions $j_t=m_t-L_t$. Put $\mathbf y(L)=(2^{-L_t})_t$, $\rho(L)=\sum_t\omega_t2^{-L_t}$, and $\mathcal Z_{u,z}=\{L:D\mid\rho(L)\}$. Rooting is maximum-walk, not orbit-minimum. Write $v=\operatorname{Green}(y)$ for RR-CAR.3's positive linear response, with $2^{1+a_t}v_{t+1}-3v_t=y_t$.

## Exact all-rise records and geometric carrier

For a bridge of positive rise $R$, use exactly the GC-R11 policy

```math
O=\{t:L_{t+1}=L_t+1\},\quad \ell=2,\quad W_t=11\ (t\in O),
\quad A=\{0,1,u-1\}\cup O\cup(O+1),
\quad |O|=R,\quad K=\min(u,2R+3),\quad M=R.
\tag{RR-SAT.2}
```

The record $\theta$ contains row, terminal gap $1\le g\le z$, complete height histogram $c$, exact rise $R$, original anchor locations/heights $h=L|_A$, and those factors. All consistency, physical overlap, induced-anchor and next-odd conditions of RR-CAR.5–.6 remain imposed. In particular $h_0=h_1=0$, $h_{u-1}=g-1$, recorded rising endpoints differ by one at an $a_t=1$ edge, and all other consecutive anchor intervals are nonincreasing. $\mathscr C_\theta$ is the set of all legal bridges with these data, NOT a zero set. Empty or inconsistent carriers reject.

For $R=0$, use separately $L=0$, $g=1$, $c_0=u$, $A=\{0,1,u-1\}$, $O=\{0\}$, $W_0=11$, and $(\ell,K,M)=(2,3,1)$. This auxiliary $O$ is NOT a rise set; no rising-source equality is imposed on it. Its geometric source hull is $\{\mathbf1\}$.

Set

```math
\mathscr P^{\rm sat}_\theta=\operatorname{conv}\{\mathbf y(L):L\in\mathscr C_\theta\}.
\tag{RR-SAT.3}
```

The hull is taken AFTER mapping actual integer legal bridges. It is not the image of a fractional transportation polytope. A decomposition uses one common distribution on profiles sharing the entire record. Neither its size nor this definition asserts a fast optimizer.

## Unchanged root set and inherited relation

The candidate set is EXACTLY RR-CAR.7. With $b=n-g-3$, $v_*=u-3$ and $c_g=5\cdot3^{u-2}+2^{n-g-1}$,

```math
\begin{gathered}
p_i^+=\min\{m_{i+2}-2,b-v_*+i\},\quad
\rho_g^-=c_g+12(3^{v_*}-2^{v_*}),\quad
\rho_g^+=c_g+12\sum_{i=0}^{v_*-1}2^{p_i^+}3^{v_*-1-i},\\
J_\theta=\{x\in\mathbb Z_{>0}:\rho_g^-\le Dx\le\rho_g^+,\quad
x\equiv3\pmod4,\quad2^{g+1}x\equiv1\pmod3\}.
\tag{RR-SAT.4}
\end{gathered}
```

Empty sums are zero. Record-specific restrictions enter the relation, not an unannounced replacement of this set. Import the COMPLETE relation $\mathscr R_{\rm base}^{\rm CR02-R0}(\theta,x)$: the RR-CAR.10–.12 root-loss and incidence gates; $v_0=x$; positive odd unit, distinct original-anchor states $x_t=2^{h_t}v_t$; actual observed two-step cylinders and injective endpoints; and OddNext injection on all original anchors. All common-grid, stationary-inventory and no-double-charge hypotheses on its inherited consequences remain required.

## Additional clauses defining CR03-R0

For each original anchor $s$, put $t=s-1$ and use the UNCONDITIONED exact geometric projection

```math
\mathcal H_t=\{L_t:L\in\mathscr C_\theta\},\qquad
\mathcal H_t(x_s)=\{h\in\mathcal H_t:k=1+a_t+h-h_s\ge1,
\quad[2^kx_s]_9\in\{4,7\}\}.
\tag{RR-SAT.5}
```

Require $y_t\in\operatorname{conv}\{2^{-h}:h\in\mathcal H_t(x_s)\}$. An empty set rejects. For each original anchor $t$, require

```math
e_t=\nu_2(3x_t+1),\quad
\widehat h_{t+1}=h_t+1+a_t-e_t,\quad
\widehat x_{t+1}=\operatorname{OddNext}(x_t),\quad
 y_{t+1}=2^{-\widehat h_{t+1}}.
\tag{RR-SAT.6}
```

Impose ALL DX-R24.3–.5 screens: nonnegative predicted heights; height/state agreement at already anchored successors; GC-R10 one-point envelopes; consecutive mechanical-cap conditions and $V_{A\cup(A+1)}\le R$; and the residual count bound for each height at distinct new positions. The same Green recurrence gives the predicted successor state. New positions do NOT become bases for another generation. Conditions coinciding at one position must hold simultaneously.

$\mathscr R^{\rm CR03-R0}(\theta,x)$ is exactly the inherited relation intersected with (RR-SAT.3) and these clauses. A dyadic equality on the MIXED coordinate does not condition every supporting legal profile at that height. Predecessor scalar convex-support intervals do not demand one jointly filtered support distribution. Such conditioning, common supported marginals and further generations are separate sound refinements when explicitly proved; they are not silently included here.

## Zero-soundness and coverage boundary

**Status: Imported proved / composition.** For the displayed policy record $\theta(L)$,

```math
L\in\mathcal Z_{u,z}\quad\Longrightarrow\quad
L\in\mathscr C_{\theta(L)},\quad x_L=\rho(L)/D\in J_{\theta(L)},\quad
\mathbf y(L)\in\mathscr R^{\rm CR03-R0}(\theta(L),x_L).
\tag{RR-SAT.C6}
```

**Proof.** GC-R11 gives the selecting record, treating the mechanical case separately. RR-CAR-C6 supplies the entire old common witness. The actual dyadic source is a generator of the exact hull. Its true predecessor heights belong to the geometric projections and satisfy the inverse odd-unit arithmetic. Its actual successor valuations give the true heights and source equalities; the same bridge supplies every joint geometry/count screen. No independent endpoint or source is substituted. This proves soundness in all terminal strata, not the converse or universal rejection.

## Comparator and objective boundary

The complete original omission ledger is retained. Exact middle attainment; basin floors; full physical-factor/low-height tests not explicitly in RR-CAR.10–.12; additional TRA/head/exposure/first-shift gates; prime restrictions; and noncoprime/signed transfers remain omitted. DX-R25's entire two-edge/last-peak test is NOT added as an independent gate, although any already implied one-edge consequence holds. Reusing an omitted old theorem is not new research. An R0 survivor can fail such a theorem.

GC-R3–R7 geometry is strengthened to the exact same-record hull at every height. GC-R8 product saturation remains implied; proper subproducts are not full-cycle products. Applicable transport/repair consequences follow from the same actual anchored tuple with their original hypotheses. RR stationary-cycle bounds are not applied to a nonstationary proper inventory. RR-R40–R42 supply narrower-model controls, not nonemptiness of this model.

The auxiliary observed objective remains $\operatorname{Rep}_O=\sum_{t\in O}\log(1+1/(3x_t))$. Its Budget uses the gated saturated CONTINUOUS hull at root $x$ before integer/neighbor tests. Demand and ceilings use the original RR-CAR.14–.15 integer outer projection with this continuous hull substituted. That projection does not claim a common lift or the new neighbor predicates. Every actual R0 witness nevertheless satisfies Demand $\le\operatorname{Rep}_O\le$ Budget. $O$ is always proper, even if $A$ is full. A new source-moment objective is separately defined and must not be added as a duplicate charge.

This is a frozen comparison definition, not a new exclusion theorem, adopted R1, global strategy, computation instruction or universal method limit.
