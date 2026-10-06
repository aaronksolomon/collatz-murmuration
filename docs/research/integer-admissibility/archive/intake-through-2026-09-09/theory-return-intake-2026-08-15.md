# IA Theory-Return Intake Map — 2026-08-15

Status: claim extraction and routing complete; mathematical verification,
promotion, computation, and strategy reconciliation deferred

This intake covers three newly supplied GPT theory returns. It preserves each
source byte-exactly, separates candidate mathematical statements from
reformulations and strategic proposals, and assigns a primary verification
home. Inclusion here records provenance only; it does not establish any claim.

## Sources

| Intake key | Return | Verbatim snapshot | SHA-256 | Primary ledger |
|---|---|---|---|---|
| `CP` | Coprime row exclusion: present position | [snapshot](./order-apery-carry/snapshots/coprime-row-position-20260815.txt) | `dc72a850e4a10e660b6b84fbc88e110013aeca660e58682ecaeab8c4202671b3` | [OAC work](./order-apery-carry/order-apery-carry-work.md) |
| `FR` | Cross-row direction: strongest current push | [snapshot](./cross-row-structure/snapshots/cross-row-farey-return-20260815.txt) | `86971dbed257473f755fd3d5139b3b9744a9370bb34edb8d6884e98a66065e99` | [Cross-row work](./cross-row-structure/cross-row-structure-work.md) |
| `FS` | Shared-factor and legal-core cross-row return | [snapshot](./cross-row-structure/snapshots/cross-row-factor-return-20260815.txt) | `bfb33a3cf0bd41a577d045f8ba128ac6ef75ae39f9b3760eb6c69167f98ccc29` | [Cross-row work](./cross-row-structure/cross-row-structure-work.md) |

The intake keys below are temporary audit labels, not result codes.

## Disposition Vocabulary

- **Candidate theorem:** appears to make a reusable mathematical claim not
  already stated in the located result stack; requires proof and scope audit.
- **Candidate corollary:** plausibly follows from established imports, but the
  dependency chain and constants still require verification.
- **Overlap or reformulation:** substantially recovers an existing theorem or
  obstruction in a new coordinate system; verify before deciding whether any
  residual statement is new.
- **Synthesis:** combines established and candidate constraints into a
  survivor description; not itself a promotion target by default.
- **Proposal:** conjecture, probe, proof target, or strategic recommendation;
  retain in work only until a later strategy reconciliation.

## CP: Fixed-Row Coprime Boundary

Primary home: [Order-Apéry Carry](./order-apery-carry/). Secondary owners are
[Green Envelope and Integer Shadowing](./green-envelope-shadowing/) for
pseudo-orbit drift and [Actual-Orbit Packing](./actual-orbit-packing/) for
parity-prefix and ballot-order consequences.

| Key | Extracted claim | Intake disposition | Existing overlap and verification need |
|---|---|---|---|
| `CP-1` | Every decoded full-zero rung satisfies $S_+(I(L))>\sigma(L)3^u/48$, hence $(j+1)(2^\varepsilon-1)>\sigma(L)/48$. | Candidate theorem | Audit normalization against `OAC-R1`--`OAC-R2`; the cellwise estimate is related to the strict-record loss estimate used in `CCA-R11` but is asserted here for every positive coprime row. |
| `CP-2` | With $\sigma(L)\ge1867$, every hypothetical cycle obeys $j\ge\lfloor1867/[48(2^\varepsilon-1)]\rfloor$. Closest positive rows therefore have $j\ge38$ and cannot occupy the established no-wrap rungs $0$ or $1$. | Candidate corollary | Depends on `CP-1`, `SDP-R18l`, and the exact scope of the OAC no-wrap reduction. The displayed record-row bound $j\ge43{,}282{,}281{,}768{,}545$ is a numerical specialization, not a separate result target. |
| `CP-3` | Neutral-filter descent is equivalent to a second same-row decoded root $x+4m$ whose parity word is delayed below the parent in coefficient-ballot order. | Overlap or reformulation | The ideal-containment and rung steps come from `OAC-R2` and `OAC-R6`; the physical-prefix translation should be checked against `AOP-R41`--`AOP-R43` and rooted-word conventions. |
| `CP-4` | Two distinct roots separated by $4m$ have common parity-prefix length exactly $2+v_2(m)$, and a ballot-delayed descent pair has a fixed first-divergence bit orientation. | Candidate theorem | Elementary two-adic claim, but the exact-length convention and exceptional coincident-word case need audit in AOP notation. |
| `CP-5` | A first-crossing defect $e$ is sent to the full-return displacement residue $[4e2^{-n}]_D$; because the multiplier is a unit, Archimedean smallness of $e$ alone gives no residue smallness. | Candidate corollary | The numerator identity is `GES-R6`; verify the received lift normalization and whether the unit-permutation conclusion is already implicit there. |
| `CP-6` | On closest positive rows, the remaining hypothetical object is an exposed, high-rung, ballot-minimal order-Apéry atom satisfying the imported complexity floors and avoiding every neutral upper filter. | Synthesis | Combines `CP-1`--`CP-5` with `OAC-R2`, `OAC-R5`--`OAC-R6`, `GES-R6`, `SDP-R18l`, and existing complexity results. It should not become a standalone result unless the survivor class is formalized with exact hypotheses. |
| `CP-7` | High-rung atom exclusion, direct legal-kernel avoidance, target-specific actual-orbit anti-concentration, and cross-row forcing are the four proposed exits from the fixed-row boundary. | Proposal | Route only during the later strategy pass. The associated ballot-pair, defect-versus-lift, and rung-decoder computations are unrun proposals. |

