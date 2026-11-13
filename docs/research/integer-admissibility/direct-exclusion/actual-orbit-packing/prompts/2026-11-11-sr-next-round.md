# Proposed SR successor — Integer placement and word-dependent return precision

**Historical proposal — status update, 2026-11-12.** The reviewed successor is
now the [SR03 preparation](../../../coordination/rounds/sr03/2026-11-12-sr03-CPR1-01-prop.md)
and its [current direction](../../../coordination/rounds/sr03/sr03-direct.md),
which retains a concrete SR focus within the broader goal of understanding
arithmetic/dynamical coupling. SR03 remains prelaunch. The general precision
package described below as deferred was subsequently
[adopted as SRRP-R1–R9 and SRRF-R1–R4](../../../coordination/rounds/sr02/2026-11-12-sr02-CPR1-08-int.md).
The original proposal below is preserved as provenance; use SR03's local intake
for current assignments, sources and authority.

Date: 2026-11-11, America/Los_Angeles. Prepared by Codex at the maintainer's
request, following the IA closure notebook discussion.

**Status: scientific proposal for a future round; not launched.** This is a
connected, source-pointer assignment for the SR research space. It does not
allocate participants, reserve a round number, resume retired SR02 lineages,
authorize a probe, or replace an adopted direction. The scientific selection
has not received independent review. Before launch, prepare and review the
actual round's operational files under the [coordination contract](../../../coordination/AGENTS.md).
This document is not a self-contained disconnected/API input.

Source baseline: repository HEAD `7a5de63c76db5c15df8560ecc52fcb39bd291163`.
The sources linked below were inspected in the local checkout. Uncommitted
notebook/plot explanations motivated the questions but supply no new research
evidence. The [SR02 retirement and adoption record](../../../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md)
controls the distinction between canonical results, accepted source controls,
and deferred packages; old active-looking source headers do not override it.

## 1. Common mission

Investigate how ordinary-integer placement constrains a connected trajectory's
ability to return, and whether word structure explains endpoint precision
after the obvious scale and contraction effects have been separated.

The maintainer's motivating picture is a system of arithmetic positions:
incoming history restricts a state through powers of three, outgoing division
through powers of two, and all those positions must be occupied by the same
successor-connected integer orbit. Develop or challenge that picture
mathematically. Do not assume it supplies a universal local obstruction.

Two interacting questions organize the round:

1. **Joint integer placement:** what compatibility is lost when individually
   realizable histories, numerical positions and endpoints must belong to
   one closed integer orbit? Seek a new binding restriction, a lawful repair
   mechanism, or a precise limitation of a proposed relaxation.
2. **Word structure and endpoint precision:** how does the least positive
   native lift's return quality depend on the word, beyond length, odd count,
   coefficient detuning and starting size? Seek an explanatory theorem or
   counterfamily, with a bounded statistical study as discrimination evidence.

Methods remain open. Suggested angles below are questions, not fixed lanes or
a required sequence of techniques. Preserve a serious constructive/adversarial
alternative to the leading obstruction through its first meaningful challenge.
The desired result is not necessarily a universal cycle proof or a decreasing
scatter plot. An exact account of surviving freedom can be a successful return.

## 2. Focused prior intake

Read the retirement record first, then only the authoritative sections needed
for the chosen question. Retrieve their full hypotheses before importing a
conclusion. Do not load the whole theory index or reproduce old packets.

