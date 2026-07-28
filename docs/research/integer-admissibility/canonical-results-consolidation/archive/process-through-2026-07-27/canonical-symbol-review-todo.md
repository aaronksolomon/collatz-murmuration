# IA Canonical Symbol Review TODO

Date opened: 2026-07-26

Status: final review complete; approved proposal promoted into the canonical glossary

## Scope

This checklist evaluates the external review received after
`proposed-live-canonical-symbols.md` and symbol-work Entries 21--24. It is the
closed review record that governed promotion from the proposal into
`ia-canonical-symbol-glossary.md`; its remaining unchecked items govern the
separate theorem-migration pass.

Disposition labels mean:

- **Adopt:** the recommendation is correct and may be implemented after its
  dependencies are satisfied.
- **Adopt with modification:** the identified problem is correct, but the
  proposed replacement needs refinement.
- **Audit:** mathematical orientation, indexing, scope, or coverage must be
  checked against the proved source before notation is chosen.
- **Retain:** the current proposal is preferred; only clarification may be
  required.
- **No action:** the review confirms the current proposal.

No checklist item authorizes edits to theorem statements, source result files,
equation labels, or result numbers.

## A. Migration Blockers

### A1. Ambient Knight and sheet algebra

- [x] **Adopt:** define the Bézout data $cu_0+kz_0=1$ and the twisted ring
  ```math
  \mathscr K_d
  =
  \mathbb Z[S,S^{-1},Y]/
  (S^d-1,Y^{u_0}-2S^k)
  ```
  before introducing $f_d$ or any ring transfer.
- [x] **Adopt:** register the unimodular temporal-to-sheet transform
  $\Psi_d:\mathbb Z^u\overset{\sim}{\longrightarrow}\mathscr K_d$, with an
  exact source pointer or its monomial definition.
- [x] **Audit:** decide whether the proposal needs both the coprime
  specialization $\mathscr K_1\cong
  \mathbb Z[Y,Y^{-1}]/(Y^u-2)$ and the arithmetic quotient
  $\mathscr K_{n,u}$, or whether one is only a theorem-local realization.
- [x] **Coverage:** trace the foundational obstruction and carry classes
  $\mathfrak o(w),\mathfrak c(w)$ through IA-R1 before finalizing the ambient
  algebra section.

Acceptance: every occurrence of $f_d$,
$\mathsf A_{f_d}^{\mathrm{ring}}$, and
$\mathsf G_{f_d}^{\mathrm{ring}}$ has a previously defined domain and
coordinate transform.

Resolution: both coprime objects are retained because they have different types. The rank-$u$ ambient ring is $\mathscr K_1=\mathbb Z[Y,Y^{-1}]/(Y^u-2)$, whereas the finite arithmetic quotient is $\mathscr K_{n,u}\cong\mathscr K_1/(f_1)\cong\mathbb Z/D\mathbb Z$. The proposal now gives the exact monomial definition of $\Psi_d$ and restores $\mathfrak o(w),\mathfrak c(w)$ as foundational shared IA-R1 classes.

### A2. Indeterminate and coordinate namespace

- [x] **Adopt:** reserve $X$ for coprime repayment polynomials, $Y$ for the
  reduced Knight coordinate in $\mathscr K_d$, and $S$ for the sheet
  coordinate.
- [x] **Audit, then adopt with modification:** replace the historical
  defect polynomial $\sum_j\delta_jY^j$ by a sheet-indexed polynomial, but
  determine whether the proved outer-sheet orientation requires
  $\sum_s\delta_s^{\mathrm{sh}}S^s$,
  $\sum_s\delta_s^{\mathrm{sh}}S^{-s}$, or a fixed reciprocal transform.
  Historical evaluation uses $\mathsf U/\mathsf V$, whereas the factor
  $\mathsf U S-\mathsf V$ selects $\mathsf V/\mathsf U$; this inverse must
  not be hidden.
- [x] **Adopt:** remove the phrase “$Y^u-2$ or $X^u-2$, according to the
  declared indeterminate” after the fixed indeterminate convention is in
  place.
