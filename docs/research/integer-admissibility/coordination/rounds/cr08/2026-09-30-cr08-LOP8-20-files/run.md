# LOP8/20 E1 — Preregistration and single run record

Owner: LOP8, CR08. Created 2026-09-30 07:26 -0700.
Status: completed; independent full and standalone replay passed. Explicit maintainer authority: run
Experiment 1 before deciding a new round/team. Source baseline `d5f5fec6`.
Environment: repository `.venv/bin/python`, Python 3.12, standard library only.
No paid calls, dependency installation, E2 or E3 execution.

## Frozen object E1/R0

**Domain/input.** Existing trajectory groups in
`working_data/cr08-lop8/trajectory17/word-groups.jsonl`, previously independently
checked TP/R1 data; exclude the deterministic adverse-control group. Input
SHA256: `febeabae5951dfe282349c14ec0cbc34d6270231cc2d56cac85cc6617b35d3d3`.
Words have lengths 11 or 23 and eligible rows with 0<z<u, gcd(u,z)=1,
D=2^(u+z)-3^u>1. This is a selected, dependent panel, not a random sample of
cycles. Existing windows overlap and trajectories can merge.

**Selection.** At most 64 original groups. Stratum is (u,z, observed entrance
bit bucket <=20 / 21–40 / 41–80 / >80, whether the original word had any
root-sensitive site after a prior positive odd gap). This last item is an
already observed pilot diagnostic, not a newly inspected outcome. Within each
stratum order by SHA256 of the literal string `E1/R0:<group_index>`; cycle
through sorted strata taking the next group whose cyclic necklace has not
already been selected. Stop at 64 or exhaustion. Record selected IDs, original
gaps/source/observed entrance and stratum in a compact input artifact.

**Phase.** Every experimental word, including the baseline, is rooted at its
lexicographically smallest cyclic rotation. Original trajectory data supplies
provenance and an entrance-size anchor only. Never rotate the observed open
path or fabricate its seam. Baseline paths are fresh cylinder realizations and
count against the same path budget as alternatives.

**Surrogates.** For each baseline, preserve cyclic length-two factor
multiplicities with at most four distinct alternatives, then cyclic
length-three factor multiplicities with at most three further alternatives.
Use the directed factor graph whose vertices are length-(k-1) factors and
edges are length-k factors with multiplicity. Generate Euler tours by shuffled
adjacency lists and Hierholzer's algorithm, starting at the minimum vertex.
Use an independent RNG seed equal to the integer represented by SHA256 of
`20260930:<group_index>:<k>`. At each k allow at most 256 attempts, stopping
when its quota is filled. Canonicalize every output by the phase rule, exclude
the baseline and all previously selected rotational duplicates, and verify
the preserved cyclic factor multiset exactly. Missing alternatives are
reported as not found within budget, not proved nonexistent. Do not refill
unmet length-three quota with a weaker match.

**Roots.** For each experimental word compute its exact positive odd cylinder
x=e mod Q, Q=2^(n+1), and e=(2^n-rho)*3^(-u) mod Q. Realize the least
positive root e and, when available, the root in the original entrance's
exact bit bin nearest that original entrance; break a distance tie downward.
Find the latter by interval arithmetic, not search. If both roles give the
same root, compute it once and retain both roles. Report missing matched
roots. No more than two distinct integer paths per word. Also compute the
positive rational periodic profile starting at rho/D using exact fractions.
Rational profiles are controls, not integer cycles.

**Bounds.** At most 64 groups, 512 experimental words (baseline plus up to
seven alternatives per group), 1,024 new integer paths, each at most 23 odd
steps: at most 23,552 new integer transitions. At most 32,768 Euler attempts
and 512 rational profiles. Wall budget 120 seconds, memory ceiling 512 MiB.
The runtime deadline applies throughout enumeration/collection; failure or
timeout preserves partial evidence. No automatic larger rerun.

## Measurements and comparison policy

Record full cyclic factor-diversity spectrum p(k), k=1,...,u; longest cyclic
zero run and the sorted full zero-run-length multiset between successive
positive gaps (including zero for adjacent positive gaps); whether all positive
gaps are odd; mechanical bridge height as a descriptor; affine prefix E,B,C and
word-forced versus root-sensitive valuation sites. For every integer and
rational realization save states, nu=v3(x+1), positive-gap repair kappa,
surcharge H, endpoint nu0-nuu, exact repair balance, and entry/min/max scale.
Rational valuations use numerator valuation minus denominator valuation;
their endpoint is equal to their start. Integer paths keep the open boundary.

