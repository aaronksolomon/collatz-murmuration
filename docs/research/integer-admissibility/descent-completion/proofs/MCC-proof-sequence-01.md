# MCC full-zero proof sequence — 01

Date: 2026-09-18. Status: first coordinated theory round completed; intermediate
proof skeleton with unresolved existence obligations, not a completed proof.
User authorized coordinated external GPT-6 theory work
and bounded, question-driven probes. Primary owner: descent and completion.

## Baseline and exact target

Import [SP15-SH-02](../../shared-research/state-packets/drafts/SP15-SH-02.md)
and [SP15-DC-04](../state-packets/drafts/SP15-DC-04.md), with the additional
[TRA-S120–S126](../../shared-research/tractable-row-atlas/results/tra-mcc-results.md)
and [RR-R12–R16](../relative-response/results/relative-response-results.md).
All sign, gcd, rooting, integrality and cycle-scale hypotheses remain explicit.
The fixed-row initial domain is $0<z<u$, $\gcd(u,z)=1$, $D=2^{u+z}-3^u>1$.
This attempt does not extend the result to every Collatz row by assertion.

1. **Imported:** a hypothetical full zero gives an integral positive odd-state
   vector and an ideal $I$ in the finite legal lattice.
2. **Imported:** choose an inclusion-minimal zero below $I$. If independent
   no-wrap exclusion applies on this row, that minimal zero is exposed.
3. **Open target:** exclude such an exposed minimal zero by constructing a
   proper neutral upper filter, or by another zero-specific contradiction.
4. **Imported conditional conclusion:** MCC together with independent ER
   excludes zeros on that row. A proof of MCC alone leaves no-wrap zeros to
   independent exclusion. The current packets do not prove ER on all rows.

The direct construction must produce an attained legal mass $mD$, $m>0$,
retaining a nonempty child. Carry admission, an integral unrestricted source,
a threshold decomposition of an already supplied carry, and the existence of
some minimal zero are not constructions. Proper ideal descent increases the
canonical root state; it must not be mislabeled numerical state descent.

## Selective outcome tree

Design for the expected hard outcome: a condition survives but does not force
legal source existence. Nodes are theory assignments, not automatic probes.

| Node and discriminator | Preserved payload | Successor or terminal conclusion |
|---|---|---|
| P1: full-zero hypothesis forces an attained proper neutral source on a stated class | Explicit map/existence proof, all hypotheses, rank decrease | P3 adversarial proof audit; then P4 determine exact row coverage and ER debt |
| P1: proposed condition is equivalent to neutrality/minimality or only necessary | Exact equivalence and surviving free variable/fiber | P2 isolate a further consequence of integer parent states that fails on the preserved occupied-phase control |
| P1: a construction fails on an actual positive exposed full zero | Exact legal parent, zero certificate, exhaustive mathematical no-descendant certificate | P3 validate a genuine MCC counterexample; if valid, terminal falsification and P4 isolate a neighboring non-MCC mechanism |
| P1: construction fails only on a rational nonzero-phase or signed parent | Exact witness and failure step | P2 test whether zero-specific integer states remove that failure; otherwise state a scoped method limit |
| P2: minimality plus full integrality forces an incompatible structural property | Quantified lemma and contradiction, or explicit lower/upper bounds with firing domain | P3 audit; P4 export the excluded class and precise surviving class |
| P2: a relaxation supports arbitrarily complex minimal states or an admitted free mode | Exact counterfamily or mathematical relaxation and omitted constraint | P3 verify the method limit; P4 add the named omitted constraint or pursue its independently stated neighboring theorem |
| P2: argument supplies only a stronger necessary condition | Exact invariant, comparison to all supplied imports, nonempty formal survivor description if known | P4 attempt contradiction with one named independent bound; otherwise terminal partial theorem with explicit residual implication |
| P3: proposed proof has a repairable gap | Smallest unsupported implication and countercase | Return to P1/P2 on that implication only, not a fresh broad survey |
| P3: proof or method-limit theorem survives audit | Complete derivation and precise scope | Promote after local verification; P4 closes coverage or records the remaining theorem debt |
| Any: missing dependency, invalid model configuration, truncated output or unavailable API | Exact dependency/request/partial return and status | Repair the same assignment; if externally blocked, retain runnable package without substituting a weaker model |
| Optional bounded probe has no firing population | Exact tested predicate/domain and vacuity certificate | Return to the analytic conditional question; no inference toward MCC |

P4 is a named continuation: determine whether the surviving class is no-wrap,
exposed with unlocalized source, or outside the proved sign/gcd regime; state
one exact successor implication with inherited hypotheses. A failed heuristic
is not a global impossibility theorem. No global research direction is retired.

## First theory round

Two independent external passes received the same complete baseline: P1 targeted
full-zero legal descent; P2 started at an inclusion-minimal zero and sought a
structural contradiction or a rigorous nearby method limit. A third pass audited
and extended the exact response-prefix mechanism. A fourth pass audited all
three returns and derived the globally constrained four-column completion test.
All four completed without truncation. All external calls used GPT-6 Astra with
highest reasoning accepted by the live API (`xhigh` after it rejected the
documented `max` setting); no model substitution or lower accepted effort.
No numerical probe is launched until a concrete predicate, finite budget,
controls and branch-mapped preregistration exist.

Prompts and baseline assembly preserve original source text. Operational
configuration, request verification, hashes, sessions, logs and return status
belong in the [round manifest](../../../../../working_data/descent-completion/mcc-push/notes/push-summary.md).
Substantive theory returns are recorded sequentially in the DC work ledger;
verified reusable mathematics goes to its proper existing result owner.

## Verified checkpoint

