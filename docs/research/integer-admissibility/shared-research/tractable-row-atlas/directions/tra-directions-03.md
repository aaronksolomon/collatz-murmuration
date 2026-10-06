# TRA-03 — Ambiguity, Windows And Coverage

Date: 2026-09-06

Status: frozen; superseded by [TRA-04](./tra-directions-04.md) on 2026-09-07.
Historical local exploratory direction; user-adopted reconciliation.
Supersedes [TRA-02](./tra-directions-02.md). Design only: no new computation
is authorized by this document.

Compute companion: [TRA03-CDIR-03](../compute-directions/TRA03-CDIR-03.md).
Record: [work ledger](../tractable-row-atlas-work.md).
Imports: [root carriers](../tra-sync-results.md),
[cut/adversary theory](../tra-results.md),
[relative response](../../relative-response/relative-response-results.md).
Supporting evidence: [finite report](../compute-returns/TRA-finite-01.md).

## 1. Question And Retained Scope

Can legal ambiguity avoid every available local state contradiction, or
does a permitted observation expose a contradiction before its accumulated
transcript reconstructs the necklace or canonical phase?

The working expectation is near-worst-case resistance: useful local
constraints with difficult exceptions, coverage and composition. It is not
a prediction that every test nearly fails. Worst-case witnesses remain the
first design target; both strong closure and complete non-firing are live.

```math
n=u+z,\qquad 0<z<u,\qquad \gcd(u,z)=1,\qquad D=2^n-3^u>1.
```

The closure target is absence of legal canonical bridges $L$ with
$D\mid\rho(w(L))$, where $w(L)$ is their rooted parity word and $\rho$
its translation numerator. The primary discovery domain is small residual
rows where the root mass-hull test does not exclude zero. Prime determinants,
wrapped mass ranges and actual-cycle windows remain distinct hard strata;
their simultaneous occurrence must be checked, not inferred from row size.
Easy root-excluded rows are controls, not substitutes for a missing hard
stratum. No infinite prime supply is assumed or proved.

The wider atlas remains available: all target fibers and multiplicities,
legal Hasse transitions, RLL and return dynamics, cut classes and games,
and same-necklace rerooting. Additional census work must answer a named
discriminator below. The response and adversary lanes remain explicit
secondary directions, not discarded alternatives.

## 2. Exact Imports And Present Gap

- **Proved, TRA-S1:** for the exact common-type two-edge observation,
  the physical carrier is
  $\mathcal C=\{QH:|H|=h,\ |H|_1=b,\ \rho(H)\equiv c\pmod{3^U}\}$.
  Here $Q$ is the decoded prefix, $H$ the omitted suffix, $h,b$ its length
  and weight, $c$ the observed residue, and $U=u-A$, with $A$ the weight
  of the common first-critical prefix of length $k$.
  Properness requires multiple necklaces and multiple canonical phases,
  and the omitted arc length satisfies $\ell>k+U\ge u$.
- **Proved, TRA-S2/S5:** the observed arc equations and residues give one
  integer-state CRT progression; licensed root and decoded-prefix windows
  can empty it without observing $H$. All true zero states in the carrier
  obey these tests. Nonempty progression is only relaxed feasibility.
- **Proved, TRA-S4:** scalable proper carriers exist, but the supplied
  family is eventually root-excluded. It does not establish hard-regime
  coexistence of ambiguity and state-window survival.
- **Supporting finite outcome:** the consecutive panel rejects all 8,057
  proper carriers on $(21,13,8)$ and $(22,13,9)$; proper observations cover
  only 2,069/9,690 and 9,175/22,610 necklaces. All but one reject before
  coupling the roots; the remaining carrier fails a decoded-prefix window.
  This establishes neither forced consecutive triples nor row closure.
- **Proved/finite boundaries:** TRA-R1/R2 identify same-cut games;
  TRA-R4/R5 supply scoped root adversaries. The finite partition/tree gap
  is not a partition obstruction. RR-R9--R12 type response information and
  show why the scalar mass-lattice baseline must precede vector-gain claims.

The gap is **unavoidable certificate availability and its joint information
cost**, not absence of all useful proper certificates. Rejecting other holes
as well as zero is compatible with closure if every hypothetical zero is
covered. Neither zero uniqueness nor properness is a requirement on every
possible proof; properness delimits the method studied here.

## 3. Observation And Comparison Contract — C0