- [x] **Adopt:** use a neutral local ring element in the sheet boundary:
  ```math
  \partial_0^{\mathrm{sh}}\xi
  =
  ((Y-1)\xi,(S-1)\xi),
  \qquad
  \xi\in\mathscr K_d,
  ```
  rather than bare $V$, which conflicts with $\mathsf V$.
- [x] **Adopt:** display the typed complex
  ```math
  0\to\mathscr K_d
  \xrightarrow{\partial_0^{\mathrm{sh}}}
  \mathscr K_d^2
  \xrightarrow{\partial_1^{\mathrm{sh}}}
  \mathscr K_d\to0.
  ```

Acceptance: physical, Knight, and sheet coordinates remain distinguishable
in both source text and rendered mathematics, including the orientation of
the defect polynomial.

Resolution: the fixed namespace is $X$ for coprime repayment polynomials, $Y$ for the reduced Knight coordinate, and $S$ for the sheet coordinate. The proved CRF defect character evaluates at $\mathsf U/\mathsf V$, while the outer factor $\mathsf U S-\mathsf V$ sets $S=\mathsf V/\mathsf U$; consequently the canonical sheet polynomial is

```math
\delta^{\mathrm{sh}}(S)
=
\sum_{s=0}^{d-1}
\delta_s^{\mathrm{sh}}S^{-s}.
```

This is equivalent modulo $S^d-1$ to a positive-exponent reciprocal, but the Laurent form records the orientation without a hidden coefficient reversal. The sheet boundary now uses a neutral element $\xi$ and is displayed as a typed complex.

### A3. Reduced-block type and rooting

- [x] **Adopt the path convention:** retain $L^{[s]}$ for the rooted path
  $(L_t^{[s]})_{0\le t\le u_0}$ with repeated zero endpoints.
- [x] **Adopt:** state that every operator, coefficient vector, and sum uses
  the cyclic restriction $(L_t^{[s]})_{0\le t<u_0}$ unless the endpoint is
  explicitly required.
- [x] **Repair:** remove the competing table definition that currently makes
  $L^{[s]}$ only a $u_0$-coordinate object.
- [x] **Retain:** preserve inherited sheet zero, local temporal root, forward
  sheet orientation, and the prohibition on independent block rerooting or
  reversal.

Acceptance: no formula silently alternates between a $u_0$-coordinate cyclic
vector and a $u_0+1$-value rooted path.

Resolution: $L^{[s]}$ now always denotes the rooted endpoint-marked path $(L_t^{[s]})_{0\le t\le u_0}$, with $L_0^{[s]}=L_{u_0}^{[s]}=0$. Operators, coefficient vectors, maxima, and weighted sums use its explicitly declared cyclic restriction $(L_t^{[s]})_{0\le t<u_0}$. Sheet zero, the local temporal root, and forward sheet orientation are inherited from the full bridge; no block may be independently rerooted, reversed, or treated as a necklace.

### A4. Ring and outer cofactors

- [x] **Adopt:** register the exact factorization
  ```math
  f_dW_{\mathrm{in}}=\mathsf U S-\mathsf V,
  \qquad
  (\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
  \qquad
  W=W_{\mathrm{in}}W_{\mathrm{out}}.
  ```
- [x] **Audit global scope:** test the review's proposed IA-R1/IA-R3
  cross-family use before assigning global definitions.
- [x] **Adopt with scope correction:** if the cofactors remain globally named, distinguish clearly
  between integral cofactor elements and the rational Green operators they
  numerate.
- [x] **Apply with modification:** without cross-family reuse, eliminate the
  global transported-Green alias; retain a family-local cofactor alias only
  when it distinguishes a repeatedly used factor in one cohesive theorem
  family, and write the corresponding rational inverse explicitly.

Acceptance: $W,W_{\mathrm{in}},W_{\mathrm{out}}$ are either defined before
use or absent.

Resolution: the audit does not confirm cross-family cofactor use. IA-R1 defines $\mathsf A_{f_d}^{\mathrm{ring}}$ and its cokernel, but the three cofactor elements occur only in IA-R3. They remain IA-R3-local because the exact factorization repeatedly needs the distinct inner, outer, and total factors:

```math
f_dW_{\mathrm{in}}=\mathsf U S-\mathsf V,
\qquad
(\mathsf U S-\mathsf V)W_{\mathrm{out}}=D,
\qquad
W=W_{\mathrm{in}}W_{\mathrm{out}}.
```

