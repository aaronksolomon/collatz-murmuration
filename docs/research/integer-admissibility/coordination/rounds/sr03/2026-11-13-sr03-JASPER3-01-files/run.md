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

### Primary completion and independent replay

The primary run completed all 324 cases in under one second; all 24 exact
guards and the fixed real/native control passed. The first empty transition
length is 14. At length13 there are exactly three native entrances, one prime
to3; at length12 there are fourteen entrances, nine prime to3. Full evidence is
catalogue.jsonl, summary.json and run.log. No cases or states were sampled.

The independent helper certificate_review inspected the actual proofs/code and
ran verify_certificate.py against the same saved domain. It imports no primary
code and reconstructs language, native residues and intervals by separate routes.
All324 rows pass; independent_review.json and independent_review.log preserve
the replay. The exact source hashes and semantic verdict are in review.md.

Two additional hand-derived fixtures were then checked as fixed arithmetic,
not a new search: the sole three-unit 14-state path's next odd state is183979,
below every allowed band minimum; the existing length14 row at residue1025915
has a15-state path first fitting integer band parameter924369. The review
addendum and fixed-fixture receipt distinguish these consequences from the
registered catalogue run. Neither establishes cycle completion.

## Second preregistration — fixed-witness minimum attachment

Recorded before executing this second phase, 2026-11-13. This is a newly
declared, bounded continuation of an explanatory test, not an automatic
expansion of the original catalogue. The population is fixed by the completed,
independently replayed certificate; no new entrance or word is admitted.

**Question and exact population.** Can any of the nine three-unit native
13-state windows in the saved b=12 catalogue respect a cycle whose actual
minimum lies in that window's compatible band interval? Input is the exact
catalogue.jsonl with SHA256
`e21c84c126d63254a727fa900a4730818ec72bb1447b3c41a656f9863868700c`.
Select `first_three_unit_witness` in each b=12 row with positive
`native_three_unit_count`; all nine such counts must equal one. The entrances
are exactly:

| Entrance | Compatible integer band interval |
|---:|---:|
| 941051 | [893265,915263] |
| 322667 | [242001,258427] |
| 905209 | [644433,678907] |
| 1018361 | [688173,724987] |
| 490297 | [294513,310267] |
| 1129273 | [635217,678331] |
| 158369 | [84561,89083] |
| 1008289 | [511026,538363] |
| 484001 | [242001,245305] |

**Predicate and horizon.** Starting after the last odd state of each saved
13-state vector, calculate at most 64 further odd-to-odd transitions using
the actual valuation of 3x+1. Stop that witness at its first odd value
strictly below the LOWER endpoint of its compatible band interval. Leaving
the band upward does not stop or reject the path. A value below only the
upper endpoint does not reject the whole interval. These are attached native
paths, with no independently chosen later residue or correction allowance.

**Command, ceilings and evidence.** Python standard library only:

    python -u fixed_witness_continuations.py

Exactly nine witnesses; at most 576 new odd transitions total; 60 seconds
wall time and 256 MiB memory. One primary execution and one independently
implemented exact replay are authorized within this fixed domain. Preserve
the exact script, all initial states/intervals, every further state and its
valuation in continuations.jsonl, the aggregate in continuation_summary.json,
and a flushed continuation_run.log. Flush a complete JSONL row at each
finished witness. Do not overwrite completed evidence on an error: preserve
it and record any corrected successor separately. No package installation,
external job, ambient start census, longer horizon, or shorter-word expansion.

**Outcome routing.** If all nine descend below their interval's lower endpoint,
propose only the resulting exclusion of 13-state low-band windows on a cycle
in the declared moderate range. If any survives 64 steps, preserve the full
survivor and residual possible minimum interval; make no convergence or
eventual-descent assertion and do not extend the horizon. If scope or arithmetic
checks fail, stop and retain the completed prefix. Independent review must
check coverage of the nine witnesses, their original intervals, the exact
native transitions, and the strict comparison with each lower endpoint.

**Preregistration status.** Not executed at publication of this section.

### Second-phase completion and review

All nine witnesses reached a first odd state strictly below their entire
compatible minimum interval. The run used 21 additional odd transitions in
total, at most five for one witness, and had no survivors. Every fixed input,
original path/interval, attached exponent and state is saved in
continuations.jsonl. The independently written verify_continuations.py
replays primitive shortcut steps, checks exhaustive coverage of the saved
nine inputs, recomputes the original band intervals, and verifies the local
and aggregate affine identities plus the first-crossing condition. Its
continuation_review.json/log and review.md §9 accept J3-C4: every three-unit
13-state window in the registered band range forces a below-band odd value
within five further odd transitions; consequently L12=0 on the target cycle.
This preserves the distinct sharp local result of 14 states.
