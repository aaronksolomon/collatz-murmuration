# LOP8/26 — Explicit finite integer survivors

Preregistered: 2026-09-30 15:23 -0700. Owner: LOP8.
Authority: explicit maintainer request for actual starts and standing bounded
active-round permission. Baseline: `78044110`; only owned L26 code/note and
LOP8 board status change before execution. No network or paid services.

## Domain, predicate and limits

Construct, rather than sample, these nine cases. Rows are (n,u); all have
coprime u,z=n-u, 0<z<u and D=2^n-3^u>1.

| ID | Row | Legal bridge | Repetitions | Minimum requested physical state |
|---|---|---|---|---|
| m8-h1 | (8,5) | mechanical L=0 | 1 | 1 |
| m8-h4 | (8,5) | mechanical L=0 | 4 | 1 |
| m8-h16 | (8,5) | mechanical L=0 | 16 | 1 |
| m8-floor | (8,5) | mechanical L=0 | 1 | $2^{71}$ |
| m65-h1 | (65,41) | mechanical L=0 | 1 | 1 |
| m317-h1 | (317,200) | mechanical L=0 | 1 | 1 |
| m317-h4 | (317,200) | mechanical L=0 | 4 | 1 |
| m75235-h1 | (75235,47468) | mechanical L=0 | 1 | 1 |
| l13-h4 | (13,8) | L=(0,0,1,1,1,1,1,1,0) | 4 | 1 |

For each, derive the rational periodic odd-state numerators over the common
denominator D. Set beta=1+max v3(numerator+D). Choose the least positive
x with D*x=rho modulo 2^(hn+1)*3^beta, then the least nonnegative lift
meeting the specified floor at every odd junction (including the endpoint).
Replay actual physical Collatz steps T(odd)=(3x+1)/2, T(even)=x/2.
The original unhalved 3x+1 convention is not the step counter.

Check exact branch word and gaps, all positive integer and three-free states,
all targeted ternary valuations, local repair and cyclic-shaped repair sums,
ordered repair identities, distinct physical states, exact affine endpoint,
endpoint defect/product relation, and actual min/max. Compare both root and
all odd states against C=2^(M+1)*rho_mech/D; failure is recorded as failure,
not relabeled inapplicable. Report whether the *entire* same congruence class
has empty intersection with this fixed upper bound, not merely one bad lift.
Report first-block and whole-window relative return gap and precision in bits.

Additional fixed controls: replay hand-derived start141179 for the mechanical
(8,5) word twice; require odd endpoints141179,134011,127207. Check the known
trivial start1 with its true gap1 as a closing control, and start 319 on the
nontrivial mechanical (8,5) word as an incorrect-word negative control.

One actual filter-related family: row(13,8), parent L above. Use four child
profiles consisting of two distinct contained legal profiles K1,K2 and their
pointwise minimum/maximum, frozen in code before launch. For each exact
W=(rho_child-rho_parent)/4 choose least positive m congruent D^-1 W modulo
2^(n-2+8); y=x+4m. Replay the parent and children for one full block; require
the exact difference of their return defects to be 4(W-Dm)/2^n and divisible
by256. Explicitly test m<=floor((rho_mech-rho_parent)/(4D)). This is relative
matching on a nonzero actual parent, not RR bounded-zero survival. Check the
four masses' valuation identity under min/max (union/intersection).

No randomness or adaptive expansion. At most nine trace cases, four child
trials, three controls; fewer than100000 physical steps in the construction
panel, plus at most one independent replay of the same certificates.
Standard library, Python 3.12.4, wall ceiling180s for the panel,512MiB working
memory target; no full state traces for the large case. Check deadline/progress
at least every2048 odd steps; stream JSONL per completed case and checkpoint
stage/index for partial preservation. Preserve raw failures and partials.

Favored: an explicit bundle survivor, with exact input and checks. Adverse:
violated bounds or empty feasible fiber identify the precise missing condition.
Null/error: mark incomplete or failed and correct only implementation defects
within this same domain; no enlargement. No result is a nontrivial integer
cycle unless exact closing really holds. Source zero/minimality and global
least-period/length hypotheses are not instantiated by an open word.

## Execution and evidence

