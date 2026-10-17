# ROWAN04/10 — bounded actual integer Q27 component-permutation prerecord

Date: 2026-10-17 America/Los_Angeles, owner ROWAN04, under CPR1/24's five-minute total execution allowance.
**Before research execution**; source and declared population published first.

Finite source: the single known Q27 post-swap dual-scalar 27-block integer vector from MINK14/02; no new roots. Reconstruct each actual odd successor from x,e and the seven missing indexed joins. There are 7 maximal true-join *contiguous* components. Keep root-containing component first and enumerate all 6!=720 permutations of the remaining labelled complete components. No stochastic seed or repeated-block source-value swap; no changes to any block's underlying source/exponent/terminal, only original *indexed component order*. Fixed row (u,n)=(27,43), D>0, gcd(u,n)=1.

For each candidate compute new exact row mechanical phase heights, strict original maximum-walk source caps using the changed exponent word, and all indexed actual source/terminal joins. Count pre-cap and post-cap configurations, baseline cap agreement, true-edge identities preserved/lost/gained relative to the fixed 20 joined old edges. Require unchanged numeric root x0=7, canonical heights >=0, strict caps, all full odd valuations; report only source-order changes with no previously true block-to-block edge lost and at least one newly true join as a **lawful repair in this edited-word finite model**. Do not conflate with a lawful repair under fixed original word, full physical orbit, hard basin or original ARR family.

Method: Python >=3.12 stdlib permutations and exact Python integers. ≤720 configurations, ≤19440 actual odd transition checks, ≤1000000 candidate checks, states <=512 bits, exponent sum43 <=4096, memory≤128 MiB actual resident (VM reservation limit may be 1GiB due Python startup), output≤1MiB, <30 seconds supervised wall; one process. Stream count/status every100 permutations, flush compact JSON summary and accepted examples (≤30). No external/paid jobs, installations, Lean, or new Codex empirical series. Keep source and exact record in the matching files/ directory.

Favored: 2+ distinct noncyclic orderings with increased attained joins and preserved canonical legality/caps; examine whether future join improvement sacrifices root-phase consistency. Adverse: all improvements fail legality/caps, with earliest exact failing gate and witness; this is only this finite label-permutation class, not an impossibility of nontrivial integer repair. Invalid: source list or inferred joined components differs from published Q27/OTTER expected; stop and preserve mismatch. Tests and counters reported separately in successor before any review conclusion.

Proposed command after source publication: python3 q27_component_orders.py --output-dir /mnt/data/rowan04-components --max-permutations 720

## First complete execution receipt — 2026-10-17

Git code blob `a7a809576e6dce055676ac1bb5fd43dbe3b2022e`, byte-identical local Python3.13.5 source, syntax compile PASS. Executed `ulimit -v 1048576; timeout -s TERM -k 2s 30s python3 -u q27_component_orders.py --output-dir /mnt/data/rowan04-components --max-permutations 720` with exit **0**, elapsed **0.66 seconds**, maximum resident memory **96268 KiB**; summary and heartbeats/checkpoints preserved. All **720/720** anchored rooted component permutations checked; **20** old true labelled directed joins preserved by construction. **216** permutations add >=1 new true join without losing old ones *before* height/cap admission; **24** rejected first by negative canonical height, **692** first by strict canonical source cap, **4** fully height/cap legal, **0** both legal and join-improving. Maximum true joined edges among the four admitted permutations remains **20/27**. The old original ordering is one of the four legal. `summary.json` and stdout are local-only; exact finite definition/code is Git tracked. No FR04 full hard basin, original ARR selected weight, S129 root or period is certified.

Additional bounded **fixed correctness audit** preregistered now: repeat only the same 720-permutation finite class, extracting all four accepted label permutations and first failing-certificate data for every raw join-improving order; no expanded source domain, no second empirical question and <30s/<128MiB RSS. Cross-check the summary's count/first-failure partition against the existing source; preserve exact labels to distinguish true new exponent words from cyclic rerooting or same-word swaps. Append its outcome here before any claim of a distinct restricted-word family.

## Fixed-order follow-up audit — 2026-10-17

Within the preregistered identical finite source domain, re-imported the byte-verified checker and replayed 720 orders to extract the **four** fully admitted source-label orders, independent of the original result's selected best example. Exit 0, first-failure partition reproduced exactly (24 negative-height; 692 strict source-cap; 4 legal). All 216 join-improving orders fail the **strict source cap first** (none first fail at a negative height), including orders realizing direct labelled joins (1,26) and (25,2), each potential directed join present in 120 of the 216 gainers. One representative impossible order has first violation at phase3 with assigned source 263 and maximum permitted integer source 183 (height1).

Four admitted complete component orders, encoded by their component start labels (root fixed at component 0): 
- `[0,2,7,16,19,23,26]` (original),
- `[0,2,7,16,19,26,23]`,
- `[0,2,7,16,26,19,23]`,
- `[0,2,7,26,16,19,23]`.

Every admitted order still has exactly **20** true labelled indexed connections, retaining the original 20, with **no new true joins**. These are *not* all equal exponent words; some are distinct, legal under the declared max-walk caps, yet offer no additional seam repair. The four-order fact is scoped to seven intact path components, fixed numeric root7, preserved sources and the Q27 row. It does not exclude splitting components, changing their underlying source/word, expanding a physical cap, or a hard-row attained join. The local `fixed_audit.log` is retained; a compact tracked evidence summary follows.
