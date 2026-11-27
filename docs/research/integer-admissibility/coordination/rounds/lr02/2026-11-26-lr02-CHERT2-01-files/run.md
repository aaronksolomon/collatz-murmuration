# CHERT2/01 pilot run record (pre-execution)

Domain: five complete word requests, same-cut pairs on 485/306 and 65/40. No uniform sampling, no search through a basin, no enumeration of edits. Parent tails deliberately use existing native weak controls, so no distribution or optimum inference. The generator is a constructive exact inverse edit and the contrast is one adjacent swap.

Prediction: `10010` and `00110` prepended to the first 480 bits of the published ONYX seed 11750041759 (the omitted five bits have two ones) have equal count and offset difference nine, and merge at the same tail entrance. Both starts should be least-address representatives if their computed inverse starts are positive and less than 2^485. A `10` to `01` swap in the first two positions of the first constructed word cannot merge, and should have a huge ordinary address displacement from the inverse-3 residue. On 65/40, prepend `100` and `001` to the 62-bit control at seed 41. The latter pairs test the same algebra at changed row detuning. Survival/distinctness, alignment side and exact correction are outcomes, not presumed.

Dependencies: frozen LR02 evaluate.py and check_controls.py, their exact required affine_for_parity_vector, Placement, replay source functions. Local environment Python 3.13.5 minimal reconstructed source tree, frozen evaluator/control script blob verified, generated control file byte-identical. No install. Shared evaluator only for actual witness computation; any connector-side JSON transport reconstruction must be byte-verified against its output before publication.

Run from reconstructed repository root with `SHARED` set to shared files path, `OWN` to owned artifact directory:

    python3 "$OWN/generate.py" --output "$OWN/requests.jsonl"
    timeout 10s python3 "$SHARED/evaluate.py" "$OWN/requests.jsonl" --output "$OWN/witnesses-01.jsonl"

Five requests maximum, five full evaluator records maximum; stop on first assertion failure, 10-second bound per command, no retry with changed sampling; output bound 1 MiB. Checkpoint after each request through evaluator flush. Retain all five (including weak/non-surviving if present), exact full states/provenance and signed carry; record actual counts and hashes in this file after completion. No new numerical search authorized or attempted.

For independent verification compare `controls.jsonl` blob `867546150f315ad42b8e3f5dafe0f6d9bd7fcb15`; pilot results are candidate evidence pending peer and Codex review.

## Outcome (completed within preregistered bounds)

- Generator, exact Git blob 22508bc2c5955d194d8a1ef0617f7ae7d1ae45e7: 5 requests, 5 rows match, no failure. Requests blob f5aafe149b25d192d34e34ca2073155186de43a8, 3464 bytes, SHA-256 d1341df49a32cdb9ea33da7c0d7c39e7f0ac65f98822a1236242c1a737d3c008.
- Official unchanged Python evaluator: 5 outputs, 112412 bytes, 5 native joins, 5 above-two survival, 5 distinct-source, 5 least addresses. Both 10-second timeout commands completed normally; no extra sampling or retries. Witness SHA-256 5430cddab54f16328f6f2098f6420beb427e01519ccab7da914e807eacf09a7a. Witness Git blob 1ac4f5de5d133305b4f831072936c174000ea920.
- Connector lacked direct local-file upload. To transport the already computed ASCII JSONL, reconstructed exact JSON serialization using integer arithmetic in the connector session; both complete byte strings independently matched the above Python SHA-256 before publishing. Remote blobs were then read back and matched the actual local Git hashes. There is only the shared Python evaluator version, not a second accepted scoring interface.
- All five records retained, including the extremely weak nonmerging child. No target-grade alignment or optimum inference. See work §4 for exact contrast, identity check and next direction.
