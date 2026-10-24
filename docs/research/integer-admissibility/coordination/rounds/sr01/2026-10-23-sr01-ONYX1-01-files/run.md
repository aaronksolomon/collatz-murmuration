# ONYX1/01 bounded run record

Author: ONYX1. Preregistered: 2026-10-23 America/Los_Angeles, before execution.
Status: PREREGISTERED.
Authority: explicit ONYX1 invocation under SR01 active local/shared contracts.
Source cutoff: 58c1222e3847635878ba8caa9481ff82333d0c96.
Direction blob: a7704e0af9b3ec60204eafd8dfa064523b47983d.
AOP-R2 blob: 3376cf34eddca6cef70a22285b5576c2111df4b4.

## Question and fixed domain

Determine whether exact integer prefixes exclude every candidate minimum of a
positive shortcut cycle with least period 65 and exactly 41 odd source states,
and compare what the rejection mechanisms reveal. The complete start set is
m = 12k+7 or 12k+11 for k=0,...,95. No other starts, periods, signed orbits,
symbolic word enumeration, basin extension or external services are included.

For each of 192 starts preserve exactly 66 integer states and 65 branch bits.
Run exactly 65 shortcut transitions per start, even if an earlier obstruction
fires: 12,480 transitions total. No height cap; integers are exact.
Accept only x_65=m, odd_count=41 and no return at steps 1,...,64.
The least-period condition also follows from gcd(65,41)=1.

## Preregistered comparisons

For each start retain each earliest witness separately, with no priority labels:
- descent below m;
- premature source-state repetition/return;
- odd-count budget failure c_j>41 or c_j+65-j<41;
- partial odd-product greater than Lambda, or equality before all 41 odd states;
- an upper bound on completion product using visited odd states and the smallest
  unused odd integers at least m not divisible by 3;
- the interval of possible affine return numerators for every remaining branch
  word of length r=65-j with v=41-c_j odds. If 0<=v<=r, closure requires
  3^v-2^v <= 2^r*m-3^v*x_j <= 2^(r-v)*(3^v-2^v).
Record all first-witness times independently. Product-completion comparisons
are interpreted only while the prefix remains compatible with minimum rooting,
distinct source states and the odd budget; a prior structural violation is not
relabelled as independent later product evidence.

At j=0 verify the AOP ceiling exactly and evaluate the completion envelope.
All formulas need analytic justification in the owned work and noncoauthor
review. These are necessary tests, not assumptions about eventual convergence.
The actual trajectories are the controls; overlapping rejections and nonfiring
tests remain visible. The fixed starts 7, 27 (excluded from this carrier), or
other values are not extra controls; no outside trajectory is run.

## Outcomes and successors

- CERTIFICATE: no accepted start. Preserve full coverage/checker; compare shortest
  witnesses and inspect surviving freedom before each rejection analytically.
- MECHANISM: a prefix inequality strengthens other early tests. Prove its domain,
  compare with AOP-R2 or exact affine identities, and identify its dependence on
  the fixed row or minimum-root assumption.
- FREEDOM/NULL: all new inequalities are absorbed or nonfiring. Preserve overlaps
  and explicit prefixes and state precisely the missing suffix/occupancy input.
- ACTUAL RETURN: preserve complete trace; obtain independent verification before
  interpreting. No larger search is licensed.
- INVALID: mismatch of coverage, arithmetic or witness validation. Preserve
  partials and repair only the affected implementation/claim before proceeding.

## Execution and preservation

Command, from this directory:
`python -u prefix_certificate.py`

Platform: Python 3.12.14, standard library, one CPU.
Ceilings: 60 seconds, 1 GiB memory, 4 MiB evidence, fixed domain above.
Use the platform execution session with a short initial yield; output streams
progress and every JSONL row is flushed immediately. No installation required.
Files: `prefix_certificate.py`, `traces.jsonl`, `summary.json`, `progress.log`.
Preserve partial JSONL and logs on failure. Output creation is exclusive.
Saved-evidence checking and analytic aggregation of these same traces are allowed;
any newly generated research family must first receive a new bounded entry here.
Independent reviewer may validate saved data without launching another search.
No Lean/Lake or external-model execution.

This file is the single preregistration/manifest; append outcome and provenance.

## Outcome A — completed fixed trajectories and independent validation