The proposal now defines them before use and labels them integral Green numerators rather than Green operators. The unused global aliases $\mathsf G_{f_d}^{\mathrm{ring}}$ and $\mathsf G_d^{\mathrm{out}}$ are removed; their rational inverses are written directly as $D^{-1}m_W$ and $D^{-1}m_{W_{\mathrm{out}}}$.

### A5. Prime and prime-power Knight roots

- [x] **Adopt:** distinguish the global Knight unit
  $\gamma\in(\mathbb Z/D\mathbb Z)^\times$, its finite-field reduction
  $\overline\gamma_p\in\mathbb F_p^\times$, and its distinguished
  prime-power representative $\gamma_{p^e}\in\mathbb Z/p^e\mathbb Z$.
- [x] **Audit:** check RBN-R3's tame-prime hypotheses $p\nmid un$, the
  uniqueness of $\gamma_{p^e}$, and the separate $p$-adic lifts used for the
  $u$th-root and $n$th-root branches.
- [x] **Adopt:** define
  $\operatorname{depth}_p^{\mathrm K}(Q)$ using an object on which the capped
  valuation is well-defined, either
  $v_p(Q(\gamma_{p^e}))$ or an explicitly chosen integer/$p$-adic
  representative.
- [x] **Repair:** reserve $\overline\gamma_p$ for finite-field subgroup and
  chord statements; do not use it for prime-power valuations.

Acceptance: no valuation is taken at an undefined $\gamma_p$ or at a merely
finite-field value.

Resolution: the proposal now distinguishes the global unit $\gamma$, its prime-power image $\gamma_{p^e}$, and its finite-field reduction $\overline\gamma_p$. The simultaneous prime-power solution is unique for every $p^e\parallel D$ by the coprime-row Bézout identity; no tame hypothesis is needed. Knight depth is the intrinsic capped valuation

```math
\operatorname{depth}_p^{\mathrm K}(Q)
:=
v_{p,e}(Q(\gamma_{p^e})),
```

where $v_{p,e}$ is well-defined on $\mathbb Z/p^e\mathbb Z$. The tame condition $p\nmid un$ is used only for the separate Hensel lifts $\widetilde\gamma_p^{(2)}$ and $\widetilde\gamma_p^{(3)}$, which satisfy the exact $u$th-root and $n$th-root equations in $\mathbb Z_p$, agree modulo $p^e$, and generally differ beyond it. The finite-field symbol $\overline\gamma_p$ is no longer used in a valuation.

### A6. Repayment representative typing and contraction coordinates

- [x] **Adopt:** define coefficient extraction exactly, preferably
  ```math
  \boldsymbol\beta^{(2)}[Q]_r
  :=
  [X^r]\beta_Q^{(2)}
  ```
  and analogously for the ternary representative.
- [x] **Audit:** verify against CBR-R4/CBR-R9 that the primitive amplitude is
  indexed by the Knight coordinate
  $r_i^\star=[zt_i^\star]_u$:
  ```math
  y_i
  =
  \boldsymbol\beta^{(2)}[Q]_{r_i^\star}/3^{\ell_i-1}.
  ```
- [x] **Repair:** remove the presently undefined component form
  $\beta_{t_i^\star}^{(2)}[Q]$ unless a separate temporal reindexing is
  explicitly defined.

Acceptance: polynomial representatives, coefficient vectors, Knight
coordinates, and temporal coordinates have distinct types and an explicit
transport.

Resolution: the degree-bounded polynomial representatives and their coefficient vectors are now defined separately:

```math
\boldsymbol\beta^{(2)}[Q]_r
:=
[X^r]\beta_Q^{(2)},
\qquad
\boldsymbol\beta^{(3)}[Q]_j
:=
[X^j]\beta_Q^{(3)}.
```

CBR-R9 defines its temporal repayment coefficient by $\beta_t=[X^{r_t}]B_Q$ with $r_t=[zt]_u$. Therefore the primitive amplitude at occupied temporal source $t_i^\star$ is

```math
y_i
=
\boldsymbol\beta^{(2)}[Q]_{r_i^\star}/3^{\ell_i-1},
\qquad
r_i^\star=[zt_i^\star]_u.
```

