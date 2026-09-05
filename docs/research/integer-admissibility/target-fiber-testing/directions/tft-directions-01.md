# Target-Fiber Testing Directions 01 — Decision--Reconstruction Frontier

Date: 2026-09-03

Status: frozen 2026-09-04 after `TFT-RP0`; superseded by Directions 02

## 1. Question And Scope

For a positive coprime small row, let

```math
D=2^{u+z}-3^u,\qquad
f:=E_D:\mathcal L_{u,z}\longrightarrow\mathbb Z/D\mathbb Z,\qquad
S:=f(\mathcal L_{u,z}),\qquad
H:=(\mathbb Z/D\mathbb Z)\setminus S.
\tag{TFT-01.1}
```

Most residues can lie in $H$ simply because $|S|\ll D$. The local program
therefore asks whether a declared analytic method rejects $0$ by a certificate
that is structurally exceptional among certificates for $a\in H\setminus
\{0\}$, and whether any exception occurs before the accumulated transcript
reconstructs the endpoint phase or legal bridge.

The program tests method classes on complete small rows. It does not infer an
infinite-row law from stable finite behavior. A later scale claim would
require a separate symbolic transport theorem.

## 2. Target And Gauge Discipline

All computations use the canonical flat endpoint with
$E_D(\varnothing)=1$. Cross-row target families must be declared before a
run and typed as one of:

1. literal canonical residues such as $0,\pm1,\pm2$;
2. anchor-relative formulas based on $E_D(\varnothing)$ or the mechanical
   endpoint;
3. normalized locations in $\mathbb Z/D\mathbb Z$;
4. multiplier or rooted-rotation orbits; or
5. row-dependent formulas stated independently of endpoint occupancy.

Because unit gauges preserve zero and gcd type while relabeling ordinary
nonzero residues, every nonzero-target pattern must report whether it is
canonical-coordinate dependent. On a prime determinant row, the gauge-
intrinsic target partition is only zero versus nonzero. No numerical nonzero
target is called structurally uniform without an additional anchor.

## 3. Reconstruction And Properness Audit

Every certificate phase must first declare a decision-independent primitive
observation basis $\mathcal O$. Direct endpoint-occupancy bits, terminal
answers, residue identifiers, or other encodings of the requested answer are
not primitive observations.

For an accumulated transcript $\tau$ of observations, retain the complete
hidden bridge fiber and its endpoint image:

```math
\mathcal B_\tau
:=\{L:\mathcal O_{\le h}(L)=\tau\},
\qquad
\mathcal P_\tau:=f(\mathcal B_\tau).
\tag{TFT-01.2}
```

The transcript is endpoint-reconstructive when $|\mathcal P_\tau|=1$ and
bridge-reconstructive when $|\mathcal B_\tau|=1$. These are transcript-level
tests: individually nonsingleton observations do not establish properness.
Every run preserves exact values of

```math
\bigl(|\mathcal B_\tau|,|\mathcal P_\tau|,
\operatorname{Var}(\mathcal B_\tau),h\bigr)
\tag{TFT-01.3}
```

at each rejecting or terminal transcript, together with the full
distribution across a complete cover. Near-reconstruction thresholds may be
used only when fixed in the concrete preregistration; the unthresholded
counts remain primary.

A semantic check $a\notin\mathcal P_\tau$ validates a certificate but is not
itself an admissible analytic certificate. The certificate must be one of the
predeclared consequences computable from $\mathcal O_{\le h}$, such as an
envelope miss, determinant-cylinder miss, proved response obstruction, or
cyclic incompatibility.

For a complete rejecting tree $T$, retain its decision--reconstruction
profile

```math
\operatorname{DR}(T;a)
:=\left(
\min_{\tau\in\operatorname{Leaf}(T)}|\mathcal P_\tau|,
\min_{\tau\in\operatorname{Leaf}(T)}|\mathcal B_\tau|,
\max_\tau h,
|\operatorname{Leaf}(T)|,
\text{complete leaf-size distributions}
\right).
\tag{TFT-01.4}
```

When policies are optimized, preserve the complete Pareto frontier rather
than choosing a target-favorable scalar after seeing the outcome.

## 4. Phase `TFT-0` — Complete Target And Hole Atlas

Reuse hash-pinned complete small-row endpoint images. For every target in the
declared rows, record occupancy, multiplicity, circular gap rank, canonical
target type, gcd/unit-orbit type, rooted multiplier orbit, and anchored
target formulas. Select adversarial missing controls matching zero on every
available non-answer feature, plus occupied controls matched as closely as
possible.

