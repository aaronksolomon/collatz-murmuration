# Integer Admissibility Directions 06 — Loss-Ladder Closure

Date: 2026-08-02

Status: frozen 2026-08-03; superseded by
[`ia-directions-07.md`](./ia-directions-07.md); not a proof claim

Supersedes:
[`ia-directions-05.md`](./ia-directions-05.md)

Previous reorientation snapshot:
[`ia-sdp-filter-program-reconciliation-2026-08-01.md`](../snapshots/ia-sdp-filter-program-reconciliation-2026-08-01.md)

Current reconciliation snapshot:
[`ia-loss-ladder-program-reconciliation-2026-08-02.md`](../snapshots/ia-loss-ladder-program-reconciliation-2026-08-02.md)

## 1. Objective And Epoch Change

The objective remains full exclusion of nontrivial positive integer cycles.
Direction 05 correctly identified full-$D$ neutral-filter existence as the
coprime bottleneck. The proved loss ladder now resolves that bottleneck into
two more exact tasks:

1. higher-rung comparability; and
2. ground-rung exclusion.

This is a strategy refinement inside the signed-descent
semimodule/filter architecture, not a new obstruction coordinate or a new
research program.

The active strategic choice is:

> First prove that every cycle-facing decoded rung above zero contains a
> decoded lower-rung ideal. Then exclude the unique possible ground-rung
> decoding. Treat the sheet no-new-level problem as the next branch and the
> cap conjectures as stronger secondary specializations.

[`State Packet 09`](../state-packets/ia-state-packet-09.md) is the
**pre-ladder** task-neutral handoff. It remains frozen provenance. The
post-Packet-09 loss-ladder audit and the governing results files supply the
new theorem state until a later task-neutral packet is explicitly prepared.

## 2. Status And Evidence Discipline

This document uses:

- $[\mathrm P]$ for repository-proved or imported-proved statements under
  their stated hypotheses;
- $[\mathrm C]$ for computer-assisted proved statements on an exact finite
  domain;
- $[\mathrm E]$ for finite or sampled empirical findings;
- $[\mathrm O]$ for open theorem interfaces;
- $[\mathrm N]$ for falsified or insufficient mechanisms; and
- $[\mathrm H]$ for explicitly heuristic program interpretations.

The governing mathematical sources are:

| Source | Role |
|---|---|
| [`ia-canonical-results.md`](../ia-canonical-results.md) | Canonical `IA-R1`--`IA-R9` theorem families. |
| [`signed-descent-polygon-results.md`](../signed-descent-polygon/signed-descent-polygon-results.md) | Coprime semimodule/filter geometry, positive Frobenius mass, loss ladder, no-wrap restrictions, and fixed-row rung window. |
| [`signed-descent-noncoprime-results.md`](../signed-descent-noncoprime/signed-descent-noncoprime-results.md) | Full torsion-sheet positive lift, reduced-ray floor invariance, no-new-decoding gate, and scoped low-rung sheet restrictions. |
| [`packet-09-assessment-proof-audit-2026-08-02.md`](../signed-descent-polygon/packet-09-assessment-proof-audit-2026-08-02.md) | Claim, dependency, overlap, and symbol audit for the received ladder return. |
| [`cap-tower-first-return-results.md`](../cap-tower-first-return/cap-tower-first-return-results.md) | Exact cap deletion, endpoint flux, first-return pins, and stronger cap conjectures. |
| [`theory-result-index.md`](../../theory-result-index.md) | Canonical index of named proved results and their hypotheses. |
| [`empirical-result-index.md`](../../empirical-result-index.md) | Canonical index of promoted empirical findings and exact finite boundaries. |

Directions select work; they do not broaden theorem scope. In particular,
the endpoint-zero hypothesis of `SDN-R7b`, the imported hypotheses of the
positive descent floor, and every finite-certificate boundary remain
explicit.

## 3. Established Program Spine

The following reduction is established in the scopes of the named results.

1. $[\mathrm P]$ A hypothetical positive integer cycle supplies a legal
   bridge and one cyclic obstruction of order $D=2^n-3^u$.
2. $[\mathrm P]$ Transfer, Green, repayment, carry, Knight, semimodule,
   filter, sheet, cylinder, interval, cap, and toric formulations are exact
   views of that determinant-$D$ system where their connectors apply.
3. $[\mathrm P]$ The imported cycle-scale results force a large least
   period. Under the stated SDP-R8/SDN-R8 imports, every hypothetical
   positive least-period cycle has descent rank at least $41$.
4. $[\mathrm P]$ On a coprime positive row, `SDP-R18`--`SDP-R18e` identify
   legal profiles with gap ideals, legal children with upper-filter
   deletions, and filter characters with ordered principal-cone paths.
