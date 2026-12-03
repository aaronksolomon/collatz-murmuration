# RUTILE3/02 — fixed determinant and same-path rank checks

## Preregistration — 2026-12-02, before execution

Authority: manually resumed LR03 researcher, same RUTILE3 claim and shared
bounded mechanism-code allowance. Owner: [RUTILE3/02](../2026-12-02-lr03-RUTILE3-02-work.md).
No wave-2 numerical research has been executed before this entry.

**Question and proposed implications.** Check the exact native block commutator
K=(3^q-2^M)rho_U-(3^p-2^L)rho_B, its paid dyadic denominator, overlap identities,
full-cut gcd and cyclic-prefix valuation formula. Test the failed implications
that native nonzero commutators automatically have large forced 2/3 divisibility,
that boundary prime support contains the commutator support, and that a repeated
symbolic context bounds the rank of the actual odd-step solution group.
Check the cubic-entry proper-power sharpness example and its repeated rational
cut, keeping actual state distinctness separate. These are exact checks of
proof-derived fixed fixtures, not sampling evidence for a universal theorem.

**Declared inputs, selected analytically before execution.** Exactly six
unchanged-evaluator requests, all seed/offset/length observations:

| Seed | Offset | Length | Expected row | Purpose |
|---|---:|---:|---|---|
| 108 | 0 | 8 | (8,5) | Retained short native control; cut 5 has K=817. |
| 9 | 0 | 10 | (10,6) | Native two-boundary parent, 9 to 8. |
| 9 | 1 | 8 | (8,4) | Its own actual middle 14 to 5; cut 3 has K=-237. |
| 65 | 0 | 4 | (4,2) | (10)^2, lift 4, private primes 5 and 7. |
| 6785 | 0 | 6 | (6,3) | (10)^3, lift 106, private primes 5,7,11. |
| 2154 | 0 | 10 | (10,2) | (01000)^2 to 19, repeated rational odd cut despite distinct actual states. |

The last fixture is a=3 in B=0 1 0^a, Q=2^(a+2), with m the least odd
integer at least 2^a satisfying Q^2 m=2Q+6 (mod 9). Here m=19,
w=202 and z=2154. This is a hand-derived family member, not an exhaustive
search for m. The two repeated-context rank controls are CRT constructions.
The 108 control is prior; the fixed 9 parent/middle illustrates the boundary
shape but does not meet the asymptotic critical dominance hypotheses.

One separately labeled analytic-map control uses the 5x+1 shortcut cycle
208,104,52,26,13,33,83,208, word 0000111. At cut 5 its commutator is
525=3(208-33). It is not a Collatz witness and must not enter the LR02
evaluator, schema, scores or collection. Its purpose is to expose the
inference from generic commutator nonvanishing to cycle exclusion.

**Selection bias and scope.** Tiny constructed positive trajectories,
including higher lifts and repeated words. No representative population,
485-row claim, critical survivor, asymptotic retained family or census.
Least replay and actual supplied replay must both remain in each official
record. Never replace the observed entrance with its least address.

**Limits.** One fixed run, exactly six official evaluations and six independent
replays, at most 300 cut/pair identity checks, one seven-step 5x+1 control,
30-second hard timeout per run/check, 1 MB total output. Standard-library
Python 3.12 only. No seed/word/parameter scan, new package, paid call, notebook
edit, collector or scoring fork. An assertion failure preserves inputs and
stops the relevant interpretation. Do not expand the fixtures on a null result.

**Evidence and paths.** This directory alone supplies requests-01.jsonl and
witnesses-01.jsonl. Diagnostics are in exact-checks.json and the independent
replay receipt. No other LR03 witness shard is selected for this experiment.
Use unchanged LR02 evaluate.py (Git blob
56e62dadf9e3809afb478493cf2896d322008c88; SHA-256
944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae),
collatz/cycles.py (8295b66ac1773c2700456e985a1833ed8fe13f25;
eee56de0f116a31dab1457b43d40c0d0fde038be6de13ec33212e9674ac7e4dd),
collatz/word_alignment.py (ff5af6a797d56c6e8182ecc01c69b54d6bae902f;
e8e7e17be9ed6597c16218e1ef2898db6bbb2d9d39ba660dc17e8b1a4b850412).
Pin bytes before execution. The owned diagnostics only consume exact records;
they add no admissibility rule and leave evaluator/dependencies unchanged.

