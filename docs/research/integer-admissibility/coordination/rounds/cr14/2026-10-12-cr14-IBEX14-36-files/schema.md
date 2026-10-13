# IBEX14/36 — configuration, exactness and output schema

**Status:** Python 3.12 candidate, not accepted/installed and not an executed research pilot. [Assignment](../2026-10-12-cr14-CPR1-11-prop.md); [owner scientific contract](../2026-10-12-cr14-IBEX14-36-work.md); [run/fixture record](run.md). BIRCH04 independently checks before ASH04 assembly and Codex execution.

## Time and source distinctions

- Every \`step\` is one **observed odd-to-odd** map \(T(x)=(3x+1)/2^{\nu_2(3x+1)}\), starting at observed step zero. The \`collatz.maps.accelerated_collatz_step\` helper uses one **binary** division step and must not replace it. The declared exponent word is an explicit list of positive valuation exponents; \(e_i=2\) means one odd step using **two** binary divisions.
- \`root_phase=0\` is a supplied phase cut in the original declared template; no rotation into a favorable position is performed. \`word_odd_steps\` and \`word_exponent_sum\` are properties of that **supplied template**, not of the observed path after the first mismatch. Each observed prefix has **its own** \((k,N,\rho,D_k)\).
- \`word_source_scope=finite_control\` is an **assigned nonclosing integer comparison** (C1 or Q27) with exact citation. \`explicit_source_word\` is a supplied original legal word, not evidence of the (potentially nonconstructive) large IAHS-R3 family. No possible original cycle is inferred by naming a comparison source.
- \`assigned_comparison_states\` is optional. It is the indexed **assigned** vector of a finite noncycle, never a target cycle. Same-phase equality is an **exact observed state landing onto the named assigned comparison phase**; agreement of exponent letters without numerical state equality is not a landing, and wrong-phase numerical equality is not same-phase reattachment.
- The \`phase\` attached to k when \(k\ge u\) is **only** \`k % u\` relative to a *repeated hypothetical template*. A finite continuation does not have a confirmed cyclic index after word end; its first repeated-template mismatch does not certify violation of an actual cycle word.
- \`original_phase_cap_exit\` and \`rooted_height_exit\` apply only within the first supplied full legal positive-D template interval. The caps \(U_i=2^{L_i+1}\rho_{\rm mech}/D\), \(L_i=\lfloor i n/u\rfloor-E_i\), the strict root cap \(x_0<\rho_{\rm mech}/D\), and optional \(x\ge2^{71}\) floor are **conditional cycle-necessary tests**, not universal properties of ordinary finite Collatz trajectories. Beyond \(u\), full periodicity is unverified.
- An \`actual_state_repeat\` is a literal repeat of a state in one fully observed deterministic positive odd integer trajectory; it gives an observed period from the first occurrence and does **not** automatically prove the assigned original word/root/least-period cycle or existence of a nontrivial cycle.

## Exact cylinder/intersection, no fake source coverage

For declared protected initial word \(e_0,\dots,e_{k-1}\), \(N=\sum e_i\), \(E_i=\sum_{j<i}e_j\), and
\[
\rho_k=\sum_{i=0}^{k-1}2^{E_i}3^{k-1-i},
\qquad 2^N x_k=3^k x_0+\rho_k,
\]
the **unique** seed residue class realizing all exact prescribed outgoing valuations and an odd terminal is
\[
\boxed{x_0\equiv(2^N-\rho_k)(3^k)^{-1}\pmod{2^{N+1}}.}
\]
The extra factor two forces terminal **oddness**, distinguishing the cylinder from the weaker merely-integral \(2^N\) parity cylinder. A direct valuation replay is required on correctness fixtures. The integer interval intersection is exact \(\#\{x\in[L,H]\cap(r+2^{N+1}\mathbb Z)\}\), including endpoints. If the root cap or optional floor is selected, the original request and exact filtered interval/count are both recorded. **Empty, too-many-seeds and unlicensed-root-cap are first-class feasibility outcomes**; no widened interval, automatic sampling or invented rotation.

The declared initial configurations are only small historical controls:
- \`config_control.json\` Q27 canonical \(u=27,n=43\), **root 7 is not a least-period hard cycle**, comparison has seven false joins; initial root interval \([1,44]\), protected prefix \((1,1)\).
- \`config_c1.json\` BISON C1 canonical \(u=17,n=27\), **root 47 is not a least-period hard cycle**, comparison has two false joins; initial interval \([1,107]\), protected prefix \((1,1)\).
Their root intervals are *finite source-control design choices*, not systematic samples of unknown cycles. \`seed_selection=all_or_report_infeasible\` runs **every** exact-cylinder seed if the count is under max_seeds, otherwise refuses the stratum. No hidden conditional random seed or fractional selection weight exists.

## JSON configuration (typed)

- Required: \`schema_version:1\`, \`case_id\`, \`source_revision\` (exact source path@blob), \`word_source_scope\`, \`root_phase:0\`, \`word_exponents\` (positive integer list; 1–4,096 odd steps with sum+1 ≤32,768 bits), \`protected_prefix_steps\`, \`seed_interval.low/high\` (decimal strings or JSON integers), \`require_root_cap\` (boolean), \`seed_selection:"all_or_report_infeasible"\`, \`trace_policy:"full"|"events"\`, \`limits\`.
- Optional: \`assigned_comparison_states\` (exactly \`u\` positive odd integer entries, **finite controls only**), \`minimum_odd_state\` (positive integer or null). Use a null floor for controls whose minima are below the genuine-cycle bound; a non-null floor is a **separate declared stronger conditional stratum**.
- \`limits.max_seeds\` 1–2,048; \`max_total_odd_steps\` 1–2,000,000; \`max_odd_steps_per_seed\` 1–20,000; \`max_wall_seconds\` 1–300; \`max_state_bits\` 1–32,768. All limits are rejected rather than silently broadened. These are safety maxima, not recommended sample targets. Existing output directories are refused.
- The initial fixture configs use \`trace_policy:"full"\`, at most 64 cylinder seeds, 120 odd steps/seed, and total 1,000 Q27 / 2,000 C1 observed transitions. They will not be run by IBEX as empirical panels.

## Durable output

Command **for later reviewed Codex use**, not executed as part of this preparation:
\`python3 probe.py --config config_control.json --out /NEW/UNUSED/WORKING_DATA/DIR\`.

Files created in the new output directory:

| File | Contents and interpretation |
|---|---|
| \`events.jsonl\` | Append-only \`run_start\`, \`seed_start\`, optionally each \`odd_transition\` when full trace, exact \`first_wrong_exponent\`, \`assigned_state_departure\`, \`same_phase_assigned_state_landing\`, \`observed_floor_exit\`, \`original_phase_cap_exit\`, \`rooted_height_exit\`, \`complete_reset_packet\`, \`open_reset_packet_uncompleted\`, \`exact_observed_state_repeat\`, progress \`checkpoint\`, \`seed_end\`, terminal \`run_end\` or failure/interrupt. Every row is JSON with explicit \`event\`. |
| \`seeds.jsonl\` | One exact \`seed_end\` summary for every completed seed. Includes literal integer root and terminal state, actual \`k,N,rho,D_k\`, first wrong exponent and actual state, mismatches, consecutive matches, landing counts, true numeric repeats, first floor/cap/height failures, and exact affine displacement on *observed* k odd steps. |
| \`summary.json\` | Atomically replaced after each seed and on return; immutable source/config/code SHA-256 provenance and exact interval/cylinder sizes, legal/D status and reason, budget and seed counters, scope cautions, terminal \`completed_finite_declared_seed_set\` / \`feasibility_*\` / \`partial_*\`. \`running\` after unexpected power loss means partial, never completed. |

Every potentially large or negative **mathematical integer** value in output (seed/state/\(D,\rho\), cap numerator and affine residual) is an **exact lowercase hexadecimal string**, e.g. \`"0x2f"\` or \`"-0x5"\`; counts/indices/valuation exponents stay small JSON integers. No lossy float, decimal string formatting of huge powers, symbolic \(\Lambda\) materialization or unsafe serializer precision. Timestamps/costs are not used as mathematical evidence. If interrupted, durable committed JSONL prefix plus atomically written counts and config hash remain; the last stream line might be partial only on an abrupt external process kill, to be ignored/replayed by the independent checker.

**Exact terminal identity** after *actually observed* \(k\) odd steps:
\[
\boxed{2^N(y-x)=\rho_k-(2^N-3^k)x.}
\]
All quantities come from actual exponents, not the prescribed word after divergence; the program verifies equality and emits both sides. \`observed_endpoint_equals_root\` is literal \(y=x\). \`full_word_endpoint_inferred\` is always false for the general finite prefix. When the observed complete word matches and endpoint equals root, independent proof of actual least period, canonical rooting and cycles is still separate.

## Reset and reattachment evidence

A reset start is **observed**, at step \(s\ge1\) when \(e_{s-1}\ge2\) and \(e_s=1\). A packet is **complete** only when a subsequent observed reset start closes it. Its full observed exponent list, starting phase label, run of initial ones, tail length and surplus \(\sum_{\rm tail}(e-2)\), and *literal incoming54 if and only if all 54 prior odd steps were observed* are logged. No cyclic wrap or invented reset is permitted. No original FR selected family, clock or canonical weight is inferred. A packet still open when tracing stops is labeled incomplete.
 
For static finite controls, a state can differ from its **assigned** reference at some indexed step and later exactly equal its assigned phase value. This logged **same-phase assigned-state landing** is an observed integer equality, but only a control-comparison reattachment, never a claim that an actual periodic Collatz orbit was repaired. Exponent-letter matches without numerical equality are counted separately. A repeat on the *same* observed trajectory is a different event (exact numeric repeat, eventual odd period).
 
## Selection and handoff

ASH04 assembles FR04 and cross-topic delivery; BIRCH04 independently replays source-root/exponent cylinder fixtures and validates interpretation, truncation and output. A Codex-reviewed first pilot, if authorized after delivery, must follow the process contract \`docs/workflow/computation.md\`: detached run, streamed working_data logs/checkpoints, source/config manifest, one worker, ≤5 min, and explicit partial preservation. The FR04 137-billion-step/CB10-at-8-million regime cannot be observed from these root-anchored 20k-step horizons. \`full_original_ARR_mass\`, selected original packet weight and unobserved full endpoint remain null, regardless of what local candidates exhibit.

**No execution claim:** see \`run.md\` for actual author correctness tests if and only if recorded after the test call. Candidate artifacts need BIRCH mathematics/code/source review and ASH owner integration; source files in this folder are not adopted package code.

**Fail closed on source legality:** for `word_source_scope="explicit_source_word"`, a full supplied word with nonpositive (D) or negative canonical heights returns `feasibility_unlicensed_source_word` and runs no seeds. `finite_control` may still use an unlicensed word for a labeled local arithmetic regression, but never claims physical caps or cycle validity.