The undefined form $\beta_{t_i^\star}^{(2)}[Q]$ has been removed. A theorem may introduce $\beta_t^{\mathrm{temp}}[Q]:=\boldsymbol\beta^{(2)}[Q]_{r_t}$ only as an explicit local temporal reindexing.

### A7. Sheet-potential invariance

- [x] **Adopt:** replace the undeclared generic
  $\operatorname{Pot}^{\mathrm{sh}}$ by the exact gauge-independent identity
  ```math
  \mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
  :=
  \nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
  =
  \nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta).
  ```
- [x] **Retain:** keep the potential as an affine gauge class with no
  standalone base glyph.

Acceptance: every `Pot` expression is defined and the equality of the two
gradients states gauge independence explicitly.

Resolution: the affine class remains unnamed. Its anchored representative $\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)$ and minimum-normalized representative $\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta)$ differ by a constant vector under the proved gauge relation. The carry vector is now defined by the exact identity

```math
\mathbf c^{\mathrm{sh}}(\boldsymbol\delta)
:=
\nabla\operatorname{Pot}_0^{\mathrm{sh}}(\boldsymbol\delta)
=
\nabla\operatorname{Pot}_{\min}^{\mathrm{sh}}(\boldsymbol\delta).
```

The undeclared generic $\operatorname{Pot}^{\mathrm{sh}}$ has been removed from the proposal.

### A8. Cap orientation and pin indexing

- [x] **Audit:** verify
  $Q_J^{\mathrm K}=[X^{B-u}Q_{L_J}^{\mathrm K}]_{X^u=2}$ against every live
  historical cap orientation.
- [x] **Add checksum:** derive the explicit output for a one-interval cap
  $J=[a,b]$ and its reciprocal representative.
- [x] **Audit:** substitute
  $y_i=\mu_i^{\mathrm{pin}}+
  \mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}}$ into the contracted edge
  and verify every shifted exponent in $\delta_i^{\mathrm{pin}}$ and the
  correction circuit.
- [x] **Confirm explicitly:** record whether the correction-edge ternary
  exponent is $\ell_{i+2}$ rather than $\ell_{i+1}$ under the accepted
  source enumeration.

Acceptance: the cap convention has an orientation checksum and the pin
recurrence has a displayed one-line derivation.

Resolution: for $J=[a,b]$ and $B=b+1$, the proposal now records

```math
Q_J^{\mathrm K}(X)
=
1-X^{B-a}+X^B,
\qquad
\widetilde Q_J^{\mathrm K}(X)
=
1-X^a+X^B.
```

This matches CRF-R52 exactly, while the general interval formula matches CRF-R51, the two-interval specialization matches RBN-R10, and the reciprocal matches RBN-R12b.

For the pin circuit, write $A_i=2^{n_i^{\mathrm{sp}}}$, $B_i=3^{\ell_{i+1}}$, and $\mathcal N_i^{\mathrm{pin}}=A_{i-1}B_i$. Substitution of $y_i=\mu_i^{\mathrm{pin}}+\mathcal N_i^{\mathrm{pin}}\tau_i^{\mathrm{pin}}$ into $A_iy_i-B_iy_{i+1}=q_i$ and division by $A_iB_i$ gives

```math
A_{i-1}\tau_i^{\mathrm{pin}}
-
B_{i+1}\tau_{i+1}^{\mathrm{pin}}
=
\delta_i^{\mathrm{pin}}.
```

Since $B_{i+1}=3^{\ell_{i+2}}$, the correction-edge exponent $\ell_{i+2}$ is correct. The edge-$i$ defect itself correctly uses $B_i=3^{\ell_{i+1}}$.

## B. Definitional Simplifications

### B1. Principal transfer ideal

- [x] **Adopt:** remove the persistent alias $\mathfrak f_d$ unless the ideal
  itself occurs across multiple live canonical families.
- [x] **Preferred form:** write the standard principal ideal $(f_d)$ directly
  in quotient and cokernel statements.
- [x] **Reject unless new evidence appears:** do not introduce
  $I_d^{\mathrm{tr}}$ merely to replace another unnecessary alias.

