# Cap-Tower First-Return Work

Date opened: 2026-07-27

Status: closed after Entry 13; continued by
[`cap-tower-first-return-work-02.md`](./cap-tower-first-return-work-02.md)

## Seed Context

IA State Packet 04 is the governing baseline. The canonical families already
supply the cyclic order-$D$ obstruction, legal Green layers, positive dense
repayment, all-radius interval transfer, low-height span circuits, sheet
seams, the four-quantum wall, and exact top-layer peel.

The received theory return proposes that arbitrary-height coprime repayment
is better organized by two objects:

1. the cap tower of dyadically weighted superlevel sources; and
2. a positive first-return circuit obtained by contracting the combined top
   peel between successive top entrances.

The central audit question is whether these constructions give a genuinely
new exact reduction without moving legality or positivity through an abstract
quotient. The byte-exact return is registered under
[`snapshots/`](./snapshots/).

No result is established merely by appearing in the return. Candidate
theorems are promoted only after their notation, hypotheses, proof,
dependencies, and scope are checked against the canonical IA family files.

## Entry 1: Received Return, Initial Audit, And Workspace Decision

**Status: received and preserved 2026-07-27; first mathematical audit
complete, formal promotion pending.**

The byte-exact return has 26,039 bytes and 1,336 lines, with SHA-256
`225506bd5e912d5f6ea163c36f4d2353af1bc8dcc4f24f08374eda3c602e6870`.

The return has a coherent mathematical center not owned by the existing
workspaces: it treats the cap obstruction classes and the top-entrance
first-return contraction as one all-height category. This justifies the
separate `cap-tower-first-return` workspace. The construction imports RT and
CBR consequences through their canonical IA forms rather than extending the
Resonant Transfer workspace itself.

The initial claim disposition is:

1. **Exact obstruction functional — proved but primarily a canonical
   reformulation.** The telescoping identity
   $\Phi(\mathsf A_a^{\mathrm{br}}X)=DX_0$ and the criterion
   $q\in\mathsf A_a^{\mathrm{br}}\mathbb Z^u$ iff
   $D\mid\Phi(q)$ restate the mechanical character and cyclic Smith
   obstruction already present in `IA-R1`--`IA-R2`.
2. **General legal layer deletion — strong new theorem candidate.** Deleting
   a nonempty proper superlevel layer preserves bridge legality and changes
   the dense source from $d$ to $(d+d\mathbf1_{J_h})/2$. Exact obstruction,
   parity, inverse positivity, strict descent, and valuation rigidity all
   check algebraically. A formal proof must retain the coprime positive
   dense-repayment hypotheses.
3. **Cap-tower return criterion — exact.** For
   $S_k=\sum_{r=0}^k2^r\mathbf1_{\{M-L=r\}}$, deletion of height
   $M-k$ is compatible exactly when $D\mid\Phi(S_k)$ for $k<M$.
   The full source $S_M=d$ is obstructively zero but is not itself a legal
   layer deletion.
4. **Primitive minimal-height cap tower — conditional proof debt.** A proper
   cap zero gives a lower-height positive admissible bridge. Before using
   minimal counterexample language, the proof must state why extraction of
   least period remains nontrivial on the same row; this is not supplied
   explicitly in the return.
5. **Universal modular cap windows — exact theorem candidate.** Invertibility
   of the bridge transfer modulo $2^B$ determines the first $B$ repayment
   bits from the top $B$ codistance layers, and forward iteration gives a
   radius-$B$ congruence. This is modular determination, not an Archimedean
   cap bound.
6. **Top absorption characterization — exact corollary.** Pure height
   reduction is possible exactly when the top indicator has zero obstruction
   class. The inverse of the residual peel debt is then strictly negative;
   the former cancellation ambiguity is one explicitly paired cokernel
   class.
7. **Sign localization and first repayment — exact in the binary-increment
   strip.** The combined peel source is negative exactly by $-1$ immediately
   before each top component. Its unique first positive residual is
   $4^r-3^r$ or $2\cdot4^r-3^r$, and the three displayed pin
   factorizations check by coprimality of powers of two and three.
8. **Five closest-row cap types — exact under the `IA-R5` closest-row
   hypotheses.** The absence of `00` and `111` restricts the first repayment
   contraction to the five listed $(A,B,Q)$ types. This is a bounded local
   alphabet, not a global closure theorem.
9. **Positive first-return circuit — strong new theorem candidate.**
   Contracting from one top entrance to the next gives positive sources
   $Q_j$, preserves total dyadic and ternary products, and yields exact
   adjacent pins and the multiplicative closure identity. The bound
   $Q_j/B_j\ge1/9$ is correct. The return's phrase “exact positive span-area
   budget” must be narrowed to this proved logarithmic/product identity unless
   the additive `IA-R5` weighted budget is separately derived.
