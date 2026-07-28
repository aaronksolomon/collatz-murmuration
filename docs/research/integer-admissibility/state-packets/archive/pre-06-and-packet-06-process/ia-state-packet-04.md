# Integer Admissibility — State Packet 04

Status: task-neutral canonical theory state packet
Current through: 2026-07-27

Included state: the nine comparison-audited canonical families
`IA-R1`--`IA-R9`, with full statements of the results that define the current
closure boundary and compact grouped summaries of supporting results, followed
by one explicitly non-theorem research heuristic supported by the current CTF
probe round. Conjectural peel absorption, unproved cycle rigidity, work
priorities, and theory-agent instructions are excluded from the proved state.

## Program Context And Status

The canonical framework represents a positive-determinant Collatz row by one
integral cyclic transfer system and its distinguished legal representative.
Transfer contraction, Green response, Knight arithmetic, sheet obstruction,
positive repayment, cylinder seams, pin descent, interval cost, and bridge
layers are exact views of this system. Abstract quotient equivalence does not
by itself preserve legality, positivity, support, locality, or a distinguished
representative.

```math
[\mathrm P]=\text{repository proved},\quad
[\mathrm I]=\text{imported proved},\quad
[\mathrm{CAP}]=\text{computer-assisted proved},\quad
[\mathrm H]=\text{heuristic conjecture with finite evidence},\quad
[\mathrm O]=\text{open}.
```

Here $[\mathrm P/\mathrm I]$ denotes a repository deduction using an imported
theorem. A tagged display carries one complete canonical result identifier.

## 1. Canonical Row, Bridge, And Sheet Coordinates

Fix a row

```math
1\le u<n,
\qquad
z=n-u,
\qquad
D=2^n-3^u>0.
```

Write

```math
d=\gcd(n,u)=\gcd(z,u),
\qquad
(n,u,z)=d(n_0,u_0,z_0),
```

```math
\mathsf U=2^{n_0},
\qquad
\mathsf V=3^{u_0},
\qquad
D_{\mathrm{red}}=\mathsf U-\mathsf V,
```

```math
D_{\mathrm{cof}}
=
\frac{D}{D_{\mathrm{red}}}
=
\sum_{s=0}^{d-1}
\mathsf U^s\mathsf V^{d-1-s}.
```

Thus $D=D_{\mathrm{red}}D_{\mathrm{cof}}$. The mechanical increment word is

```math
a_t
:=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

A canonical legal bridge is a nonnegative integral height path
$L=(L_t)_{t\in\mathbb Z/u\mathbb Z}$, based at its canonical root, with

```math
g_t=a_t+L_t-L_{t+1}\ge0.
```

Its height is $M=\operatorname{ht}(L)=\max_tL_t$. The corresponding rooted
parity word is $w(L)$, its translation numerator is $\rho(L)$, and its rooted
mechanical loss is

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
=
\sum_{t=0}^{u-1}
2^{t+\lfloor tz/u\rfloor}3^{u-1-t}
\left(1-2^{-L_t}\right).
```

For a noncoprime row, the proved reduced-block decomposition uses rooted,
endpoint-marked legal paths

```math
L^{[s]}=(L_t^{[s]})_{0\le t\le u_0},
\qquad
L_0^{[s]}=L_{u_0}^{[s]}=0,
\qquad
s\in\mathbb Z/d\mathbb Z.
```

Let $w^{[s]}=w(L^{[s]})$ and write its least binary cylinder pair as

```math
\operatorname{ent}_s
:=
\operatorname{ent}(w^{[s]}),
\qquad
\operatorname{end}_s
:=
\operatorname{end}(w^{[s]}).
```

## 2. Universal Integral Transfer

For positive dyadic $A_i$, positive ternary $B_i$, and a cyclic circuit

```math
A_iy_{i+1}-B_iy_i=q_i,
\qquad
i\pmod m,
```

put $A=\prod_iA_i$ and $B=\prod_iB_i$. Exact elimination on every directed
interval $I=[r,s)$ gives

