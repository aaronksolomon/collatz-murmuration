# Cap-Tower First-Return Work

Date opened: 2026-07-27

Status: active append-only theory audit ledger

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
