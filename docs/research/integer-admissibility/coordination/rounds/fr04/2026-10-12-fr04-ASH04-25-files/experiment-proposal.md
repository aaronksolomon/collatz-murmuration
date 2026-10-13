# FR04 ASH04/25 — Codex-reviewable bounded trajectory/recovery pilot

**Status:** proposed execution only, **not run**. This handoff supplies runnable Python 3.12 candidates, source-provenance input schema, deterministic tests and interruption-safe JSONL. Codex owns integration and research execution. BIRCH04 owns independent mathematical/code audit. ASH04 code does not change `collatz/`, `tools/`, `tests/` or canonical results.

## Measurable question

For a seed in a **specified externally source-licensed S129 head cylinder and numerical root interval**, can its actual positive odd-to-odd trajectory remain consistent with the finite FR04 canonical-root floor/height gates through a *fully observed* reset-to-reset packet with literal incoming54? After a completed packet, how much **observed** intervening odd time, exponent surplus, and canonical height/floor change is needed to reach another *fully observed local-shape packet* within 256 odd transitions? Does a simple proposed positive recovery surcharge hold on all witnessed packet pairs, or does a touching/short genuine integer connection falsify it? Store every actual counterexample and censor explicitly. No theorem says recovery must be costly; a null/negative result is useful and not a cycle exclusion.

**Controls/sampling:** use a fixed declared S129 manifest with exact externally verified class IDs, licensed root intervals and head words. The first scope uses equal-stratum deterministic hash-permuted candidates with recorded class sizes and distinct strata: **not uniform over the full band**. Deliberately chosen survivorship controls, if later requested, must be separate labeled configurations, never combined into baseline denominator. The accepted numerical necessary envelope `2**71+3 <= x < 2**75` is NOT the set of verified S129 roots. No such enumerated licensed manifest was present in the inspected frozen direct/FR03/FR04 result inputs; the included pilot template intentionally has `strata=[]` and **blocks** rather than manufacturing 16 numerical roots. Codex must import and independently check head-class data before a true licensed run. An observed first-crossing exponent prefix only verifies a *head-compatible cylinder*, not S129 class licensing.

**Feasibility:** `u=137528045312` actual odd steps. The first ceiling is **128 attempts**, **15,000 odd steps per seed**, **2 million total**, max **256 bits**, **300 seconds**, **one worker**, observed recovery window **256**, chunk flush at most **64**. These are strict maxima, not a budget to consume. Neither GNP6's `s>=80,000` nor CB10's `s>=8,000,000` can be reached on one seed; pooled seeds cannot simulate one selected cycle. Hence choose the *local necessary packet* stratum, not original selected mass, high-Q compulsory carrier, or global matched capacity. An absence of observed late packets is **inaccessible**, not a zero count. A short root prefix that exits due to height, floor, min state, repeat or bit cap is a recorded attempted/rejected seed, not silently resampled.

**Configuration:** `pilot_config.template.json` is fail-closed and should be filled by Codex with source-pinned S129 class IDs/heads/numerical subintervals (possibly a declared partial class sample, explicitly not comprehensive). Each entry:

```json
{"id":"EXTERNAL-S129-CLASS-ID","lower":"DECIMAL_ROOT_LOWER",
 "upper":"DECIMAL_ROOT_UPPER_EXCLUSIVE","head_exponents":[1,2,2],
 "authority":"source_claimed_S129",
 "provenance":{"source_path":"EXACT_REPO_SOURCE","git_blob":"EXACT_SOURCE_GIT_BLOB",
               "class_id":"ACTUAL_CLASS_ID","license_hypotheses":"Genuine listed licensing assumptions"}}
```

The short `[1,2,2]` shown here is **schema illustration, not a valid first-crossing-34 word**, and is intentionally rejected until replaced with a real ≥34-crossing prefix. The code verifies interval containment, odd-exponent prefix cylinder and actual traced exponents, but the string provenance field is a **claim** for independent manual source audit; `license_verified_by_code=false` is permanent. An explicit `--development` permits a separately provided necessary-band example **only for correctness fixtures**, not empirical inference. Do not use it in the licensed pilot.

## Commands and evidence

Preparation correctness run (author allowed):

```bash
cd docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-ASH04-25-files
python3.12 -m unittest -v test_fr04_probe.py
python3.12 fr04_probe.py --config pilot_config.template.json --dry-run
```

Expected dry-run `blocked_no_nonempty_head_class` until Codex populates verified strata; no trajectory is generated. Code/test outputs are preserved in `run.md`. Independent checker after any actual run:

```bash
python3.12 fr04_replay.py /path/to/probe-events.jsonl --require-complete
```