```math
[\mathrm P]\qquad
A_Iy_s-B_Iy_r
=
\Theta_I(q).
\tag{IA-R1.2}
```

The cyclic matrix $C$ satisfies

```math
[\mathrm P]\qquad
\operatorname{SNF}(C)
=
\operatorname{diag}(1,\ldots,1,|A-B|).
\tag{IA-R1.3}
```

On a Collatz row, the temporal, Knight, and sheet presentations are related by
an integral unimodular coordinate change, and their obstruction group is
cyclic of exact order $D$:

```math
[\mathrm P]\qquad
\mathscr K_d/(f_d)
\cong
\mathbb Z/D\mathbb Z.
\tag{IA-R1.5}
```

*IA-R1.2, IA-R1.3, IA-R1.5 by exact interval cancellation, complementary-arc elimination, cyclic Smith reduction, and the unimodular temporal-to-sheet transform.*

The result identifies the full class-level obstruction. It does not transfer
legality, positivity, bounded carry, support, or locality between arbitrary
representatives.

## 3. Legal Gauge, Green Layers, And Boundary Geometry

Let $\mathsf A_{\mathbf g}^{\mathrm{odd}}$ be the odd-phase transfer and
$\mathsf A_a^{\mathrm{br}}$ the mechanical bridge transfer. The legal bridge
is an exact diagonal gauge:

```math
[\mathrm P]\qquad
\mathsf A_{\mathbf g}^{\mathrm{odd}}
\operatorname{diag}(2^L)
=
\operatorname{diag}(2^L)
\mathsf A_a^{\mathrm{br}}.
\tag{IA-R2.1}
```

If $\alpha$ is the mechanical Green profile and $y$ the gauged candidate
profile, then

```math
[\mathrm P]\qquad
\mathsf A_a^{\mathrm{br}}(\alpha-y)
=
\mathbf1-2^{-L},
\qquad
\alpha-y
=
\sum_{h=1}^M
2^{-h}
\mathsf G_a^{\mathrm{br}}
\mathbf1_{\{L\ge h\}}.
\tag{IA-R2.2}
```

*IA-R2.1, IA-R2.2 by integral zero-gap elimination, diagonal bridge conjugacy, and Green inversion of the exact layer-cake source.*

In Knight order put

```math
J_h:=\{r:L_r^{\mathrm K}\ge h\},
\qquad
1\le h\le M.
```

The sets are strictly nested. Each is a union of ordinary linear intervals,
and its boundary has two coefficients for every interval component. With
$\nu_h=|\operatorname{supp}(\partial^{\mathrm K}\mathbf1_{J_h})|$,

```math
[\mathrm P]\qquad
Q_L^{\mathrm K}
=
2^M
-
\sum_{h=1}^M
2^{M-h}
\partial^{\mathrm K}\mathbf1_{J_h},
\qquad
M\le\operatorname{plat}_{\mathrm K}(L)-2.
\tag{IA-R2.27}
```

The same layers give exact coarea and loss ledgers:

```math
\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)
=
\sum_{h=1}^M
2^{-h}\operatorname{wt}_\omega(J_h),
\qquad
\sum_{h=1}^M|\partial_zJ_h|
=
2\operatorname{rise}(L)
\le2z.
```

*By IA-R2.27: legal layer decomposition, no-cancellation boundary coarea, weighted summation by parts, and the temporal interpretation of Knight shift by $z$.*

The final inequality guarantees a layer with small shifted boundary
$|\partial_zJ_h|$ relative to the average $2z/M$. It does not by itself
guarantee a layer with few ordinary Knight intervals, because ordinary
interval rank is measured by $|\partial_1J_h|/2$.

## 4. Global Positive-Cycle Reductions

Every nontrivial positive integer cycle satisfies

```math
[\mathrm I/\mathrm{CAP}]\qquad
u>1.375\cdot10^{11},
\qquad
n>2.179\cdot10^{11}.
\tag{IA-R9.0}
```

*By IA-R9.0: Hercher's exact odd-member theorem under the verified-convergence premise, Bařina's published verification through $2^{71}$, and $D>0$.*

