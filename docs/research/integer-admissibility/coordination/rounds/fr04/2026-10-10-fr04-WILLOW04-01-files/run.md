# WILLOW04/01 — bounded exact audit prerecord

- Owner: WILLOW04; token WILLOW04-29a63f9c-b45c-4111-aaf4-a907b974ae09.
- Authority: explicit user invocation of FR04 and the local/shared connected-GPT
  bounded-computation allowance. No external jobs, packages, model calls or broad
  orbit search are part of this run.
- Source baseline: main 5b31407b2aeaa0d4e2529407b8f2e0804333a9c2; FR04 direction
  bbfb0c5a521cfffb9b9eee4991f4fc6b5d700a86; adopted FR03 results
  d8d37cefd34418db592c8c6b9101618cac0e3e46.
- This record precedes code execution. Status at prerecord: not run.
- Environment: Python 3.12.14, standard library only, exact integers and
  fractions; no floating-point acceptance predicate.

## Mathematical question and finite domain

Audit the proposed root-anchored false transfer from locally actual packets
plus scalar/extremal gap bounds to an attained integer gap. The analytic
candidate has heights L_j=min(floor(jz/u),4) for 0<=j<=35, root residue modulo
2^64 chosen so X_35=3523 mod 8192, roots in [2^71+3,2^72), and an impossible
four-edge gap of total exponent 8 and numerator 77. This is a counterfamily
to that transfer only, not original ARR membership or a full FR04 escape.

Exhaust exactly the root residue progression in that interval (at most 130
members allowed), the 10 four-letter words beginning with 1 and ending with
at least 2 of total exponent 8, and one length-35 prefix per root. Record
roots divisible by 3 separately; only unit roots enter the stated family.
Retain all 16 S129 classes in the research target, but this certificate uses
only the surviving r=2 class and does not claim other head coverage.

Acceptance predicates:

1. Every prefix edge has the exact specified positive 2-adic valuation;
   all intermediate states are odd, above 2^71, and have nonnegative heights.
2. The genuine exponent-34 head ends at k=24, first support is r=2, and
   the first packet is the actual (1,2) block at phases 33..35, preceded by 2.
3. For X=X_35, the integers Y=(81X+77)/256, V=(9Y+5)/8 and
   J=(32Y-1)/3 give the stated true local incoming/outgoing valuations.
   Their fixed-root clocks and phase/height factors agree by exact fractions.
4. The candidate gap price lies inside the exact legal numerator envelope,
   but numerator 77 is absent from all 10 words. Actual first gap exponents
   from X are (1,4); their exponent cost is incompatible with the specified
   incoming exponent 5 at phase 38.
5. Reproduce root counts and the exact numerator, residue, least unit root,
   head state, packet endpoints and full first witness trace.

A second fixed arithmetic panel may verify the proposed same-path
constant-aggregate run inequalities: Farey cross products for 31/53,24/41,
row rational gaps, rational upper mass constants 482/89/78/61, and strict
integer count thresholds. This is arithmetic verification of an analytic
bound, not a search for trajectories. It may enumerate only R<=91 and
0<=G<=100 to cross-check the minimum separations; the analytic proof, not
that finite cap on G, is responsible for the unrestricted-G conclusion.

## Command, resource ceiling and preservation

Reproduction from this directory:

~~~sh
python3 -u audit.py --out .
~~~

Execution uses the platform's managed process/session interface, with stdout
streamed and each accepted or rejected root immediately flushed to
root-audit.jsonl. A partial run remains interpretable. Hard ceilings:
30 seconds, one process, 130 roots, 40 prefix/local odd steps per root,
10 gap words, 160 rational-series terms per logarithm if an independent
uniform clock-window check is needed; no extension without an appended
prerecord. No seed or random sampling.

The code writes progress and a completion/failure event to audit-events.jsonl,
the root rows to root-audit.jsonl, one full integer witness to
witness.json, and a compact exact summary to audit-summary.json.
Only this owned artifact directory is modified. Code and compact evidence
are retained for review. A failed assertion is a falsifier, not a reason to
discard its evidence or silently change the domain.

## Outcome routing

- Favored: retain the analytic false-transfer certificate and use its first
  impossible seam to justify an attained-word filter. Do not infer mass,
  late incoming54, cyclic closure, or all-head coverage.
