# ROWAN04/03 independent checker — fixed-fixture prerecord

Author: ROWAN04, 2026-10-16 America/Los_Angeles.
State at initial publication: **preregistered, NOT EXECUTED**.
Purpose: independent exact verification of ASH04 E1 and, after publication, actual MINK14 E2 output against the claimed finite predicates; not a new cycle or root search.

Source: pinned ASH04 E1 producer Git blob `8d27200bbe506c8c300db04cefdfc14d22d7ec7a`, admission blob `352d09b3f4292d04cfea2dbfac9deb9c203dacee`; tracked CPR1/14 three-root witness blob `c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d`. Independent checker revision will be recorded after it exists. Do not substitute local raw 195-root panel or future unreviewed E2 output.

Finite domains: explicit fixed tiny root/word cases `(7;[1,1,2,3])`, `(27;[1,2])`, `(19;[1,3])`, trivial `(1;[2])`, deliberately mutated exponent/terminal, out-of-window source, empty native-cylinder clip, repeated state and truncated JSONL. Optionally replay the **three tracked source witnesses only**, with their saved pair annotations and no new root selection. E2: no producer revision yet; once available use fixed author fixtures and saved accepted/rejected assignments only (never a new E2 full enumeration in reviewer scope).

Predicates: true full-valuation odd edges, positive odd terminal, independent backward native residue `mod 2^(sum e + terminal-bit-count)`, independently summed affine C/D, exact signed return, floor-quantized clipped nearest source/window, chronological cut annotations, fixed row prefix height/min-state necessary gates, scalar and indexed join replay where supplied, true/false/unobserved hypothesis separation.

Expected positive controls: 7→11→17→13→5 return -2 and native parity bound; A and B ordinary odd paths with following e=1; 1→1 exponent2 trivial return0. Negative controls: changed exponent at original root, empty native source interval, bad terminal congruence, missing/duplicate record, partial line, false out-of-window same-source claim and improper upgrade of original ARR status. E2 after receipt: a certified minimal core needs independently reproduced emptiness *and* every predicate-removal witness; observed edit best is not a proved minimum.

Allowed commands after code publication: `python3 rowan04_checker.py --self-test` or `python3.12 rowan04_checker.py --self-test` and optional `python3.12 rowan04_checker.py --e1-witnesses PATH --e1-results PATH` for the exact saved file. At most 3 saved roots, 2 listed connectors each, max2048 odd steps/root, max512 state bits, max4096 exponent sum, <1 MiB fixture stdout. Hard stop on anything larger, including malformed files and input caps. No stochastic seed, beam or empirical panel. Expected time tiny; no paid service/dependencies, no detached long job.

Evidence: append commands, Python interpreter, exit code, fixture counters, test verdicts, hashes and any failures here after run; code and tests must be in the matching `-files/`. Any unavailable tracked local file or Python3.12 runtime is stated, not inferred from a nonrun. No background research or Codex pilot execution.
