# QUARTZ2/01 — bounded fixed-control arithmetic

Preregistered: 2026-10-30, before implementation/execution.
Authority: actual QUARTZ2 invocation, SR02 AGENTS and the standing bounded
connected-theory allowance. Baseline canonical sources and the analytic
construction are pinned in the matching work file. No installation, external
job, Lean check, row census or automatic expansion is authorized here.

## Question and exact domain

Do the two already published SRNP-R8 control pairs still pass exact
first-hit numerator interval bounds after fixing BOTH a ten-bit native head
and a seven-odd-input native terminal tail on the same block?

- Root: `m=614395`.
- Endpoints: `y=614399` and `y=614911`, tested separately against that SAME m.
- Only split: `(N,A)=(6809,4296)`, `(L,V)=(3647,2301)`.
- Only forward depth: `h=10` at these three roots.
- Only terminal depth: `k=7`, padded length `t=35`.
- Tail construction: work Q2-T; at each reverse odd endpoint choose the
  smaller of the two displayed exponents that keeps the predecessor prime
  to three, prepend its native block, and prepend zeros to total length 35.
- No other roots, endpoint pairs, rows, depths, or variable search panel.

For each of the four block instances, preserve the fixed head, tail, root,
endpoint, counts, exact extrema and their comparison with the required
numerator. For middle odd index j from a through A-k-1 use

`p_min(j)=h+j-a` and
`p_max(j)=min(bit_length(3**j)-1, N-t-(A-k)+j)`.

The head and tail positions are fixed. These componentwise extrema give
the exact numerator interval hull of this fixed-head/fixed-tail first-hit
language; the accompanying analytic proof, not numerical agreement, owns
that general assertion. Preserve also the syntactic minimum-numerator word
in compressed form and its provably false all-ones middle connector.

## Command, limits, preservation

Command from this directory:

```bash
python -u check_fixed_tails.py --out receipt.json
```

Standard-library Python only; one process, at most 30 seconds wall time,
256 MiB address-space soft limit, 20 CPU seconds, at most four block
instances (total prescribed physical length 20912). Output is flushed for
each root and block; the JSON receipt is checkpointed atomically at each
completed unit. Platform asynchronous execution is the session equivalent
for this short bounded job. Code, input constants, final/partial receipt and
stdout log are preserved in this owned artifact directory and published with
the result. No random seed is used.

The receipt records: interpreter, parameters, exact local words and states,
terminal reverse exponents/padding, modulo-3 valuation, binary and ternary
addresses, shared-root CRT pinning, word extrema digests, exact signed
comparison margins in hexadecimal, and all-ones failure depth. It does not
claim a long native connector or a complete trajectory run.

## Outcomes and routing

- All or some pairs rejected: preserve the first exact failed bound per
  pair. It is a stronger relaxation restriction on that fixed control, not
  target-wide coverage. Analyze the binding tail/position constraint before
  proposing another run.
- Pair survives: preserve the same tuple and both exact fixed-tail hull
  tests, plus certified false middle connections. State precisely which
  discrete numerator-attainment condition remains absent.
- Syntax/local-admission failure: preserve the offending prefix/tail
  state and restrict/correct the analytic construction. Do not run downstream
  checks using a broken premise.
- Implementation/resource failure: retain partial JSON/log/code and the
  failing unit; mathematical outcomes remain unestablished for it.

No outcome triggers an automatic enlargement of this domain.

## Execution record

Initial run completed in 0.037 seconds on Python 3.12.14. All three local
controls and four block instances completed, with partial checkpoints saved
throughout. See `receipt.json` and `run.log`. The gap-four pair fails the
return block's fixed-tail upper bound; the gap-516 pair strictly survives
both fixed-tail hulls. The minimum-numerator completion has a certified
false all-ones middle at each prescribed entrance. These are the declared
rejection and survival branches, not a scope-expanding outcome.

