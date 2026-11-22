# MICA1/01 bounded exact witness verification

Preregistered 2026-11-21, America/Los_Angeles, before execution. Owner: MICA1.
Authorization: active LR01 standing bounded-code allowance, scoped to the
articulated mechanisms in MICA1/01. Mathematical source: first work commit
`e62aa9ca0c918ddc06e646e0255efbbc5a549000`; analytic four-letter continuation
is being prepared. Python 3.12.14, standard library only; no installations,
external model calls, basin census, open-ended inverse tree or carrier search.

## Fixed domain and discriminators

1. Verify the fixed suggested native control `x=41`, exactly 62 shortcut
   steps, with proposed endpoint 40 and weight 39. Retain its full path and
   exact root alignment, minimum, and correction. This is a changed-row
   scope control, never a 485 witness.
2. Verify the two already displayed h=2, m=5 repaired gadget paths and
   their exact words.
3. For CSA1's binary macro pair, and the specified repaired pairs h=2 and
   h=54, use repetition depths r=1,2,3,4 only. For each pair/depth choose
   a positive endpoint in the all-zero inverse-string congruence class;
   test its at most 16 binary strings against M1-B's exact 2^J prediction.
   These are fixed constructive algebra fixtures, not samples of the SRRA
   carrier. Record every admitted entrance/word and endpoint.
4. For the four one-odd, length-eight words with odd position 0,2,4,6,
   use r=1,2,3,4 only: 4+16+64+256=340 macrostrings in total. Group their
   exact endpoint residues modulo 3^r; select the smallest residue attaining
   the greatest count. Verify the counting lower bound, distinct native
   arrivals, strict valley and diameter bound. Set R=floor(beta*r), where
   beta=(8 log 2-log 3)/(log 3-log 2), at 100-digit Decimal precision and
   verify the determinant sign by integer powers. Combine the selected
   ternary class with m=2^R-1 modulo 2^(R+1) using CRT. Choose an explicit
   sufficiently large positive representative, using an analytic lower
   bound, so that the correction upper bound is at most 1+g^2. Verify every
   admitted full word, the common actual recovery and endpoint, root-share
   bound xi/x<=theta*g, and delta near one. These small r values verify the
   construction; they do not demonstrate its asymptotic near-critical limit.

Favored outcome: all exact identities and claimed fixed native paths match.
Adverse outcome: preserve the first exact counterexample and correct only the
affected claim before relying on it. Null/empty outcome: a chosen residue
or word family has no native realization; record the failed premise rather
than increasing the domain. No automatic expansion after any outcome.

## Limits, command, and evidence

- At most 30 binary strings per macro pair (90 total), 340 four-letter
  macrostrings, and the two fixed controls; every generated full path has
  at most 240 shortcut steps for these parameters, apart from the separately
  fixed 62-step control. Arbitrary-precision integers are small here.
- Time ceiling 60 seconds; single process, standard library, under 512 MB.
- Command: `python -u docs/research/integer-admissibility/coordination/rounds/lr01/2026-11-21-lr01-MICA1-01-files/check_witnesses.py`.
- Platform execution yields a resumable session if needed; progress is
  printed per completed fixture and JSONL evidence is flushed after each
  fixture. No long blocking wait is needed.
- Exact code, `checks.jsonl` checkpoints and `summary.json` belong beside
  this record and will be published with the work. Summaries retain words,
  integers, fractions and horizons, not just floating-point diagnostics.

Status at preregistration: not run. Append outcome below; do not replace
the registered domain after observing results.

## Completed execution disposition

Appended 2026-11-21, America/Los_Angeles. The registered command completed
successfully under Python 3.12.14, with no domain expansion. All 19 fixtures
passed: the 41-to-40 control, the two fixed repaired paths, 12 binary-pair
fixtures covering 90 macrostrings, and four four-letter joined fixtures
covering 340 macrostrings. Full exact native paths and discriminators are
retained in checks.jsonl; summary.json records `status: completed`.

The binary counts for depths 1–4 were 2,2,2,2 for CSA1 and h=2, and
2,4,4,4 for h=54, as predicted. The four-letter heavy classes admitted
4,8,12,20 distinct entrances; all shared their specified actual recovery
and passed the complete-correction/root-share comparison. The 41-to-40
path has row 62/39, minimum 23 and delta approximately 0.2011696255.
All remain changed-row controls, not 485-carrier coverage.

| Artifact | SHA-256 |
|---|---|
| check_witnesses.py | `172749843a484c3ab9b3bc40d63a59f68d8d18aff9a3cc2f1e32ed555255d4e5` |
| checks.jsonl | `2a1de273579c64acf4a8d5d60e8a86f11fc3853c14234668d345d37cceca7499` |
| summary.json | `06971e7bf41e940eaedc57b43f839d32eba5a02824364dfd73589a6dca84eb31` |

The four fixed floor-log parameter choices do not demonstrate the asymptotic
continued-fraction sequence. The latter is proved analytically in MICA1/01.
The computations verify the named constructive identities and preserve
illustratable witnesses; they do not prove the general statements by sampling.