10. **Height–rank duality — exact theorem candidate.** If $C_h$ is the number
    of temporal components of $J_h$, then
    $\sum_hC_h=\operatorname{rise}(L)\le z$, so
    $C_M+M\le z+1$ and $\min_hC_h\le z/M$. This is temporal component rank,
    not ordinary Knight interval rank.
11. **Primitive first-return exclusion — conjectural.** Neither the universal
    proper cap zero nor the nonexistence of a primitive legal cap tower with a
    closing positive first-return circuit is proved.
12. **Prefix-weighted noncoprime energy — exact inequality with a conditional
    graph interpretation.** Divisibility
    $2^{b_s}\mid c_s^{\mathrm{sh}}$ strengthens the work wall by the weighted
    average of $2^{b_s}$. Its use as a lifted-cylinder graph exclusion still
    requires an exact edge annotation and cycle argument.

The immediate recording order is proof audit before strategy:

1. formalize layer deletion, cap congruences, top sign localization, local cap
   contraction, first-return positivity, and height–rank duality;
2. separate canonical reformulations from new `CTF-R*` results;
3. record primitive cap zero and primitive first-return exclusion as
   conjectures only;
4. create a results file and theory-index entries only after the formal audit;
5. defer computation and any directions-file update to a later explicit
   decision.

## Entry 2: Formal Proof Audit And First Results Promotion

**Status: completed 2026-07-27.**

The return has been audited against the canonical result families and symbol
glossary. The exact cyclic obstruction is an imported `IA-R1`--`IA-R2`
criterion rather than a new theorem. The passing new material is promoted in
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md) as:

1. `CTF-R1`, exact legal cap descent, strict positive repayment descent,
   valuation rigidity, and modular cap determination;
2. `CTF-R2`, binary-strip top-peel sign localization and the three canonical
   cap pin factorizations;
3. `CTF-R3`, the all-height positive first-return circuit and temporal
   height--rank duality; and
4. `CTF-R4`, prefix-weighted noncoprime sheet energy.

The audit makes four scope corrections. Proper-cap nonvanishing is proved only
for a fixed coprime nontrivial row under minimal bridge height and the
established height-zero exclusion. The five local cap types require a row
independently known to be closest with $u\ge67$; they do not prove that a
general high-height row is closest. First-return closure is multiplicative and
logarithmic, not the additive `IA-R5` span--area identity. Height--rank
duality counts temporal superlevel components rather than ordinary Knight
intervals.

The received glyphs were normalized without expanding the global glossary.
In particular, $S_k$, $d$, $U$, $J_h$, $p_i$, $r$, $Q_i$, and $C_h$ were
replaced by typed canonical or family-local notation. The persistent new
family-local objects are only $\operatorname{Cap}_k(L)$ and
$\operatorname{comp}_{\mathrm{temp}}(h)$.

The universal proper-cap descent implication and the nonexistence of a closing
cap-primitive positive first-return circuit remain `CTF-C1` and `CTF-C2`,
respectively. “Cap-primitive” means that no proper cap class vanishes; it is a
minimal-height normal form, not ordinary least-period word primitivity. No
computation, strategy reconciliation, or canonical directions update is part
of this entry.

The tack has genuinely stronger exclusion potential, but not yet a closure
theorem. Its gain is structural: arbitrary height now yields an exact nested
obstruction sequence and a positive circuit whose rank obeys
$m_{\mathrm{top}}+H\le z+1$. Thus increasing height forces reduced temporal
rank, while increasing top rank forces many first-return pins. This is the
first audited interface that places vertical cap descent, horizontal circuit
contraction, and the boundary budget in one exact framework.

Three gaps prevent a stronger conclusion. The positive circuit identity still
allows large entrance values $x_i$; the five-edge alphabet is available only
after an independent closest-row theorem; and low temporal component rank
does not automatically give low ordinary Knight interval rank. On the
noncoprime side, weighted energy becomes stronger exclusion only after a
depth-to-divisibility theorem. The framework therefore sharpens the possible
wall and supplies concrete elimination interfaces, but the primitive
cap/circuit incompatibility remains the essential geometric-arithmetic debt.

## Entry 3: Counterexample-Oriented Cap And First-Return Probes

**Status: completed 2026-07-27.**

After correcting the direction of `CTF-C1`, two exact probes were run under
the repository streaming and detached-session rules. The factual multi-run
summary is
[`ctf_counterexample_probes_20260727_summary.md`](../../../../working_data/cap_tower_first_return/ctf_counterexample_probes_20260727_summary.md),
and durable program-shaping findings are promoted in
[`cap-tower-first-return-emp-results.md`](./cap-tower-first-return-emp-results.md).