For later Codex-approved execution, first make an owner-local `working_data/fr04_probe/` operational manifest, preserving licensed manifest snapshot, code Git SHA, Python version, exact command, selected seed salt, original population sampling claims, output/log paths and counts. Codex launches through detached `screen`, with stdout/stderr redirected under `working_data/` and progress/status check documented. Example command structure (***not executed by ASH04***):

```bash
screen -dmS fr04_probe /bin/zsh /path/to/approved_fr04_probe_launcher.zsh
screen -ls
```

Candidate command inside the launcher (after verified class import):

```bash
python3.12 -u fr04_probe.py --config /path/to/approved-class-config.json \
  --output working_data/fr04_probe/events.jsonl
```

The implementation writes `run_session`, `seed_begin`, periodic exact `chunk`, `seed_end` and `session_end` JSONL plus exact packet/recovery witnesses. It emits `run_partial` on resource cap; `--resume` appends without overwriting prior epochs. An abrupt crash may lose less than one chunk's unflushed transitions, but older flushed chunks remain auditable. Additional runner may need an OS-level detached job wrapper, wall timeout and atomic last-record truncation recovery before Codex pilot; **do not silently call the present candidate integration-complete**.

## Outcome/falsifier branches

- **Root/head class manifest absent / head cylinder empty:** report `blocked_no_nonempty_head_class`, exact class/interval/provenance problem; do not substitute the broad envelope or lower the FR04 row. Smallest alternative is to request the actual S129 16-class record and use only a sourced class with declared partial coverage.
- **All attempts fail a necessary floor/height/head prefix early:** retain all attempt/rejection counters, exact first failing integer/exponent and prefix chunk; report this *conditional sampling stratum's finite gate failure*, not root nonexistence over the class.
- **No eligible complete packets or incoming54 in observed horizon:** report censor counts and horizon/conditional incidence; cannot estimate compulsory selected mass, CB10, GNP6 or global occupied-return capacity.
- **Observed local packet + next packet and a proposed recovery-cost surcharge:** preserve exact real integer endpoints, both exponent words, gap and normalized relative clock factor; falsification by touching or unexpectedly cheap actual recovery defeats only that **specified empirical surcharge**, not accepted FR03 telescoping identities. If credible, ask BIRCH04 to independently replay and derive a formal conditional lemma; do not promote finite incidence to a uniform upper.
- **Difficult long-surviving actual prefix:** preserve exact seed, head-class input, physical states/chunks, root floor/height status, selected candidate packets, censored suffix and first missing original S129/ARR/period gates. A local survivor is not a completed cycle, even if it has both source words.
- **No differential behavior under explicitly labeled control:** reject the proposed recovery statistic as a promising new resource; retain only exact scope/failed test. Choose a new joint observation rather than further arbitrary scalar tuning.

**Independent review requested from BIRCH04** (on next actual resume, not dispatched): verify source class/cylinder semantics, ordinary one-two map mismatch, packet terminal/lookahead boundaries, artificial provenance and original selection flags, first 54 positions, event replay and interrupt-loss accounting, phase relative clock factor, longest-prefix and root singleton guards, and if pilot cannot reach its stratum, veto uninformative execution. Its reviewer should propose a **first pilot no larger** than 2,048 seeds / 2m total odd steps / 20k per seed / 5min, with its actual feasible root classes and precise predicted null outcome. If no licensed input can be furnished, recommend a no-empirical-run handoff and smallest justified alternative.

## Cross-tool independent replay handoff (fixture-first)

Before Codex approves a scientific probe, author-tested ASH JSONL should be converted via `python3.12 fr04_to_birch.py events.jsonl <output-dir>` and **each converted trace** independently replayed with `python3.12 <BIRCH04-31-files>/independent_replay.py <output-dir>/attempt-XXXXXX-epoch-YYYY.json`. This is an interoperability specification, **not an empirical pilot execution**. `conversion-summary.json` preserves duplicate-root rejections, truncation epochs, and explicit missing licensing. BIRCH's independent `journal_check.py` has a different per-step event schema; do not pass ASH's compact JSONL directly to that journal checker without a distinct reviewed adapter. The producer's `--resume` can restart a seed while retaining a prior partial epoch; the adapter never merges these. BIRCH04 must still independently inspect the adapter/producer and verify fixture events before marking the code reviewed.

BIRCH04/32 separately proposes an intentionally **UNLICENSED development-only** 64-root control with at most 1024 odd steps each and 65536 total; this is **not** a substitute for a licensed S129 scientific pilot, nor is it part of this ASH runnable config. The initial ASH conservative 128 × 15000 proposal remains *blocked pending genuine S129 source data*. Codex should choose one explicitly authorized, scientifically meaningful branch, not combine two unequal selection regimes. No pilot has been run by either team's preparation deliverables.