Use exactly TRA-SC.3--SC.6: common first-critical type, cyclic arc lengths
and weights, two exact arc numerators, and six dyadic/ternary root residues.
First-critical means the first prefix whose length plus weight reaches
$n+u-\log_2D$. Prefixes at the three roots must be distinct.
The row-universal integer-state window is
$1\le x\le\lfloor2^z(3^u-2^u)/D\rfloor$; stronger windows require proofs
of necessity in the claimed cycle domain.

Keep three objects separate:

1. the complete physical observation carrier, including necklace and
   canonical-phase ambiguity;
2. the hypothetical integer states satisfying only licensed necessary
   constraints, without a hidden full-lap equation;
3. the query selector and accumulated transcript, including root positions,
   eligibility outcomes and every observation used to select a later query.

Fixed-query carriers are formed over the full declared legal population,
not merely the uncovered subset. Filtering the search queue must not leak
into the decision or falsely shrink its carrier. Full words and endpoint
labels are replay oracles only. Empty physical carriers are impossible
observations; singleton phase or necklace carriers are nonproper, regardless
of their number of hypothetical state candidates.

**Existential coverage and policy coverage are different audits.** An
offline search may find a rejecting query using full-word knowledge, but
cannot thereby claim an observable selector or an adaptive decision tree.
A policy must choose queries from its transcript alone. Fix one root gauge;
all subsequent offsets and state variables refer to the same hidden necklace.
Intersect physical observation fibers; observation-conditioned elimination
is sound and does not require every parent possibility to survive each child.
State constraints at different roots must be joined with their licensed
transport equations. Independent marginal survivors do not prove a jointly
consistent survivor. Any deliberately relaxed joint model must be labelled.

C0 exports the finite query inventory, answer semantics (including
ineligibility), reconstruction test, state-relaxation semantics and replay
checks. A mismatch stops only affected phases and preserves the smallest
counterexample for model repair; no method-boundary claim survives it.

## 4. Primary Outcome Tree

### C1 — Coverage And The Uncovered Population

Reuse the existing exact rows first. Classify necklaces by existence of a
proper rejecting query, a proper surviving query, eligible but only
nonproper queries, or no eligible query. Preserve all incidence flags;
use that order only when reporting a disjoint partition. Track changes from
consecutive to nonconsecutive spacings. “No eligible query” requires the
complete declared eligibility inventory, not failure in a sampled panel.

TRA-S1 supplies a finite reduction for **all potentially proper** exact
two-edge configurations. After placing the omitted long arc last,

```math
\ell_1,\ell_2\ge1,\qquad m:=\ell_1+\ell_2<z,\qquad
\ell_3=n-m,\qquad
\#\{(\ell_1,\ell_2):\ell_1+\ell_2<z\}=\binom{z-1}{2}.
```

Test these spacings at every root; then apply the stronger common-type and
diameter gates. This covers potential proper observations, not all eligible
or reconstructive triples. Use the root-type inventory separately to
distinguish absent eligibility from forced reconstruction.

| Discriminator | Durable payload | Successor or conclusion |
|---|---|---|
| Proper window survivors persist after complete spacing coverage | Complete carrier, canonical-phase pair and remaining state constraints | C2: information/certificate tradeoff; C4 if all available queries have been exhausted |
| Proper rejection expands coverage but leaves exceptions | Covered union, smallest exceptions and exact eligibility/reconstruction classification | C2 on proper exceptions; C3 on eligibility or nonproper exceptions |
| Every necklace has a proper rejecting query | Complete per-necklace incidence cover and replayable certificates | Finite existential zero exclusion on that row; C2 for policy cost, C3 for symbolic transport |
| No proper query exists in the complete inventory | Eligibility witness or absence certificate, and decoders for excluded configurations | Exact capability boundary for this observation inventory; C3, not arithmetic survival |
| Only a bounded spacing/domain prefix is processed | Accepted records, completed carriers and unsearched domain | Partial coverage only; C3 receives the exact enumeration/compression debt |

### C2 — Rejection Before Accumulated Reconstruction

For each complete transcript, record physical word, necklace and phase
counts, remaining integer-state constraints, queries made, decoded positions,
and the first rejecting or reconstructing step. These are separate costs,
not a claimed proof-length or entropy lower bound. Compare against the
strongest licensed single-query gate, not merely the coarse root window.