An exact compressed atlas may represent these data by occupied-fiber,
circular-gap, gcd-class, and multiplier-orbit partitions rather than one row
per ambient residue. A target-level multiplier envelope must be distinguished
from the ordered root orbit of any particular parity word.

The atlas is calibration. Absence, a large hole, or persistence across a
finite row panel is not a zero-specific certificate.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TFT-0U` | Zero has a unique predeclared non-answer target signature on at least one complete row | Least row, exact signature, all nearest missing and occupied controls | `TFT-1` with the signature retained and ablated |
| `TFT-0G` | Nonzero missing targets match every declared zero signature | Minimal matched targets, orbit data, exact image and gap ranks | `TFT-1` adversarial certificate comparison |
| `TFT-0N` | Hole sparsity makes every proposed signature constant, overwhelmingly generic, or otherwise non-firing | Complete target counts and the coarsest nonvacuous target partition | `TFT-1` on extremal matched holes; no new atlas coordinate |
| `TFT-0A` | Endpoint, gauge, rotation, input, or population audit fails | First complete failure witness | Correct the atlas; no certificate probe |

## 5. Phase `TFT-1` — Certificate/Reconstruction Spectrum

Fix one observation basis and one allowed analytic certificate family before
the run. For zero, the hardest matched missing controls, and matched occupied
controls, compute the Pareto-optimal rejection trees and their exact
$\operatorname{DR}$ profiles. Include coordinate-ablation and accumulated-
transcript audits. Any apparent separator obtained from a planted
target-bearing record or an undeclared answer oracle is an audit failure, not
zero uniqueness.

The first instantiation is fixed by `TFT-R1`--`TFT-R5`. Query only legal
ideal-cell membership. A transcript determines the exact legal lattice
interval $[A_\tau,B_\tau]$ and its positive-mass width
$W_\tau=S_+(B_\tau)-S_+(A_\tau)$. For target $a$, reject only when

```math
\left[\kappa_D^{-1}(a-1)-S_+(A_\tau)\right]_D>W_\tau.
\tag{TFT-01.5}
```

This is a sound canonical-flat determinant-cylinder miss and does not query
endpoint occupancy. The initial panel is the prime row

```math
(n,u,z,D)=(22,13,9,2{,}599{,}981),
\tag{TFT-01.6}
```

with missing targets $0$ and $D-228$, occupied controls $D-229$ and $1$,
and ordered-left/right orientation as a required ablation. Preserve exact
$|J(B_\tau\setminus A_\tau)|$, endpoint-image size, free-cell count,
$W_\tau$, target phase, depth, and all controller/adversary ties. A complete
tree using only $A_\tau=B_\tau$ leaves is the reconstructive `TFT-1R`
boundary, not a proper exclusion.

Use the exact maximin recurrence `TFT-R4.1` as the primary value. A lower
bound must preserve its complete controller policy; an upper bound must
preserve an adversarial reply for every query at every surviving state.
Resource exhaustion preserves rigorous lower and upper bounds plus the first
unresolved state and routes to `TFT-1N`; it is not a reconstruction outcome.

Before opening that state space, run the exact `TFT-R5` incident-edge audit.
If any legal ideal has no rejecting incident Hasse edge, it is a conclusive
`TFT-1R` witness for the declared mass-interval class. If rejecting edges
cover every legal ideal, preserve a minimum edge cover and proceed to the
maximin recurrence; edge coverage alone does not establish a compatible
decision tree. This is the expected adversarial-fast-fail-first order.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TFT-1U` | Zero admits a predeclared analytic rejection certificate with a strictly stronger nonreconstructive $\operatorname{DR}$ profile or certificate type than every matched missing control | Minimal zero certificate, complete controls, transcript fibers, ablations | `TFT-2`, test whether cyclic transport explains the uniqueness |
| `TFT-1G` | A nonzero missing target shares zero's best certificate type and $\operatorname{DR}$ envelope | Exact paired targets, common certificate, policy trees, ambiguity profiles | Close that certificate family as a single-fiber separator; `TFT-2` |
| `TFT-1R` | Every complete zero rejection in the declared class first reaches an endpoint- or bridge-reconstructive transcript, or the zero advantage appears only there | Best pre-reconstruction frontier, earliest reconstructing transcripts, decoder and ablation witnesses | Local reconstruction boundary for the declared class; `TFT-2` only with a strictly new cyclic observation |
| `TFT-1M` | Proper, generic, and reconstructive zero certificates coexist | Complete classifier failures and extremal witnesses for each regime | Refine only through a predeclared certificate type, not a larger untyped state |
| `TFT-1N` | No complete rejection cover exists under the resource ceiling or the analytic certificate never fires | Worst uncovered transcript, retained bridges/phases, exact failed conditions | Symbolic certificate audit; no silent depth increase |
| `TFT-1A` | Soundness, observation-factorization, transcript, cover, or replay audit fails | First complete failure witness | Correct the model; no method disposition |

