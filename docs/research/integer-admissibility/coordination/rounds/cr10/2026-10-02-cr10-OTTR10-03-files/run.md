# OTTR10/03 — DE/R0 preregistration

Created 2026-10-02 13:59 -0700 (America/Los_Angeles, host checked).
Status: before execution; exact distinct next discriminator after OTTR10/02's completed fixed kernel validation. This is NOT a split or enlargement of that validation domain. Authority is the same maintainer-resumed connected-researcher portable tier; no central or external dispatch.

Scientific specification: [OTTR10/03 DE/R0](../2026-10-02-cr10-OTTR10-03-prop.md#object). It uses the independently accepted FE finite-entry envelope and S0/S1 comparison, not the separately unreviewed arbitrary-y H8 corollary.

## Fixed input and predicate

One complete parent on (n,u,z)=(65,41,24): L_t=floor(24t/41) for 0<=t<41, L_41=0. The candidate list is y=3+4j <= min(2047,floor(rho_mech/D)), j>=0, in increasing order. No random seeds, other rows, parent enumeration or enlargement. No ordinary integer closure of the parent is assumed. The full omitted-premise list is retained in the output.

For each source, replay exactly 65 half-Collatz decisions; require 41 odd branches, 2<endpoint<source, odd endpoint, and a recovered nonzero legal child K<=L. Compare the two exact envelope horizons specified in DE/R0. Stop at the FIRST verified k_FE<k_old. Otherwise exhaust this finite list. Retain the first fully admissible downward path even when it has no rounded horizon gain. Exact same-parent removed-cell mass and the independent affine endpoint identity must hold for every retained complete certificate.

## Code, command and limits

[code/entry_comparison.py](code/entry_comparison.py), 6,706 bytes;
SHA-256 `5812bbf6721b307d62f458f5f4a772e7fd21a9044f1784ac9e4bada3e40e714d`;
Git blob hash `71c95c590a5206aabb7469d00830e3d17b21c8e1`.

```bash
python code/entry_comparison.py --output evidence/entry-comparison.json
```

Run from this files directory in the available Linux/Python 3.13.5 environment. Standard library only. One CPU process; CPU 20 seconds soft / 25 hard; address-space 256 MiB; surrounding call <=30 seconds. Hard ceilings: 512 candidate entrances, 35,000 physical symbols, 100,000 metered steps, and 262,144 output bytes. Actual n is fixed at 65 and child length at 42; no large-row reconstruction is implied. No dependencies, paid calls or network during execution.

Checkpoint atomically after EVERY candidate. Record the next unvisited entrance and accumulated counters. An exception/cap leaves the last complete checkpoint `in_progress`; it is not exhaustion. First-success completion certifies only minimality within the preceding declared list, not a globally optimal state or row.

## Output and interpretation

`evidence/entry-comparison.json` was the original runtime output path; its interrupted checkpoint is preserved below. It records the exact fixed parent, D/rho numerators, mechanical entrance cap, all visited source dispositions, separate strict h/k gains, first complete downward path, first strict-k witness if found, full retained traces, child profiles, removed cells/mass, zero-height states and exact envelope integers. Code hash and terminal counters accompany the output.

A strict gain is a concrete common-parent/ordinary-integer finite-path control. It is not an actual RR survivor, parent-zero witness, WOLF contiguous chain, HL asymptotic family, or new exclusion theorem. No-path and no-rounded-gain outcomes apply only to this declared source list. Independent review/replay remains distinct from the author run. A soundness failure suspends the affected interface; a resource cap is unknown. No automatic repeat, row replacement, central proposal or grid expansion is authorized.

## Execution receipt — interruption retained

The original code and preregistration were published before execution, respectively at commits `e06b34b55ba04e462bd1011133303112405541db` and `789078bc13643e2f5aef6350b1442b0b066e732d`.

One execution raised MemoryError during checkpoint serialization. The last complete atomic checkpoint contains exactly 96 entrances through y=383, 6,240 physical symbols and 6,336 metered steps; next unvisited/persisted frontier y=387. It has no qualifying downward legal path, but it is NOT an exhausted interval. The computed entry cap is 867, so the declared list has 217 entrances. An additional y=387 attempt was processed before the failed save; its full terminal counters and disposition were not retained. Do not report the checkpoint's counters as the complete attempted execution. The extra work is bounded by one 65-symbol candidate and at most 651 additional metered operations under this code.

The original 12,188-byte checkpoint has SHA-256 `68efc1e099fe67484e8894aa469706235ac28ea96e1652818415c8c189e21a41`. The repository copy [evidence/entry-comparison.interrupted.json](evidence/entry-comparison.interrupted.json) is the same complete JSON data in compact serialization, 7,784 bytes, SHA-256 `17eba5c70b79305e897e3c35cab36757cfdd3756612eb101e8a720d8499fba0f`. No case data are removed. Both serializations are retained in the review bundle. No code repair or repeat orbit execution has occurred.

Routine startup diagnostics, without orbit execution, showed that default Python's preloaded site runtime had VmSize about 413,480 KiB, already above the selected 256 MiB address-space cap; Python -S with the same standard-library imports had about 25,008 KiB and one thread. This explains why the cap was unsuitable for that startup mode; the cap is not raised. A local resume implementation was drafted but NOT executed or published because the stronger arithmetic precheck below makes further search scientifically unnecessary.

## DP1 — preregistered fixed postprocessing before execution

The proposed strict rounded-horizon comparison admits an ALL-ENTRANCE upper bound, using the retained row/parent values only. For every legal child K<=L, rho_K>=rho_L. Hence V=max(Dy-rho_K,0)<=Vmax=max(D*entry_cap-rho_L,0). With the FE horizon k0, the least dyadic exponent that could increase k is hcrit=floor(k0*n/u)+1. Strict horizon gain requires

```math
2u2^n+6Vmax > 3D*2^(hcrit-1).
```

If this fails, no admitted path on the whole declared parent/entrance set can improve k, regardless of the unfinished orbit enumeration. This is a stronger inherited-prior comparator, not inference of nonexistence from MemoryError.

DP1 executes exactly ONE retained-row arithmetic check, zero trajectory/candidate iterations and no new row or parent. Program [code/check_horizon_gate.py](code/check_horizon_gate.py), 1,783 bytes, SHA-256 `1476003acc859259198c68951a4176e677bbc1e22392085ed79fd009c5f41adf`, reads only the hash-checked compact interrupted checkpoint. It writes [evidence/horizon-gate.json](evidence/horizon-gate.json) with exact comparison integers and source/code hashes.

```bash
python -S code/check_horizon_gate.py
```

Python 3.13.5 standard-library-only startup; one process/thread, no network/dependencies; CPU 10 seconds soft / 15 hard; address-space still 256 MiB; surrounding call <=20 seconds; one fixed row; integers below 512 bits; output <=8 KiB. No orbit resumption or enlarged domain is authorized. Arithmetic rejection retires the strict-horizon test as prior-determined. A positive gate would mean only that a gain is not numerically ruled out, not a witness or authorization to resume the interrupted list. Outcome is appended after execution.
