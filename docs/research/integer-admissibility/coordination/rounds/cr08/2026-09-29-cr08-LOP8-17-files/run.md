# LOP8/17 trajectory trace pilot — preregistration and run record

Status: completed; independent saved-data replay passed. Owner: LOP8, CR08; source baseline
`7d2a80e0`. Authority: active-round bounded local computation plus the
maintainer's trajectory-comparison request. No external or paid calls.
One series, one operational record. Python `.venv/bin/python` 3.12.4;
stdlib only; authoring delta is the matching `code/trace_pilot.py`.

## Question and frozen pilot object TP/R0

Domain: ordinary positive odd integer trajectories, stopped on first reaching
1 or after 64 accelerated odd transitions. Independent seeded start panel:
128 distinct odd integers of each exact bit length 20, 40, 80; RNG seed
20260929. Inspect complete windows of 11 and 23 odd steps at offsets
0,8,16,...; retain precisely $0<z<u$, gcd$(u,z)=1$ and
$D=2^{u+z}-3^u>1$. Report attempts and retained counts by stratum. Windows
from the same trajectory overlap and different trajectories may merge;
no independent-sample confidence claims.

Keep the actual chronological root. Compute canonical bridge height only
as a geometric descriptor of the cyclic word. Cyclic rotation never supplies
an observed integer wraparound edge. Record actual endpoint and strict observed
state ceiling; no cycle-only mechanical ceiling is imported. Genuine cycles
satisfy the same local formulas with equal endpoints, but this bounded panel
is not a covering sample of cycles or containment-minimal zeros.

For each retained word compare the actual path with exact integer realizations
at the least positive odd cylinder root and its next lift. If $n=u+z$,
endpoint oddness fixes $Q=2^{n+1}$ and
$e=(2^n-\rho)3^{-u}\pmod Q$. Shuffle the same gap multiset once using the
same RNG, and retain its least and next lifts as non-scale-matched controls.
Also count cylinder roots in the observed start's exact bit-length bin and
realize the first shuffled root there when available. Counts expose missing
scale matches rather than silently discarding them. These are diagnostic
controls, not a uniform probability distribution on legal bridges.

Exact observables: ordered gaps, entry/exit and maximum states, distinct state
count, row arithmetic and bridge height, endpoint closure residual,
$\nu_t=v_3(x_t+1)$, positive-gap repair depths, surcharge, and boundary balance.
Prefix affine data $2^{E_j}x_j=3^jx_0+B_j$ identify states whose valuation is
word-forced versus root-sensitive via $C_j=B_j+2^{E_j}$ and $3^j\mid C_j$.
Keep paired-lift repair differences and root-sensitive sites after an earlier
odd positive gap. No count of failures is equated with distinct state cost.
This pilot does not instantiate RR trial-failure matching; that requires an
explicit licensed map and is a next-task discriminator, not an inferred result.

Deterministic adverse control: chronological word $(3,4,1,0,0,0,0,0,0,0,0)$,
so $u=11,z=8$. Choose exact cylinder roots with
$v_3(x_0+59)=d$, $d=0,\ldots,6$, by CRT, keeping exact states. The local
$(3,4,1)$ motif tests the false hypothesis that an odd gap permanently erases
valuation dependence. Canonicalizing its cyclic geometry does not close this
integer path. Positive odd-gap-only strata are a grammar null control.

## Predicates and routing

Every recorded path must reproduce its gap word exactly and satisfy affine
closure and open repair balance:
$\sum\kappa^{\rm rep}=u+\nu_0-\nu_u+H$.
Every word-forced/sensitive valuation formula must hold exactly; halt and
preserve any failure. Comparing paired lifts tests whether measured changes
occur at the predicted root-sensitive inputs, without treating a difference
as independent arithmetic evidence. Favored: common-root congruence conflicts
or a new bounded-scale restriction beyond existing CBR gates. Adverse: traces
already forced by the word, reused congruences, or mere entry/endpoint effects.
Null: correct identities with no informative separation. All three lead to
compact receipts and a precise next theoretical discriminator; none authorizes
expanding the census automatically.

Limits: 384 starts, 24,576 odd steps before early stops, at most 4,992 attempted
windows and one shuffle per retained window, fewer than 10,000 groups including
seven adverse controls; wall ceiling 90 seconds. Streaming JSONL and status
checkpoints at most every 32 groups; deadline checked during collection.
Raw outputs remain local-only under `working_data/cr08-lop8/trajectory17/`.
Tracked summary/certificates will be compact candidate evidence.

## Exact execution

Session: `cr08_lop8_trace17`.
Launch: `screen -dmS cr08_lop8_trace17 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/code/run_pilot.zsh`.
The launch script changes to the repo root, then runs:

```bash
.venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/code/trace_pilot.py --output-dir working_data/cr08-lop8/trajectory17 --seconds 90
```

stdout/stderr: `working_data/cr08-lop8/trajectory17/stdout.log` and
`stderr.log`; records/status/summary JSON files are named by the script.
Status check: read the status and summary JSON and logs in that directory;
`screen -ls` is only an execution check, not evidence of completion.

