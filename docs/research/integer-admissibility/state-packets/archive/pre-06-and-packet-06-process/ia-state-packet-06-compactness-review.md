# IA State Packet 06 Compactness Review

Added 2026-07-27.

Status: completed compactness repair and acceptance record for
[`ia-state-packet-06.md`](./ia-state-packet-06.md).

Scope: identify places where Packet 06 can become shorter without changing
its mathematical content, claim status, hypotheses, provenance, or
standalone usability. The review is divided into canonical IA results,
external and historical families, and finite and empirical records.

## 1. Preservation Standard

A proposed deletion is acceptable only if the shorter text still preserves:

- every result status, hypothesis, quantifier, alternative, and conclusion;
- every symbol or predicate needed to read the result without another file;
- the exact finite domain, population construction, arithmetic model, and
  no-extrapolation boundary of an empirical result;
- one compact derivation for each named result or coherent result group;
- the distinction between a theorem, an empirical observation, a negative
  certificate, a conjecture, and a non-premise historical note;
- any counterexample or limitation that prevents a failed route from being
  reused incorrectly.

In particular, prose is not redundant merely because a nearby display exists
when the prose supplies scope, status, a non-implication, or a reuse
condition. Source identifiers and derivation lines are also not compression
targets merely because they are not part of the formulas.

For empirical entries, prefer the normal form

```math
\text{declared data}
\xrightarrow{\ \text{compute }(v_1,\ldots,v_k)\ }
\text{exact statistics}
\;+\;
\text{one decisive witness or failure case},
```

followed by one boundary sentence. Definitions should be retained only for
the variables and predicates occurring in that normal form.

## 2. Stage One — Canonical IA Results

### High-confidence candidates

- [x] **Deduplicate foundational definitions.** Check the repeated
  entrance/end and reduced-block notation in Section 1. Keep one typed
  definition before first use and let later constructions invoke it by
  symbol. Do not remove a repeated formula if the later version changes its
  index domain, rooting convention, or ambient block.
- [x] **Remove prose that only reads a displayed implication aloud.** Review
  short transition sentences in IA-R3, IA-R7, IA-R9, and the canonical open
  boundary. Delete only clauses recoverable literally from the adjacent
  display; retain clauses identifying the applicable domain or the
  difference between an exact top-row result and an all-row consequence.
- [x] **Consolidate repeated local symbol reminders.** Where $D$, $M$,
  $m_{\mathrm{mech}}$, neutrality, or a canonical root has already been
  defined with the same scope, replace a second definition by the existing
  symbol. Preserve a restatement when a theorem must reset scope after a
  section boundary.
- [x] **Retain the mechanical derivation prose after review.** The canonical
  derivation lines name mechanisms and imported dependencies not recoverable
  from the displays; none was shortened merely to reduce word count.

### Delicate structural candidates

- [x] **Separate primary open statements from the disposition index.**
  Section 9 should hold the exact canonical open predicates and Section 13
  should, if possible, refer to those named predicates rather than restating
  them. Accept only if Section 13 remains intelligible as a disposition
  register and no open alternative loses its exact logical form.
- [x] **Retain the IA-R3 theorem-local hypotheses after review.** The
  lifted-cylinder results use different combinations of cofactor closure,
  full gluing, maximum-rooted legality, and $z_0<u_0$; factoring them into a
  standing block would obscure rather than remove scope.
- [x] **Audit IA-R6--IA-R8 connective prose.** Prefer displayed predicates
  and named results over sentences interpreting what their inequalities
  “mean.” Preserve the distinction between a finite checked consequence, an
  imported transcendence estimate, and a complexity alternative.
- [x] **Review the IA-R7.3 consequence pair as one unit.** The top-row
  certificate and the consequence obtained with IA-R7.0 may share setup, but
  both conclusions must remain visible and the use of IA-R7.0 must remain
  explicit.

### Stage-one rejection checks

- [x] No canonical result loses a hypothesis that was restored in the
  correctness pass, especially maximum rooting, legality, cofactor closure,
  positivity, integrality, height two, or a finite length range.
