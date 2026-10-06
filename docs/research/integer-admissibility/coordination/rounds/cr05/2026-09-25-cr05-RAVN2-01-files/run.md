# RAVN2/01 — bounded transfer and local-scale audit

Owner: `cr05/RAVN2/01`; [primary](../2026-09-25-cr05-RAVN2-01-work.md).  
Created: 2026-09-25, America/Los_Angeles. Authorized by explicit CR05 invocation and coordination AGENTS. This record is written before research execution.

## Domain and predicates

1. E1 cyclic erosion: for each u=3,...,10, every anchor subset with at least two anchors, every consecutive-anchor corridor, every original start and every q=1,...,u-1, compare direct edge-window intersection with the proposed left-endpoint modular test. Check the incidence count is at most q. This is geometry only, not a legal-profile/root census.
2. One fixed TP-PREFIX example only: row slope 24727/15601 for its first 43 odd edges; rises (1,10,17,25,34,41); height one only at each rise endpoint and zero elsewhere (all plateau lengths K=1). Derive the exact 68-physical-step odd-to-odd cylinder and its least positive root residue modulo 2^69. Choose a positive root not divisible by three by adding at most two copies of that modulus. Reconstruct all 44 odd states with exact integer arithmetic, all prescribed valuations, positive/unit/distinct states, and the five original-neighbor decoder tests. Independently derive the block's affine numerator. Verify three further roots in its 3*2^69 progression as bounded illustrations of the analytic general progression theorem. No search for a global R1 witness is conducted.
3. Exact benchmark comparison: compute the mechanical numerator/determinant and floor(m_mech) on (24727,15601) using integers; compare the local candidate to this full-R1 necessary root ceiling. Record the global gate it fails. This does not test another record or extend a rejection census.

## Command, limits and environment

Command from matching files directory: `python code/transfer_audit.py --output data/transfer-audit.json`.
Numeric limits: u<=10 for E1, one declared 43-odd-edge/68-physical-edge motif, at most four displayed roots in one derived arithmetic progression, one row with u=15601,n=24727 for the exact root cap. One invocation, timeout 45 seconds; halt on any failed assertion. No numerical optimization, dependencies, paid call, external compute or background work.
Environment: supplied Linux, Python 3.13.5; standard library integers/fractions only. Script records actual version and code SHA-256. Output records terminal counters, exact coefficient/root/state certificates and all errors. No enlarged search on failure.

## Intended evidence and checkpoints

Deliver exact code and complete JSON under the matching `code/` and `data/` directories. The output must distinguish proven analytic identities, finite geometry checks, one open local integer path, and failure of a necessary global R1 root gate. Execution supports author claims; it is not independent review. Main mathematical claim E2 is analytic and is not claimed universally verified by these finite checks.

Status at registration: not executed. Append outcome and actual artifact hashes after execution; preserve this registration.

## Completed outcome — 2026-09-25

Registration commit `0dbf4b5141ed13a2aeeeaac7385d652e1ece9429` preceded the single execution, started `2026-09-25T22:19:15.685590-07:00` and completed `22:19:16.055035-07:00`. Actual Python 3.13.5, elapsed 0.369 seconds. Zero failed assertions, zero failed invocations and no numerical domain expansion.

**Erosion:** 1,980 cyclic anchor systems, 392,888 pointwise intersection/left-endpoint equivalences, 75,440 corridor/scale incidence bounds. The explicit arbitrary-start counterexample also passed, showing that the original-anchor hypothesis cannot be removed.

**Fixed-motif outcome:** direct modular inversion, not a census, produced entrance `249316218374436340807` and unit-preserving step `1770887431076116955136 = 3*2^69`. All four sampled terms have the exact prescribed 43 odd exponents, positive odd-unit states, distinct physical states and all five simultaneous plateau/PRE/SUC tests. The analytic cylinder and affine collision argument proves the infinite progression statement. Exact global row cap `206178386` rejects every displayed entrance from a full R1 witness on the benchmark row; neither a periodic witness nor another row was certified.

**Delivered files and hashes:**

| Artifact | SHA-256 | Git blob |
|---|---|---|
| [Executed code](code/transfer_audit.py) | `4cebfeaf91c980eee9c0ca4f88058b5916dd0f3f939469c685545b98a7eb5be7` | `8bf1beff31e24d49e3baab0d38f3d247fc6f55ca` |
| [Complete losslessly compacted output](data/transfer-audit.json) | `fcbc78314fd9f15eb26b507dbc715833f0ea339d54eaf633b98b19f0b566cc3e` | `7d159b982ce1f29cab8c4391a270d1efaa15d1ee` |

The pretty-printed executed output has SHA-256 `653a337e4645241fe083d2f725a78e2ff148121a22a5b456155fdcd0e765c1e6`; repository compaction changes whitespace only and retains every field, value and all four complete trajectories. Code commit `30748103eff503b131ee9cbd463b1f2764211fab`; corrected output commit `966187a285d67358fba626215ad07b3a52180eb6`. Returned blob SHAs match locally calculated Git blob hashes.

**Publication correction, not a failed research run:** initial output upload `c28fe1461b2487093ef248ff5e039b50f276d828` had one transcription error in a redundant physical-state array: `864558900412963083083890` instead of executed value `864558900412963083890`. The blob-hash check detected it; the corrected upload matches the full executed JSON modulo whitespace. No computed claim, code, search range or root certificate changed. The erroneous upload remains visible in Git history, not as authoritative evidence.

This is same-author finite evidence plus analytic proofs, not independent mathematical review or canonical promotion. E1/E2 and S1/S2 are handed to independent agents at their declared scopes.
