# ONYX2/01 bounded exact arithmetic record

Date: 2026-10-30 (America/Los_Angeles).
State before execution: preregistered; no numerical outcome claimed.
Owning work: ../2026-10-30-sr02-ONYX2-01-work.md.
Authorization: active SR02 invocation; bounded connected-researcher computation.

## Question and exact domain

Test the fixed arithmetic of a proposed shallow determinant-band extension of
SRNP-R7, reusing (not reconstructing or enlarging) the accepted E64 certificate.

1. All integer count pairs 1 <= k <= 64, 0 <= a <= k: among those with
   2^k > 3^a, check 665k - 1054a >= 24.
2. Exact powers for R=40703/40655: check 40703^665 > 2*40655^665.
3. For b=0,...,5 only, check 2^(b+2)*67583^665 < 68052^665.
   b=5 is a predeclared top-guard adverse control, not authorization to
   enlarge any entrance interval or run a trajectory search.
4. For v=0,...,4 only, enumerate the linear count solutions
   665j - 1054a = -v, 0<j<10456, 0<=a<=6597, by divisibility in a.
   Verify j = floor(a log_2 3) using bit_length(3^a)-1.
5. Fixed arithmetic for the negative-template controls at precisions
   r in {3,6,12,24,48,96}: verify their native first r words and every
   coefficient inequality through floor(2r log_2(3)/3) for the gap-four
   pair and floor(r log_2(3)) for three all-odd anchors. These are isolated
   supplied witnesses, not an ambient-root census.

## Command, environment and ceilings

Command from this directory: python -u check_arithmetic.py
The script writes/flushes receipt.jsonl after each test unit; stdout is streamed.
Python standard library only. No installation, network, paid jobs or Lean.
Hard domain fixed above: at most 2144 short count pairs, 32990 level candidates,
and fewer than 5000 supplied-root source steps. Wall ceiling 30 seconds;
memory 128 MiB; evidence below 1 MiB. No automatic domain/horizon expansion.
The platform execution cell is the connected-environment equivalent of a
detached job; partial receipts survive timeout/failure.

## Outcomes and successors

- Pass: retain the exact powers/counts as arithmetic support, and submit the
  target-transfer proof to independent noncoauthor review. This does not
  independently certify the source E64 proof or promote a result.
- Barrier/guard failure: preserve the offending exact count/inequality, restrict
  the proposed band to the proved range, and rederive the transfer analytically.
- Count/deadline mismatch: preserve that witness and withdraw only the 49-slot
  translation pending correction; retain independently valid packing.
- Supplied-family failure: preserve the first failed predicate and restrict the
  claimed counterfamily; do not search for replacements automatically.
- Error/ceiling: retain partial JSONL and source, mark incomplete. No claim of
  exhaustive completion from a partial receipt.

## Preservation

This run record, exact script and compact receipt are the complete run package.
The receipt records Python version, per-unit results, counters and supplied
witnesses. Mathematical arguments remain in the owned work file.

## Outcome

Completed successfully with Python 3.12.14. The single run checked 2144 short
count pairs, 32990 fixed level candidates, and 30 supplied roots over 1288
native source steps. Runtime reported by the script was 0.0093 seconds.
The short barrier is exactly 24, uniquely minimized at (46,29) in the declared
count domain. The ratio guard passed; the top guard passed for b=0,...,4
and failed at the predeclared b=5 adverse control. The five level classes
contain 49 positions, all at their exact first-hit deadlines. Every supplied
counterfamily control passed. No failed or partial run preceded this receipt.

These are author-executed arithmetic/support checks. Independent analytic
review subsequently supplied elementary binomial proofs of the positive
ratio/top guards, so the new positive theorem does not depend on a new
computer-assisted certificate. E64 remains an imported computer-assisted
premise. The b=5 failure is only the recorded fixed-arithmetic method limit.

## Reproduction without overwriting evidence

The script creates its receipt exclusively, preserving an existing receipt.
A clean checkout already contains the committed output. To replay the same
unchanged source, copy the checker to a new empty directory and run there:

```bash
onyx2_replay_dir=$(mktemp -d)
cp check_arithmetic.py "$onyx2_replay_dir/check_arithmetic.py"
python -u "$onyx2_replay_dir/check_arithmetic.py"
```

Run these commands from this files directory. The new receipt is written beside
the copied checker. Compare mathematical records; elapsed time will differ.
This documentation addendum does not change or rerun the recorded code.

