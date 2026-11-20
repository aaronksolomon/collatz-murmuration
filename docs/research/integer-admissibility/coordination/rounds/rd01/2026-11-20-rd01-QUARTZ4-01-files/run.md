# QUARTZ4 RD01 fixed-control run

## Preregistration — before execution

Date: 2026-11-20, America/Los_Angeles.
Owner: QUARTZ4, continuing claim 415c625c-ee0a-41bc-bba1-90dcc5e60806.
Owning work: [QUARTZ4/01](../2026-11-20-rd01-QUARTZ4-01-work.md).
Authorization: explicit maintainer RD01 invocation and resume; RD01 AGENTS
permits the denominator-295 example and explicitly named one-interval fixtures.
Class: exact fixed-control verification, not a parameter census or search.

### Inputs and question

1. The pinned Armstrong denominator-295 word
   (1,1,3,1,2,1,1,1,1,2,1,5), with its twelve displayed odd numerators.
   Check both clocks, all cycle phases, numerator/gcd, least periods, complete
   rotation mismatch spectra, and membership in the one/two-interval parity family.
2. One-interval fixture I5: n=5, u=3, a=2, c=0, B={0,1,2}.
3. One-interval fixture I8: n=8, u=5, a=3, c=0, B={0,1,2,3,4}.
4. One-interval fixture I6: n=6, u=3, a=1, c=0, B={0,1,2}.
   This tests that primitive words need not have coprime row counts.
5. The twice-repeated presentation of I5, solely to verify period reduction,
   cancellation of the repetition cofactor, and unchanged rational orbit.
   This is the same fixed least-period control, not a further coding family.

Membership uses the proved criterion: for unit h modulo n, the number of
cyclic intervals after reindexing by h is H(w,rot^h w)/2.
Every unit h of each supplied word is checked. No other word is generated.
Complete fixed-word factor counts are recorded as a secondary check of the
one-interval bound; they cannot prove a uniform theorem or an asymptotic threshold.

The favored result is exact agreement of the two clocks and correct placement
of the controls. A mismatch pauses only the affected derived claims and preserves
the first failure. A denominator-295 nonmembership result restricts its use to
the odd-word cancellation class. Membership would instead preserve its explicit
coding parameters. No outcome authorizes a larger panel.

### Command, environment and caps

Python 3.12.14, standard library only; no installation, imported source program,
external model, network operation, or Lean build.

From this directory:

```bash
timeout 15s python3 -u verify_controls.py --output controls.json --events events.jsonl
```

Five named presentations; at most 49 shortcut arrows and 49 by 49 fixed-word
factor/rotation comparisons. Hard time cap 15 seconds; expected memory under
64 MiB. The connected execution tool is the platform job interface. Each fixture
is flushed to events.jsonl before the next fixture, and stdout reports progress.
The final JSON includes exact rational values, all mismatch counts and SHA-256
of the executed code. On failure the event log records the fixture and error.
The parent records completion and any process identifier returned by the tool.
No background job is left after return.

### Evidence and review

The checker derives affine numerators by two different elementary formulas,
then evaluates actual rational branch arrows and exact odd-step valuations.
These internal checks support the saved fixed objects; they are not independent
semantic review of the general mathematical claims.

Execution outcome will be appended below after the run.

## Execution outcome

Completed 2026-11-20 during the active invocation. The exact preregistered
command exited 0 immediately; no ongoing process/session was returned.
All five presentations passed, with exactly 49 shortcut arrows checked.
The code SHA-256 recorded by the receipt is
`215914550972574a670115d7d24a0368358d9141954b7bbffeb886dc8538155d`.

Saved files:

- `controls.json`: full exact final receipt, including both mismatch spectra.
- `events.jsonl`: one flushed complete record per fixed presentation.
- `verify_controls.py`: executed standard-library verifier.

Denominator-295 has minimum coding interval count four and is outside the
two-interval parity family. The three one-interval fixtures have minimum
interval count one. Repeated I5 has two intervals before period reduction,
one afterward, and unchanged denominator five. No new input or expanded run
was selected after these outcomes. A separate semantic reviewer manually
checked the denominator-295 boundary counts and the repetition arithmetic;
no independent code replay is claimed.
