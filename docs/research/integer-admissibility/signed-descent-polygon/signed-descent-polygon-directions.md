# Signed Descent Polygon Directions

Date: 2026-08-01

Status: current contained direction; reconciled with repository-wide IA
strategy on 2026-08-01

## 1. Accepted Architecture

The shared closure object is the descent boundary of the lifted-height
character. On coprime signed rows, SDP-R3 proves that its evaluations appear
as unit multiples in every one of the following forms:

```math
\mathscr H_i,
\qquad
\mathcal P_L(\gamma),
\qquad
\operatorname{Char}_{a,0}(\mathbf v(L)),
\qquad
Q_L^{\mathrm K}(\gamma).
```

Changing among these coordinates cannot create a second modulus. Each form
retains different structure:

- descent compression retains only the positive-gap boundary and its odd
  quotient potential;
- `\mathcal P_L` retains the complete lifted-height graph;
- the Knight boundary retains the dyadic profile boundary;
- CTF retains every proper cap truncation, coarea slack, and positive-cone
  first-return geometry.

The negative atoms $-1,-5,-17$ are calibration cases. In particular, the
$-17$ bridge is a cap-primitive rank-two descent atom, so a sign-uniform
theorem must classify low-rank atoms rather than assert unconditional cap
descent or nonvanishing.

## 2. Lead Conjectural Target

Let $L\ne0$ be an inclusion-minimal full-$D$ zero positive legal profile,
with gap ideal $I(L)$ and $\delta(L)\ge41$. Prove that $I(L)$ contains a
nonempty proper neutral upper filter:

```math
\exists\ \varnothing\ne F\subsetneq I(L)
\quad
G_F(\gamma^{-1})=0\pmod D.
```

By SDP-R18d, deleting $F$ gives a strict legal full-$D$ zero child. By
SDP-R18e, a $k$-generated candidate has the exact path test

```math
\sum_{i=1}^k\tau_{L,D}(c_i)
-
\sum_{i=1}^{k-1}\tau_{L,D}(c_i\vee c_{i+1})
\equiv0\pmod D.
```

The cap-ribbon specialization is CTF-CF41: some proper cap response
$\rho_k$ is integral. SDP-R18c then preserves $\delta\ge41$ under iteration,
and the nonzero empty-ideal class closes the descent. Under SDP-R8's stated
imports this suffices for positive-cycle exclusion.

This target is weaker than universal cap descent CTF-C1 and sharp atomic
classification CTF-C2. Neither stronger statement is required by the current
positive branch.

## 3. Work Order

1. Start with the full-$D$ zero profile, not a proper-quotient projection;
   CTF-R19b makes projected minimality and cap-primitivity rank-blind.
2. Seek a neutral principal-cone path using SDP-R18e. Keep exterior rank
   $\delta(L)$ distinct from the filter-generator count
   $\operatorname{fgen}_L(M)$.
3. In the cap specialization, use CTF-R19c endpoint flux and the split
   $\delta=f_1+d_-$; high $\delta$ alone does not create many boundary terms.
4. Use prime-power cancellation only when the local pieces coordinate to a
   full-$D$ neutral legal filter.
5. Retain tight-ray dynamics as a secondary signed classification problem;
   its coprime rank-three periodic application is already closed.
6. Transport the Laurent/filter structure to the noncoprime sheet ring and
   reconcile it with the existing finite lifted-cylinder map.

## 4. Closed Or Demoted Routes

- Brox, Knight, bridge-character, and complement congruences are not
  independent moduli.
- A sign-neutral extension of CTF-C1 is false by NDC-R6b.
- Cap descent cannot induct on $\delta$: SDP-R18c proves
  $\delta(L')\ge\delta(L)$.
- Proper-quotient minimality, cap-primitivity, and shortest-source pins do
  not bound $\delta$: CTF-R19b gives an unbounded family modulo $5$.
- Coprime rank three is closed; it is not a current theorem-discovery front.
- Sharp CTF-C2, uniform tight-ray return, and same-bridge rank acyclicity are
  mathematically open but no longer lead core-spine targets.
- Cap class alone cannot distinguish the positive and negative cone lifts;
  SDP-R1 shows that the missing datum is the integral Green-cone
  representative.
- Further unconditioned necklace census work is not authorized by this
  direction. A new probe requires a stated lift, resultant, or legal
  decomposition falsification target.
