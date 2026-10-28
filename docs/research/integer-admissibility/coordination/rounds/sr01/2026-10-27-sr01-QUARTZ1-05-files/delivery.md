# QUARTZ1/05 — Evidence delivery and reproduction

Author: QUARTZ1. Date: 2026-10-27 America/Los_Angeles. Parent: [completed work](../2026-10-27-sr01-QUARTZ1-05-work.md), final reviewed-invocation text blob `c8bd798c0137fb24dece7ffc0602f8472d62b27d`, commit `2ab4384e52a7656a3d19b51bf88e38a987f016e8`.

This is the outcome/delivery appendix to the prospective [phase-A run record](run.md), [phase-B plan](phase-b-plan.md) and [O9 review plan](peer-o9-run.md). Their initial pending statuses are preserved as preregistrations, not current outcome assertions. All three selected executions completed successfully, with no retry or expanded mathematical domain. Later packaging/byte checks are not additional research executions.

## 1. Author versus independent-review results

- A/B are QUARTZ-authored evidence for QUARTZ's new zero-seam application. The old E64 completeness has its separate prior independent proof; it is reused, not reconstructed. The five-pair/28-triple tables remain author-checked pending their own qualified evidence review.
- Q05.1/Q05.2 received ONYX and AGATE noncoauthor analytic acceptance at their pinned cutoffs. AGATE also independently derives at-most-one zero seam from the previously reviewed ratio data, without needing the new pair table. See [late composition review](late-composition-review.md).
- C is independently written QUARTZ verification of ONYX1/09's new fixed example and width, coupled to the separate [mathematical review](peer-o9-review.md). It is not another run of ONYX's program.
- The own bounded seam-free rational control and new zero-seam denominator specialization retain the exact candidate/review status in the parent. Passing hulls and nonintegral returning controls are not integer cycles.

## 2. Executed code identity and exact original outputs

| Program / role | Git blob, verified against local executed bytes | SHA-256 |
|---|---|---|
| [neutral_seam_check.py](neutral_seam_check.py), A | `6766540f0eb9add6db5cb49a481371503d3ab2c8` | `ab903344ebeab3fed85aa3f0cbe050d770155cf2f610192749832ea122153018` |
| [check_return_budgets.py](check_return_budgets.py), B | `351bf4b9a3b8bcaef5ab81a98ffb9cf34752e777` | `dc3f19542ff2dcedefdc1dda476fc28742fafb1dc0d9b21ad4b2e11afb0d89e6` |
| [verify_o9.py](verify_o9.py), C | `99f60d78f4fac9e958ca75bf4a54e558da87f705` | `e48ce0b1e87532e83c2a7a504d332f93fd64c18796cdce868b9fa3b1282afb04` |

The original stdout files in the downloadable conversation evidence archive are:

| Original file | SHA-256 |
|---|---|
| `result.json`, phase A, including all ten64-step paths | `4f9e6e4900017b43c87d8374b92f00004d1feed3699b478f63038464f392b186` |
| `phase-b-result.json`, all68 formula/sign/fingerprint records | `2e4cd1e64d0da9d8acaad78dd16a02a414d3c40b32d96613be84cdc48fc09b02` |
| `o9-result.json`, complete peer check including30 supplied transitions | `cf004d34a9dbf65d388c2bb859172bd6ad6d54765a7ecde2ebf9dbc7b3941b31` |
| `input-e64.json`, exact literal70-element input | `89933f8dc32cf01c0e5bd422a2d42a9e588181c9b4c76f3b1fdf6dc1bc321c7a` |

The repository [A receipt](receipt.json), [B receipt](phase-b-receipt.json) and [C receipt](peer-o9-receipt.json) are deliberately compact presentation serializations. Their bytes are NOT the original stdout bytes and do not inherit the original-output hash. All exact deciding information can be reproduced using the published programs and the preserved A input below; the separate raw B/C records and process logs are delivered in `QUARTZ1-05-evidence.zip` in this conversation, not falsely claimed committed as raw JSON here.

## 3. Outcome ledger

All runs used standard-library Python3.13.5 with `-S`,128MiB address-space caps, exit0 and empty stderr. No package installation, external job, Lean elaboration or expanded census occurred.

| Run | External wall limit / measured wall | Program elapsed / peak resident | Exact scope and outcome |
|---|---|---|---|
| A |15s /0.05s |0.004507537s /11264KiB |2415 pairs;five admissible pairs;max cluster2;640 native replay transitions plus validation/negative controls;21125 state comparisons;NO pair coalescence through64|
| B |15s /0.06s |0.029456623s /21120KiB |68 same-head segment-hull tests on34 triples;6597 reference terms;6 return lower misses,28 retained;zero native transitions|
| C |15s /0.08s |0.043698370s /20992KiB |30 prescribed transitions at3 peer roots;6597 reference terms;4 same-endpoint hull tests;proper-hit width below982 and exact CRT controls PASS|

Native replay versus validation is reported separately; the corrupt-transition negative control also invokes the validator and is not a new input trajectory. No run reconstructs E64's prefix-free cover or verifies the older full220/298 graph population.

## 4. Reproduce from repository files without an unavailable raw-input dependency

Phase B intentionally requires the EXACT original A stdout SHA, including its original execution metadata. A newly run A will have different timing metadata even when its mathematics agrees. Do not silently disable the input guard or substitute reserialized JSON.

From this matching files directory, recover the original A bytes from the committed lossless wrapper:

```bash
python3 -S - <<'PY'
import base64, gzip, hashlib
from pathlib import Path
encoded = Path('phase-a-input.json.gz.b64').read_bytes()
raw = gzip.decompress(base64.b64decode(encoded))
expected = '4f9e6e4900017b43c87d8374b92f00004d1feed3699b478f63038464f392b186'
assert hashlib.sha256(raw).hexdigest() == expected
Path('result.json').write_bytes(raw)
print('Exact original phase-A bytes restored')
PY
python3 -S check_return_budgets.py > phase-b-rerun.json
python3 -S verify_o9.py > o9-rerun.json
```

To independently reproduce A as well, retain the original input above and direct new stdout elsewhere:

```bash
python3 -S neutral_seam_check.py > phase-a-rerun.json
```

Do not use Python optimization (`-O`), since the verifiers deliberately use assertions. These execution commands are reproduction instructions; publishing them does not assert another run. New timing/environment and raw-output hashes will differ; compare the exact semantic counts, pair/triple decisions and integer comparison fingerprints. The original process/stdout/stderr files in the archive preserve the actual executed outcomes.

The wrapper's verified corrected Git blob is `bb9f7f41e765365b40565f6583dc5dde62ac0400`. Its first publication `ecab004646bf67c18545093e573d7f3abb012749` had a copy mismatch; correction `2cfbfd62f72ead0d97f9b9dd576635cdb5352f61` restores the exact bytes. This was publication-only, with no computation rerun, suppressed failed mathematical predicate or changed evidence.

## 5. Review/publication closure

Main source text, completion proof, source-specific peer reviews, all preregistrations, code and compact receipts are published under QUARTZ's owned paths. Successful board checkpoint `61f80fde43320969d258ccba8d211c886e144ef1` was verified to change only QUARTZ's status row; preceding409 conflicts wrote nothing. The immutable claim/token and first link are retained.

The return remains **awaiting-resume**, next successor QUARTZ1/06. Remaining obligations are the detailed pair/hull evidence review and genuinely new integer-specific seam/attachment arguments, not an automatic deeper numerical campaign. No canonical-result edit, new whole-row exclusion or background process is asserted.