The complete legal languages on ten coprime rows from $(5,3)$ through
$(29,18)$ contain $1{,}552{,}622$ nonzero bridges and $5{,}347{,}050$ proper
cap tests. No proper or full cap residue vanishes. Thus all enumerated bridges
are cap-primitive, but no bridge satisfies the full-zero antecedent of
`CTF-C1`; the conjecture is not directly tested. The absence of every proper
zero shows that universal descent, if true, must use full admissibility
essentially rather than follow from legality alone.

The exact positive first-return graph on
$1\le x\le2{,}000{,}000$ and $1\le\ell\le16$ has $777{,}777$ retained
integral edges from $472{,}222$ source states and no directed cycle. This
finite result is stronger than a closest-five-type search because it includes
all three cap families at every displayed depth without imposing bridge
geometry. It makes global arithmetic acyclicity of the cap-edge graph the
most sharply supported immediate theory target, while leaving states above
the bound and paths that exit the box open.

A stronger follow-on retained the complete nonnegative tails between top
entrances. The complete small-row languages contain $2{,}390{,}970$ full-arc
occurrences and $1{,}080{,}226$ distinct arc types. Freely mixing those types
on the same state box gives $1{,}031{,}982$ integral edges and no directed
cycle. Since free mixing relaxes rowwise legal assembly, this is the highest
value finite result of the round. It points specifically toward an arithmetic
ranking or descent that survives arbitrary nonnegative first-return tails.

The raw round was compacted from approximately 402 MB to 47 MB. Nonredundant
CSV data are retained losslessly as `.csv.gz`; the preliminary height-four
record table was discarded because the complete all-height census strictly
supersedes it. Future CTF enlargements should estimate output size before
launch and prefer compressed witness/certificate data over duplicating every
legal-language row.

## Entry 4: State-Unbounded Low-Rank Full-Arc Exclusion

**Status: completed 2026-07-27.**

The strongest bounded finding from Entry 3 was sharpened without enlarging
the state box or arc catalog. The exact probe
`tools/probe_ctf_unbounded_low_rank.py` consumed the compressed CTF-E3 catalog,
grouped its $1{,}080{,}226$ full-arc types into $24$ multiplier groups, and
tested every rank-one type and all $576$ ordered rank-two group pairs by exact
determinant divisibility. Of those pairs, $475$ have positive cycle
determinant. No rank-one or ordered rank-two positive integral circuit exists
at any state size.

This is a tower-derived but horizontal result. Every input arc comes from an
exact legal cap tower, and CTF-R3's
$m_{\mathrm{top}}+\operatorname{ht}(L)\le z+1$ makes low first-return rank
especially relevant to high towers. The result therefore supports a
state-independent arithmetic obstruction to low-rank tower closure, even
after arcs are freely mixed across rows and towers. It does not test the
vertical CTF-C1 implication: the CTF-E1 catalog still contains no full-zero
tower, so no antecedent instance exists.

The factual run is recorded in
[`ctf_unbounded_low_rank_20260727_summary.md`](../../../../working_data/cap_tower_first_return/ctf_unbounded_low_rank_20260727_summary.md)
and promoted as CTF-E4 in
[`cap-tower-first-return-emp-results.md`](./cap-tower-first-return-emp-results.md).
The run writes only a compact group-pair table, checkpoints, logs, and bounded
witnesses; it adds no state graph or source-pair table.

## Entry 5: Wall Assessment Theory Return And Initial Audit

**Status: received, preserved, and initially audited 2026-07-27; no theorem
promotion or new probe.**

The second theory return is preserved byte-exact as
[`cap-tower-wall-assessment-theory-return-2026-07-27.txt`](./snapshots/cap-tower-wall-assessment-theory-return-2026-07-27.txt).
It has $19{,}129$ bytes, $952$ lines, and SHA-256
`3d1f5365ab4d5a88778c2babe9ce579007d80c5df5c4494a6b3caf2a6226f008`.

The return reorganizes the proposed closure program around the canonical
cylinder wall, prefix locking, loss-target nonattainment, and an
adjacent-minimum reduction for arbitrary-rank first-return circuits. The
claim-by-claim disposition is recorded in
[`cap-tower-wall-assessment-proof-audit.md`](./cap-tower-wall-assessment-proof-audit.md).

The foundational wall identity is an exact and useful cap-layer presentation,
but its displacement is already the selected-root normalized closure error
$\mathfrak e_0$, its mechanical numerator is
$\rho_{\mathrm{mech}}(n,u)$, and its loss is
$\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)$. It is therefore a canonical
reformulation rather than a new obstruction coordinate.

Prefix monotonicity, adaptive locking, the exact analytic wall window, and the
global-minimum adjacent-pair condition survive as theorem candidates. Prefix
promotion first requires an exact physical-prefix-to-forced-cell definition.
The adjacent-minimum theorem is fixed-row and uses actual incident arcs; the
$475$ positive-determinant group pairs from CTF-E4 count rank-two product
determinants and are not the required incoming-edge population.