Sensitive-site tail demands must all hold at that realization's one root.
Compatible nested ternary balls contribute their maximum depth as effective
precision; depth sums do not become an independent cost. Rational root residue
checks use the denominator's modular inverse, with coprimality verified.

Each alternative is paired with its group's baseline. Compare declared
factor preservation, longer diversity, and valuation/repair histograms rather
than treating a simple positional permutation as a new effect. On matched
integer lifts, report all available pairs and the narrower subset with equal
maximum-state bit length, equal endpoint valuation term and equal longest
cyclic zero run. Additionally report equal-height and maximum-state ratio at
most 9/8 subsets. Matching entrance bits does not match maximum state scale;
save exact scales and ratios. Separate H and boundary changes when reporting
repair totals. Also report least-versus-matched within-word variation and the
subset sharing the full zero-run-length multiset. This pre-execution control
prevents known run-distribution effects being advertised as new arithmetic;
it does not change selection, root generation or certificate priority.

These controls do not establish complete independence from known longer
contexts or R25/R29/P5. An informative pair needs an explicit prefix mechanism
and strongest-prior interpretation, not a causal claim from this finite panel.

Retain up to three illustrative pair certificates by deterministic priority:
strict matched controls plus equal height and a trace-histogram difference;
then strict matched controls and a difference; then rational histogram
difference. Tie-break by group ID then alternative index. Include full words,
roots and paths so a clean checkout can check the examples without local data.

**Outcome routing.** Favored: a small exact pair isolates an ordering/trace
mechanism beyond the declared coarse controls; pursue its mathematical cause.
Adverse: differences are explained by entrance scale, open boundaries or known
factor/zero-run identities; retire the corresponding diagnostic claim. Null:
few alternatives/matches or no separation; report the sampling/representation
limitation. No outcome here proves jointly forced cycle traces, neutral-child
existence, a new exclusion or irrelevance of all bridge geometry.

## Execution and validation

Research code: [order_trace.py](code/order_trace.py). Independent checker:
[check_order_trace.py](code/check_order_trace.py), importing no generator.
Launcher: [run_order.zsh](code/run_order.zsh).
Session `cr08_lop8_order20` launches detached from the start:

```bash
screen -dmS cr08_lop8_order20 /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/code/run_order.zsh
```

The launcher runs the equivalent of:

```bash
.venv/bin/python -u docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/code/order_trace.py --input-file working_data/cr08-lop8/trajectory17/word-groups.jsonl --output-dir working_data/cr08-lop8/order20 --seconds 120
```

All raw outputs and stdout/stderr logs are under
`working_data/cr08-lop8/order20/` (local-only). Stream one full group per JSONL
record, flush each group, checkpoint status/counters and maintain progress
through enumeration. Preserve failed/partial terminal state. Existing outputs
must not be overwritten. Final compact summary, selection and certificates
will be copied into matching results/ only after review.

Saved-data validation may replay every recorded path/profile and verify the
frozen selection/surrogate/phase/scale/counting rules without new research
roots or surrogate sampling. The independent checker must verify exact factors,
root cylinders, state equations, affine and valuation identities, boundary
balance, rational closure and aggregate/certificate fidelity. Clean-clone
certificate validation is a separate mode using tracked compact artifacts.
Review fixes may rerun only saved-data checks, not silently rerun research.

## Launch gate and outcome

Pending final code, independent protocol/code review, scoped lint/syntax checks
and publication of the preregistration. No E1 results yet.

### Ready-to-launch receipt — 2026-09-30 07:33 -0700

Preregistration published at `72c5c633`. Independent helper
`/root/neutral_status` accepts E1/R0 and has reviewed the full generator:
selection, phase, Euler reconstruction, exact roots, rational/integer traces,
controls and certificate priority. LOP8 separately read the implementation.
The generator author is `/root/trace_experiment_design`; it has not run the
experiment. Generator SHA256:
`98d051b1e7c3de9ad4096f151a9ee6e2034827127af149ab76f23a6a2f1e1f00`.
Independent checker SHA256:
`bb39433356a2ff55c7db26b56318a79a273cd2c5419e70d18aa30a7fae10c5bd`.
Scoped explicit-file Ruff checks, formatting and syntax checks pass; launcher
zsh syntax passes. No numerical research has occurred before this receipt.

Memory is enforced with a 512-MiB RLIMIT_DATA soft limit and observed-RSS
checks; the deadline/heartbeat check runs during Euler enumeration. The
launcher creates only the output directory/logs; the generator refuses prior
generated output files. Standalone checker mode requires no ignored input.

