# QUARTZ4/02 bounded saved-certificate analysis

2026-11-19, America/Los_Angeles. Owner QUARTZ4, continuing SR04 wave 2.
Run series: **Q4B-CERT1; Q4B-FIXED2**. Status: **both bounded runs and their
independently authored checkers complete, PASS**. Earlier entries retain
their historical execution state.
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

### Independent saved-data verification outcome

The exact independent command completed with status `pass`, reconstructing
all 16,579 saved rows, the two exact minima and their complete singleton
tie sets. Its progress and partial receipts were persisted. No trajectory
was replayed or generated, and no process remains active. The full outcome
is `analysis/verification.json`; the mathematical use still requires the
actual carrier, endpoint direction and row-specific native history.

## Q4B-FIXED2 — preregistered adverse test of the two minimizing states

Status at this entry: **not yet executed**. This is a separately declared
fixed-object continuation check, under the standing bounded-research
authorization. It does not change Q4B-CERT1's saved-data-only domain.

### Exact question, inputs and outcome routes

Check only the two unique minimizing saved states from completed Q4B-CERT1:
`1411` and `71527`. For each, follow the shortcut map until its first state
at most two or a maximum of 240 transitions, whichever comes first.
Maximum total transitions: 480. No other seed, phase, perturbation or
automatic expansion is allowed. These are partial future controls for
prospective canonical states, not claimed full-row target paths.

The scientific predicate is whether the complete preterminal peak is less
than $\theta M_B$, where $M_B=2256663$ and $\theta=3^{306}/2^{485}$.
Also record the simpler strict comparison with 2250000. Every eligible
full-row entrance is at least $M_B$ and has selected endpoint above
$\theta M_B$. A terminated future whose peak is lower cannot attach to
that endpoint. Preserve exact states, parities, peak and its first clock,
counts, termination and both integer comparison results.

If a candidate cannot recover high enough, dispose of it as an unattainable
minimizer of the necessary interval bound. If it can, retain its exact
available times/counts without inferring the missing incoming prefix. If
termination or verification fails, retain partial evidence and make no
complete-future exclusion. Neither favorable nor adverse output authorizes
processing a third state or improving the scalar minimum by repeated search.

### Execution, independence and resource limits

Author `fixed_tails.py` and an independently authored
`verify_fixed_tails.py` in this matching directory before running them.
Producer command from the repository root:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/fixed_tails.py --output docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/fixed-tails.json
```

Independent checker command:

```bash
python -u docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/verify_fixed_tails.py --input docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/fixed-tails.json --output docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-files/analysis/fixed-verification.json
```

The checker reads supplied states and checks every edge, exact seed set,
first termination, counts, peak and threshold comparisons without importing
the producer or starting another seed search. Each process has at most
60 seconds, 512 MiB and 10 MiB output; use platform-managed exec with early
yield, stdout progress and durable partial output after each completed seed.
Code hashes and publication commits will be recorded before launch. Output
and independent receipt are preserved here; append actual outcomes below.

### Fixed-two pre-execution identity and saved-data preservation

The completed Q4B-CERT1 summary, minimizing rows and independent receipt
are now published, respectively at commits
`689657a0ceb4a3cce605384430e810273c852887`,
`bae5e241400c5dbbfee9985857d4b7841eb8d8c1`, and
`054a9a7f23113858de65b52f54f2253efde8df64`.
The independent receipt SHA256 is
`660cfc1975ce40eeb4928d71fdb1886e2fcb410d27055331e0b61a685716de3b`.

The fixed-two producer is published at commit
`0d662e72f3563be3b6db65f068688a916d1f7578`, SHA256
`483bf805db6a054b31441758cacbc2ff007e57d90f0a0f079911e76d8c617b65`.
The separately authored checker is published at commit
`029267b1e63038858007fb8d762ef2f6f7e70ec9`, SHA256
`f8cf73cbc1394596103f9955345d9654a4e62030929ab750ba49fb20337df5c8`.
Both have been source-inspected and syntax-parsed only; neither has been
executed. The fixed-two preregistration and these pins are published before
either exact command above. The input states, stopping rule, two strict
peak predicates, maximum 480 transitions and resource limits are unchanged.

### Fixed-two execution and independent outcome

The fixed-two preregistration and code pins were published at commit
`4a36ffcb133e79700d90792781c8a1f5ecd3c55d`; its remote blob
`c3cc1652b86d5c641fa9f9fe1ab56e113ed8c85e` was fetched and matched before
execution. Both local script hashes also matched the pre-execution pins.
The exact producer command and then the exact independent command above
each ran once, completed before the 250 ms early yield, and returned PASS.
There is no running session. Exactly 182 transitions were generated, below
the preregistered maximum of 480; the checker checked those supplied edges
and generated no additional trajectory.

| Fixed state | Steps to first state at most two | Odd inputs | Peak | First peak time | Terminal state |
|---|---:|---:|---:|---:|---:|
| 1411 | 24 | 9 | 3176 | 2 | 2 |
| 71527 | 158 | 90 | 2062340 | 11 | 2 |

Both strict peak comparisons passed with exact integers. The complete
states and words are in [fixed-tails.json](analysis/fixed-tails.json),
SHA256 `d180f38589b904de305a14bc22b89c837520c6b93117eb1d8957844e24d1883e`.
The separately authored [independent receipt](analysis/fixed-verification.json),
SHA256 `7b465adb070b2b3f918a2764a0c7ba80a7e1bdd08174a902f455f984a7eea7a5`,
verifies the seed set, all 182 edges, parity, first termination, counts,
peak positions and exact inequalities. Durable partial and progress outputs
were written. The producer reports about 0.0037 seconds and the checker
about 0.0072 seconds of analysis.

The mathematical consequence, using the separately proved global endpoint
floor, is stronger than the initial canonical-only wording: neither state
can occur at ANY position of an eligible full-row path. These are verified
nonattainment controls for the two numerical minimizing states. They neither
rule out the other carrier states nor pay a missing native-history gate.
No third seed, further minimum, or new carrier has been processed.

### Final evidence preservation

The fixed-two complete paths are published at commit
`84c7fac9b9c9b8cebdde8c0090228460740fe775`; the independent supplied-edge
receipt is published at `52561072dbba09acf902cbfc289f2cc94bcacc6f`.
All four research executions are complete: one saved-data producer, one
independent saved-data checker, one two-state producer and one independent
supplied-edge checker. The declared domains did not expand. The §7.2
completed-future refinements are analytical deductions from the adopted
phase-A receipt and elementary exact inequalities, not additional executions.