Bounded-window cap-loss nonattainment and the universal nonnegative
reduced-block wall remain conjectural. The reduced-block seam sum is an
imported reformulation whose proposed equality consequence still requires a
formal maximum-root, cylinder-uniqueness, and proper-power audit.

The symbol extension is recorded in
[`cap-tower-first-return-symbol-audit.md`](./cap-tower-first-return-symbol-audit.md).
The received $R/H$, $W$, $\rho_\star$, $\Delta$, $\Lambda_M$, and
$\kappa_{\mathrm{wall}}$ notation is not promoted. No canonical directions,
debt matrix, state packet, or strategy summary is changed by this entry.

## Entry 6: Post-Packet-06 Strategy Reconciliation And IA-05 Handoff

**Status: completed 2026-07-27; strategy change, not a theorem promotion.**

The user requested a broad program evaluation after the completed State
Packet 06 review and accepted its central diagnosis: IA has a mature
obstruction and reduction calculus, but lacks a legal-positive transverse
closure theorem. The received and repository-proved coordinate systems do
not need another formal equivalence; they need a coercive extraction,
rigidity, or descent statement preserving positivity, endpoint order, cap
normalization, and bridge realizability.

The dated synthesis is preserved in
[`ia-post-packet-06-strategy-reconciliation-2026-07-27.md`](../snapshots/ia-post-packet-06-strategy-reconciliation-2026-07-27.md),
and the active working epoch is
[`IA Directions 05`](../directions/ia-directions-05.md).

The lead coprime route is now:

```math
\begin{aligned}
\text{least-height admissible bridge}
&\xRightarrow{\mathrm{CTF\text{-}R1a}}
\text{cap-primitive tower}\\
&\xRightarrow{\mathrm{CTF\text{-}R2,\ \mathrm{CTF\text{-}R3}}
\text{positive first-return circuit}\\
&\xRightarrow{\mathrm{CTF\text{-}C2}}
\bot.
\end{aligned}
```

CTF-C2, or an equivalent arbitrary-rank same-bridge acyclicity theorem, is
the lead open implication. RT-R10 interval transfer and RT-R15 peel-debt
control are its companion analytic mechanisms. CTF-C1 remains a valid
alternate vertical-descent theorem, but CTF-E1 does not test it because the
finite population contains no full obstruction zero. The IA-R3.28/RT-R14
lifted-cylinder map remains the separate exact noncoprime closure branch.

The strategy retains the phrase **pre-operator wall** only as a heuristic of
antecedent attrition. For exact predicates,

```math
\Omega_0=\Omega,
\qquad
\Omega_j=\{x\in\Omega_{j-1}:P_j(x)\},
```

the observed wall condition is

```math
|\Omega_{j-1}|>0,
\qquad
|\Omega_j|=0.
```

This does not support a downstream implication on $\Omega_j$, which is then
vacuous. It may identify a stronger upstream theorem only after a proved
coverage map and necessity predicate connect the filtration to hypothetical
admissibility. This heuristic is distinct from the selected-root normalized
closure error $\mathfrak e_0(L)$; the wall-assessment alias
$W(L)=r(L)-h(L)=\mathfrak e_0(L)$ remains theorem-local.

The next substantial theory request must be self-contained and centered on
arbitrary-rank same-bridge first-return exclusion. It must include
CTF-R1a--CTF-R3, CTF-N1, the exact CTF-E2--CTF-E4 evidence boundaries, and
the RT-R10 interval hull. The requested output is an exact ranking or
acyclicity proof, or a sharply stated minimal obstruction to one. No new
probe is authorized until that return supplies a theorem predicate and
falsification witness.

## Entry 7: IA-05 Local Theory Push And External Handoff

**Status: local noncomputational round completed 2026-07-27; external
high-reasoning packet prepared for manual launch but not launched by Codex.**

Three independent local theory passes examined cap-tower first return,
top-peel/interval transfer, and transverse plus noncoprime extraction. Their
audited synthesis is
[`ia05_local_theory_audit.md`](../../../../working_data/ia05_theory_push_20260727/ia05_local_theory_audit.md).
The self-contained external input and manual run instructions are in
[`ia05_theory_push_summary.md`](../../../../working_data/ia05_theory_push_20260727/ia05_theory_push_summary.md).
No computation or data generation was performed.

Five exact results were promoted after sign, scope, and overlap checks:

1. **CTF-R1d** combines CTF-R1a with CTF-R1c. A minimal-height candidate has
   nonzero top-cap class, so neither $v^-$ nor $b^{\mathrm{top}}$ is
   separately integrally repayable; only their coupled source has the peeled
   solution $\eta'$. Pure top absorption is unavailable on the branch that
   must be excluded.