5. $[\mathrm P]$ `SDP-R18f` lifts filter neutrality to divisibility of a
   positive Frobenius mass by the full determinant.
6. $[\mathrm P]$ `SDP-R18g` proves

   ```math
   W_{+}(I(L))
   =
   W_{\mathrm{ground}}(n,u)
   +
   24D\operatorname{lev}_{4D}(L),
   ```

   and

   ```math
   x_0(L)
   =
   X_\star(n,u)-4\operatorname{lev}_{4D}(L)
   ```

   for every nonzero full-zero legal profile. Each decoded rung contains at
   most one rooted profile.
7. $[\mathrm P]$ Every nonempty neutral upper filter has mass $24jD$ for a
   unique $j\ge1$. Thus a proper neutral child is exactly a contained decoded
   lower rung.
8. $[\mathrm P]$ `SDP-R18h` proves the strengthened no-wrap criterion,
   one-bottom-gap restriction above level one, ground separation gate, and a
   polynomial fixed-row candidate window.
9. $[\mathrm P]$ `SDN-R3a` gives the same positive ladder for the full sheet
   character. `SDN-R7a` proves that the quotient ladder is invariant along a
   reduced ray and that a least-period noncoprime candidate must be a
   genuinely new cofactor decoding absent on the reduced row.
10. $[\mathrm P]$ `SDN-R7b` forces low-rung rigidity only in the
    endpoint-zero concatenated reduced-block domain. General seam-height
    transport remains open.

The formal coordinates are therefore sufficient. The remaining positive
problem is coercive comparability and arithmetic exclusion inside the
decoded rung sequence.

## 4. Lead Coprime Closure Pair

Let $\operatorname{Rung}_D(n,u)$ be the decoded full-zero rung set from
`SDP-R18g`. For $j\in\operatorname{Rung}_D(n,u)$, write
$L_j^{\mathrm{lad}}$ for its unique rooted legal profile and
$I_j^{\mathrm{lad}}:=I(L_j^{\mathrm{lad}})$ for its gap ideal.
Here **cycle-facing** means that the profile is being considered under the
positive integral least-period hypotheses and imports that supply the
descent floor; it does not silently broaden those hypotheses to every
full-zero legal profile.

### IA-06/D1 — Higher-Rung Comparability

$[\mathrm O]$ Prove that every cycle-facing decoded rung $j\ge1$ with the
required descent floor contains a decoded lower-rung ideal:

```math
\boxed{
j\in\operatorname{Rung}_D(n,u),
\quad
j\ge1,
\quad
\delta(L_j^{\mathrm{lad}})\ge41
\Longrightarrow
\exists\,i\in\operatorname{Rung}_D(n,u):
0\le i<j,
\quad
I_i^{\mathrm{lad}}\subsetneq I_j^{\mathrm{lad}}.}
```

Equivalently, $I_j^{\mathrm{lad}}$ has a proper upper filter of mass
$24(j-i)D$. No cap shape is required.

The theorem must explain ordered comparability, not merely divisibility or
the existence of many abstract subsets. The complete legal language may be
exponential, but the full-zero candidate sequence is polynomially bounded
and has at most one rooted profile per rung.

### IA-06/D2 — Ground-Rung Exclusion

$[\mathrm O]$ Prove that no cycle-facing legal profile occupies rung zero:

```math
\boxed{
0\notin\operatorname{Rung}_D(n,u)
\quad
\text{on the hypothetical positive-cycle branch}.}
```

A stronger acceptable theorem may exclude every full-zero ground profile
with $\delta\ge41$. The proved ground gate already supplies

```math
\varepsilon_{n,u}
>
\log_2\!\left(\frac{49}{48}\right),
```

and, under the verified basin import, pushes a ground-rung cycle to extremely
large $u$. These are localization constraints, not closure.

### Closure Logic

If IA-06/D1 holds, repeatedly pass to a comparable lower decoded rung.
Every child is again a nonzero positive integral full-zero profile on the
same coprime row. Any proper-power multiplicity would divide
$\gcd(n,u)=1$, so the child word is least-period; it is nontrivial on the
SDP-R18 domain. The positive descent floor therefore reapplies under its
stated imports. The rung index decreases and eventually reaches zero.
IA-06/D2 then gives a contradiction.

The pair IA-06/D1--D2 is strictly weaker than `CTF-CF41`: a cap theorem
would supply a particular neutral filter and would also exclude the ground
rung, while the pair permits any legal comparable lower ideal.

## 5. Proof Architecture For The Coprime Pair

The accepted working split is by interior boundary complexity.