The [relative-response results](../relative-response/results/relative-response-results.md)
now supply `RR-R17`–`RR-R22`; the minimality-side addition is
[DX-R17](../../direct-exclusion/preimage-cover/results/DX-factor-results.md#dx-r17--physical-low-height-occupancy-and-dyadic-mass).
The arbitrary-height factor bound and quadratic rise restriction returned by
P2 were already `DX-R1` and `DXF.C6`–`DXF.C7`; they are not new progress toward
a general minimal-zero contradiction.

Fix a hypothetical exposed $L\in\mathcal Z_{u,z}$, write
$x_t=X_t^{\mathrm{odd}}(L)$ and
$m_{\max}=\lfloor E(I(L))/D\rfloor$. For a positive integer
$m\le m_{\max}$, the proof sequence is now:

1. **Open existence premise:** find an $m$ whose forced response survives
   sufficiently far. The recurrence is
   $f_0=4m$, $k_t=\nu_2(x_t+f_t)$,
   $f_{t+1}=(3f_t+2^{k_t}-1)/2^{g_t(L)+1}$.
2. **Proved (`RR-R18`):** full local integral survival and $k_t\le L_t$
   give a legal displayed child $K_t=L_t-k_t$, $K_u=0$, even before a
   terminal anchor. Its removed mass $M$ satisfies
   $M-mD=2^{n-2}(f_u-f_0)$.
3. **Proved conditional closing, two alternatives:**
   `RR-R19` gives a four-column completion interval of width
   $<(119/128)2^{n-2}$; target admission plus full survival forces $M=mD$.
   Alternatively `RR-R21` forces closing from a bounded anchored survivor
   whose endpoints share
   $b_*:=\max\{1,\lceil\log_2(u/3)\rceil\}$ physical parity bits.
4. **Proved exact tail test (`RR-R22`):** after $u-4$ surviving steps,
   the remaining target has a unique candidate expansion as four increasing
   dyadic powers with coefficients $27,9,3,1$. Four valuation/subtraction
   steps decide whether it respects the legal height bounds and closes.
   The target's interval membership alone does not prove successful extraction.
5. **Imported:** successful closing gives a proper nonempty zero child and
   contradicts inclusion-minimality. On rows with independent ER, this gives
   the stated conditional full-row exclusion. Neither open premise in steps
   1 or 3 has been discharged uniformly.

The alternative exact formulation is
$\operatorname{Surv}_{b_*}(L)=\operatorname{NeuMult}(L)$ (`RR-R20`–`RR-R21`).
Showing initial occupancy and persistence through these dyadic lifts is
equivalent to neutral-child existence. The formulation does not reduce the
logical strength of MCC by itself.

```mermaid
flowchart TD
    A[Hypothetical exposed minimal full zero] --> B[Bounded multiplier candidates]
    B --> C{Forced prefix survives?}
    C -->|Yes| D{Tail target in legal mass interval?}
    D -->|Yes| E{Four forced extractions pass?}
    E -->|Yes| F[Proper full-zero child: contradiction]
    C -->|No| G[Exact first prefix failure]
    D -->|No| H[Exact interval miss]
    E -->|No| I[Exact cap or residual obstruction]
    G --> J[Open: prove at least one candidate avoids all failures]
    H --> J
    I --> J
```

## Surviving questions and scoped limits

The expected adverse outcome was reconstruction without existence, and that
is the present outcome. The useful payload is the exact obstruction system,
not a full-zero witness or an exclusion of every method. In particular:

- `RR-R17.3` excludes exact isolation by $[0,E]$ and $[0,S_+]$ at spacing
  $2^{n-2}$ once support is at least $33$, and at spacing $2^{n-1}$ once
  support is at least $97$. The cycle-support import supplies these thresholds.
  This says nothing against a translated prefix interval or spacing $2^n$.
- `RR-R20` proves that, when $m_{\max}<2^{n-1}$, changing a multiplier
  while retaining the same child cannot repair a failed terminal parity lift.
  `RR-R21.6` supplies that range for $u\ge1024$ using CC-R11.
- The four-column test reconstructs $u-4$ odd positions before its short
  tail certificate. The logarithmic continuation also follows a full surviving
  period. Neither is a logarithmic total decoding procedure.
- The local source-hole example in `RR-R19.7` lacks a globally reachable
  full-zero prefix. It cannot falsify the globally constrained continuation
  claim or MCC.

| Successor node and discriminator | Payload and next disposition |
|---|---|
| P5: Does global full-zero prefix reachability plus target admission rule out every first failed extraction in `RR-R22`? | If proved, export interval admission as a sufficient completion criterion and proceed to P6. If a globally reachable hole is proved, preserve its exact prefix and residual and terminally refute only that shortcut; P6 must seek a different candidate. If only local data realize a hole, export the missing global congruences as the explicit unrealized condition; no falsification follows. |
| P5a: After three legal extractions, must the last positive residual be a power of two within its height bound? | A proof closes this terminal obstruction class and returns to P5's earlier cap/residual failures. A globally realized odd factor greater than one refutes this restricted shortcut and routes to P6. A formal odd factor without reachability records only an unoccupied obstruction system. |
| P6: Must some $1\le m\le m_{\max}$ reach an admitted, successfully decoded prefix, or equivalently occupy the final dyadic survivor set? | A uniform proof establishes MCC in the stated row domain; combine only with licensed ER. A counterexample requires an actual positive exposed full-zero parent and complete absence of children. If the argument merely rewrites the spectrum, terminate that attempt as an exact characterization with the unproved existence implication explicit. |

P5a is a selective analytic subquestion, not a claim that eliminating the last
residual alone proves MCC. No numerical probe was launched in this round:
small-row nonzero-phase controls cannot answer the retained full-zero
reachability question. The existing notebook remains useful for those controls,
with its phase and scope distinctions intact.