Resolution: the audit found no live theorem or cross-family interface that treats the principal ideal as a separately named object. The proposal row for $\mathfrak f_d$ has been removed. Quotients, cokernels, and ideal-membership statements will use the standard expression $(f_d)\subseteq\mathscr K_d$ directly; no replacement alias is introduced.

### B2. Repayment quotient-ring names

- [x] **Reject the literal recommendation**
  $\mathscr A_{2,3}\to\mathscr R_{2,3}$: it would move the font-only
  collision from the reserved transfer base $A$ to the reserved physical
  residue base $R$.
- [x] **Decide:** either write
  $\mathbb Z[X]/(P_2)$ and $\mathbb Z[X]/(P_3)$ directly, or choose a
  semantically named repayment-ring family that does not collide with
  $\mathsf A$, $R$, $\mathscr K$, or the reserved $Q/P$ polynomial families.
- [x] **Adopt:** explain the intentional Green asymmetry: the dyadic ring
  inverts $f_1$, while the ternary ring inverts $P_2$.
- [x] **Retain:** include the minus sign in
  $\mathsf G_{P_2}^{(3)}=-D^{-1}m_{W^{(3)}}$.

Resolution: neither quotient ring is reused under a persistent name outside the proposal, so both aliases are removed. Canonical statements use $\mathbb Z[X]/(P_2)$ and $\mathbb Z[X]/(P_3)$ directly. The suggested $\mathscr R_{2,3}$ family is rejected because it would collide with the reserved physical-residue base.

The Green asymmetry is exact:

```math
f_1W^{(2)}=D
\quad\text{in}\quad
\mathbb Z[X]/(P_2),
\qquad
P_2W^{(3)}=-D
\quad\text{in}\quad
\mathbb Z[X]/(P_3).
```

Therefore $\mathsf G_{f_1}^{(2)}=D^{-1}m_{W^{(2)}}$, while $\mathsf G_{P_2}^{(3)}=-D^{-1}m_{W^{(3)}}$. The different subscripts and the ternary minus sign are structural, not notational inconsistencies.

### B3. Ordered zero sets and lattice

- [x] **Retain:** keep $\operatorname{Lat}(L)$; the descriptive name is
  clearer than introducing another scripted $L$ family.
- [x] **Reopened after user review:** replace the opaque numeric zero-set
  tags. Preferred candidate:
  ```math
  \mathcal Z_{\mathrm K}(Q),
  \qquad
  \mathcal Z_{\mathrm{dual}}(Q).
  ```
- [x] **Decide:** retain $\mathcal Z_2,\mathcal Z_3$ with one sentence tying
  the subscripts to the two repayment recurrences/rings, or adopt coordinate
  tags $\mathcal Z_{\mathrm K},\mathcal Z_{\mathrm{dual}}$.
- [x] **Supersede the earlier default:** do not retain
  $\mathcal Z_2,\mathcal Z_3$ merely because their subscripts align with the
  repayment interfaces.

Reopened status: $\operatorname{Lat}(L)$ remains settled. The numeric zero-set tags are not settled: although they encode the repayment bases, they make the reader reconstruct the ordering. The second external review and the user's assessment favor semantic ordering tags. The live alternatives are:

1. $\mathcal Z_{\mathrm K}(Q),\mathcal Z_{\mathrm{dual}}(Q)$ — preferred balance of brevity, set type, and ordering semantics;
2. $\operatorname{Zero}_{\mathrm K}(Q),\operatorname{Zero}_{\mathrm{dual}}(Q)$ — maximally explicit but heavier in dense formulas; or
3. $\mathcal Z_{\mathrm K,3}(Q),\mathcal Z_{\mathrm{dual},2}(Q)$ — records both axes but is probably overdecorated.

Compressed scalar names such as $\operatorname{zrun}$ are not preferred because the canonical object is the zero-position set and $\ell_\circ$ already extracts its longest cyclic run.

Final resolution: adopt

```math
\mathcal Z_{\mathrm K}(Q)
:=
\{t\in\mathbb Z/u\mathbb Z:[X^{[tz]_u}]Q=0\},
```

```math
\mathcal Z_{\mathrm{dual}}(Q)
:=
\{t\in\mathbb Z/n\mathbb Z:[X^{[tu]_n}]Q=0\}.
```