## FR: Farey Coupled-Defect Architecture

Primary home: [Cross-Row Structure](./cross-row-structure/). The overlap audit
must compare the seam language with [Adversarial Pseudocycle](./adversarial-pseudocycle/),
[Cap-Tower First Return](./cap-tower-first-return/), and the dense repayment
layer in the current IA state packet before any promotion.

| Key | Extracted claim | Intake disposition | Existing overlap and verification need |
|---|---|---|---|
| `FR-1` | Binary-word affine matrices form a row-graded monoid with the stated numerator and determinant cocycles; closure is integral translation diagonalizability. | Overlap or reformulation | The affine matrix and endpoint content belongs to the established IA/RE spine. Retain only any genuinely new cross-row corollary after audit. |
| `FR-2` | For rows $R=(n,u)$ and $S=(m,v)$ with $\Delta=nv-mu$, $\gcd(D_R,D_S)$ divides $\gcd(2^{|\Delta|}-1,3^{|\Delta|}-1)$. Farey-neighbor and mediant moduli are therefore pairwise coprime. | Candidate corollary | Direct proof is supplied, but `FS-1` gives a stronger exact order-foliation statement from which this should be derived. Do not promote separately until that relationship is fixed. |
| `FR-3` | Every scalar word cocycle with the affine numerator concatenation law is $aD_w+(a+b)\rho(w)$. | Candidate theorem | Short generator proof supplied. Audit the word order convention and coefficient naming against the canonical affine monoid. |
| `FR-4` | No nontrivial additive map transports primitive numerical semimodules between distinct rows, and no nontrivial affine lattice map preserves all positive cell weights up to a row-global monomial. | Candidate theorem pair | The additive-semigroup argument is short; the affine-weight rigidity argument is only sketched and needs a complete hypothesis/classification statement. |
| `FR-5` | Determinant-one Farey phase order gives a strict one-jump ordering $\mathscr Z_0<\cdots<\mathscr Z_{u-1}<2\mathscr Z_0$ and a positive integral gap vector. | Candidate theorem with high overlap risk | Check phase orientation, strictness, integrality, and exact dependency on the upper/lower parent errors. The return identifies the gap vector with the existing dense positive repayment. |
| `FR-6` | Every linear determinant-$d$ Farey stride difference factors through the determinant-one repayment by $X^d-1=(X-1)(1+\cdots+X^{d-1})$. | Candidate corollary or overlap | Verify the quotient-ring orientation and whether the statement is already contained in the Knight boundary/dense repayment factorization. |
| `FR-7` | The top Farey split defines a positive odd seam defect $q=2^{h+1}x-y$ satisfying two exact parent equations; their $2\times2$ matrix has determinant $D$ and Smith form $\operatorname{diag}(1,D)$. | Candidate theorem | Central new Farey packet. Audit all block lengths, numerator orientations, parity, and notation; the symbol $q$ conflicts with established polynomial-coefficient usage and will need replacement before promotion. |
| `FR-8` | The defect lies strictly between the normalized lower- and upper-parent errors, with interval width $2^{h+1}xD/(2^N3^{u_-})$. | Candidate bound theorem | Depends on `FR-7` and the Farey one-jump inequalities. Requires an exact sign audit. |
| `FR-9` | Under $x<2^K$ and the analogous lower-parent bound, the same ordinary integer defect is the least positive representative in two coprime parent moduli. | Candidate theorem | Verify both modulus bounds independently; the lower-parent condition is asserted rather than fully displayed in the return. |
| `FR-10` | On the first surviving record row, the known $x<2^{75}$ envelope makes the common least-representative reduction unconditional for the displayed parent split. | Candidate corollary | Depends on `CCA-R11` and audited `FR-7`--`FR-9`; numerical interval endpoints require exact recomputation. |
| `FR-11` | Appending the missing seam zeros gives $x-q/2^{h+1}$ and is nonintegral because $q$ is odd; legality alone also permits seam height large enough to defeat state-size contraction. | Candidate corollary and boundary statement | The parity-illegal completion identity is a clean local target. The claimed absence of every legality-only contraction needs a precisely quantified counterfamily, not only the maximal-bridge observation. |
| `FR-12` | Child closure can be reorganized as matching two parent least lifts plus reconstructed-state integrality and a narrow Archimedean interval. | Synthesis or exact equivalence | Compare carefully with `APS-R23`, CTF Farey-parent mechanics, and the fixed-row endpoint before calling this a new interface. The coupled-search, parent-reentry, and ancestor-hierarchy computations are proposals only. |