| Region | Proved restrictions | Theorem-facing task |
|---|---|---|
| Ground rung | One target quotient and at most one decoded rooted profile; positive separation gate; no proper neutral child can exist. | Exclude the exact ground remainder arithmetically or dynamically. |
| No-wrap, level at least one | At least two bottom gaps force level one; every no-wrap level at least two has exactly one bottom gap. | Classify one-bottom-gap atoms and level-one multi-bottom profiles. |
| Wrap / skip-multiple | A proper filter can reach mass at least $24D$, but an atom would skip every permitted multiple. | Prove ordered multiple hitting or carry contraction. |
| Sparse nonterminal boundary | Complementary resultants give explicit finite reductions in their proved scopes. | Extend only after terminal and legality hypotheses are closed. |
| Complex boundary | Many ordered legal filter paths are available. | Convert path structure into one exact $24jD$ hit. |

The sparse/complex split is $[\mathrm H]$ until a theorem proves a
dichotomy with an exhaustive legal population. It authorizes proof
development, not a strategy-selecting computation.

The global binary--ternary carry between adjacent rungs is

```math
D(x+4)-Dx
=
4D
=
2^{n+2}-4\cdot3^u.
```

CTF digit/debt and SDP principal-path coordinates may be used as local
coordinates for this exact transition. Any such use must return a contained
legal lower-rung ideal.

## 6. Next Branch — Sheet No-New-Level Rigidity

The noncoprime branch shares the same quotient ladder but has an additional
cofactor-decoding problem.

### IA-06/D3 — No-New-Level Theorem

$[\mathrm O]$ Strengthen the proved `SDN-R7a` gate to an exclusion or legal
descent theorem:

```math
\begin{gathered}
D_{\mathrm{red}}x
\text{ does not decode on the reduced row},\\
D_{\mathrm{cof}}D_{\mathrm{red}}x
\text{ decodes to a least-period full-row candidate}
\end{gathered}
\Longrightarrow
\text{classified resonance, proper period, or comparable lower sheet rung}.
```

It is insufficient to project to the scalar core modulo
$D_{\mathrm{red}}$. The proof must retain the full sheet character and the
cofactor coupling.

### IA-06/D4 — Seam-Height And Ground-Sheet Rigidity

$[\mathrm O]$ Extend the `SDN-R7b` oscillation gate from endpoint-zero
concatenated blocks to arbitrary torsion-sheet profiles with nonzero internal
seam heights. Then:

1. combine it with proper-period reduction and the reduced-front exclusion;
2. control mixed seam--interior cancellation;
3. exclude the remaining ground-rung sheet decoding; and
4. reduce every surviving higher rung by a neutral sheet filter or a proper
   period.

The proved pure-seam gate is necessary only. It does not classify mixed
cancellation, and `IA-R3.21` may not be invoked outside its endpoint-zero
scope.

## 7. Secondary Cap And Arithmetic Interfaces

### IA-06/D5 — Supporting Legal-Filter Connectors

The following remain mathematically live but secondary:

- `CTF-CF41`, the rank-$41$ cap-flux theorem;
- universal proper-cap descent `CTF-C1`;
- primitive cap classification `CTF-C2`;
- principal-cone and prime-power coordination into one full-$D$ filter;
- one-bottom-gap Ferrers/carry classification;
- complementary resultants on sparse boundaries; and
- interval transfer, peel debt, tight rays, and low-height pins.

A result in this group changes the active architecture only if it proves
IA-06/D1 or IA-06/D2, supplies the sheet theorem IA-06/D3--D4, or proves a
strictly stronger statement with the same closure consequence.

Cap deletion is not rank descent: `SDP-R18c` proves that it weakly increases
the exterior generator count. Proper-quotient cancellation is not
full-$D$ closure: `CTF-R19b` supplies unbounded-rank projected atoms. These
negative boundaries remain mandatory audits.

## 8. Active Debts

| ID | Priority | Exact debt | Discharge condition |
|---|---|---|---|
| IA-06/D1 | P0 | Higher-rung comparability | Every cycle-facing decoded rung $j\ge1$ contains a decoded lower-rung ideal. |
| IA-06/D2 | P0 | Ground-rung exclusion | No hypothetical positive-cycle profile decodes at rung zero. |
| IA-06/D3 | P1 | Sheet no-new-level rigidity | Every genuinely new cofactor decoding is excluded, periodic, or supplies legal sheet descent. |
| IA-06/D4 | P1 | General seam-height and ground-sheet rigidity | Extend low-rung oscillation beyond endpoint-zero blocks and close mixed seam--interior and ground-sheet survivors. |
| IA-06/D5 | P2 | Supporting cap/full-$D$ connector | Prove a cap, path, resultant, prime-power, or local theorem that discharges D1--D4. |