The derived run lengths are $\ell_\circ(\mathcal Z_{\mathrm K}(Q))$ and $\ell_\circ(\mathcal Z_{\mathrm{dual}}(Q))$. The power-of-$3$ and power-of-$2$ recurrence consequences remain explicit in theorem prose. B3 is closed again.

### B4. Reduced rooted loss

- [x] **Adopt with modification:** remove the overdecorated
  $\Delta_{\mathrm{mech},0}^{\mathrm{root}}$.
- [x] **Preferred semantic consolidation:** use the same functional
  $\Delta_{\mathrm{mech}}^{\mathrm{root}}$ on the declared reduced row and
  rooted block $L^{[s]}$, adding $(n_0,u_0)$ as arguments only when more than
  one row is simultaneously in scope.
- [x] **Update:** define
  ```math
  \chi_{\mathrm{sh}}(L^{[s]})
  =
  [\mathsf U^{-1}
  \Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})]_{D_{\mathrm{red}}}
  ```
  after the reduced-row scope is fixed.

Resolution: $\Delta_{\mathrm{mech}}^{\mathrm{root}}$ is now defined once as a row-parametric functional. Row arguments are suppressed when a single row is declared and displayed as $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n_\ast,u_\ast)$ only when competing rows are simultaneously in scope. In the reduced-sheet section, the declared row is $(n_0,u_0)$, so

```math
\chi_{\mathrm{sh}}(L^{[s]})
=
\left[
\mathsf U^{-1}
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})
\right]_{D_{\mathrm{red}}}.
```

The separate decoration $\Delta_{\mathrm{mech},0}^{\mathrm{root}}$ has been removed.

### B5. Global residue conventions

- [x] **Adopt:** state once that
  $[x]_m\in\{0,\ldots,m-1\}$ is the least nonnegative residue.
- [x] **Adopt:** define $\operatorname{cent}_m(x)$ separately as the declared
  centered representative, including the even-modulus endpoint convention
  if one can occur.
- [x] **Audit:** verify every use of bracket residues and centered decoding
  against those conventions.

Resolution: for scalar $x$ and positive integer $m$, $[x]_m$ is the unique representative in $\{0,\ldots,m-1\}$. The distinct centered operator is defined by

```math
\operatorname{cent}_m(x)
\equiv x\pmod m,
\qquad
-\frac m2
<
\operatorname{cent}_m(x)
\le
\frac m2.
```

Thus an even-modulus tie uses $+m/2$. The live sheet decoder has odd modulus $D_{\mathrm{red}}$, so its result is unaffected by the endpoint choice.

Every scalar bracket in the proposal now uses the least-nonnegative convention. Polynomial reduction $[F]_{P_i}$ or $[F]_{X^u=2}$ and coefficient extraction $[X^r]F$ are explicitly typed as different operations.

## C. Coverage And Wording Checks

### C1. Zero-gap off-by-one guard

- [x] **Confirm:** $g_t$ counts zero steps following temporal odd step $t$,
  so $g_t=0$ means consecutive odd phases and the corresponding physical
  segment has total length $g_t+1=1$.
- [x] **Add:** include that example beside
  $g_t=a_t+L_t-L_{t+1}$.

Resolution: if $j_t$ is the physical position of temporal odd step $t$, then

```math
j_{t+1}-j_t
=
1+a_t+L_t-L_{t+1}
=
g_t+1.
```

Therefore $g_t$ counts the zero steps strictly after odd step $t$, while $g_t+1$ is the physical odd-to-odd segment length. The boundary case $g_t=0$ gives $j_{t+1}=j_t+1$, so the odd phases are consecutive and the segment length is $1$.

### C2. Missing-live-object coverage

- [x] Trace $\mathfrak o(w)$ and $\mathfrak c(w)$ and restore them if they
  remain foundational shared IA-R1 objects.
- [x] Trace the physical carry $\kappa_j$ and compressed odd-gap carry
  $\widehat\kappa_t$ through the 62-result live topology.
- [x] Restore $\Psi_d$ and $\mathscr K_d$ under A1; these are already known
  required dependencies.