Code: `construct.py`; launch: `launch.sh`.
Session: `lop8-cr08-l26-integers`.
Command: `screen -dmS lop8-cr08-l26-integers /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-26-files/launch.sh`.
Raw output directory: `working_data/lop8-cr08/l26-integers/`.
Status: `run.log`, `checkpoint.jsonl`, `cases.jsonl`, `summary.json` there;
`screen -ls` if still active. Files open exclusively to preserve earlier output.
Completed compact certificates and exact starts will be copied into this owned
files directory after review. Raw logs remain local/ignored. This run.md is the
single operational record. Independent fixed-certificate checking is included
in the same bounds and will be recorded here; it does not authorize a search.

## Panel outcome and registered independent replay

Panel completed in 9.344 seconds of Python time (final serialization/checkpoint
at 9.394s), all nine cases, four legal child trials and three controls. Executed
code blob `2e79ec5f512c17952f13104d9ccd1284d6ed2e97`, Python 3.12.4.
The source cutoff remained `78044110` for mathematical inputs; immediately
before launch main was `cd2b0799` after the intervening coordination check.
Only L26 files were untracked; no canonical source or code was changed.

Nine cases pass their exact prescribed gaps and ternary traces, all positive
and three-free, distinct including the terminal physical state, with the
recorded repair identities. All nine fail both canonical-root and common
cycle-state ceilings, and their entire positive trace congruence class has
empty intersection with the common upper bound. None closes. The four child
trials pass the exact relative-defect/mod256 identity and legal union/meet
mass identity; all fail the coarse positive bounded-source range, which is
empty for this parent. Three controls behave as specified.

Compact evidence `certificates.json` is a lossless selection of the nine
input/start/end/check fields and full controls/filter-family records from the
398860-byte raw summary; reconstructed huge numerators/denominators and
redundant intermediate/extreme values are omitted. Starts and endpoints are
decimal strings in the compact file. Raw state-summary/log/checkpoint files
remain local/ignored; all inputs needed for fresh-clone replay are tracked.

Independent replay registered within the original fixed-certificate allowance:
reviewer `/root/slot_abstraction`, standalone `verify.py` importing no
construction functions; `verify-launch.sh`; screen `lop8-cr08-l26-verify`.
Command: `screen -dmS lop8-cr08-l26-verify /bin/zsh docs/research/integer-admissibility/coordination/rounds/cr08/2026-09-30-cr08-LOP8-26-files/verify-launch.sh`.
Inputs: this directory's `certificates.json` only. Outputs under the same raw
directory: `verify.json`, `verify.log`, `verify-checkpoint.jsonl`. Same180s
ceiling, no new rows/search. Code/compact replay result will be retained here.
Status: verifier preparation; the constructor result is complete.

## Independent verification outcome

**Completed and accepted**, one actual replay in 10.1791s. Nine cases and
77113 case physical steps, all three controls and four filter children;
77184 total physical steps including the negative control's prefix. Exact
outgoing valuations, CRT congruences, ternary traces, every physical digest,
minimal floor lifts, repair identities, endpoints and common-ceiling empty
fibers agree. The first sandboxed screen command created no session/output;
the identical registered detached command with local execution escalation
then completed. This was not a second numerical replay.

Tracked outcome: `verification.json` (byte copy of raw `verify.json`).
Input SHA256: `3f322e06508c1e51d00c7093c3e92eda82e52f6ea9a7de479e8739198b2aed5b`.
Executed checker SHA256: `76f3d99f0a9e4e546188d127cd3d34c9f5fe7a834e73948de64bfc3aa438013b`.
Scoped Ruff check/format passed on both scripts; no full suite or new search.
The initial convenience summary read used a system Python lacking
`set_int_max_str_digits`; rereading with the declared repository Python 3.12.4
succeeded and did not rerun the experiment.

Fresh-clone replay uses the tracked checker and certificates. From repo root,
create a fresh writable output directory, then call `.venv/bin/python verify.py`
with the full checker path and `--input` pointing to `certificates.json`,
`--output` and `--checkpoint` pointing to new files. The supplied detached
launcher creates the declared raw directory and refuses to overwrite logs.
The certificate omits redundant giant values that the checker reconstructs;
it requires no ignored raw file. Source-run logs/checkpoints remain local-only.