2. **CTF-R3a** extends the audited adjacent-minimum condition to every
   backward and forward block. At a global minimum, all backward blocks are
   dyadic-supercritical and give exact lower bounds and ternary pins; every
   supercritical forward block gives an upper bound and dyadic pin. The two
   sides determine one same-bridge CRT class.
3. **CTF-R3b** uses the positive mechanical eigenfunctional to bound every
   entrance amplitude by

   ```math
   Y_{n,u,H}
   =
   \frac{2^{H-1}}
   {3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1)}.
   ```

   Hence the first-return rank is bounded by twice an explicit radius, or
   every entrance is pinned by a proper same-bridge window. The same bound
   controls the first positive-repayment distance.
4. **RE-R4a** proves that the unaugmented modular relation lattice has no
   multi-support support-minimal relation. Ordinary circuits collapse to
   axes; only boxed Graver, positive Hilbert, or a future decorated-path
   language can carry nontrivial transverse information.
5. **RT-R14a** proves that the lift coordinate is nonincreasing on every
   lifted-cylinder edge and constant on every directed cycle. Each
   noncoprime cycle lies in one dyadic slab and reduces to a fixed-lift scalar
   map $F_{\bar k}(R)=H-D_0\bar k$. Fixed points are constant-block proper
   powers; only higher cycles within a fixed layer remain.

The repeated-full-lap RT-R10 certificate for the debt-free response was
proved but not promoted as closure. It detects nonintegrality at an explicit
row- and height-dependent radius, yet it is a global restatement of the
existing cokernel obstruction and says nothing against the actual coupled
peeled solution. Likewise, every abstract positive affine first-return
system with $\prod A_i>\prod B_i$ has a unique positive real circuit, so
Archimedean positivity, product imbalance, and logarithmic closure alone
cannot prove CTF-C2.

The strongest remaining coprime target is now a precise connector:

```math
[\operatorname{Cap}_k(L)]\ne0
\quad(k<H)
\Longrightarrow
\text{a restriction on an extremal CTF-R3a block source or CRT class}.
```

Combined with CTF-R3b, the desired conclusion is a proper controlled-radius
interval--CRT nonintersection, or a reduction to bounded first-return rank.
This is where vertical cap primitivity must constrain horizontal
first-return geometry. The isolated noncoprime target is a within-layer
ranking for $F_{\bar k}$, with
$W(K)\ge-D_0\bar k$ the first exact sufficient predicate.

One returned draft reversed the before/after coefficient products in block
composition. The promoted CTF-R3a formula uses the audited orientation

```math
q_{[p,q)}
=
\sum_{j=p}^{q-1}
\left(\prod_{\ell=p}^{j-1}A_\ell\right)
q_j
\left(\prod_{\ell=j+1}^{q-1}B_\ell\right).
```

The full-lap extremal specialization is also recorded explicitly as
tautological rather than counted as a short-radius exclusion. The phase bound
$x_i<2^n$ is retained only in the IA-R2.43 $n\ge505$ cycle scope.

This entry changes the governing results files and theory result index only.
It does not reconcile IA Directions 05, the canonical conjecture registry,
the active debt table, a state packet, or navigation. In a future explicit
reconciliation, IA-CJ7 should retire ordinary circuit extraction, IA-CJ4
should import the fixed-lift reduction, and the peel debt should be stated as
necessarily coupled on the minimal-height branch.

## Entry 8: Direct GPT Pro Handoff Workflow Correction

**Status: completed 2026-07-27; workflow correction only.**

The user clarified that the intended external theory workflow is direct
submission of a copy-ready prompt to GPT Pro, not execution of a local shell
runner. The `tnh-gen` workflow is currently deprecated and may be reactivated
only by an explicit later request.

The current prompt is now
[`ia05-legal-positive-closure-theory-prompt-2026-07-27.md`](./prompts/ia05-legal-positive-closure-theory-prompt-2026-07-27.md).
It is usable either as a standalone focused packet or after
[`ia-state-packet-06.md`](../state-packets/ia-state-packet-06.md) for broader
historical context. The prompt declares that its explicit CTF-R1d,
CTF-R3a, CTF-R3b, RE-R4a, and RT-R14a updates are later than Packet 06.

The obsolete IA-05 shell runner was removed, and its command-oriented summary
was replaced by a relocation note. No external model was invoked and no
external theory return is recorded by this entry. The mathematical audit and
promotions in Entry 7 are unchanged.

`AGENTS.md` now makes user-run GPT Pro prompts under workspace-local
`prompts/` directories the default, distinguishes file preparation from
actual execution, and marks `tnh-gen` dormant.