- [x] Audit the exact cylinder pair
  $\operatorname{Cyl}(W)=(\operatorname{ent}(W),\operatorname{end}(W))$
  against the binary live/`IAH` cutoff. Do not restore it merely because it
  appeared in the earlier 109-result inventory.
- [x] Produce a final coverage table mapping every persistent symbol in the
  62 live source results to one of: global canonical, family-local,
  theorem-local, explicit expression, or historical-only.

Carry and cylinder resolution: the physical carry $\kappa_j$ is defined in RE-R1 and remains active in WU-R1, WU-R4, WU-R10, WU-R19, and the carry-completed RT-R5 chain. Its exact odd-gap compression

```math
\widehat\kappa_t
:=
\kappa_{j_t}
+
\sum_{r=1}^{g_t}
2^r\kappa_{j_t+r}
```

is defined in WU-R4 and reused by WU-R5 and RT-R5. Both are therefore global canonical objects, while only $[\kappa]=\mathfrak c(w)$ is the lift-independent cokernel class.

The exact binary cylinder pair survives the live cutoff through RBN-R1. It does not occur as a shared persistent object across canonical families, so it is restored only as the RBN-R1 family-local interface

```math
\operatorname{Cyl}(W)
:=
\left(
\operatorname{ent}(W),
\operatorname{end}(W)
\right).
```

Historical $\mathcal C(W)=(R(W),H(W))$ is excluded from live migration. Phase-indexed $R_j$ remains the established physical cylinder-residue coordinate and is not replaced mechanically by the block function $\operatorname{ent}(W)$.

Coverage-matrix resolution: [`canonical-live-symbol-coverage.csv`](./canonical-live-symbol-coverage.csv) contains exactly the 62 distinct live source labels in the exact live subsequence and global order inherited from `canonical-child-topology.csv`. Its companion [`canonical-live-symbol-coverage.md`](./canonical-live-symbol-coverage.md) defines the closed global and family-local bundle dictionaries and the theorem-local/explicit and historical-only dispositions.

The matrix exposed one stale scope assignment. The contracted span matrix $\mathcal C_{\mathrm{span}}$ is the determinant/Smith interface in IA-R5 and is reused by the prime-depth obstruction in IA-R6, so it is now global canonical. The adjugate numerator vector and $\Theta_0^{\mathrm{span}}$ remain IA-R6-local.

### C3. Window-radius notation

- [x] **Retain provisionally:** $b_-,b_+$ are explicit theorem-local radii and
  do not presently collide in their defining formula.
- [x] Reopen only if the same proof block also uses ternary coefficients
  $b_i=3^{\ell_{i+1}}$; do not introduce $R_\pm$ or $\varrho_\pm$ merely to
  move the collision onto reserved residue or translation-numerator bases.

Resolution: retain $b_-,b_+$ as theorem-local backward and forward window radii. The proposal's refined-modulus definition uses explicit powers rather than a simultaneous coefficient family $b_i$, so no local collision occurs. The notation must be reopened if a migrated proof block introduces $b_i=3^{\ell_{i+1}}$ in the same scope.

### C4. Confirmed strengths

- [x] Retain
  $m_{\mathrm{mech}}(n,u)$,
  $\rho_{\mathrm{mech}}(n,u)$, and
  $\overline X_{\mathrm{orb}}(n,u)$ unchanged.
- [x] Retain the fixed coordinate namespace $j,t,r,s,i,h,p,e$.
- [x] Retain the distinction between global canonical, family-local, and
  theorem-local notation.
- [x] Retain explicit no-symbol decisions.

## D. Document Structure And Promotion

- [x] Complete A1--A8 and B1--B5 before changing the proposal status to
  migration-ready.
- [x] Complete the 62-result coverage table in C2.
- [x] Reorder the reviewed proposal so ambient rings and transforms are
  defined before transfer elements and operators.
- [x] Use the final order:
  1. scope and admission rules;
  2. coordinate indices, indeterminates, and residue conventions;
  3. row arithmetic;
  4. word, cylinder, gap, lift, and carry data;
  5. bridge and coordinate realizations;
  6. twisted Knight/sheet rings and transforms;
  7. transfer operators and Green inverses;
  8. boundary complexes and source polynomials;
  9. repayment rings and representatives;
  10. contracted spans and pin-lift data;
  11. prime-local and chord data;
  12. mechanical bounds and complexity statistics;
  13. family-local notation;
  14. explicit no-symbol decisions; and
  15. migration checklist.

