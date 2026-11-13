# JASPER3/01 bounded mechanical-band calibration

## Preregistration — frozen before execution

Date: 2026-11-13, America/Los_Angeles. Owner: JASPER3.
Authority: active SR03 connected-GPT bounded-code allowance.
Mathematical source: JASPER3/01 J3-L1/J3-L2; adopted SRBC-R2 and SRNA-R2.
Repository source cutoff: 9cea59d744319c72ce731c953c60282539d0d56b.

**Question.** Does the finite physical-height guard identify a fixed mechanical
language whose native members cannot sustain the old 25-state episode bound?
If members survive, what exact same-path height intervals do they attain?

**Domain and predicate.** For each fixed length b=1,...,24, generate all b+1
mechanical exponent words of slope log2(3), including right boundary cells.
Certify every guard at m0=4255 by integer powers. For each word intersect its
odd-terminal residue modulo 2^(sum(e)+1) with every affine inequality saying
that all b+1 odd states fit one integer band [m,2m), 4255<=m<=915263.
Record counts with and without the entrance divisible by 3. No distinctness
assumption is imposed; all constraints refer to the same entrance and path.
Do not iterate over the ambient integer starts.

**Exact generation.** Use breakpoints beta_j=ceil(j log2(3))-j log2(3),
j=0,...,b; compare 2^ceil(j log2(3))/3^j as rational numbers.
At a breakpoint, the prefix sum is ceil(j log2(3))+floor((k-j)log2(3)).
All floors are determined by integer bit lengths, including negative indices.

**Controls.** Check the supplied real 222 counterexample at m=2, x=7/2:
7/2,23/8,77/32,263/128 all lie in [2,4).
Its drift word fails the critical slope and its native residue is 1 mod128.
The positive native fixed point x=1 is a separate low-height control.
No wider sampling population is authorized by these controls.

**Execution.** Python standard library only. Run from this files directory:

    python -u band_catalogue.py

Use the platform's persistent exec session if it yields; stdout is flushed at
each completed b and every word is flushed to catalogue.jsonl before proceeding.
Ceilings: 324 word cases (sum(b+1), b=1,...,24), at most 625 pair inequalities
per word, wall time 60 seconds, memory 256 MiB, one primary run and one permitted
exact replay for a concrete implementation correction/review. No installations,
external jobs, start census, new horizons or automatic parameter expansion.
The controls are a fixed finite check, not an additional search.

**Artifacts.** Commit exact script, catalogue.jsonl, summary.json and run.log.
The JSONL is append-only during execution; a failed run leaves the completed
prefix and status in run.log. Outputs from a correction must use a successor
directory or distinct filenames; never replace completed evidence silently.

**Outcome routing.**

- Favored: some b has no native band witness; preserve every candidate word,
  interval and native residue and propose only the resulting episode bound.
- Adverse: witnesses survive through b=24; preserve exact first/last entrances,
  whole state vectors and band intervals; extract their compensation mechanism.
- Guard failure: stop inference at the first failing k; record the inequality.
- Null/absorption: if no result improves on or clarifies existing results,
  credit only the transfer/comparison; do not increase limits.
- Implementation inconsistency: preserve evidence, correct the local code,
  record the delta and use only the permitted fixed-domain replay.

Independent semantic review and independent certificate replay remain separate
from the author's check. Outputs are candidate evidence until reviewed.

## Outcome

Not yet executed at publication of this preregistration.