## FS: Shared-Factor And Legal-Core Transport

Primary home: [Cross-Row Structure](./cross-row-structure/). The prime-order
definitions and finite local signatures should be reconciled with
[Prime-Local Coordination](./prime-local-coordination/) and the canonical
Knight-unit glossary, while the semimodule claims import the SDP flat-core
dictionary.

| Key | Extracted claim | Intake disposition | Existing overlap and verification need |
|---|---|---|---|
| `FS-1` | For $M\mid D_R$ and $h_M=\operatorname{ord}_M(\gamma_R)$, a second row $S$ satisfies $M\mid D_S$ exactly when $h_M\mid\Delta(R,S)$. | Candidate theorem | Strongest elementary cross-row arithmetic claim. Verify the canonical unit over arbitrary composite divisors and sign conventions. It should subsume `FR-2`. |
| `FS-2` | The prime-power order spectrum determines $v_p(\gcd(D_R,D_S))$ exactly by the largest $j$ with $h_{p^j}\mid\Delta(R,S)$. | Candidate theorem | Derive carefully from `FS-1`, including the range $j\le v_p(D_R)$ and repeated-prime behavior. |
| `FS-3` | When two primitive rows share $M$, their canonical units satisfy $\gamma_S\equiv\gamma_R^c\pmod M$ for a unit $c\pmod{h_M}$; congruent row coordinates give identical local units. | Candidate theorem | Audit the two Bézout choices, exponent congruences, and proof that $c$ is invertible modulo $h_M$. |
| `FS-4` | For a normalized semimodule $\Delta$, the intrinsic stabilizer $\Sigma(\Delta)=\{a\ge0:\Delta+a\subseteq\Delta\}$ is cofinite; hence the same finite-gap flat core is legal on infinitely many sufficiently large primitive rows. | Candidate theorem | Cofiniteness is elementary. The passage to infinitely many positive coprime row pairs requires a separate lattice-existence lemma and exact normalized-semimodule conventions. |
| `FS-5` | A legal $M$-local flat-core zero transports to infinitely many other coprime rows that share $M$ and the local evaluation point. | Candidate theorem | Depends on `FS-1`, `FS-3`, `FS-4`, and the missing congruence-class primitive-row existence proof. This is the main inherited-zero transport target. |
| `FS-6` | Taking $M=D_R$, a hypothetical cycle core produces infinitely many legal partial zeros carrying the complete old modulus, while new cofactors decide full closure. | Candidate corollary | Does not transport a cycle. Must be stated explicitly as local inherited closure only. |
| `FS-7` | A fixed nontrivial finite-gap core can be fully admissible on only finitely many positive coprime rows, because sufficiently large transports have height one and bounded plateau count, contradicting the imported admissible plateau/complexity floor. | Candidate theorem | Verify the exact Knight-height identification, applicability and quantifiers of the imported plateau theorem, and all exceptional trivial cores. |
| `FS-8` | Combining `FS-5` and `FS-7`, inherited local zeros recur infinitely while full zeros of the fixed core recur only finitely, so fresh cofactors must eventually obstruct every transport family. | Candidate corollary or synthesis | The existential cofactor obstruction follows only after `FS-5` and `FS-7` are proved with compatible domains. It does not identify which factor obstructs. |
| `FS-9` | Low-order factors are recurrent across determinant classes while high-order factors are row-specific; this may explain the observed $5{:}D$ versus large-cofactor separation at $u=191$. | Interpretation | Link to the existing CCA/prime-local finite artifacts during later empirical review. No empirical result is created by the reinterpretation. |
| `FS-10` | For a frozen core $C$, full closure implies $D_S\mid\gcd(\operatorname{Res}(C,2Y^{u'}-1),\operatorname{Res}(C,3Y^{z'}-2))$, reducing the varying-row problem to fixed algebraic roots and exponential-recurrence exponents. | Overlap or reformulation | Check against the existing flat-core resultant identities and split-root contamination results. The fixed-core specialization may be a useful interface even if the divisibility is not new. |
| `FS-11` | Congruence-preserving linear row families retain $M$ and the local core while $D_k$ becomes a binary exponential sequence; eventual fresh-prime detection is proposed. | Exact construction plus proposal | Verify positivity, primitivity, and congruence conditions for the family. The asserted eventual nonvanishing at a fresh prime is conjectural. |
| `FS-12` | Distinct positive rows with identical $D$ satisfy $2^{m-2}\mid(u-v)$ and $2\cdot3^{v-1}\mid(n-m)$ when the smaller exponents meet the stated ordering. | Candidate theorem | Short LTE argument appears available; audit small-exponent exceptions and symmetric statement. |
| `FS-13` | Order-spectrum and frozen-core cofactor probes are proposed to test whether local contacts concentrate at small-order factors and how new cofactors kill transported cores. | Proposal | No computation was run. Route only after theorem audits define exact falsification domains. |