Ordering resolution: `proposed-live-canonical-symbols.md` now has exactly the accepted fifteen top-level sections in the displayed order. The former mixed gap/transfer section was split: concrete word, cylinder, gap, lift, and carry data now precede bridge geometry; $\mathscr K_d$, $\Psi_d$, and the coprime ambient rings are defined before $f_d,f_1$ and every transfer operator; obstruction classes and Green inverses follow the typed forward operators.

The exact RBN-R1 cylinder pair appears once in the word/cylinder section and remains explicitly family-local. Contracted spans, pins, and costs are contiguous; Knight units, prime-local repayment, and chord data are contiguous; mechanical bounds and polynomial complexity statistics share the final global-data section. No accepted mathematical definition or scope was changed by the reorder.

- [x] Promote the reviewed definitions into
  `ia-canonical-symbol-glossary.md`.
- [ ] Build the exact historical-to-canonical migration map only after
  glossary promotion.
- [ ] Run source-text collision, rendered-math ambiguity, equation-reference,
  and live-result coverage checks before theorem migration.

## E. Final Review Cleanup

- [x] Audit the orientation of $\delta^{\mathrm{sh}}(S)$ against CRF-R48 and the outer factor $\mathsf U S-\mathsf V$.
- [x] Add general-$d$ and $d=3$ orientation checksums.
- [x] Replace generic uses of reserved $j,t,r,s$ with coordinate-compatible or theorem-local indices.
- [x] State that the sheet boundary sequence is split exact and record its contracting identity.
- [x] Remove the IA-R3-local $A$ abbreviation beside the global $\mathsf A$ operator family.
- [x] Define $\mathbf v(L)$ explicitly.
- [x] State that $\rho(L)$ is the numerator of the rooted word reconstructed from $L$.
- [x] Identify $\boldsymbol\delta^{\mathrm{sh}}=(\delta_s^{\mathrm{sh}})_s$ with the IA-R3 abbreviation $\boldsymbol\delta$.
- [x] Restate reduced-row scope at the suppressed $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L^{[s]})$ definition.

Final-review resolution: CRF-R48 uses

```math
\Theta
\left(
\boldsymbol\delta^{\mathrm{sh}}
\right)
=
\sum_{s=0}^{d-1}
\mathsf U^s
\mathsf V^{d-1-s}
\delta_s^{\mathrm{sh}}.
```

The twisted outer factor selects $S=\mathsf V/\mathsf U$, not $\mathsf U/\mathsf V$. Therefore the existing inverse-power convention is correct:

```math
\Theta
\left(
\boldsymbol\delta^{\mathrm{sh}}
\right)
=
\mathsf V^{d-1}
\delta^{\mathrm{sh}}
\left(
\frac{\mathsf V}{\mathsf U}
\right),
\qquad
\delta^{\mathrm{sh}}(S)
=
\sum_s
\delta_s^{\mathrm{sh}}S^{-s}.
```

Positive powers evaluated at $\mathsf U/\mathsf V$ give the same CRF character, but inverse powers are the direct representation in the accepted outer sheet coordinate. No sheet-index reversal is used.

The reserved-index substitutions, split-exact wording, local-$A$ removal, vector definition, rootedness sentence, defect-vector identification, and reduced-row scope sentence are all applied. The final review introduces no new persistent base symbol and changes no theorem scope.

## Promotion Gate

The proposal is now

```math
\boxed{
\text{approved and promoted into the canonical glossary}.}
```

All promotion-gate conditions, the structural reorder, the final cleanup review, and glossary promotion are closed. The remaining unchecked D-section items are post-promotion sequencing tasks: build the exact replacement map and run migration-time source/reference checks.

The closed promotion conditions are:

1. all A-section blockers are closed with proof/source pointers;
2. the global/family-local scope of every retained object is explicit;
3. the 62-result coverage table is complete;
4. the proposal contains no undefined symbol or mixed coordinate type; and
5. cap orientation and pin indexing have exact displayed checks.