## Outcome

Pending launch after code and scoped independent design review.


## Pre-execution diagnostic refinement — TP/R1

No run has occurred. Keep TP/R0 sampling, roots, windows, budgets and
boundary policy unchanged. Add the independently suggested same-root
compatibility assay and explicit observed strict ceiling
$B_{\rm obs}=1+\max_jx_j$.
For each realized path, record all sensitive-site ternary tail pins and
verify compatibility (required to pass). For each original word take the
sitewise largest depth seen among its observed, least and next cylinder
lifts. Test this **synthetic marginal envelope** for a common root and save
an incompatible pair when present. This envelope is not a demand forced
by any hypothetical cycle. A conflict demonstrates that separately possible
trace requirements cannot simply be combined; absence of conflict provides
no new gate. Count identical pins/reused centers explicitly. Scope remains
instrumentation and bounded adversarial calibration, not novel CRT theory.

The first code revision was independently read by `/root/trajectory_design`,
SHA256 `fb2721883374819e370fb4fa332f8a5b9b720db2da46db40f19306bb83b3cb75`.
It passed the exact arithmetic/domain review with the two reporting additions
above. The added logic and final code bytes receive another scoped review
before launch. Full-prefix formula/motif review is durable in A21.

Post-run validation is a saved-data replay only: independently reconstruct
all recorded variant trajectories through scalar odd iteration and verify
rows, endpoints, repair balance and synthetic compatibility; no new seeds,
windows or control roots may be generated. Preserve a compact validation
receipt with hashes and adverse-control witnesses. Source/data validation
may use the existing tool execution process; the research pilot itself uses
the detached screen session specified above.


### Launch gate

Final pilot SHA256: `f0d7f9a41c2c3089d93de6c65b941074ea1ede3bb42ac28866a8f636595746da`. TP/R1 code independently reviewed by
`/root/trajectory_design` (semantic revision `de6d45a5ceae1171fcbc1e30fcebbe5b94ed25b9a742a7668bfb9ecdb627c32b`; subsequent formatting only).
LOP8 read the implementation and separate checker. Scoped Ruff checks and
Python syntax parsing pass on both files; zsh syntax passes on the launcher.
No research execution occurred before this entry. The saved-data checker
uses Fraction affine composition and independent odd iteration, importing
no pilot code. Compatible nested pins impose only their deepest condition;
depth sums and exact duplicate counts are reuse diagnostics, not costs.


## Completed outcome — TP/R1

Executed code commit `2a2850db`; same source baseline plus the recorded code
and TP/R1 additions. Began 2026-09-30T01:41:40.714907+00:00; completed
2026-09-30T01:41:41.453449+00:00 in 0.738543 seconds. First sandboxed screen
command created no socket/process/output; the authorized escalated screen
launch then completed normally. No duplicate research run, paid call,
new dependency or ceiling expansion. stderr is empty; no failure.json.

Terminal counters: 384/384 seeds; 4,992 scheduled windows, 599 incomplete,
2,730 rejected, 1,663 retained. One control group supplies seven deterministic
CRT roots. Recorded paths include 9,160 actual realizations/control lifts.
Independent Fraction/odd-iteration replay passed all 156,392 recorded odd
transitions and every group, with 1,211 distinct observed window entrances.
The panel is dependent because windows overlap and trajectories merge.

1,214 retained windows have nonzero endpoint valuation difference. Eight
word windows retain root-sensitive sites after an earlier odd positive gap;
five show later repair changes between their least and next cylinder lifts.
923 shuffled words have an entry in the observed bit-length bin; the other
740 are explicitly unmatched at that scale. No adjusted population-rate or
causal claim is made from these diagnostic control selections.

Exactly one synthetic marginal envelope is incompatible. Group1063 has
phase1 demand x=8 mod9 and phase3 demand x=1 mod3. Different exact roots
supply the two marginal depths. These demands are not jointly realizable
and are not asserted to be forced by a cycle or trial population.

Tracked compact evidence:
- [pilot summary](results/pilot-summary.json): counters, strata and selected examples;
- [validation](results/validation.json): complete saved-data replay counts and hashes;
- [motif certificate](results/motif-certificate.json): seven exact controlled paths;
- [conflict certificate](results/conflict-certificate.json): three same-word paths and incompatible pair.

Raw local-only files: `working_data/cr08-lop8/trajectory17/attempts.jsonl`,
`word-groups.jsonl`, `status.json`, `summary.json`, `stdout.log`, `stderr.log`.
The deterministic pilot code reproduces these from a clean checkout; use a
fresh output directory so previous evidence is never overwritten. Raw
JSONL is not carried by Git; aggregate evidence is not promoted to a theorem.

Independent full replay command used:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/code/check_trace.py --data-dir working_data/cr08-lop8/trajectory17 --receipt docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/results/validation.json
```

Clean-checkout certificate verification (no raw data or new search needed):

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-29-cr08-LOP8-17-files/code/check_certificates.py
```

It passed all 10 tracked paths and independently verified the incompatible
pair. All Python checks were scoped to these scripts; no full test suite.