- [x] No conditional or computer-assisted result is made to look proved
  without qualification.
- [x] Every symbol remaining after consolidation is defined before first use.
- [x] The compact version preserves one derivation line for every named
  canonical result or coherent tagged group.

## 3. Stage Two — External And Historical Family Results

### CTF family

- [x] **Retain the current CTF scope split after review.** Canonical rooting,
  legality, and cap conventions are shared once; top-entrance and
  binary-increment hypotheses remain theorem-local because the consecutive
  results do not inherit identical scope.
- [x] **Compress displayed-result paraphrases.** In CTF-R1--CTF-R4, remove
  prose that merely repeats a cap identity, response equation, or
  factorization. Retain prose that maps a factorization to an internal cap or
  exit, specifies positivity/integrality, or distinguishes a full cap from a
  proper cap.
- [x] **Keep conjectural interfaces visibly complete.** CTF-C1 and CTF-C2
  may share previously defined objects, but their antecedents, conclusions,
  and conjectural status are not compression targets.

### Explicit historical interfaces

- [x] **CBR-R1:** retain the singleton family, both failed asymptotic lower
  bounds, and the fact that the family is not integer-admissible. The closing
  prose can be reduced to the surviving non-implication:
  the certificate refutes an all-legal bound, not an admissible-branch bound.
- [x] **CBR-C2:** retain the exact construction of
  $\mathcal P_{\mathrm{LH}}$, the two source filters, the $5{,}874$-record
  population, the sign counts, the $22$ restored negative cases, and the
  admissibility boundary. Compress repeated narration of the filtering and
  certification method into the derivation line.
- [x] **CRF-R23:** the recurrence, the precision identity $J+c=u-k$, and the
  limitation to direct backward evaluation are sufficient. Remove any prose
  that separately restates the same linear-cost conclusion.
- [x] **CRF-R30:** retain the standard-pair definitions, determinant
  valuations, incompatible predicates, and the alternative-grammar
  boundary. The prose statement that the route has no coverage can be
  shortened because the incompatibility is already displayed.
- [x] **SP-R13:** retain the definitions of $I_p$, $W_p$, $\Pi_p$, $r_Q$,
  $\tau_p$, and $\mathcal M_p$, the equivalence, and the two application
  debts. Explanatory prose that simply restates
  $\mathcal M_p=\varnothing\Longleftrightarrow\tau_p\ge W_p$ is removable.

### Historical decision records

- [x] **Treat “Omitted Historical Family Roles” as nearly irreducible.**
  Each role currently supplies three distinct facts: the named reusable
  objects/results, the trigger under which reuse is legitimate, and the stop
  condition. Remove only duplicated adjectives or repeated declarations that
  these are non-premises; do not turn the section back into bare source-code
  labels.
- [x] **Treat “Superseded And Diagnostic Routes” as a compact index, not a
  theorem inventory.** For each bullet retain: status, the named Packet 06
  interface it bears on, and the exact reason it is superseded, circular,
  vacuous, uncovered, or out of scope. Detailed finite counts may be omitted
  only when they are not the reason for the disposition; domain bounds must
  remain when they delimit a diagnostic.
- [x] **Consolidate the two non-premise disclaimers.** If both historical
  subsections remain adjacent, one scoped statement can say that their
  entries are decision records and not downstream premises. Preserve any
  bullet-specific limitation.
- [x] **Prefer named results and mathematical predicates.** Replace prose
  such as “the favorable-node condition fails” by the already defined
  incompatible predicates or by CRF-R30; replace prose such as “the selector
  clears” by $\mathcal M_p=\varnothing$ or SP-R13. Do not import source-local
  notation solely to save a few words.

### Stage-two rejection checks

- [x] No historical note becomes a bare label whose content requires its
  source file.
- [x] No failed all-legal route is presented as refuting an
  integer-admissible theorem.
- [x] No empirical diagnostic is promoted to a theorem by loss of its finite
  domain.
- [x] The two recently repaired historical-role sections still tell a reader
  when a route can be reused and when to stop.