| Discriminator | Durable payload | Successor or conclusion |
|---|---|---|
| A permitted policy rejects every answer path while all its terminal physical carriers remain proper | Full policy and replayed terminal certificates | Finite proper policy exclusion; C3 asks for a uniform selector/inequality |
| Some path remains proper and state-feasible through the declared horizon | Nested carrier/constraint witnesses and all tested query responses | C4: query-closed adversary question; bounded survival alone is not closure under queries |
| Every candidate rejecting policy requires a nonproper transcript | Exact exhaustive game certificate, earliest decoder, retained rejecting controls | Declared finite reconstruction boundary; C4 asks for a symbolic invariant |
| Only the tested policies reconstruct, or a search is capped | Policy traces, untested policies and current frontier | No universal necessity claim; C4 receives the unresolved finite game |
| Joint constraints reject while each single-query test survives | Same-necklace transcript and irredundant joint certificate | C3: derive the nonredundant transport inequality and audit its coverage |
| No further allowed query separates or rejects a surviving state | Complete no-progress query inventory and nonempty joint relaxation | Non-firing terminal state for that model; C4 preserves it as an adversary candidate |

### C3 — Coverage And Transport Theory

Export, according to C1/C2, one of three precise debts:

1. **Availability:** characterize the uncovered legal necklaces; does a
   proved zero-necessary condition force a qualifying, properly rejecting
   configuration? EIS-R22b forces a common-type triple only under
   $\log_2D>z+2$ and $u-z>2$; it forces neither consecutive spacing nor
   properness. Its complement needs separate treatment.
2. **Window tradeoff:** derive from hidden length/weight/residue and decoded
   itinerary an empty state progression, with explicit hypotheses. Preserve
   the first exact proper survivor if a proposed inequality fails.
3. **Selection/composition:** describe a transcript-measurable selector or
   finite certificate family covering every hypothetical zero; retain the
   hardest uncovered class rather than extrapolating from a coverage fraction.

A proof yields only its stated family/row domain; audit prime/full-$D$ and
actual-window transport separately. An ambient counterfamily refutes the
universal ambient version, not its zero-conditional version. Preserve that
distinction and the missing zero-necessary premise. A failed proposed
selector exports its escaping query state to C4. An enumeration cap exports
the exact remaining carrier-enumeration problem; no automatic larger row run.

### C4 — Coherent Adversary Or Its Smallest Escape

The debt is a nonempty family of proper transcript states such that, for
every allowed query, at least one feasible answer preserves a nonempty
licensed joint state relaxation and returns to the family. Transcripts must
have a common legal realization throughout each finite play; witnesses may
not reset incompatibly between tests. No opposite-sign alias is required.

If proved, this is a limitation for the declared query/relaxation model,
not existence of an integer cycle or unrestricted analytic intractability.
For a finite game, full backward certification can establish its exact
boundary. If the proposed invariant fails, preserve the escaping query and
all child dispositions: a proper rejecting escape routes C2/C3; an escape
that only reconstructs records that invariant's reconstruction boundary.
If only the omitted full-word equation rejects, retain it as a full-lap
control, not a new proper primitive. A weaker suffix-hull test is admissible
only after its dependence and transcript-level scope have been proved.

## 5. Secondary Fronts And Branch Audit

**R-C — Response versus strengthened scalar tests.** Use RR-R9--R12 with
the scalar root-mass lattice and transported congruences included. A genuinely
additional vector rejection exports its legal interval and new inequality;
absorption exports an explicit scalar derivation toward a method-reduction
theorem. Non-firing exports the common legal source and remaining integers,
not a neutral child. A rejected neutral control invalidates the model.

**H-T/H-L — Decision implementation and symbolic adversaries.** Proper
partition/tree gaps require a query-closed losing family, not another
partition certificate. Hall or signed obstructions instead seek symbolic
legal-cell/mass support conditions. A failing compression preserves the
escaping query and full finite reference certificate; a genuine
fractional/integral gap exports a packing obstruction outside additive duals.
These method-class questions remain distinct from absolute-state exclusion.

Order: C0, then C1; C2 only with audited transcript semantics; C3/C4 receive
the expected hard branches immediately. Secondary fronts open when one has
a specific theorem or falsification target, not as replacement bulk searches.
Maximal first failure, empty eligibility, reconstruction, marginal-only
survival, full finite success and resource caps all have dispositions above.
No new result, state-packet revision or broader strategic replacement is
implied by adopting this local program.