Executed 2026-10-23 America/Los_Angeles with Python 3.12.14.
The platform process completed in the first short-yield execution; no persistent
session remained. Progress was streamed and every row flushed to disk.
Exactly 192 starts and 12,480 transitions completed; no accepted start and no
65-step return. Maximum observed state: 125252 (an observation, not a cutoff).
Producer-reported elapsed time: 0.12501320299998042 seconds.

190 starts descend by step 65; only 703 and 1055 do not.
The suffix interval rejects all 192 by step 53. The union rejects all by step 39.
The independent noncoauthor checker verified all transitions, acceptance and
1,344 first-witness/nonfiring records; details are in verification.json.
Its stored run.md hash identifies the preregistration before this append.

Evidence SHA-256:
- prefix_certificate.py: c78899230c4ee6ea00f070c5f49da3c0d855f8eac409306c6bb735401fa9a289
- traces.jsonl: 1b49edac9e47d060be872e53e4ebaa696a97c238f401d011b1892a17e63df578
- summary.json: bd2232eba70ae19e28ca836a68f25cdb7c32980247d9258ad14391a64ac3cddb
- verify_certificate.py: b2fc7dffad9b8b6565f09bbd4c5f3b846d00f26e5852ece25a1b4d830b6b81e9
- verification.json: 9eee40ef3a2eb5a7e90f65972ee3cea6b9872a8c46d0235d291687b14d4c1c38

The first proof/comparison text is ONYX1/01 Entry1, published in commit
f61ee17cb811d8fff2e547311a407050d0e64ae3, blob
756750a4a08c871ccdf32ad7848913827b53d609.
All evidence/checker files are tracked in the same owned directory.
A clean checkout verifies with python -u verify_certificate.py; it does not
overwrite the checked receipt or import the producer.

## Phase B — saved-prefix mechanism comparison

Preregistered after Outcome A and before full-carrier postprocessing.
Analytic collaborator has already evaluated a simpler minimum-only cap on the
two known no-descent starts: first failures at 31 and 11 for 703 and 1055. Those
two exploratory evaluations used saved data only and are not prospective tests.
The remaining all-carrier comparison below has not yet been executed.

Question: which early gain comes specifically from distinct 3-unit occupancy,
beyond the minimum-only upper bound
P_pre(j)*(1+1/(3m))^(41-c_j)?
On the same saved 192 traces, evaluate that bound with the same structural guards.
Compute earliest failures, compare existing distinct-completion witnesses and
combinations with descent/suffix; retain nonfiring results. Verify the analytic
five-step residue partition against saved states and bits, without generating
any new trajectory. Preserve exact integer sides for first new failures.

Command: python -u analyze_mechanisms.py
Output: mechanisms.json and mechanisms.log.
Ceilings: 60 seconds, 1 GiB, 1 MiB output, one CPU, Python standard library.
Inputs are only traces.jsonl and the known fixed row. No new starts or steps.
If the simpler cap closes 703/1055, preserve its weaker premises and quantify
distinctness's improvement. If distinctness adds no new first rejection, record
absorption rather than an independent mechanism. Any mismatch with saved data
is a validation failure requiring correction before interpreting results.

Further analytic consequences may be derived without new computation; separate
scope, formula equivalence and interval membership from suffix attainment.

## Outcome B — minimum-only cap and five-step classification

Completed saved-data postprocessing only; zero new trajectory transitions.
Minimum-only cap: 11 guarded failures. Distinct cap: 16, all strictly earlier
than the simple cap or alone before another guard fails.
Descent+minimum-cap+suffix covers all 192 by 39; its sum of first times is 1489,
versus 1419 for descent+distinct-cap+suffix. The five-step residue partition is
48+24+24 descents and 96 survivors. review_entry2.json independently verifies all
reported values and all four survivor words. The producer checks those survivor
endpoint formulas and minimum survival; their explicit word check is in the
independent review, not its word=None branch.

## Phase C — same-data cylinder compression and canonical suffix envelope

Preregistered before executing either new comparison.
New source: TOPAZ1/01 Entries 1–2, blob
f24abdb42fca7d802a8db19aff9706c5b8713e52. Its T1 proof uses the elementary
lower neighbor 19/12 and determinant 12*65−19*41=1 to identify the actual minimum
with the canonical maximum-walk root, without integrality or basin assumptions.
T2 bounds the minimum by grouped and mechanical rational roots, giving
87<=m<=867 and 130 integer candidates. Independent local review of T1/T2 is
pending at preregistration; downstream interpretation remains conditional until
that proof is accepted. The original 192-start certificate is unaffected.

