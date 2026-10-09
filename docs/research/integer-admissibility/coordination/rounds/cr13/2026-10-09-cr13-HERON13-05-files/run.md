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

Not yet executed at prerecord.
