# Dense Residual And Tomography Proof Audit

Date: 2026-08-05

Status: complete claim audit for the fifth through seventh APS theory returns

## Sources And Provenance

1. [`dense-residual-spike-theory-return-2026-08-05.txt`](./snapshots/dense-residual-spike-theory-return-2026-08-05.txt),
   SHA-256
   `b3cbf8c86029ee90be37430ceed503ba6387b614312f7b9acc7e7ccc008d77fd`.
2. [`dense-residual-computation-directions-theory-return-2026-08-05.txt`](./snapshots/dense-residual-computation-directions-theory-return-2026-08-05.txt),
   SHA-256
   `ae7c704c9a3d3c9665a7da74c5aece5765186177aabcfadad4f10d2dd7ef6558`.
3. [`tomography-repair-theory-return-2026-08-05.txt`](./snapshots/tomography-repair-theory-return-2026-08-05.txt),
   SHA-256
   `b5f5d55824b63d7d35d8b8f70fdf5e7a656f803c5b6bea6901d126f4a6a63a1b`.

All three snapshots are byte-identical to the supplied attachments.

## Symbol Reconciliation

The returns' untyped $A,q,c,s,Y,r$ are read as

```math
\mathsf A_a^{\mathrm{br}},\quad
\mathbf q^{\mathrm{snap}}(K),\quad
\mathbf c^{\mathrm{col}},\quad
\mathbf s^{\mathrm{col}},\quad
Y_{\mathrm{snap}}(n,u),\quad
r_{\mathrm{snap}}(K).
```

The packet's $B_3$ is not retained because $B_3(x)$ is already an OAC
ternary-exponent function. Its APS meaning is registered as

```math
B_{\mathrm{snap},3}(n,u)
:=1+\left\lfloor\log_3Y_{\mathrm{snap}}(n,u)\right\rfloor.
```

The packet's scalar $s_t$ is always $s_t^{\mathrm{col}}$; bare $s$ remains
the APS alternating-correction rank.

## Verified Repair

Let $p$ precede $r\in J$ in the cyclic support of
$\mathbf c^{\mathrm{col}}$, put

```math
d:=d_{\mathrm{cyc}}(p,r),
\qquad
N_{p,r}:=\sum_{t=p}^{r-1}(a_t+1),
```

and assume $c_t^{\mathrm{col}}=0$ on the open cyclic interval $(p,r)$.
Iterating

```math
2^{a_t+1}s_{t+1}^{\mathrm{col}}
-3s_t^{\mathrm{col}}
=c_t^{\mathrm{col}}
```

gives the exact identity

```math
2^{N_{p,r}}s_r^{\mathrm{col}}
=3^{d-1}\left(3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}\right).
```

Since $r\in J$, APS-R11 gives $s_r^{\mathrm{col}}\ge1$. Coprimality of
$2$ and $3$ therefore yields

```math
3^{d-1}\mid s_r^{\mathrm{col}},
\qquad
d\le1+\left\lfloor\log_3s_r^{\mathrm{col}}\right\rfloor
\le B_{\mathrm{snap},3}(n,u).
```

If $3\nmid c_p^{\mathrm{col}}$, then
$3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}$ is a ternary unit and

```math
\nu_3(s_r^{\mathrm{col}})=d-1.
```

For $c_p^{\mathrm{col}}\in\{-6,-3,3,6\}$, the packet's four displayed
state-dependent valuation formulas follow by factoring out $3$. The two
zero-factor pairs $(-3,1)$ and $(-6,2)$ are impossible at a selected top
endpoint because they would force $s_r^{\mathrm{col}}=0$. These deductions
are promoted as `APS-R14`.

The consecutive-top-gap consequence is also valid: every cyclic gap between
consecutive phases of $J$ longer than $B_{\mathrm{snap},3}$ contains a phase
of $\operatorname{supp}\mathbf q^{\mathrm{snap}}$. Distinct long gaps are
disjoint, so their count is bounded by $r_{\mathrm{snap}}$.

## Rejected And Retained Scope

The earlier support-only identity

```math
\nu_3(s_r^{\mathrm{col}})
=d-1+\nu_3(c_p^{\mathrm{col}})
```

remains rejected. When $3\mid c_p^{\mathrm{col}}$, the valuation depends on
$s_p^{\mathrm{col}}$ and may rise through cancellation. Thus support does
not determine the exact predecessor distance in the full coefficient
alphabet. Only divisibility, the distance bound, and conditional exact
tomography are promoted.

## Dense-Regime Claim Disposition

The dense packet correctly imports `APS-R11`--`APS-R13`: a positive collision
has bounded source alphabet, polynomially bounded state, and source density
at least inverse-logarithmic. It adds no proved exclusion theorem.

The following remain conjectural program interfaces:

1. equality of a bounded or logarithmic-radius augmented window implies a
   proper period, residual subcircuit, neutral filter, or contradictory state;
2. the number of legally realizable augmented windows is less than $u$;
3. a dense collision contains a synchronizing strongly contracting proper
   block;
4. primitivity forces more symbolic complexity than legal mechanical geometry
   permits; and
5. a dense collision contains a proper zero-holonomy or removable-debt block.

The nominal finite-state count is only polynomial in $n$ after an adequate
state descriptor has been proved. Since $u=\Theta(n)$ on cycle-facing rows,
polynomiality alone gives no pigeonhole contradiction; the exponent or a
sharper entropy restriction is essential. The suggested energy identity and
equality-case coercivity are likewise research targets, not deductions.

## Compute-Direction Audit

The computation packet is retained as a falsification plan, not as a result
or an executed probe. Its correct first gate is the exact APS-R11 condition

```math
\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u,
```

with $K$ legal, $J$ a nonempty legal inverse-top set, and
$\mathbf q^{\mathrm{snap}}(K)$ computed by actual nearest rounding rather
than treated as a free word.

Two proposed diagnostics require narrowing before implementation.

1. For an exact collision, the packet's return holonomy
   $(2^{N_I}-3^{|I|})s_i^{\mathrm{col}}-\Theta_I$ is identically zero
   whenever $s_i^{\mathrm{col}}=s_j^{\mathrm{col}}$; it is a consistency
   identity, not an independent obstruction. A probe must instead test the
   legality or reducibility implied by such a return.
2. The lattice distance
   $\min_{x\in\mathbb Z^u}\lVert\mathbf c^{\mathrm{col}}-\mathsf Ax\rVert_\infty$
   is integer-valued. The centered character defect is the more informative
   near-collision observable unless a different weighted norm is justified.

The prioritized retained package is: exact collision census; adversarial
dense exact/near-collision search; then window, transfer, contraction,
subcircuit, symbolic-complexity, and ablation diagnostics on the resulting
extremizers. No computation was implemented or run in this integration round.
