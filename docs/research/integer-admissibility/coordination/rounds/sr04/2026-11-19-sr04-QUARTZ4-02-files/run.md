# QUARTZ4/02 bounded saved-certificate analysis

2026-11-19, America/Los_Angeles. Owner QUARTZ4, continuing SR04 wave 2.
Run series: **Q4B-CERT1**. Status: **primary complete; independent verification
preregistered and prepared, not yet executed**. Earlier entries retain their
historical execution state.
Authority: explicit user resume and the connected-researcher bounded-compute
provision in SR04/AGENTS.md and the shared coordination/computation contracts.
Scientific work: [QUARTZ4/02 §§4–5](../2026-11-19-sr04-QUARTZ4-02-work.md).

## Question and exact fixed domain

Evaluate the quantitative root-gap consumer of the already adopted SRSM-R6
485/306 cycle certificate. The input is ONLY
`data/sr-locked-rows/certificate-485.csv.gz`, Git blob
`63230d08b838aa363ebc33e82f63d2aba333e6ee`, compressed SHA256
`882654bd950fb558248b582fd7cec50ba8070880620a405355feb75468d76b7f`.
Its existing verification receipt, blob
`cd47aecedd8cdf217b57da536c229f54bc0b5f26`, records 16,579 carrier entries,
11,647 geometry rejections, 4,650 upper rejections, 282 lower rejections,
and maximum saved first-failure boundary 129.

This is saved-data analysis. Do not start new trajectories, collect new seeds,
extend the carrier, process the 1539/971 certificate, rerun the recovery
envelope, or call a producer search. Existing saved native histories retain
their adopted independent-verification dependency.

For each saved interval-failure row $(m,j,s,z)$ compute exactly
$L_j,U_j,Q_j(m)$ and the positive bound
$2^j\operatorname{dist}(Q_j(m),[L_j,U_j])/(Dm)$ from Q4B.15.
Compute the minimum separately for upper/descending and lower/ascending
rows. Retain the minimizing rows and all ties; do not optimize a population
or an achieved alignment. The actual original prefix correction can only
strengthen the bound through denominator $m-b$; the input does not supply
that prefix and it must not be invented.

Also evaluate these fixed exact diagnostics: $C_*$ and $\lfloor C_*/D\rfloor$;
$C_*<75\,3^{306}$; $25\,3^{78}<2^{129}$; $gB/4<2^{25}$; and the already
adopted $1+g<c$. These support the stated history/carrier specialization
at $\varepsilon=1/4$. Decimal output is descriptive only, at 50-digit
arithmetic precision; conclusions use integer or rational comparisons.

## Controls, limits and routing

- Verify compressed input hash, exact carrier coverage/order and saved labels.
  Check every processed interval row has a strictly positive gap with the
  expected sign. A failed check stops the run and preserves partial evidence.
- Primary analysis uses the saved endpoint formula for $Q_j$ and exact
  `fractions.Fraction` arithmetic.
- An independently authored checker must recompute bounds from saved word
  positions and full completion numerators, without importing the analyzer.
  It checks the summary, minima and counts. It also performs no new trajectory
  search. Mathematical proof review remains separate from implementation checks.
- Maximum domain: exactly the 16,579 saved rows, at most 485 symbols per saved
  word (the known maximum is 129), and the 306-term mechanical sum.
  Maximum per process: 60 seconds, one CPU process, 512 MiB, 10 MiB outputs.
  No installation, paid job, network research execution or automatic expansion.
- Favorable: a useful positive directional minimum becomes a conditional bound
  only with the original carrier and sufficient-native-history gates.
  Weak or adverse: preserve the exact minimizer and report the limitation.
  Null/failed: report incomplete coverage or validation failure; no bound claim.
  No result licenses a global alignment exclusion or a new census.

## Execution and preservation

Environment observed before execution: Python 3.12.14; standard library only.
Working directory: repository snapshot root
`/workspace/scratch/7534cf4e2327/Collatz_Project`.
Source revision and code hashes will be recorded before launch. The snapshot
is not a Git checkout; authorized publication uses existing-main Contents
actions and fresh SHAs. Only this owned matching directory and own work are
published. The source certificate remains at its existing repository identity.

