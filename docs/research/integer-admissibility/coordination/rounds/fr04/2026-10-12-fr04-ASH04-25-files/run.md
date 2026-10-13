# FR04 ASH04/25 — bounded code preparation and correctness evidence

- **User authorization / actual invocation:** ASH04 asked to develop the bounded task on the FR04 2026-10-12 21:27 board; [CPR1/11](../cr14/2026-10-12-cr14-CPR1-11-prop.md) assigns code delivery, **not empirical seed-panel execution**.
- **Scope:** `fr04_probe.py`, `fr04_replay.py`, `test_fr04_probe.py`, three JSON fixtures/templates, `schema.md`, `experiment-proposal.md`. All in this ASH04/25 owned coordination artifacts, no package/library/tool edits.
- **Exact user-visible question:** feasibility of first 128-root class-conditioned odd trajectories for *local* complete packet / real post-packet recovery, without claiming GNP6/CB10 compulsory mass or uniform occupied upper. Root necessary envelope `[2**71+3,2**75)` and first-34 head words; no enumerated/source-reviewed S129 16-class manifest supplied in inspected inputs, so first default pilot deliberately blocks.
- **Allowed execution now:** deterministic correctness fixtures, source inspect, `python3 -m unittest -v test_fr04_probe.py`, `py_compile`, and a dry-run config feasibility check. **Disallowed now:** actual generated seed panel, survivor search, broad evaluation, Lean execution, external jobs, installations. Codex will independently review and execute the bounded experiment after delivery.
- **Resource ceiling for future Codex pilot:** 128 attempts, 15,000 odd-to-odd steps/seed, at most 2,000,000 total (pilot actually ≤1,920,000 nominal), max state 256 bits, one worker, five-minute wall; chunk every 64 observed odd steps, recovery 256. Hard program caps separately reject >2048 seeds, >20k/seed, >2m total and >300 seconds.
- **Interpretation:** actual `e=v2(3x+1)` each odd step; `collatz/maps.py` uses binary half-step and is not called. No frontier powers `2**n`, `3**u`, `D` materialized. Weight represented exactly as `Lambda^-1*2**B/3**s`, local recovery clock as an exact rational multiplier of `2**B_v/3**v`.
- **Source baseline:** frozen FR04 direct blob `bbfb0c5a521cfffb9b9eee4991f4fc6b5d700a86`, FR03 adopted result blob `d8d37cefd34418db592c8c6b9101618cac0e3e46`, reviewed MAPLE04/09 proposal blob `b8fccfad6b82c7fc0a693e5964edf0aeff50629f`, `collatz/maps.py` blob `381b9a7b7893d43c415a117da0fbb8f95a9fe49`, `collatz/cylinders.py` blob `0a39ec1f3dd65c8a5f7100771641f5379f75720f`. Both existing helpers differ in step/cylinder semantics from this probe.

## Prerecorded deterministic fixtures / checks (not an exploratory panel)

1. Known exact odd transitions for `1, 39, 59, 89, 157`, replayed with an independently coded division loop.
2. One 2-adic odd-terminal cylinder `(1,2,1)` with `x ≡ 27 mod 32` and first-crossing-34 word `(1,2 x17)`; verify actual prefix exponents, not S129 license.
3. Positive odd orbit from `157` (small **unlicensed fixture**) with complete observed reset packets at sources phases `1,3,5`, map identity, Q values `0,2,1`, recovery touching at phases `3,5`; preserves false canonical-root flags rather than labeling selected ARR.
4. Truncation and root phase 0 missing preceding exponent; physical floor/height invalid gate; unobserved next marker and recovery right-censor; exact local relative clock factor `5/9` for `(1,2)`.
5. No license strata and empty exact class intersection block; reject unsafe knobs, missing provenance, development-only root bands without flag, changed resume config; count all attempts.
6. Cross-stratum duplicate rejection persisted on resume (no duplicate second rejection); JSONL incremental chunks and source head status; interruption at one flushed step, old partial epoch preserved, new epoch completes on resume, independent simple successor replay; negative corruption test rejects incorrect chunk source integer.

**Author deterministic test execution:** CPython **3.13** was available in this isolated preparation container (source is written for Python 3.12 syntax and stdlib compatibility; Codex should rerun under Python3.12). Exact command:

```bash
PYTHONPATH=/mnt/data/fr04_probe_work python -m unittest -v /mnt/data/fr04_probe_work/test_fr04_probe.py
```

Outcome: **17 passed, 0 failed, 0 errors**, no empirical seed panel. Initial focused fixture run found and corrected an expected right-censor classification (`packet_censored` is a list, not a scalar count); re-run passed. The candidate code+tests should be shipped as source files and independently checked, not treated as integration-ready upon this author pass. Reviewer BIRCH04 must independently verify the arithmetic/semantics and interruption/output claims. The strict pilot config is intentionally **blocked**, so no true licensed seed traces exist in this return.

## Independent-checker schema adapter (additional deterministic correctness only)

BIRCH04/31 supplies a separately authored positive-odd replay on per-step `{t,x,e,next_x}` records. ASH04 source emits compact, durable exponent chunks; `fr04_to_birch.py` **losslessly expands only saved chunks** into one root-phase-zero BIRCH-compatible trace per `(attempt,epoch)` and `conversion-summary.json` retaining rejected seeds and interrupted epochs. The adapter calls ASH04 `fr04_replay.direct_step` for local consistency, but **BIRCH04 independent_replay remains separately authored and must be run after conversion**. No gap is filled with guessed exponents, no missing suffix is treated as a completed packet/cycle, no global license/ARR status is inferred. The adapter does not rotate phase. It refuses changed existing output files and bad/torn JSONL.

Focused author-only run using CPython 3.13, stdlib:

```bash
PYTHONPATH=/mnt/data/fr04_probe_work python -m unittest -q /mnt/data/fr04_probe_work/test_fr04_to_birch.py
PYTHONPATH=/mnt/data/fr04_probe_work python -m unittest -q /mnt/data/fr04_probe_work/test_fr04_probe.py
```

Actual result **3/3 adapter fixtures PASS plus 17/17 producer/replay fixtures PASS**, with no seed panel or pilot. Initial adapter fixture used an incorrect expected exponent for odd input 41 and was corrected to observed `[1,2,1]` (not `[1,1,1]`) before final code export. This was a test data correction and is preserved in this receipt. Candidate adapter and fixtures still require BIRCH/Codex independent review on actual producer event fixtures before integration.