For every hypothetical positive integer cycle with $n\ge505$, the canonical
maximum-walk root has phasewise least-cylinder coordinates:

```math
[\mathrm P]\qquad
0<X_j=R_j<2^n,
\qquad
\upsilon_j=0,
\qquad
\kappa_j=0
\quad
\text{for every physical phase }j.
\tag{IA-R2.43}
```

Every gap-compressed physical carry also vanishes.

*By IA-R2.43: the canonical low-entry bound, uniform branch growth, parity-cylinder uniqueness below $2^n$, and the exact physical lift recurrence.*

Thus every nontrivial positive cycle lies on the phasewise lift-zero,
carry-free branch. This does not force $L=0$ and does not remove the
bridge/Green, sheet, reduced-cylinder, or Knight-arithmetic constraints.

## 5. Integral Repayment And Noncoprime Sheets

The sheet repayment factorization gives the exact cyclic extension

```math
[\mathrm P]\qquad
0
\longrightarrow
\mathbb Z/D_{\mathrm{cof}}\mathbb Z
\longrightarrow
\mathbb Z/D\mathbb Z
\longrightarrow
\mathbb Z/D_{\mathrm{red}}\mathbb Z
\longrightarrow0,
\tag{IA-R3.4}
```

which splits exactly when

```math
[\mathrm P]\qquad
\gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
=
\gcd(D_{\mathrm{red}},d)
=1.
\tag{IA-R3.5}
```

*IA-R3.4, IA-R3.5 by inner–outer repayment factorization, augmentation of the sheet circuit, and exact cyclic cokernel orders.*

No splitting is needed to treat shared primes. For every integral reduced
defect vector $\boldsymbol\delta=(\delta_s)_s$,

```math
[\mathrm P]\qquad
D_{\mathrm{cof}}\mid\Theta(\boldsymbol\delta)
\Longleftrightarrow
\boldsymbol\delta
=
q\mathbf1
+
\mathsf A_d^{\mathrm{out}}\mathbf r,
\qquad
(\mathsf A_d^{\mathrm{out}}\mathbf r)_s
=
\mathsf U r_{s+1}-\mathsf V r_s.
\tag{IA-R3.8}
```

The potential is unique up to a common integral gauge, and
$\mathbf c^{\mathrm{sh}}=\nabla\mathbf r$ is gauge-invariant. It obeys

```math
[\mathrm P]\qquad
\left\langle
\boldsymbol\delta,\mathbf c^{\mathrm{sh}}
\right\rangle
=
\frac{\mathsf U+\mathsf V}{2}
\left\|
\mathbf c^{\mathrm{sh}}
\right\|_2^2.
\tag{IA-R3.9}
```

*IA-R3.8, IA-R3.9 by solving the integral outer-sheet recurrence and cyclic expansion of its potential work.*

These statements close the algebraic cofactor obstruction, including wild
shared-prime cases. They do not assert that an arbitrary algebraic
representative is legal or positive.

## 6. Lifted Cylinders And Quantized Noncoprime Closure

Every integral lift of a reduced cylinder has the unique form

```math
\widehat R_s=\operatorname{ent}_s+\mathsf U k_s,
\qquad
\widehat H_s=\operatorname{end}_s+\mathsf V k_s.
```

On the concatenated reduced-block domain, cofactor closure is equivalent to a
constant lifted seam:

```math
[\mathrm P]\qquad
\widehat H_s-\widehat R_{s+1}=a
\quad(s\bmod d).
\tag{IA-R3.18}
```

The full integral obstruction vanishes exactly when

```math
[\mathrm P]\qquad
a\equiv0\pmod{D_{\mathrm{red}}},
\tag{IA-R3.19}
```

in which case a common gauge gives
$\widehat H_s=\widehat R_{s+1}$.

*IA-R3.18, IA-R3.19 by translating the integral sheet potential into lifted-cylinder coordinates and quotienting the common lift gauge.*

Assume $z_0<u_0$. Every maximum-rooted legal reduced block begins with parity
bits `11`, so

