# Theory Result Index

Externally readable index of theorem-level results proved in, or imported by,
the repository. Standalone entries state their hypotheses and conclusions;
named supporting results in a larger chain are recorded at minimum by canonical
name, proof status, and source. Proofs remain in the linked files.

## Scope And Status

- **Proved** — a complete repository proof is recorded.
- **Imported proved** — an external theorem is cited in the linked source.
- **Proved conditional** — the displayed implication is proved under all
  displayed hypotheses; the index does not assert those hypotheses
  universally.
- **Computer-assisted proved** — an exact certificate meets the exceptional
  theorem threshold: it either discharges a named necessary finite obligation
  in an active closure proof or establishes a novel, major standalone bound or
  exhaustive exclusion.

Unnamed proof steps, conjectures, empirical observations, falsified claims,
research priorities, and program commentary are excluded. Named proved
reductions and supporting lemmas are included even when they are not expected
to be reused.

Exactness, scale, or a no-counterexample outcome alone does not justify a
computer-assisted entry. Older entries remain subject to claim-level audit
against the closure-critical or landmark threshold; failures belong in a
workspace empirical-results file only if durably program-shaping, and
otherwise in the work ledger and `working_data/` alone.

The coverage basis is the current non-archived results and formal-proof layer.
Archived files and historical result versions are excluded unless a current
canonical source explicitly imports their result. A superseded formulation is
not counted separately when a later canonical result contains its surviving
content.

## Compact Glossary

The accelerated Collatz branches are

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

| Symbol | Meaning |
|---|---|
| $(n,u)$ | Row of length-$n$ binary words with exactly $u$ one-bits. |
| $z$ | Zero-count $z=n-u$. |
| $D$ | Row denominator $D=2^n-3^u$. |
| $\lambda_3$ | Critical slope $\lambda_3=\log_2 3$. |
| $\Lambda_{n,u}$ | Row expansion ratio $2^n/3^u$; $D>0$ iff $\Lambda_{n,u}>1$. |
| $w$ | Rooted binary parity word; $w^{(j)}$ is its phase-$j$ rotation and $[w]$ its necklace. |
| $\rho(w)$ | Translation numerator defined by $2^nT_w(x)=3^u x+\rho(w)$. |
| $\rho_j(w)$ | $\rho(w^{(j)})$. |
| $\rho_{\min}(w)=\rho_{\min}([\boldsymbol\gamma])$ | Minimum rooted translation numerator $\min_j\rho_j(w)=\min_iF_i(\boldsymbol\gamma)$. Older constrained-$\rho$ and RLL documents may call this $R(g)$ or $R(\boldsymbol\gamma)$. |
| $X_j(w)$ | Rational fixed coordinate $\rho_j(w)/D$. |
| $m(w)$ | Word floor $\min_jX_j(w)$. |
| $w_A$ | Balanced upper-mechanical $A/B$ necklace, $A=10$, $B=110$, in the strip $z\le u<2z$. |
| $m_A$ | AB floor $m(w_A)$. |
| $M(n,u)$ | Row maximum $\max_w m(w)$; by AB minimax, $M(n,u)=m_A$ in the AB strip with $D>0$. |
| $R_j$ | Least residue in $[0,2^n)$ whose first $n$ parities are $w^{(j)}$. |
| $h_A(j)$ | Centered AB height $X_j(w_A)-m_A$. |
| $G_A^-(w)$ | $\max_j\bigl(h_A(j)-(X_j(w)-m(w))\bigr)_+/m_A$, where $y_+=\max(y,0)$. |
| $y_t$ | Integer shadow orbit: $y_0=R(w)$ and $y_{t+1}=T_{w_t}(y_t)$. |
| $M_{u,z}$ | Mechanical trough numerator $\rho_{\min}(w_A)=Dm_A$. |
| $\omega_t$ | Mechanical weight $2^{t+\lfloor tz/u\rfloor}3^{u-1-t}$. |
| $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ | Canonical rooted loss $M_{u,z}-F_r$. |
| $\mathbf g=(g_t)_t$ | Temporal zero-gap word; older results and work ledgers may use $\boldsymbol\gamma=(\gamma_t)_t$. The scalar $\gamma$ used in Knight arithmetic is a different, locally defined object. |
| $\mathfrak g_j$ | Mechanical support gap $q_{j+1}-q_j$ in ABC Layer 1/2; older Layer 1/2 results and work ledgers may use $g_j$. |
| $h_A^0(s)$ | Centered Layer 2 baseline height $x_s^0-m_A^0$; older Layer 2 results and work ledgers may use $g_s^0$. |
| $h_A^{\mathrm{cmp}}(t)$ | Parent-anchor comparison height $x_t-(1+\epsilon)m_A$; older Layer 1/2 results and work ledgers may use $h_t$. |
| $H_i$ | Layer 2 additive run source $6(1-(3/4)^{a_i})$ in $\phi_{i+1}=\Gamma_i\phi_i+H_i$. |
| $\widehat H_t$ | Reindexed Layer 2 additive run source $H_{i_h+t}$; older contraction-gap results and work ledgers may use $h_t$. |
| $\mathcal A_p$ | AB parent-anchor admissibility interval; older AB mechanical proofs and results may use $H_p$. |
| $\mathcal M_p$ | Selector harmful-middle interval; older selector-phase notes and reports may use $H_p$. |
| $\operatorname{Hit}_{u,z}(M)$ | Number of legal flat-core endpoints equal to zero modulo a divisor $M\mid D$. |
| $\operatorname{CovCx}_{u,z}$ | Downward-closed complex of jointly attained full prime-power factors of $D$. |
| $W_{+,\mathrm{prim}}(\xi)$ | Primitive dyadic--ternary integer mass of a finite signed Frobenius-cell configuration after extracting its minimum powers of $2$ and $3$. |
| $N_{\rho,M}^{\mathrm{root}}(r)$ | Number of rooted length-$n$, weight-$u$ words with $\rho(w)\equiv r\pmod M$. |

Symbols local to one theorem are defined in that theorem. The maintained
repository glossary is the
[`IA canonical symbol registry`](integer-admissibility/reference/ia-canonical-symbol-glossary.md);
the unqualified glossary is retained only for pre-canonical documents.

---

## 1. Rational Cycles And Fixed-Row Extrema

### 1.1 Lagarias rational-cycle framework

Source: [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md), Part I.

- **Unique rational cycle.** — *Imported proved (Lagarias).* Let
  $w\in\{0,1\}^n$ contain $u$ ones and suppose $D\ne0$. The branch composition
  has the unique fixed point

  ```math
  x_0=\frac{\rho(w)}{D},
  ```

  and its cyclic profile is $X_j(w)=\rho_j(w)/D$ for $0\le j<n$.

- **Integer-cycle criterion and rotation invariance.** — *Imported proved
  (Lagarias).* Under the same hypotheses, the rational profile is an integer
  cycle with parity word $w$ iff

  ```math
  D\mid\rho_j(w)
  ```

  for one, equivalently every, $j\in\{0,\ldots,n-1\}$.

- **Cycle-relevant strip (CC-R7a).** — *Proved.* Every nontrivial positive
  cycle of least period $n$ with $u$ odd members satisfies

  ```math
  u<n<2u,
  \qquad
  0<n-u<u,
  \qquad
  2^n-3^u>0.
  ```

- **Odd-coordinate least-period criterion (CC-R7b).** — *Proved.* A positive
  integral cyclic profile of length $n$ and with at least one odd coordinate
  has least period $n$ iff its odd coordinates are pairwise distinct.

### 1.2 Cyclic lattice theorem

Source: [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md), Part II.

- **Cyclic Smith normal form.** — *Proved.* Let $A_w\in M_n(\mathbb Z)$ be
  the cyclic matrix of

  ```math
  2x_{j+1}-3^{w_j}x_j=w_j
  \qquad(j\bmod n).
  ```

  For every nonempty binary word $w$,

  ```math
  \operatorname{SNF}(A_w)
  =\operatorname{diag}(1,\ldots,1,|2^n-3^u|),
  ```

  hence $\mathbb Z^n/A_w\mathbb Z^n\cong\mathbb Z/|D|\mathbb Z$.

- **Generalized $mx+d$ cycle-classification criterion.** — *Proved.* Fix odd
  integers $m,d$, and let a length-$n$ binary word $w$ contain $u$ one-bits.
  Write

  ```math
  D_m(w)=2^n-m^u,
  \qquad
  d_{\min}(w;m)=
  \frac{|D_m(w)|}{\gcd(|D_m(w)|,\rho_m(w))},
  ```

  where $\rho_m(w)$ is defined by
  $2^nT_w(x)=m^ux+d\rho_m(w)$.  If $D_m(w)\ne0$, the rooted rational fixed
  coordinate $d\rho_m(w)/D_m(w)$ is integral iff

  ```math
  d_{\min}(w;m)\mid d.
  ```

  Consequently, primitive cycles of the accelerated $mx+d$ map are exactly
  the primitive parity necklaces passing this divisor test whose resulting
  integral coordinates also have the prescribed parity pattern and sign.

### 1.2a Resonant-extension class identifications

Source:
[`resonant-extension-results.md`](integer-admissibility/shared-research/resonant-extension/results/resonant-extension-results.md).

- **Cyclic obstruction and canonical carry class (RE-R1).** — *Proved.*  For
  $1\le u<n$ and $D>0$,

  ```math
  \mathfrak o(w):=[\mathbf w]\in\operatorname{coker}A_w,
  \qquad
  \mathfrak o(w)=-2^n[\kappa].
  ```

  Both classes vanish exactly when $D\mid\rho(w)$.  The class $[\kappa]$ is
  independent of the chosen lift, while the bounded canonical $\kappa$ is a
  distinguished $2$-adic representative.  An explicit cokernel character
  sends $\mathfrak o(w)$ to $\rho(w)\bmod D$.

- **Integral splitting of triangular monodromy (RE-R2).** — *Proved in the
  same $1\le u<n$, $D>0$ domain.*  The filtered integral extension represented
  by

  ```math
  M_w=
  \begin{pmatrix}3^u&\rho(w)\\0&2^n\end{pmatrix}
  ```

  splits over its original lattice, equivalently is diagonalized by an
  integral unipotent conjugacy, iff $D\mid\rho(w)$.  Rational or
  finite-index splitting is not equivalent.

- **Lifted determinant height and CRF-R47 character (RE-R3).** — *Proved.*  For
  every legal bridge,

  ```math
  \mathfrak h_t=nt-uj_t=r_t+uL_t,
  \qquad
  \mathcal P_L(Y)=\sum_tY^{-\mathfrak h_t}.
  ```

  In a coprime row,

  ```math
  F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
  ```

- **Exact coprime arithmetic quotient and legal relation lattices (RE-R4).**
  — *Proved.*  If $\gcd(n,u)=1$, then

  ```math
  \mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)
  \cong\mathbb Z/D\mathbb Z,
  ```

  and, for an integer representative $\widetilde\gamma$ of the Knight unit,

  ```math
  (Y^u-2,Y^n-3)=(D,Y-\widetilde\gamma).
  ```

  Circuit and Graver questions are defined only after declaring a finite
  relation lattice $\ker\Phi_{n,u,S}$ or a bounded-support integral syzygy
  matrix; the theorem does not supply a legal conformal decomposition.

- **Axis collapse and boxed Graver boundary (RE-R4a).** — *Proved for every
  finite exponent set in the coprime quotient.* Each coordinate-axis
  intersection is exactly $D\mathbb Ze_s$, so no multi-support modular
  relation is support-minimal. Ordinary circuits are therefore axis-only
  under the lattice-primitive convention and absent from the modular lattice
  under the ambient-gcd convention. Non-axis Graver elements have every
  coefficient strictly smaller than $D$ in absolute value; conformal Graver
  extraction preserves signs, support containment, and coefficient boxes,
  but not bridge legality, cap normalization, rooting, or endpoint order.

- **Integral odd-phase elimination and weighted Green gauge (RE-R5).** —
  *Proved.*  Unimodular elimination of physical zero phases gives

  ```math
  A_w\sim_{\mathrm{GL}_{\mathbb Z}}
  I_z\oplus\mathcal B_{\boldsymbol\gamma}.
  ```

  For a legal bridge,

  ```math
  \mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a,
  \qquad
  \Lambda_L=D_L^{-1}\mathbb Z^u,
  ```

  so the gauge is an exact integral isomorphism on $\Lambda_L$, not generally
  on the standard lattice.  Inclusion of $\mathbb Z^u$ into $\Lambda_L$
  nevertheless induces an abstract cokernel isomorphism because the lattice
  quotient is $2$-primary and $D$ is odd; it does not preserve simple
  representatives.  The obstruction source is $2^{-L}$; CRF-R35's source
  $\mathbf1-2^{-L}$ is its affine complement relative to the mechanical
  source.

- **Master class-level unification and representative boundary (RE-R6).** —
  *Proved from RE-R1--RE-R5 and CRF-R47.*  The obstruction, carry, monodromy,
  candidate Green-source, rooted numerator, and Knight character are exact
  realizations of one cyclic $D$-torsion class.  Their distinguished
  representatives retain different $2$-adic, Archimedean, sparse-support,
  and norm information, so collapsing to the abstract class neither yields a
  legal inverse theorem nor transfers low complexity between representations.

### 1.2b Resonant-transfer representative system

Source:
[`resonant-transfer-results.md`](integer-admissibility/shared-research/resonant-transfer/results/resonant-transfer-results.md).

- **Functorial cyclic transfer circuit (RT-R1).** — *Proved.*  A cyclic
  dyadic--ternary first-order system has associative interval contraction,
  exact complementary-arc Green formulas, endpoint CRT pins, determinant the
  difference of the two full products, and Smith form
  $\operatorname{diag}(1,\ldots,1,|D|)$.

- **Twisted-sheet Knight intertwiner and cyclic quotient (RT-R2).** — *Proved
  for every positive-$D$ row.*  The rank-$u$ ring $\mathscr K_d$ retains all
  $d=\gcd(n,u)$ temporal sheets.  Its temporal monomial basis is unimodular,
  multiplication by $h$ intertwines with $\mathcal G_a$, and
  $\mathscr K_d/h\mathscr K_d\cong\mathbb Z/D\mathbb Z$ with cyclic Smith
  form.  The construction is independent up to integral gauge of the chosen
  Bézout pair.

- **Inner--outer Green factorization (RT-R3).** — *Proved.*  The exact Green
  numerator factors into reduced-Knight and outer-sheet geometric factors,
  satisfies $hW=D$, gives an iff integral repayment criterion, and produces
  the determinant-$D$ outer sheet circuit.

- **Split two-boundary complex and primewise completeness (RT-R4).** —
  *Proved.*  The boundary pair
  $\partial_dV=((Y-1)V,(S-1)V)$ is a saturated split injection with an exact
  curl complex.  Integral repayment of $V$ is equivalent to simultaneous
  integral repayment of both boundaries.  At every prime power dividing $D$,
  the inner boundary controls primes dividing $D_0$ and the sheet boundary
  controls the complementary primes.  The theorem does not split the legal
  positive cone componentwise.

- **Carry-completed representative transfer (RT-R5).** — *Proved from WU-R4
  and RT-R2.*  The rational profile, parity-cylinder residue profile, positive
  dense bridge source, and weighted carry source satisfy one exact all-row
  sheeted transfer equation before quotienting; applying $\partial_d$ gives
  the carry-completed boundary equation.  The $d=1$ specialization is the
  coprime canonical-boundary square.

- **Augmentation--cofactor and periodic carry structure (RT-R6).** — *Proved.*
  The outer sheet operator has the exact extension
  $0\to\mathbb Z/S_d\to\mathbb Z/D\to\mathbb Z/D_0\to0$, splitting exactly
  when $\gcd(D_0,d)=1$.  Cofactor cancellation is equivalent to an integral
  periodic mixed-radix carry, admits a unique adjacent-carry normal form, and
  forces every nonconstant defect vector to have oscillation greater than
  $2^{n_0}$.  Unrestricted lifts of fixed reduced classes realize every
  cofactor class, so legality remains essential.

- **Finite pin--lift descent (RT-R7).** — *Proved for bounded nonnegative
  dyadic--ternary circuits.*  Iterated least-CRT decomposition preserves the
  determinant and decides bounded integral solvability after at most
  $\lceil\log_6(1+Y_{\max})\rceil$ levels.  This is an equivalence, not a
  uniform no-acceptance or radius-two theorem.

- **Positive CRT normalization and affine digit conjugacy (RT-R7.7).** —
  *Proved for strictly positive integral solutions of RT-R7 circuits.*  The
  least-positive and least-nonnegative CRT normal forms are related by an
  explicit full-modulus shift, with conjugate defect circuits and identical
  exact budgets after the induced base correction.

- **Signed defect blocks and positive-cost exclusion (RT-R7.8).** — *Proved
  for positive RT-R7 solutions with an exact positive-weight budget.*  Signed
  defects force one-sided digit demands, zero-defect blocks have primitive
  dyadic--ternary profiles, and their forced costs give exact sufficient
  exclusions and a generic first-lift gap.

- **Two-sided window pins and cap-based uniqueness (RT-R7.9).** — *Proved for
  RT-R7 circuits.*  Multi-edge elimination gives nested two-sided CRT pins;
  a symmetric radius-$r$ window uniquely determines a coordinate whenever
  its modulus lower bound $6^r$ exceeds the declared coordinate cap.

- **Sheet boundary as CRF block-defect derivative (RT-R8).** — *Proved in the
  CRF-R48 concatenated reduced-block domain.*  In temporal coordinates the
  sheet boundary is $v_{j+1,s}-v_{j,s}$, and its reduced mechanical weighted
  trace is exactly $-2^M(\Delta_{j+1}-\Delta_j)$.  Thus the sheet boundary
  retains precisely the augmentation-zero part of the CRF block-loss vector.

- **Integral sheet potential, work, and short decoder (RT-R9).** — *Proved
  for cofactor-admissible integral defect vectors, with boundary statements in
  the RT-R8 domain.*  Cofactor closure is equivalent to
  $\boldsymbol\delta=q\mathbf1+\mathcal T_d\mathbf r$ and satisfies
  $\langle\boldsymbol\delta,\nabla\mathbf r\rangle
  =(\mathsf U+\mathsf V)\|\nabla\mathbf r\|_2^2/2$.  Every nonconstant
  potential forces defect oscillation and an oriented sheet chord of size at
  least $\mathsf U+\mathsf V$; equality is exactly a binary sheet cut.  Under
  the displayed height and no-wrap bounds, centered reduced-code differences
  decode the integral carry and reduce closure to a constant-intercept check.

- **Interval-transfer hull and positive-cost exclusion (RT-R10).** — *Proved
  for nonnegative cyclic transfer circuits with an exact positive-weight
  budget.*  Exact interval elimination yields simultaneous endpoint lower
  bounds; their coordinatewise hull gives a monotone sufficient exclusion.
  Radius one recovers signed defect demand, while radius two has Schur
  numerator $A_{i+1}d_i+B_id_{i+1}$.

- **First exact height-two legal-loss wall crossing (RT-R11).** —
  *Computer-assisted proved on the 187 reduced closest positive rows with
  $2\le u_0\le306$, and exhaustive at the first crossing $(23,14)$.*  The
  exact legal maximum remains below $\mathsf U+\mathsf V$ at $(21,13)$ and
  first exceeds it at $(23,14)$.  The complete first-crossing language has
  11,169 distinct translated codes; its 12 decoder-reaching short pairs all
  have one common nonzero intercept oscillation and none closes.

- **Lifted cylinder seam factorization (RT-R12).** — *Proved for integral
  reduced-cylinder tuples.*  The cofactor class vanishes exactly when the
  cylinder pair admits integral lifts with one constant cyclic seam.  The seam
  is gauge-invariant modulo $D_0$, and the full integer obstruction vanishes
  exactly when its class is zero.

- **Legal carry quantization and four-quantum closure (RT-R13).** — *Proved
  for maximum-walk legal reduced blocks; the basin corollary imports the
  verified Collatz basin below $2^{71}$.*  Every legal cylinder begins in
  residue $3\bmod4$, so every seam carry is divisible by four.  A cofactor
  closure is therefore either a repeated proper power or has defect
  oscillation at least $4(\mathsf U+\mathsf V)$.  The exact legal loss
  envelope and positive-lift ceiling give finite reduced-row exclusion gates.

- **Early divergence and finite lifted-cylinder graph (RT-R14).** — *Proved
  for bounded-height legal blocks satisfying the constant-seam equations.*
  The first bridge-height difference gives the exact $2$-adic valuation of
  the cylinder-start difference.  Every surviving low-height heterogeneous
  seam diverges within $O(\log u_0)$ phases, and full gluing is a deterministic
  finite partial map on the bounded lifted-cylinder states.

- **Cyclewise lift constancy and fixed-slab reduction (RT-R14a).** — *Proved
  in the fully glued positive lifted-cylinder state space.* The lift
  coordinate is nonincreasing on every edge and therefore constant on every
  directed cycle. Each cycle lies in one dyadic slab and reduces to a scalar
  partial map $F_{\bar k}(R)=H-D_0\bar k$ with
  $\bar k\le\lfloor(\mathsf V-4)/D_0\rfloor$. A fixed point is a
  constant-block proper power; only cycles of length at least two inside a
  fixed-lift map remain open. The exact wall sum and the sufficient
  state-conditioned ranking predicate
  $W(K)\ge-D_0\bar k$ are proved.

- **Positive top-layer peel (RT-R15).** — *Proved identity under the CBR-R4
  positive dense repayment.*  Removing the top binary layer preserves
  nonnegative integrality and lowers the target height while adding a signed
  boundary debt in $\{-2,-1,0,1\}$.  Absorption of that debt while preserving
  positive integral repayment is not part of the result.

- **Reduced mechanical ceiling and fixed-lift smoothing (RT-R16).** —
  *Proved in the fully glued positive reduced-block setting; the
  reduced-length exclusion additionally imports IA-R7.3 and the verified
  basin below $2^{71}$.* Every lifted block-boundary value is at most
  $m_{\mathrm{mech}}(n_0,u_0)$. Hence no nontrivial fully glued noncoprime
  cycle has
  $n_0\le114{,}208{,}327{,}603$. In a fixed-lift layer, the scalar entrance
  displacement is exactly the RT-R9 sheet potential; the resulting positive
  headroom smoothing gives length-dependent defect-oscillation bounds and
  block-free necessary row conditions.

### 1.2c Integer-admissibility canonical consolidation

Source:
[`ia-canonical-results.md`](integer-admissibility/results/ia-canonical-results.md).
The source is the complete nine-family integration of the 62 accepted live
results from the frozen 311-result survey and named 2026-07-24 low-rank
delta. Later RE/RT/CTF results remain authoritative in their source files
until an explicit reconciliation.

- **Cyclic transfer and obstruction (IA-R1).** — *Proved for nondegenerate
  cyclic dyadic--ternary circuits and their positive-$D$ Collatz row
  realizations.*  Interval contraction is associative, the cyclic Smith
  cokernel has order equal to the difference of the two coefficient products,
  and the sheeted mechanical realization has cyclic cokernel
  $\mathbb Z/D\mathbb Z$.  At $d=1$ it is exactly the RE-R4 two-relation
  Knight quotient.  Rooted carry, filtered splitting, finite relation
  lattices, and representative boundaries remain named canonical companions.

- **Legal transfer, boundary, and Green geometry (IA-R2).** — *Proved on the
  displayed legal-bridge, coprime, and concatenated reduced-block branches.*
  The exact bridge language gives the mechanical Green equation and laminar
  interval-token loss, the lifted-height character gives the lossless
  endpoint derivative, the two sheet boundaries reconstruct the source
  integrally, and the sheet boundary is the CRF-R48 block-loss derivative on
  their exact shared domain. Signed boundaries do not independently imply
  positivity or legality.

- **Integral repayment and noncoprime sheets (IA-R3).** — *Proved for every
  positive-$D$ row, with coprime quotient and legal-sheet conclusions on
  their displayed branches.* Inner--outer factorization gives exact integral
  repayment and the augmentation--cofactor extension. Cofactor closure has
  an integral sheet potential with quantized work, exact short decoding,
  constant lifted-cylinder seams, four-quantum legal carries, an exact legal
  envelope and lift ceiling, logarithmic early divergence, and a
  deterministic finite partial map. The universal geometric-cofactor gate
  exactly excludes noncoprime singletons and proper-subset identical
  unit-cell defects, while cyclotomic resultants give necessary multi-defect
  gates. RT-R11 remains an exact finite companion, and RT-R15 contributes
  only its proved peel identity.

- **Positive circuits and finite pin descent (IA-R4).** — *Proved for bounded
  nonnegative dyadic--ternary circuits, with positive statements on strictly
  positive solutions and an all-radius cost extension for arbitrary positive
  integral coefficients.* Least-CRT descent terminates, positive and
  nonnegative normalizations are affinely conjugate, signed defect blocks
  give positive-cost exclusions, directed intervals give simultaneous
  endpoint-cost exclusions, and two-sided windows give cap-based uniqueness.
  CBR-R16.1--CBR-R17.6 are named direct corollaries with the CBR-R13.5
  geometric imports retained explicitly.

- **Low-height span circuits and closest-row localization (IA-R5).** —
  *Proved for coprime, least-period, integer-admissible nonzero legal bridges
  under the positive-$D$ CBR-R2 hypotheses with $M(L)\le2$.*  Full-support
  repayment is positive and octave ordered, contracts to a determinant-$D$
  positive span circuit with adjacent CRT pins, and obeys the exact
  span--area budget. Consequently
  $0<\varepsilon_{n,u}<1$ and $n=\lceil u\log_2 3\rceil$; closest rows have
  the short mechanical grammar and logarithmic span locality. The full CBR
  packing, energy, rearrangement, neutral-segment, and row-uniform complexity
  results remain named canonical companions, while CBR-C2 retains the exact
  finite counterexample boundary.

- **Chord resonance and prime-depth span obstruction (IA-R6).** — *Proved on
  the displayed coprime-row, positive-rational, contracted-system, and
  prime-field branches.*  Knight chords factor through exact smaller
  determinants with full prime-power resonance restrictions. Positive
  rational repayment gives exact block identities and all-chord octave
  discrepancy; every contracted span circuit has rank-one modular kernels,
  uniform distinguished-depth numerators, and one scalar integrality
  obstruction. The Knight subgroup order gives exact anchored one-chord and
  homogeneous two-chord coset criteria. Positivity, admissibility, and
  low-cardinality hypotheses remain confined to their declared branches.

- **Direct row-floor bounds (IA-R7).** — *Proved and exact
  computer-assisted proved on the displayed row and certificate domains.*
  Fixed-length row floors decrease strictly with one-count, the mechanical
  floor has an analytic lower envelope, and exact rational arithmetic proves
  the $2^{71}$ row-floor bound through
  $n=114{,}208{,}327{,}603$. The next semiconvergent is the exact endpoint
  of this particular sufficient certificate, not a counterexample to the
  desired row-floor inequality and not by itself a cycle exclusion.

- **Boundary complexity and exclusion (IA-R8).** — *Proved on the displayed
  coprime legal-bridge, unit-coefficient, singleton, and cap branches.*
  Canonical Knight boundaries obey unit-free support-height complexity;
  sparse unit repayment incurs exact arithmetic costs; large legal
  singletons are excluded above the stated threshold; and the cap
  $J=\{1,3\}$ is excluded on every coprime row by its exact cyclotomic
  resultant. No reduction of arbitrary bridges to those excluded classes is
  proved.

- **External positive-cycle length bound (IA-R9).** — *Imported proved
  theorem combined with imported computer-assisted proved verification.*
  Hercher's odd-member theorem and Bařina's verified convergence range imply
  that every nontrivial positive integer cycle has
  $u>1.375\cdot10^{11}$ and $n>2.179\cdot10^{11}$. This is an external lower
  bound, not a global cycle exclusion.

Canonical historical companion:
[`ia-canonical-historical-results.md`](integer-admissibility/results/ia-canonical-historical-results.md).
It exposes complete bounded statements for the already indexed source codes
CBR-R1, CBR-C2, CRF-R23, CRF-R30, and SP-R13. Their original index entries
remain the single discovery records; historical provenance no longer
excludes negative, closed, or reusable statements from the canonical bundle.
The complete 47-plus-13 treatment is recorded in the linked Phase C
classification rather than duplicated here.

### 1.2d Cap-tower first-return geometry

Source:
[`cap-tower-first-return-results.md`](integer-admissibility/descent-completion/cap-tower-first-return/results/cap-tower-first-return-results.md).

- **Exact cap descent and modular cap determination (CTF-R1).** — *Proved for
  coprime positive-$D$ legal bridges with positive integral dense repayment.*
  Every nonempty superlevel deletion is legal, and it preserves positive
  integral repayment exactly when its weighted cap source has zero mechanical
  obstruction. The descended repayment is strictly smaller and has the exact
  required dyadic valuation profile.

- **Minimal-height proper-cap nonvanishing (CTF-R1a).** — *Proved on a fixed
  coprime nontrivial row after the established height-zero exclusion.* A
  primitive admissible object of minimal bridge height has no vanishing proper
  cap obstruction.

- **Modular cap window (CTF-R1b).** — *Proved.* Modulo $2^B$, the dense
  repayment is determined by the top $B$ codistance layers through an exact
  forward window of radius at most $B$.

- **Exact top absorption (CTF-R1c).** — *Proved.* The top layer can be
  absorbed into a positive integral height descent exactly when its temporal
  indicator has zero mechanical obstruction. The source and peel-debt terms
  carry opposite half-indicator obstruction classes; the peel-debt Green
  response is coordinatewise negative.

- **Minimal-height coupled top-debt normal form (CTF-R1d).** — *Proved on
  the CTF-R1a minimal-height branch.* The top indicator has nonzero
  obstruction, so neither the debt-free source nor the peel debt is
  separately integrally repayable, although their sum has the explicit
  nonnegative integral peeled response. Pure top absorption is therefore
  unavailable on this branch.

- **Top-peel sign localization and canonical cap pins (CTF-R2).** — *Proved
  in the binary increment strip.* The combined peel has isolated unit debts
  exactly at top entrances. Each is strictly over-repaid inside its top
  component, creates no neutral entrance span, and yields one of three exact
  binary--ternary pin factorizations.

- **Conditional closest-row pin inventory (CTF-R2a).** — *Proved for rows
  independently known to be closest with $u\ge67$.* The first-repayment
  alphabet consists of exactly five displayed local cap types. This does not
  assert that arbitrary high-height rows are closest.

- **Positive first-return circuit and height--rank duality (CTF-R3).** —
  *Proved in the binary increment strip.* Contracting between successive top
  entrances gives a positive integral circuit with exact determinant
  products, explicit adjacent binary--ternary congruence pins, multiplicative
  closure, and
  $q_i^{\mathrm{FR}}/B_i\ge1/9$. Its rank is the temporal top-component count,
  and the shifted-boundary coarea ledger gives
  $m_{\mathrm{top}}+H\le z+1$.

- **Extremal block and CRT hierarchy (CTF-R3a).** — *Proved under the CTF-R3
  hypotheses.* At a global minimum of any same-bridge first-return circuit,
  every backward block is dyadic-supercritical and gives an exact lower
  bound and ternary congruence. Every supercritical forward block gives an
  upper bound and dyadic congruence; together they determine one CRT class.
  The entrance amplitude is odd, and the phasewise lift-zero theorem adds
  $x<2^n$ on its $n\ge505$ cycle branch.

- **Amplitude cap and proper-window dichotomy (CTF-R3b).** — *Proved under
  the CTF-R3 hypotheses.* A positive mechanical eigenfunctional bounds every
  repayment coordinate by twice
  $2^{H-1}/[3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1)]$. Consequently the
  entrance amplitudes obey the displayed half-size bound, and the
  first-return rank is bounded by twice an explicit CRT radius, or every
  entrance is uniquely pinned by a proper same-bridge window of that radius.
  The same cap gives an explicit row- and height-dependent bound on the first
  positive-repayment distance.

- **Exact five-arc minimum gate (CTF-R3c).** — *Proved under the CTF-R2a
  closest-row hypotheses, including $u\ge67$.* Exact odd endpoint CRT at a
  global minimum leaves only three candidates below $155$, and each has a
  forced successor with no outgoing arc in the five-type language. Hence
  $x_{\min}\ge155$, and $Y_{n,u,H}<155$ excludes the five-arc circuit.

- **Prefix-weighted noncoprime sheet energy (CTF-R4).** — *Proved in the
  cofactor-closed noncoprime sheet setting.* Pointwise dyadic divisibility of
  sheet carry strengthens the oscillation wall by its carry-mass-weighted
  average divisibility. Turning this into graph exclusion still requires a
  separate depth-to-divisibility theorem.

- **Multidigit coupled peel and ordered excursions (CTF-R5).** — *Proved
  under the CTF-R3 hypotheses.* Binary digit splitting gives an exact
  multidigit coupled peel. At the originally selected uniform depth, CTF-R3b
  actually places the whole repayment below the digit wall, so its high
  digit and carry are identically zero.

- **Canonical digit-wall exactness and code rigidity (CTF-R5a).** — *Proved
  in the coprime positive-determinant binary strip with
  $u\ge2$ and $0<z<u$.* At the CTF-R5 uniform depth, full obstruction zero is
  equivalent to vanishing signed digit debt.
  At any common depth above two canonical profile heights, equality of their
  modular low-digit codes forces equality of the profiles; every nonidentity
  same-row move must change that code.

- **Top-adaptive ordered excursions (CTF-R5b).** — *Proved under the CTF-R3
  hypotheses.* Choosing the digit wall just above both the source scale and
  the actual top-entrance maximum retains zero top boundaries and the
  seven-symbol carry alphabet without forcing the whole high digit to zero.
  Nontrivial ordered excursions occur exactly on an entrance-to-interior
  dyadic-overshoot branch. No legality-preserving removal is claimed.

- **Debt renormalization, class rotation, and the positive terminating basin
  (CTF-R6).** — *Proved for odd-determinant bridge division, with the stated
  legal binary-strip specializations.* The exact digit-debt recurrence is
  lossless, begins at the coupled top peel, enters a seven-symbol
  post-height alphabet, propagates support by at most one phase per scale,
  rotates the cokernel class by $2^{-1}$, and terminates on the positive
  rational-response locus exactly in class zero. Inside the integral bridge
  image its full terminating basin is
  $\mathsf A_a^{\mathrm{br}}\mathbb Z_{\ge0}^u$.

- **Dual-orbit synchronization (CTF-R6a).** — *Proved on the positive
  rational-response locus of a fixed indexed row.* The Archimedean
  high-quotient carry follows the same debt step and always terminates. It
  agrees with the modular debt at one scale, equivalently every scale,
  exactly when the rational response is integral; the synchronization defect
  obeys the exact signed-bit recurrence.

- **Same-class scale coalescence (CTF-R7).** — *Proved for positive rational
  responses on one fixed indexed odd-determinant row.* A class-neutral source
  exchange has an exact integral signed-digit recurrence, and the two modular
  debt orbits become identical after finitely many scales. This arithmetic
  coalescence does not construct a legal-edit path.

- **Interval boundary contraction of the scale fields (CTF-R7a).** —
  *Proved for every nonempty fixed interval on one indexed row.* Contracted
  modular debt, Archimedean carry, and synchronization defect each obey an
  exact update involving only their two boundary bits. Different return
  partitions must first be commonly refined.

- **Rational cap-deletion contraction (CTF-R7b).** — *Proved for every
  positive-height legal profile on a fixed positive-$D$ indexed row in the
  binary increment strip.* Every superlevel deletion is a strict positive
  rational-response contraction, independently of obstruction class.
  CTF-R1's zero-charge criterion remains the additional condition for
  integral-to-integral descent.

- **Rational first-return contraction and divided closure (CTF-R7c).** —
  *Proved for every positive-height legal profile on a fixed positive-$D$
  indexed row in the binary increment strip.* Top-entrance and
  first-repayment endpoint positivity, positive affine arc contraction, and
  multiplicative divided closure extend over the rational branch. Full
  peeled-vector nonnegativity, pin congruences, and CRT windows remain
  integral-only.

- **Indexed phase conjugacy and unit character transport (CTF-R8).** —
  *Proved on a fixed positive-$D$ binary indexed row, with typed downstream
  scopes.* Simultaneous cyclic rotation conjugates the indexed bridge
  operator and transports source, response, modular debt, Archimedean carry,
  synchronization, cap components, and positive-height return arcs. The
  scalar obstruction label is multiplied by the explicit unit
  $3^s2^{-E_s(a)}$; zero status, gcd, and additive class order are invariant.

- **Fixed-clock canonical rerooting and physical class unit (CTF-R8a).** —
  *Proved for normalized legal profiles on a fixed coprime lower-mechanical
  clock.* The unique centered-walk maximum rotates the physical gap necklace
  and resets the clock through an explicit nonconstant coboundary. The rooted
  gap plus inverse phase reconstructs the input, both coprime stabilizers are
  trivial, and the obstruction residue transports by the separate exact
  bridge-gauge unit $\nu_{\mathrm{root}}(L)$.

- **Fixed-index cap-layer face algebra and Boolean deletion closure
  (CTF-R9).** — *Proved for normalized legal profiles on a fixed
  binary-increment indexed row.* Superlevel deletion removes one cap rank,
  adjusted deletion operators satisfy the exact face relation, and every
  original-layer subset has a unique order-independent endpoint. Because a
  binary legal profile attains every intermediate height, its fixed-profile
  deletion closure is an oriented Boolean lattice; source, response, and
  total obstruction charge telescope to the subset endpoint.

- **Weighted common-refinement return calculus and exchange holonomy
  (CTF-R10).** — *Proved on one fixed positive-determinant binary indexed
  row, with positive height required for return data.* Weighted common
  refinement reconstructs both native top-return systems, dense and peeled
  holonomies are exact, and their dense-to-peeled conversion includes the
  required top-indicator correction. Divided closure is rational; adjacent
  congruences require an integral response and do not by themselves
  establish CTF-R2 pins or a proper block CRT window.

- **Exact rooted unit-cell prefix-extrema decoder (CTF-R11).** — *Proved for
  accepted normalized unit edits on a fixed coprime lower-mechanical clock
  in the binary strip.* The source rooted gap, inverse phase, and edit
  phase/sign determine the normalized and canonically rooted target gaps,
  levels, phase, height, and complete top mask. A constant-dimensional
  associative prefix-extrema summary supports two-leaf persistent updates
  and the root query in $O(\log u)$ after $O(u)$ build/storage, while explicit
  target levels and top output remain $O(u)$ and row-global. This is a
  hierarchical decoder, not a flat motif, compression theorem, or stable
  cross-row grammar.

- **Canonical debt representatives and exact cycle classification
  (CTF-R12).** — *Proved for odd-determinant division with the stated
  canonical-bridge specializations.* The half-open negative inverse-coordinate
  domain contains one representative of every cokernel class, and the debt
  step there is conjugate to multiplication by $2^{-1}$. Every positive
  rational-response debt orbit eventually enters that domain, where its
  vector and class periods agree exactly; on the cyclic bridge cokernel, the
  classes of additive order $m$ form
  $\varphi(m)/\operatorname{ord}_m(2)$ cycles of length
  $\operatorname{ord}_m(2)$. The restricted step is a permutation, not a
  descent.

- **Finite space--scale code for same-class exchanges (CTF-R12a).** —
  *Proved for CTF-R7 positive class-neutral pairs on one fixed indexed row.*
  Before finite coalescence, the integral response difference is the exact
  finite signed binary-digit sum of the emitted-bit differences. Its debt and
  bit support lies in the iterated backward causal cone of the initial source
  difference. No legal splitting theorem follows.

- **Legal-profile lattice and cokernel valuation (CTF-R13).** — *Proved for
  endpoint-displayed normalized profiles on one fixed binary bridge clock.*
  Legal profiles form a finite distributive lattice, canonically realized as
  order ideals of the legality poset. Fixed-height homogenized source class
  is a group-valued lattice valuation, and obstruction zero is exactly a
  weighted order-ideal equation in the bridge cokernel. Fiber connectivity
  or generation by legal atoms is not asserted.

- **Legal covers, join-irreducibles, and full-order charges (CTF-R13a).** —
  *Proved on the CTF-R13 endpoint-displayed fixed-clock lattice.* Legal covers
  add one minimal complementary cell, nonzero join-irreducibles are exactly
  principal ideals, and every one-cell fixed-height obstruction charge has
  exact additive order $D$. For $D>1$, every fixed-height fiber has a
  discrete inherited Hasse graph; nontrivial fiber topology requires a
  separately defined multi-cell adjacency.

- **Cap-deletion ribbons and minimal-zero ideals (CTF-R13b).** — *Proved on
  the CTF-R13 fixed-clock lattice, with the minimal-zero statement
  conditional on a nonempty zero fiber and nonzero empty-ideal class.* A
  proper cap deletion removes an upper boundary ribbon, and its fixed-height
  charge is a unit multiple of the raw cap class. Every inclusion-minimal
  nonempty zero ideal is cap-primitive; coprime gap-word primitivity is
  automatic rather than a separate tie-breaker.

- **Rational-Catalan cardinality and legal-language entropy (CTF-R13c).** —
  *Proved for coprime CTF legal-profile clocks; the positive-$D$ comparison
  additionally uses imported CC-R11.* The legal lattice has exactly
  $\frac1n\binom nu$ members, including zero. With $\theta_n=u/n$, its
  logarithmic size is
  $n\operatorname{Ent}_2(\theta_n)-\frac32\log_2n+O(1)$ away from the
  endpoint densities, while
  $\log_2(\#\operatorname{Legal}(a)/D)
  =n(\operatorname{Ent}_2(\theta_n)-1)+O(\log n)$.
  At $\theta_*=1/\log_2 3$, the unary exponent is
  $-0.0500444728116696\ldots$; this is a cardinality budget, not a residue
  equidistribution theorem.

- **Scale-free vertical cap calculus and positive transfer lift (CTF-R14).**
  — *Proved for normalized legal profiles on a fixed positive-determinant
  binary indexed row, with integral terminal claims on the positive integral
  sheet.* Normalized cap classes obey a scale-free affine recurrence in the
  cyclic cokernel and a bounded canonical-representative update. Coordinate
  ceilings of the positive cap responses give nonnegative integral transfer,
  bounded ceiling debt, exact telescoping, and source-free interval equations
  with two-sided congruences. The calculus reformulates cap-primitivity but
  does not exclude it.

- **Raw cap-class collision gives a strict sibling exchange (CTF-R14a).** —
  *Proved for proper cap deletions on the CTF-R14 row.* Equal raw classes of
  two proper caps produce legal height-$(H-1)$ deletion siblings in the same
  obstruction class whose rational responses differ by a strictly positive
  integral vector. This does not supply a legality-preserving exchange
  decomposition.

- **Odd-state normalization and component lowering (CTF-R15).** — *Proved on
  the positive integral CTF-R2--CTF-R3 branch.* Actual odd states satisfy the
  exact Collatz recurrence and every top-entrance amplitude is
  $3\bmod4$. Lowering any union of positive-superlevel components is legal,
  has an exact fixed-height source charge, and converts zero obstruction to
  the vanishing of that charge class.

- **Coarea slack and exceptional-skeleton reduction (CTF-R15a).** — *Proved
  on the CTF-R15 canonical endpoint clock.* Coarea slack is the sum of unused
  mechanical one-edges and excess lower-superlevel components; the terminal
  one-edge forces it to be at least one. Every nonstandard top arc charges
  injectively to this budget, so
  $1\le\operatorname{rank}_{\mathrm{exc}}(L)
  \le\operatorname{slack}_{\mathrm{co}}(L)$. Zero slack is impossible and
  slack one is rank one.

- **Standard-run gate and full-modulus low-rank pins (CTF-R15b).** — *Proved
  under CTF-R15a.* Shifting entrance states by five turns every standard
  $(8,9,5)$ arc into $8y_{i+1}=9y_i$, yielding an exponential run-length
  gate. Rank-one and rank-two exceptional contractions obey exact positive
  divisibility pins modulo $4D$, not merely prime-local constraints.

- **Exceptional-window amplitude and digit localization (CTF-R15c).** —
  *Proved under CTF-R15 with the received amplitude constant repaired.* A
  coarea-sensitive entrance bound gives a proper two-sided CRT radius, and
  every decorated proper window must recover an admissible
  $3\bmod4$ entrance. At digit depth above twice that bound, all high-digit
  activity is confined to the exceptional arcs. No singleton-lift or finite
  carry language is asserted.

- **Exceptional-rank and coarea parameter forcing (CTF-R16).** — *Proved on
  the positive integral CTF-R3 branch, using RBN-R9.3 for the row-uniform
  form.* Retaining actual exceptional rank sharpens the standard-run gate.
  Together with the exact
  $H+m_{\mathrm{top}}+\operatorname{slack}_{\mathrm{co}}=z+1$ ledger, it
  gives
  $\operatorname{slack}_{\mathrm{co}}(L)
  (\operatorname{ht}(L)+\log u)=\Omega(u)$.

- **Explicit low-height/small-slack rectangles (CTF-R16a).** — *Proved
  under CTF-R16 and imported IA-R9.0.* An explicit integer criterion excludes
  every bounded $(H,\operatorname{slack}_{\mathrm{co}})$ rectangle below
  its displayed frontier. In particular, slack one forces
  $\operatorname{ht}(L)\ge60{,}141{,}080{,}481$ on any hypothetical
  nontrivial positive cycle.

- **Complementary standard-run source gate (CTF-R16b).** — *Proved on the
  positive integral CTF-R3 branch.* The complement of any nonempty standard
  run has shifted source in $4D\mathbb Z_{>0}$ and obeys an exact
  coarea-sensitive source inequality. The rank-one gate extends to
  complements containing arbitrarily many exceptional arcs.

- **Complementary source and lift pins (CTF-R17).** — *Proved under the
  CTF-R3 circuit hypotheses.* A proper block source is pinned modulo $D$ by
  its complementary aggregate. A backward/forward CRT window gives an exact
  scalar amplitude lift and affine complementary-source lift; once the
  window modulus exceeds the amplitude cap, both are determined exactly.
  Different splits of one complement give the same full-$D$ residue, not
  independent pins.

- **Shortest-arc exact global pin (CTF-R17a).** — *Proved for a positive
  integral CTF-R15/CTF-R16b first-return circuit with $0<z<u$, arising from
  a hypothetical nontrivial positive cycle and having at least three top
  arcs, using CC-R11 and IA-R9.0.* A shortest top arc has source strictly
  between zero and $D$, so its proper complement determines that source as
  one exact residue. The theorem does not prove that this residue misses the
  legal local-source set.

- **Relaxed terminal-crossing countermodel (CTF-R17b).** — *Proved in the
  declared free-concatenation CTF-R2a arc model.* The primitive
  $S^sE^r$ family has arbitrarily large positive integral realizations on
  every fixed proper path and can delay forward supercriticality until the
  full lap, while its global fixed point is nonintegral. It rules out
  local-realizability and minimum-geometry proofs that omit one actual
  same bridge or a globally common amplitude.

- **Complete large-row relaxed clumped-tile exclusion (CTF-R17c).** —
  *Proved for the declared free-concatenation rows with $r,s\ge1$,
  $n=5r+3s$, $u=3r+2s$, $D>0$, and $n\ge232$, using imported CC-R11.*
  Neither $\mathsf S^s\mathsf E_7^r$ nor
  $\mathsf S^s\mathsf E_{23}^r$ has a positive integral fixed circuit.
  This is a complete exclusion only in the displayed large-row relaxed
  model, not a same-bridge legal CTF theorem.

- **Four-standard prohibition and linear coarea wedge (CTF-R18).** —
  *Proved for the positive-$D$ binary lower-mechanical clock, with the
  profile consequences under CTF-R15a.* The mechanical word contains no
  $(10)^4$ factor, so every standard top-arc run has length at most three and

  ```math
  m_{\mathrm{top}}\le4e_{\mathrm{exc}}\le4\operatorname{slack}_{\mathrm{co}},
  \qquad
  \operatorname{ht}(L)+5\operatorname{slack}_{\mathrm{co}}(L)\ge z+1.
  ```

- **Coarea-localized minimum-to-maximum ascent (CTF-R18a).** — *Proved on
  the positive integral CTF-R15--CTF-R15a branch.* From any chosen minimum
  to the first subsequent maximum, total odd-gap mass is at most the exact
  coarea slack. The proof charges each gap unit to either an unused
  mechanical one-edge or a lower-superlevel exit.

- **Zero-gap divisibility and slack amplification (CTF-R18b).** — *Proved
  under CTF-R18a using CTF-R3b, CTF-R15, CTF-R16's local constants, and
  imported CC-R11 for the row-uniform estimate.* A zero-gap run starting at
  height $h$ has length below $h+\Gamma_{\mathrm{run}}$, and

  ```math
  H<
  \left(\Gamma_{\mathrm{run}}+\frac{u}{z}\right)
  \left[
  \left(1+\frac zu\right)^{\sigma+1}-1
  \right],
  \qquad
  \Gamma_{\mathrm{run}}<15.3\log_2u+26.
  ```

- **Cycle-domain coarea-slack floor (CTF-R18c).** — *Proved conditional on
  the imported verified basin below $2^{71}$, IA-R9.0, and CC-R11, for a
  positive integral CTF-R15 profile arising from a hypothetical nontrivial
  positive cycle.* Every such profile has
  $\operatorname{slack}_{\mathrm{co}}(L)\ge40$. Along any hypothetical
  sequence with $u\to\infty$,

  ```math
  \operatorname{slack}_{\mathrm{co}}(L)
  \ge
  \frac{\log_2u-\log_2\log_2u}{\log_2(27/17)}-O(1).
  ```

- **Coarea-sparse descent-compressed closure (CTF-R19).** — *Proved on the
  positive integral coprime CTF-R15 branch; the contraction algebra imports
  the positive-$D$ specialization of NDC-R10.* The positive-gap defect rank
  and the complementary temporal interval of a slack-localized ascent are
  both below $35\operatorname{slack}_{\mathrm{co}}(L)/4$. The ascent source
  is a positive collision-free $\{2,3\}$-unit token set whose cardinality is
  at most the slack. Defect roots obey exact binomial-source recurrences and
  $D/3D$ classes modulo $4D$. This is necessary one-way compression, not a
  reconstruction theorem for arbitrary defect data.

- **One-defect cycle exclusion and exact two-defect boundary (CTF-R19a).** —
  *One-defect exclusion proved conditional on CC-R11 and IA-R9.0 in the
  hypothetical-cycle domain; two-defect formulas proved under CTF-R19.* No
  eligible cycle-facing circuit has one positive-gap defect. At defect rank
  two, both rooted full-lap sources have the displayed exact two-binomial
  formulas and CTF-R19 root cosets, but no rank-two exclusion is claimed.

- **Unbounded proper-quotient minimal atoms (CTF-R19b).** — *Proved for an
  explicit coprime positive-$D$ family modulo the proper factor $5$; no
  full-modulus or positive-response claim.* On
  $(n,u,z)=(32m+5,20m+3,12m+2)$, $m\ge1$, exactly $3m$ legal area-one
  profiles are inclusion-minimal projected-zero and projected-cap-primitive.
  Their semimodule generator ranks are $12m+1$ or $12m+2$, and their
  shortest defect sources are exact complement-predicted least residues.
  Thus prime-local minimality, cap-primitivity, and shortest-source pinning
  admit no uniform generator-rank bound.

- **Cap boundary flux and conditional rank-$41$ reduction (CTF-R19c).** —
  *Boundary identities and the conditional reduction proved on the
  full-obstruction-zero positive integral coprime branch with $D>1$ and
  nonzero empty class; the rank-$41$ cap-existence implication remains open.
  Its cycle-exclusion corollary additionally assumes SDP-R8 with its CC-R11
  and IA-R9.0 imports.* A cap character is exactly the
  total endpoint flux of the theorem-local potentials
  $\operatorname{Pot}^{\mathrm{cap}}_t$, and the cap responses form a
  strictly increasing rational walk whose integral states are precisely
  compatible deletions. Descent rank splits as
  $\delta=f_1+d_-$; flat one-edge defects are invisible to every cap
  boundary. If every full-zero profile with $\delta\ge41$ had a compatible
  proper cap, SDP-R18c would preserve the rank hypothesis under repeated
  height descent and CRF-F7/CTF-R13b would force the forbidden empty profile.

### 1.2e Negative-determinant cycle contrast

Source:
[`negative-determinant-cycles-results.md`](integer-admissibility/shared-research/negative-determinant-cycles/results/negative-determinant-cycles-results.md).

- **Oriented cyclic-character criterion (NDC-R1).** — *Proved for every
  nonzero row determinant.* If
  $\mathsf A_a^{\mathrm{br}}y=q$, then
  $Dy_t=\operatorname{Char}_{a,t}(q)$ at every temporal root. Consequently
  the inverse bridge operator maps every nonzero nonnegative source
  coordinatewise into the sign of $D$; for mixed sources, positivity is
  equivalent to the complete rerooted-character sign test.

- **Negative dense repayment, exact magnitude recovery, and odd-phase product
  (NDC-R2--NDC-R2a).** — *Proved for legal negative-$D$ bridges.* Integer
  admissibility is equivalent to an integral positive magnitude response
  $\mu=-({\mathsf A_a^{\mathrm{br}}})^{-1}v$ satisfying
  $\mathsf A_a^{\mathrm{br}}\mu=-v$ and
  $\nu_2(\mu_t)=H-L_t$. Dividing by the bridge gauge recovers the exact
  negative integer orbit. Its odd magnitudes satisfy
  $2^n/3^u=\prod_t(1-1/(3y_t))$ and the resulting exact floor ceiling.

- **Negative cap descent (NDC-R3).** — *Proved under negative integer
  admissibility.* A proper superlevel deletion preserves negative integral
  repayment exactly when its cap character vanishes modulo $|D|$. With
  $\chi=-({\mathsf A_a^{\mathrm{br}}})^{-1}s$, the descended magnitude is
  $(\mu+\chi)/2$, is strictly smaller, and has the exact lowered valuation
  profile.

- **Signed top peel and negative first-return circuit
  (NDC-R4--NDC-R4a).** — *Proved for positive-height, negative
  integer-admissible bridges.* The literal signed CTF peel retains its
  source localization but has negative states. After negating those states,
  every contracted top-to-top edge has a strictly negative source, the
  product identity equals $2^n/3^u<1$, adjacent pins reverse, and the
  extremal forward/backward window inequalities exchange orientation. The
  Euclidean magnitude peel has a distinct mixed-sign coordinate source but
  agrees at top-entrance endpoints. The coarea bounds remain unchanged.

- **Negative amplitude and digit calculus (NDC-R5).** — *Proved for negative
  integer-admissible bridges on coprime rows; top-entrance clauses require
  positive height.* The positive eigenfunctional bounds magnitude response
  with denominator $1-2^{n/u}/3$. Magnitude digits have carry alphabet
  $[-4,2]$ above the bridge height and retain the forced departure/return
  laws. In any digit box containing the response, the unsigned source $v$
  has universal debt $-\mathsf A_a^{\mathrm{br}}\mathbf1$, while the
  oriented source $-v$ has zero debt.

- **Exact $-5$ and $-17$ certificates (NDC-R6a--NDC-R6b).** — *Proved by
  displayed exact arithmetic.* In accelerated coordinates the $-5$ cycle
  has row $(3,2)$, determinant $-1$, and bridge height zero. The $-17$ cycle
  has row $(11,7)$, bridge
  $L=(0,0,1,1,1,1,2)$, full obstruction zero, and proper cap residues
  $95$ and $5$ modulo $139$, so it is primitive and cap-primitive; its
  first-return and digit data give exact countertests to sign-free positive
  cap and code claims.

- **Maximal proper-cap class shadows for the $-17$ specimen (NDC-R6c).** —
  *Proved.* Both nonzero proper cap classes generate the prime-order
  cokernel, and their sign-general debt-renormalization shadows have exact
  period $\operatorname{ord}_{139}(2)=138$. The two opposite top-peel
  half-classes have the same order and period. This is a class-shadow
  statement, not an exact vector-orbit period claim.

- **Cap-free signed odd-gap calculus, minimum sieve, and one-zero
  classification (NDC-R7--NDC-R7a).** — *Proved.* Positive magnitudes on
  either determinant sign satisfy one signed odd-gap equation, whose exact
  block sources give $|D|x=R$ on a full lap. The global minimum has zero
  outgoing gap and residue $m\equiv-\operatorname{sgn}(D)\pmod4$; distinct
  odd phases give a sign-uniform $\frac16\log_2u+O_m(1)$ resonance band.
  Any new negative cycle has $m\ge9$ and $z/u>1/2$. In the height-zero
  $z=1$ slice, integrality forces the $-5$ cycle.

- **Shifted standard-run localization (NDC-R8).** — *Proved.* Across an
  actual $(0,1)^k$ gap run, the signed shift
  $S=x+5\operatorname{sgn}(D)$ satisfies
  $(S_{\mathrm{in}},S_{\mathrm{out}})=(8^kh,9^kh)$. Its complementary
  shifted source is exactly $|D|h$, but this modulus condition is equivalent
  to ordinary full closure. For $-17$, the local complement data are
  $(256,243,491)$ and the shifted source is $4\cdot139$.

- **Negative exceptional-skeleton follow-up (NDC-R9).** — *Proved under
  negative integer admissibility and the positive-height CTF-R15
  hypotheses.* NDC-R7 supplies the no-$00$ slope condition, so the coarea
  charge and exceptional-rank bounds transfer. Positive-height rank zero is
  empty; the negative standard shift is $r-5$; and the oriented CTF-R16b
  complementary source-size gate transfers. The rank-one full-modulus pin
  remains only an aggregate closure condition unless the same block's legal
  source set is independently restricted.

- **Descent-compressed exact closure and tight negative boundary
  (NDC-R10--NDC-R10a).** — *Imported proved from Brox for the exact closure
  criterion; adjacent-source recurrence, quotient localization, and tight
  boundary proved locally.* The positive descent sources $\mathscr H_j$
  satisfy all-or-none divisibility by $|D|$ and an exact neighboring-root
  recurrence. On a cycle their odd quotients localize the minimum as
  $m+\operatorname{sgn}(D)=2^{d_*}q_*$. If
  $D<0$ and $\min_j\mathscr H_j=|D|$, a minimizing positive gap has height
  one or two and obeys the exact adjacent two-adic spacing alternatives in
  NDC-R10a.

- **Exact low-descent boundary (NDC-R10b).** — *Imported proved from Brox,
  Steiner, and Simons.* Under least period, the negative cases
  $\delta=0,1,2$ are exactly $-1,-5,-17$. Hence every new negative cycle
  has at least three positive-gap sites. The support count $\delta$ need not
  equal the number of local-minimum blocks.

- **Exact finite direct-obstruction census (NDC-R10c).** —
  *Computer-assisted proved through binary length $20$.* Among $16{,}100$
  primitive negative necklaces, the direct size gate excludes $13{,}769$;
  exact descent-source divisibility retains only $-1,-5,-17$ from the
  $2{,}331$ size survivors. The $-5$ and $-17$ hits lie on
  $\min_j\mathscr H_j=|D|$; $-1$ is the separate $\delta=0$ control. No
  claim is made above length $20$.

### 1.2f Signed descent polygon

Source:
[`signed-descent-polygon-results.md`](integer-admissibility/descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md).

- **Signed top-peel background identity (SDP-R1).** — *Proved for every
  signed integer-admissible legal bridge.* The geometry-localized top peel
  and the positive valuation-peel representative coincide for $D>0$. For
  $D<0$ they differ by one complete dyadic source, have the same cokernel
  class, and lie in opposite Green-cone orientations. This isolates the
  positive-specific class--cone alignment without weakening NDC cap descent.

- **Signed descent-return conjugacy (SDP-R2).** — *Proved for primitive
  signed odd cycles with at least one positive gap.* The map
  $\Psi_s(r)=\operatorname{odd}(3^{\nu_2(r+s)}
  \operatorname{odd}(r+s)-s)$ is in bijection, modulo rotation, with signed
  cycles compressed at descents. Its orbit period is the positive-gap count,
  and its local exponents recover $u$, $z$, and $n$ exactly.

- **Exact descent--Knight--character equivalence (SDP-R3).** — *Proved on
  coprime signed rows with $|D|>1$ and at least one positive gap.* The Laurent
  descent boundary satisfies
  $\operatorname{Bd}_{\mathrm{desc}}(L;Y)
  =(Y^z-1)\mathcal P_L(Y)$. Every Brox source, the bridge character, and the
  canonical Knight boundary evaluation is an explicit unit multiple of its
  Knight-unit value. These are coordinate presentations of one obstruction,
  not independent moduli.

- **Primitive negative height-zero classification (SDP-R4).** — *Proved.*
  A noncoprime height-zero gap word is a proper power; a coprime one has
  nonvanishing lifted-height character unless $|D|=1$; the remaining
  exponential equation yields exactly the $-5$ cycle. Every new primitive
  negative cycle therefore has positive bridge height.

- **Dual discrete-log lift budgets (SDP-R5).** — *Proved for every periodic
  signed descent orbit.* Binary and ternary local pins determine exponent
  classes modulo $2^{h_i-2}$ and $2\cdot3^{p_i-1}$, and the nonleast lifts
  consume the exact global budgets $\sum p_i=u$ and $\sum h_i=z$. Nonleast
  lifts are exponentially sparse at large local exponents.

- **Determinant-ballot root and proper descent CRT (SDP-R6).** — *Proved for
  every nonboundary periodic signed descent orbit.* After determinant-aligned
  orientation, the shifted-state circuit has positive sources and determinant
  $|D|$. Its global minimum is the unique exponent-necklace ballot root. A
  two-sided descent window of explicit logarithmic radius either exhausts
  the orbit or uniquely reconstructs that minimum by a modulus at least
  $12^r$.

- **Sparse descent polynomial and common-norm gates (SDP-R7).** — *Proved as
  necessary conditions on coprime signed rows with $|D|>1$.* The positive
  $\delta$-term polynomial
  $\operatorname{Poly}_{\mathrm{desc}}(L;X)$ is a unit multiple of the
  descent boundary at the Knight unit. Integer closure forces divisibility
  by $|D|$ of its resultants against both $X^u-2$ and $X^n-3$. No
  prime-local exclusion is inferred.

- **Cap-free positive descent floor (SDP-R8).** — *Proved for hypothetical
  coprime nontrivial positive cycles, conditional on CC-R11 and IA-R9.0.*
  Brox's quantitative source bound and the explicit determinant lower bound
  are incompatible for at most $40$ positive-gap sites, so every such cycle
  has at least $41$.

- **Adjacent tight-ray exponent collapse (SDP-R9).** — *Proved for both
  signed descent maps.* Positive tight starts at exponents $(2k-1,2k)$ merge
  after one offset descent-return step, while negative tight starts at
  $(2k,2k+1)$ merge after two steps. This is an orbit-merger identity; on
  the positive branch ordinary descent from $2k$ leaves an adjacent-target
  periodicity loophole.

- **Tight-ray landing parity and height (SDP-R9a).** — *Proved for both
  signed descent maps.* Reduction of one landing transition modulo three forces every
  positive tight-ray target exponent to be odd and every negative target
  exponent to be even; the landing height is odd on both signs.

- **Exact tight-ray descent through exponent 128 (SDP-R10).** —
  *Computer-assisted proved for both signs and $1\le p\le128$.* Every one of
  the $256$ exact tight-ray starts reaches another tight ray or the negative
  boundary. Outside $+1,-5,-17$, every ray return has strictly smaller
  exponent. No trajectory reaches the declared step or bit limit; nothing is
  claimed for $p>128$.

- **Exact open ray-segment balance and Syracuse embedding
  (SDP-R11--SDP-R11a).** — *Proved for every finite nonboundary segment.*
  Composition retains the open-endpoint factor and gives
  $2^{H+P-p+q}-3^P=sS$ with $S>0$, together with an exact logarithmic formula
  for $q-p$. Every non-descending negative return lies in the low-height
  corridor $H<P\log_2(3/2)$. The descent map is an induced accelerated
  signed Syracuse map; uniform positive ray descent would settle every
  Mersenne start.

- **Immediate tight-ray rigidity and two-transition normal form
  (SDP-R12--SDP-R12a).** — *Proved for both signs.* The only immediate
  positive contacts are $(p,q)=(1,1),(2,1)$, and the only immediate negative
  contact is $(2,2)$. Positive paired descent therefore requires the stronger
  target $q\le2k-3$. Negative two-transition contacts satisfy an exact
  exponential Diophantine equation; NDC-R10b classifies its equal-exponent
  solutions as the known low-rank atoms.

- **Negative rank-three arithmetic funnel (SDP-R13).** — *Proved for
  primitive negative rank-three circuits; positive rank three is excluded
  under SDP-R8's hypotheses.* The minimum odd quotient obeys a
  one-dimensional CRT, at most one quotient can equal one, and the unique
  tight branch has an exact three-transition equation with every new exponent
  at least $130$. Brox plus the all-sign CC-R10 determinant bound gives
  effective symbolic ceilings for both the tight and strict-quotient
  branches. A prime-allocation law separates common Mersenne content,
  binary residue types, and genuine three-unit primes; its two-unit
  cancellation conclusion is only modulo the underlying prime and does not
  yet produce a legal cap deletion.

- **Exact coprime negative rank-three exclusion through length 100
  (SDP-R14).** — *Computer-assisted proved on the stated finite domain.*
  Exact compressed enumeration covers $60{,}134{,}575$ canonical candidates
  on $977$ coprime negative rows. The strict size gate excludes
  $60{,}134{,}414$; all $161$ survivors lie at $n\le19$, and exact Brox
  divisibility retains none. Nothing is claimed beyond binary length $100$
  or outside the coprime rank-three domain.

- **Explicit negative rank-three continued-fraction collapse
  (SDP-R15).** — *Computer-assisted proved for primitive negative rank-three
  circuits, without a coprimality hypothesis in the analytic inequalities.*
  Rhin's absolute
  two-logarithm estimate and Brox's three-descent source bound first give
  $u\le799$. For $u\ge64$, Legendre's theorem forces the reduced row onto
  one of four lower continued-fraction families, and exact gap comparisons
  exclude all four. Hence every such circuit has $u\le63$ and $n\le100$.

- **Complete coprime signed rank-three exclusion (SDP-R16).** —
  *Computer-assisted proved on the negative branch after the exact SDP-R15
  reduction; the positive branch retains SDP-R8's imported hypotheses.*
  SDP-R15 reduces the full negative problem to SDP-R14's exhaustive finite
  certificate, while SDP-R8 forces at least $41$ positive descents. Thus no
  coprime signed rank-three circuit exists under SDP-R8's positive-branch
  hypotheses. In particular, the unique-tight negative three-transition
  equation SDP-R13.5 has no new periodic solution.

- **Maximal proper-block CRT and determinant-content reduction
  (SDP-R17--SDP-R17a).** — *Proved for rooted negative rank-three quotient
  circuits.* Two-transition composition pins the minimum quotient to one
  odd class modulo $\mathcal N_{\mathrm{CRT}}^\Psi$ and leaves one exact
  lift equation. On the branch
  $\operatorname{coef}_{\mathrm R}^\Psi>0$ the lift is forced to zero, with
  tied minima retained. After removing the common determinant/Mersenne
  content, the three coefficients are pairwise coprime relative to the
  reduced determinant; binary cancellation is asserted only modulo the
  underlying prime.

- **Flat semimodule core and gap-poset dictionary (SDP-R18).** — *Proved
  for coprime fixed-clock legal bridges with $0<z<u$; obstruction evaluation
  assumes $\lvert D\rvert>1$.* Legal bridges are exactly normalized
  $\langle u,z\rangle$-semimodules, in reverse inclusion order, and the
  CTF-R13 cell poset is exactly the numerical-semigroup gap poset. The SDP
  boundary factors as
  $(Y-1)[u]_Y[z]_Y\operatorname{Core}_{\mathrm{desc}}(L;Y)$, where the core
  is flat with coefficients in $\{-1,0,1\}$, its two cyclotomic multiples
  are $0/1$ residue transversals, and its support size is one plus unweighted
  coarea. Its Knight-unit evaluation remains the same single closure
  obstruction.

- **Descent rank as generator number and exact rank distribution
  (SDP-R18a).** — *Proved on the SDP-R18 coprime domain.* Descent rank is
  the minimal generator number of the associated rank-one semimodule. The
  exact rational-Narayana count is
  $N_\delta=\delta^{-1}
  \binom{u-1}{\delta-1}\binom{z-1}{\delta-1}$, with mean
  $uz/(n-1)$ and the stated exact variance. At the Collatz slope the typical
  rank is $0.2328573996\ldots n$ with order-$\sqrt n$ fluctuations, so
  bounded-rank families are asymptotically atypical.

- **Cyclic toric presentation and exact Collatz gauge (SDP-R18b).** —
  *Proved for coprime descent data; the modular character assumes
  $\lvert D\rvert>1$.*
  The associated descent-exponent fractional ideal has a cyclic
  $\delta$-generator presentation with determinant $X^z-Z^u$ and weighted
  Hilbert numerator equal, up to sign and monomial normalization, to the
  SDP descent boundary. Specialization at $(2,3/2)$ followed by the exact
  dyadic column gauge gives the NDC-R10 transfer matrix with determinant
  $D$ and cyclic cokernel of order $\lvert D\rvert$. Modulo
  $\lvert D\rvert$, its null-source pairing vanishes exactly when the SDP
  core evaluation does. Syzygy preserves $\delta$ and is not a descent; for
  noncoprime rows, relating the retained difference-of-powers factors to IA
  sheet data remains open.

- **Cap filling and generator-excess monotonicity (SDP-R18c).** — *Proved
  for endpoint-displayed legal profiles on binary clocks; the semimodule
  interpretation is coprime.* A cap deletion changes
  $g_t$ by $-e_t+e_{t+1}$ and increases semimodule generator number by
  exactly the number of thick superlevel exits with $g_t\ge2$. Hence cap
  filling never lowers $\delta=\mu_{\Gamma_{u,z}}(\Delta_L)$, while
  $\kappa=z-\delta$ counts the thick-exit events consumed by the full cap
  filtration. The exact boundary identity
  $\delta=z-\operatorname{rise}(L)+d_0(L)$ identifies high rank with unused
  one-edges plus strict zero-edge drops. Cap descent is therefore not a
  generator-rank induction.

- **Removable-filter antichains and exact generator count (SDP-R18d).** —
  *Proved for intervals in the coprime SDP-R18 legal-profile lattice; the
  neutrality test assumes $\lvert D\rvert>1$.* Every removable upper filter
  has a unique minimal antichain, and its generator count is computable from
  the parent and child profiles in $O(u)$ time. Canonical caps can have
  several filter generators, so caps and principal filters are overlapping,
  not nested, families. The difference polynomial
  $(Y-1)G_F(Y)$ shows that a removal preserves the normalized, equivalently
  fixed-common-height, obstruction class exactly when
  $G_F(\gamma^{-1})=0$ modulo $\lvert D\rvert$. Native-height
  representatives may differ by a power-of-two unit, while the zero-class
  corollary is unchanged. Finding a neutral child can still be exponential;
  high semimodule rank counts the opposite side of the boundary.

- **Principal-cone path valuation (SDP-R18e).** — *Proved for every
  nonempty upper filter in a coprime SDP-R18 gap ideal; the modular form
  assumes $\lvert D\rvert>1$.* Frobenius coordinates make the two-generator
  gap poset a reverse Ferrers product with explicit finite joins. Every
  intersection of principal cones inside a legal ideal is empty or
  principal. Ordering a filter's $k$ minimal generators collapses its full
  inclusion--exclusion polynomial to its $k$ vertex cones minus its at most
  $k-1$ adjacent-join cones. Neutrality is therefore a zero sum of at most
  $2k-1$ ordered principal tokens; the result linearizes a chosen filter but
  does not supply one from high semimodule rank.

- **Positive Frobenius lift and no-wrap/seam gates (SDP-R18f).** — *Proved
  for every nonempty upper filter in a coprime SDP-R18 gap ideal with
  $u,z\ge2$ and $D>1$; the endpoint state-difference interpretation assumes
  positive integral repayments.* The positive cell weight
  $\operatorname{wt}_{+}(\Phi(a,b))=2^{u+a-b}3^b$ converts full-$D$
  neutrality exactly into divisibility of a positive integer filter mass by
  $D$. It gives primitive and ideal-wide no-wrap certificates, an exact
  principal-rectangle path envelope, and a positive integral normalized
  root jump. A neutral $k$-generator filter must begin near the canonical
  root, reach the terminal seam, and contain a heavy generator. These are
  exact nonexistence and localization tests for a proposed filter; exterior
  semimodule rank alone still does not force one. An explicit coprime
  height-one family has ideal area three, rank $u-2$, and an ideal-wide
  no-wrap certificate for every $u\ge8$; from $u\ge43$ onward it directly
  falsifies geometry-only rank-$41$ exposure. The family is not claimed
  full obstruction zero, isolating that arithmetic hypothesis as essential.
  For a full-zero no-wrap ideal, the whole-ideal congruence sharpens to an
  exact least-residue identity after removal of every global minimal gap;
  this is the precise arithmetic fracture left by the no-wrap branch.

- **Positive loss ladder and comparable-rung descent (SDP-R18g).** —
  *Proved for coprime SDP-R18 rows with $u\ge2$, $2\le z<u$, and $D>1$;
  rung and endpoint statements concern nonzero full-obstruction-zero
  profiles.* The
  ideal mass is exactly six times canonical rooted mechanical loss. Every
  full-zero quotient is $3$ modulo $4$, every legal cell weight is divisible
  by $24$, and every nonempty neutral filter has mass $24jD$ and normalized
  root jump $4j$. Hence full-zero profiles lie on the unique ladder

  ```math
  W_{+}(I(L))
  =
  W_{\mathrm{ground}}(n,u)
  +24D\operatorname{lev}_{4D}(L).
  ```

  Fixed-numerator decoding gives at most one rooted legal profile per rung.
  A proper neutral child exists exactly when its parent ideal contains a
  decoded lower-rung ideal.

- **No-wrap rung restriction, ground separation, and polynomial row window
  (SDP-R18h).** — *Proved on the SDP-R18g domain; the cycle-scale clause
  additionally imports the verified basin, and the row-window clause imports
  IA-R7.1 and CC-R11.* Under the strengthened $24D$ no-wrap condition, a
  profile with at least two bottom gaps lies only on rung zero or one; every
  no-wrap rung of level at least two has exactly one bottom gap. Ground-rung
  occupancy requires
  $\varepsilon_{n,u}>\log_2(49/48)$, which gives the stated
  $u>1.46\times10^{20}$ cycle-scale consequence under
  $X_{\mathrm{known}}=2^{71}$. Every fixed row has the rigorous candidate
  bound

  ```math
  \left|\operatorname{Rung}_D(n,u)\right|
  <
  1+\frac{250}{3}un^{13.3}
  <
  1+\frac{250}{3}n^{14.3}.
  ```

- **Nonterminal consecutive-core resultant gate and certified three-cell
  exclusion (SDP-R18i).** — *The general gate is proved algebraically on a
  coprime SDP-R18 row for $m\ge1$ and $m+\ell\le u-1$; the SDP-R18f.19
  specialization is computer-assisted proved on its finite front after an
  analytic tail reduction.* If a height-one Knight support is one
  nonterminal consecutive interval, full closure forces $D$ to divide the
  nonzero complementary
  resultant of

  ```math
  2+X^m-X^{m+\ell}
  \quad\text{and}\quad
  X^{u-m}-X^\ell+1,
  ```

  with the stated bound
  $|\operatorname{Res}|\le3^{\ell/2}(\sqrt6)^u$. This is a necessary gate on
  the nonterminal domain; it does not claim a completed all-orientation
  finite front or treat terminal $m=0$, $\ell>1$. For the SDP-R18f.19 family,
  $m=1$ and $\ell=3$; the analytic bound
  excludes $u\ge495$, while the exact scan of $u=8,\ldots,494$ checks $487$
  profiles and finds zero full-$D$ hits. The certificate is recorded in
  [`low_area_full_d_u488_family494_20260802_summary.md`](../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md)
  and
  [`probe_sdp_low_area_full_d.py`](../../tools/probe_sdp_low_area_full_d.py).

- **Primitive ground residue, first-phase pin, and atomic reformulation
  (SDP-R18j).** — *Proved on coprime SDP-R18g rows with a nonempty arithmetic
  candidate class; the equivalence is inside the cycle-facing positive
  full-zero class.* The normalized ground mass

  ```math
  G_0=\frac{W_{\mathrm{ground}}}{24}
  ```

  is a unit modulo $D$ with $1\le G_0\le D-1$, and every decoded rung has
  normalized mass $G_0+jD$. If the ground rung decodes, its first positive
  phase is uniquely pinned by

  ```math
  \left\lfloor\frac{p_0n}{u}\right\rfloor=\nu_2(G_0)+3.
  ```

  Higher-rung comparability is equivalent to every inclusion-minimal
  full-zero ideal having normalized mass below $D$. A decoded ground ideal
  is necessarily such an atom.

- **Comparable-rung carry corridor and skip barrier (SDP-R18k).** — *Proved
  for every comparable decoded-rung pair on the coprime SDP-R18g domain; the
  seam-window corollary uses SDP-R18h.* If rungs $i<j$ are comparable, put
  $d=j-i$ and let $p,q$ be the first and last differing temporal phases.
  Then

  ```math
  \nu_2(d)=p+U_p-L_{j,p}-2,
  \qquad
  \nu_3(d)\ge u-q-1,
  ```

  giving exact front/terminal contact constraints, a divisibility corridor,
  and the skip barrier

  ```math
  \operatorname{odd}(d)(\Lambda_{n,u}-1)
  \ge3^{-\nu_2(d)-3}.
  ```

  Every comparable filter joins logarithmic front and terminal windows.
  The parent's first dyadic order also gives an exact carry-lock certificate
  for higher rungs that cannot descend and therefore require direct
  exclusion. On row $(8,5,3)$, the exact full gap ideal has mass $1+2D$ and
  is exposed beyond $D$, but its proper upper-filter masses skip both $D$
  and $2D$. It is not full zero because its remainder is not the row-specific
  $G_0$; it proves that generic positivity, ordering, and exposure cannot
  replace a full-zero carry-completion theorem.

- **Cycle support floor and no-wrap higher-rung exclusion (SDP-R18l).** —
  *Proved for cycle-facing coprime legal bridges, importing IA-R8.0c and the
  IA-R9.0 Hercher--Bařina bound; the ground period clause additionally uses
  the verified-basin cycle-product bound, and the asymptotic bottom-gap clause
  uses IA-R3.36.* Every hypothetical nontrivial
  positive-cycle profile has at least $1867$ occupied temporal phases. A
  ground-rung cycle consequently requires

  ```math
  \Lambda_{n,u}>\frac{1915}{48},
  ```

  and $\Lambda_{n,u}-1=\Omega(\sqrt u)$ along any hypothetical ground-rung
  sequence. Exact bottom-cell geometry classifies a one-bottom profile as a
  singleton or an adjacent height-one two-cell profile and, more generally,
  gives at least $934$ bottom gaps on every cycle-facing profile. Hence no
  cycle-facing no-wrap decoded rung exists at level $j\ge2$; a surviving
  no-wrap rung one would have $G_0/D<1/933$, every bottom weight strictly
  between $G_0$ and $D$, and asymptotically $G_0/D=O(u^{-1/2})$ along any
  such sequence.

### 1.2g Signed descent noncoprime

Source:
[`signed-descent-noncoprime-results.md`](integer-admissibility/shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md).

- **Torsion-sheet semimodule and legal-profile bijection
  (SDN-R1--SDN-R1a).** — *Proved for every normalized noncoprime legal
  profile with $0<z<u$.* In
  $G_d^{\mathrm{sh}}=(\mathbb Z/d\mathbb Z)\times\mathbb Z$, the degrees
  $\boldsymbol p=(-k,u_0)$ and $\boldsymbol q=(c,z_0)$ generate a sheet
  semigroup whose intermediate semimodules are in order-reversing bijection
  with legal profiles. The complete CTF cell poset is its finite sheet-gap
  poset. Sheet-Frobenius coordinates retain reverse-product order and expose
  a distinguished antichain of $d-1$ pure-sheet resonant gaps.

- **All-row generator rank and principal sheet-path valuation (SDN-R2).**
  — *Proved on the SDN-R1 domain.* The sheet Apéry anchor after phase $t$ is
  minimal exactly when $g_t>0$, so descent rank is the minimal generator
  number of the sheet semimodule at every gcd. Every removable sheet-gap
  filter has a unique minimal antichain, and its valuation under any additive
  weighting collapses to its ordered principal cones minus adjacent joins,
  using at most $2r-1$ tokens for filter rank $r$.

- **Flat sheet-gap valuation and exact full-modulus neutrality (SDN-R3).**
  — *Proved combinatorially on every SDN-R1 row and modularly for $D>0$.*
  Fixed-height cell charges are one common unit times inverse sheet
  monomials. Hence a parent and child have the same homogenized obstruction
  exactly when the removed filter's principal sheet-token path evaluates to
  zero under the IA-R1 character modulo the full determinant $D$. This is a
  faithful all-row replacement for the coprime scalar gap polynomial.

- **Full-sheet positive lift and loss ladder (SDN-R3a).** — *Proved on every
  positive SDN-R1 row.* The full character evaluates the two positive sheet
  generators as $2$ and $3/2$. The resulting positive sheet weight satisfies

  ```math
  \chi_D(\mathcal G_F^{\mathrm{sh}})\equiv0\pmod D
  \iff
  D\mid W_{+}^{\mathrm{sh}}(F),
  ```

  without passing through the reduced scalar core. Sheet ideal mass is six
  times rooted mechanical loss, every neutral sheet filter has mass $24jD$,
  and the quotient ladder, rung uniqueness, and lower-rung comparability
  model extend to every positive gcd branch.

- **Pure-seam full-cofactor exclusion (SDN-R3b).** — *Proved for every
  nonempty subset of the distinguished sheet-seam antichain on every
  positive SDN-R1 row.* The
  seam weight is
  $\operatorname{wt}_{\mathrm{seam}}(\ell)
  =\mathsf U^\ell\mathsf V^{d-\ell}$. A seam subset is $\mathsf V$ times a
  proper positive subsum of $D_{\mathrm{cof}}$, and
  $\gcd(\mathsf V,D_{\mathrm{cof}})=1$; hence it is never full-$D$ neutral.
  The older necessary gate $D_{\mathrm{red}}\mid|E|$ remains true but is no
  longer needed for pure-seam exclusion. Mixed seam--interior cancellation
  is not classified.

- **Internal-seam rung budget (SDN-R3c).** — *Proved for every nonzero
  full-zero profile on a positive SDN-R1 row.* If
  $\mathcal S_{\mathrm{sh}}(L)=\{\ell:L_{\ell u_0}>0\}$ and the profile lies
  on rung $j$, then

  ```math
  \sum_{\ell\in\mathcal S_{\mathrm{sh}}(L)}
  \mathsf U^\ell\mathsf V^{d-\ell}
  \le24(j+1)D.
  ```

  In particular
  $|\mathcal S_{\mathrm{sh}}(L)|\mathsf U\mathsf V^{d-1}
  \le24(j+1)D$, and a ground profile with a nonzero seam requires
  $\varepsilon_{n,u}>\log_2(25/24)$.

- **Integral sheeted descent boundary (SDN-R4).** — *Proved formally on
  every SDN-R1 row, with the full-cokernel interpretation proved for $D>0$.*
  The integral dense temporal terms obey
  $2^{g_t}\varphi_t=S^cY^{z_0}\varphi_{t+1}$. Their sparse positive-gap
  boundary is
  $(S^cY^{z_0}-1)\mathcal V_L$, and
  $2(S^cY^{z_0}-1)=h+1$ proves that it vanishes in exactly the same full-$D$
  cokernel class as the dense lifted-height representative.

- **Rank-$d$ flat core and exact reduced gate (SDN-R5).** — *Proved
  formally for every SDN-R1 profile, with the reduced modular implication
  proved for $D>0$.* Scalar augmentation factors through a Laurent core of
  mass $d$ and coefficients in $[-d,d]$. It is a sum of $d$ flat complete-
  residue cores, equivalently of the translated cores of the $d$ sorted
  legal layers on the primitive clock. Full obstruction zero forces this
  core to vanish modulo $D_0$, but the condition is not sufficient and does
  not force any individual layer to vanish.

- **Sorted-layer rank and exact braid defect (SDN-R5a).** — *Proved on the
  SDN-R5 sorted-layer domain.* Convex uncrossing shows that sorting the legal
  sheet matching cannot reduce total positive-gap support. Hence
  $\sum_q\delta_q-\delta(L)
  =\kappa(L)-\sum_q\kappa_q\ge0$, some legal layer on the coprime reduced
  row has rank at least $\lceil\delta(L)/d\rceil$, and every layer has the
  near-maximal-rank floor $\delta_q\ge z_0-\kappa(L)$. No individual layer
  obstruction zero follows.

- **Sheet-graded toric presentation and cofactor identification (SDN-R6).**
  — *Proved on the SDN-R1 domain; the Collatz cokernel clause uses the
  positive-$D$ IA-R1 import.* The sheet semigroup algebra is
  $K[X,Z]/(X^z-Z^u)$ with its torsion grading. The minimal cyclic
  presentation of a descent semimodule has determinant $X^z-Z^u$ and gauges
  to the integral cyclic matrix with Smith form
  $\operatorname{diag}(1,\ldots,1,D)$. Its root-of-unity factors are exactly
  the reduced determinant and RT geometric cofactor at the Collatz gauge;
  they are not automatically independent integral CRT components.

- **Sheet-period and proper-power reduction (SDN-R7).** — *Proved.*
  Translation by the pure-sheet torsion element is temporal shift by $u_0$.
  Sheet-semimodule invariance under a proper subgroup is therefore exactly a
  proper sheet period. The parity word is a proper power, its numerator and
  denominator share the same geometric cofactor, and its rational periodic
  point and integer-admissibility reduce exactly to the shorter superword.

- **Reduced-ray floor invariance and no-new-decoding gate (SDN-R7a).** —
  *Proved for every positive noncoprime row; the finite reduced-front
  exclusion additionally imports IA-R7.3 and the verified basin.* The
  mechanical numerator and determinant both scale by $D_{\mathrm{cof}}$, so
  the mechanical floor and candidate quotient ladder are invariant along a
  fixed reduced ray. If a reduced target numerator decodes, its full
  cofactor multiple decodes uniquely to the repeated reduced word. Thus a
  least-period noncoprime candidate can only be a genuinely new decoding.
  Conditional on the imported basin, every multiple of a reduced row with
  $n_0\le114{,}208{,}327{,}603$ is excluded.

- **Concatenated-block low-rung oscillation gate (SDN-R7b).** — *Proved only
  on the endpoint-zero concatenated reduced-block domain of CRF-R48 and
  IA-R3.21.* A nonconstant full-zero profile on rung $j$ satisfies

  ```math
  (j+1)\left(2^{\varepsilon_{n,u}}-1\right)
  \ge
  2^{\varepsilon_{n_0,u_0}}+1.
  ```

  Hence rungs zero, one, and two require respectively
  $\varepsilon_{n,u}>\log_2 3$, $>1$, and
  $>\log_2(5/3)$. Identical blocks reduce by SDN-R7. This particular formula
  remains endpoint-zero; SDN-R7c supplies a different cleared-loss theorem
  for arbitrary seams.

- **Cleared-sheet oscillation and uniform noncoprime rung floor (SDN-R7c).**
  — *Proved on every positive SDN-R1 row; the cycle-scale corollary alone
  imports the verified basin.* Clearing by the maximum seam height produces
  a nonnegative integral sheet-loss vector. It is constant exactly for a
  one-sheet repeated profile; otherwise cofactor divisibility and RT-R9
  force oscillation at least $\mathsf U+\mathsf V$. Maximal-seam predecessor
  geometry then gives

  ```math
  \Delta_{\mathrm{mech}}^{\mathrm{root}}(L;n,u)
  >\frac{55}{96}3^u,
  \qquad
  (j+1)(2^{\varepsilon_{n,u}}-1)>\frac{55}{384}
  ```

  for every least-period full-zero rung-$j$ profile. Thus the ground rung
  requires $\varepsilon_{n,u}>\log_2(439/384)$ and, with the verified-basin
  cycle product, more than $9.48\times10^{20}$ odd steps. For $d=2$, the
  loss and rung constants sharpen to $3/4$ and $3/16$, so the ground
  threshold is $\log_2(19/16)$. This is a loss floor, not lower-rung
  existence.

- **Seam-height prefix-carry identity (SDN-R7d).** — *Proved for every
  positive integer-admissible full-zero SDN profile.* At internal seam $s$,
  with height $h_s$, actual prefix numerator $\rho_{<s}$, rooted point $x$,
  and seam orbit state $X_s$,

  ```math
  \rho_{<s}-(\mathsf U^s-\mathsf V^s)x
  =2^{sn_0-h_s}(X_s-2^{h_s}x).
  ```

  Hence a positive seam has exact discrepancy valuation $sn_0-h_s$; a zero
  seam either returns with proper period or carries beyond the formal
  reduced-block boundary. The identity diagnoses new-level carries but does
  not exclude them.

- **Exact rung cofactor content and ground first-sheet lock (SDN-R7e).** —
  *Proved on positive noncoprime rows whose candidate class is nonempty; the
  strict ground lock assumes least period.* The reduced ground mass is a
  primitive residue with $0<G_0^{\mathrm{red}}<D_{\mathrm{red}}$, while

  ```math
  S_{+}^{\mathrm{sh}}(I_j)
  =D_{\mathrm{cof}}
  \left(G_0^{\mathrm{red}}+jD_{\mathrm{red}}\right),
  \qquad
  \gcd(S_{+}^{\mathrm{sh}}(I_j),D)=D_{\mathrm{cof}}.
  ```

  Candidate nonemptiness forces
  $z_0/u_0<\log_2(10/3)-1<3/4$. Every rung's first occupied phase is the
  unique Beatty phase pinned by
  $\nu_2(G_j^{\mathrm{red}})+3$. A least-period ground survivor satisfies
  $p_0<u_0$ and
  $\nu_2(G_0^{\mathrm{red}})\le n_0-5$, so only an interior-first new
  decoding remains.

- **Sheet atoms and comparable-rung carry corridor (SDN-R7f).** — *Proved
  for positive noncoprime sheet rungs; only the final polynomial contact
  window imports CC-R11.* Higher-rung comparability is equivalent to every
  sheet zero atom having normalized mass below $D$. For a comparable drop
  $r=j-i$ whose first and last differing phases are $p,q$,

  ```math
  \nu_2(r)=e_p(L)-2,
  \qquad
  \nu_3(r)\ge u-q-1,
  \qquad
  2^{e_p(L)-2}3^{u-q-1}\mid r.
  ```

  The first contact gives
  $\operatorname{odd}(r)D\ge3^{u-p-1}$ and adjacent comparability requires
  $D/3^u\ge1/27$. Every lower child also inherits the parent's two-sided
  divisor
  $2^{\nu_2(G_j^{\mathrm{red}})}3^{u-q_j-1}$; if $j$ is smaller, the rung
  is carry-locked. Adjacent descent forces parent support at phases $2$ and
  $u-1$, and all comparable contacts lie in the logarithmic end windows of
  SDN-R7f.13.

- **Bottom-gap cofactor gate and no-wrap higher-rung closure (SDN-R7g).** —
  *Proved for every positive noncoprime decoded sheet ideal.* A profile with
  one global bottom gap is a height-one singleton or adjacent pair, whose
  normalized mass is respectively a $2,3$ monomial or five times one.
  Since $D_{\mathrm{cof}}\ge7$ is coprime to six and divides every decoded
  mass, both are impossible. Hence every decoded sheet ideal has at least
  two bottom gaps. Equality is rigid: connected two-bottom support is
  excluded by the complete coefficient set
  $\{1,7,13,23,29,35,85,97\}$ and the cofactor alternatives $59$ or at
  least $209$. Thus a two-bottom survivor is exactly two disconnected
  height-one singleton/domino components and obeys the two-token cofactor
  congruence SDN-R7g.3b. Under

  ```math
  S_{+}^{\mathrm{sh}}(I_j)-\kappa_{\min}^{\mathrm{sh}}(I_j)<D,
  ```

  the positive bottom-weight inequality forces $j\in\{0,1\}$, excluding
  every no-wrap rung $j\ge2$. The remaining no-wrap rung one obeys the exact
  reduced ground-residue and bottom-weight corridor SDN-R7g.6--SDN-R7g.7.

- **Two-sheet ground three-bottom floor (SDN-R7h).** — *Proved for decoded
  two-sheet profiles with two bottom gaps and first occupied phase in the
  first reduced sheet; the ground corollary additionally assumes least
  period.* The two components must be disconnected height-one
  singleton/domino components. The exact two-token cofactor congruence
  excludes every relative placement except equal component types at the
  same reduced phase, which has proper sheet period. Consequently every
  least-period two-sheet ground decoding has at least three bottom gaps.

- **Two-bottom last-sheet localization (SDN-R7i).** — *Proved for every
  decoded noncoprime profile with two bottom gaps and first occupied phase
  in the first reduced sheet; the separation corollary additionally assumes
  least-period ground decoding and $d\ge3$.* If $q$ begins the second
  component, then

  ```math
  q=(d-1)u_0+r,
  \qquad
  1\le r<u_0.
  ```

  Thus all internal seam heights vanish. In the least-period ground case
  with $d\ge3$, the reduced blocks are nonconstant and SDN-R7b gives
  $\varepsilon_{n,u}>\log_2 3$.

- **All-row positive descent floor (SDN-R8).** — *Proved for every
  hypothetical nontrivial positive integer cycle represented at its least parity
  period, conditional on NDC-R10.8/Brox, CC-R11, and IA-R9.0.* Every such
  cycle has $\delta\ge41$, with no coprimality hypothesis. Least parity
  period makes the odd-gap word primitive, and the three imported inequalities
  used by SDP-R8 are row-uniform; the same checked numerical contradiction
  therefore applies on every gcd branch.

### 1.2h Order-Apéry carry

Source:
[`order-apery-carry-results.md`](integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md).

- **Common positive weighted-Ferrers model (OAC-R1).** — *Proved from
  SDP-R18e--SDP-R18g and SDN-R1a/SDN-R3a on every positive loss-ladder row
  with $0<z<u$ and $D>1$.* The full-row cell set is the reverse-product
  triangle

  ```math
  \{(a,b):a,b>0,\ a<z,\ b<u,\ au+bz\le uz\}.
  ```

  The inequality is strict in the coprime case; in the noncoprime case its
  equality points are exactly the sheet-seam antichain. Every cell has
  normalized integral weight
  $\kappa(a,b)=2^{u+a-b-3}3^{b-1}$, and a removable upper filter is
  full-$D$ neutral exactly when its normalized mass is divisible by $D$.
  The common scalar mass decides neutrality but does not erase sheet period,
  symmetry, or decoding data.

- **Full-row loss ladder and order-Apéry atoms (OAC-R2).** — *Proved from
  the SDP/SDN loss ladders on every decoded positive rung.* With the typed
  ground mass $0<G<D$, every decoded ideal has

  ```math
  S_{+}(I_j)=G+jD.
  ```

  A proper child is full zero exactly when the removed upper filter has mass
  $rD$, $1\le r\le j$. An order-Apéry atom is therefore exactly an
  inclusion-minimal nonzero full-zero ideal, equivalently a zero atom in the
  coprime source or sheet zero atom in the noncoprime source. Such an atom
  has mass below $D$ exactly on rung zero. This notion implies but is not
  equivalent to cap-primitivity.

- **Mixed-radix first/last contact (OAC-R3).** — *Proved for two distinct
  strictly increasing nonnegative-integer exponent codes on one temporal row.* If $p,q$
  are the first and last differences of
  $N(\mathbf e)=\sum_t2^{e_t}3^{u-1-t}$ and $N(\mathbf e')$, then

  ```math
  \nu_2(N(\mathbf e)-N(\mathbf e'))=\min\{e_p,e'_p\},
  \qquad
  \nu_3(N(\mathbf e)-N(\mathbf e'))\ge u-q-1.
  ```

  The ternary inequality is an equality when $e_q-e'_q$ is odd. SDP-R18k
  and SDN-R7f are the comparable-rung applications. SDN-R7d's exact
  internal-seam statement is binary-only and is not silently promoted to a
  two-sided seam theorem.

- **Exact exposure dichotomy and all-row no-wrap reduction (OAC-R4).** —
  *The exposure identity is proved for every finite positive legal ideal;
  the rung conclusion is proved for cycle-facing coprime profiles and every
  decoded noncoprime profile.* If
  $\kappa_{\min}^{\mathrm{bot}}(I)$ is the least weight among global bottom
  cells, then the largest proper upper-filter mass is exactly

  ```math
  S_{+}(I)-\kappa_{\min}^{\mathrm{bot}}(I).
  ```

  On every positive gcd branch, temporal support is at most twice the bottom
  count and one bottom gives only a height-one singleton or adjacent pair.
  The cycle-facing coprime support floor excludes that geometry, while the
  noncoprime cofactor excludes it exactly. Hence every cycle-facing no-wrap
  decoded rung has $j\in\{0,1\}$. Combining this with SDN-R7c shows that a
  least-period noncoprime survivor is exposed whenever
  $2^{\varepsilon_{n,u}}-1\le55/768$; for $d=2$, $3/32$ suffices.

- **First-crossing corner bound (OAC-R5).** — *The mass bound is proved for
  every finite positively weighted ideal; the OAC-triangle token,
  divisibility, and integrality consequences import SDP-R18e and SDN-R2.*
  Let $F$ be inclusion-minimal among proper upper filters with
  $S_{+}(F)\ge D$, and let $r$ be its number of minimal generators. For
  $r\ge2$,

  ```math
  D\le S_{+}(F)<\frac{r}{r-1}D.
  ```

  Thus either $S_{+}(F)=D$ or
  $0<S_{+}(F)-D<D/(r-1)$, and the exact path expression has at most
  $2r-1$ principal-cone tokens. Every nonprincipal crossing core lies below
  $2D$. In the OAC triangle, divisibility by $D$ therefore forces exact mass
  $D$, and integrality forces an exact hit when $r\ge D+1$. The lemma does
  not prove a bounded-corner resultant theorem or a large-corner exchange.

- **Conditional ER/MCC positive-closure criterion (OAC-R6).** — *Proved
  conditional.* Assume (i) extremal rigidity excludes every cycle-facing
  decoded no-wrap ideal and (ii) monotone carry completion either directly
  excludes each cycle-facing exposed decoded ideal or gives it a proper upper
  filter of mass $rD$, $1\le r\le j$. Then no nontrivial positive integer
  cycle exists. Choose a hypothetical cycle lexicographically minimal by
  least parity period and rung; a same-period neutral child lowers the rung,
  while a smaller-period child is a proper power and reduces by
  SDN-R7.3--SDN-R7.4. The strip $n/u<2$ excludes the trivial positive cycle
  as that shorter child. The two hypotheses themselves remain open and are
  not theorem-index claims.

- **Exact bottom-spectrum minimizer (`OAC-R7`).** — *Proved.* On every finite
  positive row in the strip $0<z=n-u<u$, the ordered-bottom minimizer for fixed
  bottom count $m$ is the sum of the $m$ smallest ambient bottom weights
  $\vartheta_k$, with unique minimizer and explicit index
  $\tau_k=\lceil ku/z\rceil$.

- **Critical-slope bottom geometry (`OAC-R7a`).** — *Proved.* On the same domain,
  ambient bottom weights satisfy $\kappa(a,b)=\frac{2^n}{24}2^{-\Phi_\varepsilon(a,b)/u}$, so
  adjacent ratios are $\frac{4}{3}$ and $\frac{8}{9}$ according to
  $\tau_{k+1}-\tau_k\in\{1,2\}$ for $1\le k\le z-2$.

- **Exact second bottom-stratum value (`OAC-R7b`).** — *Proved.* For fixed
  bottom count $m$, the gap above the unique OAC-R7 minimizer is exactly the
  least available cost among a bottom swap, a horizontal height-one extension,
  and a vertical height-two extension.  The statement includes the
  unavailable-move and $m=z-1$ conventions.

- **Integral state envelope and zero-gap corridor (`OAC-R8`).** — *Proved for
  positive integer-admissible OAC profiles; its polynomial bound imports
  CC-R11.* A nonwrapping zero-gap interval has length at most its starting
  profile height plus the explicitly defined OAC-local logarithmic corridor
  $\Gamma_{\mathrm{zg}}(n,u)$.

- **Principal exact-carry exclusion (`OAC-R9`).** — *Proved for comparable
  cycle-facing decoded rungs on both gcd branches.* A principal exact carry
  with rung drop $h$ would require
  $u\le2\nu_2(h)+\nu_3(h)+\Gamma_{\mathrm{zg}}+3$.  The existing polynomial
  rung window and cycle-scale floor contradict this, so principal exact carries
  do not occur there.

- **Parity pin and paired low-rung separation (`OAC-R10`).** — *Proved on the
  stated decoded cycle-facing low-rung domain.* Odd normalized mass forces the
  first cell to be $(t,L_t)=(2,1)$.  If ground and no-wrap rung-one ideals both
  decode, their order ideals are disjoint.

- **Comparable carry components force growing corner rank (`OAC-R11`).** —
  *Proved for comparable positive integer-admissible decoded profiles.* A
  comparable rung drop $h$ with filter-generator count $r$ obeys the explicit
  exponential-in-$r$ bound (OAC-R11.1).  Thus fixed corner rank is impossible
  along a positive-cycle sequence; at the imported cycle floor, such an exact
  carry has at least fourteen generators.  Incomparable exchange pairs are
  outside this result.

- **Noncoprime no-wrap rung-one transverse residue (`OAC-R12`).** — *Proved
  under its stated nonrepeated, nonempty-core, no-wrap hypotheses.* The
  repeated minimum sorted layer leaves a proper transverse filter whose mass
  is $D_{\mathrm{cof}}\operatorname{def}_{\mathrm{tr}}(L)$, forcing the
  positive integral residue strictly below $D_{\mathrm{red}}$.

- **Strict binary-seam obstruction to unit carry (`OAC-R13`).** — *Proved for
  every removable filter on a cycle-facing nontrivial positive row, on both
  gcd branches.* The cycle row lies in $1/2<z/u<2/3$, so the first three
  binary weight layers are a three-cell chain and all other weights vanish
  modulo $8$.  Order convexity excludes the unique zero-residue footprint.
  Hence $8\nmid(S_+(F)-D)$; every exact carry $S_+(F)=mD$ has
  $m\not\equiv1\pmod8$, and an exact unit carry is impossible.

- **Four-state seam and binary descent compression (`OAC-R14`).** — *Proved
  on the OAC-R13 strip; the asymptotic chain conclusion additionally uses a
  complete nested descent and the polynomial rung window.* Normalized ideal
  mass modulo $8$ determines a four-state seam height.  Adjacent decoded
  rungs are forced into the incomparable transition $3\to0$, and no three
  consecutive rungs decode.  A low-binary filtration charges every skip not
  divisible by $2^K$ to a disappearing low-binary cell, so a complete descent
  has $O((\log n)^2)$ steps and contains a macroscopic skip.

- **First-crossing cover-star trap and discrete budget (`OAC-R15`).** —
  *Proved for every inclusion-minimal first crossing inside a decoded OAC
  parent.* If $S_+(F)=D+e$ and $F$ has $r$ minimal generators, the child lies
  $e$ below the lower-rung target and each corner cover lies a distinct
  positive integer $d_i$ above it.  The exact bound is
  $(r-1)e+r(r+1)/2\le D$, and one side of the bracket lies within
  $D/(2r-1)$ of the target.  The bracket does not itself imply decoding.

- **Exact higher-carry Apéry defect walk (`OAC-R16`).** — *Proved as a
  decomposition of any supplied exact higher carry; existence from an
  arbitrary first defect remains open.* Inclusion-minimal crossings at the
  shifted threshold $D-e$ decompose the carry into principal multi-level
  leaps and nonprincipal one-level moves.  A nonprincipal rank-$r$ move obeys
  $0\le e'<(D-e)/(r-1)$ and
  $e+(r-1)e'+r(r+1)/2\le D$. Excluding an exact unit return on the first
  move additionally requires the cycle-facing hypotheses of `OAC-R13`.

- **Coprime support/rung floor and closest-row exposure (`OAC-R17`).** —
  *Proved for decoded coprime positive full-zero legal profiles; the
  cycle-facing conclusions import the complete `SDP-R18l` support-floor
  hypotheses.* If $\sigma(L)$ is the occupied temporal support, then

  ```math
  S_+(I(L))>\frac{\sigma(L)}{48}3^u,
  \qquad
  (j+1)(\Lambda_{n,u}-1)>\frac{\sigma(L)}{48}.
  ```

  Hence every cycle-facing closest-row profile has $j\ge38$ and is exposed.
  On the upper-record row
  $(217976794617,137528045312)$, the exact floor is
  $j\ge43{,}282{,}281{,}768{,}545$. Exposure is not exclusion.

- **Comparable rungs in ballot and two-adic normal form (`OAC-R18`).** —
  *Proved for every supplied comparable pair of distinct decoded coprime
  full-zero rungs; pair existence and MCC remain open.* A rung drop $m$ is
  equivalent to root separation $4m$, while ideal containment is equivalent
  to prefix ballot dominance of the physical parity words. The removed
  filter then has mass $mD$, the exact common-prefix length is
  $2+\nu_2(m)$, and the first differing bits are parent $1$, child $0$.

- **Coprime quotient--filter spectrum and bottom-mass exclusion
  (`OAC-R19`).** — *The complement and bottom-spectrum identities are proved
  on every positive coprime row; the cycle sieve and exclusion criteria use
  the complete cycle-facing `AOP-R8`/`SDP-R18l` imports.* Complementing a
  legal ideal gives

  ```math
  \rho(w(L))=3^u-2^u+4S_+(P\setminus I(L)).
  ```

  A cycle quotient lies in the classes $7,11\pmod{12}$ and is at least
  $2^{71}+3$. Every ambient bottom cell has mass above $3^u/36$, giving
  $S_+(I)\ge\widetilde{\mathcal E}_{934}^{\mathrm S}$ and
  $E(I)\ge\widetilde{\mathcal E}_{933}^{\mathrm S}$. Thus

  ```math
  \varepsilon_{n,u}
  \le\log_2\!\left(1+\frac{933}{36}\right)
  \Longrightarrow\mathrm{ER}\text{ on row }(n,u),
  ```

  together with the exact generator-window row-exclusion criterion
  (OAC-R19.14). These statements do not prove `MCC`.

- **Abstract exposure does not force neutral descent (`OAC-R20`).** —
  *Proved for finite weighted distributive lattices.* An antichain with
  weights $2,4,\ldots,2^b$ and odd modulus $D_b=2^{b+1}-5$ is exposed and
  has arbitrarily many distinct unit atoms, but no proper filter mass is
  divisible by $D_b$. The $b=3$ witness has prime modulus $11$. This is a
  method countertheorem, not a Collatz-legal counterexample to `MCC`.

- **Legal exposure alone does not force bottom-minimal descent
  (`OAC-R21`).** — *Proved by an explicit positive coprime legal ideal.* On
  $(n,u,z)=(13,8,5)$, a legal ideal has $D=1631$, four bottom cells,
  $S_+(I)=1897$, and $E(I)=1681>D$, but no bottom subset has mass congruent
  to $S_+(I)$ modulo $D$. The ideal is not asserted cycle-facing or full
  zero, so the result closes only the ambient legal implication.

- **First basin-surviving row is exposed but generator-unexcluded
  (`OAC-R22`).** — *Proved on the displayed strict upper-record row.* On
  $(n,u)=(217976794617,137528045312)$, the actual cycle-quotient window is
  nonempty and `OAC-R19.12` proves ER, but a directed full-$D$ comparison
  gives
  $\rho_{\mathrm{mech}}-X_{\mathrm{lo}}D
  -4\widetilde{\mathcal E}^{\mathrm S}_{934}>0$.
  Thus the generator-window exclusion does not fire there.

- **Exact two-run resultant frontier (`OAC-R23`).** — *Proved symbolically
  on its threshold domain and exhaustively certified on the first
  basin-surviving strict upper-record row.* For
  $X_\ell=\{1\}\cup[\ell,z-1]_{\mathbb Z}$, the object-dependent `TB-R8`
  bound has one exact monotone transition. On the displayed row its last
  non-firing index is $58311678777$ and its first excluding index is
  $58311678778$. Along near-critical rows with $D^{1/u}\to3$, the normalized
  transition tends to

  ```math
  \frac{\log_2(9/5)}{2\log_2(3/2)}
  =0.724830143393\ldots.
  ```

  The non-firing region is a method boundary, not a zero-fiber witness.

### 1.2i Green envelope and integer shadowing

Source:
[`green-envelope-shadowing-results.md`](integer-admissibility/descent-completion/green-envelope-shadowing/results/green-envelope-shadowing-results.md).

- **Common-clock normal form and ordered zero pulses (`GES-R1`).** — *Proved
  for every positive integer-admissible legal bridge on a positive
  loss-ladder row.* The accumulated zero-prefix coordinate
  $\mathfrak p_t(L)=U_t-L_t$ is monotone from zero to $z$, and the scaled odd
  state satisfies

  ```math
  2X_{t+1}^{\mathrm{clk}}(L)-3X_t^{\mathrm{clk}}(L)
  =2^{\mathfrak p_t(L)}.
  ```

  The source has an exact ordered decomposition into one terminal dyadic step
  pulse for each zero level.  The recurrence is a direct refinement of the
  existing IA-R2.0 gauge, not a second Green operator.

- **Common-clock comparison and ordered-pulse forcing (`GES-R2`).** — *Proved
  for two distinct positive integer-admissible legal profiles on one row.*
  Their scaled difference is everywhere nonzero and solves a
  constant-coefficient recurrence forced by an ordered family of signed
  interval pulses.  The response ratio is drawn toward the dyadic control
  ratio at each phase, with full-cycle homogeneous contraction exactly
  $3^u/2^n$.  This refines but does not replace IA-R2.14 or CTF-R7/CTF-R12a.

- **Legal upper envelope and localized odd crossing flux (`GES-R3`).** —
  *Proved for every GES-R2 pair.* Selecting the larger common-clock state at
  each phase produces a legal upper exponent path.  Every sign crossing
  transfers one positive even flux from the lower source to the upper source;
  the upper circuit remains positive integral and legal but acquires a local
  odd source coefficient $c_t^{\mathrm{odd}}\ge3$.  The lower selected path is
  not asserted legal.

- **Global crossing flux and conditional root-state descent (`GES-R4`).** —
  *Proved; flux neutrality remains conditional.* The weighted crossing flux
  $\Phi_{\mathrm{cr}}$ lies in $4\mathbb Z_{\ge0}$ and exactly measures the
  OAC normalized-mass increase from the larger-root profile to the legal upper
  path.  If $D\mid\Phi_{\mathrm{cr}}$, that path is a positive decoded legal
  profile with rooted state smaller by $4r$.  This is not a nested ideal child
  or lower OAC rung.

- **Strict Green-uncrossing source energy (`GES-R5`).** — *Proved for every
  GES-R3 pair.* Uncrossing preserves total source and decreases quadratic
  source energy by

  ```math
  12\sum_{t\in\mathcal C(L,M)}
  |\Delta_t^{\mathrm{clk}}\Delta_{t+1}^{\mathrm{clk}}|.
  ```

  It localizes dissipation but does not purify the odd crossing coefficients.
  The theorem is distinct from IA-R3.37's boundary-polynomial Fourier energy.

- **Carry overshoot as exact pseudo-orbit drift (`GES-R6`).** — *Proved for a
  decoded OAC parent and legal child obtained by removable-filter deletion.*
  If $S_+(F)=mD+e$, the nearest integer rung target has exact one-period child
  drift $4e/2^n$, and every prefix transports its discrepancy by
  $(3^o/2^\ell)(4e/D)$.  For a strict first crossing of corner rank at least
  five, the integer target must leave the child parity itinerary before the
  end of the word.  No theorem forces later rejoining or neutral envelope
  flux.

- **Carry-overshoot residue permutation (`GES-R6a`).** — *Proved in the
  complete scope of GES-R6.* The direct least-residue conversion is

  ```math
  [3^{-u}\rho(M)]_D=[4e3^{-u}]_D=[4e2^{-n}]_D,
  ```

  and multiplication by $4\cdot2^{-n}$ permutes $\mathbb Z/D\mathbb Z$.
  Thus small Archimedean defect alone gives no small-residue conclusion;
  additional structure of the legally realized defect subset is necessary.

The ordered-pulse no-crossing statement `GES-C1` and integral
shadowing--flux completion `GES-C2` are conjectural and unavailable as
premises.

### 1.2j Adversarial nearest-lattice pseudocycle

Source:
[`adversarial-pseudocycle-results.md`](integer-admissibility/shared-research/adversarial-pseudocycle/results/adversarial-pseudocycle-results.md).

- **Canonical nearest-lattice shadow and quantized residual (`APS-R1`).** —
  *Proved for every legal bridge on a binary-clock row with $D>1$.* The
  coordinatewise nearest integer to the positive rational Green repayment has
  an integral transfer residual in the fixed alphabets
  $\{-2,-1,0,1,2\}$ or $\{-3,-2,-1,0,1,2,3\}$ according as $a_t=0$ or
  $1$. Every nonintegral repayment satisfies

  ```math
  \operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)\ge\frac17.
  ```

  The residual vanishes exactly when the repayment is integral. It is not the
  canonical physical carry $\kappa$ or an OAC exact carry.

- **Exact Green-numerator valuation (`APS-R2`).** — *Proved on the APS-R1
  domain.* For
  $N_t^{\mathrm{Green}}=\operatorname{Char}_{a,t}(\mathbf v)$,

  ```math
  \nu_2(N_t^{\mathrm{Green}})=H-L_t.
  ```

  The initial character term is uniquely least $2$-adically; every later
  term exceeds it by $\sum_{i<j}(g_{t+i}+1)>0$.

- **Valuation-coherent top correction and excursion gap (`APS-R3`).** —
  *Proved conditional on positivity and exact legal dyadic valuations of the
  nearest shadow.* The residual is $2\boldsymbol\sigma^{\mathrm{snap}}$ with
  $\boldsymbol\sigma^{\mathrm{snap}}\in\{-1,0,1\}^u$ supported only at
  maximum height. Nonzero corrections alternate cyclically and every
  nonintegral coherent shadow satisfies

  ```math
  \operatorname{dist}_\infty(\boldsymbol\eta,\mathbb Z^u)\ge\frac27.
  ```

- **Endpoint valuation tomography (`APS-R4`).** — *Proved for a nonzero
  APS-R3 residual.* If $p$ and $q$ are the first and last correction phases
  in the displayed root, then

  ```math
  \nu_2(\mathfrak r_0^{\mathrm{snap}})=p+U_p+1,
  \qquad
  \nu_3(\mathfrak r_0^{\mathrm{snap}})=u-1-q.
  ```

  Hence the centered defect is divisible by the product of the displayed
  prime powers; for $H>0$ its first correction obeys
  $p\ge\lceil Hu/z\rceil$.

- **Positive excursion and defect-quotient circuits (`APS-R5`).** — *Proved
  for every nonzero APS-R3 residual.* Consecutive correction magnitudes obey

  ```math
  2^{N_i^{\mathrm{exc}}}R_{i+1}^{\mathrm{exc}}
  +3^{\ell_i^{\mathrm{exc}}}R_i^{\mathrm{exc}}
  =2D3^{\ell_i^{\mathrm{exc}}-1},
  ```

  and exact endpoint valuations reduce this to the positive integral circuit

  ```math
  2^{\ell_i^{\mathrm{exc}}+G_i^{\mathrm{exc}}}
  M_{i+1}^{\mathrm{exc}}
  +3^{\ell_{i-1}^{\mathrm{exc}}}M_i^{\mathrm{exc}}
  =D,
  \qquad
  \gcd(M_i^{\mathrm{exc}},6)=1.
  ```

- **Two-correction determinant split (`APS-R6`).** — *Proved on the
  correction-rank-two branch of APS-R5.* Both complementary proper blocks
  have positive determinant. If their logarithmic excesses are
  $\varepsilon_0,\varepsilon_1$, then

  ```math
  \varepsilon_0+\varepsilon_1=\varepsilon_{n,u},
  \qquad
  4(2^{\varepsilon_i}-1)
  <3(2^{\varepsilon_{n,u}}-1).
  ```

  This is a necessary split condition, not an exclusion theorem.

- **Minimal top-peel pseudocycle (`APS-R7`).** — *Proved for a positive
  exact legal repayment of height $H>0$ that is genuinely fixed-row
  height-minimal.* The canonical top peel has a nonzero nearest-lattice
  residual

  ```math
  \mathbf q^-
  =\mathbf b^J-\mathsf A\operatorname{nint}
  (\mathsf A^{-1}\mathbf b^J)\ne0,
  ```

  and
  $\operatorname{dist}_\infty(\mathsf A^{-1}\mathbf b^J,\mathbb Z^u)
  \ge1/7$. In the valuation-coherent branch it yields a nonzero alternating
  top-band correction satisfying the APS-R5 circuit. A cycle-facing use must
  import the height-zero/nontrivial boundary explicitly.

- **Periodic near-resonant Green normal form (`APS-R8`).** — *Proved for
  every legal bridge on the APS positive binary-clock domain.* The rational
  common-clock response becomes periodic after conjugation by $2^{-tz/u}$ and
  obeys

  ```math
  Y_{t+1}^{\mathrm{nr}}
  -r_{n,u}^{\mathrm{nr}}Y_t^{\mathrm{nr}}
  =b_t^{\mathrm{nr}},
  \qquad
  r_{n,u}^{\mathrm{nr}}=2^{-\varepsilon_{n,u}/u}\in(0,1),
  ```

  with
  $b_t^{\mathrm{nr}}=2^{-1-z/u-L_t-\{tz/u\}}$. Its constant mode is
  $\overline Y=\overline b/(1-r_{n,u}^{\mathrm{nr}})$, while each nonzero
  Fourier mode has denominator
  $e^{2\pi ik/u}-r_{n,u}^{\mathrm{nr}}$. Positive integral repayment is
  equivalent to the exact lattice signature

  ```math
  (\alpha_{n,u}^{\mathrm{clk}})^tY_t^{\mathrm{nr}}
  \in2^{\mathfrak p_t(L)}(2\mathbb Z+1)
  \qquad(0\le t<u),
  ```

  not merely coordinatewise integrality. This isolates constant and
  transverse modes but supplies no coercive separation by itself.

- **Even-rank defect-circuit integrality collapse (`APS-R9`).** — *Proved for
  every even-rank abstract APS-R5 composition.* If
  $\ell_i>0$, $G_i\ge0$, $\sum_i\ell_i=u$, and $\sum_iG_i=z$, the cyclic
  circuit matrix satisfies

  ```math
  \det\mathsf C_{\ell,G}=3^u-2^n=-D.
  ```

  Hence the unique solution of
  $\mathsf C_{\ell,G}\mathbf M=D\mathbf1$ lies automatically in
  $\mathbb Z^s$ and obeys $\gcd(M_i,6)=1$ for every $i$. Integrality and
  coprimality therefore do not restrict even-rank abstract circuits;
  positivity, centeredness, legal realization, and top-debt compatibility
  remain separate gates.

- **Closest-row localized valuation-failure family (`APS-R10`).** — *Proved
  for every $u\ge5$ on the coprime row $z=u-1$.* The legal bridge
  $L=(0,0,1,1,2,0,\ldots,0)$ has canonical nearest shadow and residual

  ```math
  \mathbf m^{\mathrm{snap}}=(4,8,7,6,5,4,\ldots,4),
  \qquad
  \mathbf q^{\mathrm{snap}}=\mathbf e_2.
  ```

  Its dyadic valuation signature fails only at the adjacent phases $1,2$,
  with signed gaps $+1,-1$. Hence the complementary coherent window has
  length $u-2$ and the failure-set covering radius is
  $\lfloor(u-1)/2\rfloor$. The family disproves dense-failure expectations
  but retains a constant-size local witness; it is not a valuation-coherent
  APS-R5 pseudocycle.

- **Closest-row inverse-peel exclusion (`APS-R10a`).** — *Proved for the
  APS-R10 family.* Its unique candidate top lift $J=\{4\}$ is illegal because
  $g_3=0$, and even without legality

  ```math
  \operatorname{Char}_{a,0}
  (\mathbf e_4+2\mathbf q^{\mathrm{snap}})
  =272\,3^{u-5}\not\equiv0\pmod D.
  ```

  Thus APS-R10 fails both inverse-peel gates and is relevant only as a
  counterexample to dense valuation failure.

- **Canonical inverse-top snap collision (`APS-R11`).** — *Proved for every
  rooted legal inverse top lift.* A child bridge $K$ and nonempty legal top
  set $J$ lift to a positive integral parent exactly when

  ```math
  \mathbf c^{\mathrm{col}}
  :=\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
  \in\mathsf A\mathbb Z^u,
  ```

  equivalently when
  $\mathbf q^{\mathrm{snap}}(K)=\mathbf q^{\mathrm{top}}(J)$. The collision
  state $\mathbf s^{\mathrm{col}}=\mathsf A^{-1}\mathbf c^{\mathrm{col}}$
  satisfies

  ```math
  0\le s_t^{\mathrm{col}}<Y_{\mathrm{snap}}(n,u)
  <1+\frac{2000}{3}n^{14.3},
  \qquad
  s_t^{\mathrm{col}}\equiv e_t^J\pmod2.
  ```

  A fixed-row height-minimal positive parent emits a nonzero snap residual.
  This is a height-free tractability reduction, not collision exclusion.

- **Valuation-defect transport and residual walls (`APS-R12`).** — *Proved
  for every coordinatewise-positive APS nearest shadow.* On a residual-free
  phase, positive valuation defect flips negative and negative defect becomes
  strictly more negative. Hence each failure set inside a maximal
  residual-free interval is a suffix. Coherent below-top transitions have
  zero residual, while

  ```math
  q_t^{\mathrm{snap}}\ne0
  \Longrightarrow
  \min\{H-K_t,\nu_2(m_t^{\mathrm{snap}}),
  a_t+1+\nu_2(m_{t+1}^{\mathrm{snap}})\}\le1.
  ```

- **Collision-state dense-or-zero dichotomy (`APS-R13`).** — *Proved for
  every APS-R11 collision.* On a source-free interval $I=[p,p+\ell)$,

  ```math
  2^{N_I}s_{p+\ell}^{\mathrm{col}}
  =3^\ell s_p^{\mathrm{col}}.
  ```

  If the collision state is positive, then

  ```math
  |J\cup\operatorname{supp}\mathbf q^{\mathrm{snap}}|
  \ge
  \left\lceil\frac{u}{B_{\mathrm{snap}}(n,u)}\right\rceil.
  ```

  Every zero component uses distinct negative-entry and positive-exit
  residual walls, so there are at most
  $\lfloor r_{\mathrm{snap}}/2\rfloor$ components. In particular,
  $r_{\mathrm{snap}}=1$ forces a positive state and the displayed density
  bound with $|J|+1$.

- **Predecessor divisibility and conditional ternary tomography
  (`APS-R14`).** — *Proved at every selected top phase of an APS-R11
  collision.* If $p$ precedes $r\in J$ in
  $\operatorname{supp}\mathbf c^{\mathrm{col}}$ and
  $d=d_{\mathrm{cyc}}(p,r)$, then

  ```math
  2^{N_{p,r}}s_r^{\mathrm{col}}
  =3^{d-1}(3s_p^{\mathrm{col}}+c_p^{\mathrm{col}}),
  \qquad
  3^{d-1}\mid s_r^{\mathrm{col}}.
  ```

  Hence

  ```math
  d\le1+\lfloor\log_3s_r^{\mathrm{col}}\rfloor
  \le B_{\mathrm{snap},3}(n,u).
  ```

  If $3\nmid c_p^{\mathrm{col}}$, then
  $\nu_3(s_r^{\mathrm{col}})=d-1$; divisible predecessor coefficients retain
  a state-dependent excess valuation. Every cyclic $J$-gap longer than
  $B_{\mathrm{snap},3}$ contains a snap-residual phase. Thus the logarithmic
  predecessor bound survives, but full support-only tomography does not.

- **Parent snap collapse of the inverse-top minimax (`APS-R15`).** — *Proved
  for every legal inverse top lift.* For parent $K^+=K+\mathbf e^J$, the
  near-collision phase residues and secondary residual are exactly

  ```math
  r_t^{\mathrm{near}}(K,J)
  =-\mathfrak r_t^{\mathrm{snap}}(K^+),
  \qquad
  \widehat{\mathbf q}^{\mathrm{col}}
  =-\mathbf q^{\mathrm{snap}}(K^+).
  ```

  Hence

  ```math
  \mu(K,J)
  =\operatorname{dist}_\infty
  (\mathsf A^{-1}\mathbf v(K^+),\mathbb Z^u),
  ```

  and the exact snap--lift collision is ordinary parent integer
  admissibility, not an independent closure gate.

- **Cycle-facing $9/59$ transfer-lattice gap (`APS-R16`).** — *Proved for
  every integer source on $1/2<z/u<2/3$.*

  ```math
  \mathbf v\notin\mathsf A\mathbb Z^u
  \Longrightarrow
  \operatorname{dist}_\infty
  (\mathsf A^{-1}\mathbf v,\mathbb Z^u)\ge\frac9{59}.
  ```

  Inside a strict $1/6$ tube, the canonical residual is supported only on
  $a_t=1$ with unit coefficients, and every impulse forces the local pattern
  $(a_t,a_{t+1},a_{t+2})=(1,1,0)$.

- **Strict upper-best $1/6$ gap (`APS-R16a`).** — *Proved on the
  cycle-facing strip under the strict upper-best hypothesis.* If

  ```math
  \varepsilon_{n,u}
  <\lceil\ell\log_2 3\rceil-\ell\log_2 3
  \qquad(1\le\ell<u),
  ```

  then every nonzero integer transfer class has nearest-lattice distance at
  least $1/6$.

- **Transfer-only $1/6$ counterexample (`APS-R16b`).** — *Exact certificate
  on the cycle-facing row $(u,z)=(17,11)$; no legal bridge-source realization
  claimed.* The displayed vectors in the APS results satisfy the transfer
  recurrence at every phase and have

  ```math
  \frac{\lVert\mathbf r\rVert_\infty}{D}
  =\frac{23002911}{139295293}<\frac16.
  ```

  Thus a universal $1/6$ theorem cannot follow from mechanical transfer
  dynamics alone.

- **Canonical all-height residual tower (`APS-R17`).** — *Proved for every
  positive-height legal bridge.* With $L^{[h]}=\min\{L,h\}$ and the canonical
  snap residual $\mathbf q^{[h]}$ of its own-height source,

  ```math
  \mathbf q^{[h]}
  =\mathbf e^{[h]}+2\mathbf q^{[h-1]}
  -\mathsf A\mathbf s^{[h]},
  \qquad
  \boldsymbol\xi^{[h]}
  =\operatorname{cent}
  (2\boldsymbol\xi^{[h-1]}+\mathsf A^{-1}\mathbf e^{[h]}).
  ```

  A fixed-row height-minimal positive integral bridge on the cycle-facing
  strip first hits the zero residual at its final height.

- **Cycle-facing first-hit separation (`APS-R17a`).** — *Proved for every
  fixed-row height-minimal positive integral bridge on the cycle-facing
  strip.*

  ```math
  \mathbf q^{[H]}=0,
  \qquad
  \mathbf q^{[h]}\ne0,
  \qquad
  \lVert\boldsymbol\xi^{[h]}\rVert_\infty\ge\frac9{59}
  \quad(1\le h<H).
  ```

- **Top parity quantizer and canonical quantizer collision (`APS-R18`).** —
  *Proved for every binary mask, with parenthood restricted to legal inverse
  top lifts.* Define

  ```math
  \Pi_{\mathbf e}(\boldsymbol\alpha)
  =2\operatorname{nint}
  ((\boldsymbol\alpha+\mathbf e)/2)-\mathbf e,
  \qquad
  \mathbf q^{\mathrm{par}}(\mathbf e)
  =\frac{\mathsf A\Pi_{\mathbf e}(\mathsf A^{-1}\mathbf e)-\mathbf e}{2}.
  ```

  Then
  $\mathbf q^{\mathrm{par}}(\mathbf e^J)=\mathbf q^{\mathrm{top}}(J)$ and

  ```math
  K+\mathbf e^J\text{ is positive integer-admissible}
  \Longleftrightarrow
  \mathbf q^{\mathrm{snap}}(K)
  =\mathbf q^{\mathrm{par}}(\mathbf e^J).
  ```

- **Binary neutral-mask syndeticity (`APS-R19`).** — *Proved for every
  nonzero binary source with positive integral Green response.* If
  $\mathbf f\in\{0,1\}^u\setminus\{0\}$ and
  $\mathsf A^{-1}\mathbf f\in\mathbb Z_{>0}^u$, put

  ```math
  B_{n,u}^{\mathrm{bin}}
  =\lVert\mathsf A^{-1}\mathbf1\rVert_\infty,
  \qquad
  G_{n,u}^{\mathrm{bin}}
  =\min\{\lfloor\log_2B_{n,u}^{\mathrm{bin}}\rfloor,
  \lfloor\log_3B_{n,u}^{\mathrm{bin}}\rfloor\}.
  ```

  Every cyclic zero run of $\mathbf f$ has length at most
  $G_{n,u}^{\mathrm{bin}}$, and

  ```math
  |\operatorname{supp}\mathbf f|
  \ge\left\lceil\frac{u}{G_{n,u}^{\mathrm{bin}}+1}\right\rceil.
  ```

- **Canonical parent obstruction and unit-seam factorization (`APS-R20`).** —
  *Proved for every legal inverse top lift.* With
  $\Delta\mathbf q=\mathbf q^{\mathrm{snap}}-\mathbf q^{\mathrm{par}}$ and
  $\mathbf U^\sharp=2\mathbf m^{\mathrm{snap}}-\mathbf s^{\mathrm{par}}$,

  ```math
  \mathsf A\mathbf U^\sharp=\mathbf v^++2\Delta\mathbf q,
  \qquad
  \Delta\mathbf q=0
  \Longleftrightarrow
  [\Delta\mathbf q]=0
  \Longleftrightarrow
  \mathbf v^+\in\mathsf A\mathbb Z^u.
  ```

  On every zero interval $I=[p,q)$ there is a unique seam charge
  $h_I\in\mathbb Z$ with

  ```math
  C_p=2^{N_I}h_I,
  \qquad
  C_q=3^{|I|}h_I,
  \qquad
  \Theta_{I^c}(\Delta\mathbf q)=h_I.
  ```

- **Abstract fixed-support primitive unit-seam family (`APS-R21`).** —
  *Proved on the stated near-resonant mechanical rows; no legal realization
  asserted.* For arbitrarily large rows in the strict `APS-R21.1`--`APS-R21.2`
  band, the residual

  ```math
  (\delta_1^\star,\ldots,\delta_5^\star)=(1,-2,1,0,1),
  \qquad
  \delta_t^\star=0\text{ otherwise},
  ```

  satisfies

  ```math
  \lVert\mathsf A^{-1}\boldsymbol\delta^\star\rVert_\infty<\frac12,
  \qquad
  |\operatorname{supp}\boldsymbol\delta^\star|=4,
  \qquad
  \operatorname{zrun}_{\mathrm{cyc}}(\boldsymbol\delta^\star)=u-5,
  \qquad
  \Theta_{[1,6)}(\boldsymbol\delta^\star)=1.
  ```

- **Maximal-cokernel-order of the unit-seam mismatch (`APS-R22`).** —
  *Proved for the $(u,z)=(17,10)$ lift-$59469$ pair from APS-R20's compute
  support.* With $C_{\mathrm{in}}=2^{19}$ from APS-R20.6 and $D$ odd,

  ```math
  \gcd(2^{19},D)=1
  \Longrightarrow
  \operatorname{ord}[\Delta\mathbf q]=D
  \quad\text{in }\operatorname{coker}\mathsf A\cong\mathbb Z/D\mathbb Z.
  ```

  Consequently $[\mathbf v^+]$ also has order $D$, and the mismatch does not
  vanish modulo any nontrivial divisor of $D$.  The seam phases $[11,16)$
  separately admit a positive exact local parent trajectory (explicit integer
  solution to $\mathsf A_S\mathbf y=-2\Delta\mathbf q_S$ with corrected state
  $(257,193,290,218,328,247)>0$), so the only failure is one global holonomy
  at the cyclic closure point.

- **Coupled parent-depth and seam-order normal form (`APS-R23`).** — *Proved
  for every nonzero legal parent bridge and its canonical top-clipped child.*
  For a legal parent $L$ of height $H\ge1$, the depth path

  ```math
  r_t^{\mathrm{dep}}(L):=H-L_t
  ```

  satisfies

  ```math
  r_0^{\mathrm{dep}}=r_u^{\mathrm{dep}}=H,
  \quad
  0\le r_t^{\mathrm{dep}}\le H,
  \quad
  \min_t r_t^{\mathrm{dep}}=0,
  \quad
  a_t+r_{t+1}^{\mathrm{dep}}-r_t^{\mathrm{dep}}\ge0,
  ```

  and these conditions are conversely sufficient. The inverse-top mask and
  child depth are forced by

  ```math
  e_t^J=\mathbf1_{\{r_t^{\mathrm{dep}}=0\}},
  \qquad
  d_t^{\mathrm{clip}}=(r_t^{\mathrm{dep}}-1)_+,
  ```

  so the exact coupled pseudo-parent equation is

  ```math
  \mathsf A\mathbf U^\sharp
  =2^{\mathbf r^{\mathrm{dep}}}+2\Delta\mathbf q,
  \qquad
  \Delta\mathbf q=0
  \Longleftrightarrow
  L\text{ is positive integer-admissible}.
  ```

  On every zero-mismatch corridor with seam charge $h_I$,

  ```math
  \operatorname{ord}[\Delta\mathbf q]
  =\operatorname{ord}[\mathbf v(L)]
  =\frac{D}{\gcd(D,h_I)}.
  ```

  Hence $h_I=0$ is exact closure and $|h_I|=1$ gives maximal order $D$.

- **Zero-corridor seam--resonance lower bounds (`APS-R24`).** — *Proved for
  every zero-mismatch corridor of a canonical coupled parent.* If $S=I^c$,
  $\ell_S=|S|$, and $N_S=\sum_{t\in S}(a_t+1)$, then

  ```math
  |h_I|<
  \min\left\{
  2^{N_S}(1-2^{-\varepsilon_{n,u}}),
  3^{\ell_S}(2^{\varepsilon_{n,u}}-1)
  \right\}.
  ```

  Thus every nonzero seam on a sequence with
  $\varepsilon_{n,u}\to0^+$ obeys

  ```math
  N_S>\log_2(1/\varepsilon_{n,u})-\log_2(\log2)+O(\varepsilon_{n,u}),
  \qquad
  \ell_S>\log_3(1/\varepsilon_{n,u})-\log_3(\log2)+O(\varepsilon_{n,u}).
  ```

  This is a necessary lower bound, not existence or a two-sided critical-band
  theorem.

### 1.2k Sparse zero-avoidance

Source:
[`sparse-zero-avoidance-results.md`](integer-admissibility/direct-exclusion/sparse-zero-avoidance/results/sparse-zero-avoidance-results.md).

- **Sparse-support total-variation and Fourier-energy barrier (`SZA-R1`).** —
  *Proved for every exact obstruction map on the coprime positive legal
  language.* If $N_{u,z}=n^{-1}\binom nu$ and $\mu_\chi$ is the normalized
  residue pushforward, then

  ```math
  \|\mu_\chi-U_D\|_{\mathrm{TV}}
  \ge1-\frac{N_{u,z}}D,
  \qquad
  \sum_{k\ne0}|\widehat\mu_\chi(k)|^2
  \ge\frac D{N_{u,z}}-1.
  ```

  At the Collatz density $N_{u,z}/D=2^{-c_*n+o(n)}$ with
  $c_*=0.0500444728116696\ldots$. Thus ordinary uniform mixing is impossible;
  target-specific cancellation remains open.

- **Exact target Fourier inversion and twisted legal transfer (`SZA-R2`).** —
  *Proved for every declared target and phase-local exact obstruction
  presentation.* The target count is

  ```math
  N_\chi(r_*)
  =\frac1D\sum_{k=0}^{D-1}e^{-2\pi i kr_*/D}Z_\chi(k),
  ```

  and each $Z_\chi(k)$ is the $(0,0)$ entry of a product of $(z+1)$-state
  twisted legal-height transfer matrices, up to the declared affine phase.

- **Boolean-cube Fourier cancellation (`SZA-R3`).** — *Proved whenever an
  independently toggleable additive Boolean cube is contained in the legal
  language.* Its twisted sum factors into cosines and obeys

  ```math
  |Z_{\mathrm{cube}}(k)|
  \le2^m\exp\left(
  -c_0\sum_{j=1}^m
  \left\|\frac{kw_j}{D}\right\|_{\mathbb R/\mathbb Z}^2
  \right).
  ```

  The theorem does not supply a lower bound on legal cube dimension.

- **Backward residual-tower exact-overlap expansion (`SZA-R4`).** — *Proved
  for every canonical APS-R17 tower.* If the terminal residual vanishes, then

  ```math
  \boldsymbol\xi^{[0]}
  =\sum_{h=1}^H2^{-h}
  (\mathbf s^{[h]}-\boldsymbol\alpha^{[h]}),
  ```

  with nested legal masks. Terminal closure is therefore exact membership in
  a restricted graph-directed affine system, not an entropy conclusion.

- **Multiscale dyadic suffix code (`SZA-R5`).** — *Proved for every canonical
  tower with terminal residual zero.* At every $1\le k\le H$,

  ```math
  2^k\mathbf q^{[H-k]}
  +\mathbf E_k^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})
  =\mathsf A\mathbf S_k^{\mathrm{tow}},
  ```

  so odd determinant forces one exact class

  ```math
  \mathbf S_k^{\mathrm{tow}}
  \equiv\mathsf A^{-1}
  \mathbf E_k^{\mathrm{tow}}(\mathbf r^{\mathrm{dep}})
  \pmod{2^k}.
  ```

  Compatibility with real cells, ternary windows, and legal branch recurrence
  remains open.

- **Terminal-tower first-return CRT connector (`SZA-R6`).** — *Proved for
  every positive-height, height-minimal legal bridge on the coprime positive
  SZA domain whose APS-R17 tower has $\mathbf q^{[H]}=0$.* The terminal shadow
  is exactly the positive integral dense repayment and therefore produces the
  CTF-R2--CTF-R3 positive first-return circuit. If the top has
  $m_{\mathrm{top}}\ge3$ components, the incoming and outgoing arcs at a
  minimum entrance form a proper window and determine one class modulo
  $A_+B_-$. The CTF-R3b cap leaves at most

  ```math
  1+\left\lfloor\frac{Y_{n,u,H}}{A_+B_-}\right\rfloor
  ```

  amplitude candidates; if $m_{\mathrm{top}}>2r_\star$, a proper
  radius-$r_\star$ window uniquely determines every entrance amplitude. The
  ranks $m_{\mathrm{top}}=1,2$ and the possible multiple-lift band
  $3\le m_{\mathrm{top}}\le2r_\star$ remain open.

- **Canonical legal Boolean cube (`SZA-R7`).** — *Proved for every legal
  bridge in the coprime positive SZA domain, for the rooted-loss
  presentation.* Every bridge contains an additive legal cube of exact
  dimension $\delta(L)-1$. Its Fourier sum has the `SZA-R3` product-cosine
  form, and a cube contribution at least
  $2^{\delta(L)-1}e^{-\Lambda}$ forces toggle-phase energy at most
  $\Lambda/c_0$. No bounded-overlap aggregation of the cubes is asserted.

- **Bounded dual residual and space--scale transfer (`SZA-R8`).** — *Proved
  for every frequency on every coprime positive SZA row.* Centering
  $k\boldsymbol\omega$ modulo $D$ produces an injective bounded integral
  dual residual word. Its pairing with the APS primal residual gives the
  exact target-centered bridge phase, and its two-dimensional transfer field
  obeys the dyadic vertical law and the legal $2$--$3$ boundary law.

- **Primal--dual Wronskian and seam uncertainty (`SZA-R9`).** — *Proved for
  the APS primal and SZA dual residuals.* The pointwise Wronskian makes the
  primal--dual phase constant away from both wall sets. Every dual-zero
  corridor has one exact seam charge with the APS-type additive-order and
  complement-size laws; simultaneous primitive primal and dual seams require
  weighted active complement greater than
  $2\log_2(1/\varepsilon)+O(1)$.

- **Terminal-tower state digit recovery (`SZA-R10`).** — *Proved for every
  canonical terminal tower.* The suffix code telescopes to

  ```math
  \mathbf S_k^{\mathrm{tow}}
  =2^k\mathbf m^{[H-k]}-\mathbf m^{[H]},
  ```

  and therefore gives the low binary digits of each terminal state after
  division by its exact depth valuation. Passing to a peeled CTF
  first-return amplitude loses one bit: the available modulus is
  $2^{H-1}$, not $2^H$.

- **Proper-window holonomy (`SZA-R11`).** — *Proved for every cyclic
  contracted dyadic--ternary affine circuit.* For a proper block and its
  complement,

  ```math
  Dx_p-Q_p=A_I\Delta_S,
  ```

  so the omitted-window defect and full rooted integrality defect are the
  same cokernel holonomy up to a unit. Two exact covering windows that agree
  at one shared state glue into the full circuit.

- **Corrected tower--window localization and giant-arc alternative
  (`SZA-R12`).** — *Proved for every positive-height terminal tower hit in
  the `SZA-R6` domain.* At a CTF top entrance, the tower class has modulus
  $2^{H-1}$ and OAC-R8 bounds the same entrance amplitude by
  $2^{H-1}C_{n,u}$. A maximal proper backward block therefore pins the
  minimum to at most one amplitude whenever

  ```math
  3^{u-d_i^{\mathrm{omit}}}>C_{n,u}.
  ```

  Failure forces one omitted arc to contain more than $u-T_3(n,u)$ temporal
  steps and gives $m_{\mathrm{top}}\le T_3(n,u)=O(\log n)$. If
  $u>2T_3(n,u)$, at most one minimum entrance is exceptional. The theorem
  localizes but does not exclude the pinned amplitude or giant-arc branch.

- **Canonical-cube incidence and exponential redundancy (`SZA-R13`).** —
  *Proved for the complete canonical-cube family.* A legal vertex $V$ belongs
  to exactly $2^{|\mathcal R(V)|}$ canonical cubes, giving an exact
  inverse-multiplicity partition. At Collatz density the mean multiplicity is

  ```math
  2^{0.2512270195\ldots n+o(n)},
  ```

  so the full family cannot itself be a bounded-overlap decomposition.

- **Dual-seam frequency certificate (`SZA-R14`).** — *Proved for every
  nonzero `SZA-R9b` dual seam.* The tuple $(H,p,\ell,h_I^\vee)$ determines
  the frequency by

  ```math
  k\equiv2^H3^\ell h_I^\vee\omega_p^{-1}\pmod D.
  ```

  Fixed height, complement at most $S$, and seam magnitude at most $K$ give
  at most $2Ku(S+1)$ frequencies. The inverse theorem producing such a seam
  from a large Fourier contribution remains open.

- **Proper-window residue collapse and scalar lift (`SZA-R15`).** — *Proved
  for every cyclic contracted dyadic--ternary circuit of rank at least
  three.* Every proper-window root class is a reduction of
  $Dx\equiv Q_i$; incompatible amplitude residue classes at one root cannot
  occur. Their least common multiple is

  ```math
  \mathcal M_i
  =2^{n-p_{i-2}-p_{i-1}}3^{u-d_i-d_{i+1}},
  ```

  and all remaining closure information is the scalar equation
  $h_i^{(0)}+Dk=0$.

- **Crossed-pair concentration and conditional rank-six gate (`SZA-R16`).**
  — *Concentration proved generally; rank bound proved conditional on the
  displayed all-root penultimate connector and imported positive-cycle
  verification bounds.* Nonunique all-window localization concentrates all
  but $\log_2Y$ of the crossed exponent weight on one adjacent pair. For
  rank at least four there are at most two exceptional roots. If every root
  of the penultimate circuit has a positive capped common-window candidate,
  a capped rational amplitude, and nonzero holonomy, then $r\le6$; ranks six
  and five obey the explicit height floors in `SZA-R16.11`--`R16.12`.

- **Canonical collision carry and parent-connector obstruction (`SZA-R17`).**
  — *Proved for every positive integral legal bridge and its canonical
  top-clipped parent; the all-window statement assumes top rank at least
  three.* The collision state obeys

  ```math
  \mathbf s=-\mathbf e-2\mathbf k,
  \qquad
  \mathbf y=2\mathbf m-\mathbf s.
  ```

  At every canonical clipped-parent CTF entrance, $s_{t_i}$ is even and
  therefore cannot be the positive odd entrance amplitude. Its corrected
  canonical arc defect is odd, while all proper-window congruences would
  force an even divisor. Every maximal zero component of $\mathbf s$ carries
  a nonzero seam.

- **Exact carry--valuation terminal normal form (`SZA-R18`).** — *Proved for
  every nonzero legal parent-depth path and canonical clipped child.* Positive
  terminal closure is equivalent to an integer $\mathbf m$ satisfying

  ```math
  \mathsf A\mathbf m
  =2^{(\mathbf r-1)_+}+\mathbf q^{\mathrm{par}}(\mathbf e),
  \qquad
  2\mathbf m-\mathbf s(\mathbf e)
  \in2^{\mathbf r}(2\mathbb Z+1)^u_{>0}.
  ```

- **Transfer-only window-nonimplication family (`SZA-R19`).** — *Proved for
  every fixed cycle-facing transfer matrix and mask with nonnegative parity
  collision state; no legal bridge-source realization claimed.* An infinite
  positive nearest-shadow family with exact collision algebra varies any
  fixed rooted window defect through every class modulo its modulus.
  Therefore collision algebra and positivity alone imply no specified parent
  window congruence.

- **One-level parent gauge collapse (`SZA-R20`).** — *Proved for every
  nonzero legal parent-depth path and canonical clipped child.* With
  $\mathbf b=2^{(\mathbf r-1)_+}+\mathbf q^{\mathrm{par}}(\mathbf e)$,

  ```math
  2\mathbf b=2^{\mathbf r}+\mathsf A\mathbf s,
  \qquad
  \mathsf A^{-1}\mathbf b
  =\frac{\mathsf A^{-1}2^{\mathbf r}+\mathbf s}{2}.
  ```

  The parent solution is automatically positive and is integral exactly when
  the original repayment is integral. Its source class is
  $2^{-1}[2^{\mathbf r}]$, so it has exactly the original obstruction order;
  the one-level valuation line adds no independent gate.

- **Canonical residual section and collision equivalence (`SZA-R21`).** —
  *Proved for every integer source on the fixed positive-$D$ transfer matrix.*
  Nearest snap residual induces a bijection from
  $\operatorname{coker}\mathsf A$ onto
  $\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u$, a set of exactly $D$ bounded
  residual vectors. For a legal parent depth path, equality of the snap and
  parity residuals is equivalent to the original terminal condition
  $[2^{\mathbf r}]=0$.

- **Automatic local-adic compatibility and synchronized denominator
  (`SZA-R22`).** — *Proved for every integer parent source; exact dyadic
  valuations additionally use a legal parent-depth source.* Every parent
  equation has unique compatible solutions modulo $2^B3^C$ for arbitrary
  $B,C$. All rational parent and repayment coordinates have one common exact
  odd denominator

  ```math
  M
  =\frac{D}{\gcd(D,\operatorname{Char}_{a,0}(2^{\mathbf r}))},
  ```

  and their fractional states obey the source-free one-phase transport
  $2^{a_t+1}\theta_{t+1}=3\theta_t\pmod1$. Thus no one-level dyadic
  valuation-reset argument distinguishes terminal from nonterminal legal
  paths.

- **Canonical-cube unit phase and aggregate coverage (`SZA-R23`).** —
  *Proved on every `SZA-R7` canonical legal cube.* Each cube coordinate has
  unit endpoint decrement

  ```math
  c_t(L)=2^{t+U_t-L_t-1}3^{u-t-1},
  \qquad
  \rho(w(L^\sigma))
  =\rho(w(L))-\sum_t\sigma_tc_t(L).
  ```

  Hence adjacent cube vertices cannot both be full-$D$ zeros, every
  nonprincipal endpoint character has full multilinear degree and all
  coefficients nonzero, and a correct distinguished-zero decider in the
  declared coordinate-observation class must cover all $\delta(L)-1$
  coordinates at a zero input. A hypothetical nontrivial cycle therefore
  requires at least $40$ covered cube coordinates. At the mechanical base,
  the $z-1$ coordinates are disjoint adjacent swaps, giving a worst-case
  $z-1$ physical-position lower bound for exact endpoint recovery or decision
  uniform in a supplied target label. Endpoint, integral-state, and genealogy
  oracles lie outside the proved method class; the physical bound is not a
  distinguished-zero bound.

- **Weighted mask expansion and cokernel walk (`SSR-R1`).** — *Proved for
  every nonzero legal bridge on a coprime positive row.* The canonical tower
  obeys

  ```math
  \mathbf v^{[H]}
  =2^H\mathbf1-
  \sum_{h=1}^H2^{H-h}\mathbf e^{[h]},
  \qquad
  [\mathbf q^{[h]}]
  =[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}].
  ```

  Terminal residual zero is equivalent to zero of the final source class.

- **Canonical tower reconstruction from the mask chain (`SSR-R2`).** —
  *Proved for every legal bridge in the common SSR result context.* The legal superlevel masks
  uniquely determine every source, cokernel class, canonical snap residual,
  nearest shadow, rounding error, and vertical carry in the truncation tower.
  Real-affine branches and suffix identities are derived tower coordinates,
  not independent gates.

- **Legal mask chains and the common zero fiber (`SSR-R3`).** — *Proved for
  every fixed coprime positive row.* Legal bridges are equivalent to vertically
  nested, horizontally interlacing binary mask chains and to the corresponding
  rational-Catalan order ideals. Positive integral closure is exactly the zero
  fiber of

  ```math
  \operatorname{Obs}_{\mathrm{mask}}(\mathbf e^\bullet)
  =
  \left[
  2^H\mathbf1-
  \sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
  \right],
  ```

  and character orthogonality gives its exact fiber count. Pointwise tower
  exclusion and Fourier target cancellation are primal and dual proof
  languages for this one map.

- **Tower-cut target transport without order contraction (`SSR-R4`).** —
  *Proved for every legal bridge in the common SSR result context.* At a height cut, the tail must
  hit the transported class $-2^{H-k}[\mathbf q^{[k]}]$, whose additive order
  equals that of $[\mathbf q^{[k]}]$ because the cokernel has odd order.
  Height cutting supplies no cokernel-order descent.

- **One-event-per-level capacity barrier (`SSR-R5`).** — *Proved for every
  nonzero legal bridge on a coprime positive row.* If $H$ is the bridge height
  and $B(L)$ is the total superlevel-boundary count, then

  ```math
  B(L)=2\operatorname{rise}(L)\ge2H.
  ```

  Hence every activity set $X\subseteq\{1,\ldots,H\}$ satisfies
  $|X|-B(L)\le-H<0$. Thus no unit-capacity charging architecture with at most
  one event per level can overload the ordinary boundary budget. The theorem
  does not cover multiplicity-bearing carry activity or terminal-only laws.

The local-wall, top-excursion, and high-correction extraction statements
`APS-C1`--`APS-C3` and residual-collision exclusion `APS-C4` remain
conjectural. These results do not prove permanent
nonrejoining, analytic nonviability, or positive-cycle exclusion.

### 1.2l Charged order-ideal bridge

Source:
[`charged-order-ideal-results.md`](unbounded-trajectories/charged-order-ideal/charged-order-ideal-results.md).

- **Lifted-charge ladder and affine leaf (COI-R1).** — *Proved on every
  nonempty lifted-$e$ fiber of nonzero legal profiles on a typed positive
  row.*  With $M=M_{u,z}$, let $G_e\in\{1,\ldots,D\}$ be defined by

  ```math
  4G_e\equiv M-2^ne\pmod D.
  ```

  Every decoded realization has a unique rung $j\ge0$ with

  ```math
  S(I_j)=G_e+jD,
  \qquad
  x=X_{\star,e}-4j,
  \qquad
  x+4j=X_{\star,e}.
  ```

  Each rung has at most one rooted profile.  At $e=0$, $G_e$ and
  $X_{\star,e}$ are exactly the OAC ground and start on both gcd branches;
  noncoprime rows retain
  $G_0=D_{\mathrm{cof}}G_0^{\mathrm{red}}$.  Residue charge zero means the
  word has an integral fixed point, but closure at the selected start still
  requires lifted displacement $e=0$.

- **All-row neutral transport and protected ballot boundary (COI-R2).** —
  *Proved on every typed positive row; the ballot clause assumes the top-row
  first-crossing relation.*  If a contained decoded child removes normalized
  mass $rD$, then

  ```math
  (j,x,x+e)
  \longmapsto
  (j-r,x+4r,x+4r+e).
  ```

  Thus $e$, residue charge, $x+4j$, and $x+e+4j$ are invariant.  On
  $n=\lceil u\lambda_3\rceil$, a legal child remains ballot-safe exactly
  when it retains height one at every

  ```math
  \left\{\frac{tz}{u}\right\}
  \le
  \frac{t\varepsilon_{n,u}}u.
  ```

  The proof is gcd-independent.  Every internal noncoprime seam phase lies
  in this barrier, so a ballot-safe sheet-neutral filter avoids the entire
  distinguished bottom seam antichain.  The theorem preserves only a finite
  first-crossing segment, not its unbounded continuation.

- **Fixed-displacement Smith family and zero-target stratum (COI-R3).** —
  *Proved.*  The free $k\times(k+1)$ descent path matrix has rectangular
  Smith form all ones.  Appending $x_k-x_0=e$ gives, for every right-hand
  side $e$, the same square matrix with

  ```math
  \operatorname{SNF}
  =\operatorname{diag}(1,\ldots,1,D).
  ```

  Its endpoint class is $[2^ne]_D$ and has order
  $D/\gcd(D,e)$.  Thus zero does not cause a further matrix-rank jump, but it
  is a singular target/decoder stratum: on noncoprime rows the endpoint-zero
  ladder has $D_{\mathrm{cof}}\mid S$, whereas a physical rising first
  crossing has $D_{\mathrm{cof}}\nmid S$.

- **Proper-power charge gate (COI-R4).** — *Proved for every realized
  repeated finite segment with positive one-count; no determinant-sign
  assumption is needed.* If $w=v^m$, $m\ge2$, and $w$ maps an integer $x$
  to $x+e$, then the odd repetition cofactor

  ```math
  C_m
  =
  \frac{2^{mN}-3^{mU}}{2^N-3^U}
  ```

  divides $e$.  Hence $C_m\nmid e$, and in particular
  $0<|e|<C_m$, excludes a proper power for any realized finite segment.  A
  physical rising first crossing satisfies $0<e<mU/3<C_m$; it is also
  primitive directly from its strict first-crossing boundary.  At $e=0$,
  cofactor cancellation instead recovers the existing shorter-cycle
  integer-admissibility equivalence.

- **Least-state cycle first-crossing cut (COI-R5).** — *Proved for every
  least-period positive integer cycle, without a cycle-scale import.*  Root
  the cycle at its least state and cut at the first prefix with $D_t>0$.
  The crossing ends in a zero-bit and obeys

  ```math
  t=\lceil u_t\lambda_3\rceil,
  \qquad
  0<t-u_t\lambda_3<1.
  ```

  A proper cut is a rising strict first-positive-denominator segment followed
  by a return continuation; a full-period cut is an endpoint-zero strict
  first-crossing loop.  Thus cycles and open trajectories share a finite
  charged crossing object, while their continuation boundary remains
  different.

### 1.2m Actual-orbit packing

Source:
[`actual-orbit-packing-results.md`](integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md).

- **Positive-gap rank equals local-minimum count (AOP-R1).** — *Proved for
  every least-period nontrivial positive integer cycle; the numerical floor
  imports Hercher's Theorem 23.* The temporal positive-gap rank is exactly the
  number $m$ of local minima, and therefore

  ```math
  r_{\mathrm{def}}=m\ge92.
  ```

- **Odd-state integer packing (AOP-R2).** — *Proved for every cycle in the
  AOP common context.* The exact product and distinct-odd-integer spacing give

  ```math
  \Lambda_{n,u}
  =\prod_{x\in\mathcal O}\left(1+\frac1{3x}\right),
  \qquad
  \Lambda_{n,u}^{6}
  <1+\frac{2u}{x_{\min}-1},
  ```

  hence
  $u>(x_{\min}-1)(2^{6\varepsilon_{n,u}}-1)/2$.

- **Local-minimum excursion packing (AOP-R3).** — *Proved for every cycle in
  the AOP common context.* Factoring the product over maximal odd runs gives

  ```math
  \Lambda_{n,u}
  =\prod_{i=1}^{r_{\mathrm{def}}}
  \left(1+
  \frac{1-(2/3)^{K_i^{\mathrm{odd}}}}{x_i^{\mathrm{loc}}}
  \right),
  \qquad
  \Lambda_{n,u}^{2}<1+\frac{2r_{\mathrm{def}}}{x_{\min}-1}.
  ```

- **Verified-basin slabs and ground-rung bounds (AOP-R4).** — *Proved
  conditional on the verified basin below $2^{71}$; the ground-rung clause
  also imports `SDP-R18l.4`.* Parity sharpens the common factor to $2^{70}$:

  ```math
  u>2^{70}(2^{6\varepsilon_{n,u}}-1),
  \qquad
  r_{\mathrm{def}}>2^{70}(2^{2\varepsilon_{n,u}}-1).
  ```

  Thus $u\le63\cdot2^{70}$ forces the closest row
  $n=\lceil u\lambda_3\rceil$. On the coprime ground rung,
  $r_{\mathrm{def}}>1.877940548\times10^{24}$,
  $u>4.760635622\times10^{30}$, and
  $n>7.545428940\times10^{30}$.

- **Exact two-adic--Archimedean packing envelope (AOP-R5).** — *Proved for
  every cycle in the AOP common context.* If
  $B_j^{\mathrm{val}}=\#\{x\in\mathcal O:v_2(x+1)=j\}$, then
  $B_1^{\mathrm{val}}=r_{\mathrm{def}}$, the counts are nonincreasing and sum
  to $u$, and exact congruence-class spacing gives a finite product envelope
  for $2^{\varepsilon_{n,u}}$. No optimizing profile or exclusion region is
  claimed.

- **Actual-orbit excursion rows (AOP-R6).** — *Proved for consecutive local
  minima of every cycle in the AOP common context.* Each excursion satisfies

  ```math
  2^{n_i^{\mathrm{exc}}}x_{i+1}^{\mathrm{loc}}
  =3^{K_i^{\mathrm{odd}}}x_i^{\mathrm{loc}}
  +3^{K_i^{\mathrm{odd}}}-2^{K_i^{\mathrm{odd}}},
  ```

  and the sign of
  $\varepsilon_i^{\mathrm{exc}}=n_i^{\mathrm{exc}}-
  K_i^{\mathrm{odd}}\lambda_3$ is exactly the sign of
  $x_i^{\mathrm{loc}}-x_{i+1}^{\mathrm{loc}}$. No cancellation-rigidity
  consequence is claimed.

- **Whole-language affine trace identity (AOP-R7).** — *Proved for every
  positive row $D>0$.* For $M(t)=P_0+tP_1$,

  ```math
  [t^u]\operatorname{Tr}M(t)^n
  =D\cdot\#\{w\in\{0,1\}^n:|w|_1=u,\ D\mid\rho(w)\}.
  ```

  If $\gcd(n,u)=1$, division by $nD$ counts closure necklaces. This is an
  exact encoding of the existing zero fiber, not a new coercive obstruction.

- **Three-free packing and even-run parity (AOP-R8).** — *Proved for every
  least-period nontrivial positive cycle.* No cycle state is divisible by
  three. Consequently

  ```math
  2^{9\varepsilon_{n,u}}
  <1+\frac{3u}{x_{\min}-5/2}.
  ```

  If $a_{\text{even-odd}}$ counts odd even-run lengths, it is exactly
  the number of odd cycle states congruent to $1\pmod3$. Packing the two
  nonzero mod-$3$ classes separately gives the stronger profile-sensitive
  product `AOP-R8.6`.

- **Run-tail profile and universal rank bound (AOP-R9).** — *Proved for every
  cycle in the AOP common context.* The exact valuation/run-tail profile
  $B_j^{\mathrm{val}}$ satisfies

  ```math
  \varepsilon_{n,u}\log2
  <\frac2{x_{\min}}
  +\sum_{j\ge1}\frac1{3^{j+1}}
  \log\left(1+
  \frac{3\cdot2^{j-1}B_j^{\mathrm{val}}}{x_{\min}}
  \right).
  ```

  Hence

  ```math
  r_{\mathrm{def}}
  >\frac{x_{\min}}6
  \left(e^{-12/x_{\min}}2^{6\varepsilon_{n,u}}-1\right).
  ```

  No optimizing profile is claimed.

- **Strengthened verified-basin bounds (AOP-R10).** — *Proved conditional on
  the verified basin below $2^{71}$; the ground-rung branch also imports
  `SDP-R18l.4`.* On that branch,

  ```math
  u>2.015377036247\times10^{35},
  \qquad
  r_{\mathrm{def}}>1.586878540675\times10^{30},
  \qquad
  n>3.194297027267\times10^{35}.
  ```

  More generally, $u\le4.0218\times10^{23}$ forces
  $0<\varepsilon_{n,u}<1$ and $n=\lceil u\lambda_3\rceil$. The exact formulas
  in `AOP-R10` govern these downward-truncated decimals.

- **Nested actual first-hit row ladder (AOP-R11).** — *Proved for every cycle
  in the AOP common context; the $j=0$ member refines `COI-R5`.* Rooting at
  $x_{\min}$ and writing $s_t=t-u_t\lambda_3$, every integer
  $0\le j<\varepsilon_{n,u}$ has a canonical first hit

  ```math
  j<s_{\tau_j}<j+1,
  \qquad
  \tau_j=\lceil u_j^{\mathrm{FH}}\lambda_3\rceil+j.
  ```

  For $j\ge1$,
  $u_j^{\mathrm{FH}}>(x_{\min}-5/2)(2^{9j}-1)/3$. These are nested actual
  integer segments, not smaller cycles.

- **Closest-row first-hit lift (AOP-R12).** — *Proved for the canonical
  $j=0$ prefix.* If it is proper, its endpoint displacement satisfies

  ```math
  0<e_{\mathrm{FH}}
  <\frac{x_{\min}}{3(x_{\min}-5/2)}K,
  \qquad
  3^{-K}\rho(w)\equiv e_{\mathrm{FH}}\pmod{D_K}.
  ```

  The suffix returns $x_{\min}+e_{\mathrm{FH}}$ to $x_{\min}$. The
  displacement is not proved smaller than $D_K$, so it is an integer lift,
  not necessarily the least positive residue representative.

- **Exact actual-orbit two--three-adic cylinders (AOP-R13).** — *Proved for
  every cycle in the AOP common context.* An odd-run state at depth $j$ and
  remaining two-adic depth $r$ lies in one class modulo
  $2^{r+1}3^j$. A local minimum lies in one adjacent-excursion class modulo

  ```math
  2^{K_i^{\mathrm{odd}}+K_i^{\mathrm{even}}+1}
  3^{K_{i-1}^{\mathrm{odd}}}.
  ```

  These cylinders give the exact separable product envelope `AOP-R13.5`.

- **Deterministic cylinder-capacity exclusion (AOP-R14).** — *Proved as a
  necessary criterion for every fixed cyclic excursion skeleton.* If
  $C_{\mathcal S}(Y)$ is the exact adjacent-cylinder capacity below $Y$, then

  ```math
  C_{\mathcal S}(Y)
  >\frac{
  \varepsilon_{n,u}\log2-r_{\mathrm{def}}/Y
  }{
  x_{\min}^{-1}-Y^{-1}
  }
  ```

  whenever the numerator is positive. A single violating $Y$ excludes that
  skeleton. No uniform deficit over all skeletons is proved.

- **Exact run-tail order-ideal optimization (AOP-R15).** — *Proved.* For
  fixed $(x,r_{\mathrm{def}},u)$, the `AOP-R9.1` profile objective is the weight of a Ferrers
  ideal with marginals

  ```math
  \omega_{j,m}(x)
  =3^{-(j+1)}
  \log\frac{x+3\cdot2^{j-1}m}
  {x+3\cdot2^{j-1}(m-1)},
  ```

  strictly decreasing in both $j$ and $m$. Threshold ideals are exactly the
  maximizers and every legal one-box local maximum is global. If $D>0$ and
  $x\ge6u$, the unique optimizer over all feasible run ranks is

  ```math
  (\min\{u,z\},u-\min\{u,z\}).
  ```

  Substitution gives the exact optimized `AOP-R9.1` row envelope; it does not
  by itself improve the registered period floor.

- **Counterfactual adjacent-cylinder matching gate (AOP-R16).** — *Proved as
  a necessary condition for a fixed skeleton's positive integral
  completion.* The exact adjacent cylinders and distinct local minima define
  a finite maximum-weight matching

  ```math
  \operatorname{MatchCap}_{x_\star}(\mathcal S).
  ```

  Only the first $r_{\mathrm{def}}$ members of each progression are needed,
  and every completion with minimum at least $x_\star$ satisfies
  $\log\Lambda_{n,u}\le\operatorname{MatchCap}_{x_\star}(\mathcal S)$.
  Strict failure excludes the skeleton without first observing exact closure.

- **Proper first-hit local-minimum CRT gate (AOP-R17).** — *Proved on the
  proper first-hit branch under the displayed $K$ threshold.* If

  ```math
  K<\frac{511}{3}\left(x_{\min}-\frac52\right),
  ```

  the first-hit endpoint is a local minimum. The prefix class modulo $D_K$
  and the difference of its two endpoint cylinders combine by CRT. The least
  positive combined lift must be smaller than the exact `AOP-R12.2`
  displacement bound; failure excludes that completion. The full-period
  zero-displacement branch is outside this result.

- **Homogeneous excursion-block compression (AOP-R18).** — *Proved.* With
  $y_i=x_i^{\mathrm{loc}}-1$, each excursion satisfies

  ```math
  2^{k+\ell}y_{i+1}
  =3^ky_i+2\cdot3^k-2^k(1+2^\ell).
  ```

  The forcing vanishes exactly at $(k,\ell)=(1,1)$. A block of $h$ such
  excursions gives $y_{i+h}=(3/4)^hy_i$ and exact congruences modulo $4^h$
  and $3^h$. The number of nonhomogeneous excursions is at most
  $(u-r_{\mathrm{def}})+(z-r_{\mathrm{def}})$.

- **Fixed-linear-scale independent-cylinder barrier (AOP-R19).** — *Proved
  for the independent-progression relaxation at fixed $x_\star=cu$ with
  $c\ge6$.* On
  closest positive rows, the `AB-R4` alphabet has optimizer profile
  $(z,u-z)$ and adjacent moduli at most $144$. An explicit injective matching
  has a positive asymptotic log-product while the row demand tends to zero.
  More generally, exponentially growing radius-$R$ moduli require
  $R=\Omega(\log(1/\varepsilon))$. This does not assert survival at an
  unknown actual cycle minimum.

- **Exact recurrence product telescoping (AOP-R20).** — *Proved.* Every
  contiguous excursion segment satisfies

  ```math
  \prod_{i=a}^{b-1}\left(1+\frac{c_i}{x_i^{\mathrm{loc}}}\right)
  =2^{\sum_{i=a}^{b-1}e_i}
  \frac{x_b^{\mathrm{loc}}}{x_a^{\mathrm{loc}}}.
  ```

  On the full skeleton, equality with $\Lambda_{n,u}$ is equivalent to exact
  recurrence closure.

- **Mechanical first-hit numerator and tiny-lift bound (AOP-R21).** —
  *Proved.* The coefficient-first-hit prefix has a mechanical numerator
  envelope $\mathcal M_K$, explicit bound
  $\mathcal M_K\le(319K+344)/1215$, exact defect stability, and—under cycle
  completion—the scale-free displacement/lift bound

  ```math
  0<e_{\mathrm{FH}}\le\mathcal M_K
  \frac{2^{\varepsilon_{n,u}-\varepsilon_{N,K}}-1}
  {2^{\varepsilon_{n,u}}-1}.
  ```

  The final inequality is strict when the complementary segment contains an
  odd step, equivalently $K<u$.

- **Closest-row record first-return reduction (AOP-R22).** — *Proved.* If
  the closest positive error at denominator $u$ is strictly smaller than all
  preceding denominator errors, the coefficient-first crossing occurs only
  at the full period. Rows with $\varepsilon_{n,u}\ge1$ instead have a proper
  first hit.

- **Two-block optimizer-language exclusion (AOP-R23).** — *Proved.* For the
  concentrated word $\mathsf B^b\mathsf A^a$, integer closure requires
  $D\mid9^b-8^b$. The verified Laurent lower bound therefore excludes every
  sufficiently large closest-row member of this two-block family.

- **Optimizer-language projective and swap laws (AOP-R24).** — *Proved.* The
  $\mathsf A/\mathsf B$ maps obey an exact cyclic projective balance and

  ```math
  (\mathsf B\circ\mathsf A)(x)
  -(\mathsf A\circ\mathsf B)(x)=\frac3{16}.
  ```

- **Optimizer excursion classification and transition compression
  (AOP-R25).** — *Proved for the `AOP-R15` optimizer profile; with a general
  unit-even-run extension.* The optimizer skeleton is exactly a cyclic word
  with $a=2z-u$ copies of $\mathsf A=(1,1)$ and $b=u-z$ copies of
  $\mathsf B=(2,1)$. If $\gcd(a,b)=1$, its primitive-necklace count is

  ```math
  \frac1z\binom za.
  ```

  The adjacent-cylinder matching functional depends only on the cyclic
  $\mathsf A/\mathsf B$ transition-block count $\tau_{\mathrm{tr}}$. More
  generally, when every even run
  has length one, it depends only on the directed odd-run transition matrix
  $(N_{k\ell})$.

- **Scale-aware bounded-cylinder matching loss (AOP-R26).** — *Proved for
  the independent-progression relaxation.* If $r_{\mathrm{def}}$ states occupy
  cylinders of modulus at most $M$, then

  ```math
  \operatorname{MatchCap}_{x_\star}(\mathcal S)
  \ge
  \sum_{i=1}^{r_{\mathrm{def}}}
  \log\left(1+\frac{c_i}{x_\star}\right)
  -\frac{Mr_{\mathrm{def}}^2}{x_\star^2}.
  ```

  Under $r_{\mathrm{def}}=\Theta(u)$ and
  $x_\star=\Theta(u/\varepsilon_{n,u})$, the displayed loss is
  $O(M\varepsilon_{n,u}^2)$. This does not assert matching survival at an
  unspecified actual cycle minimum.

- **Terminal-even first-hit classification (AOP-R27).** — *Proved for the
  proper coefficient-first-hit branch.* If a proper first hit consumes all
  $u$ odd steps and
  $\ell_{\mathrm{even}}=n-\lceil u\lambda_3\rceil$, then its suffix is all
  even and

  ```math
  e_{\mathrm{FH}}=(2^{\ell_{\mathrm{even}}}-1)x_{\min}.
  ```

  Every proper first hit on a closest positive row instead has $K<u$, so the
  `AOP-R21` tiny-lift upper bound is strict there.

- **Exact first-hit solution lattice and budget (AOP-R28).** — *Proved for
  coefficient-first-hit words; completion clauses use the proper cycle
  branch.* Every positive solution is uniquely

  ```math
  e_q=\operatorname{Lift}_K(w)+qD_K,
  \qquad
  x_q=x_{\max}^{\mathrm{FH}}(w)-q2^N.
  ```

  The affine equation is also the exact sum of mechanical defect, starting
  scale cost, and displacement cost. In particular,
  $x_{\max}^{\mathrm{FH}}(w)\le0$ excludes every positive start.

- **Verified-basin proper-first-hit denominator floor (AOP-R29).** —
  *Proved conditional on $x_{\min}\ge2^{71}$.* Directed logarithmic intervals
  and a Farey-neighbor argument give

  ```math
  0<\frac NK-\lambda_3<1.604202733164594\times10^{-22},
  \qquad
  K\ge72{,}057{,}431{,}991.
  ```

- **Exact optimizer quota matching (AOP-R30).** — *Proved for the
  `AOP-R25` optimizer profile.* The four adjacent cylinders split into two
  disjoint broad progressions with one nested narrow quota each. The exact
  matching optimum is obtained by a monotone insertion/deletion exchange in
  each broad family.

- **Optimizer block recurrence and transition floor (AOP-R31).** — *Proved
  for positive integral cyclic optimizer words; eventual exclusion uses the
  verified Laurent import.* Whole-block divisibility and recurrence give an
  explicit lower bound on $x_{\min}$ in terms of
  $\tau_{\mathrm{tr}}$. Every fixed transition count is eventually excluded,
  and every surviving family satisfies

  ```math
  \tau_{\mathrm{tr}}
  \ge
  \frac{\log u-2\log\log u-O(1)}{\log(\log_8 9)}
  =\Omega(\log u).
  ```

- **Critical optimizer matching and first-return scale (AOP-R32).** —
  *Proved for closest positive optimizer rows in the independent matching
  relaxation.* At $x_\star=\vartheta u/\varepsilon_{n,u}$ the universal
  first-order pair threshold is

  ```math
  \vartheta_{\mathrm{pair}}
  =\frac{\lambda_3+1}{9\log2}.
  ```

  A full coefficient first return has the strictly smaller leading ceiling

  ```math
  \limsup\frac{\varepsilon_{n,u}x_{\min}}u
  \le\frac1{6(\log2)^2}
  <\vartheta_{\mathrm{pair}}.
  ```

  Thus pair matching does not exclude the optimizer language at first order
  on the full-return scale; no actual orbit survival is asserted.

- **Maximal-run-face optimizer restoration (AOP-R33).** — *Proved on
  $b_1^{\mathrm{tail}}=z$ with $u-z\ge2$.* Strict discrete concavity makes
  $B^\star=(z,u-z,0,\ldots)$ the unique raw-envelope maximizer and gives the
  exact runner-up gap

  ```math
  \delta_X
  =2f_X(2)-f_X(1)-f_X(3).
  ```

  Therefore

  ```math
  \delta_{x_\star}>\frac{144z^2}{x_\star^2}
  ```

  keeps the independent-matching maximizer in $B^\star$ within that face.
  The separate `AOP-R34` comparison supplies the global extension.

- **Global raw-profile runner-up and optimizer restoration (AOP-R34).** —
  *Proved over all admissible run-tail profiles with $0<z<u$ and
  $u-z\ge2$.* Strict splitting monotonicity reduces the best cross-face
  competitor to rank $z-1$. With

  ```math
  \gamma_X:=2f_X(1)-f_X(2),
  ```

  its exact gap is $\gamma_X$ when $2z-u\ge2$ and
  $\delta_X+\gamma_X$ when $2z-u=1$, while

  ```math
  \gamma_X>\frac32\delta_X>\delta_X>0.
  ```

  Hence the global raw runner-up remains the maximal-face move
  $(2,2)\mapsto(1,3)$ with gap $\delta_X$, and

  ```math
  \delta_{x_\star}>\frac{144z^2}{x_\star^2}
  ```

  restores $B^\star$ against independent matching over the full admissible
  profile domain.

- **Exact optimizer windows and full-return root incompatibility
  (AOP-R35).** — *Proved for optimizer $\mathsf A/\mathsf B$ words; the root
  exclusion is conditional on a full coefficient first return.* A radius-$R$
  ordered word has one exact CRT cylinder of modulus

  ```math
  M_{h,w}
  =3^h2^{1+\sum_j(k_j+1)}
  \le18\cdot8^R,
  ```

  and independent window matching factors through its cyclic
  $(R+1)$-gram counts. At a full-first-return root, the preceding excursion
  is $\mathsf A$, the first is $\mathsf B$, and

  ```math
  x_{\min}\equiv43\pmod{48}.
  ```

  Exhausting the proper-prefix cylinders against

  ```math
  2^{71}\le x_{\min}\le
  \frac{319u+344}{1215(2^{\varepsilon_{n,u}}-1)}
  ```

  is an exact sub-recurrence incompatibility, distinct from full closure.
  At the critical optimizer scale below $\vartheta_{\mathrm{pair}}$, any
  excluding independent-window gate must have

  ```math
  R\ge\log_8(1/\varepsilon_{n,u})-O(1),
  ```

  hence $R=\Omega(\log u)$ along upper convergents; `AOP-R31` independently
  forces $\tau_{\mathrm{tr}}=\Omega(\log u)$ on every actual survivor.

- **Optimizer-restoration bootstrap and critical-window barrier
  (AOP-R36).** — *Proved for the independent matching relaxation.* The
  `AOP-R34` restoration condition applied at an integral full-return minimum
  requires

  ```math
  x_{\min}\ge1944z^2,
  \qquad
  u\varepsilon_{n,u}<0.0005694251315726\ldots+o(1).
  ```

  At $X=\theta u/\varepsilon_{n,u}$ and
  $M\varepsilon_{n,u}\to\mu$, the `AOP-R26` lower bound has critical value

  ```math
  \mu_{\mathrm{crit}}
  =\frac{(\lambda_3+1)^2}
  {324(\lambda_3-1)^2\log2}
  =0.08695247949914\ldots.
  ```

  Moreover, raw-gap restoration is asymptotically incompatible with a
  genuinely growing $M\asymp1/\varepsilon_{n,u}$ window. Matching
  maximization does not transfer the actual orbit profile.

- **Balanced ballot-prefix persistence (AOP-R37).** — *Proved for the
  relaxed optimizer full-return prefix language, subject to content quotas.*
  With

  ```math
  \rho=\frac{\log(4/3)}{\log(3/2)},
  \qquad q_j=\lceil\rho j\rceil,
  ```

  the balanced proper prefix is root-minimal and has exact modulus

  ```math
  M_R^{\mathrm{bal}}=6\cdot4^R2^{\lceil\rho R\rceil}.
  ```

  Interval-length persistence forces every all-miss theorem on a broad
  full-return family to use
  $R=\Omega(\log(u/\varepsilon_{n,u}))$.

- **Deep-tail mass and mechanical-defect coupling (AOP-R38).** — *Proved
  globally for admissible profiles; the defect bridge assumes a full
  coefficient first return.* For $S(B)=\sum_{j\ge3}B_j$,

  ```math
  E_X(B^\star)-E_X(B)\ge S(B)\delta_X,
  \qquad
  S(B)<12\Delta_u^{\mathrm{mech}}(w).
  ```

  Equality in the envelope bound is attained by
  $B^{(S)}=(z,b-S,S,0,\ldots)$ exactly for
  $0\le S\le\lfloor b/2\rfloor$. The exact return budget then gains the
  subtraction $S(B)/12$.

- **Relative matching stability on sharp depth faces (AOP-R39).** — *Proved
  for the independent adjacent-cylinder relaxation on
  $B^{(S)}$, $1\le S\le\lfloor b/2\rfloor$.* Every depth-$S$ skeleton can be
  changed into an optimizer skeleton with

  ```math
  \operatorname{MatchCap}_X(\mathcal S^\star)
  -\operatorname{MatchCap}_X(\mathcal S)
  \ge S\left(\delta_X-\frac{320z}{X^2}\right).
  ```

  Thus optimizer max-capacity wins on these faces when
  $X>(4320+o(1))z$. No actual root or recurrence is transported.

- **Proper-first-hit delay-magnitude cone (AOP-R40).** — *Proved for every
  coefficient-first-hit word.* If $D_{\max}=\max_jd_j$, then

  ```math
  \Delta_K^{\mathrm{mech}}(w)
  >\frac{D_{\max}-1+2^{-D_{\max}}}{6},
  \qquad
  D_{\max}<6\Delta_K^{\mathrm{mech}}(w)+1.
  ```

  Substitution in the exact first-hit budget gives the corresponding
  lift-dependent delay ceiling.

- **One-even ballot cylinders and pressure (AOP-R41).** — *Proved on the
  maximal-run one-even face.* For arbitrary odd-run lengths $k_i\ge1$,
  coefficient ballot implies exact excursion-boundary root order, and the
  disjoint radius-$R$ cylinder density satisfies

  ```math
  \frac{11}{216\cdot3^h2^{R+1}}
  \le Z_R(h)\le\frac1{3^h2^{R+1}},
  \qquad
  \lim_{R\to\infty}Z_R(h)^{1/R}=\frac12.
  ```

  This is a natural-density statement, not pointwise persistence in a fixed
  return interval.

- **Ballot-prefix completion and defect-efficient rejoining (AOP-R42).** —
  *Proved for strict upper-record rows on the maximal-run one-even face.* A
  prefix with $R$ excursions and $K$ odd steps extends to the declared row
  whenever

  ```math
  q_2=b+R-K\ge0,
  \qquad
  q_1=a+K-2R\ge0.
  ```

  If $D=\lfloor\beta_3K\rfloor-R$ and $K+3D<u$, it also admits a mechanical
  rejoining with

  ```math
  \Delta_u^{\mathrm{mech}}
  \le\frac K3+D
  \le\left(\frac13+\beta_3\right)K.
  ```

- **Linear-depth dominance and the length-four transition (AOP-R43).** —
  *Proved for the natural cylinder measure of AOP-R41.* Pressure-dominant
  prefixes have $S_R/R\to1/2$, while every $S_R=o(R)$ hierarchy has relative
  exponential rate at most

  ```math
  2q_\star=0.558581777909023\ldots<1.
  ```

  The alphabet $1\le k\le4$ is the smallest bounded one with negative
  coefficient-debt drift and

  ```math
  Z_R^{(\le4)}(h)
  =\Theta_h\!\left((15/32)^R\right).
  ```

### 1.2n Tractability boundary

Source:
[`tractability-boundary-results.md`](integer-admissibility/certificate-closure/tractability-boundary/results/tractability-boundary-results.md).

- **Exact order-ideal specialization of the legal flat-core language
  (TB-R1).** — *Proved on positive coprime rows with $0<z<u$ and $D>1$.*
  If $P_{u,z}$ is the rational-Catalan gap poset and

  ```math
  \mathscr H_{P_{u,z}}(\mathbf T)
  =\sum_{I\in J(P_{u,z})}\prod_{g\in I}T_g,
  ```

  then the complete flat-core enumerator is exactly

  ```math
  \mathcal E^{\mathrm{flat}}_{u,z}(\mathbf Z)
  =\mathbf Z^1\mathscr H_{P_{u,z}}
  \left(T_g=\mathbf Z^{(\alpha-1)\alpha^g}\right).
  ```

  Its identity coefficient is the legal flat-core zero count. The enumerator
  is theorem-local; only its identity coefficient is identified with the
  canonical mask zero fiber.

- **Connected-poset irreducibility (TB-R2).** — *Proved for every nonempty
  finite poset.* Its multivariate order-ideal polynomial is irreducible over
  $\mathbb Z$ exactly when its undirected Hasse graph is connected. The
  rational-Catalan gap poset is connected, so its complete unspecialized legal
  polynomial is irreducible. This does not control factorization after
  arithmetic specialization.

- **Maximal-ideal obstruction to the canonical norm separator (TB-R3).** —
  *Proved on positive coprime rows with $0<z<u$ and $D>1$; repayment
  divisibility imports RBN-R7.* For the coordinatewise maximal legal ideal,

  ```math
  \mathfrak N_u(W_{L_{\max}})
  =2^{z-1}(2^z-1)^{u-1}>D.
  ```

  Hence the canonical determinant/resultant norm cannot satisfy the all-legal
  strict bound required by the declared Archimedean separator. No other norm
  or independently reduced subclass is excluded.

- **Infinite nonlegal interval kernels (TB-R4).** — *Proved on positive
  coprime rows with $D>1$.* If
  $r=\operatorname{ord}_{(\mathbb Z/D\mathbb Z)^\times}(\alpha)$ and
  $a=kr-n>0$, then

  ```math
  C_a(Y)=1-Y^a+Y^{a+z},
  \qquad C_a(\alpha)=0.
  ```

  These infinitely many kernels have coefficients in $\{-1,0,1\}$,
  $C_a(0)=C_a(1)=1$, and one-interval gap support, but all violate semimodule
  $z$-predecessor closure. They are not legal counterexamples.

- **Full-Apéry complementary-resultant gate (TB-R5).** — *Proved on positive
  coprime rows with $0<z<u$ and $D>1$.* For the $u$-Apéry polynomial $A_L$,
  both resultants

  ```math
  R_2^{\mathrm{Ap}}=|\operatorname{Res}(2Y^u-1,A_L)|,
  \qquad
  R_3^{\mathrm{Ap}}=|\operatorname{Res}(3Y^z-2,A_L)|
  ```

  are nonzero, and admissibility implies that $D$ divides both and their gcd.
  This extends the complementary two-Knight resultant interface to the full
  Apéry language.

- **Canonical Apéry diagonal/off-diagonal decomposition (TB-R6).** — *Proved
  on positive coprime rows with $0<z<u$ and $D>1$, including row primes
  dividing $uz$.* The capped paired-resultant factor has the exact canonical
  decomposition

  ```math
  H_{\mathrm{pair}}^{\mathrm{Ap}}
  =
  H_{\mathrm{diag}}^{\mathrm{Ap}}
  H_{\mathrm{off}}^{\mathrm{Ap}},
  \qquad
  H_{\mathrm{diag}}^{\mathrm{Ap}}
  =
  \gcd(D,A_L(\alpha)).
  ```

  Root-label recovery yields the original triple-intersection quotient. The
  prime-power refinement separates distinguished depth, off-root length, and
  one-sided ramified thickness, and reduces the remaining scalar-resultant
  target to a global no-complete-split-cover assertion.

- **Exact legal split-root saturation witnesses (TB-R7).** — *Proved by two
  nonzero primitive legal profiles.* At $(u,z,p)=(10,9,17)$ with
  $p\nmid uz$, and at $(u,z,p)=(11,10,5)$ with $p\mid z$, one has

  ```math
  d_p^{\mathrm{Ap}}(L)=0,
  \qquad
  s_p^{\mathrm{off}}(L)=1=v_p(D).
  ```

  Thus a complete prime component of the two-resultant gcd can be supplied
  off-diagonally while the distinguished endpoint is nonzero. This falsifies
  the local resultant separator on the legal primitive domain but does not
  falsify the global $D\nmid G_{\cap}^{\mathrm{Ap}}$ target.

- **Minimal-layer sparse resultant--Parseval bound (`TB-R8`).** — *Proved on
  every positive coprime row for nonempty ideals supported on
  $\{1,\ldots,z-1\}$.* If such an ideal has $c$ ordinary runs, flat-core
  degree $d_X$, and weighted square average $\operatorname{SqAv}_u(X)$,
  then a zero forces

  ```math
  D\le2^{d_X}\operatorname{SqAv}_u(X)^{u/2}
  <2^{d_X}(2c+1)^{u/2}.
  ```

  Hence $D\ge2^z3^{u/2}$ excludes a one-run minimal-layer zero. The coarse
  $C$-run form is vacuous for every $C\ge2$ because its threshold exceeds
  $2^n>D$; the sharper object-dependent inequality remains valid for all
  $c$. No theorem transports an arbitrary zero ideal into this family.

### 1.2o Catalan cofactor avoidance

Source:
[`catalan-cofactor-avoidance-results.md`](integer-admissibility/direct-exclusion/catalan-cofactor-avoidance/results/catalan-cofactor-avoidance-results.md).

- **Positive lift and complete $z=u-1$ exclusion (CCA-R1).** — *Proved for
  every integer $u\ge3$ and every legal profile on the primitive row
  $(n,u)=(2u-1,u)$.* With

  ```math
  \mathcal B_u(L)
  =\sum_{r=0}^{u-1}3^r2^{2u-2-2r-h_r},
  ```

  one has

  ```math
  2^{2u-2}A_L(3/4)\equiv\mathcal B_u(L)\pmod D,
  ```

  while $\mathcal B_u(L)$ is odd and congruent to $1$ modulo $3$. For
  $u\ge4$, $0<\mathcal B_u(L)<4D$, so the only possible quotient levels
  $D,2D,3D$ are impossible; the two $u=3$ lifts are checked directly. Thus
  $A_L(3/4)\not\equiv0\pmod D$ for every legal $L$. Hence this entire infinite
  row family contains no positive integer cycle.

- **Bounded-multiple separator (CCA-R2).** — *Proved as an abstract arithmetic
  lemma.* If $D\mid N$, $0<N<KD$, and every level $kD$ with $1\le k<K$ is
  excluded modulo an auxiliary modulus, then the endpoint is excluded. This
  strictly weakens the need for an all-legal $N<D$ separator.

- **Plane-tree language and integral near-kernel (CCA-R3).** — *Proved on
  $z=u-1$.* The legal heights give exactly the Łukasiewicz outdegree words of
  rooted plane trees on $u$ vertices, hence $C_{u-1}$ profiles. Their positive
  weights satisfy

  ```math
  2^{\delta_r+1}b_{r+1}=3b_r,
  \qquad
  2b_0-3b_{u-1}=D.
  ```

- **Diagonal-free cyclotomic support decomposition (CCA-R4).** — *Proved for
  squarefree $D$ on $z=u-1$, including primes dividing $u(u-1)$.* The
  distinguished root is removed exactly, giving nonzero cyclotomic resultants
  $\Omega_2,\Omega_3$ and

  ```math
  H_{\mathrm{diag}}^{\mathrm{Ap}}
  =\gcd(D,\mathcal B_u),
  \qquad
  H_{\mathrm{pair}}^{\mathrm{Ap}}
  =\gcd(D,\mathcal B_u\Omega_\cap).
  ```

- **Injective two-adic lift decoder and exact extremes (CCA-R5).** — *Proved
  on $z=u-1$.* Successive least two-adic valuations uniquely recover every
  legal height from $\mathcal B_u(L)$. The exact lift range is

  ```math
  4^{u-1}+3^u-3\cdot2^{u-1}
  \le\mathcal B_u(L)\le
  4^u-3^u.
  ```

- **Finite quotient levels and generalized Collatz decoder
  (CCA-R6--CCA-R7).** — *Proved for squarefree complete paired signatures,
  with the displayed residual-legality conditions for the converse.* If $m$
  is the off-prime product, then

  ```math
  \mathcal B_u(L)=\frac{kD}{m},
  \qquad
  k\text{ odd},
  \qquad
  k\equiv2m\pmod3,
  \qquad
  \gcd(k,m)=1.
  ```

  Each candidate level has at most one legal profile and is decoded by
  $a_{r-1}=3a_r+m2^{v_2(a_r)}$; its odd parts obey the exact map
  $\tau_m(q)=(3q+m)/2^{v_2(3q+m)}$.

- **Single-$5$ off-signature exclusion (CCA-R8).** — *Proved for squarefree
  $D$, $u\ge7$, and complete paired covers with exact off-prime set
  $\{5\}$.* Quotient bounds and congruences force
  $\mathcal B_u(L)=7D/5$, but the $\tau_5$ orbit of $7$ enters
  $19\to31\to49\to19$ and never reaches the required endpoint odd part $3$.
  Therefore this signature cannot give a complete false resultant cover.

- **Strict-record height lift and least-state root (CCA-R9).** — *Proved for
  coprime strict upper-record rows in the positive binary-increment strip.*
  Every legal bridge satisfies

  ```math
  j_t=\lfloor t\lambda_3\rfloor-L_t,
  \qquad
  \rho(L)=3^{u-1}\sum_{t=0}^{u-1}
  2^{-L_t-\{t\lambda_3\}}.
  ```

  Under integer admissibility, the canonical bridge root is the unique least
  state: $x_t>x_0=x_{\min}$ for $1\le t<u$. The resulting loss equation is
  the bridge-height form of the existing AOP full-return identity.

- **Coprime mechanical envelope and near-critical row restriction
  (CCA-R10).** — *Proved; the cycle-facing restriction is conditional on the
  imported verified basin below $2^{71}$ and the proved zero-bridge
  exclusion.* With
  $\operatorname{Geom}_u^{(-)}=[2(1-2^{-1/u})]^{-1}$,

  ```math
  \frac{\operatorname{Geom}_u^{(-)}}{3(\Lambda_{n,u}-1)}
  \le m_{\mathrm{mech}}(n,u)
  <\frac{\Lambda_{n,u}}
  {6(1-2^{-1/u})(\Lambda_{n,u}-1)}.
  ```

  Thus a hypothetical cycle requires

  ```math
  \varepsilon_{n,u}
  <-\log_2\!\left(
  1-\frac1{6\cdot2^{71}(1-2^{-1/u})}
  \right)
  ```

  whenever the denominator parameter exceeds one.

- **First surviving record-row state and low-height bounds (CCA-R11).** —
  *Proved for
  $(n,u)=(217976794617,137528045312)$, conditional on the verified basin; the
  first-survivor designation imports `IA-R9.0`, and the support refinement
  also imports `SDP-R18l`.* The prior upper-record denominator
  $72{,}057{,}431{,}991$ is below the imported odd-period floor. Every
  hypothetical cycle on this row satisfies

  ```math
  2^{71}\le x_{\min}
  <3.67977804856259\times10^{22}<2^{75},
  ```

  and its bridge obeys

  ```math
  |\{t:L_t\le3\}|\ge176343262,
  \qquad
  |\{t:L_t\le4\}|\ge3370832656.
  ```

- **Canonical prefix-cut lifts decode actual states (CCA-R12).** — *Proved
  for every positive integer-admissible rooted word.* For the canonical
  length-$N$, weight-$K$ wrap lift,

  ```math
  \operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)
  =\frac{3^K\rho(w)+D\rho(w_{<N})}{2^N},
  \qquad
  \frac{\operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)}D=x_N.
  ```

  Thus this natural positive single-cut family cannot yield a quotient below
  the actual cycle-state scale.

- **Legal cap tail bound and dyadic lattice (CCA-R13).** — *Proved on strict
  upper-record rows.* Canonical truncation $L^{[B]}_t=\min\{L_t,B\}$ is legal,
  and its correction satisfies

  ```math
  0\le\frac{\rho(L^{[B]})-\rho(L)}D
  <2^{-B}m_{\mathrm{mech}}(n,u),
  \qquad
  2^{\lceil(B+1)u/z\rceil}
  \mid\rho(L^{[B]})-\rho(L).
  ```

  When the upper bound is below one, the correction is exactly the least
  residue $[\rho(L^{[B]})]_D$. On the CCA-R11 row at $B=80$, it lies in
  $2^{139}\mathbb Z_{\ge0}\cap[0,0.030439D)$.

- **Seventy-six-phase least-state decoder (CCA-R14).** — *Proved for the
  CCA-R11 row, conditional on integer admissibility.* Since the height-$43$
  cutoff begins at phase $76$,

  ```math
  x_{\min}
  =\left[
  -\sum_{t=0}^{75}
  2^{t+U_t-L_t}3^{-t-1}
  \right]_{2^{76}}.
  ```

  The first $76$ temporal heights therefore determine the entire least state;
  this is an exact necessary decoder, not an exclusion of all compatible
  prefixes.

### 1.2p Cross-row structure

Source:
[`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Shared-factor order foliation and prime-power spectrum (`XRS-R1`).** —
  *Proved for a primitive base row, every determinant divisor $M>1$, and an
  arbitrary second row.* With $\gamma_{1,M}$ the reduced canonical Knight
  unit,

  ```math
  M\mid D_2
  \iff
  \operatorname{ord}_M(\gamma_{1,M})
  \mid\operatorname{rdet}_{12}.
  ```

  Applying the criterion modulo every $p^{e'}\parallel D_1$ gives the exact
  valuation of $\gcd(D_1,D_2)$, including repeated prime powers.

- **Small-row-determinant torsion firewall (`XRS-R1a`).** — *Proved for
  arbitrary positive rows with nonzero row determinant.* One has

  ```math
  \gcd(D_1,D_2)
  \mid
  \gcd\left(
  2^{|\operatorname{rdet}_{12}|}-1,
  3^{|\operatorname{rdet}_{12}|}-1
  \right).
  ```

  Absolute row determinant one, two, or three therefore forces coprime
  obstruction moduli. A determinant-one pair and its mediant have pairwise
  coprime moduli, so their cyclic obstruction groups admit no nonzero
  homomorphisms between them. More generally, every homomorphism satisfies

  ```math
  |\operatorname{im}f|
  \le\gcd(D_1,D_2)
  <2^{|\operatorname{rdet}_{12}|}.
  ```

- **Shared-modulus Knight-unit transport (`XRS-R2`).** — *Proved for two
  primitive rows sharing $M>1$.* Their reduced Knight units satisfy

  ```math
  \gamma_{2,M}=\gamma_{1,M}^{\operatorname{pow}_{12}},
  \qquad
  \gcd\left(
  \operatorname{pow}_{12},\operatorname{ord}_M(\gamma_{1,M})
  \right)=1.
  ```

  Thus the local evaluation points differ by a power automorphism of the
  shared cyclic Knight subgroup. Congruent row coordinates modulo its order
  give identical local units.

- **Scalar affine-cocycle rigidity (`XRS-R3`).** — *Proved for every
  integer-valued scalar binary-word cocycle with the affine numerator
  concatenation law.* If its letter values are $c_0,c_1$, then

  ```math
  \operatorname{coc}(w)
  =c_0D_w+(c_0+c_1)\rho(w).
  ```

  Ordinary additive word invariants depend only on the two letter counts.
  The theorem does not classify nonlinear, vector-valued, state-dependent,
  or multiword observables.

- **Ambient semigroup and cell-weight map rigidity (`XRS-R4`).** — *Proved
  for additive ambient maps intertwining primitive generator pairs and for
  affine weight maps on an affinely spanning cell domain.* The former is the
  identity, up to an explicitly interchanged generator convention. The
  latter has identity linear part, so no nonidentity Farey shear preserves
  every positive cell weight up to one row-global monomial. Arbitrary maps
  between finite gap sets and degenerate cell domains are outside scope.

- **Identical-determinant LTE separation (`XRS-R5`).** — *Proved
  conditionally for distinct equal-determinant rows ordered by
  $n_1>n_2>1$.* With
  $\ell=n_1-n_2$ and $k=u_1-u_2$,

  ```math
  n_2=2+\nu_2(k),
  \qquad
  u_2=1+\nu_3(\ell),
  ```

  where $k$ and $\ell$ are even. Hence
  $2^{n_2-2}\parallel k$ and $3^{u_2-1}\parallel\ell$. The theorem does not
  assert that a distinct equal-determinant pair exists.

- **Intrinsic stabilizer and primitive legal-core transport (`XRS-R6`).** —
  *Proved for every fixed normalized cofinite semimodule in the positive
  coprime-row domain.* Its intrinsic stabilizer is cofinite:

  ```math
  [\operatorname{cond}(\Delta),\infty)
  \subseteq\operatorname{Stab}(\Delta).
  ```

  A positive Bézout direction
  $A_{\mathrm{tr}}u-B_{\mathrm{tr}}z=1$ gives an explicit infinite linear
  family of primitive rows on which the same gap set and flat-core polynomial
  are legal.

- **Inherited local flat-core zero transport (`XRS-R7`).** — *Proved for a
  legal core on a positive coprime base row, every determinant divisor
  $M>1$, and every local zero modulo $M$.* Taking the transport stride to be
  $\operatorname{ord}_M(\gamma_{0,M})$ gives infinitely many primitive rows
  satisfying

  ```math
  M\mid D_j,
  \qquad
  \gamma_{j,M}=\gamma_{0,M},
  \qquad
  C_\Delta(\gamma_{j,M}^{-1})=0\pmod M.
  ```

  This transports only the inherited local zero, not full closure or a cycle.

- **Fixed-core full-admissibility finiteness (`XRS-R8`).** — *Proved for
  every fixed nonempty finite gap set in the positive coprime domain.* On
  every sufficiently large row where the core is legal,

  ```math
  L_r^{\mathrm K}=\mathbf1_{\{r\in I_\Delta\}},
  \qquad
  \operatorname{ht}(L)=1,
  \qquad
  \operatorname{plat}_{\mathrm K}(L)\le2|I_\Delta|+1.
  ```

  Coprime-word primitivity and the unit-free `IA-R8.0` plateau floor imply
  that the fixed core is fully integer-admissible on only finitely many
  positive coprime rows.

- **Old-modulus persistence and eventual cofactor failure (`XRS-R9`).** —
  *Proved conditional on one fully admissible nontrivial base core.* Along
  the inherited-$D_0$ family, the full old modulus remains a local zero, but
  for every sufficiently large index

  ```math
  \frac{D_j}{D_0}
  \nmid
  \frac{C_\Delta(\widetilde\alpha_j)}{D_0}.
  ```

  No coprimality between the old determinant and new cofactor is assumed.
  The theorem is existential and does not identify an obstructing prime.

- **Fixed-core complementary-resultant recurrence gate (`XRS-R10`).** —
  *Proved for every fixed flat core on every positive coprime row where it is
  legal.* Full closure implies divisibility of both
  $\operatorname{Res}(C,2Y^U-1)$ and
  $\operatorname{Res}(C,3Y^Z-2)$ by $D$. Beyond $U,Z>\deg C$ they are
  nonzero, so

  ```math
  D\le
  \gcd\left(
  |\operatorname{CRes}_2(C;U)|,
  |\operatorname{CRes}_3(C;Z)|
  \right).
  ```

  Each resultant is an integer linear-recurrence sequence of order at most
  $2^{\deg C}$. This fixed-core gate is distinct from the row-varying
  full-Apéry gate `TB-R5`; both admit split-root contamination.

- **Congruence-preserving binary exponential row family (`XRS-R11`).** —
  *Proved for the primitive family in `XRS-R6`.* Its determinants satisfy

  ```math
  D_j
  =2^n\operatorname{base}_{2,\mathrm{tr}}^j
  -3^u\operatorname{base}_{3,\mathrm{tr}}^j,
  \qquad
  \operatorname{base}_{2,\mathrm{tr}}
  >\operatorname{base}_{3,\mathrm{tr}}>0,
  ```

  and the associated nondegenerate order-two recurrence. When the stride is
  a local Knight order, the family simultaneously retains the corresponding
  local zero. No primitive-divisor, recurrence-gcd, or eventual fresh-prime
  theorem is included.

- **Farey one-jump ordering and linear-stride collapse (`XRS-R12`).** —
  *Proved for every legal profile on a positive determinant-one Farey child
  with upper and lower parents of opposite row-error sign.* Its scaled
  rational orbit satisfies

  ```math
  \widetilde x_0
  <\widetilde x_1
  <\cdots
  <\widetilde x_{u-1}
  <2\widetilde x_0.
  ```

  Under integer admissibility, the positive gap vector is exactly the
  canonical dense boundary repayment $\beta_{Q_L^{\mathrm K}}^{(2)}$.
  Every same-orientation linear $d$-stride difference factors through this
  determinant-one vector by the geometric factorization of $X^d-1$.

- **Positive Farey seam defect and coupled parent system (`XRS-R13`).** —
  *Proved for every legal profile in the determinant-one Farey domain; the
  odd-integer clause assumes integer admissibility.* With

  ```math
  H_{\mathrm{seam}}:=L_{u_{\mathrm{up}}},
  \qquad
  \operatorname{fdef}(L)
  :=2^{H_{\mathrm{seam}}+1}x-y,
  ```

  the defect is positive and satisfies two exact upper/lower parent affine
  equations. Their coefficient matrix has determinant $D$ and Smith form
  $\operatorname{diag}(1,D)$, so the coordinates retain exactly one additive
  obstruction.

- **Farey seam interval (`XRS-R14`).** — *Proved in the `XRS-R13` domain.*
  The defect obeys

  ```math
  2^{H_{\mathrm{seam}}+1}
  \frac{|D_{\mathrm{low}}|}{3^{u_{\mathrm{low}}}}x
  <\operatorname{fdef}(L)
  <2^{H_{\mathrm{seam}}+1}
  \frac{D_{\mathrm{up}}}{2^{n_{\mathrm{up}}}}x,
  ```

  and the exact interval width is
  $2^{H_{\mathrm{seam}}+1}xD/
  (2^{n_{\mathrm{up}}}3^{u_{\mathrm{low}}})$.

- **Simultaneous least representatives in coprime parent moduli
  (`XRS-R15`).** — *Proved for integer-admissible Farey-child profiles under
  the displayed state-size condition.* If

  ```math
  x<2^{\ell_{\mathrm{pre}}}
  \min\left\{1,
  \frac{|D_{\mathrm{low}}|}{D_{\mathrm{up}}}
  \right\},
  ```

  then the seam defect is simultaneously the least positive representative
  of its independently defined residue classes modulo the coprime parent
  moduli $D_{\mathrm{up}}$ and $|D_{\mathrm{low}}|$.

- **First-surviving record-row defect and completion firewall (`XRS-R16`).**
  — *Proved for the displayed record row; cycle-facing conclusions import
  `CCA-R9`'s canonical-root identification and the same verified basin as
  `CCA-R11`.* The normalized seam defect lies
  strictly between $4.61223522489\times10^{-12}$ and
  $5.51089009577\times10^{-12}$. The lower-parent least-representative
  threshold exceeds $2^{61{,}617{,}571{,}399}$, so `CCA-R11` makes the two
  parent least lifts automatic for a hypothetical cycle. Appending all
  missing seam zeros is nonintegral because the defect is odd. Separately,
  the maximal legal bridge has defect/state ratio greater than
  $2^{42{,}150{,}895{,}575}$, disproving contraction from legality alone but
  not from closure.

- **Coupled least-lift closure normal form (`XRS-R17`).** — *Proved as an
  exact equivalence for legal profiles on the first-surviving record row.* A
  fixed profile is integer-admissible exactly when its two parent least
  residues are the same positive odd integer and the two parent formulas
  reconstruct the same positive integer state. This is a reorganization of
  the original child endpoint, not a second obstruction or an exclusion; it
  is distinct from the same-row inverse-top seam normal form `APS-R23`.

- **Fixed Bézout-ray rational evaluation and core capacity (`XRS-R18`).** —
  *Proved for fixed positive rays $aU-bZ=1$ and the stated signed-polynomial
  or legal-core classes.* With
  $s=2^{a+b}$ and $\vartheta=3^b/s$, the inverse Knight unit equals
  $\vartheta$ modulo every row determinant. A nonzero
  $\{-1,0,1\}$ polynomial of occupied span $\ell$ has a nonzero coverage
  integer satisfying

  ```math
  0<|\operatorname{RayInt}_{a,b}(P)|
  <\frac{s^\ell}{1-\vartheta}.
  ```

  Modular vanishing forces this integer to be divisible by $D$ and hence
  forces
  $\ell>\log_2(D(1-\vartheta))/(a+b)$. For a fixed flat core,

  ```math
  \gcd(D_j,C_\Delta(\widetilde\alpha_j))
  =
  \gcd(D_j,\operatorname{RayInt}_{a,b}(C_\Delta)),
  ```

  so its uncovered cofactor tends to infinity. Every moving core of degree
  $o(U_j)$ is eventually nonzero on the fixed ray; row-scale moving cores
  remain open.

  Named proved subresults are the signed-polynomial span gate
  (`XRS-R18a`), collision-span injectivity (`XRS-R18b`), and exact
  fixed-core coverage with moving-core capacity (`XRS-R18c`).

- **Exact temporal-block attainable channels (`XRS-R19`).** — *Proved for
  contiguous blocks of a fixed positive coprime lower-mechanical bridge.*
  Absolute cut, endpoint heights, and the exact attainable numerator set form
  a sufficient composition state:

  ```math
  \operatorname{AttNum}_{B_1B_2}(h_0,h_2)
  =\bigcup_{h_1}
  \left(
  3^{u(B_2)}\operatorname{AttNum}_{B_1}(h_0,h_1)
  +2^{n(B_1;h_0,h_1)}\operatorname{AttNum}_{B_2}(h_1,h_2)
  \right).
  ```

  The same identity holds for target-centered attainable defect sets. This
  opens exact dynamic propagation for an audited temporal/Farey cut, but does
  not identify every two-dimensional Farey seam with such a cut. Named
  subresults are exact boundary-height composition (`XRS-R19a`) and the
  sufficient-state/relaxation-witness boundary (`XRS-R19b`).

- **Exact one-seam displacement trace (`XRS-R20`).** — *Proved for binary
  word cuts and typed contiguous temporal-block channels with integer target
  state.* If $W=UV$, then zero defect is equivalent to the exact integral
  displacement identity

  ```math
  \frac{\operatorname{Def}_x(U)}{2^{|U|}}
  =-\frac{\operatorname{Def}_x(V)}{3^{|V|_1}}
  =\operatorname{Disp}_x(U)\in\mathbb Z.
  ```

  Exact channel closure is intersection of the normalized forward and
  backward displacement traces. The quotient trace is the coarsest one-sided
  summary preserving zero matching against arbitrary finite partners, and
  parity reconstruction makes the fixed-length, fixed-weight forward trace
  empty or singleton. A hypothetical integer zero has the exact cyclic
  prefix/suffix displacement field of `XRS-R20e`; this is derived from the
  same orbit states, not a second obstruction.

- **Unbounded two-phase backward-trace multiplicity (`XRS-R21`).** — *Proved
  for every two-phase temporal suffix channel of `XRS-R19`, with an embedded
  positive coprime-row witness.* For increments $a_s,a_{s+1}\in\{0,1\}$ and
  endpoint heights $(h,0)$, the legal interior heights $L_{s+1}=6q$ give

  ```math
  \rho(V_q)=3+2^{1+a_s+h-6q}
  \equiv3+2^{1+a_s+h}\pmod9.
  ```

  Hence, for the corresponding target congruence class,

  ```math
  |\operatorname{BackTrace}_h(x)|
  \ge\left\lfloor\frac{h+a_s}{6}\right\rfloor+1.
  ```

  Universal singleton and height-independent bounded-multiplicity models are
  therefore false. The positive coprime family
  $(n,u,z)=(2H+5,H+3,H+2)$ embeds attainable seams with $h=H$; at
  $(15,8,7)$, $\{209,223\}\subseteq\operatorname{BackTrace}_5(4)$.
  Cycle activation and simultaneous multiseam compatibility remain open.

- **Canonical physical-cut product factorization (`XRS-R22`).** — *Proved
  for every positive coprime legal row and physical cut $1\le j<n$.* If a
  cut prefix has weight $r$, canonical legality factors independently across
  the cut:

  ```math
  \operatorname{CanWord}_{u,z}
  =\bigsqcup_r
  \mathcal P_{j,r}^{\mathrm{can}}
  \mathcal S_{j,r}^{\mathrm{can}}.
  ```

  Hence the exact legal-continuation type is $\tau_j(P)=|P|_1$, all incidence
  rows within a type agree, and

  ```math
  \operatorname{LangComp}(n,u)=0,
  \qquad
  \operatorname{AnchorAmb}(n,u)=\operatorname{JointComp}(n,u).
  ```

  The full-$D$ anchor has an exact local recurrence, and every canonical
  endpoint count is the prefix-anchor/suffix-residue convolution

  ```math
  N_{\mathrm{can},D}(\zeta)
  =\sum_{r,a}A_{j,r}(a)B_{j,r}([\zeta-a]_D).
  ```

  In particular,
  $N_{\rho,D}^{\mathrm{root}}(0)=nN_{\mathrm{can},D}(0)$. Thus the remaining
  cut obstruction is target-anchor correlation, not legal-language
  complexity.

- **Exact target-state reconstruction firewall (`XRS-R23`).** — *Proved for
  arbitrary binary blocks with integer endpoint states; the cyclic
  specialization applies to positive integral full-$D$ zeros.* If a block
  $B$ has length $m$, weight $k$, and $T_B(y)=y'$, then

  ```math
  \rho(B)=2^my'-3^ky,
  ```

  so fixed $(m,k,y,y')$ determine at most one block. For a zero with
  $y_j=x+\operatorname{Disp}_j(w;x)$, parity and the exact recurrence

  ```math
  b_j=[y_j]_2,
  \qquad
  2y_{j+1}=3^{b_j}y_j+b_j
  ```

  reconstruct the complete word. Exact displacement or seam-endpoint state
  is therefore information-complete, not a smaller multiseam obstruction.

- **Cut-correlation invariance and target-phase firewall (`XRS-R24`).** —
  *Proved for every physical cut in the positive coprime legal-row context;
  the translation clause is ambient and does not assert canonical
  realizability of shifts.* The exact anchor correlation

  ```math
  \operatorname{CutCorr}_j(\zeta)
  :=\sum_{r,a}A_{j,r}(a)B_{j,r}([\zeta-a]_D)
  ```

  satisfies

  ```math
  \operatorname{CutCorr}_j(\zeta)
  =N_{\mathrm{can},D}(\zeta)
  =\operatorname{CutCorr}_k(\zeta)
  ```

  at all cuts. Since
  $N_{\rho,D}^{\mathrm{root}}(0)=nN_{\mathrm{can},D}(0)$, the D1 inequality
  $N_{\rho,D}^{\mathrm{root}}(0)<n$ is exactly zero-fiber emptiness. Scalar
  recutting repeats the endpoint count, and on a zero-free row every
  zero-target relation is empty, forcing $\operatorname{TgtComp}_0=0$. For
  arbitrary nonzero nonnegative cyclic arrays, translating one factor
  preserves its support size, collision data, entropy, and Fourier magnitudes
  while moving the labeled correlation. Support cardinalities can force a hit
  when their sum exceeds $D$, but cannot force exclusion. The actual D1
  residue is therefore an independently derived absolute-phase theorem for
  the canonical factors.

- **Localized canonical alignment exclusion (`XRS-R25`).** — *Proved on the
  displayed first-surviving strict upper-record row for every physical cut
  and canonical cut type.* If a canonical prefix--suffix pair is aligned at
  the distinguished full-$D$ target, then

  ```math
  \operatorname{EditSpan}_{\mathrm{mech}}(PV)
  \ge57{,}079{,}295{,}959.
  ```

  Hence no cut-local repair of the mechanical word supported in a
  cut-crossing interval shorter than this bound can align the actual anchor
  and suffix phases. The repair may be arbitrarily complicated inside the
  interval. Edits distributed among two or more separated bands remain
  uncontrolled, so the theorem does not prove typewise support separation,
  total-correlation vanishing, or row exclusion.

- **Absolute-phase path transversal and transport cover (`XRS-R26`).** —
  *Proved for arbitrary maximal-factor words on positive coprime rows; the
  alignment and transport consequences are displayed-row.* Clean starts of a
  maximal-factor word form a partial transversal of the rooted mechanical
  path components:

  ```math
  |\mathcal C\cap\operatorname{Clean}_\ell(W)|\le1
  \qquad
  (\mathcal C\in\pi_0(\mathcal G_\ell^{\mathrm{mech}})).
  ```

  For a legal bridge with $c$ temporal support components, each
  $[a_i,b_i]$ has a
  disjoint physical transport cover
  $\mathcal J_i^{\mathrm{tr}}(L)=[m_{a_i}-1,m_{b_i}]$. On the displayed row,
  a positive central band defect excludes $D\mid\rho(w(L))$, and every
  aligned bridge must obey

  ```math
  2\sigma(L)+c(z+23)\ge u-25.
  ```

  The exact legal two-singleton witness in `XRS-R26e` has edit span
  $108{,}988{,}397{,}310$, so this is a strict extension beyond `XRS-R25`.
  The theorem does not force every cycle-facing bridge to fail the phase
  cover or exclude the displayed row. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Fixed-support phase fibers and rigidity boundary (`XRS-R27`).** —
  *Proved on every positive coprime legal row; the zero reduction is
  conditional.* For each exact temporal support $S$, the legal fiber has
  coordinatewise minimum $\mathbf1_S$, explicit componentwise maximum
  $1+U_t-U_a$, and a connected graph of support-preserving single-cell
  moves. The rooted phase carrier and its support enrichment are constant on
  the fiber, while every fiber edge changes
  $\operatorname{EndRes}_D=[\rho(w(L))]_D$ by a unit. A fiber is singleton
  exactly when its components cross no internal $a_t=1$; positivity then
  makes it a height-one monomer--dimer bridge. Hence the support-enriched
  carrier is endpoint-aliased on every non-singleton fiber and reconstructive
  on every singleton fiber. If the distinguished zero predicate factors
  through that carrier, all zeros must lie in the monomer--dimer branch.
  Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Complete-cover legal aliases (`XRS-R28`).** — *Proved on the displayed
  first-surviving strict upper-record row at $\ell_0=z+24$.* The support
  $[2,u-1]$ carries a $(z-2)$-dimensional legal cube whose transport shadow
  is the complete physical circle and whose endpoint residue changes by a
  unit on every cube edge. Complete cover also occurs in two distinct rigid
  height-one monomer supports with unit-separated endpoint residues.
  Therefore neither the endpoint-residue map nor the complete target-
  indicator vector factors through the rooted phase carrier or its support
  enrichment. This proves complete cover plus legality consistent; it does
  not decide the distinguished zero predicate, cofactor, aligned-fiber
  exclusion, or target-conditioned descent. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Distinguished-zero support-factorization criterion (`XRS-R29`).** —
  *Proved on every positive coprime legal row.* The exact fibers of
  $\operatorname{SuppPhaseCov}_\ell$ are the legal fixed-support fibers.
  Therefore the distinguished zero predicate factors through this carrier if
  and only if every zero lies in a singleton fiber, equivalently is a rigid
  height-one monomer--dimer bridge. Nonfactorization is equivalently witnessed
  by a zero in a deformable support fiber together with a same-carrier
  nonzero alias. The criterion includes height-one minima of deformable
  fibers; it is not merely an exclusion of bridges whose own height exceeds
  one. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Boundary-jet state gate and terminal overflow (`XRS-R30`).** — *The
  prefix/suffix congruence gate is proved on every positive coprime legal
  row; the exact family exclusion is displayed-row.* A prefix of length $b$
  and a suffix containing the final $c$ one-bits fix any zero quotient modulo
  $2^b$ and $3^c$. When $2^b3^c>X_{\mathrm{mech}}$, their CRT state either
  overflows the positive mechanical interval or uniquely pins the quotient;
  the latter is reconstructive only on the decoded target-conditioned
  domain. Freezing the final 48 temporal coordinates at height one in the
  `XRS-R28` cube leaves a complete-cover cube of dimension $z-30$ whose
  common terminal residue exceeds $2^{75}>X_{\mathrm{mech}}$, excluding the
  entire subcube. The same tail carrier retains unit endpoint aliases while
  its zero predicate is trivially constant zero. Conditional on `XRS-R29`
  factorization, every zero reduces to a final-48-one monomer--dimer word of
  length at most 144 with a uniquely pinned quotient. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Boundary-completion lattices and unit-fiber firewall (`XRS-R31`).** —
  *Proved on the full positive legal language and carrier-saturated
  subdomains such as the displayed phase-cover survivor class.* Fixing a
  support-enriched boundary jet leaves a finite distributive lattice of
  middle one-position completions, connected by single-cell moves whose
  endpoint changes are units modulo $D$. Hence the zero predicate factors
  through the boundary jet exactly when every zero lies in a singleton
  completion fiber; a non-singleton zero fiber gives a same-carrier nonzero
  alias, whereas a singleton reconstructs the word at that zero value. The
  same criterion holds after observing any declared subset of exact bridge
  heights. This classifies these connected-unit carriers, not every possible
  genealogical enrichment. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Saturated boundary decoder and completion envelope (`XRS-R32`).** —
  *Proved when $2^b3^c>X_{\mathrm{mech}}$ on a zero-complete,
  carrier-saturated legal domain.* State saturation and fixed-composition
  endpoint injectivity give at most one zero per boundary-completion fiber and
  reconstruct its aligned binary word without an orbit-decoding hypothesis.
  The induced numerator decoder is an idempotent partial retraction onto zero
  carrier values, yielding the exact exclusion/nonfactorization/reconstructive
  trichotomy; this is an endpoint-membership reformulation, not an independent
  closure theorem. Coordinatewise extremal completions give a general
  numerator-envelope exclusion gate, but no theorem makes it fail for every
  hard carrier value. Since a saturated fiber contains at most one zero, any
  proper neutral legal descent must change carrier. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Target-covariant boundary-lift law (`XRS-R33`).** — *Proved on every
  positive coprime legal row for every target residue and nonempty boundary
  carrier.* The two next bits realize both binary lifts of the target-adjusted
  prefix state. A suffix refinement realizes only the two nonzero ternary
  lifts; the zero lift is structurally absent, and the realized lift fixes the
  next-gap parity. Target translation preserves the relative lift digits but
  not the target-dependent envelope outcome. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Normalized coupled-slack recurrence (`XRS-R34`).** — *Proved on every
  positive coprime legal row for every hard carrier and compatible child.*
  The integer low/high envelope budgets update by an oriented prefix debit and
  radix-two division or by two nonnegative suffix debits and radix-three
  division. Prefix debits have exact tight-run formulas and are strictly
  positive when both legal bit-children exist; a one-child debit may vanish.
  Normalized width contracts, but this alone does not force pre-reconstructive
  loss. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Mixed-radix path envelopes and endpoint addresses (`XRS-R35`).** —
  *Proved on every positive coprime legal row for every nonempty boundary
  carrier and finite legal refinement tree.* Accumulated endpoint debits give
  the exact pullback of every descendant envelope as one integer arithmetic
  progression. Exact endpoint addresses obey a disjoint binary/ternary radix
  recursion, and every carrier-dependent SG payoff factors through the
  normalized query $q$. A complete traversal decides
  $q\in\operatorname{Addr}_M(C)$ and therefore becomes exact endpoint
  membership; proper content requires an earlier path-envelope miss. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Envelope no-middle and exact-state anti-recurrence (`XRS-R36`).** —
  *Proved on every positive coprime legal row in the coupled-slack carrier
  domain.* Target queries form one step-$D$ progression inside the normalized
  envelope. Width $W\ge D-1$ makes every target present, while $W<D$ permits
  at most one query per target; hence interval size cannot omit one target
  while another retains multiple queries. A nonempty path of total radix
  greater than one cannot repeat a positive-width exact slack pair. The
  projective ratio obeys
  $\theta'=(\theta-\alpha)/(1-\alpha-\beta)$ on positive-width children,
  without asserting an invariant projective type. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Determinant-phase shrinking targets and leaf certificates (`XRS-R37`).**
  — *Proved on every positive coprime legal row for finite legal refinement
  trees; the actual-cycle window is proved conditional on the imported
  verified basin.* The target phase modulo every $Q\mid D$ follows an exact
  child-affine recurrence. A root target is absent if every leaf has width
  below a possibly leaf-dependent divisor $Q_h\mid D$ and its least target
  phase exceeds that width. For a quotient window $B\le x\le U$, the sharp
  carrier pinning condition is $M>U-B$; the theorem constructs no uniform
  rejecting policy. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Critical internal-edge phase firewall (`XRS-R38`).** — *Proved for every
  internal completion-lattice cover edge in a positive coprime boundary
  carrier.* An edge of size
  $\Delta_t=2^{p_t-1}3^{u-1-t}\ge MD$ forces normalized carrier width at
  least $D$, so the envelope remains target-universal. Every internal edge in
  a target-selective carrier satisfies the resulting exact boundary-depth/
  bridge-height inequality. The theorem does not force such edges to exist or
  prove a global freezing contradiction. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Two-root determinant and slack coupling (`XRS-R39`).** — *Proved for
  every binary split and synchronized pair of target-zero boundary carriers.*
  For $W=PV$, $|P|=j$, and $|P|_1=k$,
  $2^j\rho(VP)-3^k\rho(PV)=D\rho(P)$. A common zero therefore obeys an exact
  two-root quotient equation, an explicit necessary quotient interval, and
  coupled low/high slack equations. The $j=1$ specialization recovers the
  existing adjacent-rotation detector; no root-selection or strict coupled
  contraction theorem is claimed. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Determinant-factor lift capacity and refinement (`XRS-R40`).** — *Proved
  on positive coprime boundary carriers for coprime factor pairs $Q,R>1$ with
  $QR\mid D$.* Allowing the leaf factor to equal $D$ makes factor-adaptive
  rejection exactly equivalent to full-$D$ leaf rejection. Proper composite
  factors can nevertheless reject an interval when every prime marginal
  hits. The joint CRT lift digit has an exact interval-capacity test and an
  affine boundary-refinement cocycle. Exact factor lift reconstructs the
  composite phase; no one-sided bound or uniform policy is claimed. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Critical-edge structural limits and rank width (`XRS-R41`).** — *Proved
  for positive coprime boundary-completion carriers.* An explicit infinite
  fixed-support family has normalized width below $D$, unbounded variable
  count, and no supercritical realized edge, disproving the bare structural
  near-reconstruction implication. Its hard quotient is $x=1$, so the
  actual-cycle-window strengthening remains open. Generally, variable count
  is bounded by lattice rank diameter and normalized width, with a further
  exact critical-depth coordinate bound. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Exponential legal-cube phase-quotient lower bound (`XRS-R42`).** —
  *Proved on $(n,u,z)=(2u-1,u,u-1)$ for $u\ge7$, across every translated
  endpoint target.* A legal cube has $2^{u-4}$ distinct endpoint residues and
  trivial occupancy-period subgroup. Any homomorphic phase quotient deciding
  exact occupancy throughout the translation orbit is therefore injective
  and has at least $D$ states. This is an all-target method bound, not a
  fixed-zero lower bound. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Two-root projection contraction and aligned no-gain family (`XRS-R43`).**
  — *Proved for arbitrary binary blocks and finite marginal integer state
  sets.* Exact contraction is measured against the relevant marginal
  projection, not the larger marginal. Canonical parity-cylinder progressions
  give scalable pairs on which the affine block map is bijective and the
  two-root identity yields no contraction. This is a block-arithmetic method
  limit, not a synchronized legal-carrier or actual-window counterfamily.
  Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

- **Quotient odometer and prime adaptive homomorphism firewall (`XRS-R44`).**
  — *Proved.* On the canonical rung ladder $x_j=X_\star-4j$, reduction
  modulo $2^b3^c$ has exact rung period $2^{b-2}3^c$ for $b\ge2$; a static
  interval longer than that aliases, while a shorter interval pins the
  quotient and is reconstruction-complete by `XRS-R32`. If $D$ is prime,
  every adaptive homomorphic phase policy deciding a nonconstant predicate
  reconstructs the full phase at its first informative query. Nonlinear,
  legality-dependent target policies remain outside the theorem. Source:
  [`cross-row-structure-results.md`](integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md).

### 1.2q Endpoint coverage and synchronization

Source:
[`endpoint-image-results.md`](integer-admissibility/certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md).

- **Canonical necklace section and rotation coverage (`EIS-R1`).** —
  *Proved on positive coprime rows with $0<z<u$ and $D>1$.* Legal profiles
  form a canonical section of all length-$n$, weight-$u$ binary necklaces.
  If rotation after a length-$j$ prefix crosses $k_j$ one-bits, then

  ```math
  \rho(w^{(j)})\equiv3^{k_j}2^{-j}\rho(w)\pmod D,
  \qquad
  \gcd(D,\rho(w^{(j)}))=\gcd(D,\rho(w)).
  ```

  Every necklace is primitive, so each coverage-divisor count among rooted
  words is $n$ times its legal-root count.

- **Interval-component autocorrelation decomposition (`EIS-R2`).** —
  *Proved for every finite poset; the endpoint specialization is proved on
  the positive coprime legal ideal lattice.* For $K\subseteq U$, connected
  components of the induced Hasse graph on $U\setminus K$ give

  ```math
  \mathscr H_P(\mathbf T)\mathscr H_P(\mathbf T^{-1})
  =
  \sum_{K\subseteq U}
  \prod_{C\in\mathcal C(K,U)}
  (\mathbf T^C+\mathbf T^{-C}).
  ```

  Endpoint specialization and identity-coefficient extraction give the exact
  second collision moment. Nontrivial connected intervals are the nested
  branch; disconnected collisions are signed zero-sums of connected skew
  components.

- **Translation-blindness of unanchored fiber data (`EIS-R3`).** — *Proved
  for every map from a finite set to a finite cyclic group.* Translation of
  every endpoint preserves the complete difference enumerator, all collision
  moments, Fourier magnitudes, support size, entropy, and the unordered
  multiset of fiber sizes. Even all collision moments together do not label
  which fiber is zero. Anchored statistics remain outside this boundary.

- **Canonical-cube small-divisor saturation (`EIS-R4`).** — *Proved on
  positive coprime rows for every divisor $M>1$ of $D$.* A rank-$\delta$
  canonical legal cube has endpoint image size at least
  $\min(M,\delta)$. For $M\le z$,

  ```math
  E_M(\mathcal L_{u,z})=\mathbb Z/M\mathbb Z,
  \qquad
  \operatorname{Hit}_{u,z}(M)
  \ge
  M^{\left\lfloor\frac{z-1}{M-1}\right\rfloor-1}.
  ```

  If the full zero is absent, the first unattained determinant divisor is
  greater than $z$. The theorem does not assert that a divisor in a prescribed
  range exists on every row.

  Named proved subresults are unit subset-sum growth (`EIS-R4a`), cube image
  and multiplicity (`EIS-R4b`), and linear-modulus saturation with the
  first-unattained-divisor bound (`EIS-R4c`).

- **Weighted skeleton of the CRT coverage complex (`EIS-R5`).** — *Proved
  on positive coprime rows.* For $D=\prod_iq_i$ with full prime powers
  $q_i=p_i^{e_i}$,

  ```math
  \operatorname{CovCx}_{u,z}
  =
  \left\{
  S:
  \operatorname{Hit}_{u,z}\!\left(\prod_{i\in S}q_i\right)>0
  \right\}
  ```

  is downward closed and contains every face whose prime-power product is at
  most $z$. Its complete face exists exactly when a legal full-$D$ endpoint
  zero exists. No nonface above the linear skeleton is proved.

- **Positive-mass endpoint coordinate and injective lift (`EIS-R6`).** —
  *Proved on positive coprime rows with $0<z<u$ and $D>1$.* For every
  $M>1$ dividing $D$,

  ```math
  E_M(I)=1+\kappa_MS_+(I),
  \qquad
  E_M(I)=0\iff
  S_+(I)\equiv\operatorname{Tgt}_{S_+}(M)\pmod M,
  ```

  where $\kappa_M$ is a unit and
  $\operatorname{Tgt}_{S_+}(M)=-\kappa_M^{-1}$. Endpoint
  collisions, gcd depths, and signed component circuits are exactly ordinary
  positive-integer mass congruences. Moreover

  ```math
  \rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)),
  ```

  and repeated $2$-adic valuation recovers every one-bit position from
  $\rho$. Thus $S_+$ is injective on a fixed row, and every nontrivial
  endpoint collision is a unique nonzero $D$-wrap of integer masses.

- **Universal dyadic--ternary mass refinement (`EIS-R7`).** — *Proved on
  every coprime positive Ferrers triangle in the displayed cell domain.* If
  $(a,b)$ is a cell, $a\ge2$, and $1\le k\le b-1$, then

  ```math
  s_{a,b}=s_{a,b-k}+\sum_{i=1}^ks_{a-1,b-i}.
  ```

  Every right-hand cell stays in the triangle and the right-hand support is
  connected. Consequently component cardinality and raw support are not
  invariants of positive mass. The theorem does not claim legal realization
  of every alias or completeness/confluence of the refinement moves.

- **Unit-gauge orbit theorem (`EIS-R8`).** — *Proved for every map into
  $\mathbb Z/D\mathbb Z$.* Profile-dependent multiplication by units
  preserves exactly zero membership and $\gcd(D,\chi)$. The unit orbits are

  ```math
  \{r:\gcd(D,r)=d\},\qquad d\mid D,
  ```

  with size $\varphi(D/d)$. Coverage-divisor data are therefore intrinsic,
  while nonzero collision fibers and their moments can be changed by an
  equivalent unit gauge.

- **Target-anchored legal polynomial and ray separation (`EIS-R9`).** —
  *Proved on positive coprime rows; the ray statements use the fixed positive
  Bezout-ray hypotheses of `XRS-R18`.* For nonempty legal $I$,

  ```math
  A_I(Y):=Y^n\sum_{g\in I}Y^g-\sum_{j=0}^{z-1}Y^j,
  \qquad
  E_D(I)=0\iff A_I(\alpha)=0\pmod D.
  ```

  Its coefficients have one dense negative block, an $u$-term zero
  corridor, and shifted positive legal support, so it has one positive real
  root. On a fixed ray, $y=3^b/2^{a+b}$ satisfies $A_I(y)<0$. If closure
  holds, the explicit cleared value
  $-2^{(a+b)\deg A_I}A_I(y)$ is a strictly positive multiple of $D$.
  No row-scale upper bound for that integer is proved.

- **Target-specific entropy-loss threshold (`EIS-R10`).** — *Proved along
  positive coprime near-critical families with $D=2^{n-o(n)}$.* With
  $c_*=1-H_2(1/\log_2 3)=0.0500444728116696\ldots$, any estimate

  ```math
  \operatorname{Hit}_{u,z}(D)
  \le2^{\eta n+o(n)}\frac{N_{u,z}}D,
  \qquad \eta<c_*,
  ```

  forces eventual zero avoidance. The complete canonical-cube cover exceeds
  this admissible loss by $0.2011825467\ldots n$ in the exponent, and one
  maximal cube misses $0.5808852808\ldots n$ bits of legal-language entropy.
  The threshold is sufficient for the displayed bound, not a universal
  necessity theorem.

- **Modular-valuation target-fiber identities (`EIS-R11`).** — *Proved for
  additive valuations on finite ideal lattices; specialized to positive
  coprime endpoints for every $M\mid D$.* For target ideals $I,J\in Z_M$,

  ```math
  I\cap J\in Z_M\iff I\cup J\in Z_M,
  ```

  and the two outcomes occur exactly when both lobe masses
  $S_+(I\setminus J)$ and $S_+(J\setminus I)$ vanish modulo $M$. For pairwise
  coprime divisors,

  ```math
  Z_{\prod_iM_i}=\bigcap_iZ_{M_i}.
  ```

  Thus separate meet/join target statistics are redundant, and CRT minimal
  nonfaces are precisely divisibility-minimal missed products. Named
  subresults are the meet--join/lobe identities (`EIS-R11a`) and CRT
  intersection identity (`EIS-R11b`).

- **Primitive shape mass and macroscopic neutrality (`EIS-R12`).** — *Proved
  for finite signed Frobenius-cell configurations on positive coprime rows.*
  Normalized endpoint-increment signatures are determined by the translated
  Frobenius shape and $M$. Factoring the minimum dyadic and ternary powers
  gives a translation-invariant integer $W_{+,\mathrm{prim}}(\xi)$ with

  ```math
  M\mid S_+(\xi)
  \iff
  M\mid W_{+,\mathrm{prim}}(\xi).
  ```

  Every non-alias neutral configuration obeys

  ```math
  \log_2M
  \le
  \log_2\|\xi\|_1
  +\operatorname{span}_{a-b}(\xi)
  +(\log_2 3)\operatorname{span}_b(\xi).
  ```

  A connected neutral $s$-cell set therefore satisfies
  $\log_2M\le\log_2s+(1+\log_2 3)(s-1)$. This excludes bounded or
  sublogarithmic non-alias full-$D$ motifs, not exact integer aliases or
  row-scale supports. Named subresults are `EIS-R12a`--`EIS-R12d`.

- **Canonical-cube target shattering (`EIS-R13`).** — *Proved on positive
  coprime rows for every divisor $1<M\le z$ of $D$.* The target fiber contains a
  Boolean sublattice of dimension at least

  ```math
  \left\lfloor\frac{z-M}{M}\right\rfloor.
  ```

  Hence $z\ge2M$ forces order- and chain-convexity failure; $z\ge3M$ forces
  target Boolean squares; and $z\ge3M-2$ also forces target pairs whose meet
  and join both miss. Fixed small-modulus target fibers therefore contain
  both meet/join-closed sublattices and explicit closure failures. Named
  subresults are target Boolean sublattices (`EIS-R13a`) and forced
  convexity/meet--join behavior (`EIS-R13b`).

- **Fixed-modulus rooted affine equidistribution (`EIS-R14`).** — *Proved for
  each fixed $M>1$ coprime to $6$ and weights $u/n$ bounded away from zero
  and one; the legal consequence assumes $M\mid D$.* If
  $N_{\rho,M}^{\mathrm{root}}(r)$ counts rooted weight-$u$ words with
  $\rho(w)\equiv r\pmod M$, then the exact coefficient formula uses the
  $M$-state permutation matrices of $T_0,T_1$, and

  ```math
  N_{\rho,M}^{\mathrm{root}}(r)
  =
  \frac1M\binom nu
  +O_M\!\left(\binom nu e^{-c_Mn}\right).
  ```

  Consequently

  ```math
  \operatorname{Hit}_{u,z}(M)
  =
  \frac{N_{u,z}}M
  +O_M\!\left(N_{u,z}e^{-c_Mn}\right),
  \qquad
  N_{\rho,M}^{\mathrm{root}}(0)
  =n\operatorname{Hit}_{u,z}(M).
  ```

  Thus a full-$D$ pointwise or maximum-fiber bound below $n$ would exclude
  zero. The theorem is not uniform for growing $M$. Named subresults are the
  exact affine-return formula (`EIS-R14a`), fixed-modulus mixing (`EIS-R14b`),
  and legal density/zero integrality (`EIS-R14c`).

- **Ambient principal-rectangle mass and prefix restriction (`EIS-R15`).** —
  *Proved for the ambient principal Frobenius rectangle; the prefix statement
  assumes it is the removed filter between supplied comparable decoded
  full-zero rungs.* For
  $F_{a,b}^{\mathrm{amb}}=\{\Phi(c,d):c\le a,d\le b\}$,

  ```math
  S_+(F_{a,b}^{\mathrm{amb}})
  =2^{u-b-2}(2^a-1)(3^b-2^b).
  ```

  If this equals $mD$, then $\nu_2(m)=u-b-2$; under the decoded-rung
  hypotheses, the two words have common-prefix length $u-b$. An arbitrary
  principal filter relative to a legal ideal can be a truncated rectangle
  and is outside this formula unless the full ambient rectangle is contained.

- **One-step singular obstruction and two-step hypocoercivity (`EIS-R16`).**
  — *Proved for every fixed $M>1$ coprime to $6$ and $0<p<1$.* If
  $P_p=(1-p)U+pV$ is the affine branch mixture on
  $\ell^2(\mathbb Z/M\mathbb Z)$, then

  ```math
  \|P_p\|_{\mathbf1^\perp}=1,
  \qquad
  \|P_p^2\|_{\mathbf1^\perp}<1.
  ```

  The one-step obstruction is the nonconstant fixed space of
  $x\mapsto3x+1$; the strict two-step contraction follows because the
  relative permutations $x\mapsto3x+1$ and $x\mapsto3x+2$ generate unit
  translation and have only constants as common fixed vectors. This defines
  a positive fixed-$M$ two-step gap but gives no quantitative bound as
  $M\to\infty$ and no fixed-weight coefficient estimate.

- **Positive endpoint carry certificate (`EIS-R17`).** — *Proved for every
  length-$n$, weight-$u$ binary word with $D>0$.* The rooted numerator and
  determinant polynomial lifts satisfy

  ```math
  \operatorname{Num}_w(2)=\rho(w),
  \qquad
  \operatorname{Det}_{n,u}(2)=D.
  ```

  If $x=\rho(w)/D>0$, there is a unique
  $\operatorname{Car}_{w,x}\in\mathbb Z_{>0}[X]$ with

  ```math
  \operatorname{Num}_w(X)+x(X+1)^u-xX^n
  =(2-X)\operatorname{Car}_{w,x}(X).
  ```

  Conversely this factorization implies closure. Its left side has the sign
  of $2-X$ for $X>0$, and its first $n$ derivatives at $2$ are strictly
  negative in the stated indexed sense. These are certificate consequences,
  not a separate exclusion.

- **Ambient Pascal presentation and formal alias normal form (`EIS-R18`).**
  — *Proved on the extended lattice $b\ge0$, $u+a-b\ge0$.* The kernel of
  $\operatorname{Pas}_u(\mathbf e_{a,b})=X^{u+a-b}(X+1)^b$ is generated by

  ```math
  \mathbf e_{a,b}-\mathbf e_{a,b-1}-\mathbf e_{a-1,b-1},
  ```

  and downward orientation terminates and is confluent with normal form

  ```math
  \operatorname{NF}_u^{\mathrm{Pas}}(\mathbf e_{a,b})
  =\sum_{j=0}^b\binom bj\mathbf e_{a-j,0}.
  ```

  For actual signed cell configurations,
  $\operatorname{Pas}_u(\xi)(2)=24S_+(\xi)$, giving an exact separation of
  formal aliases, evaluation-only aliases, and nonzero $D$-wraps. No
  legal-domain connectivity or positive rewrite confluence is claimed.

- **Reverse-run jet and ending-zero target identity (`EIS-R19`).** — *Proved
  for every fixed-length, fixed-weight word; the target identity assumes an
  ending zero.* The reciprocal endpoint polynomial grouped by reverse
  zero-separated runs has a triangular jet: its coefficients through degree
  $z$ recover all run lengths and hence the complete word. For cumulative
  reverse suffix weights $U_q^{\mathrm{suf}}$,

  ```math
  \rho(w)+D
  =2^{n-1}\sum_{q=0}^{z-1}
  2^{-q}\left(\frac32\right)^{U_q^{\mathrm{suf}}}.
  ```

  Thus $\rho(w)=xD$ is an exact constrained reverse-run perpetuity identity.
  Full jet injectivity does not imply earlier linear-depth entropy collapse.

- **Prefix-cylinder capacity and target quotient pinning (`EIS-R20`).** —
  *Proved for arbitrary rooted fixed-weight words with $D>0$.* If two words
  in one endpoint fiber share a length-$k$, weight-$A$ prefix and have
  remaining length $N$, weight $U$, and zero count $Q=N-U$, then

  ```math
  D\le|\rho(s)-\rho(t)|
  \le(2^Q-1)(3^U-2^U)<2^{N+U}.
  ```

  Hence their weighted common-prefix depth satisfies
  $k+A<n+u-\log_2D$. For a target quotient $x$, fixed $(k,A)$ gives
  $x\equiv D^{-1}3^U\rho(p)\pmod{2^k}$; if $0<x<2^k$, parity decoding pins
  the prefix and then the exact suffix. This is uniqueness inside a fixed
  prefix cylinder, not global endpoint-fiber uniqueness.

- **Distinct-replica collision threshold (`EIS-R21`).** — *The exact
  criterion is proved on every coprime positive row; the asymptotic scale is
  a random-code benchmark only.* With

  ```math
  \operatorname{Col}^{\ne}_q(\rho;D)
  :=\sum_{r\bmod D}(N_{\rho,D}^{\mathrm{root}}(r))_q,
  ```

  a positive cycle forces
  $\operatorname{Col}^{\ne}_q(\rho;D)\ge(n)_q$. Thus an upper bound below
  $(n)_{21}$ excludes it. Along near-critical full-determinant families the
  random-code scale is $2^{(1-qc_*)n+o(n)}$; $q=20$ is the first
  subcritical integer order, and $q=21$ has exponent
  $-0.050933929\ldots n$. The statistic remains target-blind and no actual
  high-order bound is proved.

- **Critical-cylinder partition and forced triple (`EIS-R22`).** — *Proved
  in the positive coprime context; type counting additionally assumes
  $\log_2D>z+2$ and $u-z>2$.* With

  ```math
  d_2(D):=n-\log_2D,
  \qquad
  \operatorname{CritDepth}(D):=u+d_2(D),
  ```

  every rooted word has a first-critical prefix of type
  $\operatorname{ctype}_D(w)=(\sigma_*,k_*)$. Its remaining suffix satisfies
  $N+U\le\log_2D$, so its fixed prefix cylinder contains at most one
  zero-fiber completion. There are at most $z+1$ critical types under the
  displayed assumptions. Since a coprime cycle supplies $n>2(z+1)$ distinct
  rooted zeros, three rotations must share one type.

  The rooted zero count decomposes intrinsically as

  ```math
  N_{\rho,D}^{\mathrm{root}}(0)
  =\sum_{\vartheta}H_D^{\mathrm{crit}}(\vartheta),
  ```

  giving target-anchored critical factorial moments without gauge or alias
  choices. The necklace-refined moment is exact but presupposes the
  zero-necklace partition and is not an independent detection algorithm.
  Named subresults are first-critical cylinder uniqueness (`EIS-R22a`),
  critical-type count/triple forcing (`EIS-R22b`), and intrinsic critical
  target moments (`EIS-R22c`).

- **Critical matching and bi-adic state synchronization (`EIS-R23`).** —
  *Proved in the positive coprime context under its stated determinant-scale
  hypotheses.* If $z>2d_2(D)+2$, the prefix and suffix residue maps at every
  critical type are injective, and

  ```math
  H_D^{\mathrm{crit}}(\vartheta)
  =
  \left|
  \operatorname{PreRes}_D(\vartheta)
  \cap
  \operatorname{SufRes}_D(\vartheta)
  \right|.
  ```

  Hence the still-open bound
  $H_D^{\mathrm{crit}}(\vartheta)\le2$ for every type would exclude a cycle.
  A target word $w=ps$ additionally satisfies

  ```math
  x\equiv-3^{-A}\rho(p)\pmod{2^k},
  \qquad
  x\equiv2^{k-n}\rho(s)\pmod{3^U},
  ```

  and same-type states obey the exact genealogy
  $\nu_2(x_i-x_j)=\operatorname{lcp}(p_i,p_j)$. The explicit sufficient
  inequality

  ```math
  (3-\lambda_3)u
  >
  (\lambda_3+1)d_2(D)+2(\lambda_3-1)
  ```

  makes the CRT modulus exceed the state ceiling and pins the actual state.
  These are reconstruction and matching theorems, not the open list-two or
  three-incidence exclusion. Named subresults are injective critical matching
  (`EIS-R23a`), two-sided state congruence (`EIS-R23b`), exact dyadic
  genealogy (`EIS-R23c`), and absolute bi-adic pinning (`EIS-R23d`).

- **Rooted cyclic critical correlation and wrap-safe synchronization
  (`EIS-R24`).** — *Proved in the positive coprime context under its stated
  critical-type hypotheses.* The directly rooted cubic rotation statistic
  satisfies

  ```math
  \operatorname{RotCritCol}^{\ne}_3(0;D)
  =\sum_{\mathfrak N,\vartheta}
  \binom{H_D^{\mathrm{cyc}}(\vartheta,\mathfrak N)}3
  =\frac16\operatorname{CycCritCol}^{\ne}_3(0;D),
  ```

  and is positive exactly when the rooted zero fiber is nonempty under
  `EIS-R22b.1`. It is defined without first constructing the necklace
  partition. Two critical cuts admit an intrinsic cyclic-arc decomposition;
  among three cuts, the condition $d_2(D)\le n/3-2$ guarantees a closest
  pair with a nonwrapped placement. Named subresults are the rooted detector
  (`EIS-R24a`) and cyclic/no-wrap formulation (`EIS-R24b`).

- **Rooted inversion-rectangle numerator circuit (`EIS-R25`).** — *Proved
  for every fixed-weight rooted word in the ambient Pascal lattice.* The
  inversion rectangle gives exact integer and polynomial numerator formulas.
  Pair differences evaluate to $6(x_v-x_w)D$ under
  $\operatorname{Pas}_u(\cdot)(2)$, while the primitive state syzygy of
  three target words gives an ambient evaluation alias at $X=2$. The
  rectangle includes boundary and nonlegal cells; no legal Frobenius
  rectification, second zero, or neutral containment follows. Named
  subresults are the exact rooted diagram (`EIS-R25a`) and pair/triple
  circuits (`EIS-R25b`).

- **Rational carry torsor and cofactor denominator (`EIS-R26`).** — *Proved
  for every positive-$D$ rooted fixed-weight word.* The rational positive
  carry splits as

  ```math
  \operatorname{Car}^{\mathbb Q}_w
  =\operatorname{NumDD}_w
  +\frac{\rho(w)}D\operatorname{CarKer}_{n,u},
  ```

  where the row kernel is coefficient-positive, integral, and monic. Its
  exact coefficient denominator is

  ```math
  \operatorname{den}(\operatorname{Car}^{\mathbb Q}_w)
  =\operatorname{Cof}_D(w)
  =\frac D{\gcd(D,\rho(w))}.
  ```

  Thus the zero fiber is exactly the integral positive carry fiber. Named
  subresults are the positive primitive row kernel (`EIS-R26a`) and exact
  carry-coset order (`EIS-R26b`).

- **Pair-torsor blindness and jet--core duality (`EIS-R27`).** — *Proved for
  oriented same-fiber pairs, with the stated nonconstant-difference condition
  on the degree formula.* Pair carries erase the common affine carry-coset
  offset. After removing the universal $q\operatorname{CarKer}_{n,u}$ term,

  ```math
  C_\Delta^\circ
  =\operatorname{NumDD}_{w^+}-\operatorname{NumDD}_{w^-},
  \qquad
  \deg C_\Delta^\circ=n-2-d,
  ```

  where $d$ is the first differing reverse-jet degree. Pair carries alone
  cannot identify whether the erased coset is integral; shallow jet depth and
  centered-core span are one datum, not independent constraints. Named
  subresults are difference-torsor blindness (`EIS-R27a`) and exact centered
  degree (`EIS-R27b`).

- **Positive cyclic carry section and arc transport (`EIS-R28`).** — *Proved
  for every positive-$D$ rooted word; integrality is equivalent to closure.*
  Positive rational orbit coefficients give an exact path-supported ambient
  Pascal current, exact rerooting transport, and concatenating cyclic arc
  carries. Every nonempty arc carry has denominator
  $\operatorname{Cof}_D(w)$, so a full-$D$ zero is equivalent to integrality
  at every cyclic scale. The ambient current is not yet a canonical legal
  Frobenius configuration. Named subresults are the orbit-resolved current
  (`EIS-R28a`), rerooting class (`EIS-R28b`), and arc carry sheaf
  (`EIS-R28c`).

- **Exact ternary genealogy and bi-adic pair budget (`EIS-R29`).** — *Proved
  for same-fiber critical words, with uncapped conclusions under the displayed
  zero-state ceiling.* The last-one ternary code gives

  ```math
  \min\{\nu_3(q_{ij}),U\}
  =\operatorname{tdepth}_U(s_i,s_j),
  \qquad
  \min\{\nu_2(q_{ij}),k\}
  =\operatorname{lcp}(p_i,p_j).
  ```

  In the zero fiber, the explicit large-row condition removes the caps and
  forces $a_{ij}+\lambda_3b_{ij}<B_{n,u}$. Triple valuation types include
  tied, one-sided, aligned, and transverse cases. An explicit family proves
  that immediate reverse-jet separation can coexist with arbitrarily deep
  ternary coincidence. Named subresults are capped same-fiber genealogy
  (`EIS-R29a`), uncapped zero genealogy (`EIS-R29b`), triple types
  (`EIS-R29c`), and the no-bit-suffix rule (`EIS-R29d`).

- **Signed canonical-Frobenius polynomial obstruction (`EIS-R30`).** —
  *Proved for the signed integer lattice on canonical positive Frobenius
  cells.* Vanishing of $\operatorname{RelPoly}_{u,z}(F)$ is exactly integer
  membership in the image of the restricted legal Pascal map and is decidable
  by HNF/SNF. It is necessary, not sufficient, for nonnegative, $0/1$,
  ideal/filter, neutral-containment, or decoded-child realization. Named
  subresults are rootwise polynomial transport (`EIS-R30a`) and the one-sided
  hierarchy barrier (`EIS-R30b`).

- **Exact legal Pascal span and free relative quotient (`EIS-R31`).** —
  *Proved for positive coprime rows with $z>1$.* If
  $k_{\mathrm{leg}}=2+\lfloor u/z\rfloor$, then

  ```math
  \operatorname{Span}^{\mathrm{leg}}_{u,z}
  =X^{k_{\mathrm{leg}}}(X+1)
  \mathbb Z[X]_{\le n-k_{\mathrm{leg}}-2}.
  ```

  Hence signed membership is equivalent to vanishing of the first
  $k_{\mathrm{leg}}$ coefficients together with $F(-1)=0$. The relative
  quotient is torsion-free of rank $k_{\mathrm{leg}}+1$; positive and
  one-sided realization remain open.

- **Universal signed obstruction for the raw cyclic carry (`EIS-R32`).** —
  *Proved for positive coprime rows with $z>1$.* The denominator-cleared
  positive cyclic carry has a strictly positive constant coefficient, while
  every signed legal polynomial is divisible by
  $X^{2+\lfloor u/z\rfloor}$. Its relative legal-polynomial class is
  therefore nonzero for every rooted word, including every hypothetical
  full-$D$ zero. Only a separately proved transformed source can remain.

- **Canonical signed legal projection (`EIS-R33`).** — *Proved for positive
  coprime rows with $z>1$.* Removing the first $k_{\mathrm{leg}}$
  coefficients and then the unique $X^{k_{\mathrm{leg}}}$ multiple that
  cancels evaluation at $-1$ gives an integral idempotent projection onto
  $\operatorname{Span}^{\mathrm{leg}}_{u,z}$. Its complementary free summand
  is $\mathbb Z[X]_{<k_{\mathrm{leg}}}\oplus\mathbb ZX^{k_{\mathrm{leg}}}$.
  Positivity, incidence, filter closure, containment, decoding, and
  rerooting compatibility remain open.

- **Covariant rooted-ball arc kernel (`EIS-R34`).** — *Proved for every
  rooted word on a positive coprime row.* Covariantly transported rooted hits
  are evaluations of one multiplicative hit kernel. An arc of length $\ell$
  containing $v$ ones has exact overlap

  ```math
  \operatorname{ArcOv}_{\ell,v}(R)
  =\#\{(x,y)\in[-R,R]^2:3^vx\equiv2^\ell y\pmod D\},
  ```

  equal to $2\lfloor R/\max(2^\ell,3^v)\rfloor+1$ when
  $(3^v+2^\ell)R<D$. Target-average pair multiplicity is determined by the
  complete cyclic arc census. The centered self-incidence and pair residuals
  have target mean zero; their zero-specific behavior remains open.

- **Coherent-wrap criterion and translation-blind descent firewall
  (`EIS-R35`).** — *The comparable-wrap criterion is proved on every positive
  coprime row; the nonidentifiability statement is proved for every finite
  poset endpoint map into a finite cyclic group.* Comparable equal endpoints
  are exactly nonempty legal upper-filter deletions whose positive mass is a
  positive multiple of $D$. For

  ```math
  \operatorname{NDesc}_f(r)
  :=\mathbf1_{\{\exists\,\varnothing\ne J\subsetneq I:
  f(J)=f(I)=r\}},
  ```

  translation gives
  $\operatorname{NDesc}_{f+c}(r)=\operatorname{NDesc}_f(r-c)$. Therefore any
  carrier invariant under $f\mapsto f+c$ cannot determine zero-target neutral
  descent across all translates when two fibers have different descent
  status. The theorem covers containment-decorated endpoint differences and
  collision circuits, but not an absolutely anchored target carrier; it is a
  method-class nonidentifiability result, not a runtime or undecidability
  claim. On any connected labeled graph, the complete edge-difference field
  determines the endpoint map up to one additive constant. The legal-ideal
  Hasse graph is connected and $E_D(\varnothing)=1$, so adding the canonical
  empty-ideal anchor reconstructs the entire endpoint map exactly. This makes
  the absolute-phase boundary sharp but proves no lower bound against a
  smaller arbitrary anchored carrier. The translation-period subgroup of the
  descent indicator is the largest subgroup phase ambiguity that a
  sufficient carrier may forget. The complete $(27,17)$ catalog has $1,298$
  descent residues and $\gcd(1,298,5,077,565)=1$, so that subgroup is trivial:
  every proper-modulus or partial-CRT homomorphic phase quotient fails on the
  translation orbit, and a sufficient group-quotient label needs all $D$
  classes. This is not a lower bound against nonhomomorphic or tautological
  compression. Finally, zero-fiber control through neutral descent requires
  the explicit bridge

  ```math
  \operatorname{Hit}_{u,z}(D)>0
  \Longrightarrow
  d_{E_D}(0)=1.
  ```

  With that bridge, exclusion of zero-target descent excludes the zero fiber;
  without it, an isolated zero remains possible. Equivalently, on any finite
  ideal lattice, universal proper zero descent is possible exactly when the
  zero fiber is empty. Named subresults are the coherent-wrap criterion
  (`EIS-R35a`), translation-blind nonidentifiability (`EIS-R35b`), gauge
  completeness of labeled cover differences (`EIS-R35c`), and the exact
  translation-period firewall (`EIS-R35d`), the zero-control interface
  (`EIS-R35e`), and the exact occupancy-period firewall (`EIS-R35f`). The
  occupancy indicator has the same exact period-group boundary: if the image
  size is coprime to $D$, every sufficient homomorphic phase label is
  injective. On the complete $(27,17)$ map,

  ```math
  |E_D(\mathcal J_{17,10})|=307{,}338,
  \qquad
  \gcd(307{,}338,5{,}077{,}565)=1,
  ```

  so every proper group quotient also fails to identify zero occupancy on its
  translation orbit. This remains a method-class boundary, not zero
  exclusion or a lower bound against arbitrary nonhomomorphic carriers.

- **Exact low-length multiplicity and comparability onsets (`EIS-R36`).** —
  *Proved by exhaustive exact certificates on every canonical legal ideal of
  every coprime positive row through length $26$, with explicit certified
  witnesses at lengths $21$ and $27$.* Across $1{,}003{,}719$ ideals through
  length $26$, the only off-diagonal endpoint collisions are the two
  incomparable $(21,13,8)$ pairs. The four previously missing rows at
  lengths $24$--$26$ contain $787{,}474$ ideals and are endpoint-injective.
  Hence the first endpoint-multiplicity length is exactly $21$, every
  endpoint fiber is an antichain through length $26$, and the first
  comparable equal-endpoint pair occurs exactly at length $27$ on
  $(27,17,10)$. The length-$27$ witnesses are nonzero and do not settle the
  canonical zero fiber.

### 1.2q.1 Target-fiber positive-mass connector

Source:
[`target-fiber-testing-results.md`](integer-admissibility/certificate-closure/target-fiber-testing/results/target-fiber-testing-results.md).

- **Exact cell-transcript interval (`TFT-R1`).** — *Proved on every positive
  coprime row.* Cell-membership observations define forced ideals
  $A_\tau\subseteq B_\tau$, and their compatible legal bridges are exactly
  the ideal-lattice interval
  $[A_\tau,B_\tau]\cong J(B_\tau\setminus A_\tau)$. Positivity gives exact
  mass extrema $S_+(A_\tau)$ and $S_+(B_\tau)$; bridge reconstruction occurs
  exactly when their mass width is zero.

- **Absolute-phase mass-interval certificate (`TFT-R2`).** — *Proved on
  every positive coprime row.* For
  $t_D(a)=[\kappa_D^{-1}(a-1)]_D$ and
  $W_\tau=S_+(B_\tau)-S_+(A_\tau)$,

  ```math
  [t_D(a)-S_+(A_\tau)]_D>W_\tau
  \Longrightarrow a\notin E_D(\mathcal B_\tau).
  ```

  The certificate is decision-independent and occupancy-blind. A transcript
  admits exactly $\min(D,W_\tau+1)$ target phases and
  $|\mathcal B_\tau|\le W_\tau+1$.

- **Reconstruction completion boundary (`TFT-R3`).** — *Proved on every
  positive coprime row.* Unrestricted full cell-query trees reject exactly
  the absent endpoint targets, but may do so by reconstructing every bridge.
  A proper leaf must retain a nonempty free-cell poset and positive mass
  width. On an endpoint-injective row, endpoint and bridge reconstruction
  coincide at every transcript.

- **Exact decision--reconstruction game (`TFT-R4`).** — *Proved on every
  positive coprime row.* Cell queries give two strict ideal-interval children,
  mass misses terminate with their retained bridge count, and nonrejecting
  singletons have value zero. The exact maximin recurrence has root value
  zero for occupied targets, value one exactly when every complete rejecting
  tree has a reconstructive leaf, and value at least two exactly when a
  complete bridge-nonreconstructive mass-miss tree exists.

- **Incident-edge properness criterion (`TFT-R5`).** — *Proved on every
  positive coprime row.* A legal ideal has a proper mass-miss interval
  neighborhood exactly when it is incident to a rejecting Hasse edge. Hence
  one vertex with no rejecting incident edge forces every complete rejecting
  tree for an absent target to have a reconstructive leaf. Rejecting-edge
  coverage of every vertex is necessary, but not sufficient, for a proper
  decision-tree partition.

- **Root-excluded target family (`TFT-R6`).** — *Proved on every positive
  coprime row.* The full legal mass width has the exact row formula

  ```math
  S_+(P)=\frac{\rho_{\mathrm{mech}}-(3^u-2^u)}4.
  ```

  The targets rejected before any cell query are exactly
  $\{1+\kappa_Dt\bmod D:S_+(P)<t<D\}$, with cardinality
  $D-\min(D,S_+(P)+1)$. Every such target has empty fiber and maximum
  decision--reconstruction game value, so it cannot supply a neutral descent
  or a second canonical zero ideal, even after translating its label to zero.

- **Single-cell incomparability gap (`TFT-R7`).** — *Proved on every positive
  coprime row with $S_+(P)<D$.* Querying a cell $g$ leaves the two absolute
  mass hulls $[0,S_+(P)-S_+(P_{\ge g})]$ and
  $[S_+(P_{\le g}),S_+(P)]$. Their internal target gap has exact size

  ```math
  \max\{0,s_+(g)-S_+(P_{\parallel g})-1\}.
  ```

  Every target in that gap has a complete one-query mass-miss certificate;
  its decision--reconstruction value is at least the smaller of the two
  query-leaf populations. Thus cell dominance over the total incomparable
  mass gives an absolute-phase residual-hole family strictly before full
  endpoint reconstruction.

- **Frobenius-top reconstructive gap (`TFT-R8`).** — *Proved on every
  subcritical-width positive coprime row with nonempty gap poset.* The
  Frobenius number $F_{u,z}=uz-u-z=\Phi(1,1)$ is the unique maximal cell,
  has mass $2^{u-3}$, and gives the universal one-cell phase gap

  ```math
  \{S_+(P)-2^{u-3}+1,\ldots,S_+(P)-1\}.
  ```

  Its positive query leaf is the singleton full ideal, so this family is
  necessarily reconstructive.

- **Bounded-depth family recurrence (`TFT-R9`).** — *Proved for every
  positive coprime row, retained bridge floor $q\ge1$, and depth $h\ge0$.*
  The set of targets admitting a depth-$h$ complete mass-miss tree is the
  union of the current mass-miss family with, over every next cell query, the
  intersection of the two child families. Membership is equivalent to a
  rejecting tree whose leaves all retain at least $q$ bridges, and the union
  over finite depths is exactly the threshold $V_a(A,B)\ge q$ in `TFT-R4`.

- **Root hole--upper-filter duality (`TFT-R10`).** — *Proved on every
  subcritical-width positive coprime row.* For each root-allowed target,
  $r_D(a):=S_+(P)-t_D(a)$ is attained by an upper filter exactly when $a$ is
  attained by a canonical legal ideal. Hence residual endpoint holes are
  exactly the missing upper-filter masses under affine reversal. This
  reframes zero exclusion as avoidance of one prescribed absolute mass but
  gives no zero-specificity or bounded-complexity certificate.

- **Complemented deficit-game conjugacy (`TFT-R11`).** — *Proved on every
  subcritical-width positive coprime row.* The ideal interval $[A,B]$ is
  carried by complementation to the upper-filter interval
  $[P\setminus B,P\setminus A]$; its mass hull is reflected around
  $S_+(P)$, cell-query replies are interchanged, and compatible populations
  are preserved. Hence the entire bounded-depth family recurrence is exactly
  conjugate to upper-filter mass avoidance in the deficit coordinate. No
  query-depth growth bound follows from the conjugacy alone.

- **Two-slack separator and exact adversary recurrence (`TFT-R12`).** —
  *Proved on every subcritical-width positive coprime row.* At an
  upper-filter interval $C\subseteq G$, a free-cell query rejects a target
  mass on both replies exactly when its forced lower increment and forced
  upper decrement exceed the target's two current hull slacks. The De Morgan
  dual recurrence selects a surviving reply for every controller query and
  is equivalent to nonmembership in the depth-$h$, $q=1$ target family. It
  gives exact finite-depth lower-bound certificates but no uniform depth
  estimate.

- **Fixed-pivot boundary criterion (`TFT-R13`).** — *Proved on every
  subcritical-width positive coprime row.* A single legal ideal $J$ supplies
  an adversary against every transcript of depth at most $h$ exactly when
  the largest down-set mass generated by at most $h$ maximal cells of $J$
  stays below the target phase and the largest up-set mass generated by at
  most $h$ minimal cells of its complement stays below the complementary
  deficit. At depths covering both boundary antichains this is possible only
  for an occupied target. Failure at smaller depth proves adaptivity is
  essential but does not end the full adversary game.

- **Root-zero flag as ambient quotient nonexistence (`TFT-R14`).** — *Proved
  on every subcritical-width positive coprime row.* For the ambient quotient
  class

  ```math
  \mathscr X_{u,z}^{\mathrm{amb}}
  =\{x>0:3^u-2^u\le xD\le\rho_{\mathrm{mech}},\ x\equiv3\pmod4\},
  ```

  one has
  $0\in\mathcal H_{\mathrm{root}}(u,z)$ exactly when
  $\mathscr X_{u,z}^{\mathrm{amb}}=\varnothing$, and the latter set has at
  most one member. Thus the root flag is an Archimedean rounding condition,
  not a legal-mass or cycle-state test.

- **Threshold-decision normal form and phase-gap quotient (`TFT-R15`).** —
  *Proved for every root-allowed missing phase on a subcritical-width
  positive coprime row.* The $q=1$ mass-miss game is exactly deterministic
  cell-query evaluation of
  $\chi_t(I)=\mathbf1_{\{S_+(I)>t\}}$. Two missing phases lie in the same
  attained-mass gap exactly when their MassMiss labels agree at every legal
  interval; consequently their tree sets, values, and bounded-depth families
  agree at every retained floor. Thus this game can exclude a whole gap but
  cannot distinguish zero from an alias inside that gap.

- **Local-cover, partition, and laminar-tree hierarchy (`TFT-R16`).** —
  *Proved for every retained floor on the `TFT-R15` domain.* Local transcript
  certificates, disjoint monochromatic interval partitions, and cell-query
  trees obey

  ```math
  \mathfrak C_{t,q}\le\mathfrak P_{t,q}\le\mathfrak D_{t,q}.
  ```

  At $q=1$, fixed pivots are exactly point certificates; their maximum
  complexity is the largest maximal-low or minimal-high boundary rank and is
  at most $\operatorname{width}(P)=z-1$. At $q=2$, local proper coverage is
  equivalent to the two scalar inequalities
  $m_{\min}<t<W_{u,z}-s_+(F_{u,z})$. Neither condition supplies a global
  partition or a laminar tree.

- **Relevant Boolean-face evasiveness (`TFT-R17`).** — *Proved for every
  Boolean interval in the weighted legal ideal lattice.* A positive weighted
  threshold function has decision depth equal to its number of relevant
  coordinates; hence every relevant Boolean face gives a state-DAG-free
  lower bound. An abstract four-cell positive injective example has
  $\mathfrak C_{t,1}=3<d_t=4$ and a monochromatic edge partition but no
  nonsingleton-leaf tree, proving independently that fixed certificates and
  nonlaminar proper partitions need not solve the adaptive game.

- **Frobenius-staircase reconstruction bound (`TFT-R18`).** — **Bound
  Result.** *Proved for every positive coprime row with $u,z>1$.* The
  reverse-product Ferrers boundary can be learned in at most
  $n-3$ cell queries. Therefore every missing phase satisfies
  $d_t\le n-3$ and enters the $q=1$ family by that depth. Exponential exact
  policy-state growth is not a query-depth lower bound.

- **Bottom-singleton spectrum and exact gap closure (`TFT-R19`).** —
  **Bound Result.** *The ordinary-mass classification is proved generally
  below $5m_{\min}/3$; endpoint exclusion and the game disposition are proved
  on $(n,u,z)=(22,13,9)$.* Below that threshold the only legal ordinary
  masses are zero and bottom-cell singleton masses. On the displayed
  algebraic calibration row this proves

  ```math
  [93{,}313,98{,}303]\cap S_+(J(P))=\varnothing,
  \qquad t_D(0)=96{,}274,
  ```

  so the zero fiber is empty analytically. Every phase in the $4{,}991$-term
  gap has, at $q=1$ and $q=2$ respectively,

  ```math
  \mathfrak C_{t,1}=8<d_t=9,
  \qquad
  \mathfrak C_{t,2}<\infty,
  \qquad
  \mathfrak P_{t,2}=\mathfrak D_{t,2}=\infty,
  \qquad
  V_{a_t}(\varnothing,P)=1.
  ```

  The sole $q=1$ moving-pivot level is depth eight, and every complete
  rejection tree has a reconstructive leaf. This is a one-row target-family
  exclusion and an exact boundary for mass-interval cell-query policies, not
  an infinite-row cycle theorem; `AOP-R1` already places the row outside the
  surviving cycle domain.

- **Low-star competing-pivot theorem (`TFT-R20`).** — **Bound Result.**
  *Proved for every missing positive weighted threshold whose low sublevel is
  the empty ideal plus at least two singleton atoms.* If
  $k=|\operatorname{Min}(P)|$ and
  $\operatorname{priv}_{(1)}\ge\operatorname{priv}_{(2)}$ are the two
  largest private-boundary counts of the low atoms, then

  ```math
  \mathfrak C_{t,1}
  =\max\{2,k-1+\operatorname{priv}_{(1)}\},
  \qquad
  k+\operatorname{priv}_{(2)}
  \le d_t\le
  k+\operatorname{priv}_{(1)}.
  ```

  In the canonical Frobenius poset every private count is zero or one and
  $d_t=k+1$ exactly when at least two low atoms have a private boundary;
  otherwise $d_t=k$. Every rejecting tree has at least one fewer singleton
  leaf than there are low atoms, no proper $q=2$ interval partition or tree
  exists, and $V_{a_t}=1$. On the calibration row this gives $d_t=9$ and at
  least four distinct reconstructive low leaves, isolating the moving-pivot
  cost from state-space growth.

- **Wrapped cut-index game and two-sided certificates (`TFT-R21`).** —
  **Bound Result.** *The cut-index normal form is proved for every endpoint
  target on every positive coprime row; the certificate formula assumes the
  target is missing. No $W_{u,z}<D$ hypothesis is used.* The monotone cut
  index labels target lifts evenly and intervening open strips oddly:

  ```math
  \operatorname{cut}_{a,D}(I)
  =2\left\lfloor\frac{S_+(I)-t_D(a)}D\right\rfloor
  +\mathbf1_{\{S_+(I)\notin t_D(a)+D\mathbb Z\}}.
  ```

  A legal interval rejects $a$ exactly when both endpoint labels coincide and
  are odd. For a missing target, the least fixed-ideal certificate is the sum
  of independent lower-boundary and upper-boundary antichain costs, and its
  row maximum is at most $2\operatorname{width}(P)=2(z-1)$. The binary
  threshold game is the $W_{u,z}<D$ two-color specialization; the theorem
  does not construct a global laminar tree.

- **Cycle-facing subcritical-width separation (`TFT-R22`).** — **Bound
  Result.** *The row-width implication is proved on every positive coprime
  row; the hypothetical-cycle corollary imports the cycle-facing support floor
  of `OAC-R19.11`.* If

  ```math
  z-1\ge934,
  \qquad
  \varepsilon_{n,u}
  \le\log_2\!\left(1+\frac{934}{36}\right),
  ```

  then $W_{u,z}>D$. The imported cycle-facing floor forces $z-1\ge934$, so
  every closest row supporting such a hypothetical profile is disjoint from
  `TFT-R15`'s binary-width domain. Any direct mass-interval exclusion must
  retain the wrapped cuts and equality states of `TFT-R21`. This is a
  method-interface theorem, not cycle exclusion. The cycle-facing corollary
  imports `SDP-R18l` through `OAC-R19.11`.

### 1.2q.2 Tractable-row cut games and root carriers

Source: [`tra-results.md`](integer-admissibility/shared-research/tractable-row-atlas/results/tra-results.md).

- **Complete-cut equivalence (`TRA-R1`).** — *Proved for a finite positively
  integer-weighted ideal lattice and every positive integer modulus.* Two
  distinct target phases have the same state-indexed wrapped cut function
  exactly when their closed intervening interval contains no attained mass
  residue. Classes are attained-phase singletons and maximal linear missing
  runs; no unwrapped-width assumption is needed.
- **Interval-rejection game transfer (`TRA-R2`).** — *Proved in the same
  context.* Equal cut functions give identical rejecting legal intervals,
  cell-query trees at every retained population, fixed-pivot certificates and
  interval partitions. Target-independent optimization costs therefore agree.
  A shared family can still be excluded; the theorem does not restrict extra
  target-dependent observables or synchronized-state constraints.
- **Five-ideal fork obstruction (`TRA-R3`).** — **Bound Result.** *Proved
  on the stated fork interval.* If its bottom two ideals share one odd cut
  label and its upper three share another, every ideal has a rejecting
  incident edge, but no nonsingleton rejecting interval partition exists.
  Its maximum retained population is one and optimal query depth is two.
  The obstruction does not automatically propagate to a larger initial
  interval.

- **Extremal Hall deficits and root adversary (`TRA-R4`).** — **Bound
  Result.** *Proved on every initial legal ideal interval.* Deficient
  same-cut neighborhoods of minimal or maximal ideals force singleton
  parts in every rejecting interval partition. The corrected additive
  bound subtracts overlap at isolated ideals. A signed neighborhood
  potential gives an adversary-closed family containing the root.
- **Fractional partition alternative (`TRA-R5`).** — *Proved on every
  initial interval.* Either the complete proper rejecting-interval
  incidence system has a rational fractional partition, or an integer
  signed certificate has nonpositive weight on every proper interval and
  positive root weight. The latter forces a singleton on an adaptive
  path and gives a quantitative singleton count. Fractional feasibility
  does not imply a partition or a tree; none of these claims proves
  target absence.

Source: [`tra-sync-results.md`](integer-admissibility/shared-research/tractable-row-atlas/results/tra-sync-results.md).

- **One hidden interval and reconstruction gate (`TRA-S1`).** — **Bound
  Result.** *Proved for the exact common-critical-type, two-arc observation
  model.* The carrier is a fixed known word followed by one fixed-weight
  hidden word with prescribed numerator modulo $3^U$. Its exact diameter
  supplies a decoder gate. Properness requires an omitted arc longer than
  $k+U\ge u$, so at most one spanning tree remains proper. Rooted phase
  is injective on the surviving carrier; canonical phase need not be.
- **Two-edge state progression (`TRA-S2`).** — **Bound Result.** *Proved
  for observations with a nonempty real-word carrier and declared integer
  state windows.* The three-state system is exactly one CRT progression
  modulo $2^{n-\ell+k}3^U$, restricted by pulled-back windows and at most
  three equality points. The licensed genealogy constraints follow from
  its congruences. Emptiness excludes that carrier/window, not all rows;
  survival does not satisfy the omitted edge.
- **Canonical phase multiplicity (`TRA-S3`).** — **Bound Result.** *Proved
  in the positive coprime row context.* A canonical phase contains at most
  $n\lceil\rho_{\mathrm{mech}}/D\rceil$ distinct rooted words, with
  $\rho_{\mathrm{mech}}/D\le(2^{n/u}-3)^{-1}$. The bound uses mechanical
  prefix positions, not an unlicensed minimum-state rooting.
- **Proper long-arc carrier family (`TRA-S4`).** — **Bound Result.**
  *Proved for the displayed row and word family.* Exact observations can
  retain exponentially many rooted words and multiple canonical phases,
  even under forced-triple gates. This is observation capacity only:
  the asymptotic family is already root-excluded and supplies neither a
  hard-regime state survivor nor a prime-determinant family.
- **Decoded-prefix window strengthening (`TRA-S5`).** — **Bound Result.**
  *Proved on every nondecoded carrier of the stated observation model.*
  Every position of the already-known prefix is an integral affine state
  on the existing CRT progression. Their necessary windows give exact
  additional interval pullbacks and a sound carrier exclusion. The
  universal bound is the maximal rooted numerator divided by $D$.
  This adds neither the hidden suffix nor the closing edge and preserves
  physical-carrier properness, even if the zero-hypothesis state is pinned.
- **Single-root projection (`TRA-S6`).** — *Proved on positive coprime
  rows, without a common-triple assumption.* A critical root's two residue
  observations determine its prefix and exact suffix-residue carrier.
  Necessary windows along that prefix yield conditional zero-family
  exclusion. Projecting a proper three-root carrier preserves properness;
  every G2 miss transfers to a proper single-root certificate. Longer-prefix
  and coupled-edge rejection need not transfer. No root selector or uniform
  coverage follows.
- **Pinned-prefix policy recursion (`TRA-S7`).** — *Proved conditional on
  at most one integer candidate per attainable single-root answer.* Prefix
  assignments at a common physical position must agree; distinct positions
  cannot share an integer state on a positive coprime cycle. These give a
  sound joined rejection model without unobserved edges. Exact carrier and
  assignment refinement yields a finite proper-policy recursion. Its failure
  limits the declared query model after the specified initial transcript,
  not every root selector or analytic exclusion method.
- **Constant-answer and first-query barriers (`TRA-S8`).** — *Proved.*
  In the pinned-prefix game, constant admissible queries with a jointly
  nonrejecting assignment certify policy failure; the criterion extends
  through a first proper split having a closed-core child for every choice.
  On the full rooted row language, the extreme word $0^z1^u$ supplies a
  singleton answer to every possible first atomic critical-root query after
  rotation. This is a scoped overdisclosure obstruction, not hardness on
  every filtered cycle-facing prior or a prohibition of existential covers.

- **Critical-root absorption (`TRA-S9`).** — *Proved on positive coprime
  rows for arbitrary compatible atomic critical-root transcripts with an
  unobserved bit.* On one decoded component, its earliest ternary residue
  and known word determine every later atomic answer by the full-$D$
  rational rotation identity. Any query with its critical prefix already
  contained in the observed union is constant on the complete retained
  physical carrier. Common critical type and zero membership are not assumed.
- **Four-observation basis (`TRA-S10`).** — **Bound Result.** *Proved on
  the same row domain for every proper carrier and fixed prior.* Its decoded
  union has at most two components, and at most four original observations
  preserve exactly that union and the physical carrier. The statement is
  branchwise and existential, not a four-query policy or computation bound.
- **Observed-component state system (`TRA-S11`).** — *Proved.* A decoded
  component's binary prefix congruence, earliest ternary residue and common
  state windows parametrize exactly the joined observed-prefix arithmetic.
  The four-observation basis preserves this subsystem and certificates
  derived from the observations. Hidden edges, closure and independent
  information are not supplied by the compression.
- **Pinned-component integer prehistories (`TRA-S12`).** — *Proved
  conditional on one observed component and a singleton necessary entrance
  set $\{x_*\}$.* Every prior-compatible hidden word $H$ is a positive
  integer prehistory ending at $x_*$. Its entrance is
  $(2^{|H|}x_*-\rho(H))/3^{|H|_1}$ in one prescribed ternary progression.
  A zero exists in the carrier exactly when an entrance equals the observed
  forward exit. No exclusion of that equality is asserted.

- **Exact backward carrier generation (`TRA-S13`).** — *Proved in the
  singleton one-component context.* The positive integer inverse branches,
  with fixed length and odd count, generate all hidden prehistories.
  Intersecting their entrances with the prescribed ternary progression and
  retaining the original prior gives exactly the physical hidden carrier;
  the entrance-to-word map is bijective. Applying the universal window
  throughout yields a necessary subfamily whose emptiness excludes zero.
  This supplies a complete local enumerator, not polynomial complexity,
  physical reconstruction from a singleton state, or uniform separation.

- **Forward-conditioned hidden envelope (`TRA-S14`).** — **Bound Result.**
  *Proved in the singleton one-component context.* After a hypothetical
  forward prefix of the hidden connection, the remaining required numerator
  must lie between the exact fixed-weight extrema. This supplies a sound
  nonenumerative rejection test at each depth; at full depth it is closure.
  No early-horizon theorem or proper-observation policy is implied.

- **Common-terminal incoming order (`TRA-S15`).** — **Bound Result.**
  *Proved for equal-length, equal-weight positive integer prehistories with
  one terminal.* Delaying one-positions lowers every raw history state;
  distinct comparable histories are strictly ordered until the end of their
  final differing bit, then merge. No canonical rerooting or rescaling is used.
- **Maximal incoming frontier (`TRA-S16`).** — *Proved in the exact
  singleton-component hidden language.* Every downward-closed state-vector
  test has a surviving history exactly when it has a surviving maximal word.
  Complete two-sided window survival is order-convex. This neither bounds
  frontier size nor preserves equality to the distinguished closing entrance.
- **Ancestral certificate lifting (`TRA-S17`).** — *Proved conditional
  on a certified no-eventual-entry set for least-period-$n$ cycles.* One
  genuine incoming alias meeting that set excludes every zero word in the
  pinned carrier. A certified basin interval qualifies; a cycle-minimum bound
  alone does not. Small-ancestor search reduces to the maximal frontier.
- **Wrong-clock return obstruction (`TRA-S18`).** — *Proved in the
  singleton-component context.* An equal node at unequal incoming offsets
  forces a return of the common terminal in fewer than $n$ steps. Meeting an
  observed forward state yields the corresponding exact return time; the
  length-$n$ seam is closure rather than rejection. Nonperiodic terminals
  admit only synchronized incoming mergers, so this collision rule is
  non-firing there.
- **Ordered unit-entrance switches (`TRA-S19`).** — *Proved for ordered
  actual prehistories with one terminal.* Entrance difference one is
  equivalent to prefixes $1^m00$ and $0\,1^{m-1}01$ followed by the same
  suffix. At zero surplus precision a prior-permitted switch preserves the
  hidden carrier and lowers its states. If the original word is zero, the
  switch supplies a distinct nonzero necklace; neither existence nor universal
  switch availability is asserted.
- **Surplus-precision delayed switches (`TRA-S20`).** — *Proved.* Moving
  the sole one of $0^k1\,0^\ell$ to its last position preserves the full
  hidden ternary residue exactly when $2\cdot3^{B_Q-A}\mid\ell$.
  A prior-permitted switch gives synchronized positive integer histories
  with entrance difference $2^k(2^\ell-1)/3$. Available length, block
  structure and prior membership remain hypotheses.

- **Context-sensitive splicing (`TRA-S21`).** — *Proved.* Equal-composition
  disjoint block changes add as contextual entrance exchanges. Same-carrier
  membership requires the full prior and a total exchange divisible by the
  surplus power of three; closure retains an exact target equality.
- **Valuation disclosure and compensation (`TRA-S22`).** — *Proved.*
  Distinct effective depths below surplus fix the block choices in each
  arithmetic fiber. Disjoint unit local gaps leave at most two chart words
  at zero surplus and one at positive surplus. Any lower-depth cancellation
  requires repeated minimal depth and cancellation of its leading units.
- **Excursion circuit factorization (`TRA-S23`).** — *Proved conditional
  on excursion-splice closure of the prior.* Endpoint differences partition
  into minimal residue-preserving circuits. Ordered endpoints admit a
  monotone carrier path preserving their common state windows. Full rooted
  priors and fixed canonical-root priors on coprime rows satisfy splice closure
  (`TRA-S23a`).
- **Two-excursion compensated trade (`TRA-S24`).** — *Proved in the
  declared binary chart.* Contextual exchanges 1 and 56 jointly preserve
  the surplus-one residue while neither does individually. Transfer to an
  actual retained carrier remains conditional.
- **Denominator-depth circuit bound (`TRA-S25`).** — *Proved.* Clearing
  exchange denominators gives a cyclic zero-sum problem of order
  $3^{\operatorname{DenDepth}+\operatorname{Surp}}$, bounding each
  inclusion-minimal circuit's arity by that order.
- **Fixed-surplus chart counterfamily (`TRA-S26`).** — *Proved for
  unrestricted binary charts and common-terminal integer histories.* The
  circuit bound is attained at every positive denominator depth. Fixed surplus
  alone cannot bound circuit arity within these charts; outside-chart bypasses
  and simultaneous hard-carrier legality/window constraints remain unaddressed.

- **Forward entrance sieve and extension budget (`TRA-S27`).** — *Proved
  in the singleton-component context.* A finite interval in the incoming
  congruence class, followed by actual forward terminal, weight and prior
  checks, generates the exact physical hidden language. For positive hidden
  weight its size is at most $\lceil2^{n-q}x_*/3^{u-A}\rceil$; extending
  the component at the same earliest root halves the unrounded budget per
  added bit, not the actual family size. Zero hidden weight is separate.
- **Upper-window upper-cone invariance (`TRA-S28`).** — *Proved.* The
  window-surviving hidden language is an incoming-order upper set. Every
  surviving word retains its entire strict upper cone and minimum outgoing
  excursion arity. Upper windows can remove an obstructed starting word but
  cannot create a monotone bypass above one that survives.
- **Upper-cone monotone reachability (`TRA-S28a`).** — *Proved from
  `TRA-S28`.* Upper-window filtering preserves every bounded-excursion
  monotone reachability set from a surviving history. The underlying cone,
  maximality and minimum-arity identities are imported from `TRA-S28`.
- **Thin complete-fiber covers (`TRA-S29`).** — *Proved for unrestricted
  fixed-composition words.* If every moving one shifts by one except the
  last, which shifts by two, same-residue endpoints have no intermediate
  word in the complete residue fiber. Any prior retaining both preserves
  this cover; no splice closure is needed.
- **Unbounded whole-fiber interpolation arity (`TRA-S30`).** — *Proved
  for complete residue fibers and compatible positive integer histories.*
  At every surplus and every excursion count $m\ge3$, an explicit thin
  cover forces an $m$-excursion edge on any monotone path between its
  endpoints. Joint hard-carrier realization is not established.
- **One-excursion escape from the cover family (`TRA-S31`).** — *Proved
  in the constructed fibers; ordinary canonical-cut transfer conditional
  on embedding.* Moving the first one by $2\cdot3^{\operatorname{Surp}}$
  gives an upward escape outside the endpoint interval. Every admitted
  ordinary canonical embedding retains this escape, which also survives
  upper windows whenever the starting history does.
- **Two-spaced upper-word rigidity (`TRA-S32`).** — *Proved for thin
  same-residue pairs.* Upper one-position gaps at most two force zero
  surplus and precisely a leading scaled unit-gap switch with one balanced
  excursion. This applies to an upper word at the mechanical suffix ceiling,
  not to every word lying below that ceiling.

- **Physical zero budget for exchange arity (`TRA-S33`).** — *Proved for
  binary block charts.* With $m$ nontrivial blocks, hidden length/weight
  $(N,U)$ and denominator depth $k$, one has $m\le\min(U,N-U)$ and
  $m<k+1+\sqrt{2(N-U)/\log_2 3}$. Circuit arity also obeys `TRA-S25`.
  This is a physical support bound, not an algorithmic lower bound.
- **Unchanged sparse-family transfer obstructions (`TRA-S34`).** —
  *Proved using CC-R11.* First-critical geometry forces
  $n<4(U+\operatorname{Surp})+2d_2+4$. The unchanged `TRA-S26`
  construction can fit this context only at its base parameters
  $(k,\operatorname{Surp},m)=(1,0,3)$; the explicit `TRA-S30` construction
  requires $m+\operatorname{Surp}\le6$. These necessary restrictions
  precede state-window and canonical tests and do not cover denser variants.
- **Coarse-precision properness frontier (`TRA-S35`).** — *Proved for
  the complete full-rooted row prior.* With
  $\beta=\lfloor(n+u-\lfloor\log_2D\rfloor-z)/2\rfloor$,
  dyadic precision $b\ge\beta$ has a singleton answer at every ternary
  precision. All-answer properness is downward closed in both precisions;
  ternary precision saturates at $u$. Thus $b<\beta$ and the first failure
  in each finite ternary column exactly determine the properness frontier.
- **One-bit connected-query normalization (`TRA-S36`).** — *Proved.*
  Consecutive critical types disclose exactly zero, one, or two bits beyond
  the first critical endpoint. On row $(22,13)$, the root-zero $(1,4)$
  answer followed by root-one $(1,5+w_0)$ is exactly same-root $(2,5)$
  plus that boundary word. Shared G1 transport is the corresponding actual
  boundary-bit/window test, with at most 18 children and two surviving
  integers per first answer. No extra arithmetic coupling or physical
  reconstruction follows merely from state pinning.
- **One-bit transport absorbed by marginals (`TRA-S36a`).** — *Proved
  in the row-22 query model.* Nonempty shared transport is equivalent to
  nonemptiness of both the refined root-zero and root-one G1 sets. The
  physical residue constraints force the edge residual to be divisible by
  a modulus larger than its entire allowed interval. No joint-only miss
  beyond those marginals is possible.
- **Dense one-defect thin covers (`TRA-S37`).** — *Proved for complete
  residue fibers.* The words $(101)^k1001100$ and $(011)^k0100101$ have
  numerator difference $3^{2k+4}$ and form surplus-zero/one covers with
  $k+2$ excursions. Exactly one upper one-position gap is three; all others
  are at most two. Common trailing-zero padding preserves the cover, while
  canonical embedding requires positive padding and the stated density bound.
- **Matched block-translation mechanism (`TRA-S37a`).** — *Proved for
  affine branch maps.* A common block translation and compensating tail
  preserve a fixed entrance difference under arbitrary repetition. An
  ordered repeating block with positive translation necessarily has negative
  determinant. The dense cover family uses two cuts of the negative cycle
  $-7\to-10\to-5\to-7$; global positive-row transfer is separate.
- **Numerator-progression fiber sieve (`TRA-S38`).** — *Proved.* The
  exact fixed-composition residue fiber is recovered by enumerating its
  extremal numerator interval modulo $3^{U+\operatorname{Surp}}$, decoding
  each dyadic parity cylinder, and checking weight, exact numerator and prior.
  At most $\lceil2^{N-U}/3^{\operatorname{Surp}}\rceil$ numerators are
  tested. The auxiliary zero decoder state is not a positive cycle state.
- **Canonical critical covers with empty states (`TRA-S39`).** — *Proved
  for an explicit canonical two-root family.* Trailing-zero padding embeds
  the dense covers into positive coprime rows $(n,u)=(7k+9,4k+5)$,
  $k\ge3$, with one observed component, surplus one and distinct canonical
  phases. Their cover arity is $k+2$, but their common observed prefix
  already violates the universal state window. This is not a
  window-surviving hard-carrier construction or a minimum-escape bound.
- **Dense-fiber finite-defect reduction (`TRA-S40`).** — *Proved.* Every
  unpadded dense-fiber word has affine terminal $-35/32$ from an integer
  entrance $-\ell$, with $\ell\equiv7\pmod{3^{\operatorname{Surp}}}$.
  Its first $3k+2$ bits are actual negative parity dynamics and its next
  bit is the first mismatch. A fixed five-bit tail set therefore gives an
  exact prehistory/weight/congruence characterization. A third explicit
  surplus-zero word is incomparable with the lower cover endpoint. This
  reduction alone does not classify the full fiber; `TRA-S41` does.
- **Exact dense fibers and unbounded upward escape (`TRA-S41`).** —
  *Proved for the unpadded complete arithmetic fibers.* Surplus one has
  exactly the two dense endpoints for every $k\ge0$; surplus zero has
  exactly those endpoints and the incomparable $K_k$ for $k\ge1$,
  with the four-word $k=0$ exception stated separately. Every surplus at
  least two is a singleton. At surplus zero for $k\ge1$, or surplus
  one for $k\ge0$, the lower endpoint's unique strict upward successor
  requires $k+2=(N-1)/3$ excursions. This refutes a uniform bounded-excursion escape claim in
  these full fibers, including compatible positive prehistories without
  upper windows; canonical hard-carrier transfer remains separate.
- **Constant-padding collapse of escape resistance (`TRA-S42`).** —
  *Proved.* For every $k\ge2$, adding any common padding of at least six
  zeros admits an explicit one-excursion escape at surplus zero, one or
  two, with numerator difference $49\cdot3^{U+2}$. Thus the minimum
  escape becomes one independently of rank, including restoration of a
  nontrivial surplus-two fiber. In the `TRA-S39` canonical embedding this
  bypass is physical and phase-distinct for $k\ge6$, but the common
  component state remains empty. No minimal-padding claim is made.
- **Positive cost of a negative-cycle shadow (`TRA-S43`).** — *Proved
  for actual integer parity histories.* Following $k$ repetitions of a
  negative periodic word of length $m$, weight $b$ and periodic point $-a$
  forces entrance $2^{mk}j-a$ and exit $3^{bk}j-a$, $j\ge1$.
  For the dense lower family, a surviving upper window necessarily has
  $V\ge6\cdot9^k-10$; compatible positive terminals have the exact
  parametrization in the result. No row or closure hypothesis is needed.
- **Finite critical-window domain for the dense lower family
  (`TRA-S44`).** — *Proved using imported CC-R11.* On a positive coprime
  row with $0<z<u$ and $D>1$, a hidden word $H_k^-0^\ell$ after a
  decoded component containing its earliest critical prefix, at surplus
  zero or one, can have a positive prehistory inside the universal row
  window only if $n\le4095$ and $k\le376$. This is a necessary finite
  reduction for that family; it neither certifies a surviving carrier nor
  bounds escape arity for arbitrary hidden words.
- **Negative-shadow odd-mass dilution (`TRA-S45`).** — *Proved.* A
  window-surviving hidden word containing a repeated fixed negative integer
  period must have additional odd mass plus surplus proportional to the
  repeated block's odd mass, up to the explicit determinant-deficit term.
  With bounded additional odd mass and surplus, CC-R11 makes its ambient
  row domain effectively finite even under arbitrary zero padding. This
  does not constrain distributed or nonperiodic sources of large arity.
- **Uniform dense critical-window exclusion (`TRA-S46`).** — *Proved
  with exact finite certificate.* For every positive coprime row, no padded
  dense lower history $(101)^k1001100\,0^\ell$, $k\ge1$, can satisfy
  both hidden/component upper windows, the required component weight and
  surplus zero or one at its first-critical prefix. TRA-S44 reduces the
  problem to $n\le4095$, $k\le376$; independent finite coverage and
  terminal-progression replay discharge TW-DENSE-WINDOW. No canonicality,
  properness, extra ternary-residue or zero-fiber assumption is needed.

- **Exact odd-suffix interface (`TRA-S47`).** — *Proved for unrestricted
  upward residue cones.* Nondecreasing suffix displacements are recognized
  by a reverse ternary carry recurrence, with a finite slack-dependent
  head-length/carry interface and the exact shifted head congruence retained.
- **Two-mode suffix stabilization (`TRA-S48`).** — *Proved.* The only
  reachable recurrent modes are frozen displacements and $1^{m-1}2$.
  At fixed trailing slack all other displacement paths form a finite
  exceptional language; suffix length two suffices for stabilization at
  slack zero through five. No uniform bound over growing slack follows.
- **Dense one-slot head barrier (`TRA-S49`).** — *Proved.* No ordered
  one-slot extension of the dense lower core realizes the shifted residue
  required by the nontrivial recurrent suffix mode, even at surplus zero.
- **Complete odd-suffix persistence (`TRA-S50`).** — *Proved.* For each
  fixed slack and sufficiently long odd suffix, the dense lower upward cone
  consists exactly of the two inherited endpoints at surplus zero or one,
  giving minimum escape arity $k+2$; higher surpluses leave only the baseline.
  Actual prior admission and integer-window realization remain separate.
- **Critical root/exit capacity (`TRA-S51`).** — *Proved.* Joint root
  and first-critical-exit windows bound the root logarithm with exact
  residual-odd-mass, determinant-deficit and overshoot coefficients.
- **Two-shadow slack inequality (`TRA-S52`).** — *Proved under actual
  hidden and component window survival.* Simultaneous dense-core and odd-run
  growth forces a positive rate gap to be paid by trailing slack or
  determinant deficit, without bounded remaining odd mass as a hypothesis.
- **Fixed-slack effective finiteness (`TRA-S52a`).** — *Proved using
  `CC-R11`.* At surplus zero or one, each fixed trailing slack permits only
  an effectively finite domain of joint critical/window realizations of the
  odd-suffix family. Emptiness of that domain is not proved.

- **Signed suffix/defect correspondence (`TRA-S53`).** — *Proved for
  isolated suffix codes.* An admissible carry determines an exact signed
  parity prefix and a unique defect tail whose odd count equals the prefix's
  even count and whose numerator is prescribed exactly. This is an auxiliary
  encoding of incoming-word arithmetic, not a negative-row closure result.
- **Formal room and positive lift (`TRA-S54`).** — *Proved; positive
  interpretation conditional on actual terminal-compatible histories.* Room
  follows from the dyadic valuation of the isolated numerator. For room less
  than suffix length, the physical positive suffix is an exact dyadic lift
  of the residual signed seed; the first opposite parity occurs at the stated
  length. Formal padding is not identified with physical bits.
- **Slack-uniform signed capture barrier (`TRA-S55`).** — *Proved.* An
  admissible carry whose signed prefix reaches minus one by the suffix length
  is necessarily the frozen carry zero or shifted carry one, independently
  of trailing slack. No universal capture conjecture is assumed.
- **Small-escape noncapture condition (`TRA-S55a`).** — *Proved for
  complete dense-head cones and retained-prior intersections.* An escape
  with fewer than $k+2$ excursions must avoid signed capture through its
  first $m$ steps. Noncapture alone supplies neither a tail nor an escape.
- **Carry-55 head lift and bypass (`TRA-S56`).** — *Proved in unrestricted
  residue cones; physical transfer conditional.* A uniform head identity
  converts any matching exact defect tail into a one-excursion escape with
  entrance shift minus 441. An explicit tail works at odd length five and
  trailing slack at least eight. Canonicality, critical-window realization
  and exact closing entrance remain separate obligations.
- **Rational defect first arrival (`TRA-S57`).** — *Proved.* A binary
  ending-in-one word of weight $b$ has numerator $\operatorname{Mag}3^b-1$
  exactly when it is the actual first-arrival word to zero from
  $-\operatorname{Mag}+3^{-b}$. Such a word is unique across all lengths.
- **Rational sign barrier (`TRA-S57a`).** — *Proved on rationals with odd
  denominator.* Inputs in $(-1/3,0)\cup(0,\infty)$ never reach zero under
  the actual parity map.
- **Successful-exponent isolation (`TRA-S58`).** — *Proved.* A successful
  defect weight $b$ with tail length $\operatorname{DefLen}$ is the only
  successful weight in its congruence class modulo
  $2^{\max(1,\operatorname{DefLen}-2)}$. The proof uses forced parity replay
  followed by the rational sign barrier, not finite-search extrapolation.
- **Carry-55 failure progression (`TRA-S59`).** — *Proved.* At every
  $m=5+192j$, $j\ge1$, the exact carry-55 suffix target has no word at any
  length or slack. Other carries and physical critical-row admission remain
  outside this conclusion.
- **Defect arithmetic avoidance (`TRA-S60`).** — *Proved.* Every positive
  arithmetic progression contains an infinite subprogression of failed
  defect weights for a fixed positive integer magnitude. No density or
  effective discovery bound is asserted.
- **Finite affine-ray avoidance (`TRA-S60a`).** — *Proved.* Finitely many
  defect weights affine in one integer parameter, each with positive integer
  slope and fixed positive integer magnitude, fail simultaneously on an
  infinite subprogression of any parameter progression.
- **Finite periodic-carry obstruction (`TRA-S61`).** — *Proved conditional
  on certified eventual periodicity of the supplied signed orbits.* Every
  progression of suffix lengths contains a subprogression on which all
  carries in a fixed finite set of integers at least two lack isolated
  suffix codes at every slack. Head and physical admission remain separate.
- **Finite-state authorization limit (`TRA-S61a`).** — *Proved for a
  deterministic finite-state scanner with time-homogeneous rules and
  eventually periodic inputs.* Sound authorization from the finite carry
  set occurs only finitely often. Arbitrary external inputs or unbounded
  arithmetic storage are not included.
- **Complete-cone finite-repertoire limit (`TRA-S62`).** — *Proved under
  `TRA-S61`'s periodicity hypothesis.* For surplus zero or one, a common
  arithmetic failure progression defeats every fixed excursion budget
  below $k+2$ when carries are restricted to the supplied repertoire plus
  zero and one. The inherited $k+2$ partner remains in the unrestricted cone;
  no actual critical-window survivor or exclusion of other carries follows.
- **Valuation ladder and exact minimum slack (`TRA-S63`).** — *Proved.*
  Successive positive residual valuations recover the forced one-positions
  of a defect tail; exact exhaustion after its prescribed odd count is
  equivalent to existence. Every longer solution merely appends zeros.
  Combined with `TRA-S53`, this gives the exact minimum slack for isolated
  suffix admission, with the zero-even-count case stated separately.
- **Late carry-55 tail and uniform bypass (`TRA-S64`).** — *Proved by an
  explicit algebraic word identity and `TRA-S56`.* At suffix length 146,
  the minimal defect word has length 80 and weight 51, yielding a tail of
  length 223 and a one-excursion bypass for every $k\ge2$, $\ell\ge80$,
  at surpluses zero, one and two. This rules out no-success extrapolation
  beyond 128, not eventual absence after an unspecified larger threshold;
  canonical and critical-window admission remain unproved.


- **Dense-history canonical slack (`TRA-S65`).** — *Proved; existing import.*
  Exact one-position envelope and geometric slack threshold for a canonical
  component prefix; no actual-history or tail-existence conclusion.
- **Odd-root valuation and history progression (`TRA-S66`).** — *Proved;
  existing import.* Canonical rooting fixes the slack by an exact dyadic
  valuation. The two CRT classes and peak caps parametrize the declared
  positive hidden histories, with component/prior/closure tests still separate.
- **Specified carry-55 head penalty (`TRA-S67`).** — *Proved; existing import.*
  The audited head costs strictly more than five units over the baseline
  geometric envelope. This is not a lower bound for all heads at carry 55.
- **Cheaper same-carry heads (`TRA-S68`).** — *Proved; physical admission
  conditional.* Early two-position corrections give normalized increments
  392 and 399, preserve respectively surplus zero and surplus at most one,
  and have respectively one and two excursions. Positive integer histories
  and their upper windows inherit from the baseline by terminal order.
- **Exact canonical facet removal (`TRA-S69`).** — *Proved.* Both corrected
  heads have exactly the common later-position envelope; the old head adds
  the initial facet. Later/tail obstructions and realization remain separate.
- **Two-position precision frontier (`TRA-S69a`).** — *Proved by modular
  identities.* The complete bounded position rectangle has eight, three and
  one allowed pairs at surpluses zero, one and two. No nontrivial surplus-two
  correction exists in this rectangle; no complete-fiber exclusion follows.
- **Padding rotation and target transport (`TRA-S70`).** — *Proved.* Fixed
  integral lifts force all available padding cuts onto one initial-zero
  rotation family, with equal component weights/exits and combined state
  windows. Canonicality permits only the odd-terminal cut; the full determinant
  defect scales by the same power of two. Critical observations need not agree.
- **Translated-splice headroom/precision budget (`TRA-S71`).** — *Proved for
  a fixed equal-composition splice.* Odd context bits trade ternary precision
  for canonical headroom; zeros lose headroom. The resulting placement bound
  does not cover redesigned or compensated exchanges.
- **Conditional canonical escape (`TRA-S72`).** — *Proved under explicit
  baseline, envelope and retained-prior admission hypotheses.* The surplus-one
  correction yields a two-excursion canonical escape with no additional upper
  window obligation. If the determinant does not divide 399, the two canonical
  words witness proper physical ambiguity. No survivor or zero completion is
  constructed.
- **Four-position surplus-two repair (`TRA-S73`).** — *Proved; physical
  admission conditional.* A uniform head correction at every $k\ge4$ retains
  carry 55 and every supplied tail, has one excursion and normalized increment
  369, and preserves surplus at most two. Its initial envelope drops from
  $8-x$ to $8-2x$; later facets and original-prior admission remain. The
  two-position rigidity does not extend to this larger correction class.
- **Complete fixed-carry head reduction (`TRA-S74`).** — *Proved.* Every
  incoming head at room three and carry 55 is captured by a tail-independent
  numerator progression with at most $\lceil2^{k+7}/3^{\operatorname{Surp}}\rceil$
  candidates and a unique exact word decoder. This is the complete fixed-head-
  length class, not all carries or the whole incoming cone.
- **Head–tail canonical cost separation (`TRA-S75`).** — *Proved.* The exact
  optimized canonical slack is the maximum of the head and fixed-tail costs.
  The tail floor is independent of rank and exceeds its minimum padding by
  at least one. Excess above the combined baseline/tail floor isolates the
  remaining head cost; no physical realization is inferred.
- **Fixed-connector rank extension (`TRA-S76`).** — *Proved.* Inserting
  $101$ immediately before the connector $1001101111$ preserves a head's
  gap, precision and whole-word excursion count. Its exact canonical demand
  reaches a rank-independent plateau after six insertions on positive-$D$
  slopes. This does not prove stabilization of the complete head class.
- **Canonical-budget numerator cap (`TRA-S77`).** — *Proved.* Exact ordered
  position maxima give a complete bounded numerator search for affordable
  heads. With bounded headroom and $x-\lambda_3=O(1/U_0)$, the candidate
  count is $O(U_0/3^{\operatorname{Surp}}+1)$, an algorithmic upper bound
  for that budget, not an unrestricted complexity claim.
- **Fixed-template slack periodicity (`TRA-S78`).** — *Proved for a declared
  finite repertoire.* Beyond explicit plateau/tail thresholds, rational slope
  $a/b$ gives excess-cost and minimizing-label period dividing
  $b/\gcd(2a-3b,b)$. Precision and arity restrictions preserve this statement.
  It does not exclude later heads outside the repertoire.


- **Exact negative-integer mismatch depth (`TRA-S79`).** — *Proved.* Every
  fixed-carry head is an actual negative-integer itinerary for exactly
  $3k+2$ bits before its first wrong branch; its full affine endpoint is
  $-1795/256$ from $-(\operatorname{Gap}(P)+7)$.
- **Seventeen-block negative-prehistory normal form (`TRA-S80`).** — *Proved.*
  The compatible prefix ends at one of 17 fixed eight-bit interfaces.
  Negative start, endpoint, weight, surplus congruence and full incoming
  bounds give an exact bijection with the head class; terminal possibilities
  alone do not imply realization.
- **Positive–negative prefix coupling (`TRA-S81`).** — *Proved conditional
  on a positive replacement history.* The prefix endpoint is
  $3^{2k+3-|B|_1}\operatorname{CoreLift}-\operatorname{TermMag}(B)$.
  Its start-difference valuation restates the existing odd-lift relation.
- **Constant-gap insertions are negative cycles (`TRA-S82`).** — *Proved
  for insertions within the actual integer prefix.* One-rank repetitions
  are the three phases of the negative cycle $\{-5,-7,-10\}$.
  Capture is equivalent to terminal block `01101111`; neither capture nor
  extension closure proves budget-preserving deletion or seed completeness.
- **Uniform terminal-demand disappearance (`TRA-S83`).** — *Proved.*
  For every catalogue block and $\lambda_3\le x<2$, terminal demand is at
  most $17-k(2\lambda_3-3)$. In particular, $k\ge102$ suffices for the
  full head's canonical demand to equal that of its true negative prefix.
- **Near-critical negative starting-magnitude bound (`TRA-S84`).** — *Proved.*
  A fixed head budget and $0\le x-\lambda_3\le C/U_0$ imply an explicit
  $O_{\operatorname{Budget},C}(k)$ bound on the negative starting magnitude.
  This is `TRA-S77` in orbit coordinates, not a bound on cycle-capture time.
- **Captured-head deletion has one terminal budget gate (`TRA-S85`).** —
  *Proved.* Capture by time $3k-1$ makes one-turn deletion preserve the
  complete incoming head class and gap. At a fixed source budget and
  predecessor slope $x'\ge x$, affordability is equivalent to
  $(k-1)(3-2x')+3+3x'\le\operatorname{Budget}$. For $x\ge\lambda_3$,
  budget six and $k\ge12$, or budget eight and $k\ge3$, suffice.
  This deletion criterion alone supplies neither capture nor physical admission;
  the later finite-seed reduction is `TRA-S86`–`S88`.
- **Captured-head absolute start and entry bounds (`TRA-S86`).** — *Proved.*
  In the complete fixed-room carry-55 head class, a captured head starts at
  magnitude at most 448 and first enters the negative three-cycle by step
  322. Its exact odd-density defect fixes the two first-entry phase counts;
  no affordability or general negative-orbit convergence is assumed.
- **Avoiding-head finite rank and magnitude (`TRA-S87`).** — *Proved.*
  Avoiding heads have rank at most 107 and starting magnitude at most 554.
  Every head therefore has gap at most 547, giving at most
  $\lfloor547/3^{\operatorname{Surp}}\rfloor$ heads per rank and no heads
  at surplus six or greater. The proof uses the strict expansion rate
  $(26/9)^2/8>1$ and the fixed terminal catalogue.
- **Complete head stabilization and finite seed reduction (`TRA-S88`).** —
  *Proved.* Every full head class at rank $k\ge108$ is the fixed-connector
  extension of its rank-108 class, preserving gap, surplus, excursion count
  and head demand for $\lambda_3\le x<2$. The complete base class is
  decidable from 441 exact numerator candidates; that finite test has not
  been performed here. This is not a theorem about other carries or physical
  zero-witness coverage.


- **Nonrepeating negative-path growth (`TRA-S89`).** — *Proved.* A finite
  loss factor for distinct small odd magnitudes bounds every nonrepeating
  path below by its start times $(3-1/K)^U/2^N$, for any fixed odd cutoff
  $K\ge3$. No carry, room or affordability assumption is used.
- **Supercritical capture with controlled terminals (`TRA-S90`).** — *Proved.*
  Uniform affine length/weight with odd density greater than $1/\lambda_3$
  and subexponential terminal magnitudes force repetition by the endpoint
  at sufficiently large rank, without a starting-magnitude cap.
- **Terminal-cycle density trichotomy (`TRA-S91`).** — *Proved.* For a finite
  terminal set, less dense cycles allow only bounded ranks; matched cycles
  force bounded transients. Denser cycles permit a compensating transient
  defect, without asserting existence of that mode for every cycle.
- **Finite renewal containment and exact grading (`TRA-S92`).** — *Proved
  with explicit closure hypotheses.* Excluding denser periodic terminals
  gives finite-template containment. Exact semilinearity holds for the
  complete history class with a fixed finite set of affine grading offsets;
  branch compatibility and a length congruence determine its rank step.
  Extra admission filters require separate preservation arguments.
- **Bounded affine errors do not imply semilinearity (`TRA-S92a`).** —
  *Unrestricted inference falsified by a proved counterexample.* Selecting
  $(101)^k1$ at powers-of-two ranks and $(101)^k$ otherwise gives bounded
  grading errors and matched periodic terminals but nonsemilinear grading.
- **Denser-cycle transient counterfamily (`TRA-S93`).** — *Proved.* The
  negative history $0^k1^{2k}$ from $-2^k$ to $-1$ has total odd density
  $2/3$ and transient length $k$, compensated by the density-one fixed cycle.
- **Corrected drift and positive-row boundary (`TRA-S94`).** — *Proved.*
  A sufficient recurrence gate compares drift minus the explicit odd-step
  loss with log terminal magnitude. Uncorrected divergent drift alone is
  not the proved gate. Full positive-$D$ rows have drift
  $-\varepsilon_{n,u}<0$, so any subsegment transfer remains additional.
- **Cutoff-free distinct-departure bound (`TRA-S95`).** — *Proved.*
  Nonrepeating negative paths satisfy
  $y_N/y_0\ge2^{-N}\prod_{j=1}^U(3-1/(2j+1))$,
  dominating every TRA-S89 cutoff bound. The normalized odd-factor product
  is at most $(3/(2U+3))^{1/6}$.
- **Balanced-row segment allowance (`TRA-S96`).** — *Proved.*
  On every positive-$D$ row the canonical ceiling-mechanical word has
  every finite cyclic-segment score below $8/3$, including repeated laps.
  Bounded odd-count discrepancy gives an explicit polynomial/exponential
  allowance bound. No surviving-prior or zero-fiber membership is asserted.

- **Fixed-channel composition and reconstruction boundary (`TRA-S97`).** —
  *Proved.* A fixed odd-phase channel's drift and DistinctScore depend on
  its bridge only through the endpoint-height difference. Equal channel
  endpoints can retain different exact numerators and full-row residues.
  All indexed adjacent-channel lengths reconstruct the bridge, so the
  statement is not a limitation on all segment methods or a proved
  zero/nonzero collision.

Source for the following phase-minimality results:
[`tra-phase-minimal-results.md`](integer-admissibility/shared-research/tractable-row-atlas/results/tra-phase-minimal-results.md).

- **Phase-injective principal downset and geometry (`TRA-S98`).** — *Proved.*
  A mechanical-prefix principal downset is injective in full raw phase when
  its prefix power exceeds the mechanical root ceiling. Every member is
  fully phase-minimal. Exact cap geometry and a bounded-error meet
  retraction are proved; the retraction does not preserve phase.
- **Retained population (`TRA-S99`).** — *Proved.* A necklace construction
  bounds the downset population from below and gives the stated relative
  bound against the coprime legal language, without a coprime suffix assumption.
- **Uniform logarithmic trimming (`TRA-S100`).** — *Proved using Bugeaud's
  Theorem 1.1 (1.2).* Every sufficiently large positive coprime row admits
  logarithmic trimming, near-maximal support/height/bottom/area and an
  inverse-polynomial retained fraction. No complexity lower bound follows.
- **Near-critical unbounded exposure (`TRA-S101`).** — *Proved.* Upper
  convergents admit fully minimal caps with normalized proper-filter
  exposure growing at least quadratically. This refutes ambient no-wrap
  necessity, not a zero-restricted hypothesis.
- **Height-two cube and rational-state window (`TRA-S102`).** — *Proved.*
  An exponential cube occupies distinct minimal phases, with large support,
  bottom count, defect and a selected linear plateau bound. On sufficiently
  large upper-convergent rows all its rational states meet the retained lower
  window; integral genealogy is not established.
- **Strict-record specialization (`TRA-S103`).** — *Proved using stated
  packet imports.* Trimming 27 levels after the 75-bit prefix certifies the
  displayed-row downset. Its maximal member has explicit nonzero phase by
  the primitive positive-cycle defect floor; no primality assumption is used.
- **Remaining zero compatibility (`TRA-S104`).** — *Proved.* The prefix
  fixes at most one integral root in the certified downset; zero existence
  is exactly membership of that root times the determinant in its numerator
  image. This is a decoder boundary, not zero exclusion.

Source for the following rejection and coverage results:
[`tra-phase-rejection-results.md`](integer-admissibility/shared-research/tractable-row-atlas/results/tra-phase-rejection-results.md).

- **Cofactor–factor multiplicity (`TRA-S105`).** — *Proved.* A rational
  height-sensitive state envelope and distinct cofactor-scaled states bound
  the multiplicity of equal cyclic factors. At cofactor one, sufficiently
  long factors must distinguish all physical starts; no minimum-root
  identification or determinant primality is assumed.
- **Uniform cube rejection (`TRA-S106`).** — *Proved.* The isolated-swap
  height-two cube has the stated uniform factor-count ceiling. On the
  displayed row, length 79 rejects all its members analytically. The
  scalable row-family corollary retains an explicit strict exponent condition.
- **Odd-run cofactor bound (`TRA-S107`).** — *Proved.* A long odd run from
  a low-height state forces a large full cofactor. The maximal prefix cap
  is zero-excluded on the displayed row and has exponential cofactor growth
  under logarithmic trimming on sufficiently large rows.
- **Constant-height run restriction (`TRA-S108`).** — *Proved.* Repeated
  mechanical gap blocks give a cofactor-sensitive run bound. Every zero
  has short constant-height runs at the stated exact cutoff; runs count
  distinct cyclic odd indices, not repeated laps.
- **Zero-complete distributed support (`TRA-S109`).** — *Proved.* Every
  zero has support and bottom count of order at least $u/\log u$.
  On the displayed row their floors are $1403347402$ and $701673701$,
  and zero-height runs have length at most 97. Deep prefix downsets are
  rejected; coverage by the earlier shorter head downset is not proved.
  The support-to-bottom conversion is the existing SDP-R18l.8.
- **Tail-anchored minimal counterfamily (`TRA-S110`).** — *Proved.* A
  fixed mechanical odd suffix certifies full phase-minimality. Displayed-row
  height-two members satisfy the 97-site zero-run restriction but fall
  outside the prior head downset; this is not an actual-zero counterexample.
- **Persistent extra height outside the cube (`TRA-S111`).** — *Proved.*
  A legal $1,2,2,1$ pattern in the certified head downset refutes cube
  coverage from minimality, fixed support and height two alone. No extension
  or counterexample to the factor estimate on the larger class is asserted.
- **Temporal localization of neutral zero removals (`TRA-S112`).** —
  *Proved corollary of RWZ-R6 and RWZ-R29b.* The retained root window forces
  displayed-row ordinary removal span at least $u-121$. This is measured
  in the canonical cut and is neither a cardinality bound nor an exclusion
  of short cyclic intervals crossing that cut.

Source for the following head-rejection and adjacent-root results:
[`tra-head-closure-results.md`](integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md).
These assume the stated positive coprime domain, $u\ge64$,
$19/12<n/u<65/41$, and $m_{\mathrm{mech}}<2^{75}$.

- **Reference head and first legal departure (`TRA-S113`).** — *Proved.*
  The specified 19-bit rational reference matches the required mechanical
  head; its exact dyadic mismatch valuation combines with the legal
  first-departure orientation. No negative-integer realization is imported.
- **Enlarged head-downset rejection (`TRA-S114`).** — *Proved.* Four exact
  candidate-root certificates reject the entire 73-bit mechanical head
  downset, hence also the original 75-bit downset, on the displayed row
  and throughout the stated uniform domain. No tail geometry, height,
  minimality or lower-state-window assumption is used.
- **Twenty-six first-departure classes (`TRA-S115`).** — *Proved.* Every
  zero first departs by odd index 45 and has one of the 26 specified
  mismatch valuations. Coverage by the now-rejected original head downset
  is equivalent to full-row exclusion in this domain and remains unproved.
- **Adjacent-layer root progression (`TRA-S116`).** — *Proved necessary
  conditions.* The adjacent head layer has 16 candidate roots spaced by
  $2^{71}$, with the stated residue modulo 81. The actual root ceiling and
  legal realization remain required; the optional lower window removes
  the base candidate.
- **Three-terminal-position rejection (`TRA-S117`).** — *Proved.* The
  adjacent head class with three fixed terminal mechanical odd positions
  is zero-excluded by an absent ternary lift, at every legal middle geometry.
- **Two-terminal-position restrictions (`TRA-S118`).** — *Proved necessary
  conditions.* Fixing two terminal mechanical odd positions leaves two
  candidate roots and the stated two tail-height residue classes for each.
  TRA-S127 subsequently excludes both fibers on the same TRA-HC domain.
- **Conditional full minimality and neutral endpoints (`TRA-S119`).** —
  *Proved implications about hypothetical zeros.* Any realization of the
  larger root is fully minimal and unique. A proper zero descendant of a
  smaller-root realization must have the larger root and change coordinates
  from 46 to $u-3$, with the specified first height drop. TRA-S127 later
  excludes these antecedents on TRA-HC; no neutral-removal existence follows.

- **MCC and minimal-zero reduction (`TRA-S120`).** — Exact equivalence of MCC with no-wrap minimal zeros; independent no-wrap rejection makes it equivalent to full-row exclusion.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **First-crossing cofactor separation (`TRA-S121`).** — Zero-parent crossing and restoration children have explicit denominator lower bounds; no neutral endpoint is inferred.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Early parity disagreement (`TRA-S122`).** — On the binary-seam strip, a crossing child differs from the nearby integer at parity position 2, 3 or 4.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Fixed-boundary carry admission (`TRA-S123`).** — Shared rational-root boundaries give a necessary carry progression and width test, without legal completion.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Global clean-window packing (`TRA-S124`).** — Integral-state separation gives the global support/component bound and the stronger support floor.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Support-forced exposure and rung (`TRA-S125`).** — Explicit no-wrap rejection criterion and rung floor from clean-window support; strict exposure requires support at least two.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Height-one component rejection (`TRA-S126`).** — A factor-language bound rejects height-one zeros with too few support components, regardless of minimality or exposure.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-mcc-results.md).

- **Adjacent mechanical-head exclusion (`TRA-S127`).** — **Bound Result.**
  *Computer-assisted proved.* Sixteen exact prefix-density certificates
  close $\operatorname{PrefDown}_{25}$, including both S118 root fibers,
  on the complete TRA-HC domain. Every remaining zero has first support
  at most 43 and first physical departure at most 67. No full-row exclusion
  or minimum-state rooting is inferred.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md#tra-s127--exclusion-of-the-adjacent-mechanical-head-downset).

- **Exceptional first-departure head exclusion (`TRA-S128`).** — **Bound
  Result.** *Computer-assisted proved.* The $r=43,L_{44}=0$ first-departure
  head gives one residue class modulo $2^{70}$. Thirty-two exact prefix-density
  certificates cover every representative below the TRA-HC root ceiling and
  exclude that head class. No persistence, MCC, or full-row exclusion follows.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md#tra-s128--exceptional-first-departure-head-exclusion).

- **Exhaustive 45-bit mechanical-head exclusion (`TRA-S129`).** — **Bound
  Result.** *Computer-assisted proved.* Two independently replayed exact
  implementations exclude all $2^{30}$ roots below $2^{75}$ with the common
  45-bit reference head. On TRA-HC every hypothetical zero has first support
  at most 28 and first physical departure at most 43. This is not full-row
  exclusion or MCC.
  [Statement and proof](integer-admissibility/shared-research/tractable-row-atlas/results/tra-head-closure-results.md#tra-s129--exhaustive-45-bit-mechanical-head-exclusion).

### Geometric complexity

Source: [GC response bounds](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-response-results.md).
Domain: positive coprime canonical legal bridges, $0<z<u$, $D>1$.

- **Histogram response ceiling (`GC-R1`).** — *Proved.* Sorted pairing of
  the mechanical Green kernel with the height histogram bounds each rational
  odd state, improves the mechanical-phase ceiling, and supplies a sound
  replacement ceiling in the cylinder-group Hall inequalities.
- **Kernel dispersion (`GC-R2`).** — *Proved.*
  The largest/smallest kernel ratio is $<2\Lambda_{n,u}$; the histogram
  ceiling is within the same factor of the actual rational state.
  On nearest-upper rows this is $<4$, tending to $2$ as the row separation
  tends to zero. No integer realization or row exclusion follows.

- **Conditioned joint response (`GC-R3`).** — *Proved.*
  Anchored rearrangement computes every signed linear support bound of the
  dyadic histogram permutation relaxation. Positive state sums pair with
  distinct-integer cylinder packing to give joint necessary inequalities.
- **Linear-relaxation boundary (`GC-R4`).** — *Proved.*
  Mechanical first differences invert the normalized Green map. Its anchored
  histogram convex hull has an exact support characterization, dimension
  and vertex count; these are not legal completion counts or a universal
  method limit.

- **Legal anchor envelope (`GC-R5`).** — *Proved.*
  Cyclic anchor inequalities induce nested height-cap assignment constraints.
  Their histogram feasibility criterion and every signed linear support
  maximum admit an exact greedy solution in $O(u\log u)$ arithmetic/comparison
  operations. Neighboring legality and integer realization remain separate.

- **Singleton fractional mixing (`GC-R6`).** — *Proved.*
  The adjacent-legality singleton relaxation is the convex hull of legal
  heads and eligible half-pairs; mechanical-weight minima determine its
  exact root support gap. The singleton cut requires total occupancy one.
  GC-R6a remains a local finite illustration, outside program result selection.

- **Uniform singleton relaxation gap (`GC-R6b`).** — *Proved.*
  For $q=|\mathcal T_F|\ge1$, the relative relaxed excess is at most
  $1/(12q-6)$; $q>\bigl(1-(\log_2 3)^{-1}\bigr)n-|F|$.
  Fixed forbidden-set size gives an $O(n^{-1})$ bound in this rational
  singleton model, without asserting integer-cycle realization.

- **Exact height-one placement (`GC-R7`).** — *Proved.*
  Disjoint one/two-site legality blocks give an exact weighted-cardinality
  recurrence for every height-one support size. Its minimum cost determines
  the exact legal root-response maximum and an integer-state floor bound;
  at most $(J+1)(k+1)$ states and three transitions per state are required.
  This is an arithmetic-state count, not a bit-complexity or full-row closure.

Source extension:
[`GC-repayment-boundary-results.md`](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-repayment-boundary-results.md).

- **Reciprocal-product saturation of the signed Green hull (`GC-R8`).** —
  *Proved for every positive source.* The complete reciprocal product
  telescopes to the row expansion even for fractional Green sources; the
  anchored partial product is already implied by the full signed common
  placement projection. This does not apply to merely separate marginal caps.
- **Exact-profile floor dominance (`GC-R9`).** — **Bound Result.** *Proved
  for positive rational cyclic odd-state profiles.* Flooring all exact states
  increases the reciprocal product strictly when any state is nonintegral.
  Such fully specified controls are already rejected by repayment and cannot
  demonstrate new transport superiority on unknown-parent carriers.

### Direct-exclusion family laboratory

Source: [DX factor results](integer-admissibility/direct-exclusion/preimage-cover/results/DX-factor-results.md).
Common domain: positive coprime canonical legal bridges, $0<z<u$, $D>1$.

- **General-height physical-factor bound (`DX-R1`).** — *Proved.*
  $p_w^{\mathrm{cyc}}(\ell)\le\ell+1+\operatorname{rise}(L)
  +(\ell-1)\operatorname{chg}(L)$; pairing with the state ceiling extends
  the height-one component restriction to total bridge variation.
- **Reversed isolated-swap family (`DX-R2`).** — *Proved.* A legal
  height-at-most-one family of size $2^{z-1}$ obeys the TRA-S106 cube-factor
  bound with state threshold $6m_{\mathrm{mech}}+1/2$. On the named first
  surviving upper-record row, $\ell=78$ excludes the entire family, not
  the row or every height-one bridge.
- **Localized odd-height factor rejection (`DX-R3`).** — *Proved.* Equal
  length-$\ell$ factors at two distinct odd starts of height at most $h$
  exclude zero when $2^\ell\ge2^{h+1}m_{\mathrm{mech}}$. This uses the
  existing pointwise state bound; absence of a collision is not integrality.
- **Absolute-cylinder distinct-state capacity (`DX-R4`).** — *Proved.*
  An equal-factor group's sorted bounded integer-cylinder domains admit
  distinct representatives exactly when the $i$th domain has at least $i$
  elements. Failed capacity rejects zero; passing does not establish
  compatibility between groups.
- **Interval-only prefix pruning requires root pinning (`DX-R5`).** — *Proved.*
  In the nonempty canonical root interval, a one-bit parity refinement divides
  consecutive quotient candidates into alternating classes. An empty legal
  child requires a singleton-root parent. Scoped to interval/cylinder family
  rejection, not additional constraints or all analytic methods.

- **Canonical-prefix root-cover bound (`DX-R6`).** — *Proved.* Canonical
  prefix counts bound the unresolved pinned roots and the number of
  first-forbidden-prefix cover pieces by
  $O(M^{\operatorname{Ent}(u/n)})$, where $M$ is the initial interval/class
  population and $2+\lceil\log_2M\rceil\le n$. Exact dyadic-envelope counts
  follow a barrier recurrence, with matching entropy exponent from the
  rotation lower bound. Neither residual-pin rejection nor a general
  proof-complexity lower bound follows.
- **Mechanical-phase ceiling (`DX-R7`).** — *Proved specialization of
  TRA-PR.3.* $X_t^{\mathrm{odd}}(L)\le2^{L_t}X_t^{\mathrm{odd}}(0)$ preserves
  the row's mechanical odd-phase profile in the cylinder ceilings.
  It does not add the missing transition equations between domains.
- **Shared-endpoint future connector (`DX-R8`).** — *Proved.* Equal length,
  odd weight and least-cylinder endpoint give identical actual futures for
  the same free root quotient. Future canonical-deadline rejection transfers;
  final periodic-return targets and unequal quotient domains must be retained.
- **Canonical endpoint-fiber width (`DX-R9`).** — *Proved.* An explicit
  normalized-affine-offset width bounds the multiplicity of each such
  endpoint fiber. When $b(n/u-\log_2 3)=O(1)$, the quotient retains the full
  canonical-prefix entropy rate. This is not a boundary for variable-time
  merging or other shared-certificate languages.
- **Variable-time shared-tail rejection (`DX-R10`).** — *Proved.* A witnessed
  future with $d$ steps and $c$ odd steps rejects every arrival at its integer
  start satisfying $nq-ub<ud-nc$ and $b+d\le n$. This is a checked transfer
  condition, not permission to substitute an arbitrary family representative
  or a cheap construction of the arrival family. The long-run subfamily
  $x_y=2^hy-1$, $1\le y\le Y$, admits an explicit ancestral cover by
  $Y-\lfloor Y/3\rfloor$ representatives; their actual lower-barrier failure,
  not merely their nonperiodicity, is required.

- **Physical low-height occupancy and dyadic mass (`DX-R17`).** — **Bound Result.** *Proved for full-zero profiles.* Extends the localized factor
  separation to all physical starts with effective height at most $h$:
  their count is at most $h+b+1+\operatorname{rise}(L)
  +(h+b-1)\operatorname{chg}(L)$, with
  $b=\operatorname{BaseLen}(n,u)$. Consequently the unweighted temporal
  sum satisfies $Q_2(L)\le(\operatorname{chg}(L)+1)b
  +\operatorname{rise}(L)+2$. This imports `DX-R1` rather than replacing
  its factor bound; it does not establish MCC or exclude the surviving class.

- **Mechanical-edit incidence packing (`DX-R18`).** — **Bound Result.**
  *Proved; the asymptotic consequence imports CC-R11.* Any $N$ selected
  distinct length-$\ell$ factors satisfy
  $\log_2N\le\log_2(2\ell+1)+\ell\operatorname{EditEnt}(\operatorname{rise}(L)/N)$
  when $2\ell<n$. Integer-state separation applies this to zero-height odd
  and bounded-effective-height physical starts. The explicit polynomial
  mechanical-root calibration yields the uniform full-zero support bound
  $\sigma(L)=\Omega(u)$ without a height bound. The combinatorial lemma
  itself needs no zero; its integer-state applications do.

Source extension:
[`DX-transport-results.md`](integer-admissibility/direct-exclusion/preimage-cover/results/DX-transport-results.md).

- **Transported Hall and common endpoint-fiber capacity (`DX-R19`).** —
  **Bound Result.** *Proved for common-horizon finite cylinder domains.*
  Distinct output representatives give exact nonmerging assignment; joining
  equal endpoint/grade fibers adds cross-factor quotient demand. An odd,
  unit-filtered integer-segment family strictly defeats entrance-only Hall.
  It is not a simultaneous legal-cycle carrier.
- **Maximal inventory and exact first repayment gap (`DX-R20`).** —
  **Bound Result.** *Proved on disjoint ordered grids with nested caps.*
  Backward greedy gives the exact decreasing-cost minimum and one-predecessor
  moves give the next distinct product. Full-product gaps can reject a supplied
  carrier; equality still requires deterministic cycle closure and alignment.
- **Exact capped common-fiber optimization (`DX-R21`).** —
  **Bound Result.** *Proved with a common quotient grid.* A Monge exchange
  assigns largest available quotients to smallest eligible entrances. With
  common caps, bottom-drop and adjacent unequal-entrance swaps give the exact
  next product. The comparison count excludes grid construction and bit cost;
  entrance-dependent unit filters do not generally share the required grid.
- **Collision repair and two-map retained matching (`DX-R22`).** —
  **Bound Result.** *Proved as a necessary integer-inventory cost.* Absent
  maximal values incur distinct predecessor charges. Fiber deletion and a
  two-map matching give sound repair factors without charging one deletion
  twice. They need not be attained by a complete new nonmerging inventory.
- **Ternary-atom image-flow compression (`DX-R23`).** —
  **Bound Result.** *Proved for ceiling-cut ternary cylinders with at most one
  excluded child each.* Laminar atoms and ceiling bins give an exact finite
  capacity-flow test without expanding all endpoint integers. Domains of size
  at least the demand count always pass this nonmerging model; repayment and
  cyclic placement are separate.

Source for the following general ancestry statements:
[DX preimage results](integer-admissibility/direct-exclusion/preimage-cover/results/DX-preimage-results.md).

- **Universal ancestry cylinders (`DX-R11`).** — *Proved.* The maximal common
  lower-barrier language over positive-$D$ majority-odd rows consists of words
  with $3^{q_b}>2^b$ at every prefix. Each gives an exact ternary target class
  with a smaller positive ancestor. A finite slope-chamber criterion identifies
  when this is also the entire row-specific lower-barrier language; at strict
  upper-error records, equality holds at every proper-prefix depth. This
  record specialization reformulates CCA-R9.1 and recovers the existing
  CCA-R9.4 strict minimum-root conclusion, rather than adding an independent
  minimum-root theorem.
- **Ancestral primitive core (`DX-R12`).** — *Proved.* Finite lower-barrier
  survivor sets are closed under those smaller ancestors. Their core is the
  optimal source set for generating the whole population by the declared
  ancestry graph. Actual failure transfers, with an explicit failure-depth
  cost. Target-only optimization reduces to a finite hitting-set problem
  over reachable core ancestors, with mandatory primitive-target and
  constructive forest bounds; a chosen forest need not be optimal.
- **All-depth ternary measure bound (`DX-R13`).** — *Proved.* First inverse
  multiplicative crossing reduces the universal image union to a weighted
  language with a rigorous geometric tail. Finite antichains therefore give
  all-depth Haar-measure bounds, not integer-density or zero-exclusion bounds.
- **Backward-primitive survivor entropy (`DX-R14`).** — *Proved.* A binary-lift
  construction produces exponentially many three-divisible lower-barrier
  survivors, which have no smaller positive orbit ancestors at any depth.
  This limits ancestry-only compression of the whole survivor set, not the
  zero-target-only subset from which those roots are already excluded.
- **Finite-source ancestry exhaustion (`DX-R15`).** — *Proved conditional
  on finite universal stopping times for the declared finite source bank.*
  Actual trajectories before those cutoffs exhaust every ancestry length;
  stronger forward-survival conditioning inherits the same primitive core.
  Integer late-coverage bounds retain a return-to-window indicator and a
  coarser stopping-tail majorant. No uniform stopping-time estimate follows.
- **Dense universal ancestry coverage (`DX-R16`).** — *Proved.* Every
  ternary unit address of precision $k$ contains a covered subcylinder by
  precision at most $6k$, with word length at most $9k-2$. The covered union
  is open dense; its residual is closed with empty interior, consistently
  with positive Haar measure. A CRT extension defeats fixed mixed-address
  primitivity certificates on unbounded positive integers, not on every
  pinned finite window or in every analytic certificate language.

### 1.2r Borel–Hall categorification

Source:
[`borel-hall-results.md`](integer-admissibility/certificate-closure/borel-hall-categorification/results/borel-hall-results.md)

- **Exact affine-Borel categorification of the Pascal presentation
  (`BHC-R1`).** — *Proved over an algebraically closed field of
  characteristic zero.* For
  $B^{\mathrm{aff}}=\mathbb G_a\rtimes\mathbb G_m$, the standard filtered
  representation induces

  ```math
  0\to\operatorname{PasRep}_{a,b-1}
  \to\operatorname{PasRep}_{a,b}
  \to\operatorname{PasRep}_{a-1,b-1}\to0,
  ```

  and hence
  $\mathscr G_u^{\mathrm{Pas}}/\ker\operatorname{Pas}_u
  \cong K_0(\operatorname{Rep}_{\ge0}(B^{\mathrm{aff}}))$.

- **Integral local-system coefficient firewall (`BHC-R2`).** — *Proved for
  every binary word.* The branch matrices are not invertible over
  $\mathbb Z$ but are invertible over $A=\mathbb Z[1/6]$. Since
  $\gcd(D,6)=1$,
  $A/DA\cong\mathbb Z/D\mathbb Z$ and localization neither erases the
  extension obstruction nor enlarges its splitting fiber.

- **Rational-Catalan geometric index crosswalk (`BHC-R3`).** — *Imported
  proved at the indexing-set level for $u,z>1$.* Legal profiles and Piontkowski
  Jacobi-factor cells are indexed by the same normalized
  $\langle u,z\rangle$-semimodules. No closure-order, Hasse-correspondence,
  endpoint, carry, or rerooting identification is included.

- **Positive categorical carry object (`BHC-R4`).** — *Proved for a rooted
  full-$D$ zero word.* The object
  $\operatorname{CarObj}_w=\bigoplus_t
  \operatorname{PasRep}_{a_t,b_t}^{\oplus c_t^{\mathrm{orb}}}$ has character
  equal to the integral positive carry polynomial. Rerooting and arc
  identities remain character-level until a functorial categorical lift is
  constructed.

- **Affine-Borel quiver model and Pascal interval decomposition (`BHC-R5`).**
  — *Proved over an algebraically closed field of characteristic zero.* The
  nonnegative-weight affine-Borel representation category is exactly the
  finite-support representation category of
  $0\to1\to2\to\cdots$. Every $\operatorname{PasRep}_{a,b}$ has an explicit
  binomial-multiplicity decomposition into interval indecomposables, making
  its isomorphism, direct-summand, $\operatorname{Hom}$, and
  $\operatorname{Ext}^1$ data finite exact type-$A$ calculations.

- **Exact legal additive closure and Serre-band collapse (`BHC-R6`).** —
  *Proved for positive coprime rows with $z>1$.* The Karoubi-additive legal
  closure is the explicit interval family occurring in `BHC-R5`. If
  $k_{\mathrm{leg}}=2+\lfloor u/z\rfloor$, its Serre closure is the entire
  category supported on weights $[k_{\mathrm{leg}},n-1]$ and strictly
  contains the additive closure. Thus the Serre branch loses Catalan legal
  selectivity; extension and derived/thick closures remain open.

- **Raw carry object outside every legal weight-band lift (`BHC-R7`).** —
  *Proved for a rooted full-$D$ zero on a positive coprime row with $z>1$.*
  The carry object has nonzero weight zero, whereas every object in the legal
  Serre closure is supported on
  $[2+\lfloor u/z\rfloor,n-1]$. Hence the raw carry belongs to none of the
  additive, extension-closed, Serre, or derived thick legal closures. This
  obstruction factors through character and gives no beyond-$K_0$ gain.

- **Exact legal extension closure and Hall wedge (`BHC-R8`).** — *Proved for
  positive coprime rows with $z>1$.* With
  $k_{\mathrm{leg}}=2+\lfloor u/z\rfloor$, the extension- and
  summand-closed legal category consists exactly of the interval objects

  ```math
  k_{\mathrm{leg}}\le\ell_-\le\ell_+\le n-1,
  \qquad
  \ell_-+\ell_+\ge u+k_{\mathrm{leg}}+1,
  \qquad
  (\ell_-,\ell_+)\ne(n-1,n-1).
  ```

  The exceptional row $(u,z)=(3,2)$ leaves only
  $\operatorname{Int}[3,4]$.

- **Exact thick closure and relative derived quotient (`BHC-R9`).** —
  *Proved for positive coprime rows with $z>1$.* Off $(u,z)=(3,2)$, the
  legal thick closure is the full derived category supported on weights
  $[k_{\mathrm{leg}},n-1]$, and the Verdier quotient is the derived category
  on weights $[0,k_{\mathrm{leg}}-1]$. In the near-critical corridor
  $1<u/z<2$, only weights $0,1,2$ remain. The exceptional thick category is
  generated only by $\operatorname{Int}[3,4]$.

- **Hall-legal interior of the zero-fiber carry (`BHC-R10`).** — *Proved for
  a rooted full-$D$ zero on a positive coprime row with $z>1$.* Every
  physical carry block with
  $k_{\mathrm{leg}}+2\le j\le n-2$ belongs to the exact Hall wedge; the
  sharper block criterion is

  ```math
  j\ge k_{\mathrm{leg}},
  \qquad
  2j-\operatorname{ones}_{\le j}(w)\ge k_{\mathrm{leg}}+1.
  ```

  This localizes possible failure of this affine-quiver membership test to a
  bounded initial boundary and the terminal block; it does not identify the
  global zero obstruction with boundary gluing.

- **Denominator-cleared phase carry and split rerooting (`BHC-R11`).** —
  *Proved for every rooted word on a positive coprime row.* If
  $c=\operatorname{Cof}_D(w)$ and
  $\operatorname{CarRank}_t(w)=c\,c_t^{\mathrm{orb}}$, the phase-presented
  object

  ```math
  \operatorname{PhCar}^{\mathrm{clr}}_t(w)
  =\bigoplus_{j=0}^{n-1}
  \left(L^{\otimes j}\otimes V^{\otimes r_j(w^{(t)})}\right)
  \otimes E_{t+j}^{\mathrm{car}},
  \qquad
  \dim E_s^{\mathrm{car}}=\operatorname{CarRank}_s(w),
  ```

  exists integrally for every word and has character
  $c\operatorname{Car}^{\mathbb Q}_{w^{(t)}}$. Absolute cyclic labels and
  tensor multifiltrations give a canonical split stable rerooting; its full
  labeled return is the identity. The unshifted root-relative phase flag is
  not literally preserved.

- **Cyclic carry-rank reconstruction (`BHC-R12`).** — *Proved for every
  rooted word on a positive coprime row.* The cyclic ranks satisfy

  ```math
  2R_{t+1}=(1+2w_t)R_t+c(w_{t+1}-w_t),
  \qquad
  R_t\equiv w_t\oplus w_{t+1}\pmod2,
  ```

  and reconstruct the full word, cofactor, rational orbit, and root
  displacements. On the canonical legal language the rank map is injective,
  so its image has cardinality $n^{-1}\binom nu$ and information size
  $nH_2(u/n)-O(\log n)$. This is a cardinality statement, not an arbitrary
  proof-complexity lower bound.

- **Multiplicity-symmetry firewall for a second quiver (`BHC-R13`).** —
  *Proved under independent full automorphism groups of adjacent multiplicity
  spaces.* A natural map $E^{\oplus p}\to F^{\oplus q}$ is zero, and no
  proper line, subspace, or quotient is canonical. Thus the rank recurrence
  alone supplies no adjacent-channel incidence maps. This does not rule out
  independently defined legal incidence or geometric correspondences.

### 1.2s Root-word zero exclusion

Source:
[`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Adjacent-rotation zero projector (`RWZ-R1`).** — *Proved for every rooted
  fixed-weight word with $|D|>1$.* If $\operatorname{rot}(w)$ is the one-step
  left cyclic rotation, then

  ```math
  \rho(\operatorname{rot}(w))\equiv\rho(w)\pmod D
  \iff
  \rho(w)\equiv0\pmod D.
  ```

  In the coprime positive context, the number of adjacent rotational
  self-collisions is exactly
  $N_{\rho,D}^{\mathrm{root}}(0)=n\operatorname{Hit}_{u,z}(D)$. The affine
  trace and rooted-zero quantization remain the earlier `AOP-R7` and
  `EIS-R14c` results.

- **Backward-block ternary separation (`RWZ-R2`).** — *Proved for positive
  integral odd-state orbits; block injectivity additionally assumes least
  period.* Equal cyclic past zero-gap blocks of length $s$ imply

  ```math
  3^s\mid x_t-x_{t'}.
  ```

  Therefore distinct odd states inside an interval of width below $3^s$ have
  distinct past length-$s$ blocks.

- **Low-height run complexity and coarea floors (`RWZ-R3`).** — *Proved under
  the common cycle, `XRS-R12`, and `CCA-R9` hypotheses.* If
  $3^s>(2^{h+1}-1)x_{\min}$, then

  ```math
  \operatorname{low}_h(L)
  \le p_{\mathbf g}(s)
  \le1+s r_{\mathrm{def}}(L),
  ```

  ```math
  \operatorname{low}_h(L)
  \le p_{\mathbf g}(s)
  \le s+1+s\operatorname{chg}(L).
  ```

  These give exact integral floors for positive-gap defect rank, temporal
  changes, rise, support, and coarea.

- **First-surviving-row run and rung floors (`RWZ-R4`).** — *Proved
  conditional on the imported verified basin and displayed-row hypotheses.*
  On
  $(n,u,z)=(217976794617,137528045312,80448749305)$, every hypothetical cycle
  satisfies

  ```math
  r_{\mathrm{def}}(L)\ge116678940,
  \qquad
  \sigma(L),\operatorname{rise}(L)\ge58339470,
  ```

  ```math
  B(L)\ge116678940,
  \qquad
  j\ge1352472082896411196,
  \qquad
  x_{\min}<3.679237078\times10^{22}.
  ```

  The numerical specialization is certified by outward-rounded MPFR
  intervals and exact integer arithmetic.

- **Exact-height defect-rank tradeoff (`RWZ-R5`).** — *Proved under the common
  cycle, `XRS-R12`, and `CCA-R9` hypotheses.* With
  $s_\ell=1+\lfloor\log_3(2^\ell x_{\min})\rfloor$,

  ```math
  u\le H+1+r_{\mathrm{def}}(L)\sum_{\ell=0}^{H}s_\ell.
  ```

  This excludes simultaneous small bridge height and small positive-gap
  defect rank, but does not by itself exclude a row.

- **Truncated-filter row mass and edge divisors (`RWZ-R6`).** — *Proved for
  every nonempty upper filter in a coprime positive legal ideal; the
  multiplier form assumes full-$D$ neutrality.* If $\ell_L(b)$ is the actual
  legal-ideal left edge and $r_F(b)$ the ambient-staircase right edge, then

  ```math
  S_+(F)
  =\sum_{b\in\mathcal B_F}
  2^{u+\ell_L(b)-b-3}3^{b-1}
  \left(2^{r_F(b)-\ell_L(b)+1}-1\right).
  ```

  The top occupied row gives the exact dyadic valuation; the bottom occupied
  row gives a ternary divisor. This is the truncation-safe replacement for
  the falsified ambient equality.

- **Neutral-filter edge budget and diagonal-cap collision (`RWZ-R7`).** —
  *Proved in the `RWZ-R6` domain; the lcp clause additionally assumes the
  decoded comparable child rung.* For a $k$-generator neutral filter,

  ```math
  \operatorname{edge}_2(F)
  +\lambda_3\operatorname{edge}_3(F)
  <\mathfrak B_k(n,u)
  :=\log_2\frac{k\Lambda_{n,u}}{\Lambda_{n,u}-1}.
  ```

  Removal is the monotone cap
  $\mathfrak p_t(L')=\max(\mathfrak p_t(L),\operatorname{cap}_F(t))$ and
  gives the exact root-word collision $\rho(L')-\rho(L)=4mD$. On the
  displayed row, the binary and ternary edges are at most $76$ and $46$.

- **Displayed-row principal neutral-filter exclusion (`RWZ-R8`).** — *Proved
  conditional on the displayed-row cycle, basin, `SDP-R8`, and `CCA-R11`
  imports.* A principal cap forces

  ```math
  r_{\mathrm{def}}(L)\le25<41,
  ```

  and independently
  $\operatorname{low}_4(L)\le70<3{,}370{,}832{,}656$. Hence no principal
  full-$D$ neutral upper filter is contained in a hypothetical cycle ideal on
  the first-surviving row. This excludes one filter branch, not the row.

- **Two-generator neutral-filter survivor restrictions (`RWZ-R9`).** —
  *Proved on the displayed row under the `RWZ-R8` imports; not an exclusion.*
  Every surviving two-generator filter satisfies

  ```math
  t_1\le41,
  \quad a_1\le23,
  \quad t_2\ge88014609702,
  \quad a_2\ge1971810682,
  \quad t_{\mathrm{last}}(F)\ge u-25.
  ```

  Its child contains a long consecutive-odd block generated by the constant
  second diagonal cap. The old last-generator cascade remains unsupported.

- **Exact two-sided multiplier decoder and extreme-edge exclusion
  (`RWZ-R10`).** — *Proved for full-$D$ neutral two-generator filters on the
  displayed row; independent of verified state bounds.* With the actual cap
  $c_t$ and

  ```math
  \kappa_t=
  \mathbf 1_{p_t<c_t}
  2^{t+p_t-2}(2^{c_t-p_t}-1),
  ```

  the multiplier $m<2^{39.018}$ is exactly the least $2^{40}$-residue
  decoded from phases $0\le t\le41$ and independently the least
  $3^{25}$-residue decoded from phases $u-25\le t<u$. Any cap switch inside
  either window is retained. A complete modulo-$8$ analysis of both early-
  and late-second-cap branches excludes
  $\operatorname{edge}_3(F)=24$, so every such filter has
  $\operatorname{edge}_3(F)\le23$.

- **Primitive two-cap S-unit normal form (`RWZ-R11`).** — *Proved for every
  full-$D$ neutral two-generator filter in the coprime positive
  `RWZ-R6`--`RWZ-R7` domain; independent of verified state bounds.* After
  removing the exact edge divisor
  $2^{\ell-2}3^r$ from the collision, the two affected cap blocks are
  positive odd integers $\mathcal P_1,\mathcal P_2$ satisfying

  ```math
  \mu D=3^s\mathcal P_1+2^d\mathcal P_2.
  ```

  The result gives exact dyadic and ternary residual valuations, block
  sandwiches and no-wrap pins, the overlap/disjoint-seam/genuine-gap
  trichotomy, and an exact displayed-row last-$25$ edge-normalized decoder
  modulo $3^{25-r}$ when $t_2\le u-25$. If the second cap starts later, the
  actual-cap decoder `RWZ-R10.5` remains in force.

- **Next ternary-edge exclusion on the displayed row (`RWZ-R12`).** —
  *Proved for full-$D$ neutral two-generator filters on the displayed row;
  independent of verified state bounds.* A complete early-cap-aware
  analytic--congruential certificate excludes
  $\operatorname{edge}_3(F)=23$. Together with `RWZ-R10`,

  ```math
  \operatorname{edge}_3(F)\le22.
  ```

  The proof combines an exact first-cap residue localization, coupled real
  cap-block bounds, and finite residual-$Q=6,7$ threshold tables; it is not a
  verified-basin consequence.

- **Affine identity-prefix rigidity (`RWZ-R13`).** — *Proved for target
  binary affine identity words modulo $D=2^n-3^u>1$; the displayed-row
  certificate is independent of verified state bounds.* If

  ```math
  D>2^z-1
  ```

  and

  ```math
  D^2>
  2^z
  (3^{\lfloor u/2\rfloor}-2^{\lfloor u/2\rfloor})
  (3^{\lceil u/2\rceil}-2^{\lceil u/2\rceil}),
  ```

  then a length-$n$, weight-$u$ affine identity word has no nonempty proper
  affine-identity prefix or cyclic contiguous factor. Consequently $(n,u)$
  is not in the additive semigroup of signatures of positive-length identity
  words shorter than $n$. The displayed row satisfies the stronger gate
  $D^2>2^z3^u$. This proves indecomposability, not absence of the full target
  identity word; it closes the proper-identity-atom semigroup shortcut rather
  than proving affine positive girth.

- **Global two-cap real envelope (`RWZ-R14`).** — *Proved for full-$D$
  neutral two-generator filters in the coprime positive domain; independent
  of verified state bounds.* With top contact
  $p_{t_1}=\ell-t_1$, first deficit
  $\delta_1=a_1-p_{t_1}$, and edge-normalized multiplier $\mu$,

  ```math
  \mu(\Lambda_{n,u}-1)3^{r+t_1+1}
  <3(2^{\delta_1}-1)
  +\frac{3^{t_1+1}}{2^\ell}\Lambda_{n,u}.
  ```

  The bound retains arbitrary early second caps and gains a factor $2^{-h}$
  in its second term when $U_{t_2}-a_2\ge h$. On the displayed row it
  reduces the $r=22$ top-contact parameter set from $24$ multiplier cases to
  $13$ cases unexcluded by the stated necessary screens, analytically
  invalidates the recorded residual-$Q=24$, $r=21$ prefix
  witness, and imposes exact height-offset restrictions on two remaining
  $r=21$ cells. It does not yet exclude either full edge slice.

- **Exact two-cap separation and terminal valuation sieve (`RWZ-R15`).** —
  *Proved for full-$D$ neutral two-generator filters in the coprime positive
  domain; independent of verified state bounds.* The exponent

  ```math
  \operatorname{sep}_{12}=d-h_1-\delta_1
  =g_{\mathrm{sep}}+(p_{t_2}-a_1)
  ```

  exactly distinguishes overlap, disjoint seam, and genuine gap. Every
  overlap has $\mathcal P_1>2^d$ except one explicit one-phase form; combining
  this with the tail block shows that an overlap below both no-wrap moduli
  would force $\mu D=5$, impossible on the displayed row. The final cap
  deficits give an exact terminal expansion and the corrected truncated
  valuation law

  ```math
  \min(\nu_3(\mu),s)=\min(\nu_3(\mathcal P_2),s).
  ```

  This yields finite final-deficit divisibility tests and the strengthened
  edge budget
  $\ell+\lambda_3(r+\nu_3(\mu))<\mathfrak B_2$; it does not force all seams
  or gaps into a no-wrap range.

- **Displayed-row two-generator edge-$22$ exclusion (`RWZ-R16`).** —
  *Computer-assisted proved for full-$D$ neutral two-generator upper filters on the
  displayed row in the coprime positive `RWZ-R6`--`RWZ-R11` domain;
  independent of verified state bounds.* Exact top-contact regeneration gives
  $24$ multiplier cases
  at $r=22$. The `RWZ-R14` analytic screens exclude $11$; an independently
  audited exact certificate exhausts $371$ early/late second-cap schedules
  for the remaining $13$ targets and retains none. Therefore

  ```math
  \operatorname{edge}_3(F)\le21.
  ```

  The certified reachable sets are exact for the stated local prefix
  relaxation, not legal-filter realization sets. The certificate is local to
  the displayed two-generator branch; it does not exclude higher-generator
  filters or the row. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Proper multiplier-factor rigidity (`RWZ-R17`).** — *Proved under a
  logarithmic determinant gate; displayed-row corollary independent of
  verified state bounds.* If

  ```math
  \log_2D+\log_3D\ge n,
  ```

  then every feasible nonempty proper factor signature $(\ell,v)$ satisfies

  ```math
  D\nmid2^\ell-3^v.
  ```

  Thus no proper factor of any length-$n$, weight-$u$ word has identity
  multiplier modulo $D$, even without assuming that the parent word is an
  affine identity. The displayed gate $D^2>2^z3^u$ from `RWZ-R13` implies
  the logarithmic gate strictly. This is a multiplier-projection rigidity
  theorem, not a translation-zero or positive-girth exclusion. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Terminal-plateau congruence and edge-$21$ analytic reduction
  (`RWZ-R18`).** — *Proved for full-$D$ neutral two-generator filters in the
  coprime positive domain; displayed-row finite corollaries.* A constant
  terminal deficit plateau satisfies the exact S-unit constraint

  ```math
  3^{b_{\mathrm{term}}}
  \mid
  \mu2^{z+r+\ell+f_\star-a_2}+2^{f_\star}-1.
  ```

  In the unit-deficit branch this becomes
  $3^{h_2}\mid\mu2^{k_{\mathrm{term}}}+1$; for $\mu=1$, LTE gives
  $h_2\le1+\nu_3(k_{\mathrm{term}})$. On the displayed $r=21$ slice, only
  in the branch $\delta_2=1$, $\mu=1$, this yields $h_2\le23$.
  Independently, the exact global-envelope and lower-pin
  screens reduce $17$ geometric cells and $77$ multiplier cases to $14$
  cells and $46$ cases unexcluded by those necessary screens. No
  realizability or $r=21$ exclusion is claimed. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Displayed-row two-generator edge-$21$ exclusion (`RWZ-R19`).** —
  *Computer-assisted proved for full-$D$ neutral two-generator upper filters
  on the displayed row in the coprime positive domain; independent of
  verified state bounds.* The exact residual-$Q=20$ reduction leaves two
  top-contact cells. One is eliminated by an exhaustive $153$-schedule
  residual-$Q=24$ certificate. In the other, the real envelope excludes
  $\mu=5$ and an independently audited $173$-schedule certificate eliminates
  $\mu=1,3$. Therefore

  ```math
  \operatorname{edge}_3(F)\le20.
  ```

  The certified sets are local prefix relaxations, not legal-filter
  realization sets. This does not exclude the two-generator branch or the
  row. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Long-factor translation-repetition rigidity (`RWZ-R20`).** — *Proved in
  the positive coprime context; displayed-row bound independent of verified
  state bounds.* If a cyclic factor of a target affine identity word repeats,
  its two distinct complements have translation numerators differing by a
  nonzero multiple of $D$, but by at most
  $(2^{q_C}-1)(3^K-2^K)$, where $K$ and $q_C$ are the complement's one and
  zero counts. On the displayed row, `RWZ-R17` handles the one-zero boundary
  and exact determinant and zero-index residue bounds force

  ```math
  p_W^{\mathrm{cyc}}(\ell)=n
  \qquad(z+24\le\ell\le n).
  ```

  Thus every hypothetical target identity return has maximal cyclic
  long-factor complexity. This is arrangement-sensitive translation
  rigidity, not affine positive-girth closure. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Primitive-block jump contraction (`RWZ-R21`).** — *Proved for full-$D$
  neutral two-generator filters in the positive coprime domain; displayed-row
  consequences independent of verified state bounds.* Summation by parts in
  the actual first and second primitive cap blocks bounds head length/contact
  displacement by dyadic jump count and terminal height by the actual ternary
  deficit-jump count. In particular, every hypothetical displayed-row
  $r=20$ filter satisfies

  ```math
  d<1485,
  \quad t_2\le1493,
  \quad h_2\ge u-1513,
  \quad
  \operatorname{jmp}_{\mathrm{term}}\ge37,
  \quad
  38\le\delta_2\le895.
  ```

  At $r=21$ the same theorem removes all $35$ unit-first-cap cases, forces at
  least $39$ terminal jumps in the remaining analytic frontier, and gives an
  analytic exclusion of the fixed $\mu=1,3$ cell formerly discharged by the
  new target certificate. The theorem is truncation-safe and does not close
  $r=20$, exclude $k=2$, or prove the row. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Last-cap run barrier and low-generator exclusion (`RWZ-R22`).** —
  *Proved for nonempty proper full-$D$ neutral upper filters contained in
  decoded full-zero legal ideals on the displayed coprime-positive row;
  independent of verified state bounds.* Neutral removal preserves the zero
  numerator, while the last cap forces $u-r-t_k$ consecutive one-bits in the
  decoded child. Long-factor translation rigidity therefore gives

  ```math
  t_k+r\ge u-z-24=57{,}079{,}295{,}983.
  ```

  The principal edge budget gives the incompatible bound $t_1+r\le40$.
  For two generators, primitive-block head contraction gives
  $t_2+r\le1{,}140{,}850{,}767$. Hence no nonempty proper full-$D$ neutral
  upper filter with one or two irredundant generators can be removed from a
  decoded full-zero parent to yield a decoded legal child on the displayed
  row. This does not force filter existence, handle $k\ge3$, exclude the
  parent affine identity word, or prove MCC. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Multi-cap endpoint rigidity and three-generator exclusion (`RWZ-R23`).**
  — *Proved for nonempty proper full-$D$ neutral upper filters in the positive
  coprime domain; the rank-three exclusion assumes a decoded full-zero parent
  and legal child on the displayed row and is independent of verified state
  bounds.* The normalized actual-cap collision extends to every generator
  rank as

  ```math
  \mu D
  =\sum_{i=1}^k
  2^{\operatorname{disp}_i}3^{\operatorname{tail}_i}\mathcal P_i,
  ```

  with odd primitive blocks. Its first residual retains the dyadic head
  contraction, while its last block has an exact terminal ternary congruence.
  A translation-sensitive affine-identity bound gives

  ```math
  \operatorname{run}_1^{\mathrm{cyc}}(W)
  \le50{,}759{,}329{,}944
  ```

  on the displayed row. For three generators this forces a middle-to-final
  separation of at least $34{,}868{,}534{,}657$; two strict no-wrap bounds
  turn the terminal congruence into an impossible odd-even equality. Hence
  every neutral containment in this decoded full-zero scope, if one exists,
  has at least four irredundant generators. This does not force such a
  containment, handle $k\ge4$, exclude the parent identity word, or prove
  MCC. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Canonical-root containment firewall (`RWZ-R24`).** — *Proved in the
  positive coprime domain; the final survivor interface is displayed-row and
  cycle-facing.* All rooted rotations of one endpoint zero remain zero, but
  canonicalization collapses the entire primitive rotation orbit to one legal
  ideal. For canonical zero words $W,V$, strict ideal containment is exactly
  the one-sided physical-prefix ballot condition, and proper neutral deletions
  of $I_W$ are in bijection with distinct canonical zero ideals strictly
  below it. Thus the cycle lemma can create a ballot-ordered rooted pair but
  cannot create canonical containment: a nonzero minimizing shift is
  canonical for neither necklace. Absence of neutral deletions detects
  minimality, or an antichain when imposed on the whole zero set, rather than
  zero-fiber cardinality. Any displayed cycle-facing survivor must involve a
  second canonical zero necklace and satisfy

  ```math
  m\ge2,
  \quad m\not\equiv1\pmod8,
  \quad \operatorname{gen}(F)\ge4,
  \quad x_V=x_W+4m,
  \quad \operatorname{lcp}(W,V)=2+\nu_2(m).
  ```

  Rotation multiplicity supplies neither the second necklace nor the required
  canonical-root ballot alignment. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Positive wrap-quotient chain and near-resonant cut corridors
  (`RWZ-R25`).** — *Proved for every full-$D$ neutral upper filter in the
  positive coprime multi-cap domain; no verified-basin, state-size, or
  decoded-child hypothesis.* Every intermediate residual in the normalized
  multi-cap identity is a positive odd wrap quotient satisfying an exact
  local recurrence. The normalized local gains obey

  ```math
  \prod_{i=1}^k
  \left(1+\operatorname{gain}^{\mathrm{wrap}}_i\right)
  =\Lambda_{n,u},
  \qquad
  \sum_i\operatorname{gain}^{\mathrm{wrap}}_i
  <\Lambda_{n,u}-1.
  ```

  At every internal cut the odd quotient lies in an explicit open corridor
  of absolute width

  ```math
  \frac{\mu D}{
  2^{\operatorname{disp}_i}3^{\operatorname{tail}_{i-1}}}.
  ```

  When $0<\varepsilon_{n,u}<1$, this pins the associated integer contact
  coordinate uniquely. Positivity also makes any right-hand no-wrap upper
  bound immediately contradictory. The theorem resolves the untyped
  intermediate-residual obstruction but does not exclude rank four: three
  internal odd quotients remain uncontrolled, and the current one-run cap
  forces no large intermediate separator. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Strict-record ordering of the wrap chain (`RWZ-R26`).** — *Proved for
  every full-$D$ neutral upper filter satisfying `RWZ-R25` on a strict
  upper-record row; no verified-basin or state-size input.* Every proper
  contiguous chain segment has cumulative phase below
  $\varepsilon_{n,u}$, while any positive dyadic--ternary slope separation
  exceeds $\varepsilon_{n,u}$. Hence

  ```math
  \operatorname{quo}^{\mathrm{wrap}}_{i_1}
  >\operatorname{quo}^{\mathrm{wrap}}_{i_0}
  \iff
  \frac{\operatorname{dyad}^{\mathrm{wrap}}_{i_0,i_1}}
  {\operatorname{tern}^{\mathrm{wrap}}_{i_0,i_1}}
  <\lambda_3,
  ```

  with the reverse strict inequalities equivalent as well. At rank four the
  endpoint multiplier and three internal wrap quotients are four pairwise
  distinct positive odd integers; their cyclic local sequence has at least
  one rise and one fall, equivalently a local span slope on each side of
  $\lambda_3$. This fixes relative order but not absolute quotient size; by
  itself `RWZ-R26` does not exclude rank four, while `RWZ-R30` does so in the
  narrower decoded strict-record domain. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **One-sided exchange-component zero-sum criterion (`RWZ-R27`).** —
  *Proved as an exact reformulation in the coprime-positive canonical zero
  fiber; no displayed-row or state-bound input.* For ordered distinct
  canonical zero words, every induced Hasse component of
  $I_W\setminus I_V$, and every nonempty union of such components, is an
  upper filter of $I_W$. Therefore

  ```math
  \exists\,I_V\subsetneq I_W
  \iff
  \exists\,W\ne V:
  0\in\operatorname{ExSubMass}_D(W\mid V).
  ```

  The canonical zero ideals form an antichain exactly when all ordered
  one-sided, exchange-component-indexed residue families are zero-sum-free.
  The whole-lobe residue separately determines whether meet and join are both
  zero ideals, while the full subset-mass spectrum detects proper neutral
  component unions. Under the antichain hypothesis,

  ```math
  |\operatorname{ExComp}(W\mid V)|
  \le
  |\operatorname{ExResGrp}_D(W\mid V)|-1
  \le D-1.
  ```

  This identifies the arrangement-sensitive datum absent from raw collision
  multiplicity and signed mass equality, but does not force a second zero,
  a one-sided zero-sum, containment, row exclusion, or MCC. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Skew-component integer dissociation and zero-free compression
  (`RWZ-R28`).** — *Proved for arbitrary legal-ideal pairs on a fixed
  coprime-positive row; the one-sided corollaries use ordered canonical zero
  pairs.* The positive masses of the full induced Hasse-component family are
  dissociated over $\mathbb Z$: distinct component subfamilies have distinct
  integer mass sums. Hence every subfamily $\mathscr F$ satisfies

  ```math
  \sum_{C\in\mathscr F}S_+(C)\ge2^{|\mathscr F|}-1,
  ```

  with equality exactly for the powers-of-two mass family. Each exchange
  lobe and the full symmetric difference inherit the corresponding
  exponential floor. If a one-sided spectrum is zero-sum-free, subgroup-step
  normalization gives

  ```math
  2^{|\operatorname{ExComp}(W\mid V)|}
  \le
  1+
  \frac{S_+(I_W\setminus I_V)}
  {\operatorname{ExStep}_D(W\mid V)}
  -\left\lfloor\frac{S_+(I_W\setminus I_V)}D\right\rfloor.
  ```

  At the extremal component count, all component residues are the same
  generator of their residue subgroup and the integer lobe masses obey a
  stronger arithmetic-progression floor. The theorem does not force a second
  zero, a one-sided zero-sum, containment, row exclusion, or MCC; it still
  needs an independent lobe-mass upper bound. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Mechanical entrance localization (`RWZ-R29`).** —
  *`RWZ-R29a`--`RWZ-R29d` are proved in the positive coprime decoded
  full-zero containment domain.*
  Every supplied proper neutral containment obeys

  ```math
  x_V-x_W=4m=\mu2^\ell3^r<X_{\mathrm{mech}},
  \qquad
  a_1<1+\log_2R_{\mathrm{mech}}+(\lambda_3-1)t_1.
  ```

  On the displayed row this forces
  $\operatorname{lcp}=\ell\le74$, $r\le46$, $t_1\le74$, and
  $a_1,\delta_1\le80$. In the canonical reverse-product coordinate

  ```math
  \Phi(a,b)=uz-au-bz,
  ```

  positivity with $b_1=u-t_1$ gives $a_1<t_1z/u$. Thus `RWZ-R29` is a
  localization theorem, not an exclusion. The one-, two-, and
  three-generator state-free displayed-row exclusions remain proved; the
  stronger state-dependent rank floor is `RWZ-R30`. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Mechanical rank amplification and contact-state normal form
  (`RWZ-R30`).** — *Proved for supplied decoded positive full-$D$
  containments in the determinant-one strict-upper-record domain; the
  numerical floor is displayed-row.* The child scaled-state window and its
  actual cap runs give

  ```math
  \operatorname{len}_i<\frac35t_i+75,
  \qquad
  t_{i+1}<\frac{64}{25}t_i+196.
  ```

  Exact iteration from $t_1\le74$ gives
  $t_{22}\le74{,}580{,}727{,}484$, while the terminal cap requires
  $t_k\ge85{,}955{,}028{,}245$. Hence every supplied displayed-row
  containment has

  ```math
  k\ge23.
  ```

  Along the stated growing strict-record families,
  $\log_2X_{\mathrm{mech}}=o(u)$ forces $k\to\infty$. Every wrap quotient is
  also an actual state carry,

  ```math
  2^{\delta_i}y_{t_i}-x_{t_i}
  =3^{s_i}\operatorname{quo}^{\mathrm{wrap}}_i,
  ```

  and the internal contacts satisfy an exact affine-growth equation minus a
  positive correlated structural slack. The theorem does not force a second
  zero or containment, exclude rank at least $23$, empty the endpoint zero
  fiber, or prove MCC. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Mechanical edit-span dispersion (`RWZ-R31`).** — *Proved on every
  positive coprime row through the localized-factor bound; the absolute
  dispersion and bridge-family exclusions are displayed-row.* The mechanical
  word has exact cyclic factor complexity

  ```math
  p_{w_{\mathrm{mech}}}^{\mathrm{cyc}}(\ell)=\ell+1
  \qquad(1\le\ell<n).
  ```

  If all edits of $W$ from $w_{\mathrm{mech}}$ fit in one cyclic interval
  of size $s$, then
  $p_W^{\mathrm{cyc}}(\ell)\le s+2\ell$. Combining this with `RWZ-R20`
  gives, for every displayed-row affine identity,

  ```math
  \operatorname{EditSpan}_{\mathrm{mech}}(W)
  \ge57{,}079{,}295{,}959.
  ```

  Since a legal bridge has one-positions $m_t-L_t$, every canonical zero on
  that row has mechanical displacement band at least the same value. The
  band statistic is genuinely noninjective: all $z-1$ legal singleton
  bridges have band two. The theorem excludes the small-band family but does
  not control two or more separated edit bands or empty the globally
  dispersed zero population. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Mechanical absolute-phase path classification (`RWZ-R32`).** — *Proved
  on every positive coprime row.* The inverse-$u$ physical shift changes only
  the two rooted boundary bits. Deleting the $\ell+1$ affected shift edges
  gives a graph with $\ell+1$ paths, and

  ```math
  \operatorname{Cyc}_\ell(w_{\mathrm{mech}};s)
  =\operatorname{Cyc}_\ell(w_{\mathrm{mech}};t)
  \iff
  s,t\text{ lie in one component of }
  \mathcal G_\ell^{\mathrm{mech}}.
  ```

  The components are exact mechanical factor fibers in anchored physical
  phase, not a translation-invariant support summary. The rooted interval
  $\mathcal B_\ell^{\mathrm{mech}}$ is itself a contiguous perfect
  transversal, so the aggregate clean-start bound is sharp and only absolute
  placement or additional legal structure can strengthen it. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Displayed-row mechanical path spectrum (`RWZ-R33`).** — *Proved by exact
  Euclidean arithmetic on the displayed row.* At $\ell_0=z+24$, the
  mechanical phase graph has component sizes and counts

  ```math
  (2,70{,}008{,}888{,}739),\quad
  (7,7{,}999{,}864{,}090),\quad
  (9,2{,}439{,}996{,}501).
  ```

  Covering all but at most one vertex per component requires at least
  $u-25=137{,}528{,}045{,}287$ start phases, with the stronger individually
  anchored occupancies $1$, $6$, and $8$. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).

- **Exact pre-onset rank, multiplier, and binary-seam window (`RWZ-R34`).** —
  *Proved for every full-$D$ neutral upper filter in a coprime legal ideal on
  $(24,13,11)$, $(25,13,12)$, $(25,14,11)$, and $(26,15,11)$, without
  cycle-facing or decoded-child hypotheses.* Every possible comparable
  endpoint collision on these four rows has at least four irredundant filter
  generators and multiplier $m\le3$. The exact rank-dependent multiplier
  table leaves only edge signatures $(2,0)$, $(3,0)$, and, solely for
  $m=3$, $(2,1)$. Modulo $8$, the four-cell low-binary seam then restricts
  the parent-child pair to five explicit nested seam transitions. The result
  does not prove that any transition extends to a full legal pair and does
  not constrain the common absolute endpoint. Source:
  [`root-word-zero-exclusion-results.md`](integer-admissibility/direct-exclusion/root-word-zero-exclusion/results/root-word-zero-exclusion-results.md).


### Relative-Response Theory

Source: [`relative-response-results.md`](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md).
Common domain: $n=u+z$, $0<z<u$, $\gcd(u,z)=1$, $D=2^n-3^u>1$;
legal bridges use the unique maximum-walk root. Relative profiles are
integer $\mathbf k=L-K$ with $K\le L$ legal. Minimum-state rooting is
not assumed.

- **RR-R1 — Odd-Transfer Functional And Cyclic Obstruction.** — *Proved.*
  The canonical odd transfer has determinant $(-1)^{u-1}D$, cyclic
  cokernel of order $D$, and explicit quotient functional
  $\operatorname{Lin}_L(\mathbf f)=\sum_t2^{j_t(L)}3^{u-1-t}f_t$.
  Weighted telescoping and a positive cyclic inverse formula give its exact
  source-to-response presentation.
- **RR-R2 — Legal Dyadic Sources And Exact Denominator.** — *Proved.*
  The response to $2^{\mathbf k}-\mathbf1$ is integral exactly when $K$
  and $L$ have the same endpoint residue. For $K<L$ it is strictly
  positive rational, with denominator
  $D/\gcd(D,\rho(w(K))-\rho(w(L)))$; for a zero parent this is
  $\operatorname{Cof}_D(w(K))$.
- **RR-R3 — Zero Genealogy And Response Parametrization.** — *Proved for
  a supplied zero parent.* Integral response is equivalent to a zero child;
  its coordinate is $2^{k_t}X_t^{\mathrm{odd}}(K)-X_t^{\mathrm{odd}}(L)$.
  Parent state plus response has valuation $k_t$, and the root response is
  four times the rung drop. Positive integer responses with legal dyadic
  source parametrize exactly the proper zero children.
- **RR-R4 — Composition And Removal Of Constant Gauge.** — *Proved.*
  Responses compose by addition with the diagonal dyadic gauge through
  legal intermediate zeros. Root responses add. Only constant height
  differences preserve the raw state profile; canonical normalization
  removes all nonzero constant gauges.
- **RR-R5 — Full-Support Stochastic Kernel.** — *Proved.* The normalized
  response is an explicit strictly positive weighted average of $2^{k_t}$.
  Its stochastic multiplier is $3^u/2^n<1$. The formula extends `GES-R2`
  to real source profiles without claiming they encode words.
- **RR-R6 — Strict State Reversal And Monotone-Arc Hysteresis.** — *Proved.*
  For a nonzero canonical relative profile the normalized response lies
  strictly between $1$ and $2^{\max k_t}$. Raw descendant-minus-parent
  states are positive at height minima and negative at maxima; monotone
  height arcs have at most one sign transition of the permitted orientation.
  These properties also hold for nonintegral responses.
- **RR-R7 — Laminar Proper-Block Factorization.** — *Proved.* The numerator
  polynomial difference divided by $X-1$ is a coefficient-positive sum
  of proper block numerators over relative-height superlevel components.
  At two it is a dyadically weighted chord sum; for a zero pair this is
  $4D$ times rung drop. Individual block neutrality is not implied.
- **RR-R8 — Canonical Synchronization And Reversed Descendant Order.** —
  *Proved.* The cumulative gap difference equals $L_t-K_t$ and detects
  containment by nonnegativity. Integral legal source profiles correspond
  order-reversingly to zero descendants. A proper zero child exists exactly
  when a nonzero legal dyadic source meets the parent transfer lattice.
  Common rerooting does not supply canonical legality; a minimum-state
  interpretation additionally requires root locking.

- **RR-R9 — Modular Solvability And Exact Dyadic Information.** — **Bound
  Result.** *Proved for every legal parent.* Solvability modulo $m$ is
  exactly divisibility of the rooted numerator difference by $\gcd(D,m)$.
  Response residues modulo $2^b$ encode exactly the truncated relative
  heights. Their fibers are legal ideal intervals; the sharp full-domain
  reconstruction threshold is $b=\operatorname{ht}(L)$. Rational responses
  obey the same displayed parity and valuation identities as integral ones.
- **RR-R10 — Exact Response Boxes And Unique-Candidate Test.** — **Bound
  Result.** *Proved for legal child intervals.* The positive transfer inverse
  gives attained coordinate extrema. A missing integer in any common-residue
  coordinate box excludes relative neutrality throughout the interval.
  When every coordinate has one candidate, an exact dyadic-source and
  legality test decides existence. Candidate uniqueness is not hidden-child
  reconstruction; absolute-zero use requires a supplied zero parent.
- **RR-R11 — Positive Cell Response Masses.** — *Proved for each legal
  parent.* Every response numerator is a positive integer-weighted mass
  of removed cells. Coordinate zero is exactly $4S_+$; prefix transport
  identifies every coordinate's full-$D$ divisibility condition. Common-
  residue response boxes are precisely interval/progression misses for
  these weights. Different real bounds are not independent modular
  obstructions, and no query-cost equivalence is asserted.
- **RR-R12 — Coarse Root-Box Dominance Counterexample.** — *Proved by
  explicit legal two-child calculation.* On the displayed $(13,8,5)$
  precision-one class, the root response box contains $2$, while coordinate
  one has no even integer candidate. This refutes coarse root-box dominance
  without reconstructing the child. A finer scalar root-mass lattice already
  rejects the same class, so no superiority over arbitrary scalar congruence
  tests follows.

- **RR-R13 — Clipped-Height Erosion And Shallow Checksum.** — *Proved.*
  Legal erosion $(L-h)_+$ has numerator $2^h\rho(L)-\operatorname{Chk}^{\mathrm{er}}_h(L)$;
  the checksum depends only on columns below $h$ and satisfies an exact layer
  recurrence. Its vanishing tests a zero child only under the zero-parent
  hypothesis; general relative neutrality has target $(2^h-1)\rho(L)$.
  Proper nonempty erosions and the two-contact obstruction are scoped explicitly.
- **RR-R14 — Temporal Edge Divisors And Support–Depth Bounds.** — **Bound
  Result.** *Proved.* Re-expresses `OAC-R3`/`RWZ-R6` in relative heights and
  combines their divisor lower bound with
  $4m<(2^{\max k_t}-1)X_0^{\mathrm{odd}}(L)$ and the proper-removal ceiling
  $m\le\lfloor E(I(L))/D\rfloor$. The resulting no-descendant certificate
  does not itself exclude a full-zero parent.
- **RR-R15 — Forced Integer Response And Quantized Closing.** — **Bound
  Result.** *Proved conditional.* For a supplied positive integral parent,
  initial response $4m$ forces each relative height by binary valuation.
  Integer survival and terminal height zero give a legal child and mass error
  $2^{n-2}(f_u-f_0)$. An independently established interval of width less
  than $2^{n-2}$ forces closing. Neither survival nor the terminal anchor is proved.
- **RR-R16 — Signed Exposed Zero Without A Neutral Descendant.** — *Proved
  counterexample; explicit negative-sign override.* At $(n,u,z)=(11,7,4)$,
  $D=-139$, the legal $-17$ profile has mass $351$ and exposure $287$,
  but its two-component upper-filter spectra contain neither $139$ nor $278$.
  This refutes the sign-uniform analogue, not positive MCC.

- **RR-R17 — Support And Exposure Obstruct Global Mass Corridors.** — **Bound Result.** *Proved on exposed legal profiles.* The support lower bound
  implies $E/2^{n-2}>4(\sigma-1)/(\sigma+47)$. At support $33$ and $97$,
  respectively, neither $[0,E]$ nor $[0,S_+]$ can isolate an admitted
  target $mD$ at lattice spacing $2^{n-2}$ or $2^{n-1}$. This excludes
  the exact origin-interval mechanism at those spacings; translated
  prefix intervals and larger spacings remain outside that conclusion.
- **RR-R18 — Unanchored Forced Response And Parity-Refined Closing.** —
  **Bound Result.** *Proved conditional.* Full local integer survival gives
  a legal displayed child without a terminal anchor. Its mass defect is
  $2^{n-2}(f_u-f_0)$; $b$ shared endpoint parity bits refine the lattice
  to $2^{n-2+b}\mathbb Z$. Ordinary accelerated prefix bounds characterize
  survival exactly. A separating mass interval forces closing, but neither
  survival nor the additional parity agreement is supplied.
- **RR-R19 — Terminal Completion Intervals And Conditional Descent.** —
  **Bound Result.** *Proved.* Explicit minimum and maximum legal prefix
  completions give attained mass endpoints. Four free terminal columns
  have width $<(119/128)2^{n-2}$; eight have width
  $<(15797/8192)2^{n-2}$. Target admission and full survival close in the
  first case; the second additionally requires the terminal anchor.
  A local source-hole example is not a globally reachable zero-parent witness.
- **RR-R20 — Exact Dyadic Survivor Spectrum.** — *Proved conditional on a
  full-zero parent.* Bounded survivors with $b$ shared endpoint parity bits
  occupy exactly the disjoint legal-child residue classes
  $[D^{-1}M_K]_{2^{n-2+b}}$, $b\ge1$. Distinct children are already
  separated modulo $2^{n-2}$. When $m_{\max}<2^{n-1}$, changing the
  multiplier while retaining the child cannot repair a failed higher lift.
  The spectrum formula does not establish occupancy.
- **RR-R21 — Logarithmic Matched Continuation Forces Closing.** — **Bound Result.** *Proved conditional.* The universal ceiling
  $S_+<(u/3)2^{n-2}$ makes the bounded survivor set at
  $b\ge\max\{1,\lceil\log_2(u/3)\rceil\}$ exactly the neutral-child
  multiplier set. That many shared endpoint bits, or the stated matched
  continuation, force closing without an extra mass bracket. Initial
  occupancy plus lift persistence remains equivalent to neutral-child
  existence. Only the additional $u\ge1024$ multiplier bound invokes CC-R11.
- **RR-R22 — Exact Four-Column Completion From A Reachable Prefix.** —
  *Proved conditional on a full-zero parent and surviving forced prefix.*
  Exact global prefix identities reduce closing to a four-term numerator
  with coefficients $27,9,3,1$ and strictly increasing, legally bounded
  exponents. Interval admission bounds the target below the tail's dyadic
  modulus and identifies its first valuation. Four forced extractions
  decide exact completion uniquely. Cap failures and residual holes are
  conditional obstruction systems; no globally reachable hole or passing
  multiplier is asserted to exist.

- **RR-R23 — Descendant-Prefix Corridor And Bounded Trial Occupancy.** —
  *Proved.* A legal child's prefixes are exactly the one-count corridor
  between the mechanical word and the specified parent. A local recurrence
  counts them. **Bound Result.** Bounded common-parent trials occupy each
  such prefix in one dyadic residue class, with exact floor/ceiling bounds;
  supported early bottom cells give an exponential prefix-population floor.
  The rational domain uses odd-denominator parity. This does not imply
  terminal survival.
- **RR-R24 — Sharp Cost Of Next-Bit Rejection And The Remaining Root Fiber.** —
  **Bound Result.** *Proved in the declared observation models.* Complete
  rejection trees count occupied unary nodes and obey the parent-prefix
  population floor. Their minimum query count is
  $1+\lfloor\log_2m_{\max}\rfloor$ exactly when the first shifted one
  lies beyond its associated head depth. The zero branch also restricts
  the root to a specified mechanical cylinder with a strict multiplier
  margin. This is neither unrestricted proof complexity nor a new scalar
  no-descendant criterion; the latter is already RR-R14.3.
- **RR-R25 — Large Rational Parents With Optimal Logarithmic Prefix Covers.** —
  **Bound Result.** *Proved using the stated TRA cap imports, including
  TRA-S100's logarithmic-form-dependent polynomial bound.* Positive
  nonintegral cap parents on sufficiently large upper-convergent rows
  have $m_{\max}=\Omega(u^2)$ and optimal $\Theta(\log u)$ rejection
  cost while support, height, rise and bottom count are within
  $O(\log u)$ of their maxima. These are rational controls independently
  excluded from the zero fiber, not MCC counterexamples.
- **RR-R26 — Disjoint Trial Inventory And Conditional Cylinder Escape.** —
  **Bound Result.** *Proved conditional.* Starts of bounded matched
  survivors are disjoint from the parent orbit. A source-span threshold
  prevents endpoint order reversal. Under that threshold, a finite
  saturated cylinder with no parent landing forces a neutral child;
  a minimal parent with no landing requires an extra unoccupied slot.
  Neither the survivor population nor the incidence premises are supplied.
- **RR-R27 — Saturated Nonlanding Failure Forces A Multiplied-Row Cycle.** —
  **Bound Result.** *Proved conditional.* Minimality, saturation and no
  landing, without the source-span bound, force an actual integer cycle
  of least period $dn$, $d\ge2$, on $(dn,du,dz)$. Its reduced minimum
  child is legal, proper and nonzero-phase on the original row. Necessary
  reversal-width inequalities follow. This noncoprime cycle is not an
  original-row neutral descendant or a contradiction.

- **RR-R28 — Parent Landing Gives A Bounded First-Period Failure.** —
  **Bound Result.** *Proved conditional.* If a bounded matched survivor
  with nonempty child lands at physical parent phase $j$, its endpoint
  is another bounded candidate's start. That candidate shares the
  matched head but first violates the descendant corridor at a length
  strictly between $b$ and $n$, at most $n-j$. The explicitly scoped
  rational extension also holds. This identifies a failed candidate;
  it neither excludes landings nor makes the correspondence injective.

- **RR-R29 — Exposure And Root-Loss Constraints From Edit Packing.** —
  **Bound Result.** *Proved.* Combines DX-R18 with first-support geometry
  and mass bounds to give finite support/rise-cap exclusions. With the
  stated CC-R11 calibration, full zeros have
  $(\Lambda_{n,u}-1)(m_{\mathrm{mech}}-x_L)>\eta u$ for each fixed
  $0<\eta<\eta_\circ$ on sufficiently large rows. Exposed cheap-prefix
  zeros also require $(\Lambda_{n,u}-1)2^{\operatorname{FirstShift}(L)}>\eta u$.
  The excluded cheap-prefix range has a nonempty RR-R24 arithmetic root
  fiber. No numerical row cutoff, whole-class exclusion, or MCC follows.

- **RR-R30 — Parent Overlap, Late-Prefix Capacity And Exact Vacancy.** —
  **Bound Result.** *Proved.* Every bounded candidate that is a nonroot
  parent state fails its first word before depth $n$. Exact overlap accounting
  gives $N_P+A_{P,n-1}\le C_P$ and a vacancy decomposition. Under the
  separately assumed saturation, all nonsource candidates are exactly the
  failed parent slots. The capacity test does not require an anchored
  survivor population to be supplied; no firing guarantee is asserted.

- **RR-R31 — Adjacent Successors And The Unique External Double Fiber.** —
  **Bound Result.** *Proved conditional.* For a supplied nonempty-child
  matched population on an exposed minimal zero with exposure less than
  twice its mass-defect spacing, endpoints move to adjacent bounded
  candidates. Upward sources precede downward sources, permitting at most
  one double external endpoint. A row-only mass condition excludes that
  collision and makes landing injective. The empty-child exception and
  additional costs in RR-R24's tree model retain their separate hypotheses.

- **RR-R32 — Run Incidence, Forced Double Landing And A Scoped Counting Limit.** —
  **Bound Result.** *Proved conditional; counterfamily proved only in the
  declared relaxation.* Below the reversal threshold, every consecutive
  source run has one exit. Saturated isolated failed slots with both ends
  occupied force the unique symmetric double landing, and are excluded
  when the collision bound fires. A two-chain affine counting family shows
  why all sources cannot be charged to failed slots; it is not an actual
  trajectory and is excluded by the row mass ceiling in the stated
  injectivity regime.

- **RR-R33 — Finite Support-To-Mass Gate And Cheap-Head Exclusion.** —
  **Bound Result.** *Analytic support/mass bounds on the explicit gate;
  cheap-head exclusion and frontier premise computer-assisted proved.*
  For common rows with $u\ge2^{37}$,
  $0<\Lambda-1\le2^{-40}$ and $m_{\mathrm{mech}}<2^{75}$, every full
  zero is exposed, has $m_{\max}\ge2^{65}$ and root loss greater than
  $2^{67}$. The gate implies TRA-HC, so TRA-S127 gives first shift at most
  67 and excludes every cheap-prefix zero. The exact frontier row satisfies
  the gate. This finite application uses TRA-S124/S125 and the new head
  certificate; it is not full-row exclusion, global ER, or MCC.
  [Statement and proof](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r33-finite-support-to-mass-gate-and-cheap-head-exclusion).

- **RR-R34 — Exact First-Edit Response Gate.** — **Bound Result.** *Proved
  under the RR-R33 gate.* The response survives through its first edited
  column exactly in the displayed odd residue class modulo four or eight.
  The table gives the complete $q=1$ cases, and an even first-support index
  with $a_r=0$ forces that fixed trial to fail by the next phase. This is a
  local gate only; no later persistence, neutral child, MCC, or zero
  exclusion follows.
  [Statement and proof](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r34-exact-first-edit-response-gate).

- **RR-R35 — First-Edit Mass Hull And Uniform Early Admission.** — **Bound
  Result.** *Proved under the RR-R33 gate.* The greatest descendant removing
  the first edited column gives an exact attained mass interval hull with
  explicit endpoint bounds. The fixed multiplier fails on the early side and
  enters the hull on the later side. After TRA-S128 removes the sole head
  exception, every gated full zero admits some bounded odd-multiple trial that
  satisfies RR-R34 and enters this hull. Neither interior mass occupancy nor
  later response persistence is inferred.
  [Statement and proof](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r35-first-edit-mass-hull-and-uniform-early-admission).

Source extension:
[`relative-response-cycle-kernel-results.md`](integer-admissibility/descent-completion/relative-response/results/relative-response-cycle-kernel-results.md).

- **Affine cycle width and jump barriers (`RR-R36`).** — **Bound Result.**
  *Proved on a scalar affine lattice relation.* Label width pays for state
  span and every jump. The original two-state reversal threshold is the
  RR-R26 overlap; the larger-jump and span bounds retain actual cycle scope.
- **Six-motif circulation kernel (`RR-R37`).** — *Proved under its strict
  label-width gate.* Only a loop, two two-cycle spacings, two triangle
  orientations and one four-cycle remain. This reduces a supplied finite
  relation; it neither constructs the relation nor eliminates loops.
- **Stationary variance and sharp lattice cost (`RR-R38`).** —
  **Bound Result.** *Proved for one common stationary edge distribution,
  with the size bound specialized to a simple cycle.* Exact variance splits
  into state variance and squared-jump cost. Consecutive zigzag states attain
  the lower bound; a mixture's total support is not a simple-cycle size.
- **Long integer circuits in the attained legal parent hull (`RR-R39`).** —
  *Proved in the fixed 11/10 prefix/suffix hull model.* On the stated coprime
  near-critical rows, arbitrarily long common-state circuits satisfy integer
  cut pins and the actual legal numerator hull/root window. Their normalized
  width and variance remain bounded. Exact discrete middle attainment and
  stronger simultaneous GC/DX/RR constraints are absent; these are not cycles
  of the Collatz map or a universal proof-method impossibility theorem.

### 1.3 AB minimax

Source: [`ab-minimax-results.md`](ab-minimax/ab-minimax-results.md).

- **AB Minimax Theorem.** — *Proved.* Fix $n,u$ with $z=n-u$,
  $z\le u<2z$, and $D>0$. Put

  ```math
  a=2z-u,
  \qquad
  b=u-z.
  ```

  Let $w_A$ be the cyclic upper-mechanical arrangement of $a$ copies of
  $A=10$ and $b$ copies of $B=110$ (the all-$A$ necklace when $b=0$). Then

  ```math
  m(w_A)=\max_{\substack{w\in\{0,1\}^n\\\sum_jw_j=u}}m(w).
  ```

### 1.4 Finite cycle-length theorem

Source: [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md), Part III.

Define

```math
u(n)=\max\{u\in\mathbb Z_{\ge0}:2^n-3^u>0\}.
```

- **Monotonicity in $u$.** — *Proved.* If $n\ge2$ and
  $1\le u'<u\le u(n)$, then

  ```math
  M(n,u')<M(n,u).
  ```

- **Direct AB envelope.** — *Proved.* If $D>0$ and
  $3/2<n/u<2$, then

  ```math
  M(n,u)
  \le
  \frac{1}{3\left(2^{n/u}/3-1\right)}
  =
  \frac{1}{3\left(2^{n/u-\lambda_3}-1\right)}.
  ```

- **Finite Cycle-Length Bound.** — *Computer-assisted proved.* For
  $N=114{,}208{,}327{,}603$ and every integer $2\le n\le N$,

  ```math
  M(n,u(n))\le2^{71}.
  ```

- **Finite Cycle Exclusion.** — *Proved conditional on Barina's verified
  basin $1\le x<2^{71}$.* No positive integer Collatz cycle other than
  $\{1,2\}$ has parity length $n\le114{,}208{,}327{,}603$.

---

## 2. Canonical AB-Relative Floor Loss

Source: [`constrained-rho-families-results.md`](integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md).

Fix $D>0$ in the AB strip. Define

```math
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-\left\lfloor\frac{tz}{u}\right\rfloor,
\qquad
M_{u,z}=\sum_{t=0}^{u-1}\omega_t.
```

At a maximum-walk root, let $P(t)$ be the zero-gap prefix sum and define

```math
L_t=\left\lfloor\frac{tz}{u}\right\rfloor-P(t),
\qquad
L_0=L_u=0.
```

- **Mechanical trough identity (CRF-F5).** — *Proved.* For the zero bridge
  $L=0$,

  ```math
  M_{u,z}=\rho_{\min}(w_A)=Dm_A.
  ```

- **Minimal-cycle primitivity (CRF-F6).** — *Proved.* If a cycle is represented by
  a parity word of its least positive period, then that word and its necklace
  are primitive.

- **Zero-bridge cycle exclusion (CRF-F7).** — *Proved from repository results and
  the imported Knight theorem.* The zero bridge $L=0$ has one-positions

  ```math
  t+\left\lfloor\frac{tz}{u}\right\rfloor
  =\left\lfloor\frac{tn}{u}\right\rfloor,
  \qquad0\le t<u.
  ```

  If $\gcd(n,u)=1$, Knight excludes this upper-Christoffel high-cycle word as
  a nontrivial positive integer cycle. If $\gcd(n,u)>1$, the mechanical
  necklace is a proper power and contradicts minimal-cycle primitivity. Hence
  $L=0$ cannot encode a least-period nontrivial positive integer cycle.

- **All-row zero-bridge cycle exclusion (CRF-F7.1).** —
  *Proved from CRF-F6--CRF-F7 and affine fixed-point reduction.* For every row
  with $1\le u<n$ and $D=2^n-3^u>0$, the zero bridge is excluded without a
  least-period hypothesis on the displayed word. If
  $d=\gcd(n,u)$, its mechanical word is $v^d$ for the reduced coprime row.
  Since the affine maps $T_v$ and $T_v^d$ have the same unique fixed point,
  any positive cycle encoded by the displayed word is already encoded by the
  primitive word $v$. Earlier closure would make $v$ a proper power, so it is
  the least-period representation; CRF-F7 excludes it. Hence

  ```math
  L=0
  \Longrightarrow
  L\text{ encodes no nontrivial positive integer cycle}.
  ```

  Source: [`constrained-rho-families-results.md`](integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), CRF-F7.1.
  The manuscript's
  [`formal-derivation-exclusion.md`](integer-admissibility/archive/manuscripts/manuscript/low-rank-extensions/formal-derivation-exclusion.md)
  retains an alternative boundary-character derivation under the canonical
  theorem label.

- **Explicit canonical-root low entry and singleton suffix (CRF-F8).** —
  *Proved from canonical rooted loss and SP-R1--SP-R5 plus SP-R9.* Fix $\alpha>0$ and an
  integer cap $B(n)$ with $\alpha n\le B(n)\le n$ eventually. Then for some
  $n_0(\alpha)$, every integer-cycle candidate of length $n\ge n_0(\alpha)$
  satisfies at its canonical maximum-walk AB-floor root

  ```math
  0<X_{r_{\mathrm{AB}}}
  =R_{r_{\mathrm{AB}}}<2^{B(n)},
  \qquad
  \ell_t(r_{\mathrm{AB}})=0\quad(B(n)\le t<n).
  ```

  If also $0<\alpha<1/3$, $N=n-C(n)$, and $3B(n)+C(n)<n$, then for
  $s=w_B\cdots w_{N-1}$ the integer-shadow entrance is the unique suffix
  residue $y_B=r_2(s)$. The imported explicit Rhin two-logarithm estimate gives
  $m_A<0.211n^{14.3}$ after retaining $u<n/\log_2 3$, so one may use the first persistent solution of
  $0.211n^{14.3}<2^{\alpha n}$ as a conservative $n_0(\alpha)$. Using the
  actual cap, rather than this conservative replacement,
  $B(n)=\lceil n/4\rceil$ and $C(n)=0$ give the aligned full-tail singleton
  regime for every $n\ge505$.

- **Exact rooted loss (CRF-R1).** — *Proved.* For every legal maximum-rooted
  bridge $L$,

  ```math
  F_r(L)=\sum_{t=0}^{u-1}\omega_t2^{-L_t},
  \qquad
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  =\sum_{t=0}^{u-1}\omega_t(1-2^{-L_t}).
  ```

- **Discrete convexity/concavity (CRF-R2).** — *Proved.* For
  $f_t(k)=\omega_t2^{-k}$,

  ```math
  f_t(k+2)-2f_t(k+1)+f_t(k)=\omega_t2^{-k-2}>0,
  ```

  and

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L+e_t)
  -\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  =\omega_t2^{-L_t-1}.
  ```

- **Weighted support bound (CRF-R3).** — *Proved.* If $I\subseteq\{0,\ldots,u-1\}$
  and $L_t\ge h\ge1$ for all $t\in I$, then

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  \ge(1-2^{-h})\sum_{t\in I}\omega_t.
  ```

- **Exact admissibility congruence (CRF-R4).** — *Proved.* A legal canonical
  bridge is integer-admissible iff

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  \equiv M_{u,z}-D\pmod{2D}.
  ```

- **Injectivity (CRF-R5).** — *Proved.* At fixed $(n,u)$, the map from canonically
  rooted words to $\Delta_{\mathrm{AB}}^{\mathrm{root}}$ is injective.

- **Legal bridge characterization (CRF-R6).** — *Proved.* An integer array
  $L=(L_0,\ldots,L_u)$ is the bridge of a legal maximum-rooted gap word iff

  ```math
  L_0=L_u=0,
  \qquad
  L_t\ge0,
  \qquad
  L_{t+1}\le L_t+a_t,
  ```

  in which case its gap word is exactly

  ```math
  \gamma_t=a_t+L_t-L_{t+1}.
  ```

- **Unique coprime maximum root (CRF-R6a).** — *Proved.* If a cyclic
  nonnegative zero-gap word has length $u$, weight $z$, and
  $\gcd(u,z)=1$, exactly one odd-rooted rotation satisfies

  ```math
  \sum_{i=0}^{t-1}\gamma_i
  \le
  \left\lfloor\frac{tz}{u}\right\rfloor
  \qquad(0\le t\le u).
  ```

  Hence cyclic zero-gap words on a coprime row are in bijection with legal
  bridges after their unique maximum-walk odd rooting.

- **Isolation and support walls (CRF-R7).** — *Proved.* Put $B_0=3^{u-1}$ and
  $s(L)=|\{t:L_t>0\}|$. For every nonzero legal bridge,

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)>\frac{B_0}{4},
  \qquad
  \frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{D}
  >\frac{1}{12(\Lambda_{n,u}-1)},
  ```

  and

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)>\frac{s(L)B_0}{4},
  \qquad
  s(L)<12(\Lambda_{n,u}-1)
  \frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)}{D}.
  ```

- **Laminar token identity (CRF-R8).** — *Proved.* Every legal bridge satisfies

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  =\sum_{h\ge1}2^{-h}\sum_{t:L_t\ge h}\omega_t.
  ```

  Each set $\{t:L_t\ge h\}$ is a disjoint union of intervals in
  $\{1,\ldots,u-1\}$.

- **Rank-one minimum (CRF-R9).** — *Proved.* Among all nonzero legal
  maximum-rooted bridges,

  ```math
  \min_{L\ne0}\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)
  =\min_{\substack{1\le p<u\\a_{p-1}=1}}\frac{\omega_p}{2},
  ```

  and every minimizer on the right is realized by the singleton $L=e_p$.

- **Scaling and band depth (CRF-R10).** — *Proved.* Define

  ```math
  S_u(\Lambda)=\sum_{t=0}^{u-1}\Lambda^{t/u}
  =\frac{\Lambda-1}{\Lambda^{1/u}-1}.
  ```

  Then

  ```math
  \frac{1}{6(\Lambda_{n,u}^{1/u}-1)}<m_A
  \le\frac{1}{3(\Lambda_{n,u}^{1/u}-1)}.
  ```

  If $r_{u,z}$ is the least residue of $M_{u,z}-D$ modulo $2D$ and
  $\alpha_{u,z}=r_{u,z}/D$, every admissible loss has

  ```math
  \frac{\Delta_{\mathrm{AB}}^{\mathrm{root}}}{D}
  =\alpha_{u,z}+2j
  \quad(j\in\mathbb Z_{\ge0}),
  ```

  and its support satisfies

  ```math
  s(L)<12(\Lambda_{n,u}-1)(\alpha_{u,z}+2j).
  ```

- **One-interval syndrome (CRF-R11).** — *Proved.* For
  $1\le p<q\le u$, put $W[p,q)=\sum_{t=p}^{q-1}\omega_t$. The bridge
  $L=\mathbf1_{[p,q)}$ is legal iff $a_{p-1}=1$; then

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=\frac12W[p,q),
  ```

  and it is integer-admissible iff

  ```math
  W[p,q)\equiv2(M_{u,z}-D)\pmod{4D}.
  ```

- **Two-token syndromes (CRF-R11).** — *Proved.* Every legal token-rank-two bridge
  is exactly one of:

  1. $L=\mathbf1_{[p,q)}+\mathbf1_{[r,s)}$ with
     $1\le p<q<r<s\le u$ and $a_{p-1}=a_{r-1}=1$, having loss
     $\bigl(W[p,q)+W[r,s)\bigr)/2$ and admissibility congruence
     $W[p,q)+W[r,s)\equiv2(M_{u,z}-D)\pmod{4D}$;
  2. $L=\mathbf1_{[p,q)}+\mathbf1_{[r,s)}$ with
     $1\le p<r<s\le q\le u$ and $a_{p-1}=a_{r-1}=1$, having loss
     $W[p,q)/2+W[r,s)/4$ and admissibility congruence
     $2W[p,q)+W[r,s)\equiv4(M_{u,z}-D)\pmod{8D}$.

- **Singleton primitivity (CRF-R12).** — *Proved.* Every legal singleton bridge
  $L=e_p$ has a primitive cyclic gap word and primitive cyclic parity word.

- **Singleton canonicalization (CRF-R13).** — *Proved.* Put
  $d=\gcd(u,z)$ and $u_0=u/d$. If one maximum-walk rooting of a singleton
  necklace has phase $p$, its singleton phases are

  ```math
  \mathcal P_p=\{r:1\le r<u,\ r\equiv p\pmod{u_0}\}.
  ```

  The unique minimum-$F$ canonical root has phase
  $p^*=\max\mathcal P_p$.

- **Exact total-loss decomposition (CRF-R14).** — *Proved.* With
  $\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma)$ and
  $\Delta_{\mathrm{rot}}(\boldsymbol\gamma)=F_{r_{\mathrm{AB}}}(\boldsymbol\gamma)-\rho_{\min}([\boldsymbol\gamma])\ge0$,

  ```math
  M_{u,z}-\rho_{\min}([\boldsymbol\gamma])
  =
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
  +\Delta_{\mathrm{rot}}(\boldsymbol\gamma).
  ```

- **Cycle-facing total-wall inequality (CRF-R15).** — *Proved necessary
  condition, conditional on Barina's verified basin.* If $\boldsymbol\gamma$ encodes a
  least-period nontrivial positive integer cycle, then

  ```math
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(\boldsymbol\gamma)
  +\Delta_{\mathrm{rot}}(\boldsymbol\gamma)
  \le D\left(m_A-2^{71}\right).
  ```

- **Universal first-defect valuation (CRF-R16).** — *Proved.* For every nonzero
  legal maximum-rooted bridge, let $p=\min\{t:L_t>0\}$. Then

  ```math
  v_2\!\left(\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)\right)
  =p+P(p)
  =\left\lfloor\frac{pn}{u}\right\rfloor-1.
  ```

  The first positive bridge phase supplies the unique least-valuation summand;
  no sparse-family hypothesis is required.

- **Exact arithmetic-band and first-loss-cylinder pinning (CRF-R17).** — *Proved.*
  Write $r_{u,z}=2r_0$ and
  $e=\lfloor pn/u\rfloor-1$. If $e\ge1$ and
  $\eta_e^{\mathrm{band}}\equiv-r_0D^{-1}\pmod{2^e}$, every admissible band index satisfies

  ```math
  j\equiv \eta_e^{\mathrm{band}}+2^{e-1}\pmod{2^e}.
  ```

  In the IA AB strip, $p=1$ is inadmissible. For an integer candidate
  $x=F_{r_{\mathrm{AB}}}/D$,

  ```math
  x\equiv D^{-1}M_{u,z}\pmod{2^e}.
  ```

  The theorem pins a residue class but does not assert that its least
  nonnegative representative is large.

- **Pinned-suffix prefix-completion identity (CRF-R18).** — *Proved.* At a
  mechanical cut $B=\lfloor kn/u\rfloor$ after which a legal bridge is zero,
  write $a,v$ for the mechanical and candidate prefixes, $s$ for their common
  suffix, $A=\rho(a)$, $S=\rho(s)$, $\ell=n-B$, and $r_s=r_2(s)$. Integer
  closure pins

  ```math
  h_s=\frac{3^{u-k}r_s+S}{2^\ell},
  \qquad C_B^*=2^Br_s-3^kh_s,
  ```

  and

  ```math
  K_B=A-C_B^*=\frac{\rho(sa)-Dr_s}{2^\ell},
  \qquad
  \Delta_{\mathrm{AB}}^{\mathrm{root}}=3^{u-k}K_B.
  ```

  A nonzero legal completion requires $0<C_B^*<A$ and $0<K_B<A$.

- **Contact-cut first-defect and support reduction (CRF-R19).** — *Proved from
  CRF-R16 and CRF-R18.* If $p<k$ is the first positive prefix phase, then

  ```math
  v_2(K_B)=\left\lfloor\frac{pn}{u}\right\rfloor-1,
  ```

  which determines at most one $p$ and requires $a_{p-1}=1$. With
  $\omega_t^{(k)}=2^{t+\lfloor tz/u\rfloor}3^{k-1-t}$,

  ```math
  K_B=\sum_{t<k}\omega_t^{(k)}(1-2^{-L_t}),
  \qquad
  s_{<k}<\frac{4K_B}{3^{k-1}}.
  ```

  If the bound forces rank one, the remaining exact test is
  $K_B=\omega_p^{(k)}/2$.

- **Dual ternary-cylinder address and backward block recurrence (CRF-R20).** —
  *Proved.* For the mechanical suffix $s_k$, let
  $B_k=\lfloor kn/u\rfloor$, $\ell_k=n-B_k$, $m_k=u-k$,
  $r_k=r_2(s_k)$, and

  ```math
  h_k=\frac{3^{m_k}r_k+\rho(s_k)}{2^{\ell_k}}.
  ```

  Then $0\le h_k<3^{m_k}$ and

  ```math
  h_k\equiv2^{-\ell_k}\rho(s_k)\pmod{3^{m_k}}.
  ```

  For $d_k=B_{k+1}-B_k$, unique digits $q_k\in\{0,1,2\}$ satisfy

  ```math
  r_k=\frac{2^{d_k}(r_{k+1}+q_k2^{\ell_{k+1}})-1}{3},
  \qquad
  h_k=h_{k+1}+q_k3^{u-k-1},
  ```

  and $h_k=\sum_{i=k}^{u-1}q_i3^{u-1-i}$.

- **Cap-forced zero-carry interval (CRF-R21).** — *Proved.* Let
  $c_k=\lceil B_k/\log_2 3\rceil$ and $t_k=u-c_k$. Then

  ```math
  h_k<2^{B_k}
  \Longrightarrow
  q_k=\cdots=q_{t_k-1}=0
  \quad\text{and}\quad
  h_k=h_{t_k}.
  ```

- **Dual singleton and exact cross-radix pinning (CRF-R22).** — *Proved under
  modulus domination.* Put $t=t_k$, $L=t-k$, $d=B_t-B_k$, and let $v_{k,t}$
  be the intervening mechanical segment. The zero-carry interval gives

  ```math
  r_t\equiv2^{-d}\rho(v_{k,t})\pmod{3^L},
  \qquad
  \ell_t=\left\lceil\frac{c_kn}{u}\right\rceil.
  ```

  If $3^L>2^{\ell_t}$, then

  ```math
  r_t=r_2(s_t)=\left[2^{-d}\rho(v_{k,t})\right]_{3^L}.
  ```

- **Direct backward-recurrence precision law (CRF-R23).** — *Proved
  implementation law for CRF-R20; method-specific.* To obtain
  $r_t\bmod 3^J$ by applying the CRF-R20 recurrence backward through $c=u-t$
  odd blocks, the terminal working modulus is $3^{J+c}$. Hence a zero-carry
  test on $k,\ldots,t-1$, whose length is $L=t-k$, requires direct working
  exponent

  ```math
  J+c=L+(u-t)=u-k.
  ```

  This rules out fixed-depth compression for that direct modular recurrence,
  not for alternate representations or family-specific methods.

- **Mixed-radix cylinder-pair composition (CRF-R24).** — *Proved.* For
  $\mathcal C(W)=(R(W),H(W))$ and $W=UV$, the unique binary lift

  ```math
  a\equiv(R(V)-H(U))3^{-u_U}\pmod{2^{n_V}},
  \qquad 0\le a<2^{n_V},
  ```

  and ternary lift

  ```math
  b=\frac{H(U)+3^{u_U}a-R(V)}{2^{n_V}},
  \qquad 0\le b<3^{u_U},
  ```

  give

  ```math
  R(UV)=R(U)+2^{n_U}a,
  \qquad
  H(UV)=H(V)+3^{u_V}b.
  ```

- **Mixed-radix no-lift factorization (CRF-R25).** — *Proved from CRF-R24.* If
  $b=0$ and $3^{u_U}>2^{n_V}$, then

  ```math
  a=0,
  \qquad H(U)=R(V),
  \qquad \mathcal C(UV)=(R(U),H(V)).
  ```

- **Cross-determinant prefix completion (CRF-R26).** — *Proved under the CRF-R25
  contact-factorization hypotheses.* A closing prefix $P$ of length $B$ with
  $k$ one-bits has the forced numerator

  ```math
  \rho(P)=\Xi(U,V)=2^BR(U)-3^kH(V).
  ```

  A nonzero legal AB-floor completion requires
  $0<\Xi(U,V)<A$ and has $K_B=A-\Xi(U,V)$. The CRF-R19 valuation and support
  consequences apply to this residual; in particular $H(V)$ must be odd.

- **Ordered Christoffel cross-determinant recurrence (CRF-R28).** — *Proved.* For
  $A_W=3^{u(W)}$, $B_W=2^{n(W)}$, $D_W=B_W-A_W$, and

  ```math
  \Omega(U,V)=D_V\rho_U-D_U\rho_V,
  ```

  the ordered grammar moves satisfy

  ```math
  \Omega(UV,V)=A_V\Omega(U,V),
  \qquad
  \Omega(U,UV)=B_U\Omega(U,V).
  ```

  The reversed comparisons have the corresponding negative signs. Starting
  from a neighboring base pair with $\Omega=\pm1$, every ordered Christoffel
  pair has $\Omega=\pm2^\alpha3^\beta$, and $(\alpha,\beta)$ updates additively
  from the grammar direction and block dimensions.

- **Favorable-node no-lift exclusion (CRF-R29).** — *Proved conditional exclusion.*
  Under the CRF-R25 no-lift match, put $N=H(U)=R(V)$,
  $s=R(U)-N$, and $t=N-H(V)$. Then

  ```math
  \Omega(U,V)=D_UB_Vt-D_VA_Us.
  ```

  If $3^{u_U}>2^{n_V}$, $u_U>u_V$, and
  $v_3(\Omega(U,V))\ge u_U$, then $t=0$ and $R(V)=H(V)$. The Christoffel child
  $V$ would therefore be an integer cycle word, excluded in the positive
  nontrivial least-period setting by sign, Knight, or primitivity according to
  its case.

- **Standard-pair favorable-node incompatibility (CRF-R30).** — *Proved from
  CRF-R28.* In the ordered standard-pair trace based at $(1,10)$,

  ```math
  \Omega(U_{\mathrm L},U_{\mathrm R})=2^\alpha3^\beta
  \quad\Longrightarrow\quad
  \alpha=n(U_{\mathrm R})-1,
  \qquad
  \beta=u(U_{\mathrm L})-1.
  ```

  Therefore neither orientation can satisfy both $u_U>u_V$ and
  $v_3(\Omega(U,V))\ge u_U$. The CRF-R29 $3$-favorable criterion has no coverage
  on this neighboring standard-pair grammar. This does not rule out a
  different intercept-aware factor grammar.

- **One-ternary-digit residual confinement (CRF-R31).** — *Proved from CRF-R25 and
  CRF-R28–CRF-R30.* In the standard-pair orientation
  $U=U_{\mathrm L}$, $V=U_{\mathrm R}$, assume $b=0$,
  $3^{u_U}>2^{n_V}$, and $u_U>u_V$. Then

  ```math
  R(V)-H(V)=c(U,V)3^{u_U-1},
  \qquad
  c(U,V)\in\{-2,-1,1,2\},
  ```

  with

  ```math
  c(U,V)\equiv2^{-n_U-1}\pmod3.
  ```

  Thus $c\in\{1,-2\}$ for odd $n_U$ and
  $c\in\{2,-1\}$ for even $n_U$. The result confines the mismatch but does
  not determine its sign or exclude a cycle by itself.

- **Cycle-facing weighted-support budget (CRF-R32).** — *Proved from CRF-R3 and
  CRF-R14–CRF-R15, conditional on the imported Barina verification in CRF-R15.* Put
  $\beta_{\mathrm{basin}}=1-2^{71}/m_A$. Every hypothetical least-period
  nontrivial positive integer cycle satisfies

  ```math
  \sum_{t:L_t>0}\omega_t
  \le2M_{u,z}\beta_{\mathrm{basin}},
  \qquad
  s(L)<4S_u(\Lambda_{n,u})\beta_{\mathrm{basin}}.
  ```

  Hence bounds of $1$, $2$, and $3$ on the right-hand side force support zero,
  at most one, and at most two respectively.

- **Standard-pair residual divisibility (CRF-R33).** — *Proved from CRF-R29–CRF-R31.*
  Under CRF-R31's standard orientation and hypotheses, with
  $s=R(U)-H(U)$,

  ```math
  3D_Vs
  =2^{n_V-1}\bigl(2c(U,V)D_U-1\bigr),
  \qquad
  D_V\mid2c(U,V)D_U-1.
  ```

  If $D_V<0$, the coefficient is the negative member of CRF-R31's parity class:
  $c=-2$ for odd $n_U$ and $c=-1$ for even $n_U$. The divisibility is an
  exact filter, not yet an exclusion theorem.

- **Exact complete cyclic singleton response (CRF-R34).** — *Proved.* For a legal
  singleton $\boldsymbol\gamma=a-e_{p-1}+e_p$, define, for $i\ne p$,

  ```math
  E_i^{(p)}
  =2^{r_i+P_i^a(r_i)-1}3^{u-1-r_i},
  \qquad
  C_i^{(p)}=E_i^{(p)}-(A_i-M_{u,z}),
  ```

  where $r_i=(p-i)\bmod u$. Then

  ```math
  G_i=A_i-E_i^{(p)}\ (i\ne p),
  \qquad
  G_p=2A_p-3^{u-1}>A_p,
  ```

  and

  ```math
  M_{u,z}-\rho_{\min}([a-e_{p-1}+e_p])
  =\max_{i\ne p}C_i^{(p)},
  \qquad
  \Delta_{\mathrm{rot}}(e_p)
  =\max_{i\ne p}C_i^{(p)}-\frac{\omega_p}{2}.
  ```

  Away from the adjacent dipole boundaries, $E_i^{(p)}$ obeys homogeneous
  multiplicative transport and $C_i^{(p)}$ obeys the exact two-branch affine
  recurrence stated in CRF-R34. The theorem determines the full profile but does
  not yet classify its maximizing phase or prove exclusion.

- **Exact bridge gauge and Green superposition (CRF-R35).** — *Proved.* For every
  legal canonical bridge, the diagonal gauge

  ```math
  y_i=2^{-L_i}x_i(L)
  ```

  converts the bridge recurrence into

  ```math
  2^{a_i+1}y_{i+1}=3y_i+2^{-L_i}.
  ```

  Thus $Z_i=\alpha_i-y_i$ is the positive mechanical Green response to
  $1-2^{-L_i}$, and it decomposes exactly as the weighted sum of the Green
  responses of the laminar level-set intervals. Green sources have no
  algebraic interaction term; nonlinearity remains in the inverse gauge,
  cyclic minimum, and arithmetic constraints.

- **Green partition and singleton relative-floor bounds (CRF-R36).** — *Proved
  from CRF-R35.* The formal half-strength point-source columns satisfy

  ```math
  \alpha_i=2\sum_pZ_i^{(p)}.
  ```

  Their normalized masses form a positive probability distribution. Every
  legal singleton therefore has

  ```math
  m(e_p)>\frac{m_A}{2},
  \qquad
  m(e_p)>
  m_A\left(1-\frac{2\Lambda_{n,u}}{S_u(\Lambda_{n,u})}\right).
  ```

  Consequently its relative floor loss is $O(1/u)$ along near-critical
  families. This blocks finite-basin collapse by singleton Green response
  alone, but is not an integer-cycle exclusion.

- **Exact dyadic bridge-mass ceiling (WFE-W1).** — *Proved from CRF-R35–CRF-R36.* For every
  legal canonical bridge in the positive-denominator AB strip,

  ```math
  \frac{m(L)}{m_A}
  \le\sum_p2^{-L_p}\pi_0(p)
  <\frac{4\Lambda_{n,u}}{S_u(\Lambda_{n,u})}Q_2(L)
  <\frac{8\Lambda_{n,u}}nQ_2(L).
  ```

  The exact basin test still requires the product with $m_A$. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Low-height mass identity (WFE-W2).** — *Proved.* For
  $N_h(L)=|\{p:L_p<h\}|$,

  ```math
  Q_2(L)=\sum_{h\ge1}2^{-h}N_h(L).
  ```

  Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Exact two-block necklace floor (WFE-W3).** — *Proved.* For
  $w=[1^a0^b1^c0^d]$ with positive block lengths and $u=a+c$,

  ```math
  \rho_{\min}(w)
  =\min\{R(a,b,c),R(c,d,a)\},
  \qquad
  R(a,b,c)=3^u-2^a3^c+2^{a+b}(3^c-2^c).
  ```

  Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Uniform two-block floor ceiling (WFE-W4).** — *Proved from WFE-W3.* Every
  positive-denominator two-one-run necklace in the AB strip satisfies

  ```math
  \rho_{\min}(w)\le3^u(1+\sqrt{\Lambda_{n,u}}),
  \qquad
  \frac{m(w)}{m_A}
  <\frac{12(1+\sqrt{\Lambda_{n,u}})}n.
  ```

  Its exact sufficient basin predicate is
  $(1+\sqrt{\Lambda_{n,u}})/(\Lambda_{n,u}-1)<X_{\mathrm{IA}}$.
  Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Cyclic block-count ceiling (WFE-W5).** — *Proved.* If a necklace has $k$
  cyclic one-runs, then

  ```math
  \rho_{\min}(w)\le3^uS_k(\Lambda_{n,u}),
  \qquad
  \frac{m(w)}{m_A}
  <\frac{6S_k(\Lambda_{n,u})}{S_u(\Lambda_{n,u})}.
  ```

  The proof roots after a maximal centered log-multiplier prefix.  For bounded
  $\Lambda_{n,u}$, every $k=o(u)$ family has vanishing relative floor
  $O(k/u)$. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Few-low-contact bridge ceiling (WFE-W6).** — *Proved from WFE-W1–WFE-W2.* If a legal
  canonical bridge has at most $B$ phases below height $H$, then

  ```math
  Q_2(L)\le B+(u-B)2^{-H}.
  ```

  For $H=\lceil\log_2u\rceil+s$ this yields

  ```math
  \frac{m(L)}{m_A}
  <\frac{8\Lambda_{n,u}}n(B+2^{-s}).
  ```

  Its contrapositive forces every higher-floor survivor to have more than
  $B$ low bridge contacts. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Exact canonical-root Green measure and sharpened dyadic ceiling (WFE-W8).** —
  *Proved from CRF-R36.* At the canonical trough,

  ```math
  \pi_0(t)=\frac{\omega_t}{M_{u,z}}.
  ```

  If $d=\gcd(u,z)$, then

  ```math
  \max_t\pi_0(t)
  \le
  2^{1-d/u}
  \frac{\Lambda_{n,u}^{(u-1)/u}}{S_u(\Lambda_{n,u})},
  ```

  and every legal canonical bridge satisfies

  ```math
  \frac{m(L)}{m_A}
  <\frac{4\Lambda_{n,u}}nQ_2(L).
  ```

  This improves WFE-W1's convenient row coefficient by a factor of two. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Exact weighted low-height localization (WFE-W9).** — *Proved from WFE-W8.* With
  $\mu_0(E)=\sum_{t\in E}\pi_0(t)$ and $E_h=\{t:L_t<h\}$,

  ```math
  \sum_t\pi_0(t)2^{-L_t}
  =\sum_{h\ge1}2^{-h}\mu_0(E_h).
  ```

  Hence a bound $\mu_0(E_H)\le\eta$ gives the exact ceiling
  $m(L)/m_A\le\eta+(1-\eta)2^{-H}$, with a converse weighted-contact lower
  bound for every high-score survivor. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Plateau compression and block-to-dyadic bridge (WFE-W10).** — *Proved.* If
  $k=|\{t:\gamma_t>0\}|$ is the cyclic one-run count, then the exact weighted root
  score decomposes into $k$ geometric plateau sums and

  ```math
  Q_2(L)<4k.
  ```

  Thus bounded or sublinear block count automatically implies the
  corresponding dyadic-mass bound. Source:
  [`word-floor-exclusion-results.md`](integer-admissibility/direct-exclusion/word-floor-exclusion/results/word-floor-exclusion-results.md).

- **Knight one-defect reverse-root residual (CRF-R37).** — *Proved from Knight's
  exact cancellation and CRF-R34.* In a coprime row, let $q=u^{-1}\pmod n$ be the
  rotation carrying the upper-Christoffel high word to its reverse. For a
  legal singleton, let $E_0$ and $E_q$ be its adjacent-swap monomial
  corrections at the original and reverse-aligned roots. Then

  ```math
  3\rho(s_p)-\rho(s_p^{(q)})+D
  =2^{n-1}-3E_0+E_q.
  ```

  Integer admissibility therefore requires

  ```math
  D\mid2^{n-1}-3E_0+E_q.
  ```

  Knight's exact power-of-two contradiction thus becomes a sparse
  three-monomial congruence, not a stable analytic margin. CRF-R37 is a necessary
  filter, not yet an exclusion.

- **One-variable Knight polynomial and reversal discrepancy (CRF-R38).** — *Proved
  from CRF-R37.* In a coprime row choose $q,k$ with $qu-kn=1$ and put
  $\gamma=2^q3^{-k}\pmod D$. Then

  ```math
  \gamma^u\equiv2,
  \qquad
  \gamma^n\equiv3\pmod D,
  ```

  so all $2$-$3$ monomials reduce to powers of $\gamma$. For a legal singleton,
  the displayed and reverse-aligned discrepancies satisfy

  ```math
  \delta=pz\bmod u,
  \qquad
  \delta_q=\delta+1-n,
  ```

  and legality is exactly $1\le\delta<z$. CRF-R37 therefore reduces to

  ```math
  \gamma^{\delta+1}-\gamma+1\equiv0\pmod D.
  ```

  Hence every prime $r\mid D$ must satisfy
  $\operatorname{ord}_r(\gamma)\nmid\delta$. This is a one-parameter necessary
  condition, not yet a uniform exclusion.

- **Short-side Knight polynomial and opposite-edge filter (CRF-R39).** — *Proved
  from CRF-R38.* With $m=z-\delta$, the CRF-R38 polynomial is equivalent to

  ```math
  2\gamma^m-2\gamma^{m-1}-3\equiv0\pmod D.
  ```

  Hence every legal coprime singleton has a necessary polynomial of degree at
  most $\lceil z/2\rceil$. At $\delta=z-1$, this gives
  $\gamma=5/2$ modulo $D$ and the exact radical filter

  ```math
  \operatorname{rad}(D)
  \mid\gcd(5^u-2^{u+1},5^n-3\cdot2^n).
  ```

- **Complete exclusion of the coprime $\delta=1$ singleton family (CRF-R40).** —
  *Proved from CRF-R38.* The cyclotomic condition
  $\gamma^2-\gamma+1=0$ forces every prime divisor of $D$ to be $7$, hence
  $D=7^a$. Reduction modulo $3$ makes $n$ even. But the two possible roots
  $\gamma=3,5$ modulo $7$, together with $\gamma^u=2$ and $\gamma^n=3$, force
  $n\equiv1$ or $5\pmod6$. Thus no integer-admissible singleton exists in any
  coprime row with $pz\bmod u=1$. This is the first complete coprime singleton
  remainder family excluded by the Knight-polynomial mechanism; CRF-R17's earlier
  $p=1$ exclusion has different scope.

- **Exact fixed-boundary-distance resultant divisibility (CRF-R41).** — *Proved
  from CRF-R38–CRF-R39.* For fixed $m=z-\delta$, put

  ```math
  P_m(X)=2X^m-2X^{m-1}-3,
  ```

  ```math
  U_m(u)=\operatorname{Res}_X(P_m(X),X^u-2),
  \qquad
  V_m(z)=\operatorname{Res}_X(P_m(X),2X^z-3).
  ```

  Every integer-admissible coprime singleton satisfies

  ```math
  D\mid U_m(u),
  \qquad
  D\mid V_m(z).
  ```

  At $m=1$, this strengthens CRF-R39 to

  ```math
  D\mid\gcd(5^u-2^{u+1},5^n-3\cdot2^n).
  ```

  This is a necessary filter, not an asymptotic exclusion; the proposed
  $S$-unit or recurrence-gcd bound remains unaudited.

- **Exact exclusion of every noncoprime singleton row (CRF-R42).** — *Proved.* If
  $d=\gcd(n,u)>1$, then $D=(2^{n/d}-3^{u/d})S_d$ and
  $M_{u,z}=S_dM_{u/d,z/d}$. Singleton admissibility would force
  $S_d\mid\omega_p/2$, impossible because $S_d>1$ is coprime to $6$ while
  $\omega_p/2$ is $2$-$3$-smooth.

- **Dual singleton resultants and size bounds (CRF-R43).** — *Proved.* In a
  coprime row, singleton admissibility forces divisibility by both the
  $\delta$-side resultant of $X^{\delta+1}-X+1$ with $X^u-2$ and the
  complementary $m$-side resultant of $2X^m-2X^{m-1}-3$ with $2X^z-3$.
  Both are nonzero and have the uniform Mahler-measure bounds stated in the
  constrained-$\rho$ results file. At $m=1$ this gives
  $D\mid5^z-3\cdot2^{z-1}$.

- **Complete coprime singleton exclusion (CRF-R44).** — *Proved.* A direct
  complementary-resultant argument excludes every nonterminal singleton for
  $u\ge489$ and the terminal singleton branches at their exact analytic
  cutoff $u\ge189$. The exact local certificate checks all remaining
  coprime positive rows through $u=488$: $30{,}112$ rows and $7{,}741{,}675$
  legal singleton profiles give zero full-$D$ hits. The certificate and
  reproducibility command are recorded in
  [`low_area_full_d_u488_family494_20260802_summary.md`](../../working_data/signed_descent_polygon/low_area_full_d_u488_family494_20260802_summary.md)
  and
  [`probe_sdp_low_area_full_d.py`](../../tools/probe_sdp_low_area_full_d.py).
  The earlier dual-resultant comparison above $n=3423$ plus the
  Barina-dependent CB-R8 finite front remains a valid alternative proof
  route, but is no longer a hypothesis of CRF-R44.

- **Complete singleton-bridge exclusion (CRF-R45).** — *Proved.* CRF-R42
  excludes all noncoprime singleton rows and the unconditional CRF-R44
  excludes all coprime singleton rows. Hence no legal singleton bridge is
  full-$D$ admissible on a positive row and, in particular, none can encode a
  nontrivial positive integer Collatz cycle. The former basin-dependent
  CRF-R44/CB-R8 route and the CRF-R12/CRF-R42/Hercher--Bařina/RBN-R9.5 sparse-
  repayment route remain alternative provenance.

- **Universal noncoprime geometric-cofactor gate (CRF-R46).** — *Proved.* For
  every legal bridge in a row with $d=\gcd(n,u)>1$, admissibility forces
  $S_d\mid\Delta(L)$. Singleton exclusion is the cancellation-free rank-one
  instance; higher-rank loss sums may cancel modulo $S_d$.

- **Universal coprime bridge Laurent polynomial (CRF-R47).** — *Proved.* With
  $r_t=tz\bmod u$ and the CRF-R38 unit $\gamma$, every legal bridge satisfies

  ```math
  F(L)\equiv\gamma^{n(u-1)}
  \sum_{t=0}^{u-1}\gamma^{-(r_t+uL_t)}\pmod D.
  ```

  Hence admissibility is exactly the vanishing of this Laurent polynomial at
  $\gamma$. Structural compression is still required: the raw expression has
  $u$ terms.

- **Noncoprime block-loss and Fourier decomposition (CRF-R48).** — *Proved.* If
  $d=\gcd(n,u)>1$, concatenating $d$ legal reduced bridges gives

  ```math
  \Delta(L)=\sum_{j=0}^{d-1}A^jB^{d-1-j}\Delta_0(K^{(j)}).
  ```

  After subtracting any repeated background, $S_d\mid\Delta(L)$ is exactly
  the vanishing of the defect polynomial at
  $\vartheta=AB^{-1}\pmod{S_d}$.

- **Identical unit-cell defects over repeated backgrounds (CRF-R49).** — *Proved.*
  Let $K$ and $K+e_p$ be legal reduced bridges. Replace $K$ by $K+e_p$ in
  any nonempty proper subset of the $d$ repeated blocks. The residual loss is
  a unit times a positive proper subsum of $S_d$, so
  $S_d\nmid\Delta(L)$ and $D\nmid F(L)$. The background complexity and number
  of defective blocks are unbounded.

- **Coprime Knight-order endpoint derivative (CRF-R50).** — *Proved.* In a
  coprime row, sort bridge heights by $r_t=tz\bmod u$. On every maximal
  constant-height run $[a_j,b_j]$ of the resulting profile,

  ```math
  (1-Y^{-1})\mathcal P_L(Y)
  =\sum_j
  \left(Y^{-a_j-uh_j}-Y^{-(b_j+1)-uh_j}\right).
  ```

  Since $1-\gamma^{-1}$ is a unit modulo $D$, this endpoint congruence is
  losslessly equivalent to integer admissibility.

- **Legal low-rank caps and signed endpoint polynomials (CRF-R51).** — *Proved.*
  For every nonempty $J\subseteq\{1,\ldots,z-1\}$ in a coprime row,
  $L_t=\mathbf1_J(tz\bmod u)$ is legal. If $J$ has $k$ rank intervals, its
  admissibility is equivalent to $Q_J(\gamma)=0\pmod D$, where $Q_J$ is monic
  of degree at most $z$, has constant term $1$, and has exactly $2k+1$
  coefficients in $\{-1,1\}$.

- **Complete coprime exclusion of one low-rank Knight interval (CRF-R52).** —
  *Proved conditional on the imported Barina basin.* For
  $J=[a,b]\subseteq\{1,\ldots,z-1\}$,

  ```math
  Q_{a,b}(X)=X^{b+1}-X^{b+1-a}+1.
  ```

  Its resultant with $X^u-2$ is nonzero and below $2^{0.929n}$ on the cycle
  cone. The CRF-R44 denominator comparison and CB-R8 finite front exclude every
  such coprime bridge. No claim is made for $b\ge z$ or noncoprime rows.

- **Cyclotomic component gates for noncoprime multi-defects (CRF-R53).** —
  *Proved.* For the CRF-R48 defect polynomial $f(Y)=\sum_j\delta_jY^j$, admissible
  cancellation forces

  ```math
  \Phi_e(A,B)\mid\operatorname{Res}_Y(f(Y),\Phi_e(Y))
  \qquad(e\mid d,\ e>1).
  ```

  For two unit defect coefficients at block distance $h$, with
  $q=d/\gcd(d,h)$, it also forces

  ```math
  S_d\mid\delta_j^q-(-1)^q\delta_i^q.
  ```

  These are exact gates; bounding nonzero component resultants and classifying
  exact cyclotomic cancellations remain open.

- **Low-rank-cap resultant and Mahler gates (CRF-R54).** — *Proved.* Every CRF-R51
  cap has a nonzero necessary resultant $R_J(u)$ satisfying

  ```math
  |R_J(u)|
  \le2^{B_*}(2k+1)^{u/2},
  \qquad
  |R_J(u)|\le3^{B_*}\mathcal M(Q_J)^u.
  ```

  The first estimate strengthens the one-interval exponent to less than
  $0.870n$. A uniform Mahler bound below approximately $1.5777$ at the full
  cap edge would yield asymptotic exclusion, but no such bound is currently
  proved; elementary estimates do not uniformly close $k\ge2$.

---

## 3. Integer Cylinders And Shadow Identities

### 3.1 Parity cylinders and closure gaps

Source: [`closure-gap-results.md`](integer-admissibility/direct-exclusion/wall-unification/results/closure-gap-results.md).

- **Finite Parity-Cylinder Theorem.** — *Proved.* For each
  $w\in\{0,1\}^n$, there is a unique $R(w)\in[0,2^n)$ such that every
  integer $x\equiv R(w)\pmod{2^n}$ has first $n$ accelerated parities $w$.

- **One-step modulus loss and carry alphabet.** — *Proved.* Let $R_j$ be the
  canonical residue of $w^{(j)}$ and $H=2^{n-1}$. Then

  ```math
  R_{j+1}=T_{w_j}(R_j)+\kappa_jH,
  ```

  where

  ```math
  \kappa_j\in\{0,1\}\quad(w_j=0),
  \qquad
  \kappa_j\in\{-2,-1,0,1\}\quad(w_j=1).
  ```

- **Periodic closure-gap recurrence.** — *Proved.* Define the local branch
  multiplier $a_e=(1+2e)/2$ for $e\in\{0,1\}$ and

  ```math
  g_j=\frac{R_j-X_j}{H}.
  ```

  Then

  ```math
  g_{j+1}=a_{w_j}g_j+\kappa_j,
  \qquad
  g_{j+n}=g_j.
  ```

### 3.1a Wall-unification results

Source:
[`wall-unification-results.md`](integer-admissibility/direct-exclusion/wall-unification/results/wall-unification-results.md).

- **Universal integral-lift gap (WU-R1).** — *Proved.* With
  $\upsilon_j=-g_j/2$, every nonintegral positive fixed profile satisfies

  ```math
  \max_j\operatorname{dist}(\upsilon_j,\mathbb Z_{\ge0})\ge\frac15.
  ```

  Equivalently,
  $\max_j\operatorname{dist}(g_j,2\mathbb Z_{\le0})\ge2/5$ and
  $\max_j\mathfrak d_j\ge D/5$.

- **Uniform integral-return quality threshold (WU-R2).** — *Proved.* If

  ```math
  \min_jQ_j^{\mathrm{int}}
  >\log_2\frac5{1-2^{-\epsilon}},
  ```

  then the fixed profile is integral.

- **Exact phase-source and gap-source identities (WU-R3).** — *Proved.* With
  $\mathfrak e_j=E_j/2^n$ and

  ```math
  \widehat\kappa_t
  =\kappa_{j_t}+\sum_{r=1}^{\gamma_t}2^r\kappa_{j_t+r},
  ```

  one has

  ```math
  \mathfrak e_0
  =\sum_j\kappa_j2^j3^{u-s_{j+1}}
  =\sum_t\widehat\kappa_t\omega_t2^{-L_t}.
  ```

- **Local gap-carry recurrence and alphabet (WU-R4).** — *Proved.*

  ```math
  2^{\gamma_t+1}R_{j_{t+1}}
  =3R_{j_t}+1+2^n\widehat\kappa_t,
  \qquad
  -2\le\widehat\kappa_t\le2^{\gamma_t+1}-1.
  ```

  Negative digits are $-2$ or $-1$ and require zero carry on every following
  zero step in the gap.

- **Explicit canonical lift-zero and weighted balance (WU-R5).** — *Proved.*
  The explicit two-logarithm bound and $u<n/\log_2 3$ give

  ```math
  m_A<0.211n^{14.3}.
  ```

  Thus canonical lift-zero holds for integer-cycle candidates from $n=91$,
  the quarter-cap onset is $n=505$, and every candidate in that range obeys

  ```math
  \sum_t\pi_L(t)\widehat\kappa_t=0.
  ```

- **Negative-carry address threshold (WU-R6).** — *Proved.* If
  $\widehat\kappa_t=-q$, $q\in\{1,2\}$, then

  ```math
  R_{j_t}\ge\frac{q2^n-1}{3}.
  ```

- **Signed carry--Knight summation by parts (WU-R7).** — *Proved in coprime
  rows.* The signed gap-carry polynomial satisfies

  ```math
  2^n\sum_t\widehat\kappa_t\gamma^{-(r_t+uL_t)}
  +\mathcal P_L(\gamma)
  \equiv0\pmod D.
  ```

  This identity is a syzygy for linked word/carry data. Combined with CRF-R47 it
  transfers admissibility to signed-carry vanishing; by itself it is neither
  CRF-R47 nor an independent admissibility congruence.

- **Exact minimum-root locking threshold (WU-R8).** — *Proved.* For a
  hypothetical positive integer cycle with $u\ge2$, define

  ```math
  \mu_{n,u}
  =\min_{1\le t<u}
  \frac{\lfloor tn/u\rfloor+1-t\log_2 3}{t}.
  ```

  If $x_{\min}>1/[3(2^{\mu_{n,u}}-1)]$, then the minimum-coordinate root is
  the canonical minimum-numerator maximum-walk root.

- **Exact Green-to-carry change of measure (WU-R9).** — *Proved.* With the
  WFE-W8 Green measure $\pi_0(t)=\omega_t/M_{u,z}$,

  ```math
  \pi_L(t)
  =
  \frac{\pi_0(t)2^{-L_t}}{Q_{2,\pi_0}(L)},
  \qquad
  Q_{2,\pi_0}(L)=\frac{F(L)}{M_{u,z}}.
  ```

  Thus the WU-R5 balance is equivalently
  $\sum_t\pi_0(t)2^{-L_t}\widehat\kappa_t=0$.

- **First lift-overflow rigidity (WU-R10).** — *Proved on the positive
  integral branch.* If $\upsilon_j=0<\upsilon_{j+1}$, then

  ```math
  w_j=1,
  \qquad
  \kappa_j=-2,
  \qquad
  \upsilon_{j+1}=1,
  \qquad
  R_j=X_j\ge\frac{2^{n+1}-1}{3}.
  ```

  The full integral lift/cylinder skew product is also exactly quantized by
  the parity of $\upsilon_j$ and the odd-step residue thresholds
  $(2^n-1)/3$ and $(2^{n+1}-1)/3$.

- **Terminal overflow forces macroscopic bridge loss (WU-R11).** — *Proved
  for a hypothetical nontrivial positive integer cycle in the IA AB strip
  with $n\ge505$.* Put $B_{\text{tail}}=\lceil n/4\rceil$ and

  ```math
  H_{\text{tail}}
  =
  \left\lfloor
  B_{\text{tail}}-\log_2 3-\epsilon
  +\log_2(1-2^{-n-1})
  \right\rfloor+1.
  ```

  Any positive lift after $B_{\text{tail}}$ forces

  ```math
  \frac{\Delta(L)}{M_{u,z}}
  >
  \frac{H_{\text{tail}}-1+2^{-H_{\text{tail}}}}
  {2\Lambda_{n,u}u}.
  ```

- **High-return carry-free suffix and prefix localization (WU-R12).** —
  *Proved under WU-R11's hypotheses.* Strictly exceeding the complementary
  return threshold forces

  ```math
  \upsilon_j=\kappa_j=0
  \qquad(B_{\text{tail}}\le j<n),
  ```

  with $\upsilon_n=0$, and confines the exact carry-source balance to the
  prefix of length $B_{\text{tail}}$. The analogous implication from
  $m(w)/m_A$ is a high-relative-floor theorem; Barina's basin lower bound
  $2^{71}/m_A$ decays with $m_A$ and does not supply it uniformly.

- **First-loss mechanical-address localization (WU-R13).** — *Proved for a
  hypothetical nontrivial positive integer cycle in the IA AB strip with
  $n\ge505$.* Let $p=\min\{t:L_t>0\}$,
  $e=\lfloor pn/u\rfloor-1$, and $B=\lceil n/4\rceil$. If $e\ge B$, then

  ```math
  x=R_{\mathrm{AB}}(e)=R_{\mathrm{AB}}(B)<2^B,
  \qquad
  e\le\tau_B(n,u),
  ```

  where $\tau_B$ is the last prefix depth over which the mechanical residue
  remains equal to its depth-$B$ value.

- **Forced completion of the late-depth branch (WU-R14).** — *Proved under
  WU-R13's hypotheses.* If $e\ge B$, the first $B$ bits are the mechanical
  prefix $U_{\mathrm{AB}}$. Put $x_B=R(U_{\mathrm{AB}})$ and
  $y_B=T_{U_{\mathrm{AB}}}(x_B)$. The branch is impossible when
  $y_B\ge2^{n-B}$; otherwise its only possible rooted word is

  ```math
  U_{\mathrm{AB}}\operatorname{Itin}_{n-B}(y_B),
  ```

  still subject to weight, canonical-root, first-depth, and exact-return
  checks.

- **Ascent-weighted terminal overflow wall (WU-R15).** — *Proved under
  WU-R11's hypotheses.* With $d=\gcd(n,u)$ and

  ```math
  c_{\mathrm{asc}}(n,u)
  =
  \frac{2^{1-(z-d)/u}(1-2^{-d/u})}{\Lambda_{n,u}d},
  ```

  every bridge ascent phase has mechanical mass greater than
  $c_{\mathrm{asc}}(n,u)$. A rise of $H$ therefore forces

  ```math
  \frac{\Delta(L)}{M_{u,z}}
  >c_{\mathrm{asc}}(n,u)(H-1+2^{-H}).
  ```

  On the terminal-overflow branch, the bound tends to $\ln3/3$ along
  near-critical coprime rows. Its contrapositive strengthens WU-R12's
  high-relative-floor hypothesis but does not supply that premise uniformly.

- **Mechanical Hensel quotient and first-loss window (WU-R16).** — *Proved
  under WU-R13's setup.* Let

  ```math
  \chi_B=\frac{M_{u,z}-DR_{\mathrm{AB}}(B)}{2^B}.
  ```

  Then the mechanical address continuation is exactly

  ```math
  C_B=\tau_B-B=\min\{n-B,v_2(\chi_B)\}.
  ```

  Every WU-R13 candidate has $e-B\le C_B$, so its first positive bridge index
  belongs to a half-open interval containing at most
  $\lceil u(C_B+1)/n\rceil$ integers.

- **First-loss prefix weight and binary-to-ternary transport (WU-R17).** —
  *Proved under the CRF-R17 first-loss, exact-cycle, and CRF-F8 selected-root low-entry
  hypotheses.* If $p_{\mathrm{loss}}$ is the first positive bridge index and

  ```math
  e_{\mathrm{loss}}
  =
  \left\lfloor\frac{p_{\mathrm{loss}}n}{u}\right\rfloor-1,
  ```

  then the length-$e_{\mathrm{loss}}$ mechanical prefix
  $U_{\mathrm{loss}}$ has exactly $p_{\mathrm{loss}}$ one-bits. Every exact
  low-entry candidate is therefore

  ```math
  x=R(U_{\mathrm{loss}})+2^{e_{\mathrm{loss}}}s
  ```

  in an explicit finite $s$-range, and

  ```math
  T_{U_{\mathrm{loss}}}(x)
  =H(U_{\mathrm{loss}})+3^{p_{\mathrm{loss}}}s.
  ```

  A compatible continuation $V$ of length $m$ and weight $v$ restricts
  $s=s_V+2^mt$ and produces an exact endpoint progression of step
  $3^{p_{\mathrm{loss}}+v}$. Identification with SP-R13's historical
  selector coordinate, residue, finite range, and target interval is not part
  of WU-R17.

- **Exact partial closure-budget comparison and mechanical bound (WU-R18).**
  — *Exact comparison proved for every positive-$D$ prefix with positive
  cylinder residue; bounds proved for the lower-mechanical prefix.*  If $U$
  has length $B$, weight $k$, cylinder pair $(R,H)$, and
  $\varepsilon=n-u\log_2 3$, then

  ```math
  \mathscr E(U;R)-\varepsilon
  =
  \log_2\frac{3^{u-k}H}{2^{n-B}R}.
  ```

  Hence the sign is decided by one exact integer comparison.  For
  $\delta=\varepsilon/u$, the mechanical prefix satisfies

  ```math
  \mathscr E(U;R)
  \le
  \log_2\left(
  1+\frac{2^{k\delta}-1}{3R(2^\delta-1)}
  \right),
  ```

  so scalar exhaustion requires

  ```math
  R\le
  \frac{2^{k\delta}-1}
  {3(2^\delta-1)(2^\varepsilon-1)}.
  ```

  The simpler corollary is

  ```math
  \mathscr E(U;R)
  <\frac{k2^{\varepsilon}}{3R\ln2},
  ```

  so scalar exhaustion $\mathscr E(U;R)\ge\varepsilon$ requires
  $R<k2^{\varepsilon}/(3\varepsilon\ln2)$.  This closes the proposed scalar
  mechanism, not every use of partial closure in a coupled invariant.  If a
  suffix $V$ of length $N=n-B$ and weight $v=u-k$ returns $H$ to $R$, then

  ```math
  2^NR-3^vH=\rho(V),
  \qquad
  \mathscr E(U;R)+\mathscr E(V;H)=\varepsilon.
  ```

  Thus the surviving interface is exact membership of the cross-determinant
  in the legal suffix-numerator language together with the itinerary, return,
  root, address, and carry constraints.

- **Global phasewise lift-zero and carry-free reduction (WU-R19).** — *Proved
  for every hypothetical positive integer cycle with $n\ge505$.* At every
  cyclic phase,

  ```math
  0<X_j=R_j<2^n,
  \qquad
  \upsilon_j=0,
  \qquad
  \kappa_j=0.
  ```

  Hence $g_j=\mathfrak e_j=\widehat\kappa_t=0$ wherever defined. The result
  does not force the canonical bridge $L$ to vanish.

- **Reciprocal quarter-cylinder contact (WU-R20).** — *Proved from CRF-F8 for
  every hypothetical positive integer cycle with $n\ge505$.* At the canonical
  AB root, split $w=UV$ at $B=\lceil n/4\rceil$ and put
  $x=X_0$, $y=T_U(x)$, and $k=|U|_1$. Then

  ```math
  \mathcal C(U)=(x,y),
  \qquad
  \mathcal C(V)=(y,x),
  ```

  and

  ```math
  2^By=3^kx+\rho(U),
  \qquad
  2^{n-B}x=3^{u-k}y+\rho(V).
  ```

  The two CRF-R24 composition lifts vanish for this factorization.

### 3.1b Reciprocal-band and local-norm results

Canonical source:
[`reciprocal-band-norm-results.md`](integer-admissibility/direct-exclusion/reciprocal-band-norm/results/reciprocal-band-norm-results.md).

- **All-root reciprocal-cut band (RBN-R1).** — *Proved for hypothetical
  positive integer cycles in positive-$D$ rows.*  With

  ```math
  M_{n,u}^{\mathrm{orb}}
  =\left(\frac32\right)^u(m_A+1)-1,
  ```

  every phase has $X_j\le M_{n,u}^{\mathrm{orb}}$.  If both $B$ and $n-B$
  exceed $\log_2M_{n,u}^{\mathrm{orb}}$, then at every cyclic root

  ```math
  \mathcal C(U_j)=(X_j,X_{j+B}),
  \qquad
  \mathcal C(V_j)=(X_{j+B},X_j).
  ```

  Put

  ```math
  \beta_{\mathrm{rec}}
  =1-\frac1{\log_2 3}.
  ```

  For fixed
  $0<\eta<(1-2\beta_{\mathrm{rec}})/2$ and all sufficiently large $n$, every
  integer cut in

  ```math
  (\beta_{\mathrm{rec}}+\eta)n
  \le B\le
  (1-\beta_{\mathrm{rec}}-\eta)n
  ```

  has this reciprocal property.  The limiting maximal normalized band width
  is $1-2\beta_{\mathrm{rec}}\approx0.261859507$.

- **Sliding positive closure measure (RBN-R2).** — *Proved for hypothetical
  positive integer cycles.*  With

  ```math
  \lambda_j^{\mathrm{cl}}
  =\mathbf1_{\{w_j=1\}}
  \log_2\left(1+\frac1{3X_j}\right)
  ```

  and

  ```math
  \mathscr E_j(B)
  =\log_2\frac{2^BX_{j+B}}{3^{k_j(B)}X_j},
  ```

  one has

  ```math
  \mathscr E_j(B)=\sum_{s=0}^{B-1}\lambda_{j+s}^{\mathrm{cl}},
  \qquad
  \mathscr E_j(B)+\mathscr E_{j+B}(n-B)=\varepsilon,
  ```

  ```math
  \sum_j\mathscr E_j(B)=B\varepsilon,
  \qquad
  \mathscr E_{j+1}(B)-\mathscr E_j(B)
  =\lambda_{j+B}^{\mathrm{cl}}-\lambda_j^{\mathrm{cl}}.
  ```

  On an RBN-R1 reciprocal cut,

  ```math
  \mathscr E_j(B)
  =\log_2\left(
  1+\frac{\rho(U_j)}{3^{k_j(B)}X_j}
  \right).
  ```

- **Tame distinguished-root norm decomposition (RBN-R3).** — *Proved for
  coprime rows at $p^e\parallel D$ with $p\nmid un$.*  For
  $f=X^u-2$ and $h=2X^{n-u}-3$,

  ```math
  \operatorname{Res}(f,h)=\pm D.
  ```

  If $\alpha^u=2$ is the Hensel lift of the Knight root, every off-diagonal
  root $\alpha\zeta$, $\zeta\ne1$, satisfies
  $v_p(h(\alpha\zeta))=0$.  Thus the whole $p^e$ row-intersection depth lies
  on the distinguished branch.  For a monic cap $Q$, the capped depths split
  exactly as

  ```math
  a_p=\min\{e,d_p+s_{2,p}\},
  \qquad
  b_p=\min\{e,d_p+s_{3,p}\},
  ```

  where $d_p$ is the distinguished Knight depth and $s_{2,p},s_{3,p}$ are
  the sums over the nontrivial $u$th- and $n$th-root branches.  This does not
  compare the two off-diagonal sums or cover wild primes.

- **Clean-killer and factor-degree criteria (RBN-R4).** — *Proved for monic
  integral cap polynomials, with no tame-prime hypothesis.*  For every prime
  $p$,

  ```math
  \gcd_{\mathbb F_p}(\overline Q,X^u-2)=1
  \Longrightarrow
  p\nmid\operatorname{Res}(Q,X^u-2).
  ```

  If $\mu_p(u,2)$ is the least irreducible-factor degree of $X^u-2$ over
  $\mathbb F_p$, then

  ```math
  \mu_p(u,2)>\deg Q
  \Longrightarrow
  p\nmid\operatorname{Res}(Q,X^u-2).
  ```

  Hence a divisor $p\mid D$ with $\mu_p(u,2)>z$ kills every legal cap of
  degree at most $z$ in the row.

- **All-prime diagonal/off-diagonal decomposition and degree budget
  (RBN-R5).** — *Common-factor and coprimality statements proved for every
  coprime row and every $p\mid D$; degree-budget and valuation consequences
  remain tame.*  If
  $\overline\gamma$ is the Knight root, then in every residue characteristic

  ```math
  \gcd_{\mathbb F_p[X]}(X^u-2,X^n-3)=X-\overline\gamma.
  ```

  For

  ```math
  G_{2,p}=\gcd(\overline Q,X^u-2),
  \qquad
  G_{3,p}=\gcd(\overline Q,X^n-3),
  ```

  the distinguished factor $X-\overline\gamma$ occurs in both exactly when
  $\overline Q(\overline\gamma)=0$.  After removing one common copy, the two
  remaining gcds are coprime, even at wild primes.  Also
  $p\mid R_q(Q)$ iff $\deg G_{q,p}>0$ for $q=2,3$.  At tame primes their
  degrees obey the corrected off-diagonal factor-degree budget and give the
  exact clean-depth and switch-fill consequences stated in the source.  The
  theorem does not extend RBN-R3's wild Hensel-depth formulas.

- **Modulus-prime linear factor and row-gate vacuity (RBN-R6).** — *Proved
  for every coprime row and every prime $p\mid D$.*  The Knight unit gives

  ```math
  X-\overline\gamma\mid X^u-2,
  \qquad
  X-\overline\gamma\mid X^n-3
  \quad\text{in }\mathbb F_p[X].
  ```

  Hence both binomials have least irreducible factor degree $1$.  In
  particular, RBN-R4's row-wide condition $\mu_p(u,2)>z$ cannot hold at a
  modulus prime when $z>0$.  The cap-specific clean-gcd criterion survives;
  useful factor-degree refinements must remove the distinguished factor or
  control its intersection with the cap.

- **Exact integral repayment quotient and content test (RBN-R7).** — *Proved
  for coprime positive-$D$ rows.*  In
  $A=\mathbb Z[X]/(X^u-2)$, multiplication by $h=2X^{n-u}-3$ has cyclic
  cokernel $\mathbb Z/D\mathbb Z$.  Thus Knight admissibility is equivalent
  to the unique integral quotient $Q\equiv hB_Q\pmod{X^u-2}$.  The explicit
  Green inverse $W_2$ satisfies $hW_2=D$ in $A$, giving
  $DB_Q=[QW_2]_{X^u=2}$ and an exact coefficient-content test at every
  divisor of $D$.  The dual quotient gives the corresponding $R_3$ statement
  and both exact norm quotients.

- **Sparse repayment-span obstruction (RBN-R8).** — *Proved for coprime
  positive-$D$ rows.*  If the nonzero coefficients of $Q$ are $3$-adic
  units, an admissible Knight-ordered zero span of length $\ell_3(Q)$ forces
  $\|B_Q\|_\infty\ge3^{\ell_3(Q)}$ and

  ```math
  \frac D{2^n}<\frac{2s_QH_Q}{3}3^{-\ell_3(Q)}.
  ```

  The dual odd-coefficient statement gives the analogous $2$-adic span
  bound.

- **Singleton sparse-repayment specialization (RBN-R8.6).** — *Proved for
  admissible legal singletons on coprime positive-$D$ rows.* The three-term
  boundary has a mechanically ordered zero run of length
  $\ell_3\ge\lceil(u-3)/3\rceil$, and admissibility forces

  ```math
  \|B_Q\|_\infty\ge3^{\ell_3},
  \qquad
  \frac D{2^n}<4\cdot3^{-\ell_3}.
  ```

- **Row-uniform sparse-circuit inequality (RBN-R9).** — *Proved in the
  coprime IA strip for circuits whose every nonzero coefficient is a
  $3$-adic unit, using imported explicit two-logarithm estimates of Laurent
  and Gouillon.*  Every such admissible circuit satisfies

  ```math
  \ell_3(Q)\log3
  <\mathcal L_m(u)+\log\left(\frac{4s_QH_Q}{3}\right),
  ```

  with the explicit Laurent constants stated in the source.  Gouillon's
  asymptotic refinement forces $s_Q=\Omega(u/\log u)$ for admissible CRF-R51
  height-one caps, whose nonzero coefficients are all $1$ or $-1$.

- **Coprime singleton large-row exclusion (RBN-R9.5).** — *Proved using
  Laurent's imported explicit two-logarithm theorem.* On a coprime row in
  the strip $1\le u<n<2u$, every legal singleton satisfies

  ```math
  u>137{,}500{,}000{,}000
  \Longrightarrow
  D\nmid F(e_p).
  ```

  The proof specializes RBN-R8.6 and RBN-R9, then closes the displayed
  threshold with exact rational logarithm bounds and a monotonicity estimate.

- **Uniform two-Knight-cap exclusion (RBN-R10).** — *Row threshold proved
  using RBN-R9; its cycle-domain specialization additionally imports
  Hercher's Corollary 29 and Barina's verified basin.*  For every legal
  two-Knight cap on a positive-$D$ row,

  ```math
  u\ge15{,}430
  \Longrightarrow Q_J(\gamma)\not\equiv0\pmod D.
  ```

  Hercher's Corollary 29 requires verification through
  $3\cdot2^{69}$ to force $u>1.375\times10^{11}$; Barina's verification below
  $2^{71}$ supplies that hypothesis.  Conditional on this combined import,
  no two-Knight cap is integer admissible on a hypothetical-cycle row, and an
  admissible CRF-R51 height-one cap on that domain needs at least
  $5{,}091{,}963$ Knight intervals.  This
  is direct Knight nonvanishing, not either stronger standalone resultant
  nondivisibility statement.

- **Plateau-endpoint compression and cost alternative (RBN-R11).** — *Exact
  compression proved; cost conclusion proved when every nonzero endpoint
  coefficient is a $3$-adic unit.*  A $K$-plateau nonnegative Knight height
  profile compresses
  to an explicit endpoint polynomial with support at most $K$ and height at
  most $2^{M+1}$.  When every nonzero endpoint coefficient is a $3$-adic
  unit, fixed $K$ forces
  $M\ge(\log_2 3)u/K-O_K((\log u)^2)$.

- **Auxiliary exact repayment decompositions (RBN-R12a--RBN-R12d).** —
  *Proved under their displayed hypotheses.*  These are the folded two-wall
  Smith quotient and sign constraints, reciprocal dense-positive norm
  representatives, the uniform $J=\{1,3\}$ cyclotomic two-cap exclusion, and
  the $d=\gcd(n,u)>1$ reduced-block cokernel decomposition.  The last does
  not absorb the separate noncoprime cofactor $S_d$.

### 3.1c Central bridge results

Canonical source:
[`central-bridge-results.md`](integer-admissibility/direct-exclusion/central-bridge/results/central-bridge-results.md).

- **Singleton counterfamily to the universal loss bounds (CBR-R1).** —
  *Proved.*  For every $u\ge4$, the coprime positive-$D$ row
  $(n,u,z)=(2u-1,u,u-1)$ has the legal singleton bridge $L_u=e_2$ with

  ```math
  K(L_u)=3,
  \qquad
  M(L_u)=1,
  \qquad
  \Delta_{\mathrm{AB}}^{\mathrm{root}}(L_u)=4\cdot3^{u-3},
  \qquad
  \Delta_{\mathrm{rot}}(L_u)=0,
  ```

  while $M_{u,u-1}=2\cdot4^{u-1}-3^{u-1}$.  Hence the normalized ratios in
  the original universal IA-02/C2 and IA-02/C3 legal-bridge conjectures tend
  to zero.  Those formulations are false for every absolute positive
  constant.  The family is not integer admissible, so the result does not
  preclude a theorem restricted to the admissible/high-complexity residual
  branch.

- **Exact maximum-root census through $n=22$ (CBR-C1).** —
  *Computer-assisted proved on the declared finite domain.*  Across every
  maximum-walk root of every gap necklace in the coprime positive-$D$ IA
  strip through $n=22$, after removing zero bridges, the census contains
  `72,168` records in `19` rows.  It finds no A1 support or height failure,
  exact boundary-evaluation/quotient equivalence throughout, and no nonzero
  integer-admissible record.  The latter makes the A1 admissibility implication
  and B3 packing counts vacuous rather than positive evidence.

- **Canonical boundary reconstruction and legality (CBR-R2).** —
  *Proved for coprime positive-$D$ rows in the IA strip $0<z<u$.*  The dyadic
  Knight profile has a unimodular boundary map $\partial_u$ with an explicit
  cumulative-sum inverse.  Its canonical polynomial $Q_L^\partial$ has
  support exactly $K(L)$, content one, exact $2$-adic and odd-prime boundary
  valuations, and vanishes at the Knight unit modulo $D$ exactly when
  $D\mid F(L)$.  The inverse conditions characterize legal bridge
  polynomials relative to the fixed row.

- **Nested legal layers, coarea, and Green pairing (CBR-R3).** — *Proved.*
  Every bridge is a strictly nested stack of legal binary superlevel bridges,
  every nonzero bridge satisfies $M(L)\le K(L)-2$, and the boundary polynomial
  is their exact dyadic endpoint sum.  Exact weighted and unweighted coarea,
  rooted-loss summation-by-parts, near-flat mechanical-weight, and two-order
  boundary identities follow.

- **Positive representative and full-support repayment (CBR-R4).** —
  *Proved; orbit conclusions are cycle-conditional.*  The dense positive
  polynomial $\mathcal V_L$ has the same distinguished and residue-field
  obstruction as $Q_L^\partial$.  Under admissibility its RBN-R7 quotient is
  positive and recovers the odd orbit with exact dyadic valuations.  For a
  least-period cycle, $B_{Q_L^\partial}$ is nonzero at all $u$ exponents, and
  the forced resultant quotient transfers to either positive response.

- **All-gap packing and plateau-rank obstruction (CBR-R5).** — *Proved for
  least-period admissible bridges.*  All source-free Knight arcs contribute
  simultaneous $3$-power lower bounds to every $\ell^p$ repayment norm.  In
  particular,

  ```math
  3^{\lceil u/K\rceil-1}
  <\frac{2}{3\delta}\left((K+1)2^{K-2}-K\right),
  ```

  For every sequence of such bridges with $u_j\to\infty$, if
  $\log(1/\delta_j)=o(\sqrt{u_j})$, then
  $K(L_j)\ge(\sqrt{\log_2 3}-o(1))\sqrt{u_j}$. For sequences encoding
  hypothetical nontrivial positive cycles, Laurent's Corollary 2 gives
  $\log(1/\delta_j)=O((\log u_j)^2)=o(\sqrt{u_j})$, so the same bound follows
  without an additional asymptotic hypothesis. This last clause is proved
  conditional on the imported Laurent theorem; the finite and conditional
  asymptotic statements are internal.

- **Constant-coefficient repayment energy (CBR-R6).** — *Proved under
  admissibility.*  Scaling Knight coefficients by $2^{r/u}$ converts the
  repayment recurrence to one constant-coefficient cyclic operator.  Its
  exact Fourier spectrum, Dirichlet energy, and positive boundary-work
  identity force at least one of the $K(L)$ source boundaries to carry the
  average total repayment work.

- **Low-height positive quotient and strict factor-two ordering (CBR-R7).** —
  *Proved for least-period admissible bridges.* Quotient sign changes require a
  source coefficient of magnitude at least five.  Hence $M(L)\le2$ forces
  coefficientwise positive repayment, equivalently the scaled odd orbit is
  strictly Knight-ordered inside one factor-two interval.

- **Unit-free row-uniform boundary complexity (CBR-R8).** — *Proved for
  least-period integer-admissible legal bridges in the coprime positive-$D$
  CBR domain, using Gouillon's imported row estimate.*  Full-support all-gap
  packing gives explicit unit-free inequalities and, asymptotically,

  ```math
  \begin{aligned}
  K(L)\bigl(\log H_Q+\log u\bigr)&=\Omega(u),\\
  K(L)\bigl(M(L)+\log u\bigr)&=\Omega(u).
  \end{aligned}
  ```

  In particular, $M(L)=1$ forces $K(L)=\Omega(u/\log u)$.  No
  coefficientwise $3$-adic-unit hypothesis is required.

- **Low-height normal forms and exact span contraction (CBR-R9).** — *Proved
  under the displayed CBR-R2 hypotheses; integral and positivity conclusions
  have their stated additional assumptions.*  The $M=1,2$ canonical
  boundaries are exact one- and two-layer endpoint circuits.  Under
  admissibility, every zero-source span contracts to

  ```math
  2^{\alpha_i}y_i-3^{m_{i+1}}y_{i+1}=q_{s_{i+1}}.
  ```

  The cyclic rank-$K$ matrix has determinant $D$, Smith form
  $\operatorname{diag}(1,\ldots,1,D)$, exact binary/ternary residue pins, and
  adjacent gcd dividing the intervening source.  In the positive low-height
  branch it gives an exact signed $K$-factor closure product.

- **Knight-chord determinants and prime resonance (CBR-R10).** — *Proved for
  every coprime positive-$D$ CBR row.*  A length-$k$ endpoint chord factors
  modulo $D$ through
  $D_k^{\mathrm{ch}}=2^{N_k^{\mathrm{ch}}}-3^{j_k^{\mathrm{ch}}}$, and

  ```math
  \gcd(D,D_k^{\mathrm{ch}})
  \mid\gcd(2^k-1,3^k-1).
  ```

  The restriction holds at full prime-power depth, not merely at the level of
  prime support.

- **Rational chord blocks and all-chord octave discrepancy (CBR-R11).** —
  *Proved whenever the rational canonical-boundary repayment is
  coefficientwise positive.*  Every physical Knight chord has an exact
  determinant/translation identity, and its inverse-boundary vector obeys

  ```math
  \left|
  \log_2\frac{\widetilde U_{r+k}}{U_r}-\frac ku
  \right|<\varepsilon_{n,u}.
  ```

  This applies to positive nonintegral residuals; admissibility is needed only
  to upgrade the associated rational coordinates to positive odd integers.

- **Rank-one span obstruction and partial-depth rigidity (CBR-R12).** —
  *Proved for every CBR-R9 contracted system; no boundary-admissibility
  assumption.*  At every $p\mid D$,
  the contracted matrix has rank $K-1$ modulo $p$, with one-dimensional
  left and right kernels whose nonzero vectors have full coordinate support.
  If the distinguished depth $d_p=v_p(G_D)$ is below $e=v_p(D)$, every
  contracted numerator coordinate has valuation exactly $d_p$.  Integrality
  is equivalent to divisibility by $D$ of the explicit scalar elimination
  numerator $\Theta_0^{\mathrm{span}}(\mathbf q)$.

- **Exact positive span-area identity and rearrangement bound (CBR-R13).** —
  *Exact identities proved for coefficientwise positive rational repayment;
  integral bounds proved for positive integral repayment.*  With
  $\alpha=2^{1/u}$ and $\sigma_i=r_{s_i}$,

  ```math
  \sum_i\alpha^{\sigma_i}y_i3^{m_i}
  \left(\Lambda_{n,u}^{m_i/u}-1\right)
  =2^M\left[1-(\alpha-1)\mathcal A_\alpha(L)\right].
  ```

  Weighted coarea and rearrangement give a rank-sensitive upper bound and a
  span-sensitive lower bound, including the explicit inequality CBR-R13.9.

- **CRT amplitude pins and neutral-segment restrictions (CBR-R14).** —
  *Proved for every positive integral CBR-R9 contracted system, with the
  stated low-height source alphabets.*  The two adjacent mixed-radix pins
  define a least positive amplitude $\mu_i$ and yield the exact
  pin–rearrangement necessary inequality.  Adjacent unit amplitudes admit
  only three transition motifs; an $M=1$ circuit cannot be all-unit and has
  no nonempty proper neutral segment.  The only two-internal-source neutral
  motif for $M=2$ is $(A,m,q_1,q_2)=\pm(1,1,3,-2)$.

- **Exact chord order and low-cardinality coset criteria (CBR-R15).** —
  *Proved for every coprime positive-$D$ CBR row and every $p\mid D$.*  The
  Knight subgroup is
  $\mathsf K_p=\langle\overline\gamma_p\rangle=\langle2,3\rangle$, with
  order
  $o_p^{\mathrm K}=\operatorname{lcm}(\operatorname{ord}_p(2),
  \operatorname{ord}_p(3))$.  A chord is resonant exactly when its length is
  divisible by this order.  Anchored one-chord and homogeneous two-chord
  relations satisfy the exact multiplicative-coset tests CBR-R15.5--CBR-R15.6;
  equal-length cancellation occurs exactly when $o_p^{\mathrm K}$ is even.

- **Exact pin-lift system and gap quantization (CBR-R16).** — *Proved for
  every positive integral CBR-R9 contracted system.*  Writing each amplitude
  as its least adjacent CRT representative plus
  $\mathcal N_i^{\mathrm{pin}}t_i$ produces a second cyclic mixed-radix
  system with determinant $D$.  The actual-oriented base gap obeys

  ```math
  \mathfrak G_0+\sum_iW_i^{\mathrm{lift}}t_i=0,
  \qquad
  W_i^{\mathrm{lift}}\ge
  18(\Lambda_{n,u}^{1/u}-1).
  ```

  Hence an integral repayment has either $\mathfrak G_0=0$ or
  $\mathfrak G_0\le-18(\Lambda_{n,u}^{1/u}-1)$.

- **Defect-block propagation and bounded-window determination (CBR-R17).**
  — *Proved for every positive integral CBR-R9 contracted system.*  The sign
  of each pin-lift defect forces a correction on a specified adjacent
  amplitude.  Corrections propagate through every zero-defect block in an
  explicit primitive power-of-two/power-of-three profile, giving the signed
  lower bound $\mathfrak L_1^{\mathrm{pin}}$ and the exact exclusion
  $\mathfrak G_0+\mathfrak L_1^{\mathrm{pin}}>0$.  Vanishing of all defects
  is equivalent to the adjacent CRT minima themselves forming the exact
  integral solution.  Radius-$r$ two-sided windows determine every amplitude
  once

  ```math
  6^r>\frac{2^M}{3(\Lambda_{n,u}^{1/u}-1)}.
  ```

- **Low-height closest-row theorem (CBR-R18).** — *Proved for every
  coprime, least-period, integer-admissible nonzero legal bridge in the
  positive-$D$ CBR domain with $M(L)\le2$.*  Positive repayment gives
  $x_{\min}\ge u/2^M$.  Torus closure handles $M=1$; for $M=2$, exact span
  cost, source divisibility, and layer-area incidence give

  ```math
  0<\varepsilon_{n,u}<1,
  \qquad
  n=\lceil u\log_2 3\rceil.
  ```

- **Closest-row grammar and span-locality bounds (CBR-R19).** — *Proved
  under CBR-R18, with the all-row estimate importing Gouillon's RBN-R9.3
  bound.*  For $u\ge67$, the lower-mechanical word has isolated zeroes and
  one-runs of length at most two.  Every span satisfies

  ```math
  m_i3^{m_i}(\Lambda_{n,u}^{1/u}-1)\le4.
  ```

  Nonconvergent rows have $m_{\max}\le2\log_3u+O(1)$ directly; Gouillon's
  bound gives $m_{\max}=O(\log u)$ and $K=\Omega(u/\log u)$ throughout the
  closest-row low-height domain.

- **[Bounded genealogy and root-feedback bands (CBR-R20)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r20--bounded-genealogy-and-root-feedback-bands).** — *Proved.* Short past-valuation words bound low-height endpoint multiplicity and force forbidden bands for one actual root. Includes the dense-support binary-word refinement; demands are alternatives, not additive.

- **[All-source-shift repayment nonvanishing (CBR-R21)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r21--all-source-shift-repayment-nonvanishing).** — *Proved.* On least-period integer-admissible bridges, every nonzero deterministic source shift has full-support repayment. Gives unit-free support and temporal chord-run bounds; excludes supercritical shields only in this source family.

- **[Physical rise mass cancels repayment amplitude (CBR-R22)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r22--physical-rise-mass-cancels-repayment-amplitude).** — *Proved.* Exact physical source/repayment identities cancel the height amplitude and yield root and height ceilings from rise-edge inverse-height mass.

- **[Corrected universal deficit threshold (CBR-R23)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r23--corrected-universal-deficit-threshold).** — *Proved with correction.* Uses the canonical linear plateau count, with the missing seam term restored. Replaces the unsupported finite BEAR-B45 cutoff; preserves the asymptotic normalized-deficit constant $\sqrt{\log_2 3}/12$.

- **[Continued-fraction discrepancy interface (CBR-R24)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r24--continued-fraction-discrepancy-interface).** — *Proved on the convergent-row branch.* Source-shift support equals gap-window discrepancy support, with exact signed determinant, cancellation-mass lower bound and Euclidean recurrence. Initial ladder distance uses the circular minimum; no packet obstruction is claimed.

- **[Physical-gap identities and CRT repair capacity (CBR-R25)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r25--physical-gap-identities-and-crt-repair-capacity).** — *Proved.* One same-witness repair balance and exact-gap CRT tail capacity, with support-height and quiet-run deficit bounds. Capacity is necessary, not sufficient; the mechanical-histogram example is calibration only.

- **[Same-root intersection and feedback (CBR-R26)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r26--same-root-intersection-and-feedback).** — *Proved conditional.* Licensed floors, ceilings and forbidden bands must share one root. Includes genealogy-truncated maximization of physical-run feedback; no uniform coverage assertion.

- **[Legal all-shift resistance at fixed height histogram (CBR-R27)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r27--legal-all-shift-resistance-at-fixed-height-histogram).** — *Proved for legal bridges.* For every sufficiently large coprime positive row, fixed-height-histogram bridges can have linear support and logarithmically bounded zero runs for every source shift. This is a geometry-only method limit, not an integer survivor.

- **[Source-shift mismatch and actual-root connector (CBR-R28)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r28--source-shift-mismatch-and-actual-root-connector).** — *Proved.* Exact cancellation demand $u+E_p$ strengthens the all-shift Green condition and forces an actual-root floor. Candidate/branch quantifiers remain explicit. Continued-fraction support formulas are valid subordinate corollaries, strictly weaker than the Green condition at equal mismatch information; no useful-shift existence is proved.

- **[One-sided factor uniqueness at the common state scale (CBR-R29)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r29--one-sided-factor-uniqueness-at-the-common-state-scale).** — *Proved.* Equal incoming gap words and the common state envelope force all cyclic factors to be distinct when $3^k\ge2^M m_{\mathrm{mech}}$, $1\le k<u$. The explicit row-only radius is eventually logarithmic for $M=O(\log u)$; this is a composition of existing genealogy and state bounds.

- **[Exclusion of the balanced reset-rich critical comb (CBR-R30)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r30--exclusion-of-the-balanced-reset-rich-critical-comb).** — *Proved.* The P15 event grammar with balanced even mountain heights, arbitrary unary padding/order, $q=\Theta(u/\log u)$ and $z-s=\Theta(u)$ cannot be a least-period integer zero for sufficiently large $u$. Most logarithmic event windows have too few factor types to satisfy CBR-R29. Non-P15 bridges remain uncovered; no numerical cutoff is asserted.

- **[Fixed-chord capacity and row-excess localization (CBR-R31)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r31--fixed-chord-capacity-and-row-excess-localization).** — *Proved.* Fixed-pattern CRT capacity gives a finite same-root deficit inequality. On unbounded families with positive row excess bounded away from zero, the normalized deficit has liminf at least $1/24$; deficit limsup strictly below $1/24$ forces excess to zero. Neither a universal $1/24$ floor nor a whole-sequence either/or is asserted.

- **[Ordered repair tails and surcharge feasibility (CBR-R32)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r32--ordered-repair-tails-and-surcharge-feasibility).** — *Proved.* Positive-gap order and disjoint repair/surcharge tail capacities give a finite necessary histogram/state-window test refining CBR-R25. Cyclic distances use positive lifts, including the one-gap case. No firing histogram, sufficient realization criterion or generic row exclusion is supplied.

- **[Clean-window support capacity (CBR-R33)](integer-admissibility/direct-exclusion/central-bridge/results/CBR-zero-results.md#cbr-r33--clean-window-support-capacity).** — *Proved.* Mechanical factor complexity and attained odd-state spacing bound clean windows at the same-source root scale, forcing $N_+=\Omega(u/\log u)$ without a maximum-height hypothesis. This finite support/root constraint subsumes the retained ORCA6 component-capacity estimate; it is not a whole-row exclusion.

- **Exact counterexamples to the universal span–pin target (CBR-C2).** —
  *Computer-assisted proved on the 5,874-record CBR-E2 sampled domain.*
  Exact CRT minima and certified algebraic-root sign evaluation give 5,844
  positive and 30 negative rearranged span–pin gaps.  Hence the provisional
  universal strict inequality in IA-03 Section 9 is false for legal
  low-height bridges.  Restoring actual Knight exponents rescues eight but
  leaves 22 negative height-two cases on rows $(46,29)$ and $(65,41)$.
  Zero nonempty proper neutral contracted segments occur in the full panel.
  The result does not assert integer admissibility of any sampled residual.

### 3.2 Triangular address and shadow

Canonical source:
[`selector-phase-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md).
Historical derivation source:
[`proof-outline-v4.md`](integer-admissibility/direct-exclusion/selector-phase/proofs/proof-outline-v4.md).

Let $R=\sum_{t=0}^{n-1}\ell_t2^t$ be the least parity-cylinder residue of a
rooted word $w$, let $R^{<t}=\sum_{j<t}\ell_j2^j$, and put

```math
S_t=\sum_{j<t}w_j,
\qquad
q_t^{\mathrm{tri}}
=\frac{3^{S_t}R^{<t}+A_t^{\mathrm{pref}}}{2^t},
```

where $A_t^{\mathrm{pref}}$ is defined by

```math
2^tT_{w_0\cdots w_{t-1}}(x)
=3^{S_t}x+A_t^{\mathrm{pref}}.
```

- **SP-R1--SP-R2 (historical L2A): triangular address and low entry.** — *Proved.* The address bits obey

  ```math
  \ell_t\equiv w_t-q_t^{\mathrm{tri}}\pmod2.
  ```

  For every $0\le B\le n$,

  ```math
  R<2^B
  \iff
  \ell_t=0\quad(B\le t<n).
  ```

  Let $q_0=R$ and $q_{t+1}=T_{w_t}(q_t)$ be the ordinary integer shadow.
  Under these equivalent conditions, $q_t^{\mathrm{tri}}=q_t$ on the suffix,
  and
  $q_{t+1}=T_{w_t}(q_t)$ for $B\le t<n$.

- **SP-R3 (historical L3): suffix singleton residue.** — *Proved.* Let
  $s=w_B\cdots w_{N-1}$ have length $L=N-B$, and let
  $r_2(s)\in[0,2^L)$ be its unique parity-cylinder residue. The integer-shadow
  entrance satisfies $q_B\equiv r_2(s)\pmod{2^L}$. If $R<2^B$ and $L>2B$,
  then

  ```math
  q_B=r_2(s).
  ```

- **SP-R4 (historical L4A): affine suffix identity.** — *Proved.* On a zero-address suffix put

  ```math
  P_t=\prod_{m=0}^{t-1}a_{w_{B+m}}
  =\frac{3^{\sum_{m<t}w_{B+m}}}{2^t}.
  ```

  Then, for $0\le t\le N-B$,

  ```math
  X_{B+t}-q_{B+t}=P_t(X_B-q_B).
  ```

- **SP-R5 (historical L4B): global shadow identity.** — *Proved.* Let
  $\delta_{\mathrm{cyc}}=1-3^u/2^n$,
  $\Delta_{\mathrm{sh}}=T_w(R)-R$,
  $E_{\mathrm{sh}}=\Delta_{\mathrm{sh}}/\delta_{\mathrm{cyc}}$, and
  $A_t^{\mathrm{hom}}=\prod_{m<t}a_{w_m}$. Then

  ```math
  X_t=q_t+A_t^{\mathrm{hom}}E_{\mathrm{sh}}
  \qquad(0\le t\le n).
  ```

  At every cyclic root $j$ there is $k_j\in\mathbb Z_{\ge0}$ such that

  ```math
  X_j=R_j+2^nk_j.
  ```

- **SP-R7 (historical L5-Fence): pullback fence.** — *Proved.* If
  $m(w)\ge fm_A$ and $G_A^-(w)\le\sigma$, then

  ```math
  E_{\mathrm{sh}}\ge
  \Theta_{\mathrm{all}}(f,\sigma)
  :=
  \max_{0\le t<n}
  \frac{(f+h_A(t)/m_A-\sigma)m_A-q_t}{A_t^{\mathrm{hom}}}.
  ```

- **SP-R8 (historical L6): witness implies centered damage.** — *Proved.* If
  $m(w)\ge fm_A$ and, for some $t$ and $\eta>0$,

  ```math
  X_t(w)\le\left(f+\frac{h_A(t)}{m_A}-\eta\right)m_A,
  ```

  then $G_A^-(w)\ge\eta$.

---

## 4. Sturmian Cylinder Theorems

Source: [`abc-layer1-results.md`](integer-admissibility/direct-exclusion/abc/layer1/results/abc-layer1-results.md).

Put $r=n/u$, $s=r-1$, and suppose $1<r<2$. Define the mechanical support-gap
word and phase by

```math
\mathfrak g_j=1+\mathbf1_{\{\{jr\}\ge1-s\}},
\qquad
\theta_j=\{jr\}=\frac{d_j}{u},
\qquad
\nu_j=\left\lfloor\frac{jn}{u}\right\rfloor,
\qquad
d_j=jn-\nu_ju\in[0,u).
```

- **Rotation-cylinder coding (R1–R2).** — *Proved.* Every finite centered gap
  word $v$ determines a half-open interval
  $I_v(s)=[A_v(s),B_v(s))$ such that $v$ occurs at phase $j$ iff

  ```math
  0\le d_j-uA_v(s)<u(B_v(s)-A_v(s)).
  ```

- **Main-cylinder determinant theorem (R3).** — *Proved.* If
  $1/2<s<3/5$, put $\delta=d_j-(n-u)$ and $M=8u-5n$. Then

  ```math
  2212121\text{ occurs at }j
  \iff
  0\le\delta<M.
  ```

  With $J=j-1$ and $U=\nu_j-1$, one has $\delta=Jn-Uu$.

- **Radius-three wall partition (R4).** — *Proved.* Under the same hypotheses,

  ```math
  \begin{aligned}
  2122121&\iff3u-2n\le\delta<0,\\
  2212121&\iff0\le\delta<8u-5n,\\
  2212122&\iff8u-5n\le\delta<5u-3n.
  \end{aligned}
  ```

- **Determinant-one forcing (R5).** — *Proved.* Let
  $U_{\mathrm{par}}/V_{\mathrm{par}}$ satisfy

  ```math
  V_{\mathrm{par}}n-U_{\mathrm{par}}u=1,
  \qquad
  8u-5n>1.
  ```

  At $j=V_{\mathrm{par}}+1$, the local word is `2212121`, and
  $\nu_j=U_{\mathrm{par}}+1$. Hence the active phase
  $p=U_{\mathrm{par}}+2$ satisfies $p-1=\nu_j$.

- **Determinant-ray invariance (R6).** — *Proved.* If a seed $(n_0,u_0)$
  satisfies
  $V_{\mathrm{par}}n_0-U_{\mathrm{par}}u_0=1$, then

  ```math
  (n_k,u_k)
  =(n_0+kU_{\mathrm{par}},u_0+kV_{\mathrm{par}})
  ```

  satisfies the same determinant equation for all $k\ge0$, and

  ```math
  8u_k-5n_k
  =(8u_0-5n_0)+k(8V_{\mathrm{par}}-5U_{\mathrm{par}}).
  ```

- **Positive-defect perturbation (R7).** — *Proved.* If
  $V_{\mathrm{par}}n-U_{\mathrm{par}}u=1$ and
  $u_\Delta=u-\Delta$, then

  ```math
  V_{\mathrm{par}}n-U_{\mathrm{par}}u_\Delta
  =1+U_{\mathrm{par}}\Delta,
  \qquad
  M_\Delta=M_0-8\Delta.
  ```

  The perturbed phase remains in the main cylinder iff

  ```math
  (U_{\mathrm{par}}+8)\Delta<M_0-1.
  ```

- **CF-small classification (R10).** — *Proved.* For a main-cylinder pair
  $(U,J)$ with $\delta=Jn-Uu>0$, the condition $\delta J<u$ implies

  ```math
  \delta<\frac{u}{J},
  \qquad
  \left|\frac{n}{u}-\frac{U}{J}\right|
  =\frac{\delta}{uJ}<\frac1{J^2}.
  ```

  For fixed coprime $(U,J)$ and fixed $\delta$, every integer solution of
  $Jn-Uu=\delta$ is of the form

  ```math
  (n,u)=(n_0,u_0)+t(U,J)
  \qquad(t\in\mathbb Z).
  ```

---

## 5. Parent-Anchor Endpoint Arithmetic

Source: [`abc-layer2-results.md`](integer-admissibility/direct-exclusion/abc/layer2/results/abc-layer2-results.md).

Let $c=(c_0,\ldots,c_{m-1})\in\{0,1\}^m$ be a cyclic balanced skeleton with
$k=\sum_i c_i$ and $\alpha=k/m$. Put

```math
\rho_*=\frac{\log(4/3)}{\log(9/8)},
\qquad
\lambda_*=\rho_*-2,
\qquad
C_j=\sum_{a<j}c_a-\lambda_*j,
\qquad
D_*=k-\lambda_*m.
```

For a cut $i$ define the cyclic suffix count and clearance

```math
N_i(L)=\#1([i-L,i)_{\mathrm{cyc}}),
\qquad
\mu(i)=\min_{1\le L<m}(\lambda_*L-N_i(L)).
```

- **Endpoint-root existence and clearance dictionary (L2-R29).** — *Proved.*
  If $D_*<0$, the unique index $i_0$ minimizing
  $C_0,\ldots,C_{m-1}$ satisfies

  ```math
  C_{i_0+m}<C_{i_0+t}
  \qquad(0<t<m).
  ```

  For every cut $i$,

  ```math
  i\text{ is an endpoint root}
  \iff
  \mu(i)>0.
  ```

- **Finite critical-window maximin criterion (L2-R30).** — *Proved
  conditional.* Fix $1\le L_*<m$ and $p_*\in\mathbb Z$. If a cut $i_h$
  satisfies

  ```math
  N_i(L_*)\ge p_*\quad\text{for all }i,
  \qquad
  N_{i_h}(L_*)=p_*,
  ```

  and

  ```math
  N_{i_h}(L)\le p_*+\lambda_*(L-L_*)
  \quad(1\le L<m),
  ```

  then

  ```math
  \mu(i_h)=\max_i\mu(i)=\lambda_*L_*-p_*.
  ```

- **Dangerous-set saturation (L2-R32).** — *Proved conditional.* Assume
  $\gcd(k,m)=1$, $\alpha<\lambda_*$, and define

  ```math
  K\equiv-k^{-1}\pmod m,
  \quad1\le K<m,
  \qquad
  Q=\frac{kK+1}{m}.
  ```

  If

  ```math
  \frac{k}{m}<\lambda_*<\frac{Q}{K},
  ```

  and

  ```math
  \delta_*=\min_{1\le L<m}
  \left(\lambda_*L-\left\lfloor\alpha L\right\rfloor\right),
  ```

  then, for every $1\le L<m$,

  ```math
  0\le
  \lambda_*L-\lfloor\alpha L\rfloor-\delta_*<1,
  ```

  equivalently

  ```math
  \left\lfloor\lambda_*L-\delta_*\right\rfloor
  =\left\lfloor\alpha L\right\rfloor.
  ```

---

## 6. $\rho$ Local-Ladder Theorems

Source: [`rho-local-ladder-results-v3.md`](rho-local-ladder/rho-local-ladder-results-v3.md).

Encode a cyclic word by its zero-gap word
$\boldsymbol\gamma=(\gamma_0,\ldots,\gamma_{u-1})
\in\mathbb Z_{\ge0}^u$ with $\sum_i\gamma_i=z$. With cyclic indices define

```math
P_i(t)=\sum_{h=0}^{t-1}\gamma_{i+h},
\qquad
F_i(\boldsymbol\gamma)
=\sum_{t=0}^{u-1}2^{t+P_i(t)}3^{u-1-t},
```

```math
\rho_{\min}([\boldsymbol\gamma])=\min_iF_i(\boldsymbol\gamma),
\qquad
B_0=3^{u-1},
\qquad
\widetilde F_i=F_i-B_0,
```

and the centered walk

```math
S_0=0,
\qquad
S_{k+1}=S_k+\gamma_k-\frac zu.
```

- **Rooted numerator recurrence (RLL-R1).** — *Proved.* For every $i$,

  ```math
  F_i(\boldsymbol\gamma)=\rho_i(w),
  \qquad
  2^{\gamma_i+1}F_{i+1}(\boldsymbol\gamma)
  =3F_i(\boldsymbol\gamma)+D.
  ```

- **Mechanical global endpoint (RLL-R2).** — *Proved.* If $r\in\arg\max_iS_i$,
  then

  ```math
  P_r(t)\le\left\lfloor\frac{tz}{u}\right\rfloor
  \qquad(1\le t<u),
  ```

  and therefore

  ```math
  \rho_{\min}([\boldsymbol\gamma])\le M_{u,z}.
  ```

  Equality is attained by the lower-mechanical gap necklace.

- **Exact oriented-transfer criterion (RLL-R3).** — *Proved.* Suppose
  $\gamma_q>0$ and define $\boldsymbol\gamma'$ by

```math
\gamma'_q=\gamma_q-1,
\qquad
\gamma'_{q-1}=\gamma_{q-1}+1,
\qquad
\gamma'_i=\gamma_i\quad(i\notin\{q-1,q\}).
```

  Then

  ```math
  F_q(\boldsymbol\gamma')
  =B_0+\frac{F_q(\boldsymbol\gamma)-B_0}{2},
  \qquad
  F_i(\boldsymbol\gamma')>F_i(\boldsymbol\gamma)\quad(i\ne q),
  ```

  and hence

  ```math
  \rho_{\min}([\boldsymbol\gamma'])>\rho_{\min}([\boldsymbol\gamma])
  \iff
  \widetilde F_q>2\min_i\widetilde F_i.
  ```

- **Extremal-pair slack identity (RLL-R4).** — *Proved.* Choose

  ```math
  q\in\operatorname*{argmax}_{S_i=\min_jS_j}\widetilde F_i,
  \qquad
  r\in\operatorname*{argmin}_{S_i=\max_jS_j}\widetilde F_i.
  ```

  Put

  ```math
  \Delta_t=P_q(t)-P_r(t),
  \qquad
  W_t=2^t3^{u-1-t}2^{P_r(t)}.
  ```

  Then $\Delta_t\ge0$ and

  ```math
  \widetilde F_q-2\widetilde F_r
  =\sum_{t=1}^{u-1}W_t(2^{\Delta_t}-2).
  ```

- **Zero-free and coprime-row closure (RLL-R5).** — *Proved.* If
  $\Delta_t\ge1$ for every $1\le t<u$ and $\boldsymbol\gamma$ is
  nonbalanced, then

  ```math
  \widetilde F_q-2\widetilde F_r>0.
  ```

  The hypothesis $\Delta_t\ge1$ holds for every extremal pair in every row
  with $\gcd(u,z)=1$.

---

## 7. Imported Integer-Cycle Exclusions

Related symbolic tools, without new numerical exclusions:
[BPC-R1–R5 — block-prefix arithmetic and completion bounds](cycle-bounds/results/block-completion-results.md).
These locally derived, externally attributed interfaces cover affine prefix
identities, congruence/window compatibility, geometric floor and sorted
scales, conditional tail-completion cuts, and corrected telescopic endpoints.
Their exact hypotheses and review status are maintained in the source file.

Sources: [`hercher.md`](hercher/hercher.md),
[`knight-high-cycle-bridge.md`](hercher/knight-high-cycle-bridge.md).

- **Hercher local-minimum bound.** — *Imported proved.* Every nontrivial
  positive integer Collatz cycle has at least $92$ local minima.

- **Hercher odd-count bound.** — *Imported proved conditional on Bařina's
  verified-convergence limit $2^{71}$.* Every nontrivial positive integer Collatz
  cycle has more than $1.375\times10^{11}$ odd elements.

- **Knight no-high-cycle theorem.** — *Imported proved.* Apart from the
  trivial cycle, if
  $\gcd(n,u)=1$ and $D>0$, the rational cycle whose one-bits occur at

  ```math
  \left\lfloor\frac{ni}{u}\right\rfloor,
  \qquad0\le i<u,
  ```

  is not a positive integer cycle.

---

## 8. Torus Closure Identity

Source: [`torus-cycle-closure-equation.md`](torus-analytic/torus-cycle-closure-equation.md).

- **Torus Cycle Closure Equation.** — *Proved.* Let
  $(N_0,\ldots,N_{n-1})$ be a positive integer cycle with $u$ odd phases and
  $D=2^n-3^u$. Then

  ```math
  \prod_{j:N_j\ \mathrm{odd}}\frac{3N_j+1}{N_j}=2^n,
  ```

  equivalently

  ```math
  \sum_{j:N_j\ \mathrm{odd}}
  \log_2\left(1+\frac{1}{3N_j}\right)
  =\log_2\left(1+\frac{D}{3^u}\right).
  ```

---

## 9. Canonical Named Supporting Results

This section completes name-level coverage for distinct proved results that
serve primarily inside a larger theorem chain. The governing source file is
given for every table. Results already stated precisely above are not repeated.

### 9.1 AB minimax proof chain

Source: [`ab-minimax-results.md`](ab-minimax/ab-minimax-results.md).

| Canonical name | Proof status |
|---|---|
| AB-R1 — Minima Occur at $01$ Boundaries | Proved |
| AB-R2 / Lemma 1 — Zero Defects Ascend | Proved |
| AB-R3 / Lemma 2 — Long One-Runs Ascend After Zero Cleanup | Proved |
| AB-R4 / Corollary 3 — Reduction to $A/B$ Words | Proved |
| AB-R5 / Lemma 4 — Ceiling Root | Proved |
| AB-R6 / Lemma 5 — Mechanical Equality Case | Proved |
| AB-R7 / Proposition 6 — Sharp Inner $A/B$ Minimax | Proved |
| AB-R8 — AB Minimax Theorem | Proved; stated in §1.3 above |

### 9.2 Finite cycle-bound proof chain

Source: [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md), Part III.

| Canonical name | Proof status |
|---|---|
| CB-R1 / Lemma M — Monotonicity in $u$ | Proved; stated in §1.4 above |
| CB-R2 — Top-Row AB-Strip Placement | Proved |
| CB-R3 / Lemma 1 — Direct AB Envelope | Proved; stated in §1.4 above |
| CB-R4 / Lemma 2 — Finite Best-Approximation Reduction | Imported classical theorem with repository application proved |
| CB-R5 / Lemma 3 — Exact Continued-Fraction Certificate | Computer-assisted proved |
| CB-R6 / Lemma 4 — Certified Threshold Inequality | Computer-assisted proved |
| CB-R7 — Finite Row-Floor Bound | Computer-assisted proved; stated in §1.4 above |
| CB-R8 — Finite Cycle Exclusion | Proved conditional on the imported Barina verification |
| CB-R9 — Exact Endpoint of the Present Direct-Envelope Certificate | Computer-assisted proved by exact rational arithmetic |
| CB-R10 — Simons–de Weger Unconditional Cycle-Length Bound | Imported proved |
| CB-R11 — Hercher–Barina Combined Lower Bound | Imported proved theorem combined with imported exact computational verification |

### 9.3 Canonical constrained-$\rho$ foundations and certificates

Source: [`constrained-rho-families-results.md`](integer-admissibility/direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md).

| Canonical name | Exact statement or proof status |
|---|---|
| CRF-F1 — Lagarias Rational-Cycle Theorem | Imported proved; stated in §1.1 |
| CRF-F2 — Integer-Cycle Criterion and Rotation Invariance | Imported proved; stated in §1.1 |
| CRF-F3 — Cyclic Smith Normal Form | Proved; stated in §1.2 |
| CRF-F4 — Canonical AB-Floor Root | If $S_r=\max_iS_i$, then $P_r(t)\le\lfloor tz/u\rfloor$ for $0\le t\le u$; the canonical plateau root is $r_{\mathrm{AB}}\in\operatorname*{argmin}_{S_i=\max S}F_i$. |
| C1 — Exact Low-Order Canonical-Loss Census | Computer-assisted proved for $2\le n\le12$: all $608$ necklaces in $43$ positive-$D$ rows reconstruct exactly; the six residue hits are trivial-cycle repetitions and there is no nontrivial hit. |
| C2 — Low-Loss Primitive Template Census | Computer-assisted proved for $2\le n\le18$: all $26{,}911$ necklaces in $99$ positive-$D$ rows have no nontrivial hit; in each of the $26$ audited IA AB-strip rows with positive primitive loss, the minimum is a singleton $L=e_p$ with loss $\omega_p/2$. |

### 9.4 ABC Layer 0

Source: [`abc-layer0-results.md`](integer-admissibility/direct-exclusion/abc/layer0/results/abc-layer0-results.md).

| Canonical name | Exact statement | Proof status |
|---|---|---|
| L0.1 — Direct AB Envelope Input | If $D>0$ and $\varepsilon=n-u\lambda_3$, then $M(n,u)<z/\varepsilon$. | Proved |
| L0.2 — Barina Basin Closure | If $M(n,u)<2^{71}$, the row contains no nontrivial positive integer cycle. | Computer-assisted proved using imported verification |
| L0.3 — Layer 0 Exclusion Criterion | $\varepsilon>z/2^{71}$ implies $M(n,u)<2^{71}$ and hence row exclusion. | Proved conditional on L0.2 |

### 9.5 ABC Layer 1 results not separately stated above

Source: [`abc-layer1-results.md`](integer-admissibility/direct-exclusion/abc/layer1/results/abc-layer1-results.md).

| Canonical name | Exact statement | Proof status |
|---|---|---|
| R0 — Layer 0 Survivor-Window Entry | If $0<n-u\lambda_3\le2^{-71}(n-u)$, then $3/2<n/u<8/5$. | Proved |
| R8 — Epsilon Boundary Sign Identity | With $u_{\max}=\lfloor n/\lambda_3\rfloor$, $\Delta=u_{\max}-u$, and $\varepsilon(n,u)=n-u\lambda_3$, one has $\varepsilon(n,u_{\max}-\Delta)=\varepsilon(n,u_{\max})+\lambda_3\Delta$; hence $\mathcal S_\kappa=\kappa z-\varepsilon$ changes by $(\kappa-\lambda_3)\Delta$. | Proved |
| R9 — Arrival-Region Theorem for Determinant Rays | For parent $U_{\mathrm{par}}/V_{\mathrm{par}}$ and seed $(n_0,u_0)$ with $V_{\mathrm{par}}n_0-U_{\mathrm{par}}u_0=1$, $k_{\mathrm{cyl}}(\Delta)=\left\lceil((U_{\mathrm{par}}+8)\Delta+1-(8u_0-5n_0))/(8V_{\mathrm{par}}-5U_{\mathrm{par}})\right\rceil$ and $k_{\mathrm{CFsmall}}(\Delta)=\left\lceil U_{\mathrm{par}}\Delta+(V_{\mathrm{par}}+\Delta-u_0)/V_{\mathrm{par}}\right\rceil$. | Proved |
| R11 — Dominant Endpoint Slack | If the center-$t$ lower endpoint and cap upper endpoint dominate and $A_{p,t}>0$, active emission is equivalent to $\Phi^{\mathbb Z}_{p,t}=A_{p,t}\beta_p+B_{p,t}-\Pi_t\Pi_p h_A^{\mathrm{cmp}}(t)\ge0$. | Proved algebraic reduction |
| R12 — Parent-Anchor Factorization | For $p=U_{\mathrm{par}}+2$ and anchor $t=2$, $q_2(Y)=(2^{U_{\mathrm{par}}}q_p(Y)-C_*)/\Pi_*$ and $A_{p,2}=2^h\Pi_p(2^{U_{\mathrm{par}}}-\Pi_*)$. | Proved |

### 9.6 ABC Layer 2 algebra and endpoint chain

Source: [`abc-layer2-results.md`](integer-admissibility/direct-exclusion/abc/layer2/results/abc-layer2-results.md).

| Canonical name | Proof status |
|---|---|
| L2-R1 — Gate-Gap and Integer-Slack Equivalence | Proved |
| L2-R2 — Parent-Anchor Clearance Formula and Obstruction Ladder | Proved |
| L2-R3 — Profile Cyclic Affine Recurrence | Proved |
| L2-R4 — Positive-Defect Response Equation | Proved |
| L2-R4A — Arbitrary Same-Row Green Response | Proved for every aligned pair of same-row rooted words |
| L2-R6 — Exact Three-Term Clearance Decomposition | Proved |
| L2-R7 — Tropical Minimum Form of $\sigma_\Delta$ | Proved |
| L2-R8 — Unified Word-Perturbation Obstruction Functional | Proved |
| L2-R9 — Transport Cocycle Formula | Proved |
| L2-R10 — Repointing Identity | Proved |
| L2-R11 — Witness Version of the Repointed Inequality | Proved |
| L2-R12 — Moving Two-Arc Kernel | Proved |
| L2-R13 — Two-Arc Factorization and Good-Sign Regime | Proved conditional |
| L2-R14 — Reflected Interval Product Formula for $B_h$ | Proved |
| L2-R15 — Exponential Discrepancy Dictionary | Proved, with the exact centered-gate qualification in the source |
| L2-R17 — Switch-to-Profile Collapse | Proved |
| L2-R19 — Valley Band Lemma | Proved |
| L2-R20 — AB-Transition Corollary and Local Cylinder | Proved |
| L2-R22 — Run-Level Recurrence on the `A -> B` Skeleton | Proved |
| L2-R23 — Forward-Interval Comparison and Automatic Expansion | Proved |
| L2-R24/CG-1 — Contraction-Gap Identity | Proved |
| L2-R24/CG-2 — Transported Local-Margin Form | Proved |
| L2-R24/CG-3 — Complement Duality | Proved |
| L2-R24 — Full-Cycle Closure | Proved |
| L2-R24/CG-4 — Multiplier-Extremal Necessity | Proved implication |
| L2-R24/CG-5 — Backward-Product Source Dominance | Proved in the formal Layer 2 sequence |
| L2-R25 — Multiplier Walk, Critical Slope, and Centered-Walk Dictionary | Proved |
| L2-R29 — Endpoint-Root Existence and Suffix-Clearance Dictionary | Proved; stated in §5 |
| L2-R30 — Finite Critical-Window Maximin Criterion | Proved conditional; stated in §5 |
| L2-R31 — Active Lower-Approximant Pair | Proved finite-range arithmetic |
| L2-R32 — Dangerous-Set Saturation from the Modular Farey Neighbor | Proved in the Layer 2 result extraction; canonical merged-proof integration pending |
| L2-R33 — Singleton Barrier Orbit and Parent-Anchor Top-Cut Reduction | Proved in the Layer 2 result extraction; canonical merged-proof integration pending |

Superseded formulations L2-R5, L2-R16, and L2-R18 are not separate canonical
entries; their surviving identities are contained in later results in this
table.

### 9.7 Formal AB-mechanical proof-label crosswalk

Source: [`ab-obstruction-proof-full.md`](integer-admissibility/direct-exclusion/ab-mechanical-obstruction-proof/proofs/ab-obstruction-proof-full.md).

These formal labels restate results indexed in §§1, 4, 5, and 9.4–9.6; they
are listed to preserve proof-chain name coverage without duplicating their
statements.

| Formal labels | Canonical indexed content | Proof status |
|---|---|---|
| L0.1–L0.6 | Positive denominator, direct AB bound, basin discharge, off-critical exclusion, Layer 0 row exclusion, survivor strip | Proved; basin conclusions use imported verification |
| L1.1–L1.14 | Rotation coding, wall depth, determinant address, wall neighborhood, parent forcing, determinant rays, defect cost, arrival, CF-small classification, endpoint slack, parent-anchor factorization, survivor-window entry | Proved |
| L2-B1–L2-B2 | Gate/slack equivalence and parent-anchor obstruction ladder | Proved |
| L2-C1–L2-C7 | Green response, clearance decomposition, tropical response, repointing, transport cocycle, two-arc kernel, reflected-product dictionary | Proved |
| L2-D1–L2-D9 | Switch collapse, valley compression, run recurrence, contraction-gap stack, multiplier walk, Christoffel handoff, endpoint-root criterion, maximin criterion, active lower approximant | Proved or proved conditional as labeled in the source |
| L2-D11–L2-D12 | Dangerous-set saturation and rational-rotation singleton barrier | Proved conditional on Lemma N in the merged proof |
| L2-D14, L2-E1–L2-E3 | Reflected endpoint membership, source dominance, subcycle separation, transport orientation | Proved conditional implications |
| L2-F2, L2-F4–L2-F7, L2-F9, L2-F11–L2-F12 | Gap-2 rank, contact/noncontact, terminal rank, selected return rank, tail congruence, seam nonreverse, exact-contact clearance | Proved in their stated scopes |
| L2-F8, L2-F10 | Tail-index and parent-anchor phase reductions | Proved conditional on Lemma P |
| L2-G1–L2-G2 | Conditional Layer 2 theorem and conditional no-cycle corollary | Proved conditional on all named Layer 2 debts |

### 9.8 Frozen selector-phase theorem library

The following results remain valid in their stated scopes although their
program is frozen. The two canonical SP results files are now the forward
citation targets; historical labels remain aliases there.

| Canonical codes | Contents | Proof status | Source |
|---|---|---|---|
| SP-R1--SP-R5 | Triangular address, zero-tail itinerary, suffix singleton, affine suffix, global shadow and lift | Proved | [`selector-phase-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md) |
| SP-R6--SP-R9 | Stability-cell fence, pullback fence, witness damage, explicit linear-cap low-entry supply | Proved in their stated scopes | [`selector-phase-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md) |
| SP-R10--SP-R12 | Exact branch partition, same-branch cancellation, local shifted-margin/no-shield lemma with explicit internal transition tables | Proved as routing/local results; SP-R12 excludes singleton suffixes and gives no global D3/L5B lift | [`selector-phase-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-results.md) |
| SP-R13--SP-R23 | Selector alignment and floor-phase normal forms, Beatty/Christoffel/Hensel/ray/logarithm reductions, LD/$M$ sufficient exclusion | Proved in their displayed domains; SP-R20 is an intrinsic shifted-deficit congruence lemma, and SP-R22 requires $m\ge3$ and subgroup membership | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-R24--SP-R27 | Signed-window, terminal decomposition, exact carry transition, boundary-pair localization and suffix forcing | Proved under the recorded terminal hypotheses; signed-window use requires $L-1<2^{m-1}$ | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-R28--SP-R29 | Symbolic descent and terminal-boundary exclusion | Computer-assisted proved only for the certified observed-factor language on the 19 certified positive-$D$ canonical convergent rows with $4\le n\le10000$ | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-R30--SP-R31 | Transport collapse, primary-floor D1, harmless ties | Proved for the exact $h_p=0$ primary phase; finite floor gate external | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-R32--SP-R34 | Cap contact-height identity, singleton-range branch, P-side interval equivalence | Proved in their stated one-window/transport scopes | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-R35--SP-R37 | Two-contact cancellation, negative-reset exit, positive-reset shield | Identity/local or conditional as stated; routing the latter two to global exclusion remains open | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |
| SP-N1 | Corrected floor-phase valuation: $X$ is odd and the historical $v_2(X)=1$ claim is false | Falsified historical claim; corrected result proved | [`selector-phase-arithmetic-results.md`](integer-admissibility/direct-exclusion/selector-phase/results/selector-phase-arithmetic-results.md) |

The earlier table overstated D3.5 and the reduced-gap criterion as proved.
Their source still contains explicit proof obligations, so the canonical audit
withholds SP codes pending reconciliation. The same source boundary keeps the
general D1 and global L5B theorem lifts open outside SP-R31 and SP-R12.

### 9.9 Complete RLL v3 proved-result coverage

Source: [`rho-local-ladder-results-v3.md`](rho-local-ladder/rho-local-ladder-results-v3.md).
RLL-R1–RLL-R5 are stated precisely in §6.

| Canonical name | Proof status |
|---|---|
| RLL-R6 — Primitive-Root Descent | Proved structural reduction |
| RLL-R7 — Exact Zero-Return Block Ledger | Proved identity |
| RLL-R8 — Shifted Returns and Barycentric Transport | Proved |
| RLL-R9 — Barrier Coordinates and Support-Level Sufficient Criterion | Proved sufficient criterion |
| RLL-R10 — Corridor-Defect and Binary-Endpoint Forms | Proved coordinate identities |
| RLL-R11 — Terminal-Full Cohomology and Plateau Filter | Proved reduction |
| RLL-R12 — Return-Equality Matrix | Proved linear reduction |
| RLL-R13 — Orbitwise Defect Conservation, Residue Coverage, and Rank | Proved in the terminal-full all-active subfamily |
| RLL-R14 — Zero-Transversal Stabilizer Descent | Proved |
| RLL-R15 — Long-Orbit Baseline Coordinates | Proved conditional reduction in the stated normal form |
| RLL-R16 — Ordinary Translation Is a Skew/Carry Action | Proved coordinate action |
| RLL-R17 — Constant-Baseline Two-Level Columns | Proved in the terminal-full constant-baseline normal form |
| RLL-R18 — Signed Events: Odd Closure and Even Antipodal Reduction | Proved reduction; odd $N>2$ closed by descent |
| RLL-R19 — Terminal-Full $N=2$ Pair-Mass Rigidity | Proved under simultaneous-return hypotheses |
| RLL-R20 — Exact Weighted-Phase Closure for $N=2$ | Proved closed subcase |
| RLL-R21 — Known $N=4$ Exceptional Family Closes | Proved for the named family and its repetitions |
| RLL-R22 — General Affine Conjugation | Proved identity |
| RLL-R23 — Column-Floor Baseline | Proved |
| RLL-R24 — Constant $\tau$-Block Slope | Proved |
| RLL-R25 — Constant-Slope Cyclic Green Formula | Proved |
| RLL-R26 — Exact Scalar Repayment Invariant | Proved identity |
| RLL-R27 — Height Is Centered Block-Mass Deviation | Proved identity |
| RLL-R28 — Forcing-Ratio Reformulation | Proved equivalence under $\Gamma_j>0$ |
| RLL-R29 — Block-Translation Comparison Calculus | Proved algebraic identities |
| RLL-R30 — Even-Order Center/Displacement Reduction | Proved affine reduction |
| RLL-R31 — Exact Terminal-Full Height Repayment | Proved in terminal-full geometry |
| RLL-R32 — Common Baseline-Tail Kernel | Proved |
| RLL-R33 — Orbit Density and Exact $\Gamma$ Criterion | Proved equivalence |

Named subresults used by the canonical RLL v3 entries are retained from the
current terminal-full ledger.

Source: [`rho-local-ladder-terminal-full-work.md`](rho-local-ladder/rho-local-ladder-terminal-full-work.md).

| Canonical name | Proof status |
|---|---|
| Lemma 1 — Exact Two-Level Orbit Form | Proved |
| Lemma 2 — Exact Column-Mass Identity | Proved |
| Corollary 3 — Columnwise Floor-Length Equation | Proved |
| Corollary 4 — Classification on $t=N-1$ | Proved |
| Exact Orbit-Displacement Formula | Proved |
| Zero-Return Spacing Divisibility | Proved with the orientation convention in the source |
| Odd-Order Signed-Event Closure | Proved up to the global sign convention in the source |
| Even-Order Binary Antipodal-Step Reduction | Proved reduction |

### 9.10 $\rho$-cascade exact results

| Canonical name | Exact statement | Source |
|---|---|---|
| Rooted Fixed-Row Extrema Theorem | For leading-one words in row $(n,u)$, $\rho_{\min}=3^u-2^u$ at $1^u0^{n-u}$ and $\rho_{\max}=3^{u-1}+2^{n-u+1}(3^{u-1}-2^{u-1})$ at $10^{n-u}1^{u-1}$. | [`rho-local-ladder-proof-work.md`](rho-local-ladder/rho-local-ladder-proof-work.md) |
| Adjacent-Swap Rooted Monotonicity | Replacing `01` by `10` at positions $i,i+1$ changes rooted $\rho$ by $-2^i3^r$, where $r$ is the number of ones strictly to the right. | [`rho-local-ladder-proof-work.md`](rho-local-ladder/rho-local-ladder-proof-work.md) |
| AP Singleton Theorem | For one-positions $\{a,a+2,\ldots,a+2(u-1)\}$, $\rho_{\mathrm{AP}}(a)=2^a(4^u-3^u)$; when $n=2u$ this equals $2^aD$. | [`rho-cf-spectrum-probe-survey.md`](rho-cascade/rho-cf-spectrum-probe-survey.md) |
| Exact Shifted-$\rho$ Affine Recursion | For $F=(2^{n+3}-\rho)/3^u$, appending the dyadic address bit $0$ or $1$ applies $F\mapsto2F+1/3$ or $F\mapsto(2F-1)/3$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| $G_k$ Martingale Theorem | With $G_k=F_k/(4/3)^k$ under fair dyadic branching, $\mathbb E[G_{k+1}\mid G_k]=G_k$ and $\mathbb E[G_k]=5$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| Exact Centered-Moment Recurrence | For $Y_k=G_k-5$, $m_r(k)=\mathbb E[Y_k^r]$, and $d_k=5/2+1/(3(4/3)^{k+1})$, $m_r(k+1)=\frac12\sum_{j=0}^r{r\choose j}\bigl((3/2)^jd_k^{r-j}+(1/2)^j(-d_k)^{r-j}\bigr)m_j(k)$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| Variance Recurrence | $V_{k+1}=\frac54V_k+d_k^2$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| Walsh Block Recurrences | $W_{k+1}^{\mathrm{low}}=\frac83W_k$ and $W_{k+1}^{\mathrm{high}}=\frac43W_k+\frac23\,2^ke_0$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| Walsh Scale-Energy Closed Forms | $W_k^{\mathrm{low}}[0]=5(8/3)^k$ and $W_k^{\mathrm{high}}[0]=\frac{20}{3}(8/3)^{k-1}+2^k/3$ for $k\ge1$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |
| Fixed-Row Moment Dynamic Program | With $S_{k,r}^{(p)}=\sum_{a\in\{0,1\}^k,\,\sum a_i=r}F(a)^p$, the zero branch adds $\sum_{j=0}^p{p\choose j}2^j(1/3)^{p-j}S_{k,r}^{(j)}$ to $S_{k+1,r}^{(p)}$, and the one branch adds $\sum_{j=0}^p{p\choose j}(2/3)^j(-1/3)^{p-j}S_{k,r}^{(j)}$ to $S_{k+1,r+1}^{(p)}$. | [`rho-fixed-row-cascade-analysis.md`](rho-cascade/rho-fixed-row-cascade-analysis.md) |
| Fixed-Row Pullback to Rooted $\rho$ | At fixed $(n,u)$, $\rho=2^{n+3}-3^uF$, so all rooted orders and moments are affine pullbacks of those of $F$. | [`rho-dyadic-affine-cascade.md`](rho-cascade/rho-dyadic-affine-cascade.md) |

### 9.11 AB Hamming-2 theorem library

Source: [`ab-h2-large-row-deficit-proof.md`](ab-minimax/ab-h2-large-row-deficit-proof.md).

| Canonical name | Proof status |
|---|---|
| Active Factorization Lemma | Proved |
| Zero-Slack Template Monotonicity | Proved |
| Edge-Tail Bound | Proved |
| Positive-Slack Template Separation | Proved under the stated strip inequalities |

The template-cover normal form is not included because its current support is
empirical rather than a proof.

### 9.12 Additional imported and exact results

| Canonical name | Proof status | Source |
|---|---|---|
| Barina Verified Basin below $2^{71}$ | Imported exact computational verification | [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md), Part III |
| Hercher Theorem 27 — $\delta<(K+L)/K<\delta+1/(4\log(2)X_0)$ | Imported proved | [`hercher.md`](hercher/hercher.md) |
| Hercher Corollary 29 — If $X_0\ge1536\cdot2^{60}=3\cdot2^{69}$, then every nontrivial cycle contains more than $1.375\cdot10^{11}$ odd members | Imported proved | [`hercher.md`](hercher/hercher.md) |
| Steiner No-Circuit Theorem | Imported proved | [`knight-high-cycle-bridge.md`](hercher/knight-high-cycle-bridge.md) |
| Upper-Christoffel High-Cycle Identification | Imported proved | [`knight-high-cycle-bridge.md`](hercher/knight-high-cycle-bridge.md) |
| AB Boundary Characterization, $r=0$ for $A/B$ words | Proved | [`hercher2.md`](hercher/hercher2.md) |
| Exponential Squeeze from Torus Closure | Proved | [`torus-cycle-closure-equation.md`](torus-analytic/torus-cycle-closure-equation.md) |

### 9.13 Classical cycle and cyclic-lattice supporting chains

Source: [`cycle-bounds-results.md`](cycle-bounds/cycle-bounds-results.md),
Parts I–II.

| Canonical label and name | Proof status |
|---|---|
| CC-R1 — Exact Affine Composition | Proved |
| CC-R2 — Adjacent-Root Recurrence | Proved |
| CC-R3 — Unique Rational Cycle for Every Parity Vector | Imported proved; repository derivation included; stated in §1.1 |
| CC-R4 — Reduced Denominator | Imported proved; elementary derivation included |
| CC-R5 — One-Root Integer-Cycle Criterion | Proved from the imported framework; stated in §1.1 |
| CC-R6 — Sign and Positive-Denominator Condition | Proved |
| CC-R7 — Repetition Does Not Create a New Primitive Cycle | Proved |
| CC-R8 — Cyclic Linear-System Formulation | Proved |
| CC-R9 — Irreducible Rational-Cycle Count | Imported proved |
| CC-R10 — Effective Denominator Lower Bound | Imported proved |
| CC-R11 — Explicit Two-Log Denominator Lower Bound | Imported proved |
| ML-R1 — Cyclic Determinant | Proved |
| ML-R2 — Forced-Chain Cofactor Form | Proved |
| ML-R3 — Unit Penultimate Determinant Divisor | Proved |
| ML-R4 — Cyclic Smith Normal Form | Proved; stated in §1.2 |
| ML-R5 — Complete Lattice-Membership Obstruction | Proved |
| ML-R6 — Adjugate Cokernel Character | Proved |
| ML-R7 — Generalized Affine Divisor Criterion | Proved; stated in §1.2 |
| ML-R8 — Generalized Primitive-Cycle Classification | Proved as an exact criterion; stated in §1.2 |

---

## 10. Unbounded-Trajectory Open-Shadow Results

Source:
[`unbounded-trajectories-results.md`](unbounded-trajectories/unbounded-trajectories-results.md).

Canonical codes are `UT-R1`--`UT-R31`. The former `U-R1`--`U-R5` codes remain
legacy aliases.

- **UT-R1 — Prefix Affine Identity (legacy U-R1).** — *Proved.*  If a length-$n$ rooted word
  $w$ contains $u$ one-bits, then

  ```math
  T_w(x_0)=\frac{3^ux_0+\rho(w)}{2^n}.
  ```

- **UT-R2 — Positive-Denominator No-Drop Ceiling (legacy U-R2).** — *Proved.*  If
  $D=2^n-3^u>0$, then

  ```math
  T_w(x_0)\ge x_0
  \quad\Longleftrightarrow\quad
  x_0\le\frac{\rho(w)}{D}.
  ```

- **UT-R3 — Effective No-Drop Ceiling (legacy U-R3).** — *Proved; superseded
  theorem-facing by UT-R7--UT-R8.* For a nonempty selected
  prefix set $\mathcal S(w)$ on which
  $D_t=2^t-3^{u_t}>0$, put

  ```math
  F_{\mathrm{eff}}(w)
  =
  \min_{t\in\mathcal S(w)}
  \frac{\rho(w[:t])}{D_t}.
  ```

  If every selected prefix stays at or above the window start $x_0$, then
  $x_0\le F_{\mathrm{eff}}(w)$.

- **UT-R4 — Active-Limiter Accounting Identity (legacy U-R4).** — *Proved.*  Let
  $F_{\mathrm{AB}}=F_{\mathrm{eff}}(a_*)$, let
  $\mathcal L_{\mathrm{AB}}$ be the active limiter set of the same-row AB
  comparison word $a_*$, and assume
  $\mathcal L_{\mathrm{AB}}\subseteq\mathcal S(w)$.  With

  ```math
  Q_{\mathrm{act}}(w)
  =
  \min_{t\in\mathcal L_{\mathrm{AB}}}P_t(w),
  ```

  ```math
  \mathcal D_{\mathrm{act}}
  =F_{\mathrm{AB}}-Q_{\mathrm{act}},
  \qquad
  \mathcal M_{\mathrm{lim}}
  =Q_{\mathrm{act}}-F_{\mathrm{eff}}(w),
  ```

  one has

  ```math
  F_{\mathrm{AB}}-F_{\mathrm{eff}}(w)
  =
  \mathcal D_{\mathrm{act}}+\mathcal M_{\mathrm{lim}},
  \qquad
  \mathcal M_{\mathrm{lim}}\ge0.
  ```

  The term $\mathcal D_{\mathrm{act}}$ is nonnegative only under the additional
  hypothesis $Q_{\mathrm{act}}\le F_{\mathrm{AB}}$.

- **UT-R5 — Prefix Cylinder Pinning (legacy U-R5).** — *Imported proved.*  Every length-$n$
  parity prefix determines a unique integer-start residue

  ```math
  x_0\equiv R(w)\pmod{2^n},
  ```

  and compatible nested prefixes therefore define nested dyadic residue
  classes.

- **UT-R6 — Least-Unbounded Suffix-Minimum Ladder.** — *Proved.* If any
  positive trajectory is unbounded, the least unbounded start has a canonical
  strictly rising sequence of odd suffix minima $m_j\to\infty$. Interior
  excursion states exceed the next minimum, and the positive increments are
  even.

- **UT-R7 — Defect-Sensitive Open Floor Lift.** — *Proved.* On a ladder
  excursion from $m$ to $m+d$,

  ```math
  \rho_t=(2^t-3^{u_t})m+2^tH_t,
  \qquad
  H_t\ge d+1+w_t\quad(1\le t<n).
  ```

  Every positive-denominator prefix therefore has the defect-subtracted
  ceiling
  $m\le(\rho_t-2^td)/D_t<\rho_t/D_t$; negative denominators reverse the
  corresponding inequality.

- **UT-R8 — Rational Shadow-Cycle Domination.** — *Proved, using imported
  AB/CB/CC estimates for the final uniform bound.* For every rising no-drop
  segment with $D>0$, its rational cyclic shadow obeys

  ```math
  X_t-x_t
  =
  \frac{3^{u_t}}{2^t}\frac{2^n(x_n-x_0)}D>0.
  ```

  Hence $x_0<m(w)\le M(n,u)$ and, for $n\ge4$,
  $x_0<0.211n^{14.3}$. The CRF bridge-loss and weighted-support walls transfer
  as inequalities without any divisibility assumption.

- **UT-R9 — First-Crossing Resonance, Factor Injectivity, And Suffix
  Pinning.** — *Proved.* A first positive-$D$ prefix from a suffix minimum is
  an ending-zero top-row crossing with
  $n=\lceil u\log_2 3\rceil$ and

  ```math
  \frac{n-u\log_2 3}{u}
  <\log_2\left(1+\frac1{3x}\right).
  ```

  Its resolved length-$B$ factors are pairwise distinct below the exact
  all-phase height cap. This excludes the mechanical word whenever
  $n>2B_n$, in particular for every $n\ge1400$, and for $n\ge505$ pins the
  quarter-cut entrance exactly to $x_B=r_2(w[B:n])$.

- **UT-R10 — Open $\Psi_+$ Drift Corridor.** — *Proved using Siefken,
  Proposition 31.* The suffix-minimum ladder aligns exactly with finite
  positive Syracuse descent segments. If a $k$-block no-drop segment has
  positive bare deficit $\Delta$, total binary length $N$, and least sampled
  state $r_{\min}$, then

  ```math
  N^{-13.3}\le\Delta\ln2<\frac{k}{r_{\min}},
  \qquad
  r_{\min}<kN^{13.3}.
  ```

- **UT-R11 — Complete Positive-Denominator One-Block Descent.** —
  *Computer-assisted proved after an absolute two-log reduction to
  $p\le127$ and an exact run through $p=199$.* The
  only nondecreasing one-block transition with
  $2^{p+h}-3^p>0$ is the fixed point $(p,h,M,r)=(1,1,1,1)$. Thus every such
  block from $r>1$ strictly descends; every nondecreasing nontrivial block is
  bare expanding.

- **UT-R12 — Open-Chain Smith Form, Endpoint Charge, And Two-Sided CRT.** —
  *Proved.* The rectangular descent path matrix has Smith form all ones, so
  the cyclic $D$-torsion is created only by closure. For an open physical
  word,

  ```math
  \rho(w)=Dx_0+2^n(x_n-x_0),
  \qquad
  D\mid\rho(w)\iff D\mid(x_n-x_0).
  ```

  A centered two-sided descent word pins its state modulo
  $2^{N_+}3^{P_-}$ and therefore exactly whenever the state lies below that
  modulus.

- **UT-R13 — Open Loss Balance, Physical Rung, And Row Budget.** — *Proved
  using the closure-free positive SDP/SDN lifts.* A rising first crossing from
  a suffix minimum is the unique rational-shadow minimum and satisfies

  ```math
  \frac D{2^n}m+e+
  \frac{W_{\mathrm{row}}(I(L))}{6\cdot2^n}<\frac u3.
  ```

  Hence $e<u/3$, and its physical profile lies on an exact endpoint-charged
  $24D$ rung.

- **UT-R14 — Fixed-Charge Loss Ladder And No-Wrap Trichotomy.** — *Proved;
  the ladder is all-row, while the no-wrap trichotomy is coprime.* Every fixed
  endpoint-charge fiber has at most one rooted profile per $24D$ rung. A
  coprime crossing profile is wrap, one-bottom no-wrap, or a level-$0/1$
  exceptional multi-bottom profile with an explicit linear row-length gate.

- **UT-R15 — Inhomogeneous Knight Equation, Filter Translation, And Ballot
  Barrier.** — *Proved on coprime first-crossing rows.* The flat-core target is
  $6e(1-\gamma^{-1})$ rather than zero. A neutral filter of mass $24dD$
  translates $(m,m+e)$ to $(m+4d,m+4d+e)$; an exact bridge-height barrier
  decides whether the child remains a first crossing.

- **UT-R16 — Exact Quarter-Cut No-Lift Contact.** — *Proved.* For $n\ge505$,
  the first-crossing word factors at $B=\lceil n/4\rceil$ with exact cylinder
  contacts $(m,x_B)$ and $(x_B,m+e)$ and with both composition lifts zero.

- **UT-R17 — Suffix-Minimum Four-Adic Sieve.** — *Proved.* Every suffix
  minimum greater than one begins with a bare-expanding $\Psi_+$ block,
  is $3$ modulo $4$, and has

  ```math
  M\equiv3^{-p}(1+2^h)\pmod{2^{h+1}}.
  ```

- **UT-R18 — Endpoint-Charge Torsion Order.** — *Proved.* One has
  $\gcd(D,\rho(w))=\gcd(D,e)$, so the endpoint-charge class has additive
  order $D/\gcd(D,e)>3D/u$.

- **UT-R19 — Charged Ground Residue, Phase Pin, And Atom Threshold.** —
  *Proved on coprime first-crossing rows.* The charged ground satisfies

  ```math
  \gcd(G_e,D)=\gcd(M_{u,z}-2^ne,D),
  \qquad
  \gcd(\gcd(G_e,D),e)=1,
  ```

  Every decoded rung preserves this gcd type and has exact first dyadic and
  last ternary phase pins. Higher-rung comparability is equivalent to the
  exact charged-atom threshold $S_+(A)\le D$; when $G_e=D$, the empty bridge
  is a virtual level $-1$ for every decoded nonzero rung.

- **UT-R20 — Charged Comparable-Rung Carry Corridor And Carry Lock.** —
  *Proved on coprime first-crossing rows.* A charged skip $d$ has exact first
  dyadic and last ternary contacts; adjacent comparability requires
  $\varepsilon\ge\log_2(28/27)$. The parent's first dyadic order gives an
  exact carry-lock certificate.

- **UT-R21 — Charged Support Wall And One-Bottom Sparse Reduction.** —
  *Proved on coprime first-crossing rows.* A decoded charged ground has fewer
  than $48$ supported phases. One bottom gap forces a singleton or adjacent
  two-cell bridge, giving the closure-free sparse replacement for the
  cycle-only SDP support-floor exclusion. UT-R23 subsequently excludes this
  entire one-bottom no-wrap class.

- **UT-R22 — Support--Factor Rigidity, Bottom Growth, And No-Wrap Horizon.** —
  *Proved; support, endpoint slack, and charged-level bounds are all-row,
  while the displayed bottom/no-wrap consequences are coprime.* If
  $s=\sigma(L)$ and

  ```math
  B_s(n)=\left\lceil s+2+14.3\log_2n\right\rceil,
  ```

  then every rising first crossing satisfies
  $n\le(2s+2)B_s(n)$. Thus support exceeds
  $\sqrt{n/2}-O(\log n)$, the endpoint slack has an additive support term,
  and the charged level has an explicit support-driven lower bound. On
  nonzero coprime crossings the bottom count inherits a square-root floor;
  every coprime crossing with $n\ge65{,}536$ is nonzero, wrap, and on
  level at least two.

- **UT-R23 — Complete Coprime One-Bottom First-Crossing Exclusion.** —
  *Computer-assisted proved.* An analytic factor-complexity tail excludes the
  singleton and adjacent one-bottom shapes for $n\ge505$. The exact sparse
  certificate through $u=500$ covers the entire finite remainder
  $u\le335$, including all later representatives of each parity cylinder.
  Hence the coprime one-bottom no-wrap branch is empty.

- **UT-R24 — Charged Sheet-Seam Budget And Prefix-Carry Pin.** — *Proved on
  positive noncoprime rows.* Charged seam weight is at most $24(j+1)D$ on
  rung $j$; the physical seam count is smaller than $4(u-3e)$, and a ground
  seam forces $\varepsilon>\log_2(25/24)$. Neutral filters supported only on
  the distinguished bottom seam antichain are impossible. Every positive
  seam has exact dyadic carry
  $sn_0-h_s$, while a zero seam gains an extra carry and cannot return to the
  physical start. The SDN-R7c cofactor floor does not transfer.

- **UT-R25 — Charged Nonterminal Consecutive-Core Resultant Gate.** —
  *Proved on the coprime nonterminal consecutive-core domain.* The explicit
  nonzero endpoint-charge polynomials $A$ and $F$ have a nonzero integer
  resultant divisible by $D$, with the stated coefficient-sensitive
  Hadamard bound. The bound is an arithmetic gate, not yet an exclusion.

- **UT-R26 — All-Row Bottom Reduction And Wrap Horizon.** —
  *Computer-assisted proved on every rising first-crossing row.* The temporal
  bottom formula and $\sigma(L)\le2b$ hold for ordinary and full-sheet ideals.
  The analytic tail plus the exact UT-R23 certificate exclude one bottom on
  every gcd branch. Typed no-wrap forces $j\in\{0,1\}$, and
  $n\ge65{,}536$ forces every survivor to be nonzero, wrap, and on $j\ge2$.

- **UT-R27 — Bottom--Factor Rigidity And Improved Bottom Floor.** — *Proved
  on every nonzero rising first-crossing row.* If
  $B_b=\lceil b+2+14.3\log_2n\rceil$, then
  $n\le(4b+2)B_b$, so
  $b>\tfrac12\sqrt n-O(\log n)$. Positive bottom weights also give an
  all-row endpoint-slack floor; every no-wrap profile satisfies
  $\varepsilon>\log_2(49/48)$ and $u>3m/49+3e$.

- **UT-R28 — Charged-Level Growth And Wrap Budget.** — *Proved on every
  nonzero rising first-crossing row.* Every charged level satisfies
  $n<65{,}536(j+1)^2$, hence $j+1>\sqrt n/256$. On wrap profiles the support,
  bottom count, and least bottom weight give simultaneous mass floors and
  explicit endpoint-slack and mechanical-trough deficits.

- **UT-R29 — All-Row Fixed-Charge Carry Corridor And Two-Sided Lock.** —
  *Proved on every positive fixed-charge row.* Endpoint phase pins,
  comparable-rung dyadic and ternary valuations, skip barriers, logarithmic
  contact windows, and the two-sided parent carry lock hold uniformly across
  gcd branches. The same valuations give the exact all-row charged-atom
  criterion.

- **UT-R30 — Charged Two-Bottom Finite Horizon And Cofactor Gate.** —
  *Proved.* For a nonzero physical rising first crossing, two bottoms force
  one of ten connected patterns or two disconnected height-one components,
  give $\sigma(L)\le4$ and $H_L\le2$, and imply $n<2048$. On a noncoprime
  row the physical charge obeys
  $4S_c\equiv-2^ne\pmod {D_{\mathrm{cof}}}$ and
  $D_{\mathrm{cof}}\nmid S_c$, yielding exact connected/disconnected gates
  while explaining why the principal full-zero SDN-R7h--SDN-R7i conclusions
  do not transfer.

- **UT-R31 — Cross-Scale Suffix-Minimum Rescue Funnel.** — *Proved.* If the
  first-positive-denominator branch occurs at every suffix minimum $m_j$,
  extend each first crossing to the end of its containing Syracuse block. The
  resulting positive $k_j$-block bare deficit satisfies

  ```math
  N_j^{-13.3}\le\Delta_j\ln2<\frac{k_j}{m_j},
  \qquad
  m_j<k_jN_j^{13.3},
  \qquad
  \frac{\Delta_j}{k_j}\to0.
  ```

  The result does not bound the block complexity or couple successive
  crossings.

The durable empirical findings are indexed as UT-E1--UT-E2 in
[`unbounded-trajectories-emp-results.md`](unbounded-trajectories/unbounded-trajectories-emp-results.md):
the two-panel exact first-descent census and the exact sparse charged census
through $u=500$. Historical July computations are retained there as
`UT-C1`--`UT-C5`, with `U-C1`--`U-C5` as legacy aliases.


## Common-carrier geometry, integer heights and finite-seam limits

The common domain is $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$,
with maximum-walk-rooted legal bridges. The unchanged partial model and its
soundness inclusion are defined in
[CR02-R0](integer-admissibility/descent-completion/relative-response/results/RR-common-carrier-model.md).
Its deliberate omissions are part of every model-specific statement below.

- **GC-R10 — Exact least-rise interpolation and two-sided envelopes. Proved.**
  Consecutive anchored heights require exactly their total positive variation,
  subject to mechanical upward capacities. A prescribed intermediate height
  adds its distance outside the interval between its neighboring anchor heights.
  The resulting one-point range is exact under rise at most $R$ before histogram
  restrictions; joint points use joint variation, not independent charges.
  [Source](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-rise-results.md).
- **GC-R11 — All-rise selection and monotone hidden corridors. Proved.**
  Recording every rising edge with a two-bit 11 observation uses $|O|=R$ and
  $|A|\le\min(u,2R+3)$, exhausts the exact rise budget, and forces unobserved
  edges to be nonincreasing. It covers all positive-rise legal/zero profiles in
  all terminal-gap strata at that cost; it is not a rejected cover. $R=0$ is
  the separate mechanical case.
  [Source](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-rise-results.md).
- **DX-R24 — Phase-aligned predecessor and successor height constraints. Proved.**
  At anchored odd unit state $x_s$ and height $h_s$, predecessor height $h$ needs
  $k=1+a_{s-1}+h-h_s\ge1$ and $[2^kx_s]_9\in\{4,7\}$. Successor height is
  $h_t+1+a_t-\nu_2(3x_t+1)$. The same source, residual histogram and joint
  variation budget yield necessary cuts. Full propagation is reconstructive.
  [Source](integer-admissibility/direct-exclusion/preimage-cover/results/DX-phase-height-results.md).
- **DX-R25 — Terminal height floors and last-peak localization. Proved.**
  At $g=1$ and $n/u<5/3$, root residues $19,31,55,67,91,103$ modulo108
  require last-two-height maxima at least $3,2,1,4,0,1$. Under GC-R11 these
  also bound the last recorded peak. Other heights/root classes and terminal
  strata are not uniformly rejected.
  [Source](integer-admissibility/direct-exclusion/preimage-cover/results/DX-phase-height-results.md).
- **RR-R40 — Sparse full common witnesses and exact repayment saturation. Proved.**
  For $u\ge9$, $\log_2 3<n/u<8/5$ and $4096D\le3^u$, an explicit
  nonreconstructing height-one record with $(\ell,K,M)=(2,3,2)$ has one
  legal-source-hull/integer-anchor/actual-segment witness and exact
  $\operatorname{Demand}=\operatorname{Budget}$ in frozen R0.
  [Source](integer-admissibility/descent-completion/relative-response/results/RR-common-carrier-results.md).
- **RR-R41 — Parameterized strictness of discrete predecessor cuts. Proved.**
  A height-two family at $u\ge192$, $19/12<n/u<8/5$, $15000D\le3^u$
  and paired height-one families at $u\ge9$, $\log_2 3<n/u<8/5$,
  $8192D\le3^u$ are R0-feasible but rejected by the specified one/two-edge
  cut at the identical record/root. Same-record legal populations are
  exponential; no zero existence or whole-row rejection follows.
  [Source](integer-admissibility/descent-completion/relative-response/results/RR-common-carrier-results.md).
- **RR-R42 — Fixed finite seam-window survival. Proved.**
  For each fixed seam span $b\ge1$ and physical horizon $\ell\ge1$,
  sufficiently far upper approximants to $\log_2 3$ admit a common R0 witness
  with $\operatorname{Demand}=\operatorname{Budget}$, also surviving the named
  one-generation predecessor/successor source cuts. This is not survival of
  arbitrary interior/adaptive observations, growing propagation or the
  all-rise covering policy.
  [Source](integer-admissibility/descent-completion/relative-response/results/RR-common-carrier-results.md).


## Saturated common-source geometry, moments and controls

All entries retain their exact domains and proof boundaries. [CR03-R0](integer-admissibility/descent-completion/relative-response/results/RR-saturated-carrier-model.md) defines the unchanged partial comparator; its omitted global tests are material. The [REX1 final verification](integer-admissibility/coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) records independent proof review and bounded evidence.

- **GC-R12 — Proved.** Narrow hidden corridors force one jointly conditioned legal support; adjacent-level groups have exact bounded-sum factorization and projections. Rigidity is witness-dependent and gives realization, not exclusion. [Source](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-corridor-results.md).
- **GC-R13 — Proved.** One supported allocation retains every source mean and the exact histogram. Its height-cost dual is exact for the marginal lift; on three distinct levels, fixed first moment plus the two-sided second-moment interval is necessary and sufficient for that fractional lift, not a legal orbit. [Source](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-supported-moment-results.md).
- **DX-R26 — Proved.** Discrete arithmetic boundary choices followed by interval-capacity inequalities exactly characterize conditioned geometric nonemptiness; residual parity/subset screens count each position once. Source-mean membership and full-root coverage remain separate. [Source](integer-admissibility/direct-exclusion/preimage-cover/results/DX-corridor-allocation-results.md).
- **RR-R43 — Proved.** Same-rise height-one R=2 full common witnesses, a matched next-backward-step empty fiber, and survival of a specified local-band augmentation uniformly for radius at most floor(log2(u)/100) on sufficiently far upper approximants. Not growing-rise or arbitrary-policy survival. [Source](integer-admissibility/descent-completion/relative-response/results/RR-saturated-survivor-results.md).
- **RR-R44 — Proved.** Complementary fixed-R height-two and height-three families are old-model feasible at selected identical record/root pairs and rejected for ALL sources by a shared supported-mean/histogram law. The first uses an upper moment; the second has a singleton fractional fiber and positive lower-moment excess. No new whole-row exclusion. [Source](integer-admissibility/descent-completion/relative-response/results/RR-source-moment-results.md).
- **RR-R45 — Proved.** A four-source two-wide-corridor rectangle admits common integer root and interior state and survives the entire original-generation supported marginal lift. The corridors are macroscopic and the full geometric carrier is quadratic; H=3,R=5 remain fixed and old omitted factor tests exclude zero occupancy eventually. [Source](integer-admissibility/descent-completion/relative-response/results/RR-two-corridor-results.md).
- **RR-R46 — Proved.** A ternary spacer and complete small terminal alphabet certify phase-injective principal downsets with scalable noncheap, early-shift, unit-gcd exposed controls. Rational nonzero-phase premise-package limit, not a zero-parent or MCC counterexample; older finite factor-injectivity properties are not asserted. [Source](integer-admissibility/descent-completion/relative-response/results/RR-parent-spacer-results.md).


## Screened legal admission and bounded innovation

The unnumbered [CR03-R1 model](integer-admissibility/descent-completion/relative-response/results/RR-screened-carrier-model.md)
strengthens CR03-R0 by requiring one common distribution on same-record legal
profiles that simultaneously obeys the state-conditioned height supports and
the imported global screens. It remains a sound partial comparator, not an
exclusion theorem.

- **GC-R14 — Proved.** At a supplied R1 tuple, a resource-augmented finite DAG
  gives the exact legal-source hull, linear common-response admission and exact
  support-function separation. Its size is $u^{O(H)}$ for fixed height, and
  finite-group projections yield necessary legality codes including modular
  activation laws; generic codes need not be sufficient.
  [Source](integer-admissibility/direct-exclusion/geometric-complexity/results/GC-legal-admission-results.md).
- **RR-R47 — Proved.** On SG4, the common legal pair-source hull is exactly
  even parity plus orientation balance. Eliminating the pair variables gives
  two exact scalar envelopes with at most one parity repair, a strict $1/7$
  gap from the expected-resource relaxation, and an exact fixed-root R1 face
  test. No uniform root outcome or whole-R1 exclusion follows.
  [Source](integer-admissibility/descent-completion/relative-response/results/RR-bounded-innovation-results.md).


## Screened common-source admission: rigidity, islands and root rejection

- **Common-source arithmetic rigidity and residual mixing (RR-R48).** — *Proved
  on the frozen positive-coprime CR03-R1 all-rise model.* Original-neighbor odd-unit
  arithmetic fixes unit-drop original-anchor corridors of at most four edges.
  Exact shared histogram conservation fixes graph-bridge counts and entire
  bridge-only corridors; a residual forest makes admission a same-record zero,
  not an exclusion. For the conservative FULL interval graph of cycle rank
  $r_{\rm ex}$, at most $2r_{\rm ex}$ corridors vary within a witness, and another
  full witness at the same root and entire original integer tuple uses at most
  $2r_{\rm ex}+1$ rationally weighted whole profiles. This does not preserve the
  original mean source or bound its source-hull dimension.
  [Statement and proofs](integer-admissibility/descent-completion/relative-response/results/RR-rigidity-results.md).

- **Partial integer islands and admission rejection (RR-R49).** — *Proved on the
  stated CR03-R1 record/island hypotheses.* Fixed corridors between original
  integer endpoints give actual integer trajectories without determinizing the
  remaining source. For original low-anchor starts whose whole windows lie in
  that region, a mechanical/rise-context capacity bounds their count whenever
  the cylinder modulus exceeds the same-source Green state bound. A failed count
  with a uniform mechanical-root ceiling rejects all roots of the record. A
  linear-length greedy four/five island at base $o(\log u)$ forces admitted
  root-growth exponent at least $\tfrac52\lambda_*$ when $n/u\ge\lambda_*$;
  universal occurrence of such islands is not asserted.
  [Statement and proofs](integer-admissibility/descent-completion/relative-response/results/RR-integer-island-results.md).

- **Certified root-driven prefix and whole-record rejection (RR-R50).** —
  *Computer-assisted proved, with analytic soundness/transfer proofs.* The five
  simultaneous-plateau decoders reject every canonical root through $2^{30}$
  for the specified first-six-rise prefix, with arbitrary later heights and
  terminal stratum. A separate independently checked released-boundary test
  rejects every first ORIGINAL rise state through $2^{30}$ at its specified
  cyclic motif and arbitrary base, without a leading predecessor or final
  lower-height guard. Positive Green bounds yield whole-record rejection.
  In particular the generated SG3 record at $(24727,15601)$ is empty in unchanged
  R1 for all candidate roots and sources; this does not exclude every record
  of that row. The two certificates bound different state variables.
  [Statements, proofs and exact checkers](integer-admissibility/descent-completion/relative-response/results/RR-root-prefix-results.md).

- **Mechanical arrangement and common-histogram coupling (RR-R51).** —
  *Proved.* Mechanical eligibility bounds short-link capacity; exact forward
  charging forces long links and conservative rank $\Omega(u/\log u)$ in the
  height-one, fixed-quadratic-mechanical-root sector. Two-sided capacity,
  same-root short-gap tuple determinacy and necessary occupancy coupling are
  retained. Conservative rank is not actual mixing; occupancy is not sufficient.
  [Statements and proofs](integer-admissibility/descent-completion/relative-response/results/RR-mechanical-arrangement-results.md).

- **Periodic R1 false admission and missing second-step compatibility (RR-R52).** —
  *Computer-assisted proved.* A complete seven-profile record at $(65,41)$
  admits a common periodic R1 source at root 383 although no deterministic
  profile is a zero. A two-dimensional same-tuple source family survives;
  a zero-sound second-step height cap rejects that record/root.
  This is relaxation nonexactness, not a positive cycle or whole-row exclusion.
  [Construction and certificate](integer-admissibility/descent-completion/relative-response/results/RR-periodic-model-gap-results.md).

- **Propagation-closed cycle-core admission and resource codes (RR-R53).** —
  *Proved.* The separately defined
  [PCF-R0 comparator](integer-admissibility/descent-completion/relative-response/results/RR-propagation-closed-model.md)
  preserves R1 at depth one and every genuine zero at every depth. Primitive
  blocks, exact total-resource codes and common innovation marginals give an
  exact supplied-root/tuple admission representation; code-priced inequalities
  give necessary cuts. Bridge peeling is sound, while pure interval splitting
  alone preserves conservative rank. No root-coverage or generic efficiency claim.
  [Statements and proofs](integer-admissibility/descent-completion/relative-response/results/RR-propagation-cycle-core-results.md).

- **Exchange-rank structure and propagation contraction (RR-R54).** —
  *Proved.* A full-interval rank-one core uses one synchronized exchange
  parameter. General rank $r$ bounds carrier cardinality by $(u+1)^r$;
  bounded cyclic anchor gaps bound the depth to rejection or determinization.
  Carrier cardinality is not source affine dimension, and neither small rank
  nor bounded anchor gaps is forced universally. The finite depth-two audit
  remains supporting calibration, not an additional promoted bound.
  [Statements and proofs](integer-admissibility/descent-completion/relative-response/results/RR-propagation-rank-results.md).

- **[Typed terminal-mismatch capacity and prefix failure (RR-R55)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r55-typed-terminal-mismatch-capacity-and-prefix-failure).** — *Proved conditional.* Terminal defect shells and suffix genealogy bound mismatch occupancy in one prefix cylinder. The prefix-failure floor retains minimality, mass regime, $m_{\max}<2^{n-2}$ and a supplied suffix-width condition; it need not be positive. Empty children and cylinder-restricted survivors are separate populations.

- **[Opposite-sign filters and a typed transition alternative (RR-R56)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r56-opposite-sign-filters-and-a-typed-transition-alternative).** — *Proved conditional.* Opposite-sign nonempty survivor filters cross-intersect on a minimal zero. In the first-transition mass window, either the non-survivor complement or both sign populations occupy a quantified fraction of the bounded inventory. The complement is not a prefix-failure population; no neutral-child existence or capacity contradiction follows alone.

- **[Polynomial exposure and logarithmic terminal width (RR-R57)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r57-polynomial-exposure-and-logarithmic-terminal-width).** — *Proved.* Sufficiently large common zeros have $m_{\max}=\Omega(u^{8/9})$, with a polynomial upper bound. An explicit logarithmic suffix depth supplies RR-R55's width premise. No numerical cutoff, survivor existence or positive failure count is supplied.

- **[Ordered vacancies and internal-marker landing capacity (RR-R58)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r58-ordered-vacancies-and-internal-marker-landing-capacity).** — *Proved conditional.* Ternary-unit returns and direction ordering force roughly one-third missing source slots; a strict span hypothesis sharpens the rounding. Transporting actual parent starts through a shared odd marker bounds their overlap population. Omitted slots are not automatically first-period failures.

- **[Survivor edge signatures and heavy opposite-sign families (RR-R59)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r59-survivor-edge-signatures-and-heavy-opposite-sign-families).** — *Proved conditional.* Source binary valuation and return ternary divisibility locate the first/last edits and bound each fixed-signature population by CRT. In the transition mass window, a small non-survivor complement forces two large cross-intersecting families with double-logarithmic edge locations. Common-cell reuse remains unrestricted.

- **[Neutral-deletion algebra for survivor families (RR-R60)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r60-neutral-deletion-algebra-for-survivor-families).** — *Proved conditional.* An endpoint cycle with overlap mass divisible by $D$ produces a proper neutral child. An affordable same-phase deletion of an attained child translates its survivor source and return equally; chain increments omit one ternary residue. Neither a cycle nor an affordable deletion is guaranteed.

- **[Nested binary-seam admission and transition saturation (RR-R61)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r61-nested-binary-seam-admission-and-transition-saturation).** — *Proved conditional.* On a cycle-facing zero parent, contained legal seam residues force at least half the bounded trials to fail before depth $n$. In the minimal transition regime, $C_{\pm}(b)\le F$ makes the mixed-cylinder-over-complement premise impossible. The survivor-rich arm, if present, saturates exact sign inventories with $U=R/2$, $V=R/2+1$ and specified residues. No cycle exclusion or original-orbit cost follows.

- **[Modulus-32 bound on the survivor-rich inventory (RR-R62)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r62-modulus-32-bound-on-the-survivor-rich-inventory).** — *Proved conditional.* The seven-cell low-binary order restricts RR-R61's survivor-rich branch to $R=2,4$, hence sign counts $(1,2)$ or $(2,3)$, and two exact parent projections with specified source residues. This is a uniform analytic restriction, not a sampled exclusion or proof that the remaining filter masses are realizable.


- **[Common-parent survivor filters and minus-lattice obstruction (RR-R63)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r63-common-parent-survivor-filters-and-minus-lattice-obstruction).** — *Proved conditional.* Refines the actual RR-R61/R62 survivor-rich family by common-root ternary return cases, exact low-filter projections and positive-mass floors. In its supplied R=4 branch, the minus-generated lattice has no nonempty neutral member. Mixed-family realization and the other branches remain unresolved.

- **[Full-lattice neutrality barrier and residual target (OAC-R24)](integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md#oac-r24-full-lattice-neutrality-barrier-and-residual-target).** — *Proved.* The explicit OAC-R21 positive legal ideal has no nonempty neutral upper filter, even after full union/intersection closure; it lacks the full-zero premise. Upper-filter extension translates neutrality to an exact residual mass target without forcing attainment.

- **[Common-state slot costs and successor compatibility (AOP-R44)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r44-common-state-slot-costs-and-successor-compatibility).** — *Proved.* Consolidates exact incoming/outgoing factor multiplicity, merged-residue quota costs, product-shadow equivalence and necessary successor-moment support inequalities on one selected state set. These are conditional rejection interfaces, with no demonstrated strictness against all older priors or whole-row exclusion.

[CR08 closeout and pruning disposition](integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-31-int.md#pruning-disposition)
records review reuse, dominated routes, finite controls and preserved unpromoted
claims; it is the round's anti-rediscovery map, not another theorem authority.

- **[Principal multi-leap first-crossing shapes (OAC-R25)](integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md#oac-r25-principal-multi-leap-first-crossing-shapes).** — *Proved.* A supplied principal inclusion-minimal first crossing of mass $qD+e$, $q\ge2$, is a singleton when $q\ge3$; for $q=2$ it is a singleton, two-phase ribbon or one-column stack with exact mass/defect conditions. No uniform stack-height bound or residual attainment follows.

- **[Clipped residual paths and forced-mass certificates (OAC-R26)](integer-admissibility/descent-completion/order-apery-carry/results/order-apery-carry-results.md#oac-r26-clipped-residual-paths-and-forced-mass-certificates).** — *Proved.* Exact consecutive-join path identities evaluate a supplied residual filter with clipped cones. A universally forced upper-closure union exceeding its target rejects every compatible completion. Witness verification is not existence, and ambient cone intersection alone does not give proper local compression.

- **[Shared residual targets and a forced-mass exclusion (RR-R64)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r64-shared-residual-targets-and-a-forced-mass-exclusion).** — *Proved conditional.* On an explicitly specified d4 common-parent carrier, the plus target stops one residual column; the minus target obeys a quotient sieve and is impossible for $q\equiv16414\pmod{32768}$ by forced positive mass. Low pins are hypotheses. No full-zero or actual-return realization is asserted.

- **[Dyadic landing transport and two saturation interfaces (RR-R65)](integer-admissibility/descent-completion/relative-response/results/relative-response-results.md#rr-r65-dyadic-landing-transport-and-two-saturation-interfaces).** — *Proved conditional.* Source valuation fixes landing shells with one global alias allowance. Child-minimal pre-first-shift saturation forces every supplied source to land. A separately scoped nonminimal, strictly span-bounded saturated population permits at most one run-exit absorption per neutral source. Neither population nor saturation is forced.

- **[Same-root mandatory packets and product cost (AOP-R45)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r45-same-root-mandatory-packets-and-product-cost).** — *Proved.* Cumulative type/height bounds force disjoint packets using one physical state inventory, with the marked root removed. Shared Hall and minimum-product-cost bounds reject specified root fibers; equality rejection requires a compulsory omitted phase. Nonrejection does not establish exact-product feasibility.

- **[Product absorption and successor histogram closure (AOP-R46)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/actual-orbit-packing-results.md#aop-r46-product-absorption-and-successor-histogram-closure).** — *Proved.* Cyclic residue incidence and exact product equality give a quantified sufficient condition for zero successor first moment. Equal products plus one-sided cumulative histogram dominance force multiset closure. Neither criterion supplies a static survivor or prescribed primitive phase order.

[CR09 pruning and integration disposition](integer-admissibility/coordination/rounds/cr09/2026-10-01-cr09-LOP8-17-int.md#pruning-disposition)
preserves reviewed projection frontiers, P4 nonfiring controls, endpoint controls,
corrections and unselected candidates, with precise reopening conditions.


## CR10 selected integration — 2026-10-02

- **[Sparse attained-child branch exclusion (RR-R66–R67)](integer-admissibility/descent-completion/relative-response/results/RR-sparse-child-results.md).** — *Proved conditional; Bound Result.* RR-R66 excludes the actual survivor-rich branch for $u\ge4096$; RR-R67 closes smaller sizes with the retained basin premise and gives $M\le R$, $F\ge q$. The complementary regime remains open.
- **[Cyclic forbidden-band packing (TRA-S130)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-joint-horizon-results.md#tra-s130-cyclic-forbidden-band-packing).** — *Proved; Bound Result.* A common endpoint-difference band bounds cyclic set density and local placement.
- **[Cofactor-sensitive endpoint bands (TRA-S131)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-joint-horizon-results.md#tra-s131-same-parent-endpoint-bands-with-full-cofactor-dependence).** — *Proved; Bound Result.* Same-parent separation at several horizons supplies one forbidden-band packing inequality.
- **[Logarithmic-depth majority and placement (TRA-S132)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-joint-horizon-results.md#tra-s132-strict-logarithmic-depth-majority-and-local-placement).** — *Proved conditional; Bound Result.* Under the stated moderate-criticality, cofactor and entropy assumptions, a strict majority of columns have logarithmic depth; area, antichain and adjacent-column consequences retain that domain.
- **[Canonical-root headroom and selected width (TRA-S133)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-joint-horizon-results.md#tra-s133-actual-canonical-root-headroom-and-the-selected-width-boundary).** — *Proved conditional; Bound Result.* Actual root has positive fractional headroom while the specified fine-family width occupies $o(J)$ possible increments. No actual child is forced.
- **[Common-partition gcd budget and prime reuse (RBN-R13)](integer-admissibility/direct-exclusion/reciprocal-band-norm/results/RBN-carrier-budget-results.md).** — *Proved; Bound Result.* Products of endpoint gcds on one actual-cycle partition obey sharp positive-block envelopes and are below $2^z3^u$. Prime reuse is a corollary, with eventual bounds four or three at the licensed orbit-ceiling scale. No prime occurrence is forced.

[CR10 selective pruning and review receipt](integer-admissibility/coordination/rounds/cr10/2026-10-02-cr10-LOP8-09-int.md)
retains PN horizon corrections, OE scope, finite NI controls and pending neighboring claims.


## CR10 standalone generalization — 2026-10-03

- **[Fractional arc demands and simultaneous cofactor reuse (RBN-R14)](integer-admissibility/direct-exclusion/reciprocal-band-norm/results/RBN-arc-demand-results.md).** — *Proved; Bound Result.* Fractional demands on actual arcs obey a common step-load constraint and share one closure budget. Partition demands bound the geometric mean of reduced endpoint cofactors. The inverse-polynomial carrier consequence improves separate spacing, but is dominated at the exponential orbit-ceiling scale by RBN-R13. No arc or carrier occurrence is forced.
- **[Depth-density, parent-mass and root transfer (TRA-S134)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-depth-mass-results.md).** — *Proved uniform corollary; conditional asymptotic sharpening; Bound Result.* Bounded mechanical-weight contrast converts supplied depth density into total parent mass/root headroom, yielding $c/(c+2c_\theta)$ under TRA-S132. Exact sorted-weight localization remains stronger. No prescribed-filter attainment follows.

[Standalone generalization disposition](integer-admissibility/coordination/rounds/cr10/2026-10-03-cr10-LOP8-10-work.md#final-review-and-selective-integration)
preserves prior comparisons, dominated applications and the missing forcing transfer.


### CR10 closeout — all-row structure and exact filter completion

- **[All-row state windows and factor injection (TRA-S135–S136)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md).** — *Proved; Bound Result.* Gcd-free mechanical ceiling; low-height factor injection for actual least-period cycles.
- **[Temporal-change floor (TRA-S137)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md#tra-s137--temporal-change-floor).** — *Proved; Bound Result.* Explicit quadratic bound and square-root change floor for $u\ge512$.
- **[All-row support and numerator headroom (TRA-S138)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md#tra-s138--all-row-linear-support-and-numerator-headroom).** — *Proved; Bound Result.* Actual least-period domain, $\log_2n>37$: support exceeds $u/2048$, with a supporting gcd-free numerator/headroom consequence.
- **[Local low-band placement (TRA-S139)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md#tra-s139--local-low-band-placement).** — *Proved; Bound Result.* A low-height interval requires changes within that interval; high regions remain unrestricted by this local bound.
- **[Two-sided exact filter propagation (OAC-R27)](integer-admissibility/descent-completion/order-apery-carry/results/OAC-exact-filter-results.md#oac-r27--two-sided-exact-mass-propagation).** — *Proved.* Exact residual lifting on a finite positive weighted poset; stability does not establish target attainment.
- **[Exact prefix-forced filter and completion spectrum (OAC-R28)](integer-admissibility/descent-completion/order-apery-carry/results/OAC-exact-filter-results.md#oac-r28--exact-prefix-forced-filter-and-completion-spectrum).** — *Proved; Bound Result.* Coprime legal completion intersection; integer-zero specialization gives a once-counted mass progression envelope without full-word realization.
- **[Node occupancy without a completing source (OAC-R29)](integer-admissibility/descent-completion/order-apery-carry/results/OAC-exact-filter-results.md#oac-r29--node-occupancy-without-a-completing-source).** — *Proved conditional; Bound Result.* A supplied forbidden multiplier class can represent every legal shallow descendant node using different sources while none completes the period.

## CR11 reviewed integration — 2026-10-05

- **[Exact fixed-sum residue-class moment minimum (AOP-R47)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r47--exact-fixed-sum-residue-class-moment-minimum).** — *Proved; Bound Result.* Exact rounded minimum and interval attainment replace the weaker spacing floor; attainable larger moments remain uncharacterized.
- **[Simultaneous integer class-moment relaxation (AOP-R48)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r48--one-simultaneous-residue-aware-class-moment-relaxation).** — *Proved.* One residue-aware system includes the exact class floor and subsumes its covariance projections. Feasibility does not realize a cycle.
- **[Exponent reversal and equal first moments (AOP-R49)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r49--exponent-reversal-equal-sums-and-information-boundary).** — *Proved.* Reversed numerator identifies the prefix centroid; forward/reverse rational profiles have equal first moments. Full-word exact first moments reconstruct the root.
- **[Chiral paired-integer carrier (AOP-R50)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r50--chiral-paired-integer-inventory-and-difference-carrier).** — *Proved conditional.* Fully integral nonrotational reversals yield disjoint inventories, a nonzero integer difference carrier, discrete rounding and run-sign restrictions. Reflected or merely prime-local reversals are outside this doubled-inventory branch.
- **[Equal-partition minimum attainment (AOP-R51)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r51--equal-partition-does-not-raise-the-dmf-minimum).** — *Proved.* An even-sum normalized DMF minimizer of size at least four admits equal-size/equal-sum halves; prescribed separate moments and recurrence realization are not supplied.
- **[Pairwise-coprime sieve geometry (AOP-R52)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r52--pairwise-coprime-sieve-geometry-and-incidence-boundary).** — *Proved; Bound Result.* Finite-prime packing gives supercubic variance for growing pairwise-coprime odd inventories. Conditional subset-product incidence adds no prime-magnitude forcing.
- **[Common-interval modular uniqueness (CRF-R55)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r55--reduced-denominator-common-interval-kernel).** — *Proved.* One rational root and one integer representative coincide above the reduced-denominator diameter threshold; canonical residue equivalence retains its endpoint guard.
- **[Selected block carry and zero cell (CRF-R56)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r56--selected-block-carry-and-its-exact-zero-cell).** — *Proved.* Exact floor derivatives and zero-carry criterion retain the actual selected residue; existential cell availability is not target attainment.
- **[Sparse numerator and binary visibility (CRF-R57)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r57--sparse-all-gap-numerator-and-binary-denominator-visibility).** — *Proved.* All-gap transition telescoping; binary sparse numerator preserves the complete determinant gcd and supplies a reduced-denominator placement bound under the stated imports.
- **[Canonical seam and conditional nonseam activation (CRF-R58)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r58--canonical-seam-nonseam-activation-and-exact-short-decoding).** — *Proved conditional.* Legality supplies the seam; positive seam-subtracted mass supplies an off-seam height bound. Exact short decoding requires actual integer states and licensed windows.
- **[LCM visibility and stationary loss (CRF-R59)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r59--optimal-scalar-clearing-and-stationary-denominator-loss).** — *Proved; Bound Result.* Optimal scalar clearing of the stated identity localizes hidden primary depth to one-step resonance and legal-height cost. Visible/hidden factors need not be coprime.
- **[Terminal-run remainder compression (CRF-R60)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r60--arbitrary-terminal-run-compression-and-sharper-special-cases).** — *Proved; Bound Result.* Arbitrary unequal terminal exponents give a nonzero run-length-independent remainder; conditional run caps retain sharper H-TRF/AFAR special cases.
- **[Short-horizon coefficient dependence (CRF-R61)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r61--short-horizon-coefficient-dependence).** — *Proved.* Two-letter all-orbit dependence and binary weighted-pair reduction retain proper-horizon and unit qualifications; no nonvanishing or checksum equivalence is forced.
- **[Short decoder/private return-prime packet (CRF-R62)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r62--short-decoded-state-and-a-conditional-private-return-prime).** — *Proved conditional; Bound Result.* Typed short decoding and odd-residue defect classification; pairwise-coprime prime-determinant states with the explicit $X_t<D$ guard give a polynomial-size primitive return prime. The packet may be the canonical seam; no finite-field order conclusion follows.
- **[First-return word control (CRF-R63)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-integrality-results.md#crf-r63--word-level-first-return-control-does-not-realize-the-target-packet).** — *Proved.* An infinite primitive nonintegral family passes the stated mod-five first-return pattern; it omits actual decoded integer states and target-scale coverage.
- **[Complementary content and determinant absorption (RBN-R15)](integer-admissibility/direct-exclusion/reciprocal-band-norm/results/RBN-content-results.md).** — *Proved; Bound Result.* Exact endpoint-content quotient and explicit content/determinant bound; prime determinant removes absorption on the stated size domain. No content occurrence is forced.
- **[Exact complement-span capacity (TRA-S140)](integer-admissibility/shared-research/tractable-row-atlas/results/TRA-complement-capacity-results.md).** — *Proved; Bound Result.* Actual repeated types have complement numerators spaced by twice the determinant; exact span gives the uniform all-row singleton horizon. Earlier type-specific uniqueness and content forcing remain separate.

### CR11 audit-resolved seam and run branches

- **[Seam-separated target classification (CRF-R64)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-seam-run-results.md#crf-r64--nonactive-minimum-root-branch-and-two-valued-activation).** — *Proved conditional; Bound Result.* Nonactivation forces near-criticality, bounded discounted low-height occupation and the canonical root to be the unique numerical minimum. Under the stated basin, onset and singleton-horizon premises, two-valued targets are active; positive sign does not supply logarithmically low nonseam placement or exclude those cycles.
- **[Binary fourteen-run lower bound (CRF-R65)](integer-admissibility/direct-exclusion/constrained-rho-families/results/CRF-seam-run-results.md#crf-r65--binary-integer-targets-require-fourteen-alternating-cyclic-runs).** — *Proved conditional; Bound Result.* Full integer admissibility, CC-R11 and $u\ge10^6$ force at least seven maximal cyclic runs of each exponent in the binary alphabet. Earlier ten-/twelve-run milestones are supporting proof steps; seven or more runs remain open.


## 11. Rare-Return Structure And Fractional-Envelope Refinement

- **[IARR-R1 — Literal rare-event count and return bounds](integer-admissibility/results/IA-rare-return-results.md#iarr-r1--literal-rare-event-count-and-return-bounds).** — *Proved conditional; Bound Result.* For a least-period positive odd integer cycle above the retained basin and the fixed certified shell, actual rare events number $J=Pu-Qn$; their density and consecutive return lengths obey the displayed row-independent bounds. No alphabet-gcd restriction.
- **[IARR-R2 — Exact-word uniqueness and repeated-return balance](integer-admissibility/results/IA-rare-return-results.md#iarr-r2--exact-word-uniqueness-and-repeated-return-balance).** — *Proved conditional; Bound Result.* Under IARR's common context and CC-R11, repeated exact return words have only two critical lengths; a repeated exact tuple of $r$ critical returns has long-return count in $\{\lfloor r\theta\rfloor,\lceil r\theta\rceil\}$. Distinct physical starts and the same rare trajectory are essential.
- **[IARR-R3 — Finite repetition threshold](integer-admissibility/results/IA-rare-return-results.md#iarr-r3--finite-repetition-threshold-at-fixed-return-scale).** — *Proved conditional; Bound Result.* For each fixed $r$, the explicit finite-language threshold forces a repeated critical tuple. Its onset depends on $r$; no growing-window uniformity is asserted.
- **[IARR-R4 — Exact second-level carry](integer-admissibility/results/IA-rare-return-results.md#iarr-r4--exact-second-level-carry-and-closure-identity).** — *Proved conditional.* Exact positive-correction recurrence on the same rare trajectory; its sum is a renormalization of the original closure identity.
- **[IARR-R5 — Conditional asymptotic local mechanicality](integer-admissibility/results/IA-rare-return-results.md#iarr-r5--conditional-asymptotic-local-mechanicality).** — *Proved conditional; Bound Result.* Along a hypothetical unbounded family with fixed shell and basin, for each fixed block size density one of second-level blocks is mechanical. Average correction tends to zero; sparse exceptions and total arithmetic correction remain uncontrolled.
- **[CB-R12 — Fractional mechanical envelope](cycle-bounds/CB-fractional-envelope-results.md#cb-r12--fractional-part-refinement-of-the-mechanical-envelope).** — *Proved; Bound Result.* For $D>0$ and $3/2<n/u<2$, $M(n,u)<\Lambda A_d/[3(r-1)]$ with $d=u/\gcd(n,u)$ and the exact fractional average $A_d$. The $73/75$ specialization retains its explicit basin/product and $d\ge100$ hypotheses.
- **[CB-R13 — I37 row exclusion](cycle-bounds/CB-fractional-envelope-results.md#cb-r13--certified-exclusion-of-the-i37-row).** — *Computer-assisted proved conditional on the imported verified basin; Bound Result.* The exact rational certificate and CB-R12 exclude only $(n,u)=(238856515799,150701682652)$. No complete $J=2$ classification is asserted.

## 12. Quotient Complexity And Exact Closure

- **[IAQH-R1 — Exact legal quotient coordinates](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r1--exact-legal-quotient-coordinates).** — *Proved.* Full legal quotient height reconstructs the exponent word; the divisor-$a$ domain requires the additional $\gcd b=1$ predicate for exact gap gcd $a$.
- **[IAQH-R2 — Reduced weighted-mass endpoint equation](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r2--reduced-weighted-mass-endpoint-equation).** — *Proved.* Automatic Mersenne content cancels; positive integer endpoint attainment is exactly $A_0-RS(H)=D_*X_0$ on the legal domain. Least period remains separate.
- **[IAQH-R3 — Equivalent mass and root ladders](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r3--equivalent-positive-mass-and-physical-root-ladders).** — *Proved.* Secondary mass spacing and physical root spacing express the same endpoint condition; zero mass and modulus one are explicit.
- **[IAQH-R4 — Quotient factor counting and integer injection](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r4--quotient-factor-counting-and-integer-injection).** — *Proved conditional where integer injection is used; Bound Result.* Quotient changes bound factor complexity; actual integer phases force the quadratic change floor for $u\ge512$. The selected-subset strengthening retains its size and height premises.
- **[IAQH-R5 — Absorption-independent alphabet-gcd ceiling](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r5--absorption-independent-alphabet-gcd-ceiling).** — *Proved conditional on the imported basin; Bound Result.* Numerical-minimum run rigidity and CC-R11 force $a<A_{u,n}=O(\log n)$ even under full determinant absorption.
- **[IAQH-R6 — Uniform nonmechanical quotient complexity](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r6--uniform-nonmechanical-quotient-complexity).** — *Proved conditional on the imported basin; Bound Result.* The exact finite inequality gives $C_q=\Omega(\sqrt{u/\log u})$; for $u\ge10^6$, $C_q>0.4\sqrt{u/\log_2u}-1$. This forces quotient departures beyond deterministic ordinary-height residue changes, without proving endpoint incompatibility.
- **[IAQH-R7 — Service coordinates and restricted resonance](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r7--service-coordinates-and-restricted-resonance).** — *Proved; Bound Result.* Exact service coordinates yield single-coordinate and common-batch resonance restrictions for minimal members of the full divisor-$a$ endpoint set. Eligible arrivals obey the repaired early-head bound, with zero count when $\tau_*\ge u$; arbitrary multi-unit cancellation remains open.


### CR13 quotient/closure additions — 2026-10-09

- **[IAQH-R8 — Cyclic quotient-mass capacity](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r8).** — *Proved; Bound Result.* Legal divisor-$a$ windows obey the displayed stars-and-bars bound. The lower $u$ factor count additionally requires the same actual least-period integer cycle and licensed state-cap depth.
- **[IAQH-R9 — Varying-gcd quotient height](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r9).** — *Proved conditional; Bound Result.* For actual $a\ge3$, basin $X_t>2^{71}$ and fixed $c>0$ with $\eta\ge c/u$, eventually $H_{\max}>\ln u/[500\ln(a+1)]$ uniformly in varying $a$.
- **[IAQH-R10 — Physical height or ultra-close gap](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r10).** — *Proved conditional; Bound Result.* On its $a\ge3$ actual-cycle and normalized-detuning domain, $L_{\max}>\ln u/50$ or $\eta<1/u$; basin licenses the normalized slope bound. This is physical $L$, not quotient $H$.
- **[IAQH-R11 — Large-gcd quotient height](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r11).** — *Proved conditional; Bound Result.* For actual $a\ge100$ and basin, all positive detunings give eventual $H_{\max}>\ln u/[20\ln(a+1)]$.
- **[IAQH-R12 — Divisor-three critical height](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r12).** — *Proved conditional; Bound Result.* No basin assumed: on fixed $c/u\le\eta\le C/u$, legal divisor-three height $H_{\max}\le\ln u/150$ cannot attain a least-period integer cycle. The whole bounded-height zero-fiber corollary also requires $\gcd(u,k)=1$.
- **[IAQH-R13 — Physical past-pin gluing](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r13).** — *Proved.* Compatible licensed depths, occupied positive odd physical pins and the true outgoing valuation force the indexed edge; an ordinary-height rise omits the valuation check. Full all-phase occupancy reconstructs closure, without an unavoidable rejecting selector.
- **[IAQH-R14 — Defect-tolerant capacity and linear exceptions](integer-admissibility/results/IA-quotient-closure-results.md#iaqh-r14).** — *Proved conditional; Bound Result.* Exact finite union-exception bound requires $s=\lceil\log_3(4M)\rceil<u$. For actual cycles with $\eta\ge1/u$, $N\ge(1/202-o(1))u$. Counts overlap once and imports one integer-factor budget; no contradictory upper bound is supplied.

## 13. Height-Two Languages And Sparse Integer Seams

- **[IAHS-R1 — All-endpoint bridge](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r1).** — *Proved; Bound Result.* Analytic transfer lower bounds on the stated mechanical slope/height-two language, with reachable short endpoints guarded.
- **[IAHS-R2 — One factor-rich binary word](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r2).** — *Proved conditional; Bound Result.* Eventual coprime slope-domain construction supplies one canonical height-two word with all specified logarithmic cyclic factors distinct and the displayed linear populations.
- **[IAHS-R3 — Nearcritical rational nonattainment](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r3).** — *Proved conditional; Bound Result.* Matched coprime rows $1/u\le\eta<6/u$ admit the specified legal rational factor-rich nonattaining controls. No actual integer cycle or infinite prime-$D$ supply is asserted.
- **[IAHS-R4 — Product-blind sparse integer seams](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r4).** — *Proved conditional; Bound Result.* On the distinct reduced upper-convergent/given-word domain, one physical integer vector has nearly all indexed edges exact. Its constructed all-above-reference vector fails exact product balance; stronger joined conditions remain held.

## CR13 reviewed product integration — 2026-10-09

- **[AOP-R53 — Exact product compensation](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r53).** — *Proved; Bound Result.* In a common positive box $0<m_*\le M_*$, reference/assigned product balance forces both displacement masses to dominate the other by $\kappa=m_*(3m_*+1)/[M_*(3M_*+1)]$. The displayed finite positive-middle inequality rejects every vector satisfying those collar bounds; no construction existence is imported.
- **[AOP-R54 — Minimum five-state nonmatching inventory](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r54).** — *Proved; Bound Result.* Minimum cardinality for a nonempty product-balanced set of distinct odd integers $>1$ prime to three is five. The exact witness has no successor-multiset closure and fails the hard physical/basin gates. It does not refute the additional histogram premises of AOP-R46.

These are increments to the existing AOP-R44 product/inventory and AOP-R46 moment/histogram hierarchy, not independent determinant budgets. Exact source reviews, notation repairs and unpromoted families: [CR13 integration receipt](integer-admissibility/coordination/rounds/cr13/2026-10-09-cr13-CPR1-11-int.md).


### 2026-10-12 — CR14, FR04 and RP01 reviewed promotions

- **[AOP-R55 — One portable product-potential and completion resource](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r55).** — *Proved.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[AOP-R56 — One fixed-outside integer product fiber and its joint-moment filter](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r56).** — *Proved.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[AOP-R57 — Strongest scalar windows, static adversaries and paid physical activation](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r57).** — *Proved.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[AOP-R58 — A small orthogonal capacity corollary: LOC1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r58).** — *Proved.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IAHS-R5 — TWO: exact scalars with two algebraic slots; local nonobstruction](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r5).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IAHS-R6 — M10/M11: ordinary integers with exact moment and zero full PIN occupation](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r6).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IAHS-R7 — M12: a different integer family with positive curvature surplus and repair cost](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r7).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IAHS-R8 — Quantified original word cuts with both mixed slopes and a unit determinant](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r8).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R1 — Temporal edits and local integer-cylinder capacity](integer-admissibility/results/IA-temporal-information-results.md#iati-r1).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R2 — Same-coordinate Hamming capacity and finite-effective displacement](integer-admissibility/results/IA-temporal-information-results.md#iati-r2).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R3 — Eventual Wu–Wang row bound and scoped entropy exclusion](integer-admissibility/results/IA-temporal-information-results.md#iati-r3).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R4 — Universal support footprint under distinguished integer attainment](integer-admissibility/results/IA-temporal-information-results.md#iati-r4).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R5 — Distinct temporal-sheet and rank-parity-sheet method limits](integer-admissibility/results/IA-temporal-information-results.md#iati-r5).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[IATI-R6 — Legal isolated Knight-rank geometry and ordered positive costs](integer-admissibility/results/IA-temporal-information-results.md#iati-r6).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R1 — shared selection, clock and pairing lemmas](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r1).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R2 — full-original low-$Q$ cap and high-$Q$ mass](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r2).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R3 — all-length hard forks and attained head refinements](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r3).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R4 — H7 bounded-history GNP, including the identical-set S47 refinement](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r4).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R5 — H8 CB10 synchronized maps and a separate short-pair corollary](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r5).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R6 — same-height/cell actual returns, including length 25](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r6).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R7 — exact attained-pair interface and conditional capacity reduction](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r7).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.
- **[FR04-R8 — retained method limits and exact residual payload](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r8).** — *Proved conditional.* Exact domain and source/derivation in the linked result; no generic cycle or occupied-capacity exclusion.


### 2026-10-14 reviewed CR14/FR04/RP01 closure additions

- **[AOP-R59 — Repeated-complete-word three-block integer equality](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r59).** — *Proved conditional.* Source-qualified; exact domain and derivation in the linked result.
- **[AOP-R60 — Native integer moment/product bounds and paid common-step optimum](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r60).** — *Proved conditional.* Source-qualified; exact domain and derivation in the linked result.
- **[AOP-R61 — Two-break scalar rigidity and the disjoint-cycle boundary](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r61).** — *Proved conditional.* Source-qualified; exact domain and derivation in the linked result.
- **[IAHS-R9 — Conditional selected same-polynomial local/global integer obstruction](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r9).** — *Proved conditional.* Conditional widened source; same polynomial and outside histories, with no ordinary-integer or target-unavoidable selection claim.
- **[IATI-R7 — Local source-template information and original positive cost](integer-admissibility/results/IA-temporal-information-results.md#iati-r7).** — *Proved conditional.* One typed source hierarchy A–F with dependent geometry G; full-D and eventual-onset guards retained.
- **[FR04-R9 — reviewed original-source resonance compensation](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r9).** — *Proved conditional.* Source-qualified; exact domain and derivation in the linked result.
- **[FR04-R10 — corrected repeated-word source sieve and same-set complements](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r10).** — *Proved conditional.* Source-qualified; exact domain and derivation in the linked result.
- **[FR04-R11 — two finite-local potential obstructions, with the real root seam](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r11).** — *Proved conditional.* Supporting analytic method/comparison lemma; retains its explicitly local or partial-edge scope.
- **[FR04-R12 — periodic zero-clock feasibility on one-orientation partial relations](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r12).** — *Proved conditional.* Supporting analytic method/comparison lemma; retains its explicitly local or partial-edge scope.
- **[FR04-R13 — falsification of an unconditional local packet-internal terminal-Q tax](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r13).** — *Falsified assertion with proved local counterfamily.* Supporting analytic method/comparison lemma; retains its explicitly local or partial-edge scope.
- **[FR04-R14 — strongest-prior absorption of the separate image scalar price](integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md#fr04-r14).** — *Proved conditional.* Supporting analytic method/comparison lemma; retains its explicitly local or partial-edge scope.


### 2026-10-19 reviewed CR15/FR05/RP02 integration

- **[AOP-R62 — First actual loss and the nearest native/PIN root](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r62).** — *Proved conditional.* Dependent first-loss and cap-priority theorem; the ordinary periodic-reference branch remains.
- **[AOP-R63 — Polynomial two-free-block boundary classification](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r63).** — *Proved conditional.* Polynomial two-free-block class only; no actual outside-history normal form.
- **[AOP-R64 — Conditional Q22 weighted-height exclusion and exact PIN depth](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r64).** — *Proved conditional.* Conditional Q22 carrier height exclusion and PIN depth; actual outside attachment is an antecedent.
- **[AOP-R65 — Word-controlled product precision and fixed-outside moment fibers](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r65).** — *Proved conditional.* Word-controlled product order and whole fixed-outside moment fibers; strict depth and ordinary-admission guards.
- **[AOP-R66 — Centerwise actual histories and every declared root occurrence](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r66).** — *Proved conditional.* Paid centerwise two-sided histories and phase-zero occurrences; global overlap and exact product unpaid.
- **[AOP-R67 — Necessary product-interval attainment on a larger integer-history carrier](integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md#aop-r67).** — *Proved conditional.* A larger realized-error integer carrier attains stated necessary product screens, not product equality.
- **[IAHS-R10 — Controlled actual loss and linear product-repair support](integer-admissibility/results/IA-height-two-sparse-seam-results.md#iahs-r10).** — *Proved conditional.* Selected R7 vector: controlled first loss and linear-support positive-real product-repair lower bound.
- **[IA-R3.43 — Nearcritical Rational Canonical Repayment And Its Integer-Lattice Cost](integer-admissibility/results/ia-canonical-results.md#ia-r3-43).** — *Proved conditional.* Nearcritical positive rational kernel and dependent same-loss quantization; strict and closed domains separated.
- **[IA-R4.18 — Actual-Footprint Pinned Integer Paths Below One Positive Rational Repayment](integer-admissibility/results/ia-canonical-results.md#ia-r4-18).** — *Proved conditional.* Actual rational CRT pins and proper-footprint repayment forests; for each forest one vector, not a common physical cycle.
- **[IATI-R8.A — Nearcritical Low-Cost Defect And High-Site Alternatives](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-a).** — *Proved conditional.* Scoped ZI/CLIP low-cost exclusions; loss bound is an explicit hypothesis.
- **[IATI-R8.B — Exact Two-Sided Physical Integer Cylinders And Overlap Gluing](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-b).** — *Proved conditional.* Proper two-sided integer cylinders and explicit bounded-gap gluing; transport is one coordinate identity.
- **[IATI-R8.C — One Legal Word Attains Every Proper Mixed-Label Test But Fails The Numerical Cap](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-c).** — *Proved conditional.* One eventual legal non-full-D word passes every proper mixed-label test above its stated logarithmic length threshold but fails its numerical cap.
- **[IATI-R8.D — Near-complete positive integer pieces without full-D admission](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-d).** — *Proved conditional.* Near-complete actual integer pieces on one non-full-D word; bounded-two-arc conditioning.
- **[IATI-R8.E — A separate signed root integer path below the rational orbit](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-e).** — *Proved conditional.* Separate signed-root integer-path witness below the same rational profile; not the packed D witness.
- **[IATI-R8.F — Sparse integer seam defects on the packed word](integer-admissibility/results/IA-temporal-information-results.md#iati-r8-f).** — *Proved conditional.* Exact sparse seam equations and local valuation depths, conditional on the D witness; no box-surjectivity claim.
- **[FR05-R1 — a source-capacity exclusion on one actual selected population](integer-admissibility/coordination/rounds/fr05/2026-10-19-fr05-CPR1-01-files/results/FR05-results.md#fr05-r1).** — *Computer-assisted proved conditional.* Original selected41–44 excluded on all licensed roots/heads; six root restrictions and selected1–40 residual.
- **[FR05-R2 — every original selected length forces true compensated matchings](integer-admissibility/coordination/rounds/fr05/2026-10-19-fr05-CPR1-01-files/results/FR05-results.md#fr05-r2).** — *Proved conditional.* All-length original-source compensated matchings with close-phase margins; no occupied-capacity upper.


### 2026-10-28 reviewed SR01/RP03 integration

- **[SRAT-R1 — Denominator retained at determinant-two proper cuts](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md#srat-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRAT-R2 — Known-denominator displacement decoder](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md#srat-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRAT-R3 — Rational controls for absent and abundant zero seams](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md#srat-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R1 — Minimum-rooted determinant budget and complete first-hit alternatives](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R2 — Basin-free native root caps](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R3 — Complete finite native-separation certificate E64](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R4 — Earliest branch exclusion and the low-minimum proper-hit exclusion](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r4).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R5 — Exclusion of the complete full-first-hit height-one language](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r5).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R6 — Existing zero seams supply actual first-hit entrances](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r6).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R7 — Guarded multiplicative packing, at most one zero seam, eight locations](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r7).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNP-R8 — Proper-hit and conditional seam displacement decoding](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md#srnp-r8).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNU-R1 — Reversed, fixed-width periodic dictionary](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-numen-results.md#srnu-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNU-R2 — Exact continuity locus](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-numen-results.md#srnu-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNU-R3 — Bounded measure with the prescribed derivative](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-numen-results.md#srnu-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNU-R4 — Every positive three-unit has an irrational address](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-numen-results.md#srnu-r4).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R1 — Conditional neighboring-fraction minimum lock](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R2 — Guarded canonical-prefix completion and fixed terminal exponent](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R3 — Rational root residues and empty-fiber guards](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R4 — Six rational residue extrema on every neighboring-fraction row](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r4).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R5 — Complete 192-minimum, 28-transition exclusion of (65,41)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r5).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRSM-R6 — Complete basin-free exclusions of (485,306) and (1539,971)](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-small-row-results.md#srsm-r6).** Computer-assisted exact two-row exclusion; no generic period bound or open-near-return exclusion.
- **[IAIJ-R1 — Ordered partial integer admission with independent entrance choices](integer-admissibility/results/IA-integer-joining-results.md#iaij-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[IAIJ-R2 — Counted false cuts and geometric stability on the same vector](integer-admissibility/results/IA-integer-joining-results.md#iaij-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[IAIJ-R3 — Heterogeneous capped genuine-seam center decision](integer-admissibility/results/IA-integer-joining-results.md#iaij-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[IAIJ-R4 — A selected-word near-quadratic forbidden joining range](integer-admissibility/results/IA-integer-joining-results.md#iaij-r4).** Exact hypotheses, proof status and open boundary are stated in the owning result.

[SR01 adoption and pruning](integer-admissibility/coordination/rounds/sr01/2026-10-28-sr01-CPR1-05-int.md); [RP03 adoption and pruning](integer-admissibility/coordination/rounds/rp03/2026-10-28-rp03-CPR1-01-int.md).


### 2026-11-04 reviewed SR02 core integration

- **[SRPF-R1 — Thirty circular fragments cannot close](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-periodic-repair-results.md#srpf-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRPF-R2 — Seven arbitrary interval exchanges fail at every root](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-periodic-repair-results.md#srpf-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRPF-R3 — Selected-end finite-path fragment capacity](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-periodic-repair-results.md#srpf-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRBC-R1 — Shared source and image capacity](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md#srbc-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRBC-R2 — High visits charge the same canonical numerator](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md#srbc-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRBC-R3 — Pointwise canonical and correction interface](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-band-capacity-results.md#srbc-r3).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNA-R1 — Forced even boundary in the same-root lower envelope](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-native-avoidance-results.md#srna-r1).** Exact hypotheses, proof status and open boundary are stated in the owning result.
- **[SRNA-R2 — All-sector minimum floor](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-native-avoidance-results.md#srna-r2).** Exact hypotheses, proof status and open boundary are stated in the owning result.

[SR02 adoption, verification, retained controls and deferred material](integer-admissibility/coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md).

### 2026-11-12 reviewed SR02 general return precision and explicit families

- **[SRRP-R1 — One-path correction and harmonic-height alternative](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r1--one-path-correction-and-harmonic-height-alternative).** *Proved.* One actual native path; both detuning signs and exact return retained.
- **[SRRP-R2 — Universal short-horizon precision](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r2--universal-short-horizon-precision).** *Proved using imported logarithmic separation.* Uniform logarithmic horizon and necessary time/least-representative corollary; onset unevaluated.
- **[SRRP-R3 — First-descent precision and compulsory attaining time](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r3--first-descent-precision-and-compulsory-attaining-time).** *Proved using imported logarithmic separation.* First-descent observation domain only; fixed-positive precision requires polynomial time.
- **[SRRP-R4 — Subpolynomial-time precise returns force actual recovery](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r4--subpolynomial-time-precise-returns-force-actual-recovery).** *Proved using imported logarithmic separation.* Necessary same-path recovery from a visited low odd state; no upper peak law.
- **[SRRP-R5 — Native fragment gate and signed height transport](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r5--native-fragment-gate-and-signed-height-transport).** *Proved.* Fixed finite dictionary, original near-endpoint guards, all phases and below-fixed-root entrances.
- **[SRRP-R6 — Expanding dictionaries: count, depth and precision](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r6--expanding-dictionaries-count-depth-and-precision).** *Proved; precision uses imported logarithmic separation.* Fixed or controlled-growing fragment count, not arbitrary words at arbitrary counts.
- **[SRRP-R7 — Contracting dictionaries: linear time and elementary separation](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r7--contracting-dictionaries-linear-time-and-elementary-separation).** *Proved.* Elementary fixed/sublogarithmic-count bounds; the separately stated small-linear-count rate uses the logarithmic import.
- **[SRRP-R8 — First-descent fragment cost and failure of globalization](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r8--first-descent-fragment-cost-and-failure-of-globalization).** *Proved.* Same-path first-descent composition and precise failure of changing-whole-word substitution.
- **[SRRP-R9 — Unlimited complete contracting blocks have a linear gap](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-precision-results.md#srrp-r9--unlimited-complete-contracting-blocks-have-a-linear-gap).** *Proved.* Fixed finite dictionary of complete contracting words plus one proper prefix; all-time use requires whole-future parsing.
- **[SRRF-R1 — Complete one-rise, power-terminal class](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md#srrf-r1--complete-one-rise-power-terminal-class).** *Proved.* Exact all-time minimizer and elementary uniform precision envelope in the stated terminal grammar.
- **[SRRF-R2 — Changing-word all-time relative closeness](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md#srrf-r2--changing-word-all-time-relative-closeness).** *Proved.* Relative error tends to zero and bit precision diverges, while normalized quality tends to zero in the explicit family.
- **[SRRF-R3 — A general terminal with a supplied bounded future](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md#srrf-r3--a-general-terminal-with-a-supplied-bounded-future).** *Proved; quality rate uses SRRP-R2.* Guarded native class, at most five all-time candidates and closest-time bound; individual future bounds required.
- **[SRRF-R4 — First descent can precede the all-time closest point](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md#srrf-r4--first-descent-can-precede-the-all-time-closest-point).** *Proved.* Unbounded explicit family with first descent at time two and all-time closest return at time three; normalized quality still tends to zero.

[SR02 precision adoption and completed independent dependency review](integer-admissibility/coordination/rounds/sr02/2026-11-12-sr02-CPR1-08-int.md).
No unrestricted all-time precision law or fixed-row exclusion is asserted.

### 2026-11-13 attributed orbit/source literature interfaces

Sources and translation boundaries:
[132/v2, 138/v1, 139/v1 intake register](integer-admissibility/shared-research/orbit-source-interfaces/references/sources.md).
These are externally attributed mechanisms, not repository novelty claims.

- **[OSI-B1 — Phase-preserving height-two exchange](integer-admissibility/shared-research/orbit-source-interfaces/results/band-source-results.md#osi-b1--a-phase-preserving-parity-exchange).** *Proved.* Exact feasible interval, affine maps and two-adic source displacement; no pointwise interval preservation.
- **[OSI-B2 — Complete record fibers and phase-union transfer](integer-admissibility/shared-research/orbit-source-interfaces/results/band-source-results.md#osi-b2--record-fibers-and-phase-union-transfer).** *Proved conditional.* Requires complete uniform orientation fibers and full-law conditional mark probabilities; retains unrecorded source lifts.
- **[OSI-B3 — Conditional source character/count/record law](integer-admissibility/shared-research/orbit-source-interfaces/results/band-source-results.md#osi-b3--conditional-character-decay-and-integer-interval-counts).** *Proved conditional.* Explicit schedule/cone and valuation premises; reduced-denominator phase-cover guard, effective unevaluated onset and relative-interval error retained.
- **[OSI-M1 — Prime-power returns and boundary deletion](integer-admissibility/shared-research/orbit-source-interfaces/results/prime-return-results.md#osi-m1--actual-return-divisibility-and-the-boundary-occurrence).** *Proved.* Shared prime powers divide an actual return numerator; all intervening edges are charged.
- **[OSI-M2 — Multiplicative-coset visit bounds](integer-admissibility/shared-research/orbit-source-interfaces/results/prime-return-results.md#osi-m2--visits-to-rational-multiplicative-cosets).** *Proved.* Uniform finite prefix/cycle bounds for a post-selected group and cosets; distinct odd states only.
- **[OSI-M3 — Joint-return entropy and dense-sample rank](integer-admissibility/shared-research/orbit-source-interfaces/results/prime-return-results.md#osi-m3--joint-returns-and-dense-sample-rank).** *Imported proved.* Finite entropy interface, fixed-source superlogarithmic rank growth and rank-dependent cycle period; no numerical onset or upper rank bound.
- **[OSI-M4 — Cofactor escape and sparsity transfer](integer-admissibility/shared-research/orbit-source-interfaces/results/prime-return-results.md#osi-m4--cofactor-escape-and-a-parameterized-sparsity-transfer).** *Proved.* One prime pool per finite count; stronger scale requires a supplied odd-orbit counting bound; no shifted-cofactor substitution.
- **[OSI-G1 — Forced comparison and language gate criterion](integer-admissibility/shared-research/orbit-source-interfaces/results/inverse-gate-results.md#osi-g1--forced-gates-characterize-language-wide-minimality).** *Proved.* Factor-closed binary-exponent reference languages; arbitrary positive rival exponents at matched odd depth.
- **[OSI-G2 — Gate potential and closure obligation](integer-admissibility/shared-research/orbit-source-interfaces/results/inverse-gate-results.md#osi-g2--gate-potential-and-finite-closure-certificates).** *Proved.* Necessary gate/length bounds and a finite continuation-preserving closure certificate lemma; no large scan assumed.
- **[OSI-G3 — Explicit inverse-minimum controls](integer-admissibility/shared-research/orbit-source-interfaces/results/inverse-gate-results.md#osi-g3--explicit-failure-and-equal-budget-controls).** *Proved.* Published 23-step smaller-source family witness and 21-step equal-budget tie; existence, not exhaustive classification.

[Intake, current-use assessment and verification](integer-admissibility/shared-research/orbit-source-interfaces/work/intake-work.md).
Paper 139's billion-gate reach is not promoted. No new cycle exclusion,
full local certification of paper 132's dependencies, or research-direction
change is asserted.

### 2026-11-13 attributed Merle and classical interfaces

[Pinned source map](integer-admissibility/shared-research/orbit-source-interfaces/references/sources.md#verified-merle-intake--2026-11-13).
These selected interfaces have locally rederived proofs and independent
semantic review; no local Lean build or novelty claim is asserted.

- **[OSI-C1 — Adjacent block transfers](integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md#osi-c1--adjacent-block-transfers-in-the-closure-numerator).** *Proved.* Exact chronological numerator bridge and T1/T2 differences, including degenerate blocks.
- **[OSI-C2 — Transfer common divisors](integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md#osi-c2--common-divisor-restriction-for-a-transfer-pair).** *Proved.* Exact gcd and simultaneous-integrality condition; no blanket isolation or cycle exclusion.
- **[OSI-C3 — Balanced occupancy and native prefixes](integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md#osi-c3--balanced-homogeneous-occupancy-and-native-prefix-limits).** *Proved.* Linear homogeneous occupancy and fixed-depth large-entrance native limit; excludes a uniform sublinear bound over unrestricted distinct odd open prefixes.
- **[OSI-C4 — Residue suffix majorization](integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md#osi-c4--residue-injection-and-suffix-majorization).** *Proved.* Noncoprime residue permutation, suffix bounds and nonnegative nondecreasing-weight transfer.
- **[OSI-C5 — Mechanical numerator and half-bound](integer-admissibility/shared-research/orbit-source-interfaces/results/merle-comparison-results.md#osi-c5--mechanical-numerator-estimate-and-the-half-bound).** *Proved.* General mechanical estimate and classical HH half-bound on its declared rows; rational-cycle minimum interpretation, no integer exclusion.

Brox's selected finiteness theorem is reused through existing
[NDC-R10](integer-admissibility/shared-research/negative-determinant-cycles/results/negative-determinant-cycles-results.md#ndc-r10-descent-compressed-exact-closure),
without importing the companion's separate explicit bound.

### 2026-11-18 SR03 native mechanics integration

Selected reviewed wave-3 interfaces; no new cycle exclusion or generic
precise-return existence claim. Conditional attachments retain their hypotheses.

- **[SR03-RU1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-reuse-results.md#sr03-ru1)** — *Proved.* Finite chronological valuation reuse, actual first-crossing innovation and a separate cycle consumer.
- **[SR03-RU2](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-reuse-results.md#sr03-ru2)** — *Proved.* Sharp unrestricted excess-division cost and harmonic refinement under bounded reused prime support; fixed length-L blocks.
- **[SR03-REC1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-recovery-results.md#sr03-rec1)** — *Proved.* Finite chronological endpoint/product correction envelope and measured-minimum refinement.
- **[SR03-REC2](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-recovery-results.md#sr03-rec2)** — *Proved.* Canonical high terminal cut, lift 1–5, actual prefix address and guarded localization; no finite suffix enumeration.
- **[SR03-REC3](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-recovery-results.md#sr03-rec3)** — *Proved conditional.* One shared middle for an actual odd-root rival, controlled signed mass and extra terminal-height gate.
- **[SR03-EDIT1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-edit-results.md#sr03-edit1)** — *Proved.* Native signed-pair factor-four floor, initial-clock extension and finite same-suffix recovery gate.
- **[SRNC-R1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-compatibility-results.md#srnc-r1)** — *Proved.* Signed B1 native input/output valuations and same-cut noncoalescence; common-phase span corollary.
- **[SRNC-R2](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-compatibility-results.md#srnc-r2)** — *Proved conditional.* Record-fixed root-interval character bound with explicit resampling boundary payment.
- **[SRNC-R3](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-episode-results.md#srnc-r3)** — *Proved.* Two-neighbor capacity and predecessor-defect identity on one least positive cycle.
- **[SRNC-R4](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-episode-results.md#srnc-r4)** — *Proved conditional.* Selected upper-113 returns force two off-cycle starts into the same low-band capacity pool.

[Adoption and complete disposition](integer-admissibility/coordination/rounds/sr03/2026-11-18-sr03-CPR1-10-int.md).

### 2026-11-20 SR04 native root alignment

Selected wave-2 mechanisms, consolidated and independently reviewed in wave 3.
No new cycle exclusion, global gap optimum or strong-alignment attainment.

- **[SRRA-R1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r1)** — *Proved.* All-source order under the endpoint-ratio guard and physical canonical cut.
- **[SRRA-R2](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r2)** — *Proved.* Same-prefix root transport, exact native seam and joined history budget.
- **[SRRA-R3](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r3)** — *Proved.* Paid canonical-prefix rejection transfers to a signed root-gap test.
- **[SRRA-R4](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r4)** — *Proved conditional.* Quarter-alignment carrier from the inherited finite recovery premises; no total exclusion.
- **[SRRA-R5](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r5)** — *Proved.* Disjoint forced-odd-pair bound on one actual correction product.
- **[SRRA-R6](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r6)** — *Proved conditional.* Scoped root-gap bound for every native attachment of the specified 80/60 tail.
- **[SRRA-R7](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r7)** — *Proved.* Reciprocal-alignment budget on one contiguous fixed-count phase plateau.
- **[SRRA-R8](integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md#srra-r8)** — *Proved conditional.* Direction of native unit-depth count returns; favorable nonclosure imports SRSM-R6.

[Adoption, review and dispositions](integer-admissibility/coordination/rounds/sr04/2026-11-20-sr04-CPR1-08-int.md).


### 2026-11-20 RD01 rotation-denominator integration

**[RDN-R1–R4 — Rotation codings and common rational denominators](integer-admissibility/direct-exclusion/actual-orbit-packing/results/rotation-denominator-results.md).** Positive
rational shortcut cycles with a primitive at-most-two-interval unit-rotation
parity coding have the determinant-sensitive bound RDN-R4.1 and, with the
stated classical power-separation import, reduced denominator greater than
$2^{n/1643-11}/n^{16}$ at least period $n$. The proof couples discrepancy-based
factor packing with integer repeated-block divisibility. Source-attributed
shortcut transfer; no Paper 173 premise or generic cycle classification.

[Adoption, independent review and closure](integer-admissibility/coordination/rounds/rd01/2026-11-20-rd01-CPR1-04-int.md).

### 2026-12-06 LR03 native root alignment

- **[LRNA-R1](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r1)** — *Proved.* On complete contracting native paths above two, the root share tends uniformly to zero when one indexed visit supplies at least one third of total odd correction. The specified high-minimum shrinking window also qualifies.
- **[LRNA-R2](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r2)** — *Proved.* Sharp binary entrance-height and contracting root-share exponents at fixed run count or fixed dictionary and piece count with the stated periodic exception. Includes the forward reset and final odd-run bounds.
- **[LRNA-R3](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r3)** — *Proved.* At each fixed positive detuning floor, raw-tail decay is equivalent to ordinary convergence on all observations and to absence of nonperiodic divergence under a fixed odd-source multiplicity cap. Includes the ranked-tail consequence.
- **[LRNA-R4](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r4)** — *Proved conditional.* At the limiting exponent a retained high-minimum sequence obeys a common ordered correction bound, has logarithmically many odd visits in the first post-peak window, and unboundedly many changes on the specified longer prefix.
- **[LRNA-R5](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r5)** — *Proved.* High, chronologically separated odd visits have independent prime-valuation vectors on distinct chains, with marginal and bounded-multiplicity applications. A second ordinary contact on a specified connector gives a separate correction charge.

### 2026-12-09 LR03 first landings and alignment

- **[LRNA-R6](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r6)** — *Proved conditional.* In the R4 window a row and prescribed first minimum select at most one normalized entrance. Its row remainder fixes prefix parities and bounds their cost.
- **[LRNA-R7](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r7)** — *Proved.* Low parity-factor complexity gives exponential full-root-share decay under the stated multiplicity guards. Retention forces square-root physical edit distance from mechanical orders.
- **[LRNA-R8](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r8)** — *Proved.* At growing record minima, positive-density terminal suffixes in the marginal window require growing total base-word length at fixed piece count.
- **[LRNA-R9](integer-admissibility/direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r9)** — *Proved.* Sharp ternary residue height at the prescribed minimum with small cofactor, and a separate lower bound at the actual last odd predecessor under R4.