### Preserved startup failure and operational retry

The launch from code commit `f6886b85` stopped at resource.setrlimit before
Recorder construction, source selection or any mathematical computation.
`working_data/cr08-lop8/order20/stderr.log` retains the traceback:
`ValueError: current limit exceeds maximum limit`. No status, data or summary
was produced. Isolated OS checks also rejected setting both data-limit bounds
or both RSS-limit bounds to 512 MiB. No numerical result was inspected.

The reviewed operational patch catches only ValueError/OSError from the
optional OS data-limit setter, records the unsupported-limit warning, and
retains the unchanged 512-MiB observed-RSS abort guard and all fixed work/time
caps. Hard OS memory-limit enforcement is unavailable on this environment;
RSS is checked at the bounded-work checkpoints. Scientific code, selection,
roots and measurements are unchanged. Independent reviewer
`/root/neutral_status` accepts this startup-only retry.

Retry output directory: `working_data/cr08-lop8/order20-r1/`; same screen name
and launcher, now pointing to that fresh directory. The old logs remain
untouched. Generator SHA256 for retry:
`b1fc758d664f224c191263c8148d0e1c4fffb4b27b922aee32baa85a494f9fab`.
Checker is unchanged. Scoped checks pass. No experiment expansion or new
permission is required for this operational repair of the authorized run.

## Completed E1/R0 outcome

Research code commit `feae32cc`; started 2026-09-30T14:35:57.671237+00:00,
completed 2026-09-30T14:36:00.202124+00:00, elapsed 2.531209 seconds.
Only the retry entered research execution. No data were generated during the
first startup attempt. The completed run retained its OS-limit warning and
observed-RSS guard; all fixed resource counters remained within preregistration.

Terminal counts: 64 groups, 5,813 Euler attempts, 463 experimental words,
399 alternative comparisons, 688 integer paths / 12,728 integer transitions,
and 463 rational profiles / 8,813 rational transitions. There are 243 words
with an entrance-bin match and 220 without; one group found no alternatives.
Length-two quotas were unfilled in two groups; length-three quotas in nineteen.
These are finite sampling outcomes, not nonexistence proofs.

Matched pairs: 204, with 182 histogram and two H differences. The stricter
max-state-bit/boundary/longest-run controls retain 22 pairs (six histogram
differences, one H difference); additionally matching the full zero-run
multiset retains 21 (five histogram differences, one H difference).
The strongest H case is the first predeclared certificate, source1055/alt1;
it also preserves the entire p(k) spectrum and height. Its rational control
has the same separation. Interpretation and exact prefix explanation belong
to [LOP8/20](../2026-09-30-cr08-LOP8-20-work.md), not this operational record.

Raw completed data remain local-only in `working_data/cr08-lop8/order20-r1/`:
`groups.jsonl`, `selected.json`, `status.json`, `summary.json`,
`certificates.json`, `stdout.log`, `stderr.log`. Group stream SHA256:
`bd09def4f25f37772f068a3423c0b1193d1cf6da85fd845cc30dc6164069dcaf`.
The preserved failed-start logs remain in `working_data/cr08-lop8/order20/`.

Tracked evidence:

- [Summary](results/summary.json): exact counters and operational provenance.
- [Selected input descriptors](results/selected.json): 64 selected groups.
- [Three predeclared certificates](results/certificates.json): complete words,
  exact integer/rational paths and comparison predicates.
- [Full independent replay](results/validation.json): passed all source-selection,
  word/path/profile, pair, aggregate and certificate-rank checks.
- [Standalone certificate replay](results/certificate-validation.json): passed
  all three certificates, 12 integer paths and six rational profiles without
  ignored research inputs.

The independent checker imports no generator. It also enforces the analytic
odd-positive-gap/full-zero-run grammar null control. No additional roots or
Euler tours were sampled during validation. Exact reproduction of the full
panel requires the prior local input or its reproduction by the unchanged
LOP8/17 pilot; standalone certificate checking needs only tracked artifacts.

Full saved-data validation command:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/code/check_order_trace.py --data-dir working_data/cr08-lop8/order20-r1 --input-file working_data/cr08-lop8/trajectory17/word-groups.jsonl --receipt NEW_RECEIPT_PATH
```

Clean-checkout certificate command:

```bash
.venv/bin/python docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/code/check_order_trace.py --certificates docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-20-files/results/certificates.json --receipt NEW_RECEIPT_PATH
```

No paid call, E2/E3 execution, dependency installation or expanded census.
The research session has finished; LOP8's return does not imply background work.