```math
[\mathrm P]\qquad
\operatorname{ent}_s\equiv3\pmod4,
\qquad
\widehat R_s-\widehat R_{s+1}\in4\mathbb Z.
\tag{IA-R3.20}
```

Consequently every cofactor-closed legal tuple satisfies

```math
[\mathrm P]\qquad
\begin{array}{ll}
\text{either}
&
L^{[0]}=\cdots=L^{[d-1]}
\text{ and the concatenated word is a proper power},\\[1mm]
\text{or}
&
\operatorname{osc}(\boldsymbol\delta)
\ge4(\mathsf U+\mathsf V).
\end{array}
\tag{IA-R3.21}
```

*IA-R3.20, IA-R3.21 by the legal initial-cylinder residue, four-divisibility of sheet carries, quantized sheet work, and cylinder uniqueness in the zero-carry case.*

For height cap $H$, the exact legal loss envelope is

```math
B_H^{\mathrm{leg}}
:=
\sum_{t=0}^{u_0-1}
\omega_t^{(0)}
\left(
1-
2^{-\min\{H,\lfloor tz_0/u_0\rfloor\}}
\right).
```

Hence

```math
[\mathrm P]\qquad
B_H^{\mathrm{leg}}
<
4(\mathsf U+\mathsf V)
\Longrightarrow
\text{no least-period noncoprime integer-admissible bridge of height }\le H.
\tag{IA-R3.23}
```

*By IA-R3.23: coordinatewise maximal legal bridge, exact mechanical loss, and the four-quantum alternative.*

On reduced closest positive rows, the first rows surviving this wall together
with the positive-lift basin gate are

```math
\begin{array}{c|c}
H&\text{first surviving reduced row}\\ \hline
2&(78,49)\\
3&(73,46)\\
4&(65,41)\\
\text{unrestricted}&(65,41).
\end{array}
```

At $(78,49)$ the only sheet carries allowed by the proved bounds are
$\{-4,0,4\}$.

*By exact formula evaluation of the legal loss envelope and positive-lift gate on reduced closest positive rows.*

Under full positive gluing,

```math
[\mathrm P]\qquad
\max_s k_s
\le
\left\lfloor
\frac{\mathsf V-1}{D_{\mathrm{red}}}
\right\rfloor,
\qquad
\widehat R_s
<
\frac{\mathsf U^2}{D_{\mathrm{red}}}.
\tag{IA-R3.24}
```

Conditional on the verified basin through $2^{71}$,

```math
[\mathrm P/\mathrm I]\qquad
\frac{\mathsf U^2}{D_{\mathrm{red}}}
\le2^{71}
\Longrightarrow
\text{no nontrivial positive cycle on the reduced row}.
\tag{IA-R3.25}
```

*IA-R3.24, IA-R3.25 by a maximal-lift seam estimate and the imported verified positive basin.*

Distinct adjacent blocks must diverge early, and full gluing is the
deterministic finite partial map

```math
[\mathrm P]\qquad
\operatorname{end}_s+\mathsf V k_s
=
\operatorname{ent}_{s+1}+\mathsf U k_{s+1},
\qquad
k_{s+1}
=
\left\lfloor
\frac{\operatorname{end}_s+\mathsf V k_s}{\mathsf U}
\right\rfloor.
\tag{IA-R3.28}
```

*By IA-R3.28: Euclidean division, the positive lift ceiling, and parity-cylinder uniqueness.*

The proved reduction is therefore finite on every fixed reduced row and
height. It does not prove that this partial map has no primitive nonconstant
directed cycle.

## 7. Positive Circuits And Interval Exclusion

For a positive integral transfer circuit

```math
A_it_i-B_it_{i+1}=\delta_i,
\qquad
t_i\in\mathbb Z_{\ge0},
```

exact interval elimination gives

```math
[\mathrm P]\qquad
A_It_r-B_It_s
=
\Theta_I(\boldsymbol\delta).
\tag{IA-R4.14}
```

