# IA State Packet 06 Repair TODO

Added 2026-07-27.

Status: completed acceptance record

Scope: correctness, completeness, historical-route usefulness, symbol
clarity, and compliance with the state-packet contract for
[`ia-state-packet-06.md`](./ia-state-packet-06.md).

This file records the completed repair of Packet 06. It is not part of the
standalone state supplied to a theory agent. The acceptance audit at the end
of this file was completed on 2026-07-27.

## 1. Canonical Domain And Notation

- [x] Add a compact typed definition of a canonical bridge profile $L$:
  cyclic index domain, integrality, normalization, legality inequalities,
  canonical maximum-root convention, and its relation to
  $g_t=a_t+L_t-L_{t+1}$ and $w(L)$.
- [x] Define `least-period`, `primitive`, and `integer-admissible` at their
  first use, or replace them with one exact shared definition.
- [x] Define the reduced-block construction $L^{[s]}$, $w^{[s]}$,
  $\operatorname{ent}_s$, $\operatorname{end}_s$, and
  $\boldsymbol\delta$ sufficiently to type every IA-R3 statement.
- [x] Define the cyclic transfer matrix $C$ and the full products
  $A=\prod_iA_i$ and $B=\prod_iB_i$ before IA-R1.3.
- [x] Move $M=\operatorname{ht}(L)$ before its first use in IA-R2.2.
- [x] Check every local reuse of $A_i$, $B_i$, $H$, $M$, $q$, $r$, and
  bracket notation for unambiguous scope inside the combined packet.
- [x] Check every Packet 06 symbol against
  `ia-canonical-symbol-glossary.md`; explicitly declare any family-local CTF
  or historical symbol not intended as a canonical repository symbol.

## 2. Canonical Result Fidelity

- [x] Restore the maximum-rooted legal reduced-block hypotheses governing
  IA-R3.20--IA-R3.23.
- [x] Restore the exact cofactor-closed tuple and full-gluing hypotheses where
  IA-R3.18--IA-R3.28 use lifted cylinders.
- [x] Change IA-R3.25 to `[\mathrm C]` and state that it is conditional on
  the imported computer-assisted verification through $2^{71}$.
- [x] Restore the simultaneous sign reverse in IA-R5.15f.
- [x] Restore IA-R5.15f's positive integral contracted-system and height-two
  scope.
- [x] Add the defining range $1\le k<u$ and
  $u_k^{\mathrm{ch}}\in\{1,\ldots,u-1\}$ before IA-R6.2 and IA-R6.4.
- [x] Verify that IA-R7.3 distinguishes its exact top-row certificate from
  the all-row consequence obtained using IA-R7.0.
- [x] Replace undefined compound status `[\mathrm I/\mathrm{CAP}]` at
  IA-R9.0 with an explicitly declared imported-theorem plus imported-CAP
  status.
- [x] Check every retained IA-R1--IA-R9 display against the corresponding
  comparison-audited family draft for hypotheses, quantifiers, alternatives,
  status, and conclusion.
- [x] Remove or state the content of the floating references to
  IA-R3.29--IA-R3.33 and IA-R5.10--IA-R5.12; a source-code range alone is not
  standalone mathematical state.

## 3. CTF Result Fidelity

- [x] State at the CTF setup that $L$ is a canonically rooted legal temporal
  height profile.
- [x] In CTF-R1, state that superlevel deletion preserves legality and lowers
  the height from $H$ to $H-1$.
- [x] Define the exact meaning of the primitive, nontrivial, admissible object
  minimized in CTF-R1a.
- [x] State the full-source convention for
  $\operatorname{Cap}_{B-1}(L)$ when $B-1\ge H$ in CTF-R1b.
- [x] Restore the complete CTF-R1c conclusion characterizing top deletion by
  the top-layer obstruction class.
- [x] Make the binary-increment condition for CTF-R2 and CTF-R3 part of each
  theorem's displayed hypotheses, not only a preceding loose display.
- [x] Restore the top-entrance conditions and the internal/exit distinction
  needed to interpret the three CTF-R2 pin factorizations.
- [x] State the independently known closest-row/no-`00`/no-`111` hypothesis
  and identify which CTF-R2a cap types are internal and which are exits.
- [x] State $x_i>0$ before it occurs in the denominator in CTF-R3.
- [x] Define every object in CTF-C1 and CTF-C2 and preserve their
  `Conjectural` status.
- [x] Check CTF-R1--CTF-R4 and CTF-C1--CTF-C2 line by line against
  `cap-tower-first-return-results.md`.

## 4. Historical Results And Tried Routes

- [x] Replace the bare 47-code $\mathcal H_{\mathrm{IAH}}$ inventory with a
  compact semantic-family register that states, for each retained historical
  family:
  exact status class, domain, reusable conclusion, and current limitation.
- [x] Preserve source-local historical notation only after defining it in the
  packet; otherwise translate the statement into canonical packet notation
  and record the translation in the provenance companion.
- [x] State CBR-R1 explicitly: the exact singleton counterfamily, its domain,
  the two universal loss bounds it falsifies, and what remains unrefuted.
- [x] State CBR-C2 explicitly: exact sampled population, failed universal
  span--pin implication, counterexample count or certificate, and finite
  boundary.
- [x] State CRF-R23 explicitly as the precision-cost boundary for the direct
  backward recurrence.
- [x] State CRF-R30 explicitly as the standard-pair favorable-node
  incompatibility.
- [x] Retain compact usable statements for the mixed-radix cylinder,
  selector-terminal, determinant, reset, and run-skeleton interfaces only
  when they convey information not absorbed by IA-R1--IA-R9.