Planned primary command, from the repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analyze_saved_certificate.py --certificate data/sr-locked-rows/certificate-485.csv.gz --output-dir docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis
```

Planned independent command:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/verify_alignment_summary.py --certificate data/sr-locked-rows/certificate-485.csv.gz --summary docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/summary.json --output docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/verification.json
```

Use the platform-managed exec session with an early yield, streaming stdout
and durable checkpoints. The analyzer writes `analysis/progress.jsonl`, a
partial summary at most every 256 records and each new minimum, and final
`analysis/summary.json` plus `analysis/minima.csv`. The independent checker
writes its own progress/partial receipt next to its output. Each checkpoint
retains processed counts and the exact current minimizing witness; original
saved rows are already durable in the source certificate. Interruptions and
exceptions leave a partial/failed disposition. A session that finishes before
the early yield remains a completed bounded run, not a background process.

The compact final summaries, minimizers, exact code and independent receipt
will be published in this matching directory. Progress logs can remain local
as reproducible intermediate data; final claims must not depend on an
unpublished witness or inaccessible raw search. Append actual commands,
execution counters, results, hashes and publication verification below.

## Actual outcomes

Not yet executed.

### Pre-execution fixed-diagnostic amendment

Before either command has run, peer/source uptake identified the stronger
relevant phase-A recovery data already present in the same adopted receipt:
odd source cap 191069, maximum state $F_A=8601188876$, and last surviving
clock 239. The located canonical state at $\delta\le1/4$ is below this cap.
Add ONLY these fixed integer diagnostics to Q4B-CERT1:
$3^{172}>2^{239}F_A$, $gF_A/(4\theta)<2^{22}$ and
$F_A/\theta<2^{34}$. Also report the largest possible integer miss under
the strict bound $|E|<gF_A/(4\theta)$, its maximum possible two-adic
valuation, and the resulting largest canonical cut compatible with
$h\ge129$. These are scalar consequences of the existing receipt, not
new source trajectories, recovery rows, or carrier expansion.

The amendment does not alter the saved-certificate domain, interval-gap
predicate, selected minima, resource limits or verification requirements.

### Primary launch identity

The preregistration was published before execution at commit
`83381c3547161705a625c7aca6fa73cfca041870`. The analyzer is published at
commit `78c06bf31ed4aa4c3393c619be46329f9c49423c`, SHA256
`38b58c7a9a9399f2540b3823fde58006f544a46e616c252e12735799118042e9`.
Source syntax was parsed without execution. The compressed input hash was
checked while fetching the source and matches the adopted receipt. The
pre-execution amendment above and this identity are published before launch.
The analyzer remains unexecuted at this entry. Independent checker authoring
is separate and does not block this already reviewed scalar transfer.

### Primary outcome and independent launch identity

The exact primary command above completed successfully with 16,579/16,579
saved records, all inherited reason counts reproduced, and every fixed
diagnostic true. Its summary reports approximately 0.2074 seconds of analysis.
The platform call finished before its 250 ms early yield; no process remains.
It generated no native trajectories. Partial checkpoints and progress were
written throughout. Final summary SHA256:
`6f6f8614ccf2b23c95d1ec9b9120e2b85c73d6cefcd776e9fce2898abdbdade4`.
Final minima CSV SHA256:
`8bf8fd0ca0aed530a2d3ac76f3fcddb4f134a59d2c69a4f978ea669433ed59c9`.

Each direction has a unique minimizing saved row: upper/descending
$m=71527,j=8$, descriptive gap $7.7605121948\cdot10^{-7}$; lower/ascending
$m=1411,j=3$, descriptive gap $0.00091991834638$. These are candidate
derived certificate constants until the independent check, not attained
full-row alignment examples. Exact fractions are in `analysis/summary.json`.

The independently authored word-numerator checker is published at commit
`64de7652b6793b3aff712df10a0834986df8c48e`, SHA256
`944ee55699a9e2333c4a61f8eb0d8c0fe6d2e8a245b9c87d11dd94d5aacc1b04`.
It has only been source-inspected and syntax-parsed at this entry. Its
independent command above, same pinned input, fixed 16,579-row domain and
resource/checkpoint limits remain exactly the preregistered verification.
The checker reconstructs completion numerators from saved word positions;
it neither imports the analyzer nor replays trajectories. Its verification
will be recorded in the next appended outcome.
