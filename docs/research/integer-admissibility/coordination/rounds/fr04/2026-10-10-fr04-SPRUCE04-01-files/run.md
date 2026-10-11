# SPRUCE04 / 01 — bounded exact reset-history checks

## Prerecord R1 (written before execution)

- Owner: SPRUCE04; active invocation and unchanged FR04 bounded-computation
  authority. This is a local exact test, with no installation, network job,
  expansion or cycle search.
- Mathematical source: [owned work Entries 2 and 4](../2026-10-10-fr04-SPRUCE04-01-work.md).
  Entry 2 published blob `ecc162ba4ee2add9a2d4578e9fc1d24679362e32`;
  Entry 4 precheck work blob `6f6a4f7bc031ebc5e88afc2a93deac5a6c1f1d18`.
  The source delta is the appended simultaneous proof and its explicit
  supplied-head clock charge; unchanged published Entry 2 is preserved.
- Purpose/falsifiers: challenge the exactly-two modular branch kernel,
  actual valuations and parity, the certified oldest reset, legal indexed
  heights, 22 actual height changes, floor, normalized clock-loss bounds,
  preservation of all five JP1 states and legal low/high gap completions.
  Any failed assertion preserves its exact case and blocks only the affected
  claim pending repair and independent delta review.
- Domain: the exact fixed row, $u=137528045312$, $z=80448749305$;
  one scalar test root $x=2^{71}+3$.
  Exhaust every unit residue modulo 27 through a positive odd representative.
  For MR54 test phases 900 and 2048, source heights 0 and 9, every
  $p=0,\ldots,26$, and four deterministic binary branch patterns
  (all zero, all one, alternating zero/one, its complement): 432 histories.
  Select sources by the JP1 residue set above the exact clock target 40.
  For the simultaneous variant use the first three actual JP1 seed packets
  at phases 2048, 4096 and 6144, with $K=0$ and the exact least-source
  recursion; test the same four patterns: 12 histories. These are samples,
  not enumeration of the $2^{27}$ or $2^{27M}$ families.
- Additional exact checks: $7/12<z/u<2/3$, 54-edge rise bounds,
  806-edge reserve bound, and low/high legal gap words of lengths 1994/1991,
  endpoint heights 0, 1 and 470, and start heights 0/1. Use rational
  geometric upper/lower price bounds; no floating evaluation of $\Lambda$.
  The proven input $\delta x>B_*$ is used only as an upper clock clearance;
  this run does not calculate the huge determinant or license a head.
- Ceilings: 45 seconds wall time enforced by the script, at most 500
  histories / 30,000 checked incoming and outgoing edges, at most 16 gap
  paths / 40,000 gap edges, and 5 MiB total compact evidence.
  No random sampling, package installation, subprocess search or external
  service. Standard library only, Python 3.12.14.
- Command from repository snapshot root:
  `python3 -u docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-10-fr04-SPRUCE04-01-files/reset_check.py`.
  Use the connected platform's retained process session, yielding after
  one second if still running. The script writes and flushes every case
  to [events.jsonl](events.jsonl) and progress to [run.log](run.log);
  this is the platform equivalent of a detached streamed bounded run.
  No usable output depends on retaining the tool response.
- Checkpoint schema: record stage/case, exact source and oldest integer,
  phase/height/pair count, chosen word, normalized exact loss, height
  extrema and change count; kernel rows retain all qualifying exponents.
  Failures include the active exact case and traceback. Successful terminal
  counters go to [summary.json](summary.json). Partial evidence survives
  timeout or interruption. Code is [reset_check.py](reset_check.py).
- Outcome routing: pass supports the audited formulas on this finite domain
  only; the analytic proof carries general quantifiers. A counterexample
  triggers the smallest scoped correction. A resource/null outcome is
  recorded as incomplete, with no larger rerun automatically authorized
  by this prerecord. No outcome supplies actual common-head gaps, original
  ARR membership or cyclic closure.

## Outcome

Pending. No research execution preceded this prerecord.

### Completed R1

- Status: **passed**, exit code 0. The originally prerecorded 45-second
  limit was unchanged. Runtime reported by the checker: 0.851541 seconds.
- Prerecord blob before execution:
  `002666db6ad995b4e59815ebf7ee7395eee14be6`.
- Exact checker blob:
  `2b49b20d6d9f8f75803bcf064090f3619209f19c`.
- Terminal counters: 18 modular kernel cases; 444 histories (432 MR54 and
  12 JP1+26), 25,308 actual odd integer edges; 12 legal gap paths and
  23,910 checked gap edges. All assertions passed.
- Evidence: [events.jsonl](events.jsonl) is the flushed per-case record;
  [run.log](run.log) contains streamed progress and terminal status;
  [summary.json](summary.json) contains terminal counters. No failure,
  timeout or resource expansion occurred. Combined code and evidence is
  below 0.4 MiB.
- Scientific scope is unchanged: finite exact support for the audited
  formulas and boundary cases. This did not test or provide an actual
  common-head gap, original ARR membership, licensed-head coverage or
  cyclic closure. No optional larger run was launched.
