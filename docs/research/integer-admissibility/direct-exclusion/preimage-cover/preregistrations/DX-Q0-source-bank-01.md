# Q0–Q1 complete finite source bank

Date: 2026-09-13. Preregistered before launch; laboratory 06 Q0/Q1.

Exhaust $\mathscr X_{2^b-1,b}(n,u)$ for $b=12,16,20$, first on
$(n,u)=(217976794617,137528045312)$, then on $(5,3)$ as a noncritical control.
Use only integer slope arithmetic; never instantiate the enormous row powers.
For each accepted source, follow its actual trajectory to the first universal
prefix failure $3^{q_j}\le2^j$. Record every earlier visit to another member
of the bank, including visits after excursions above the root window.
Continue as needed to classify lower-barrier survival through $8b$; distinguish
universal stopping from row stopping. A capped source is not an absence proof.

Record all distinct source/target edges, their first depth and exact parity
prefix. Compare existence through depth 24 with the independent completed P0
catalog. Check smaller-root order and, whenever both failures are observed,
$F(y)\ge a+F(x)$. Keep multiples of three as sources.

For $h\in\{b,b+8,b+16,2b,4b,8b\}$ report exact nonempty and empty survivor
strata, unit counts, primitive unit counts, shortest incoming-edge depths,
and the representative cover obtained by choosing the smallest available
source. Preserve unit-core lower bounds separately from constructive upper
bounds; do not claim the selected forest optimizes all path choices.

Caps: 180 seconds/run, 2048 trajectory steps/source, 500000 accepted roots,
3000000 edges/panel, 512 MiB peak resident memory. Complete earlier panels
remain usable. Stop dependent interpretation on any invariant mismatch.
If a bank or trace is partial, report explicit censoring and do not label its
full residual all-depth certified. Save the first unresolved smaller source.

Stream accepted sources during discovery, edges and source certificates during
tracing, and final target rows in order. Flush each source boundary and every
64 trajectory steps; discovery/progress at most 4096 attempts or 256 sources
between updates, plus the shared three-second heartbeat. Preserve path state
and counters before continuing a chunk. The run uses no random sample.

Conditional extension: if all base panels finish, one near-critical $b=24$
bank may run under the same caps in a separate output directory and session.
This is a scale control for the same predicate, not a new research branch.

Launch base: `screen -dmS dx-q0-01 /bin/zsh tools/run_dx_ancestry_bank.zsh`.
Output `working_data/direct_exclusion/DX-Q0-01/`, sibling log. Extension:
`screen -dmS dx-q0-02 /bin/zsh tools/run_dx_ancestry_scale.zsh`, output
`working_data/direct_exclusion/DX-Q0-02/`, sibling log. One operational
manifest: `working_data/direct_exclusion/notes/DX-residual-summary.md`.