## Entry 9: State-Packet Companion Prompt Simplification

**Status: completed 2026-07-27; workflow refinement only.**

The external theory prompt was simplified on the understanding that State
Packet 06 will always be supplied first. The current prompt is
[`positive-closure-2026-07-27.md`](./prompts/positive-closure-2026-07-27.md).
It contains only the five proved post-Packet updates recorded in Entry 7 and
one open-ended task paragraph. The redundant standalone definitions,
derivations, empirical boundary, and output-format constraints were removed.
Simple calculations and small tests remain permitted; only complex
computation and large-scale search are excluded.

## Entry 10: GPT Pro Positive-Closure Return And Audit

**Status: completed 2026-07-28; selected claims promoted, proposed directions
retained without strategy reconciliation.**

The user supplied the GPT Pro return requested in Entry 9. Its byte-exact
snapshot is
[`positive-closure-theory-return-2026-07-28.txt`](./snapshots/positive-closure-theory-return-2026-07-28.txt),
with SHA-256 digest
`010bdd5608d1b8ac5733ce3a329c62b46b399fbdfbc028b312487df3ac1c160e`.
The claim-by-claim and symbol audit is
[`positive_closure_theory_audit_20260728.md`](../../../../working_data/ia05_theory_push_20260727/positive_closure_theory_audit_20260728.md).

Three theorem packages survived audit:

1. **RT-R16** proves the reduced mechanical maximum principle

   ```math
   \max_s\widehat R_s
   \le
   m_{\mathrm{mech}}(n_0,u_0)
   ```

   for every fully glued positive reduced-block tuple. With IA-R7.3 and the
   imported basin below $2^{71}$, this excludes nontrivial noncoprime cycles
   for

   ```math
   n_0\le114{,}208{,}327{,}603.
   ```

   In a fixed-lift layer, RT-R16 also identifies scalar entrance displacement
   with the RT-R9 sheet potential, gives a positive headroom smoothing
   formula, strengthens defect oscillation as a function of cycle length,
   and supplies block-free necessary row conditions. The received
   `RT-R15a`--`RT-R15d` labels were replaced because RT-R15 already denotes
   the positive top-layer peel.
2. **CTF-R3c** proves $x_{\min}\ge155$ in the conditional CTF-R2a five-arc
   language by exact odd endpoint CRT and a successor obstruction.
3. **CTF-R5** decomposes the canonical dense repayment at a digit depth
   selected from $Y_{n,u,H}$. The high-digit recurrence has carry alphabet
   $\{-3,\ldots,3\}$, every top-to-top interval has zero high-digit boundary,
   and its nonnegative state decomposes into ordered primitive excursions
   with forced departure carry $2$ and return carry $-3$.

The small exact checks in the return were independently reproduced: the 205
coprime reduced rows with $0<z_0<u_0$ and $n_0\le71$ have

```math
\max
\frac{m_{\mathrm{mech}}(n_0,u_0)}{2^{n_0}}
=
\frac{23}{160}
```

at $(5,3)$; the mechanical numerators at $(13,8)$ and $(27,17)$ are
$14{,}501$ and $548{,}440{,}271$; and the six CTF minimum CRT classes and
their three sub-$155$ candidates agree with the return. These checks support
displayed exact examples and were not promoted as a separate computational
result.

The audit did **not** promote the interpretation of CTF-R5 as a
legality-preserving Graver inverse. Excursion decomposition occurs inside one
existing legal solution, but removing an excursion is not known to preserve
the low-digit cap equation, canonical rooting, cap primitivity, or
admissibility. The claimed identification of positive-semigroup
indecomposables with the relevant continued-fraction boundary also lacked a
complete definition and proof.

The hard edge exposed by this round is branch-specific:

```math
\begin{array}{c|c}
\text{noncoprime}
&
\text{no all-row comparison between legal defect supply and the
RT-R16 required oscillation}
\\
\text{coprime}
&
\text{no contraction, removal, or ranking of a bounded-carry excursion
that preserves the full cap/legal image}
\end{array}
```

Thus the return improves scale control on the noncoprime branch and gives a
more faithful ordered coordinate on the coprime branch, but proves neither
all-row fixed-lift exclusion nor CTF-C2.

The highest-value follow-up questions are:

1. whether RT-R16.6 becomes universally inconsistent after an exact all-row
   upper bound on legal defect oscillation, or whether an asymptotic scalar
   survivor family exists;
2. whether CTF-R5 primitive excursions admit a cap-compatible removal or a
   counterexample to every such removal;
3. whether the seven-symbol carry alphabet yields a length or state bound
   independent of the scale-dependent digit depth; and
4. whether the actual closest-row language makes the CTF-R3c symbolic CRT
   tree finite or empty.