The reconstruction hypothesis receives experimental support only relative to
the declared observation and certificate class. Even an exact `TFT-1R`
outcome is not a universal lower bound on all possible proofs.

## 6. Phase `TFT-2` — Cyclic Target-Orbit Audit

Zero is fixed by every rooted endpoint-unit transport, whereas a generic
nonzero target follows a multiplier orbit. Replace independent target tests
by exact transported target sequences and compare the constant zero orbit
with matched nonzero missing and occupied orbits. Test one-root, two-root, and
then complete cyclic transcripts, preserving the first separation and first
reconstruction points.

| Branch | Discriminator | Durable payload | Successor or conclusion |
|---|---|---|---|
| `TFT-2U` | The constant zero orbit becomes analytically inconsistent while every matched nonzero control remains possible, with at least two bridges and phases retained | Least roots/depth, cyclic certificate, controls, surviving ambiguity | Symbolic cyclic-zero lemma |
| `TFT-2G` | A nonzero target orbit shares the zero-orbit certificate and transcript ambiguity | Exact orbit alias and common transcript | Close the declared cyclic statistic; route only through a new observation |
| `TFT-2R` | Cyclic separation begins only when the transcript reconstructs phase, bridge, or complete orbit state | Earliest decoder and pre-reconstruction alias | Local cyclic noncompression boundary |
| `TFT-2N` | Root synchronization never rejects the constant zero orbit before the ceiling | Longest survivor, unused root information, and terminal ambiguity | Preserve as non-firing evidence; no automatic move to all roots |
| `TFT-2A` | Rotation, rooting, target transport, legality, or transcript audit fails | First complete failure witness | Correct the model |

## 7. Conditional Phase `TFT-3` — Carry And Anchored-Polynomial Comparison

Open only if the previous phases identify a precise certificate feature to
test. Compare partial positive-carry feasibility and the anchored legal
polynomial for zero and matched missing targets. Full carry integrality or
direct endpoint evaluation is a terminal reconstruction/restatement, not an
intermediate certificate.

The terminal branches are: a proper zero-unique coefficient or norm
obstruction; a matched nonzero certificate alias; uniqueness only at full
carry reconstruction; a non-firing partial state; or an arithmetic audit
failure. Every branch must preserve the first decisive coefficient, bound,
target pair, and transcript ambiguity.

## 8. Work Order And Stop Rules

1. Run `TFT-0` before selecting target controls for `TFT-1`.
2. Treat the expected worst case—many holes matching zero—as the primary
   branch, not as a failed calibration.
3. Make reconstruction a simultaneous measured outcome at every certificate
   depth; do not infer it from individual coordinates.
4. Use no direct occupancy bit, target answer, or full endpoint residue as an
   undeclared primitive observation.
5. Do not enlarge rows or depths when a statistic is generic,
   reconstruction-only, or non-firing. Preserve its witness and change the
   analytic certificate class first.
6. A concrete run requires a local preregistration with exact rows, targets,
   observation basis, certificate rules, thresholds, inputs, resource
   ceiling, streaming schema, and explicit authorization.

## 9. Local Root-Family Extension

`TFT-R6` identifies the complete target family rejected by the unqueried
positive-mass interval. After the contrasting `TFT-1E` rows $(22,13,9)$ and
$(27,14,13)$, the completed `TFT-RP0` atlas measured exact family size and
zero membership across all coprime positive rows through $n=1000$, with
proved-prime and large probable-prime types kept separate. Its disposition
was `TFT-RP0M`: both zero-rejecting and zero-nonrejecting prime-typed rows
persisted throughout the high panel.

This extension does not treat another hole as a second zero ideal. Every
root-excluded target has empty fiber and therefore cannot support neutral
descent. The retained payload is the exact mixed phase atlas, including every
outcome transition. Any successor must explain the observed phase locking or
test a new absolute-phase legality connector; merely extending the same
finite threshold search is not an automatic successor.
