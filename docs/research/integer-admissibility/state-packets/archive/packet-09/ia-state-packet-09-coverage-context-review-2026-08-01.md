# State Packet 09 — Coverage And Context-Completeness Review

Date: 2026-08-01

Status: completed review-and-repair record; v2 findings preserved below and
implemented in Packet 09 v3

Reviewed target: [`ia-state-packet-09.md`](./ia-state-packet-09.md), revision
v2

## 0. Repair Disposition

After the issue draft, the requested scope expanded to include the emerging
SDP/CTF results and a contained program reconciliation. Packet 09 v3 now:

- repairs C1--C5 and X1--X11;
- extends the spine through SDP-R18e and CTF-R19c;
- records CTF-R19b as the proper-quotient rank counterfamily;
- makes full-scale neutral-filter existence and CTF-CF41 explicit; and
- demotes cap-rank descent, proper-quotient rank closure, and the closed
  rank-three front without reopening historical routes.

The findings below describe v2 and remain as repair provenance. Their initial
exclusion of SDP-R18c--SDP-R18e was superseded by the follow-up instruction.

## 1. Scope And Verdict

This pass tests two requirements:

1. **coverage:** the packet retains the important current theorem spine,
   live mathematical interfaces, and the weakest exact negative boundaries
   needed to prevent reuse of closed routes; and
2. **context completeness:** a theory reader can interpret every retained
   statement without opening the repository, a predecessor packet, the
   provenance companion, or an external source.

As requested, this review does **not** require the newer SDP-R18c--SDP-R18e
work or its downstream empirical filter analysis. CTF-R19c is also deferred
where its iteration depends on SDP-R18c. This exclusion does not cover
CTF-R19b, which is a non-SDP proved counterfamily using the already retained
SDP-R18a generator dictionary.

**Verdict: Packet 09 v2 does not yet pass either dimension.** The packet has
a strong, coherent SDP-R1--SDP-R18b core and is substantially more
self-contained than Packet 08, but four coverage repairs and a bounded set
of context repairs remain before it can be called a standalone current-state
packet.

| Dimension | Verdict | Blocking reason |
|---|---|---|
| Current-spine coverage | **Needs repair** | CTF-R19a's exact rank-two boundary is omitted; CTF-R19b is absent; the CTF-R15b--CTF-R17a arithmetic restriction chain is compressed past its reusable content; three still-current non-SDP open interfaces are absent. |
| Closed/historical guard | **Needs one substantive addition** | CTF-R19b is now the exact unbounded countermodel preventing prime-local minimality, cap-primitivity, and shortest-source pins from being promoted to a rank bound. |
| Context completeness | **Needs repair** | Several symbols, scope conditions, imported hypotheses, and historical-family domains still point outside the packet or collide internally. |
| Mechanical integrity | **Pass with one typo** | Markdown fences are balanced; all 142 equation tags are unique; the packet contains no Markdown links. SDP-R4 has a malformed `\quad` display. |

## 2. Coverage Findings

### C1. Restore the exact CTF-R19a two-defect boundary

**Priority: blocking.**

Section 4.3 says only that the two instances of CTF-R19.6 and the two sum
laws form the “exact two-source boundary.” It omits the actual two-binomial
full-lap equations CTF-R19a.3--CTF-R19a.4. The packet's own
[`disposition audit`](./ia-state-packet-09-disposition-audit.md) explicitly
required those equations to be symbolized.

