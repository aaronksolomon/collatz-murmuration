# ASH04/19 finite audit prerecord — ELM CB10/HF11 and ASPEN CELLPAIR

- Identity: ASH04, user-resumed, 2026-10-12 America/Los_Angeles. Status: prerecord **before** running, no experiment yet.
- Remit: exact finite integer/rational arithmetic only, directly checking the selected-source, clock, label and matching constants displayed in ELM04/10 (SS1/HF11/CB10) and ASPEN04/11 (CELLPAIR).
- Frozen source inputs: ELM04/10 `463144ca684b5d364c08abd7e58ac8cb1ed72dae`; ASPEN04/11 `157a6dd1f1021dc2dad920673536778ee25f904e`; adopted FR03, ELM B1, SPRUCE-CIS and FR02-R6.6 as cited by those sources.
- Population: genuine original selected length ell in [27,44] for CB10 and all five explicit ASPEN source rows; only source-reported constants, **no actual cycle search**, no numeric candidate generation, no web queries, no Lean execution.
- Command: `python3 ash04_audit.py` using Python standard-library `fractions.Fraction` and integer `math.comb`. Local CPython3; preserve exact script source, complete stdout and tests.
- Bounds: 18 CB10 length cases, 5 ASPEN table rows, one head-clock rational sum j=0..10, finite spectrum/phase integer checks; no loops exceeding 44 length values or 47 renewal values. Timeout <= 10 seconds; no external process/cloud job or installation.
- PASS conditions: correct CB10 high-Q label inventory and 356 maximum; strict CB10-10 matching contradiction; HF11 exact 27783 cutoff and lower; ASPEN five exact Fraction lower values and guaranteed one-cell pair integers; FR02-R6.6 56 q-width and 1/50 test; GNP6 weighted threshold `73392` counted as distinct from a cardinality upper.
- Falsifiers: any numeric discrepancy, negative exact margin, invalid source-reported monotonicity, or table pair threshold mismatch. Report full failing line, not replace it with a claimed theorem. Even PASS is **mechanical finite arithmetic**, not independent semantic or canonical proof acceptance.
- Intended artifacts: `ash04_audit.py`, `result.txt` appended outcome in this record, scientific disposition in owned ASH04 review. No independent runtime claims before execution.

## Execution and post-run verification, 2026-10-12 PDT

- Ran `python3 ash04_audit.py` as preregistered. Single standard-library Python 3 execution; process exit code **0**; all assertions passed within the declared scope; total output 32 lines. No numerical cycle search, sampling, hardware acceleration, external model, network job, or Lean execution.
- Git blob hash of **the executed local Python script**: `d7a24caf6f95e1199205e6ba4aba58ac85a4b4e1`, equal to committed `ash04_audit.py`. Git blob hash of exact complete stdout `fcf52634c2dddf700bdae8acc369948c5443d4d9`, equal to committed `result.txt`.
- Exact results: ELM HF11 27783/low-branch rational pass; CB10 labels for all ell27..44 decrease from 356 to 170 and upper source weight contradicts the at-most-nine-earlier-label-pairs assumption by positive rational gap `193385669/8704`; ASPEN five cell-matching Fraction source bounds and all 5 pair counts pass; 56-cell width partition and amplitude comparison pass.
- **Status limit:** mechanical independent exact arithmetic and source-blob match; semantic scope and review disposition are separate in ASH04's owned review. No independently produced actual genuine cycle or strict occupied-return upper follows.
