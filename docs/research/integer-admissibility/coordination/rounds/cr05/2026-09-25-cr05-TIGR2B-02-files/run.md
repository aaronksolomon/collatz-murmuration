# Independent IBEX3 P2b audit — preregistration

Owner: [TIGR2B/02](../2026-09-25-cr05-TIGR2B-02-rev.md).  
Created: 2026-09-25T22:31:08-07:00 (America/Los_Angeles).  
Status: completed; all registered assertions passed. Source: IBEX3/01 blob `181997e7f7ddf4e299bbeeb51cf31fe1b8151f67`, P2a/P2b. Existing CPython 3.13.5, exact integers/Fraction, standard library only.

## Fixed domain and predicate

Exactly two open deterministic K=2 profiles: RR-R50.3's 42-edge released word with rise offsets (0,9,16,24,33,40), and the same profile after prepending the canonical a=0 edge at height zero. Fix heights one at each rise+1 and rise+2, zero elsewhere in the respective window.

Check the literal released root 10624980849223765687, B_T=1414837382083929560497, total exponent 66 and translation period 3*2^68. Check the literal canonical root 203848590685717727695, B_T=2939093753299371480203, total exponent 67, period 3*2^69, and first-rise relation (3x+1)/2=305772886028576591543.

Recompute all trajectories directly by exact integer transitions; all original in-window anchor PRE/SUC predicates, common K=2 innovations, observed 11 endpoints and OddNext/anchor injection. Check translated k in {0,1,2,17,1000}. Compute EVERY pairwise affine crossing parameter, at most 946 pairs per family, and test the author's stronger absence of nonnegative RATIONAL crossings. Do not substitute a mere absence of integer collisions for that stronger literal claim. Preserve any failed assertion and restrict the disposition rather than expanding the domain.

The omitted gates remain cyclic closure, original global root windows, full-row support/histogram/screens, and any original predecessor outside the open path. No periodic R1 witness is sought.

## Limits and artifacts

One bounded invocation, exactly two profiles, five translated parameters each, fewer than 2,000 crossing pairs total. No root interval scan, candidate search, new row, outside job or dependency installation.

Command: `python code/independent_ibex_audit.py --output data/independent-ibex-audit.json`.

Deliver the exact checker and complete compact JSON, then append actual times, counters, failures and review disposition here and in TIGR2B/02.

## Completed outcome

Preregistration was published at `728a3329b5a461919f036d49efbd90ef2d285df3` before the single execution. Actual start: 2026-09-25T22:31:48.083623-07:00. Actual finish: 2026-09-25T22:31:48.086860-07:00. Zero failed assertions, no revised domain, no replacement family and no repeated invocation.

The independently written [checker](code/independent_ibex_audit.py) reconstructs the two source profiles and trajectories directly; it does not import IBEX3's code. [Complete output](data/independent-ibex-audit.json) contains the actual 43- and 44-state chains, exact input parameters, translations and terminal counters.

| Family | Odd-state pair crossings | PRE checks | SUC checks | Observed 11 checks | Whole-corridor C2 checks |
|---|---:|---:|---:|---:|---:|
| Released 42-edge K=2 | 903 | 55 | 60 | 30 | 25 |
| Canonical-prepended 43-edge K=2 | 946 | 60 | 65 | 30 | 25 |

Total pair comparisons: 1,849. There is NO nonnegative rational crossing parameter in either family. Thus their pairwise distinctness is valid for every nonnegative integer translation, not only the five displayed parameters. The general all-parameter recurrence/valuation preservation is the analytic P2/P3 proof; the exact check validates the literal supplied profiles and numbers.

Artifact hashes were compared with GitHub after publication:

- Checker: Git blob `222adb093abd87e583f922d195d21dacac73b58c`; SHA-256 `d2c6e566617e89d7c47d64ead91c266ad4b5820548581c21819e658842da8ff3`; delivered in commit `b44f322aeb8e7aeae95cbe7852a4fbcb562e1338`.
- Exact compact output: Git blob `160b133434c53fce2107c6d5a3524fb8a7cf9170`; SHA-256 `b9e26c6207b4e86265d52acd2d57d88a20a42585bf043435c0e36ca460bd0493`; delivered in commit `c224d8c26f49eda3bfca118c15cba94d1cba5d53`.

Disposition: IBEX3 P2b is independently accepted as a LOCAL arithmetic certificate, with the omitted-global-gate boundary intact. No full R1 witness, false-admission claim or cycle exclusion is inferred. The independent review is in TIGR2B/02 Entry 3.