This is not proof detail. Rank two is the surviving low-rank positive
boundary, and the two displayed $DW_i^{\mathrm{def}}$ equations are its
reusable arithmetic state. Import them from
[`CTF-R19a`](../cap-tower-first-return/cap-tower-first-return-results.md#ctf-r19a-one-defect-cycle-exclusion-and-exact-two-defect-boundary),
with the stated CC-R11/IA-R9.0 scope on rank-one exclusion and no rank-two
exclusion claim.

### C2. Add CTF-R19b as both theorem-spine state and a closed-route guard

**Priority: blocking.**

The current results stack proves the infinite family

```math
(n,u,z)=(32m+5,20m+3,12m+2),
\qquad m\ge1,
\qquad 5\mid D,
```

with exactly $3m$ legal area-one projected-zero, inclusion-minimal,
projected-cap-primitive profiles and generator ranks $12m+1$ or $12m+2$.
Their shortest defect sources are also the exact least residues predicted by
their complementary blocks.

This result lies outside the excluded new SDP tranche and materially changes
the negative boundary. Packet 09's single CTF-E16 witness closes only
proper-divisor cap descent. It does **not** prevent a future reader from
reopening any of these stronger false implications:

```math
\begin{gathered}
\text{projected-zero inclusion-minimality},\
\text{projected cap-primitivity},\
\text{exact shortest-source pinning}
\end{gathered}
\Longrightarrow
\text{uniform generator-rank bound}.
```

Retain the family and boundary compactly from
[`CTF-R19b`](../cap-tower-first-return/cap-tower-first-return-results.md#ctf-r19b-unbounded-proper-quotient-minimal-atoms).
The finite CTF-E20 verification is unnecessary once the exact infinite
theorem is stated.

### C3. The CTF-R15b--CTF-R17a restriction chain is over-compressed

**Priority: major.**

Packet 09 jumps from the coarea ledger to CTF-R18--CTF-R19. In doing so it
drops the reusable arithmetic restrictions that connect the positive
first-return circuit to that sparse endpoint:

- the standard-run shift and full-modulus rank-one/rank-two divisibility pins
  of CTF-R15b;
- coarea/height parameter forcing in CTF-R16;
- the complementary standard-run source gate in CTF-R16b; and
- the exact complementary-source and shortest-arc pins in
  CTF-R17--CTF-R17a.

These are not merely proof provenance. They are current necessary conditions
on the candidate family and distinguish full-$D$ arithmetic from the
proper-factor countermodels. The disposition audit required the exact
inequalities and congruences used downstream to survive compression, but the
finished packet retained none of them.

The packet need not reproduce all CTF-R15b--CTF-R17c subclauses. One compact
bridge block should retain the standard shift, the full-modulus low-rank
pins, the coarea-complexity forcing statement, and the shortest-arc source
pin, followed by their exact non-exclusion boundary. The canonical source is
[`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md).

### C4. Three live non-SDP interfaces disappear from the open boundary

**Priority: major unless intentionally retired by a later reconciliation.**

The current repository-wide Direction 05 still records the following exact
open interfaces:

1. positive top-peel debt absorption / interval closure (`IA-05/D3`);
2. noncoprime lifted-cylinder finite-map cycle rigidity (`IA-05/D4`); and
3. height-two neutral-segment closure (`IA-05/D6`).

Section 7 retains cap descent, primitive first-return exclusion, general
legal decomposition, and noncoprime sheet-semimodule transport, but none of
the three interfaces above. The semimodule-transport item is not a substitute
for the already proved finite lifted-cylinder map plus its still-open
constant-block/proper-power cycle classification.

Because Packet 09 says it contains the important unresolved theoretical
interfaces, it should either:

- state these three interfaces compactly with their proved entrances and
  exact missing arrows; or
- say explicitly that the packet adopts a narrower SDP-workspace boundary
  and is not current for the still-active Direction 05 interfaces.

The governing current statement is
[`ia-directions-05.md`](../directions/ia-directions-05.md#7-active-debts).
No strategy recommendation or work order needs to enter the packet.

### C5. Qualify the “current through” claim

**Priority: major metadata repair.**

The header says “Current through: 2026-08-01,” while the current named stack
already contains CTF-R19b and CTF-R19c and SDP-R18c--SDP-R18e. A named-result
boundary only for SDP does not explain the non-SDP cutoff.

Either update the retained CTF boundary or replace the date claim with an
explicit source snapshot, for example:

```text
Current through the audited IA/CTF/NDC baseline ending at CTF-R19a and the
SDP boundary ending at SDP-R18b; later CTF/SDP results are intentionally
excluded.
```

If CTF-R19b is added as recommended, name that endpoint. Record the excluded
tranche in the provenance companion so omission cannot be mistaken for
oversight.

## 3. Context-Completeness Findings

### X1. Repair the signed-state / clock-residue collision on $r$

**Priority: blocking.**

Section 2 uses $r_i$ for signed descent states in the $\Psi_s$ recurrence,
then declares $r_t:=[tz]_u$ for the fixed-clock Knight residue. SDP-R5 and
SDP-R6 subsequently use $r_i$ again as an orbit state. A standalone reader
cannot type the later congruences unambiguously.

Give the clock residue a distinct symbol, such as $r_t^{\mathrm{clk}}$, or
rename the signed state consistently. Ripple the choice through
$E_i^{\mathrm{desc}}$, $\mathcal P_L$, the semimodule Apéry data, and the
SDP-R5--SDP-R6 displays.

### X2. Complete the basic dictionary for rotated numerators and signed odd part

**Priority: blocking.**

The packet uses but never defines:

- $\rho_j(w)$; state $\rho_j(w):=\rho(w^{(j)})$;
- $\kappa_j$ in the entrance recurrence; type it as the integer lift/carry
  determined by that equality; and
- $\operatorname{odd}(m)$; state
  $\operatorname{odd}(m)=m/2^{\nu_2(m)}$ for nonzero $m$.

It would also help to define “primitive/least-period” once as “not a proper
cyclic repetition,” because that hypothesis controls several promoted
classifications and cap-descent consequences.

### X3. Fix the CTF-R1b cap-window domain

**Priority: blocking.**

The dictionary defines $\operatorname{Cap}_k(L)$ only for $0\le k\le H$,
but CTF-R1b invokes $\operatorname{Cap}_{B-1}(L)$ for every $B\ge1$. The
canonical theorem supplies the missing convention:

```math
\operatorname{Cap}_{B-1}(L)=\mathbf v(L)
\qquad\text{when }B-1\ge H.
```

Add it either to the cap definition or locally to CTF-R1b.

### X4. Type the noncoprime potential statement completely

**Priority: major.**

IA-R3.8 introduces $q$ and $\mathbf r$ without quantifiers and changes the
canonical source's displayed sign. The source statement is existential with
$q\in\mathbb Z$ and $\mathbf r\in\mathbb Z^d$, together with a gauge
ambiguity. IA-R3.9 is meaningful only for such a potential representative.

State the quantifiers and convention explicitly. The sign of an existential
integer $q$ can be absorbed by renaming it, but silently changing it makes
comparison with the canonical gauge relation needlessly unsafe.

### X5. Replace opaque CTF local shorthand by typed formulas

**Priority: major.**

Three retained CTF blocks still require the source file:

- CTF-R2 does not define the entrance block length $\ell$, its residuals
  $\Theta_j$, or the meaning of $\sigma\in\{1,2\}$;
- CTF-R3b refers to a “proper radius-$r_*$ two-sided CRT window” without
  defining properness or writing the combined interval/class condition; and
- CTF-E19 classifies roots by those equal-radius windows, so its four-way
  partition is not internally reproducible.

The earlier backward/forward inequalities provide most of the needed
material. Add one common definition of a proper two-sided window and define
the CTF-R2 local block variables where they enter.

### X6. State imported hypotheses instead of naming unavailable imports

**Priority: major.**

The following phrases do not meet the packet's internal-consumability rule:

- “conditional on the verified basin below $2^{71}$” in IA-R3.25;
- “the imported verified basin and Hercher bound” in IA-R9.0; and
- “the imported all-sign Baker constant is not numerical here” in SDP-R13.

For the first two, state the imported hypotheses mathematically: the exact
verified-convergence range and the exact imported odd-member lower bound.
For SDP-R13, either state the effective determinant theorem with its
hypotheses and symbolic constant, or remove the uninstantiated ceiling claim.
An unavailable constant plus an unnamed theorem is not usable packet state.

Names such as Brox and Knight may remain as provenance after the packet has
given the actual formulas; they should not carry a missing hypothesis or
conclusion.

### X7. Resolve the negative-repayment variable mismatch

**Priority: major.**

NDC-R2 defines the magnitude vector $\mu$ but ends with an odd-state
recurrence in $y_t$; NDC-R2a then defines $m^-:=\min_t y_t$. The earlier
dictionary already used $y$ for a different rational Green response. State
the bridge-gauge relation from $\mu$ to the negative odd magnitudes, or use a
distinct magnitude symbol consistently in NDC-R2--NDC-R2a.

### X8. Complete or remove the SDP-R13 prose-only clauses

**Priority: major.**

The rank-three CRT and unique-tight equation are locally stated, but two
retained clauses remain source pointers:

- “the strict branch has an effective finite ceiling” gives neither the
  bound nor a fully stated imported theorem; and
- the prime-allocation law does not define the prime $\ell$, the relevant
  coefficient triple, or “least coefficient valuation.”

The disposition audit already required the prime-allocation law to be
symbolized or removed. Apply that disposition literally.

### X9. Correct the open CTF-C2 formulation

**Priority: blocking.**

Section 7 says its displayed implication is equivalent to the prose claim
that a profile supports the CTF-R2 pins, CTF-R3 closure, and the canonical
budget. The antecedent displayed there includes only positive integral
repayment, cap-primitivity, and a generic positive circuit with determinant
products. It does not include the CTF-R2 pin factorizations, the full CTF-R3
closure identity, or a separately defined canonical boundary budget.

Therefore the formula is not the stated equivalent formulation. Import the
exact pin/closure/budget system, or weaken the prose and label the displayed
rank bound as a distinct stronger conjecture. Do not alias it to canonical
CTF-C2 without proving equivalence.

### X10. Make the retained historical guards internally typed

**Priority: major for a standalone packet.**

The historical section has the right compression policy but three entries
still depend on source-local domains:

- CBR-C2 names contracted spans, Knight positions, CRT pins, and a certified
  witness without defining their construction or displaying the witness
  bridge;
- CRF-R30 quantifies over “neighboring ordered standard-pair words” without
  defining the base pair and the left/right update grammar; and
- SP-R13 invokes the “one-residue active-window regime” without stating its
  exact hypotheses.

Add the minimum family definitions needed to type the displayed implication.
For CBR-C2, either include one exact bridge/certificate or state only the
fully quantified finite theorem whose objects are defined in the packet.
These rows are supposed to prevent route reuse; an opaque family name does
not do that reliably.

### X11. Minor corrections

- Repair SDP-R4's display from `D<0,quad H=0,quad0<z<u` to valid math.
- Define $e_2$ as the temporal standard basis vector in CBR-R1.
- In IA-R5.15f, define “neutral contracted segment” algebraically or remove
  the tuple; physical/temporal lengths and endpoint-source names alone do not
  state its hypothesis.
- If $O(1)$ is retained in CTF-R18c, say which parameters its constant is
  uniform in.

## 4. Material That Correctly Stayed Out Under The Initial Scope

The following omissions are consistent with this pass and should not be
reintroduced merely for completeness:

- SDP-R18c--SDP-R18e and their new removable-filter/principal-cone
  consequences;
- CTF-E20--CTF-E21 once the exact CTF-R19b boundary is retained;
- diagnostic CTF panels without a lasting theorem or false-route boundary;
- proof transcripts, computation commands, and artifact inventories; and
- frozen selector, word-floor, ABC, or prime-local subresults that neither
  feed the retained spine nor close a route at a sharper boundary than the
  packet already states.

The packet is right to keep the finite layer small. The repair should add
missing mathematical state, not restore Packet 08's broad census catalog.

## 5. Recommended Repair Order

1. Fix the dictionary collisions and missing cap/import conventions
   (X1--X7).
2. Import CTF-R19a.3--CTF-R19a.4 and the compact CTF-R19b theorem/boundary
   (C1--C2).
3. Add one compact CTF-R15b--CTF-R17a bridge block and correct the open
   CTF-C2 statement (C3, X9).
4. Decide whether the packet is repository-current or deliberately
   SDP-workspace-local; then add or explicitly exclude the three Direction
   05 interfaces (C4--C5).
5. Complete the historical-family definitions and remove the remaining
   prose-only SDP-R13 clauses (X8, X10).
6. Rerun the existing tag, fence, notation, and link checks after editing.

After those repairs, Packet 09 should meet the intended formula-first target
without materially expanding its empirical or historical bulk.

## 6. Final Validation

Packet 09 v3 passes the repaired review boundary:

- all 164 equation tags are unique;
- all 614 Markdown fences form 307 balanced pairs;
- the packet contains no Markdown links or unavailable path references;
- the project math-repair checker reports no changes for the packet and
  reconciled current documents;
- every local link added or retained in the reconciled documents resolves;
  and
- `git diff --check` reports no whitespace errors.

The packet is not a proof ledger and cannot make every imported derivation
standalone. It now supplies at least one defining phrase, formula, or exact
hypothesis wherever a retained statement otherwise depended on outside
context.