This entry updates the RT and CTF results files and the theorem index only.
It does not update IA Directions 05, canonical conjectures, debts, State
Packet 06, root TODOs, or broader navigation.

## Entry 11: Post-Return Exact Probe Round

**Status: completed 2026-07-28; exact finite probes recorded without results
promotion or strategy reconciliation.**

Three streaming, detached-ready probes were implemented with focused tests:
same-bridge CTF-R3a CRT windows, local CTF-R5 digit excursions, and the
block-free RT-R16 scalar sieve. The commands, raw artifacts, arithmetic
predicates, and boundaries are consolidated in
[`ctf_post_return_probe_round_20260728.md`](../../../../working_data/cap_tower_first_return/ctf_post_return_probe_round_20260728.md).

On all $1{,}552{,}622$ bridges in CTF-E1's existing exact census, the CRT
probe tested $618{,}879$ candidate roots: $444{,}326$ were excluded by a
proper same-bridge window and the remaining $174{,}553$ were
terminal-crossing. No proper finite CRT intersection survived. This panel
contains no CTF-R2a closest-row row or wholly five-arc contracted bridge, so
it isolates the terminal-crossing boundary but does not discharge the
closest-row symbolic-tree question.

At the declared depths $B=H+2,H+3$, the local CTF-R5 probe retained
$922{,}462$ exact bounded-carry paths and $3{,}167$ primitive excursions.
Every excursion was elementary:

```math
(Z_t)=(0,1,0),
\qquad
(q_t)=(2,-3).
```

This excludes non-elementary excursions only in the displayed finite local
relaxation; it does not supply global dense repayment or a cap-compatible
removal. Finally, the RT-R16 calibration rejected every fixed lift on twelve
small reduced rows but retained the scalar candidate
$(n_0,u_0,\bar k,p)=(46,29,0,31)$. That witness confirms that the block-free
necessary inequalities alone do not furnish universal row closure.

## Entry 12: Canonical Digit-Wall Collapse and Adaptive-Scale Probe Round

**Status: completed 2026-07-28; corrected proved result and exact finite
diagnostics recorded without strategy reconciliation.**

The received rigidity return is preserved byte-exactly as
[`ctf-r5-rigidity-theory-return-2026-07-28.txt`](./snapshots/ctf-r5-rigidity-theory-return-2026-07-28.txt),
with SHA-256 digest
`a20b19408bd7bb8777701cfd81f84e61325a207365db0d586006cb2709216cf3`.
Its claim audit and symbol reconciliation are
[`ctf_r5_rigidity_theory_audit_20260728.md`](../../../../working_data/cap_tower_first_return/ctf_r5_rigidity_theory_audit_20260728.md).

The decisive deduction is a correction to Entry 10's CTF-R5 interpretation.
CTF-R3b already proves

```math
0<\eta_t\le2Y_{n,u,H}
\qquad\text{for every }t.
```

Since

```math
B_{\mathrm{dig}}
=
1+\left\lfloor\log_2(2Y_{n,u,H})\right\rfloor,
```

the canonical-depth high digit and carry are identically zero. CTF-R5's
ordered-excursion alternative is therefore empty at that depth. CTF-R5a
records the resulting exact wall predicate

```math
D\mid\operatorname{Char}_a(v^{\mathrm{temp}}(L))
\iff
\operatorname{Debt}_{B_{\mathrm{dig}}}(L)=0
```

and proves that a common low-digit code above two profile heights determines
the canonical profile. The received fixed-code rigidity and entrance-wall
claims are correct, but the latter has empty antecedent at the canonical
depth.

The received $(011;2,1,-3)$ atom is an exact local affine-lattice
countermodel to fixed-code contraction, not an actual CTF-R5 excursion. Its
displayed internal states exceed the global CTF-R3b bound; its bridge also
has nonzero full obstruction and lies outside the CTF-R2a $u\ge67$ scope.

CTF-R5b repairs the coordinate at the actual top-adaptive depth

```math
B_{\mathrm{top}}
=
1+\left\lfloor
\log_2\max\{2^H,\max_i\eta_{t_i^{\mathrm{top}}}\}
\right\rfloor.
```

This retains zero top boundaries and the seven-symbol carry alphabet without
forcing the whole high digit to vanish. It becomes nontrivial only under an
entrance-to-interior dyadic overshoot and still supplies no fixed-code
descent.

The exact finite follow-up is consolidated in
[`ctf_scale_exchange_probe_round_20260728.md`](../../../../working_data/cap_tower_first_return/ctf_scale_exchange_probe_round_20260728.md).
On all $1{,}552{,}622$ bridges in CTF-E1's census, $339{,}136$ globally
glued rational responses overshot their top-adaptive scale. They contained
$1{,}198{,}812$ primitive excursions, including $11{,}800$ non-elementary
ones and six decorated $011$ atoms. Thus legality, positive rational gluing,
and adaptive scaling do not themselves eliminate the overshoot branch.
Every witness remained outside the integral zero-obstruction class.