## 4. Stage Three — Finite And Empirical Results

### Entry-level proposals

- [x] **WU-E1 — split the compound entry into three compact records.**
  Use the shared boundary once:
  compute $\theta_{\mathrm{lock}}$ on the $36$-row deterministic catalog and
  retain $19/36$, the observed range, and its endpoint rows; compute
  $\widehat\kappa$ on the complete $26{,}911$-bridge census and retain the
  $(18,11)$ witness with support $2$, height $1$, and carry support $11$;
  compare signed and unsigned Laurent support on the $14{,}206$ coprime
  records and retain $(8{,}413,2{,}331,3{,}462)$. Remove the three prose
  interpretations when the corresponding failed uniform predicates and the
  shared boundary say the same thing.
- [x] **WU-E2 — keep essentially as written.** Its domain, definition of
  $G_{\mathrm{lift}}$, exact minimum, witness, and finite boundary already
  match the preferred normal form. Only introductory prose duplicated by the
  display is a candidate.
- [x] **WU-E3 — merge the two catalog computations.** State the $26$ rows,
  compute forced quarter-prefix completions and the five-cap quantities
  $(\tau_B-B,\,3^{u-k}H-2^{n-B}R)$, then retain the odd-count deficit range,
  $\max(\tau_B-B)=8$, and the strict negative sign at all $130$ records.
  The prose conclusions about “late branch,” “linear-scale continuation,”
  and “closure-budget exhaustion” can be reduced to predicate labels plus
  the boundary.
- [x] **WU-E4 — compress the deterministic grid description.** Keep one
  exact display defining the consecutive and logarithmic-grid rows, the four
  exclusions, the $4{,}748+26$ row count, two caps, $9{,}548$ records,
  $\max C_B=12$, and its witness. Treat “close to the generic nonzero
  $2$-adic benchmark” as optional interpretation unless its comparison
  statistic is stated and program-relevant.
- [x] **PLC-E1 — keep predicates, trim the histogram.** Retain the exact
  two-Knight domain, resultant and depth definitions, the three ordering
  counts, both nondivisibility results, and
  $K_2(J)\cap K_3(J)\ne\varnothing$. Review whether the six-bin histogram of
  common deficient prime powers adds reusable information beyond that
  intersection; it is the leading candidate for omission.
- [x] **RT-E1 — reduce to domain, statistic, distribution, boundary.**
  Compute $R_{\min}$ on the $5{,}874$ filtered circuits, retain the
  five-column distribution and the fact that all $22$ negative-base records
  are excluded. Avoid separately narrating facts already read from the
  table.
- [x] **RT-E2 — use a population display and one outcome table.** Preserve
  which two languages are exhaustive and which two are template-restricted,
  the decoder/cofactor equivalence, all four outcome counts, and the fact
  that the $106$ acceptances are constant proper powers. Compress the prose
  list of computed intermediate objects if they do not appear in the stated
  predicates.
- [x] **RT-E3 — retain only distinctions that affect the conclusion.** Keep
  the seed and $10{,}000$-bridge sample, base-survival predicate and
  $3{,}913/6{,}087$ split, positive response, the universal coarse-key
  intersection, and the $976$ full-key matches. Delete the commentary about
  an intentionally omitted zero-correction predicate and the depth-zero
  restatement; the boundary already prevents extrapolation.
- [x] **RT-E4 — keep essentially as written.** The two finite language
  sizes, key definition, zero collisions, and sufficiency boundary are
  already compact. Consider moving the key components into a single
  mathematical tuple.
- [x] **RT-E5 — retain the definition and table.** The table carries nearly
  all reusable information. Compress the sentences after it to the two facts
  not fully encoded there: all nonsingleton fibers have size two, and no
  primitive heterogeneous potential cycle closes for $2\le d\le13$.
- [x] **RT-E6 — use one computation sentence.** On the stated $(46,29)$
  window language, compute local-loss residues modulo $4D_{\mathrm{red}}$;
  retain $45$ windows, $333$ boundary cases, $16{,}300{,}071$ paths, zero
  collisions, and the disconnected/longer-support boundary.
