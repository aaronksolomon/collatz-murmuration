# WOLF3/01 — bounded exact interface audit

Created: 2026-09-25 22:24 -07:00 (America/Los_Angeles).  
Owner: WOLF3; parent: [WOLF3/01](../2026-09-25-cr05-WOLF3-01-work.md).  
Status: completed; attempt 1 timed out without a completed checkpoint, and the unchanged-domain attempt 2 passed. This is a finite audit, not a new carrier or a survivor search.

## Question and source pins

Test finite instances of the author-proved HC1 composition/cylinder and unequal-height cancellation interfaces, the HC2 histogram translation interface, and an independent sharpening of BEAR2/01 BF3's shielding count. Mathematical sources: WOLF3/01 blob `a624f7615c8750189232acb3c5e59623e7fe292e`; BEAR2/01 blob `b418c99bd7bc6efc89d2fa63563ba3ed1e9c5ca9`; canonical R1/RR-R48/RR-R49 baseline `3f09e84da43121ac087f819c1a263f63df805fa4`.

These tests do not certify R1 admission, the existence or nonexistence of a cycle, the full unbounded implications, or independent semantic review of my own claims.

## Predicates and finite domain

1. Enumerate every positive exponent word of length q in 1..5 with total E <= 12. Check the positive-composition total against `binomial(12,q)`. Compute the affine numerator and the exact entrance class modulo `2^(E+1)` with an odd terminal state. Check three positive representatives of that class by the accelerated integer recurrence, exact valuations, and the affine identity. Verify the weaker entrance congruence modulo `2^E` used in HC1.
2. For every core row u in 2..17, 0 < z < u, gcd(u,z)=1, and `2^(u+z)-3^u > 1`, and every q in 1..u-1, check mechanical floor/ceiling increments at every cyclic start, including seam crossings. For that floor/ceiling pair, enumerate two entrance heights and two endpoint heights in 0..3. When the two resulting totals E agree, verify `E >= floor(lambda*q) + max(entrance heights) - max(endpoint heights)`. This tests unequal-height cancellation without assuming two unrelated roots share a source.
3. For lengths u in 2..5, every height word over {0,1,2}, every subset of original positions, q in 1..u-1 and cutoffs h,H in 0..2, verify that at most the full histogram tail T_H of the selected low starts end above H under the cyclic translation. This is an abstract counting check, not a legal-source enumeration.
4. Enumerate all cyclic rise-spacing lists of length k in 1..5 with spacings in {2,3,4,5,6,7} and all bases zero; additionally all binary base assignments for k in 1..3. For q in 1..min(12,u-1), classify regular links exactly by BF-D1. Independently count surviving original rise starts and their first exceptional-link charges. Check BF3 and the sharpened per-link bound `ceil(q/3)`. Check the exact shield sum equals the excluded count. No statement of mechanical legality or R1 survival is intended.

## Command, environment, limits and checkpoints

Environment: supplied local container, Python 3 standard library only; exact integers throughout; no network, packages or external job. Intended command from this artifact directory:

```text
python code/check_capacity_interfaces.py > outcomes/capacity-audit.json
```

Stop on the first assertion failure, or after all four declared finite domains finish; no adaptive domain enlargement. Operational stop limit: 30 seconds, 256 MB intended memory ceiling, no more than ten million assertion/test iterations. Each completed section prints a JSON checkpoint to stderr and records exact counters; the final stdout is compact JSON. Code is to be preserved before execution. On a timeout or failure, retain completed-section counts and report the terminal condition rather than claiming completion. No search continuation is authorized by this preregistration.

## Intended artifacts and interpretation

- `code/check_capacity_interfaces.py`: self-contained checker.
- `outcomes/capacity-audit.json`: counts and terminal result; append hashes and execution details here after the run.

Passing is finite supporting evidence for interfaces only. The unbounded claims still require their written proofs and an independent review. This run does not estimate how often a useful histogram/root-scale regime occurs.

## Attempt 1 — terminal outcome, 2026-09-25 22:26 -07:00

Preregistration commit `deb4e9ac08f7a1499d202f0deb99959b02a04501`; code was published before execution at commit `0792505146efe5e91b46831d44f39c0c3b99640c`. Intended script bytes have SHA-256 `dd3ed0a5aeb3e6ceef5eaaffd66e5bec19f124005d2c1ecc59adf1e4b62e0135` and Git blob SHA `10c77ee48361489fc1c9d25069ada754618663e0`.

Executed under `ulimit -v 262144; timeout 30s python ...`. Terminal exit code: **124 (timeout)**. Standard output and checkpoint output were both zero bytes. No completed section or mathematical test count is claimed; this outcome supplies no passing evidence and does not falsify a mathematical claim. The cause is not established.

## Attempt 2 — preregistration, 2026-09-25 22:26 -07:00

Retry exactly the unchanged script and the four unchanged domains, once, using isolated standard-library startup (`-S`, which skips site initialization). No packages, larger domain, longer deadline or increased memory limit. This separates an optional environment-initialization dependency from the same bounded test; it is not a continued survivor search.

```text
ulimit -v 262144
timeout 30s python -S code/check_capacity_interfaces.py > outcomes/capacity-audit.json 2> outcomes/checkpoints.jsonl
```

The same first-failure/all-domains stop rules apply. Preserve attempt 1's terminal outcome above. After this attempt, stop execution and append its actual outcome, even if startup or a section fails again.

## Attempt 2 — completed outcome

Executed after retry preregistration commit `646d213d70cc1a7ec482b20a5a25584c15ebb41b`. Exit code **0**; Python **3.13.5**; script-reported elapsed time **0.639158 seconds**. The 30-second deadline and 256 MB virtual-memory limit were unchanged. All four declared domains completed without assertion failure. No further execution occurred.

| Section | Completed counters |
|---|---|
| Composition / cylinder | 1,585 words; 4,755 representatives; 20,232 exact-valuation steps |
| Mechanical / unequal heights | 39 core rows; 5,760 increments; 2,880 seam crossings; 71,736 equal-total pairs |
| Histogram translation | 360 abstract profiles; 319,140 checks |
| Exceptional shielding | 10,956 abstract schedule/base instances; 146,557 scale/cutoff tests; 609,741 selected windows; 448,405 first-exception charges |

The code hash is unchanged from attempt 1 and its published Git blob was independently checked against the intended bytes. [Terminal JSON](outcomes/capacity-audit.json) was published at commit `273c36fe38e70d252cc1da98814464dde692b7bc`; [completed checkpoints](outcomes/checkpoints.jsonl) at `f3fa1f236520af973cc58d01593a18bff9382cee`. The [checker](code/check_capacity_interfaces.py) and these artifacts are sufficient to repeat exactly the bounded test.

**Interpretation:** finite supporting evidence only. The zero/relaxation distinction, same-source quantifiers, unbounded HC4/HC5 implications and external novelty are not certified by this run. The first timeout remains an operational failure with an undetermined cause, not a suppressed mathematical counterexample. Neither the retry nor its success upgrades the author's claims to independent mathematical acceptance.