The exact obstruction-class incidence audit found $1{,}541{,}084$ classes,
of which $1{,}529{,}673$ were singletons. Only $10{,}543$ profiles had a
lower positive-height representative in the same class; the zero class was
empty. The finite theorem track therefore remains untested, while the
surrounding language shows that class-preserving height exchanges are sparse
and typically broad-support.

The surviving hard edge is a code-changing, full-modulus source exchange on
the zero obstruction class, or a different direct exclusion of that class.
Canonical-depth atom classification cannot supply it. This entry updates the
CTF results, theorem index, workspace navigation, and the two factual probe
summaries only. It does not update IA Directions 05, State Packet 06,
canonical debts, root TODOs, or broader strategy documents.

**Recording note.** The two complete finite panels were also promoted as
CTF-E5 and CTF-E6 in the empirical-results file; no additional computation
or strategy reconciliation was performed.

## Entry 13: Geometry-And-Mechanics Research Proposal

**Status: completed 2026-07-28; standalone mechanism-first proposal recorded
without canonical strategy reconciliation or probe launch.**

The user redirected the next CTF phase from immediate closure or exclusion
toward the full geometry and mechanics, with the zero obstruction class
retained as one distinguished diagnostic fiber. The resulting proposal is
[`ctf-geometry-mechanics-proposal-2026-07-28.md`](./ctf-geometry-mechanics-proposal-2026-07-28.md).

The review distinguishes three scopes. Over $\mathbb Q$, every positive legal
source has a unique positive rational response and the cokernel obstruction
disappears. In the unrestricted positive integral source lattice, the zero
fiber is abundant; if $o_A(v)$ is the additive order of the document-local
class $\operatorname{cl}_A(v)$, then $o_A(v)v$ has positive integral
repayment. The open intersection is with the
canonically normalized legal dyadic sources. CTF-E1 contains no such
positive-height specimen, while the known $(2,1)$ cycle remains the
$D=1$, height-zero boundary calibration.

The proposal's leading working mechanism is the modular digit-debt ladder.
With $P_0=0$, $Q_0^{\mathrm{mod}}=v$, and
$b_B=[Q_B^{\mathrm{mod}}]_2$,

```math
P_{B+1}=P_B+2^Bb_B,
\qquad
Q_{B+1}^{\mathrm{mod}}
=
\frac{
Q_B^{\mathrm{mod}}-\mathsf A_a^{\mathrm{br}}b_B
}{2}.
```

Here $P_B=\operatorname{Code}_B(L)$,
$Q_B^{\mathrm{mod}}=\operatorname{Debt}_B(L)$, and
$Q_1^{\mathrm{mod}}=q^{\mathrm{peel}}$. Above the profile height,
$Q_B^{\mathrm{mod}}$ lies in the CTF seven-symbol alphabet; its cokernel
class is $2^{-B}\operatorname{cl}_A(v)$, where $2^{-B}$ means
multiplication by the inverse of $2^B$ in the odd-order cokernel. On the
positive legal-source locus, zero obstruction is equivalent to eventual
absorption at
$Q_B^{\mathrm{mod}}=0$.

The Archimedean carry

```math
\mathsf A_a^{\mathrm{br}}
\left\lfloor
\frac{(\mathsf A_a^{\mathrm{br}})^{-1}v}{2^B}
\right\rfloor
```

follows the same scale map but always terminates. It agrees with the modular
debt at one, equivalently every, scale exactly when the rational repayment is
integral. This makes integer admissibility a synchronization condition
between two full dynamics and places the CTF-E5 rational excursions in the
Archimedean orbit rather than the modular zero-class orbit.

A read-only aggregation of the existing CTF-E6 class database gives
$11{,}286$ classes of size two, $123$ of size three, and two of size four,
for exactly $11{,}667$ unordered within-class pairs. The proposal therefore
prioritizes a staged mechanics atlas, full positive-height pair anatomy,
cap-deletion and charged legal-edit dynamics, interval-holonomy motifs, and
reverse terminating-basin analysis before any renewed closure assessment.

The digit-debt and synchronization identities are working exact deductions,
not yet stable `CTF-R*` results. They require a separate proof/scope audit
before results-file or theory-index promotion. That audit must also repair
the harmless determinant-orientation shorthand in CTF-R1b: for the displayed
bridge operator,
$\det\mathsf A_a^{\mathrm{br}}=(-1)^{u-1}(2^n-3^u)$, while all cited
invertibility and cokernel arguments use its magnitude $D$. No probe,
canonical directions update, state-packet update, debt-table update, or
root-TODO update is part of this entry.