## Cross-Source Deduplication

1. `FS-1` is the primary statement for shared determinant factors. `FR-2`
   should be treated as its small-determinant corollary, not as an independent
   result, unless audit reveals a wider domain.
2. `FR-1` is primarily established affine-monodromy and endpoint material.
   The new cross-row content begins with `FR-2`--`FR-4` and `FR-7`.
3. `FR-5`--`FR-6` explicitly identify their linear Farey transform with the
   existing dense repayment. Their likely value is an overlap theorem or
   elimination lemma, not a new obstruction.
4. `CP-3` is mainly an exact translation of OAC neutral-filter descent into
   ballot language. Its only likely new residue is the rooted physical-prefix
   equivalence and the first-divergence refinement `CP-4`.
5. `CP-5` is downstream of `GES-R6`; verify it as a corollary before opening a
   separate result slot.
6. `FS-10` uses the existing flat-core resultant mechanism with a frozen core.
   The new content, if any, is the cross-row exponential-recurrence setting.

## Verification And Promotion Groups

The following order minimizes dependency churn. It is an intake recommendation,
not a strategy decision.

1. **Group A — elementary fixed-row consequences:** `CP-1`--`CP-5`.
   Verify constants, normalization, and rooted-word conventions; then decide
   between OAC, GES, and AOP promotion homes.
2. **Group B — cross-row arithmetic skeleton:** `FS-1`--`FS-3`, `FS-12`,
   `FR-2`--`FR-4`. Establish the determinant/order and rigidity facts before
   using them in either transport architecture.
3. **Group C — legal-core transport:** `FS-4`--`FS-8`, followed by the
   fixed-core specialization `FS-10`--`FS-11`. This group depends on Group B
   and on an exact semimodule/conductor and primitive-row existence audit.
4. **Group D — Farey coupled defect:** `FR-5`--`FR-12`. First remove overlap
   with dense repayment and APS/CTF seam mechanics; then audit the new defect,
   bounds, least representatives, and record-row specialization.
5. **Group E — computation design:** only after the corresponding theorem
   statement is stable, formalize the adversarial probes in `CP-7`, `FR-12`,
   and `FS-13` with exact falsification targets.
6. **Group F — strategy reconciliation:** compare the surviving verified
   fixed-row, Farey, and shared-factor mechanisms. No directions, debt matrix,
   state packet, priorities, TODO, or navigation file is changed in this pass.

## Intake Boundary

- No claim from these returns has been promoted.
- No results file or result index has been changed.
- No computation has been run or preregistered.
- Secondary workspace links are routing notes, not authorization to append
  duplicate ledger entries.
- Strategic rankings in the returns remain preserved in the snapshots and
  primary work ledgers for the later user-requested reconciliation.