Thus a positive interval residual forces a lower bound at its entrance, and a
negative residual forces a lower bound at its exit. If $\ell_i^{[b]}$ is the
largest endpoint floor forced by intervals of length at most $b$, then an
exact positive budget satisfies

```math
[\mathrm P]\qquad
\operatorname{gap}_0
+
\sum_i\operatorname{wt}_i\ell_i^{[b]}
>0
\Longrightarrow
\text{no nonnegative integral solution}.
\tag{IA-R4.16}
```

*IA-R4.14, IA-R4.16 by exact interval contraction, endpoint nonnegativity, simultaneous coordinatewise hull, and the positive weighted budget.*

This is an all-radius sufficient exclusion. It is not proved that every
nontrivial peel debt or every accepted pin circuit triggers it.

## 8. Coprime Low-Height Branch

For a least-period coprime integer-admissible bridge with $M\le2$, the
repayment coefficients are positive and contract to an exact positive span
circuit with determinant $D$, adjacent CRT pins, and a positive span-area
budget. Every such row is a closest positive row:

```math
[\mathrm P]\qquad
0<\varepsilon_{n,u}:=n-u\log_2 3<1,
\qquad
n=\lceil u\log_2 3\rceil.
\tag{IA-R5.9}
```

*By IA-R5.9: positive low-height repayment, the exact span-area budget, the height-one torus estimate, and the height-two area–pin incidence contradiction.*

For $u\ge67$, the mechanical increment word contains neither `00` nor `111`.
Every contracted span has length $O(\log u)$, and the number of occupied
sources is $\Omega(u/\log u)$.

*By IA-R5.10--IA-R5.12: closest-row slope localization, the span budget, continued-fraction separation, and the imported Gouillon estimate.*

No nonempty proper height-one contracted segment is neutral. At height two,
the only neutral segment with exactly two internal sources has

```math
[\mathrm P]\qquad
\left(
n(I),\ell(I),q_{\mathrm{first}},q_{\mathrm{last}}
\right)
=
(1,1,3,-2)
\tag{IA-R5.15f}
```

or its simultaneous sign reverse.

*By IA-R5.15f: exact segment elimination, endpoint divisibility, the low-height source alphabet, and unique factorization.*

This does not classify or exclude arbitrary multi-source neutral cores.
Pin-perfect exclusion and a row-uniform determining radius also remain open.

## 9. Positive Top-Layer Peel

On the coprime positive dense-repayment branch in the binary-increment strip
$0<z\le u$, write

```math
(\mathsf A_a^{\mathrm{br}}U)_t
=
2^{a_t+1}U_{t+1}-3U_t
=
d_t,
\qquad
d_t=2^{M-L_t},
```

with $U_t>0$ and $v_2(U_t)=M-L_t$. Put

```math
J:=\{t:L_t=M\},
\qquad
e_t:=\mathbf1_J(t),
\qquad
U_t':=\frac{U_t-e_t}{2}.
```

Then $U'\in\mathbb Z_{\ge0}^u$. With

```math
L_t^-:=\min\{L_t,M-1\},
\qquad
d_t^-:=2^{M-1-L_t^-},
```

one has the exact peel identity

```math
[\mathrm P]\qquad
(\mathsf A_a^{\mathrm{br}}U')_t
=
d_t^-+b_t^J,
\qquad
b_t^J
=
e_t-2^{a_t}e_{t+1}
\in\{-2,-1,0,1\}.
\tag{IA-R3.42}
```

*By IA-R3.42: the exact dyadic valuations of positive dense repayment and direct substitution after removing its top binary digit.*

The correction $b^J$ and the truncated source may cancel under the inverse
transfer. It is not proved that $b^J$ is separately integral under Green
inversion, separately sign-compatible, always excluded by interval transfer,
or removable while preserving positive integral repayment.

The boundary ledger supplies

```math
\sum_{h=1}^M|\partial_zJ_h|\le2z,
```

so some superlevel layer has low shifted boundary relative to the average.
No theorem presently converts this fact into low ordinary interval rank or
into peel absorption.