Two fixed saved-data questions:
1. Group each of the 190 first-descending prefixes by exact word, parity-cylinder
   residue and affine numerator. Preserve the strict descent threshold and all
   covered carrier minima; measure how many rules cover multiple starts and
   how many have only singleton coverage inside the fixed carrier.
2. On all 192 saved traces, compare the ordinary suffix interval with the
   canonical restriction on future odd positions b_t=floor(65*t/41).
   At boundary j with a prior odd sources, require each observed odd position
   t to be at most b_t and, if a<41, j<=b_a. The upper suffix numerator is then
   sum_{t=a}^{40} 3^(40−t)*2^(b_t−j), while the lower bound stays
   3^(41−a)−2^(41−a). Preserve each first geometry/envelope failure, nonfiring
   cases and strict comparisons. Evaluate the fixed 41-term mechanical sum
   exactly as a source arithmetic check. No new trajectory or family is generated.

Command: python -u analyze_cylinders.py
Inputs: traces.jsonl and exact fixed 65/41 parameters.
Outputs: cylinders.json and cylinders.log.
Ceilings: 60 seconds, 1 GiB, 2 MiB, one CPU, standard library.
Outcomes: a small reusable rule cover earns its proved domain; singleton-heavy
coverage records compression limits without a proof-complexity claim. A tighter
canonical envelope may advance, coincide with, or fail to improve the previous
tests; retain all first-witness data and separate numerical improvement from
new algebra. If the peer theorem or inclusion fails review, mark only the
canonical comparison unusable and preserve the independent descent rules.
No symbolic-word enumeration, larger row, longer trajectory, installation,
external model or Lean execution.


## Outcome C and final evidence disposition

Phase C completed on saved data only. Mechanical numerator matched the peer
source exactly; the derived integer carrier has 130 members. All original 192
minima are rejected by the canonical-geometry/canonical-envelope union by 28;
the last first rejection is 223. There are 68 descent rules covering 190 starts,
with 13 multi-start rules covering 135 and 55 singleton-covered rules.
The full result and all exact witnesses are in cylinders.json.

Independent verify_cylinders.py passed in default 28-step mode using only 29 states
and 28 bits per input (5,376 verified transitions), and in full-evidence mode.
review_cylinders.json records the exact hashes, full witness/rule check and
scope. review_entry3.json accepts the written theorem at work blob
b62ea184e851bda89049a07c6a93de527a0ebc34, with explicit proper-prefix and
remaining-count qualifications supplied in the work's Entry 4.

No new trajectory transitions were generated in Phases B or C.
All run outputs completed within their fixed domain/ceilings; no interrupted or
undelivered partial data remains. Original evidence and all receipts are preserved.

Current critical SHA-256 values:
- analyze_cylinders.py: 2448825c4fec17a1ba9072064d6e183064575ccf611bc114ee7a224c02195bed
- cylinders.json: b26287d11442c7badb2c851509b01c804ba9c606872369d9803c3e35eb521d92
- verify_cylinders.py: 133727b7c3b70ac45c6326e3e9117a2c1220ba779130af14b965dac05389974a
- review_cylinders.json: c7a9166d9ef2c49bfa78321e5d3bae7566a92e35032699f6d24c536ab030a9e6
- review_entry3.json: 1e9094abc591f70af9ed7da37bc09de96b59a00d3be4278d084f14d086aa49e4

The review receipts pin earlier run/work versions by design; appending this
outcome does not rewrite those reviewed objects. All continued work after the
recorded return must use a successor owned work/file pair.

## Final source verification

During delivery checks the lead's incoming-comparison branch was observed
completed/nonfiring at blob e6eb6d1d1932ec0b979e5d75edbb15a9d3517e13.
The final work Entry 5 updates the continuation instead of reopening that scan.

Independent fixed-expression source verification also checked the impossible
55-step/38-odd prefix attachment from 91 to the lead's native tail entrance 3440.
It used the analytic numerator floor, generated no trajectory or word family,
and saved review_attachment.json:
e65b8d3f7b795e1789c46757754f70cea7e17ccd93548f42ff6e919a08c11e3d.
The original resource totals and complete evidence are unchanged.