The first remote upload of this preregistration lost its response; a fresh
read found the path absent. The exact local preregistration existed before
implementation/execution and is preserved by this file's opening sections.
Code publication succeeded before execution. No missing remote receipt is
represented as a successfully published preregistration.

## Independent verification and one exact failure word — preregistered delta

Before this next execution, authorize only the same three roots, two pairs,
four fixed block instances, h=10 and k=7 above. An independent reviewer may
implement a second exact evaluator of the saved inputs and check the code,
extremal words, native local histories, both pair outcomes and CRT pinning.
Use the same 30-second/20-CPU-second/256-MiB limits; preserve the independent
script and flushed/checkpointed output. This is a fixed-data independent
verification, not a search or depth expansion.

Additionally check exactly one supplied sixteen-bit failure word at the
existing root m=614395: `1101101101101010`, with claimed actual endpoint
553582 and ten odd inputs. Verify its sixteen prescribed native steps and
first coefficient contraction at the final boundary. This named witness
tests whether the surviving local/interval tuple is already known to fail
the much longer first-hit connector. Do not extend beyond sixteen steps or
test other roots/horizons. If the supplied word fails, retain the mismatch
and remove that claim; the previous fixed-tail results remain independent.

Suggested independent command, from this directory:

```bash
python -u verify_independent.py --out independent-receipt.json
```

Independent code/output and review are pending. No further research domain
is activated by either outcome.

## Padding discriminator — fixed arithmetic preregistration

The named next question in work Entry 2 is now bounded to ONE existing
return-block control: source614399, endpoint614395, counts(3647,2301),
the same ten-bit head and the same seven reverse exponents already saved
in `receipt.json`. Delete ONLY the twelve leading padding zeros from the
35-bit terminal word into614395, leaving its already recorded genuine
23-bit tail. No native steps outside the original35-bit tail are generated.
The endpoint, last seven odd positions, terminal congruence (including its
extra unit digit), forward head, row and required numerator are unchanged.

Compute the old and new exact Q2-H extrema. Preserve the exact upper-hull
gain, lower-word equality, fixed-tail affine data and the pass/fail outcome.
Favored rejection or adverse survival both answer the question: respectively
retain the remaining exact deficit, or show that optional leading-zero
information caused the old failure. No automatic alternative-tail search,
additional tuple, further native depth, or additional row follows.

Command: `python -u check_unpadding.py --out unpadding-receipt.json`.
One process,30seconds wall,20CPU seconds,256MiB, standard library;
checkpoint JSON and flush one event per fixed old/new calculation. Preserve
script,receipt and log. Independent replay/semantic code review may cover
only this same fixed arithmetic, with the same ceilings, and preserve its
own receipt. This records authority before the next implementation/run.

**Disposition before execution:** the unpadding comparison was resolved
analytically: the normalized upper-hull gain is greater than10/3, whereas
the already independently verified deficit is less than3. The lower hull
and terminal residues are unchanged. The prepared `check_unpadding.py`
has **not been executed**; there is no unpadding receipt or log and no
numerical outcome is attributed to it. Its source is preserved only as an
optional reproduction companion. The new analytic argument is undergoing
noncoauthor review before return.

## Final execution and review disposition

2026-10-30: QZNUM2's independently authored evaluator completed the same
fixed-control domain and the one supplied sixteen-bit failure witness in
0.281 seconds on Python3.12.14, within the stated limits. It matched all
four exact signed margins and all extremal-word hashes. Artifacts:
`verify_independent.py`, `independent-receipt.json`, `independent-run.log`
and `review-qznum2.md`. The original checker/receipt/log remain unchanged.

QZREV2 accepted the assembled analytic work, including the sharp extrema,
greedy class maximum, unpadding gain and exponent-one counterfamily.
Its frozen `review-qzrev2.md` hashes the reviewed scientific body. Neither
review is canonical adoption; Codex retains its integration/reproduction gate.
The prepared unpadding checker remains unexecuted. All executed sessions
are complete; no background job, expanded panel or formal check remains.