- [x] **CTF-E1 — retain the row set and four counts.** The height-$11$
  exhaustiveness reason and the fact that the CTF-C1 antecedent never occurs
  must remain. Other cap-testing narration can be folded into the
  computation sentence.
- [x] **CTF-E2 — retain box, depth, counts, and zero cycles.** Express the
  search as exact construction of edges satisfying
  $Ax_{\mathrm{next}}-Bx=Q$ in the displayed box, followed by directed-cycle
  search. Keep the leave-and-re-enter limitation.
- [x] **CTF-E3 — retain catalog construction and relaxation warning.** The
  five counts can remain in one display. Avoid repeating in prose that free
  combinations need not share a row or bridge; state that limitation once
  before the statistics or in the boundary.
- [x] **CTF-E4 — retain the rank predicates and outcomes.** The rank-one and
  rank-two divisibility conditions are reusable mathematical content.
  Compress the surrounding enumeration prose to the $24$ groups, $576$
  ordered pairs, $475$ positive determinants, and zero positive integral
  circuits.
- [x] **CTF-N1 — keep essentially unchanged.** It is already the desired
  form: one exact witness followed by the precise claim it refutes and the
  stronger claims it does not refute.

### Cross-entry candidates

- [x] **Retain arithmetic conventions entry by entry after review.** The
  empirical entries mix exact integers, rational arithmetic, stored-precision
  row data, algebraic-sign certification, and bounded graph searches, so a
  shared convention would erase material distinctions.
- [x] **Replace repeated empirical conclusions in Section 13 by named local
  references.** A negative-disposition item may cite WU-E1, PLC-E1, RT-E3,
  or CTF-N1 and state only the exact failed predicate. Do not remove a
  disposition whose role is broader than the empirical entry's headline.
- [x] **Use one boundary paragraph per entry.** Merge adjacent sentences when
  they repeat the finite domain, but retain every distinct excluded
  extrapolation that prevents misuse.
- [x] **Delete interpretation unsupported by a defined statistic.**
  Phrases such as “close to a benchmark,” “rapid,” “small,” or “strong” are
  candidates unless the packet supplies the comparison predicate and uses it
  later.
- [x] **Prefer a decisive witness over a witness inventory.** Keep one
  minimum, maximum, collision, or failure case when it establishes the
  recorded finite obstruction; retain a distribution only when its shape is
  itself reusable program information.

### Stage-three rejection checks

- [x] Every retained number still has a named population and denominator.
- [x] Exhaustive, deterministic-catalog, and seeded-random populations remain
  visibly distinct.
- [x] Every sampling seed, template restriction, state box, cap set, height
  bound, and cycle-length bound needed to reproduce the claim remains.
- [x] Exact arithmetic does not erase empirical status or imply
  extrapolation.
- [x] A shortened boundary does not merge logically different omissions,
  such as new rows, larger states, greater rank, or paths leaving and
  re-entering a box.

## 5. Suggested Execution Order

- [x] Apply and verify Stage One independently.
- [x] Apply and verify Stage Two independently, with a focused reread of the
  two historical decision-record sections.
- [x] Apply Stage Three entry by entry, comparing each proposed compact form
  with its original before deleting any text.
- [x] After all accepted edits, rerun the symbol, tag, math-fence,
  first-use, status, and provenance checks from the completed repair and
  context audits.
- [x] Perform a final information-equivalence read: for each named result,
  reconstruct its domain, computed or proved predicate, conclusion, witness,
  and boundary using only the compact packet.

## Completion

Completed 2026-07-27. The three stages reduced Packet 06 from $2{,}802$ to
$2{,}714$ lines and from $11{,}349$ to $10{,}605$ word tokens. The empirical
section fell from $3{,}277$ to $2{,}921$ word tokens.

The pass retained all $51$ unique result tags, every derivation block, all
eight declared status classes, and an explicit status and boundary for each
of the $16$ empirical entries. The final packet has balanced math fences and
passes `git diff --check`. No code or test suite was run because this pass
changed research documentation only.
