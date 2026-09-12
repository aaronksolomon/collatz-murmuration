# Negative Prefix And Deletion Audit

Date: 2026-09-10. Status: preregistered, user-authorized local sequence.
Owner: TRA. Governing outcome tree: work 02, Entry 10, N0–N4.
Imports: TRA-S74, S76–S84 with their exact word-arithmetic hypotheses.
No canonical direction change or physical-row census is made here.

## Question And Sequence

The new normal form makes capture and deletion different exact predicates.
Test the adverse branches before treating the observed templates as complete.

- NP0: trace each of the 17 terminal magnitudes until an exact repeated
  integer state, preserving transient, cycle length, odd count and itinerary.
  This classifies these finite forward orbits, not arbitrary negative starts.
- NP1: annotate all 264 saved full heads and all 3048 saved capped records
  by negative start, first capture, terminal block, full-loop availability,
  and every distinct one-loop deletion. Repeated records retain their source
  domain. Known noncaptured small-rank heads are controls, not new failures
  of eventual stabilization.
- NP2: exhaust a bounded-budget, genuinely shrinking-slope panel using the
  exact numerator cap translated to negative starting magnitude. Test both
  capture and deletion against explicitly specified predecessor regimes.
  Continue through the declared panel after finite failures, preserving their
  rank/precision/budget strata; stop on an identity discrepancy or resource cap.

## Exact Domains And Predicates

Use the existing head class $\mathscr H_{k,s}$, with locally $s$ denoting
surplus. For NP2 let

```math
\begin{gathered}
K=\{2,\ldots,32,40,48,64,96,102,128,192,256,384,512\},\quad
\operatorname{Budget}\in\{6,8,10\},\quad s\in\{0,1,2,3,4\},\\
q_k=2^{\lceil\log_2(2k+3)\rceil},\qquad
x_k=\frac{\lfloor\log_2(3^{q_k})\rfloor+1}{q_k},\qquad
0<x_k-\lambda_3<1/q_k\le1/(2k+3).
\end{gathered}
```

The logarithm floor is computed exactly by integer bit length, not floating
point. Exhaust budget ten at surplus zero; recover the smaller budgets and
surplus classes by exact filtering. These are head-demand budgets, **not**
excess-padding budgets. They do not assert an actual row or compatible prefix.

TRA-S77 gives the exact candidate numerator progression. Translate each lift
to $\operatorname{HeadMag}=7+(v-\operatorname{HeadTarget}_k)/3^{U_0}$.
Generate its actual length-$3k+2$ negative itinerary, rejecting only forced
weight/order or budget violations. Attach a terminal word from TRA-S80 only
when its endpoint, weight, all incoming positions and full demand match.
Save every accepted full word. This is an exhaustive affordable-head search,
not a sample of negative starting states or an assumption of cycle convergence.

For each accepted or saved head, capture includes times $0$ through $3k+2$.
A deletable loop has length three, two odd bits, equal integer endpoints in
$\{-5,-7,-10\}$ and lies wholly within the compatible prefix. Test every
distinct deletion word. Repeated loop locations giving the same word are
counted but not duplicated. At $k=2$ report a base rank, not a failed deletion.
At $k>2$, verify composition, unchanged gap and incoming order at rank $k-1$.

NP2 records two budget predicates: the predecessor's demand at the original
$x_k$ against the same budget (frozen slope), and at $x_{k-1}$ against the
same budget (panel predecessor). Neither is silently substituted for the other.
For saved capped records use the original slope and compare both the source
budget and the rank-$k-1$ budget from the original excess-six policy. For saved
full heads use slope $65/41$ and their exact source demand as a tight budget;
this is an annotation convention, not the original full-class definition.
Preserve the first failing order facet and the signed margins for both budgets.

## Forecast And Outcome Routing

Expected adverse case: the small full inventory contains noncaptured heads;
capture may hold later without supplying budget-preserving deletion. Low
terminal complexity and finite capture do not imply a complete seed theorem.
The shrinking-slope panel may retain the old templates, expose new seeds,
or become empty at a tighter budget. No outcome is credited to physical
exclusion. Near-worst is a forecast, not a requirement that anomalies occur.

| Discriminator | Durable payload | Successor / exact scope |
|---|---|---|
| NP0 orbit repeats | Entire finite itinerary, transient, period and odd count | NP1/NP2 use the catalogue unchanged; no general convergence inference |
| NP0 reaches its cap | Unfinished terminal orbit and last state | Partial terminal classification; pause dependent phases, export the unresolved finite orbit |
| NP1/NP2 noncaptured head | Rank, start, full itinerary/word, terminal, budget, precision | N4: bound ranks of avoiding heads satisfying this exact corridor, or construct an unbounded family; one witness rejects only a stated cutoff |
| Captured but no complete loop | First capture and remaining prefix length | N3: bound late-entry ranks or produce an unbounded late-entry family; capture does not license deletion |
| Loop deletion fails order or budget | Deletion word, first order facet, both budget margins and predecessor slope | N3: prove the missing corridor/budget implication or an unbounded obstruction; distinguish slope-policy failure from order failure |
| Every head in a completed domain has valid deletion above its observed base ranks | Complete domain and predecessor map | N2: uniform converse in this exact regime plus finite seed exhaustion; this run supplies only finite closure |
| Affordable class empty | Complete candidate interval and counters | N0: local budget exclusion; compare already declared larger budgets, no zero or whole-class absence claim |
| Candidate/time/data cap | Completed domains, next magnitude, partial heads and rejection counts | Terminal partial evidence; export the exact unfinished interval without universal capture/deletion claims |
| Identity or control mismatch | First source/candidate and failed equality | Stop and repair the model or implementation before dependent use |

No automatically enlarged census follows this round. The useful theory export
is a bounded-corridor capture-time question or an explicit deletion-facet
obstruction, with a nonvacuous complete finite calibration when available.

## Controls And Operations

Rebuild the 17-block table independently from all 256 words. Check negative
parity through the exact mismatch time, terminal/capture equivalence, numerator
identity with both old decoders, and deletion gap. Compare complete NP2 sets
at every $k\le12$ with the saved full inventory filtered by the new budget.
Focused tests additionally compare negative enumeration with independent full
numerator enumeration at ranks two and four. Do not run the full test suite.

Deterministic; no seed. Caps: 360 seconds, 4000000 magnitude candidates,
4096 steps per terminal orbit, 128 MiB streamed data, 3 GiB RSS. Checkpoints
and stdout flush at most every 1.5 seconds; chunks at most 128 candidates.
Accepted words, exceptional deletions, current interval/counters and source
hashes remain durable during execution. Stored head words encode the complete
compatible itinerary and terminal; the negative start reconstructs every state.

Tool: `tools/probe_tra_negative.py`; wrapper: `tools/run_tra_negative.zsh`.
Launch: `screen -dmS tra-negative-01 /bin/zsh tools/run_tra_negative.zsh`.
Status: `tail -n 3 working_data/tractable-row-atlas/TRA-negative-01.log`.
Exclusive output prefix: `working_data/tractable-row-atlas/TRA-negative-01`;
suffixes `-terminals.csv`, `-heads.csv`, `-cases.csv`, `-events.jsonl`,
`-checkpoint.json`, `.log`. Add the operational record to the shared manifest
and one factual work-ledger entry after the round. No result promotion is
implied by exactness or a larger tested rank.