## 10. Supporting Canonical Restrictions

The remaining canonical families supply additional exact restrictions:

- chord determinants, prime-power resonance, contracted prime-depth
  integrality, and exact one-/two-chord finite-field coset gates;
- direct mechanical-floor monotonicity, analytic row envelopes, exact
  continued-fraction certificates, and their proved endpoint;
- unit-free boundary-complexity growth
  $\operatorname{plat}_{\mathrm K}(L)(M+\log u)=\Omega(u)$, stronger
  coefficientwise-unit sparse-repayment bounds, endpoint jump valuations, and
  an exact all-row cyclotomic two-cap exclusion; and
- cofactor divisibility gates excluding noncoprime legal singletons and
  proper subsets of sheets carrying one common unit defect.

*By the proved IA-R3.29--IA-R3.33, IA-R6, IA-R7, and IA-R8 families under their displayed coprime, noncoprime, unit, low-height, prime-local, finite-field, and imported-estimate hypotheses.*

These restrictions do not presently combine into a general legal
representative exclusion. In particular, prime-local or quotient-level
completeness does not transfer positivity or legality.

## 11. Exact Current Closure Boundary

The proved state yields the following task-neutral boundary.

1. The cyclic obstruction and its integral coordinate realizations are exact.
2. On the concatenated reduced-block domain, noncoprime cofactor closure is
   exactly constant lifted-cylinder seam, and full integral closure is exactly
   zero seam class.
3. Legal sheet carries are multiples of four. Constant sheet carry gives
   identical reduced blocks and a proper power; every heterogeneous
   cofactor-closed tuple requires defect oscillation at least
   $4(\mathsf U+\mathsf V)$.
4. The exact legal loss wall and the positive lift ceiling remove all reduced
   rows below their stated gates. Beyond them, full noncoprime gluing is a
   deterministic finite lifted-cylinder partial map whose primitive
   nonconstant cycles are not excluded.
5. The coprime height-at-most-two branch is a positive closest-row span
   circuit with short mechanical grammar and strong interval restrictions.
   Arbitrary height-two neutral cores are not excluded.
6. The coprime high-height branch admits exact positive top-layer peeling, but
   absorption or exclusion of the resulting signed debt is open.
7. Every nontrivial positive cycle is globally long and lies on the phasewise
   lift-zero, carry-free branch; this does not force the canonical bridge to
   vanish.

The precise high-height implication that remains unproved is:

```math
[\mathrm O]\qquad
\mathsf A_a^{\mathrm{br}}U'
=
d^-+b^J
\text{ with positive integral compatibility}
\Longrightarrow
\begin{cases}
\text{an interval-transfer exclusion, or}\\
\text{a positive integral height-}(M-1)\text{ repayment}.
\end{cases}
```

The precise noncoprime implication that remains unproved is:

```math
[\mathrm O]\qquad
\text{every directed cycle of the legal quantized lifted-cylinder map}
\Longrightarrow
\text{a constant-block proper power}.
```

The precise low-height coprime implication that remains unproved is:

```math
[\mathrm O]\qquad
\text{every accepted height-two neutral core}
\Longrightarrow
\text{one of the already excluded local configurations}.
```

These are open statements, not canonical results.

### Wall-effect heuristic

**[$\mathrm H$]** When a proposed closure mechanism requires a special
antecedent, search should provisionally assume that a stricter upstream
obstruction may prevent that antecedent from occurring. In the current CTF
evidence, all $1{,}552{,}622$ nonzero legal towers on ten complete small-row
languages are cap-primitive, yet none has full-zero obstruction; the proposed
proper-cap closure mechanism is therefore never reached. On the horizontal
side, all $1{,}080{,}226$ tower-derived full arcs admit no rank-one or ordered
rank-two positive integral circuit at any state size, even under free
cross-row and cross-tower mixing. This “wall effect” is not a theorem and
must not enter a proof dependency, but it is the default search prior:
measure whether a proposed antecedent is populated before optimizing its
downstream closure mechanism, and search first for the stronger obstruction
that may make the antecedent empty.
