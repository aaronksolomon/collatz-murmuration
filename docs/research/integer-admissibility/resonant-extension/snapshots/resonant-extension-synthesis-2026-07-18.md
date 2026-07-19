# Resonant Extension Synthesis Snapshot

Date: 2026-07-18  
Status: received theory snapshot; proposed claims under audit

## Program Reframing

The return proposes replacing the serial ABC picture

```math
\mathrm{AB}\to\mathrm{carry}\to\mathrm{valuation}\to\mathrm{target}
```

by specializations of a decorated cyclic extension:

```math
\begin{array}{ccl}
\infty &:& \text{Green response, bridge loss, closure budget},\\
2\text{-adic} &:& \text{parity section, integral lift, carry/Bockstein},\\
(6)'\text{-torsion} &:& \text{Knight and toric obstruction}.
\end{array}
```

The proposed master object is a rank-one integral extension class presented by
the cyclic operator

```math
(A_wv)_j=2v_{j+1}-3^{w_j}v_j.
```

## Received Exact-Structure Candidates

All items below are **received/under audit**, not repository-proved by this
snapshot.

1. **Master class and Bockstein.** With
   $\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$, integral
   admissibility is vanishing of $[w]$, while the canonical carry represents

   ```math
   [w]=-2^n[\kappa]\in\operatorname{coker}A_w.
   ```

2. **Integral splitting.** For

   ```math
   M_w=
   \begin{pmatrix}3^u&\rho(w)\\0&2^n\end{pmatrix},
   ```

   $D\mid\rho(w)$ is equivalent to integral unipotent splitting of the
   triangular extension.

3. **Prime-to-$6$ target.** The proposed global obstruction lies in
   $\mathbb Q/\mathbb Z[1/6]$, rather than in a bare
   $\{2,3,\infty\}$-solenoid.

4. **Lifted Christoffel coordinate.** If $j_t$ is the physical position of the
   $t$-th odd step, then

   ```math
   h_t=nt-uj_t=r_t+uL_t,
   ```

   so bridge and Knight orders are projections of one lifted path.

5. **Universal resonant operator.** The proposed operator

   ```math
   (\mathscr A_w(U,V)v)_j=Uv_{j+1}-V^{w_j}v_j,
   \qquad
   \det\mathscr A_w(U,V)=U^n-V^u,
   ```

   has Green response as an off-resonance resolvent and Knight arithmetic as
   a resonant period.

6. **Toric normalization.** In coprime rows the return proposes

   ```math
   \mathscr K_{n,u}
   =\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
   \cong\mathbb Z/D\mathbb Z
   ```

   and reformulates R47 as exact Laurent-ideal membership. Noncoprime
   cyclotomic components are proposed as the corresponding reducible toric
   fibers.

## Proposed Proof Architectures

1. **Partial closure cocycle:** use the exact additive arc budget
   $\mathscr E(U;x)$ to exclude forced late-depth completions and constrain the
   early-depth cylinder lift.
2. **Legal toric syzygies:** replace single-resultant size by an inverse theorem
   for legal positive Laurent sections, circuits, Fitting ideals, or
   complementary resultants.
3. **Hensel skeleton:** continue the first-loss pin into a carry-normalized
   $2$-adic filtration coupling address depth, bridge height, and Knight height.
4. **Christoffel renormalization:** propagate the extension, cylinder pair, and
   closure budget through continued-fraction block concatenation.

## Audit Boundary

The operator signs and indexing, cokernel generator, Bockstein exact sequence,
rotation behavior, toric quotient, Laurent-ideal equivalence, partial closure
inequalities, and all theorem-level implications require direct audit. The
return does not supply an arbitrary-word entrance theorem, and none is inferred
here.

The ABC program is therefore retained as predecessor provenance. This snapshot
records a candidate successor architecture, not an adopted program reset.

