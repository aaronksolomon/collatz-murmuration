# HERON13/05 — bounded exact-arithmetic connector test (prerecorded BEFORE execution)

Date: 2026-10-09 America/Los_Angeles. Agent HERON13, continuing original claim token HERON13-20261009-6c4a91e7b3f8280f.

## Question and hypotheses

Probe H5.1–H5.8 without granting endpoint equality: can **one** coprime critical-row binary legal word with many distinct factors admit **one and the same** nearby integer root x with correct initial and final valuations, strict observed minimum, all forward formal phase-height caps, positive backward integer caps, and a **nonzero** exact return defect? Do not independently select witnesses for the gates. Finite experiments test internal consistency and expose the first missing selected predicate; they cannot establish H5's asymptotic theorem or factor-rich source generator.

## Exact experiment/selection

- Candidate upper-convergent row pairs (u,n): (5,8), (41,65), (306,485), each with n/u > log2(3) and coprime n,u (checked by exact D>0 and gcd). Set z=n-u, a=1, s=ceil(1.75 ln u).
- Fix seed 20261009+u. For each row, generate at most 600 fixed-weight binary words uniformly via Python stdlib seeded pseudo-random shuffling of exactly z ones and u-z zeros. Also include the explicit legal S4 service-delay word as a deterministic calibration if possible. Re-root each cyclic word at a maximum of the centered integer prefix walk to obtain canonical H. Retain the word maximizing distinct cyclic length-s factors, breaking score ties by first encountered. Report exact distinct-factor count, u, Hmax, Cq and first failure of the full p_b(s)=u gate; no claim that bounded sampling finds a maximizer.
- For that **same** retained word compute exact integers D,rho, rho_mech and the rational root X*=rho/D and cap M=rho_mech/D. Compute one 2/3-adic CRT class for d=max(1,floor(0.4 ln u)) (prefix d prescribed exact valuations, suffix d+1 guarded reverse valuations). Choose the first integer x in the class with x>=X*+J, where J=2^(A+1)3^(d+1).
- Check x versus independently licensed interval (K,M), but the fixed finite rows are not expected to satisfy K=2^71. Check other gates unconditionally: x<M; prefix odd/exact valuations; suffix integer parity and predecessor guard; strict local minimum of observed states; distinct observed states; all formal forward phase ceilings 0<Y_t<2^(H_t+1)M for 0<=t<=u; backward local physical ceilings; exact defect identity rho-Dx=2^n(T(x)-x); nonzero defect and signed physical return error. Count and report every pass/fail and the smallest explicit failed predicate.
- Do **not** use a small normalized error as evidence of true cycles. Strict return nonclosure is an explicit desired diagnostic.

## Command / environment / limits

Command: python3 -I /mnt/data/heron13_05_check.py; the checked in matching check.py is copied byte-for-byte to that execution path before running. Python 3 stdlib only (random, fractions, math), no installations, no network, no external or paid jobs. At most 3 rows, 601 selected/seeded words per row, at most 306 phases and 1000-bit integer arithmetic, one CRT root per selected word, exact rational arithmetic. Run under ~30 seconds and 100 MB expected; abort/report if limits are exceeded. Output only bounded JSON-like summaries, not a sprawling scan. Preserve the tested code in check.py.

## Possible outcomes and interpretation

1. Full finite selected conjunction (except large-K) survives: record one exact same-profile root witness and nonzero defect, but no cycle claim, no large-row transfer.
2. Factor-rich p_b(s)=u fails in bounded selection: report the best score and missing factor gate; check numerical H5 cap identities conditionally, not call the word a hard-domain witness.
3. Cap, CRT, oddness, or minimum fails: record the exact smallest failed gate and investigate the proof or finite-size threshold; do not silently prune contrary examples.
4. The experiment is inconclusive: retain analytic H5 statement conditional on OTTER S1 and specify the open selected-family or domain threshold.

Actual outputs and counts are to be appended below **after** execution.

## Results (to append after execution)

Executed: 2026-10-09, using the byte-identical published check.py (Git blob SHA 2570473c004849bf00dc5d5bd74ab2f0103640c0), command exactly as preregistered. Runtime 0.84 seconds; peak recorded RSS 96,540 KB. Three rows; at most 600 seeded candidate shuffles per row, with early termination at a full distinct-factor hit. One root per retained best word; no long search or external work.

| (u,n,z) | s | distinct factors / u | Hmax | Cq | d / CRT modulus J | selected x | x in (0,M)? | exact arms / strict local minimum / distinct? | all formal and backward caps? | x − T(x) | K basin? |
|---|---:|---:|---:|---:|---|---:|---|---|---|---:|---|
| (5,8,3) | 3 | 5/5 | 1 | 2 | 1 / 36 | 91 | **No** | yes / yes / yes | **No**, first failed formal cap at phase 0 | 3.515625 | no |
| (41,65,24) | 7 | **41/41** | 3 | 20 | 1 / 36 | **487** | **Yes** | yes / yes / yes | **Yes** | **0.657154883…** | no |
| (306,485,179) | 11 | **296/306** | 5 | 148 | 2 / 216 | 19063 | **Yes** | yes / yes / yes | **Yes** | 0.259047952… | no |

Additional exact arithmetic readout:
- (5,8,3): rational periodic root X*=21.769230769..., mechanical cap M=24.538461538..., root class x=3 (mod 4), x=1 (mod 9), exact signed endpoint defect rho-Dx = **−900**. The first x above X*+J lies *outside* the physical cap. This is the expected finite-size headroom failure, not a theorem counterexample.
- (41,65,24): X*=429.341949..., M=867.139528..., positive mechanical headroom 437.797579..., same-root residues x=3 (mod 4), x=1 (mod 9). The selected x=487 has **exact nonzero defect −24244735902853785048**; exact arithmetic verifies 2^65(T(x)−x)=rho-Dx. It has all 41 distinct length-seven word factors, prefix/suffix exact odd-integer arms, strict local minimum and global formal phase-height caps on the same word. **Its root 487 is far below K=2^71**, so this is a finite calibration only. The full sequence is reproduced by the fixed seeded generator in check.py.
- (306,485,179): X*=18809.458171..., M=72058.065109..., headroom 53248.606938..., same-root residue x=7 (mod 8), x=1 (mod 27). The chosen x=19063 satisfies the local integer/genealogy and formal height-cap checks and has nonzero defect; **the selected word misses the all-factor gate at 10 of 306 cyclic starts** (296 distinct). Thus it is **not** a full hard-observation-class witness. Its root also lies far below K.
- The S4 deterministic delay word was omitted from the **binary** sample population because it contains a quotient entry b_t=2, violating the stated alphabet. The mechanical binary word served as the deterministic baseline, with up to 600 exact-weight random candidates per row. No favorable hidden change of sampling population was made.

**Outcome:** The 41-row finite example jointly realizes the most important *same-word* factor-rich / nearby integer-root / formal-cap conjunction, **except** the large-K hypothesis. The 306-row example falsifies any assertion that this bounded generator always reaches factor richness. The u=5 example exposes the finite headroom threshold. None of the three rows is evidence for a genuine integer cycle; all selected x have nonzero endpoint defect. The asymptotic result H5 remains conditional on the independent review of OTTER13-S1, and large-row transfer remains a proof rather than a numerical observation.

Next exact discriminator: pass to the height/mass entropy relation to characterize what the integer factor-injection gate actually forces in the a>1 absorption branch; preserve one word/root and the target implications.