- Adverse: preserve the first exact counterexample, restrict/correct the
  affected candidate, and continue with the actual remaining attachment.
- Null/prior absorption: mark the representation or arithmetic restriction
  as absorbed and compare the variable-internal-word aggregate-run route.
- Either route: a run-count restriction matters only for a declared escape
  class with a proved aggregate-transition budget. It does not bound the
  total selected mass on arbitrary aperiodic paths.

## Execution and outcomes

Pending at prerecord. Append factual counters, outcomes and artifact hashes
after execution; do not rewrite this prerecord.

### Pre-execution amendment 1 — condition the envelope on the known incoming edge

No research code has run. Analytic challenge found that numerator 77 passes
the reset-marker envelope but fails its refinement using the supplied incoming
exponent 5. Preserve that distinction; do not present 77 as defeating a
fully conditioned envelope.

The one root progression to be exhaustively audited is now the stronger
candidate X_35=3623 mod 8192, Y=(81X+169)/256, J=(4Y-1)/3 and the same
V=(9Y+5)/8. Incoming exponent at phase 38 is exactly 2. Check numerator 169
against both the 10-word reset-marker envelope and its 4-word subset with
last exponent exactly 2. Both envelopes should contain 169 strictly, while
no word attains it. Numerator 77 remains an analytic/10-word control, without
enumerating its separate root progression.

The root count ceiling remains 130 and the time ceiling remains 30 seconds.
The per-root edge-check ceiling is increased from 40 to 41 to check the
first three actual gap exponents (1,1,2) as well as the 35-edge prefix and
three true local edges. This is a bounded fixed-certificate amendment, not
a broad orbit search. Failure witnesses and all original routing remain.

### Execution 1 — complete exact audit

Executed after the prerecord and amendment using Python 3.12.14:

~~~sh
timeout 30s python3 -u audit.py --out .
~~~

The platform-managed command completed normally (exit 0) in 0.25 seconds.
Progress was streamed and flushed every 16 roots, with per-root JSONL
checkpoints. No external process remained running. No failure or domain
extension occurred.

- Exhaustive family: 128 roots in the single prescribed progression, of
  which 86 are prime to three. All 128 finite local certificates passed.
- Exact checks: 5,248 declared edges, 10 formal reset-marker gap words,
  their 4-word incoming-exponent-2 subset, and 9,191 bounded arithmetic
  pairs (R,G) with 1<=R<=91 and 0<=G<=100.
- Both numerical row inequalities and the uniform root-clock lower were
  checked with 160-term rational logarithm intervals per logarithm.
- Numerator 169 is strictly inside both tested envelopes but absent from
  both formal word numerator sets. Fixing the actual second gap letter
  collapses the conditioned formal set to numerator 121.
- Root residue: 1063172200232974847 modulo 2^64.
- Least unit root: 2362246413635055581695.
- Prefix numerator C_H: 68285958749370779; total exponent 51.
- All tested local clocks are strictly below 12, not in the FR03-R6
  P>30 retained domain. No mass, selection, tail or cycle was checked.

Durable owned evidence:

| Artifact | SHA-256 |
|---|---|
| [audit.py](audit.py) | b586991e5e8ae5593685f29e3451564ad759980f071bac6d336985e2899f269d |
| [audit-summary.json](audit-summary.json) | 1bd9b795731bb8f2a82124f58622a50c6e25ff0f519e5a037f7233e11decfdb1 |
| [root-audit.jsonl](root-audit.jsonl) | 223daeb852e065210014ea03162d9ae61be44fb859646b878c62a27bdea55a67 |
| [witness.json](witness.json) | 537d07d5488dd23be9157b1f2e8edf3c9e56b996cf77bf9ed59ef2d828310ddc |
| [audit-events.jsonl](audit-events.jsonl) | 107100f916f5dca858d51aed0c5761cb14edfa27d34dc4d9b5dba9954b4e2e26 |

Disposition: supporting exact finite evidence for the analytic A169
false-transfer certificate and aggregate-run arithmetic. This does not promote
a theoretical result or establish a globally licensed head/root. Independent
semantic review and later Codex reproduction/adoption are separate states.