| Source | Role and boundary |
|---|---|
| [SRNP common context](../results/SR01-native-placement-results.md#common-result-context) | Chronological words, affine numerators and native entrance classes. Minimum, canonical cut and arbitrary entrance are different roots. |
| [AOP-R2, R13 and R44](../results/actual-orbit-packing-results.md) | Cycle product, two/three-adic state restrictions, and common-state outgoing-gap/successor compatibility. Check common context and external-premise dependencies before use in a basin-free target. |
| [SRBC-R1–R3](../results/SR02-band-capacity-results.md), [SRPF-R1–R3](../results/SR02-periodic-repair-results.md), [SRNA-R1–R2](../results/SR02-native-avoidance-results.md) | Adopted SR02 core. Shared cells/images, canonical ranks, fragment restrictions and native avoidance provide actual coupling; their scoped conclusions do not exclude every word. |
| [IAIJ-R1–R3](../../../results/IA-integer-joining-results.md) | Distinguish partial integer admission, independently chosen entrances, and genuine same-value seam constraints. R3 is a conditional decision interface, not target nonemptiness or unrestricted closure. |
| [QUARTZ2/05 §§4–5](../../../coordination/rounds/sr02/2026-11-02-sr02-QUARTZ2-05-work.md), with the retirement disposition | Accepted Q5-R rational control: challenges its declared numerical/all-parsing relaxation while omitting ordinary-integer membership and same-value native conditions. It is not a native or proper-sector witness. |
| [AGATE2/04](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-work.md) and [CNR5 continuation](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-04-files/changing-word-continuation.md) | General precision questions and controlled families. Follow the retirement record and source-specific reviews; the assembled general package remains deferred. Fixed-word, changing-word, finite-horizon and all-time claims must remain separate. |
| [QUARTZ sixteen-start review](../../../coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-files/closest-review-qznum2.md), [JASPER twelve-start evidence](../../../coordination/rounds/sr02/2026-11-01-sr02-JASPER2-06-files/evidence.md) | Existing finite controls, including least/larger lifts and selected high-precision starts. These are not representative word populations or a general correlation study; retain censoring and review status. |
| [AB graph notebook](../../../../../../notebooks/nb%20ab%20graphs%20and%20trees/abgraph_explore.ipynb), [legacy tree notebook](../../../../../../notebooks/nb%20ab%20graphs%20and%20trees/abtree_explore.ipynb) | Historical intuition and representations, not theorem imports. Inspect sources without executing legacy unbounded helpers. |

The source map is an entry point, not a compact export of these results. Expand
intake only when an actual proposed dependency or strongest-prior comparison
requires it. Use the [reference rules](../../../../references/README.md) for new
literature claims; do not claim external novelty from a repository search.

The moderate row `(10456,6597)` remains a basin-free calibration target, not the
only allowed object of this proposed exploration. Any transfer back must retain
the canonical core's proper/full-sector and minimum/root distinctions. A
general result without an effective finite-row specialization is still useful
when its scope and missing transfer are explicit.

## 3. Arithmetic structure: look for the missing interaction

Start by comparing the strongest existing compatible conjunction, not a
previously defeated scalar relaxation. Interesting directions include:

- **Incoming and outgoing conditions at the same state.** Combine a genuine
  incoming address modulo a power of three with the actual outgoing valuation
  `v_2(3x+1)`, numerical location and forced successor. What fails when one
  optimizes these independently? Is there a coupling that remains binding
  after all allowed representatives and intervening histories are considered?
- **From admissible positions to a connected orbit.** Test whether one can
  strengthen the existing same-state capacity/joining interfaces. A set of
  eligible points, a matching of centers, and a closed native orbit are
  different achievements. Retain interiors, phase order and actual endpoints.
- **Factorization and valuation balance.** Investigate whether prime-wise
  balance contributes information beyond the inherited product and affine
  identities. Translate any proposed factor phenomenon into an exact
  congruence, valuation or shared-state condition. A reformulation of closure
  is not itself a new obstruction. Do not presume a prime-distribution theorem
  is necessary, or that odd primes are dynamically privileged over odd composites.
- **Constructive resistance.** Try to realize the strongest proposed conditions
  together, or identify which additional condition prevents realization. If a
  rational profile survives, state exactly which ordinary-integer requirement
  it evades. If a native path survives, keep all its actual joins and disclose
  its remaining closing error.

Useful baselines to verify before claiming a new mechanism: removing the power
of two from `2^k Y` with odd `Y` only adds initial halving steps; an alternating
suffix need not mean the actual path has entered the trivial cycle; finite
parity-prefix completeness does not imply positive-integer realization of an
arbitrary infinite itinerary. A prefix tree, the reverse component of the
trivial cycle, and the complete integer state graph are different objects.
Absence of nontrivial cycles alone does not prove convergence of every start.

Do not double-charge product correction through a second representation.
Demonstrate the mathematical delta over AOP/SRBC/IAIJ, or record equivalence
and identify the surviving degree of freedom.

## 4. Word structure and precision: formulate before sampling

Use the shortcut convention `T(x)=x/2` for even integers and `(3x+1)/2` for
odd integers. Words are chronological and rooted. For a binary word `W` of
length `n` and weight `u`, use the standard numerator and address from SRNP:

```math
D=2^n-3^u,\qquad
T_W(X)=\frac{3^uX+\rho(W)}{2^n},\qquad
X_*=\frac{\rho(W)}D.
```

The primary contracting domain has `D>0` and `u>0`. Let `X` be the least
positive native entrance, let `Y=T_W(X)` be its exact integer endpoint, and set

```math
E_{\mathrm{end}}=|Y-X|,\qquad
P_{\mathrm{end}}=\log_2(X/E_{\mathrm{end}}),\qquad
Q_{\mathrm{end}}=\frac{P_{\mathrm{end}}}{\log_2X}.
```

Use finite `Q_end` only for `X>1` and positive error. Preserve exact returns as
their own category, `X=1` as outside this normalization, and negative precision
values without clipping. The primary statistic is at the word endpoint; it
does not optimize over time.

**Separate three meanings of “best.”** The least positive lift is the primary
unambiguous choice. A lift minimizing absolute endpoint error and a lift
maximizing normalized precision are different optimization questions. Any
comparison over lifts must declare its finite domain or prove an exact
reduction of the infinite domain. Nearest-root selection is not silently
substituted for least-lift selection. A first lift can lie below the rational
root. Rotation also changes the entrance problem; record root and phase.

**Make the obvious explanation explicit.** Check the identity

```math
\frac{E_{\mathrm{end}}}{X}
=\left(1-\frac{3^u}{2^n}\right)
 \left|1-\frac{X_*}{X}\right|.
```

This decomposes endpoint error into coefficient detuning and root placement;
it does not create two independent obstruction budgets. Determine whether a
proposed word feature explains placement or height beyond the fixed signature.
Predicting `Q_end` from quantities that already reconstruct the endpoint is a
descriptive identity, not a new structural explanation.

**State the intended asymptotic claim precisely.** The maintainer means a
growing nontrivial regime, not a fixed small start padded through `1,2`.
Compare candidate domains requiring both `n -> infinity` and least lift
`X -> infinity`, with the entire observed path avoiding `{1,2}`, endpoint
included. This is a candidate formulation to challenge, not an assumed theorem.
Do not exclude a path merely because it eventually reaches the trivial cycle
after the measured endpoint. Keep a broad population alongside restricted
strata so exclusion rules do not manufacture the desired trend.

Distinguish:

- uniform decay over a stated class;
- typical decay under a specified word measure;
- family-specific decay;
- a counterfamily with `X -> infinity` and fixed positive lower precision;
- exact return, which lies outside finite `Q_end`.

A finite high-precision example does not refute an eventual uniform limit.
An unbounded native family with a selected endpoint satisfying
`E_end <= X^(1-epsilon)` for one fixed positive `epsilon` would challenge it;
an all-time minimum certificate is not needed for that endpoint lower bound.
Conversely, an all-time upper bound requires future control. The exact-return
question remains separate even if nonzero-error asymptotics are established.

## 5. Proposed empirical design — prepare first; execute only after authorization

Use computation to discriminate a mechanism, not to substitute volume for an
explanation. First audit what existing saved evidence actually supports. Then
propose a small reproducible design with declared limits and useful adverse
outcomes. Do not infer permission for a new run from this document.

**Populations.** A useful design could combine exhaustive short-word strata,
uniform sampling at fixed `(n,u)`, and a separately labeled structured or
adversarial collection at larger lengths. Select actual sizes and seeds in the
preregistration. Keep near-critical signatures separate from ordinary balanced
ones: unrestricted fair-bit sampling rarely sees the former. Word-uniform,
signature-uniform, necklace-uniform and integer-start sampling are different
measures. Specify rotation multiplicities and sampling weights.

**Comparisons.** Hold `(n,u)` fixed when testing ordering. Separate starting
bit-size and coefficient detuning from length. Candidate descriptors include
odd/even run lengths, transition count, centered-prefix discrepancy, repeated
blocks/primitive period, and prefix-address growth. Choose a small justified
set rather than an indiscriminate feature catalogue. Paired rearrangements,
rotations or local swaps may help isolate changes, but must preserve the
declared constraints and must not be presumed to have monotone repair cost.

**Controls.** Retain repeated trivial-cycle words with exact-return labels;
fixed-start trivial-tail padding as an explicitly excluded asymptotic control;
the notebook's stated 8-, 13- and 100-bit examples; selected native unit misses;
and exact source-reviewed changing-word families where their domain applies.
Do not infer a universal law from the power-terminal construction grammar.
The all-zero word is a separate degenerate control: its fixed point is zero.

**Evidence per sample.** Preserve the literal rooted word, selection label,
`n,u,D,rho`, native residue/modulus, lift choice, exact start/endpoint/signed
error, exact rational root, bit scales and relevant structural features. Record
actual parity verification, visited minimum/peak, entry into `{1,2}`, earlier
repetitions/returns, and the observed horizon. Store sufficient native-path
evidence to independently check claimed extreme witnesses. If a statistic is
not computed, mark it unavailable rather than guessing it from a word suffix.

**Analysis.** Report distributions and exceptional cases, not only averages or
the best point found. Explain variation within fixed signature and size strata,
and test any proposed relationship on held-out lengths or families. Treat
exploratory selection and confirmatory comparisons separately. Use exact
integer/rational comparisons for claimed threshold witnesses; floating logs
are display values. A promising high-Q tail should lead to an exact mechanism
or a family question, not automatic enlargement of a search.

Every concrete run needs domain/predicate, seeds, resource ceilings, stopping
and censoring rules, adverse routing, streaming/checkpoints and preservation
under the [computation contract](../../../../../workflow/computation.md).
An actually invoked connected theory round may use its standing bounded-code
authority with its owned `files/run.md`; that authority does not activate here.
Codex/local execution requires its applicable authorization and preregistration.
No external models, long searches, installations or formal-verification jobs
are commissioned by this proposal.

## 6. Outcome tree and the bridge between the two questions

| Discriminator | Preserve | Scientific successor or terminal conclusion |
|---|---|---|
| A proposed arithmetic condition is equivalent to an existing identity, or an existing control satisfies it | Exact equivalence or a witness satisfying every claimed predicate | Stop treating it as an additional obstruction; identify the omitted shared-state or successor requirement and test that specific interaction. |
| A genuinely stronger joint condition excludes a declared class | Proof, hypotheses, complete class definition and uncovered cases | Test target inclusion and resistance to lawful repair; transfer to SR only where coverage is proved. |
| The strongest joint conditions still admit a connected native construction | Exact path/family and all joins, plus its remaining closing defect | Analyze the surviving freedom; determine whether it produces an unbounded high-precision family or only a scoped relaxation limit. |
| The apparent word–Q relationship disappears after scale/signature conditioning | Reproducible conditional comparison and explanation of the confounder | Record that descriptor as non-explanatory in the tested domain; use residual outliers to formulate a different structural discriminator. |
| A relationship survives independent comparisons | Exact witnesses, uncertainty and selection controls, proposed mechanism | Seek a theorem with explicit domain/rate, and challenge it with adversarial families before extrapolation. |
| High-Q outliers survive the declared nontrivial filters | Literal words, exact native histories and source-scale accounting | Separate bounded curiosities from an extendable family; attempt a construction or derive the precise obstruction to extension. |
| A broad low-Q trend appears | Full population specification, tails and surviving exceptions | At most empirical support for that measure/domain; seek a uniform argument or return a scoped descriptive finding, not a universal limit. |
| Sampling is too small, biased, censored or insensitive to discriminate | Coverage/censoring record and the unresolved comparison | State what is not identified; propose a bounded redesign or an analytic alternative, without silently expanding resources. |

The central bridge question is whether a word feature that predicts root
placement or return precision also constrains the **same** integer states and
successors needed for closure. A statistical association alone is not that
transfer. Conversely, a structural theorem may be valuable without a visible
population trend. Do not force the two investigations to share a conclusion.

## 7. Requested return

Return the strongest mathematical development, its most serious challenge, and
the exact surviving freedom. Include:

1. A precise conjecture/theorem/counterfamily statement with domain, root,
   quantifiers, dependencies and current review status.
2. A strongest-prior comparison distinguishing a new interaction from a
   reparameterization, corollary or previously known control.
3. For any authorized experiments, reproducible exact evidence, population and
   resource boundaries, censoring and an independently checkable extreme case;
   otherwise provide the proposed design and state that it was not executed.
4. A short explanation of what transfers to cyclic closure and what does not,
   including applicability or nonapplicability to the moderate SR row.
5. At most three concrete next discriminators, each with a useful adverse
   outcome. Continued nonresolution is an honest outcome when its remaining
   question is sharper than the opening one.

Use the actual new round's owned work/files and review protocol after launch.
Do not edit retired researchers' work or promote candidate evidence directly
into canonical results. Codex handles integration and promotion-critical
verification. This preparation changes no existing source theorem or status.