- [x] Review the thirteen entries in `ia-historical-result-reference.md` and
  import any failed or superseded route whose omission could cause a theory
  agent to repeat an already invalid, circular, or strictly weaker approach.
- [x] For every omitted historical result, ensure the omission is deliberate:
  wholly absorbed, irrelevant to a broad theory pass, or redundant with a
  stronger included negative certificate.
- [x] Remove $\mathcal H_{\mathrm{comp}}$ as a bare code inventory unless its
  contents are stated or its set-theoretic assertion carries standalone
  mathematical information.

## 5. Finite And Empirical Records

- [x] Give each retained empirical entry an explicit `[\mathrm E]`,
  `[\mathrm{CAP}]`, or `[\mathrm N]` status.
- [x] Define every measured predicate and statistic, including
  $\theta_{\mathrm{lock}}$, $\upsilon_j$, $R_{\min}$, $N_\Sigma$,
  $R_2(Q_J)$, $R_3(Q_J)$, $a_p$, $b_p$, $C_B$, and the RT key/collision
  quantities.
- [x] State complete row, bridge, cap, height, and sampling domains rather
  than counts alone.
- [x] Identify each population as exhaustive, deterministic sampled, or
  seeded random sampled; include the seed and construction when sampling is
  involved.
- [x] State the arithmetic model used by every promoted finite result.
- [x] State the exact observed conclusion and a one-sentence boundary beyond
  which nothing is claimed.
- [x] Separate computer-assisted finite theorems from empirical observations;
  do not group them under one ambiguous derivation line.
- [x] Reconcile every WU, CBR, PLC, RT, and CTF finite record against its
  governing empirical-results or results file.
- [x] Retain CTF-N1 as a negative certificate, but state explicitly that its
  two arc types come from different bridges, do not form a same-bridge
  adjacency, and do not form a directed circuit.
- [x] Remove routine or strategy-irrelevant finite panels whose definitions
  would cost more packet space than the information they contribute.

Section 12 now retains only reviewed empirical-results entries. CBR-E2 is
stated once in the historical section rather than duplicated as a count
panel; RT-R11 and other finite theorems remain in their theorem families
rather than being relabeled as empirical evidence. No routine probe panels
were imported.

## 6. Open And Negative Boundary

- [x] Define `accepted height-two neutral core`, `positive absorption`,
  `interval hull`, and `legal conformal generation`, or replace them with
  exact mathematical statements.
- [x] Attach each item in $\mathcal O$ to the theorem interface that leaves it
  open.
- [x] Replace each prose item in $\mathcal N$ with the weakest precise failed
  implication and its reason or counterexample.
- [x] Ensure no failed mechanism is phrased as a false theorem stronger than
  the available negative certificate.
- [x] Remove `\tag{Wall Effect}` because it is an invented semantic equation
  tag; retain the heuristic untagged and define the candidate sets and map if
  it remains useful.

The undefined $\mathcal O$ and $\mathcal N$ inventories were replaced by
seven theorem-linked open debts and seven scope-exact negative or insufficient
mechanisms. The generic Wall Effect display was removed entirely because its
candidate sets and closure map were undefined and it asserted no additional
mathematical content.

## 7. Tags, Statuses, And Derivations

- [x] Ensure every result-owned display has exactly one complete canonical or
  retained historical result identifier as its tag.
- [x] Remove compressed ranges, semantic suffixes, and invented local labels
  from equation tags.
- [x] Replace ambiguous set abbreviations such as
  `IA-R1.0:R1.8` with either complete identifiers or plain prose describing
  the family.
- [x] Ensure every tagged display is covered exactly once by a nearby
  italicized derivation line.
- [x] Ensure every derivation line follows the full contextual statement, not
  a code-only inventory.
- [x] Use only the packet's declared statuses:
  `P`, `I`, `CAP`, `C`, `E`, `O`, `N`, and `H`; explicitly explain combined
  imported sources in prose rather than inventing slash statuses.

## 8. Acceptance Audit

- [x] Every notation-bearing noun or symbol can be resolved inside Packet 06
  without repository access.
- [x] Every proved, imported, conditional, computer-assisted, empirical,
  open, negative, and heuristic claim has the correct visible status.
- [x] Every included theorem agrees with its canonical source in hypotheses,
  quantifiers, alternatives, and conclusion.
- [x] Every finite record has an exact domain, method, population
  construction, arithmetic model, conclusion, and no-extrapolation boundary.
- [x] Every historically useful tried route is either stated with its failure
  boundary or deliberately omitted with rationale recorded in this TODO or
  the provenance companion.
- [x] Every equation tag satisfies the state-packet contract.
- [x] Every significant included result or coherent result group has one
  derivation line.
- [x] Markdown math fences are balanced.
- [x] The packet passes a symbol search against
  `ia-canonical-symbol-glossary.md` with every intentional family-local
  exception documented.
- [x] The provenance companion records all notation migrations, historical
  inclusions/omissions, compression decisions, and negative certificates.
- [x] `state-packets/README.md` describes Packet 06 accurately after repair.
- [x] Final independent read confirms the packet is request-neutral,
  agnostic, scope-exact, and internally consumable.

## Completion

Completed 2026-07-27. Packet 06 is the current handoff-ready task-neutral
packet. The final audit found no duplicate or malformed result tags, no
undeclared status class, no unbalanced math fence, and no retained use of the
retired canonical aliases covered by the search list. `git diff --check`
passes. No code or test suite was run because the repair changed research
documentation only.