IA-06/D1 and IA-06/D2 are the governing coprime pair. IA-06/D3 and
IA-06/D4 are next. IA-06/D5 contains stronger or supporting alternatives
and must not displace the lead pair without a proved connector.

## 9. Legacy Conjecture Dispositions

Direction 05 remains the full provenance record for `IA-CJ1`--`IA-CJ7`.
Those compatibility labels remain unproved and cannot enter a theorem
dependency chain.

| Legacy label | Direction 06 disposition | Current role |
|---|---|---|
| `IA-CJ1` | Demoted; open | Peel/interval support under IA-06/D5. |
| `IA-CJ2` | Discarded from the active program; open | Frozen source-local reflected-minimizer interface. |
| `IA-CJ3` | Discarded from the active program; open | Frozen source-local rooted-coding interface. |
| `IA-CJ4` | Live but refined | Subsumed by IA-06/D3--D4; constant-block proper powers are one allowed sheet outcome. |
| `IA-CJ5` | Stronger secondary alternate | Universal cap descent under IA-06/D5. |
| `IA-CJ6` | Demoted; open | Primitive cap classification under IA-06/D5. |
| `IA-CJ7` | Supporting interface | Legal full-$D$ filter extraction must now land on a comparable lower rung. |

No disposition asserts that a discarded or demoted mathematical statement is
false.

## 10. Immediate Work Order

1. Attack IA-06/D1 as an ordered-rung theorem. Separate the one-bottom-gap
   no-wrap class, level-one multi-bottom class, and wrap/skip-multiple class.
2. Attack IA-06/D2 through the exact ground mass and quotient. Preserve the
   proved separation and basin gates as hypotheses or lower bounds, not as a
   claimed contradiction.
3. Develop IA-06/D3 using the full sheet positive character and
   fixed-numerator decoding. Do not replace the cofactor by independent CRT
   components.
4. Develop IA-06/D4 by making seam heights part of the oscillation state.
   Keep the endpoint-zero `SDN-R7b` theorem at its exact scope.
5. Use cap flux, principal-cone paths, resultants, and prime-power gates only
   as proof mechanisms for items 1--4.
6. Prepare a later task-neutral state packet only after the Direction 06
   theorem state and open interfaces are stable. Do not rewrite Packet 09.

## 11. Computation And Promotion Gates

Computation remains agnostic and theorem-facing. A new probe must declare:

1. the exact structural predicate and falsification witness;
2. the decoded rung or sheet population being tested;
3. whether the domain is exhaustive or sampled;
4. the exact arithmetic model and all imported bounds;
5. durable streaming rows, counters, best/worst witnesses, and metadata;
6. a detached launch and auditable log; and
7. one factual multi-run summary with reproduction commands.

Priority computations are limited to exact certificates for a proved
finite reduction, direct tests of a precisely stated comparability lemma, or
falsification of a proposed ground/seam rigidity statement. Broad legal-word,
rank, residue, or filter censuses remain paused.

Finite emptiness does not select the proof architecture. Resultant and
low-area certificates calibrate sparse boundaries but do not establish the
uniform ordered-multiple theorem.

## 12. Retained And Retired Routes

- Direction 05's full-scale neutral-filter statement is retained as an
  equivalent umbrella, now resolved into IA-06/D1--D2.
- `CTF-CF41`, `CTF-C1`, and `CTF-C2` are retained as stronger secondary
  questions.
- Cap deletion as rank descent remains retired.
- Proper-quotient atom rank as a full-$D$ closure mechanism remains retired.
- Coprime rank three remains closed.
- Generic zero-sum counting is not a lead route: the full-zero equation
  already compresses an exponential legal language to a polynomial candidate
  window.
- Floor-only fixed-basin closure remains unavailable on near-critical rows.
- The positive ladder does not change the separate all-rank negative
  classification debt.
- New equivalent obstruction dictionaries are not a priority. Work must
  prove comparability, exclusion, or sheet rigidity.

## 13. Handoff And Update Discipline

The active work ledger for a module is named by that module's README.
Substantial theory-agent returns are preserved as dated snapshots and
recorded in the active append-only ledger before promotion. Proved statements
belong in the relevant results file, and every new named proved result belongs
in the theory result index.

Packet 09 is the pre-ladder state packet. Direction 06 and its reconciliation
snapshot preserve the immediately preceding loss-ladder strategy. Current
strategy is governed by the stable
[`IA directions pointer`](../integer-admissibility-directions.md), which now
selects Direction 07. This frozen epoch is not updated in place.