**Command from repository root.**

```bash
python3 -u docs/research/integer-admissibility/coordination/rounds/lr03/2026-12-02-lr03-RUTILE3-02-files/check_fixed.py
```

**Useful outcomes.** A formula/valuation/gcd failure repairs the proof before
use. Expected nonzero examples retain the full denominator and do not establish
an exclusion. A new prime in the middle determinant falsifies automatic
boundary-support containment. Private-prime minors establish the rank of these
actual tuple groups, while their failed retained bands preserve the limitation.
The proper-power example retains its cubic entry and repeated rational cuts;
it is not an aligned critical parent. The 5x+1 control records exact closure
and nonvanishing together, with its different map explicit.

## Outcome

Pending; no numerical execution at preregistration.

## Fixed execution and corrective saved-data replay

All six declared requests were evaluated once through the pinned unchanged
evaluator and saved before derived diagnostics. The first diagnostic pass
stopped at an overly strong assertion: for seed 65, the second odd source
49 has 7-adic valuation two. Its private-prime matrix is diag(1,2), with
determinant two, rather than the identity. The CRT proof requires only
positive diagonal entries and zero off-diagonal entries; exact rank two is
unchanged. Preserve the original script as check_fixed-initial.py and the
incident in failed-run-receipt.json.

The repaired check_fixed.py consumes the preserved six records with
--from-saved. It makes zero further official evaluations and changes no raw
witness. The repair explicitly records the actual nonzero minor determinant.
The original failed pass completed 272 check groups before its assertion;
the corrective pass completed all 277. Thus there are 277 distinct groups
and 549 completed executions including corrective repetitions, plus the
additional failed assertion. This corrective saved-data replay exceeds the
original 300-group single-pass plan if executions are counted cumulatively.
Each individual pass stayed below 300 groups and 30 seconds. No input domain
or search was enlarged, and no earlier preregistration is rewritten.

The completed diagnostic pass took about 0.0189 seconds and wrote 26,682 bytes
across requests, official witnesses and exact-checks.json. The four selected
commutators are 817, -237, 35 and 35 as predicted. The rank-two and rank-three
valuation minors have determinants two and one, respectively. Independent
replay and evidence audit subsequently passed, as recorded below.

Reproduce from preserved official data without another evaluation:

```bash
python3 -u OWN_FILES/check_fixed.py --from-saved
```

That command requires exact-checks.json not to exist. For a fresh full
reproduction, use --output-dir with a new empty directory; it retains the
same six hardcoded inputs. Do not overwrite the delivered evidence.

## Independent completion and source checks

The noncoauthor evidence_and_delta_audit made exactly six independent calls
to the pinned unchanged evaluator and matched all six complete saved records.
It also checked 23 selected existing-fixture diagnostic groups; these are
reported separately from the primary 277 distinct groups. It performed no
candidate search, no new-input evaluation and no full diagnostic rerun.
Elapsed independent run time: 0.0277 seconds.

The initial failed code is preserved, SHA-256
a740d027b90b6abaf551aaef1a69b9435d0796a0d34760133134eff4e0d251a0.
The corrected checker is SHA-256
da1288388c6db13746fe5d0dcc505f72339558bf4defa003ab07fff125d963cf.
The immutable independent-replay-receipt.json has SHA-256
064e3d548f897373834b769612e335027f4bbae2181fbef9ce9a7533424b8d20.
Its run-document hash refers to the earlier version it actually read; this
completion entry is a later append. A later static check also matched the
preserved initial code to its reported hash, without rerunning it or changing
the receipt. Only the saved-data option, valid private-prime assertion,
actual determinant and receipt flag differ in the corrected checker.

All declared computations are closed. No background process remains.
The owned manifest records final delivered file sizes and SHA-256 values;
the official collection consists only of this directory's witnesses-01.jsonl
and its six enumerated requests, never the diagnostic or separate-map files.

