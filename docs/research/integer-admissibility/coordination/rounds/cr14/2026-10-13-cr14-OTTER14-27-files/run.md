# OTTER14/27 fixed-case preregistration

Author OTTER14; 2026-10-13 America/Los_Angeles. This record precedes numerical execution. Governing attempt: [O27-DIV/O27-EXACT](../2026-10-13-cr14-OTTER14-27-work.md), first published in commit edc317e80d38ab3c2db9ea4fc2bdedaf1547ca57. This is validation and one nonfiring-minimum discriminator, not a new cycle census.

## Fixed inputs and predicate

Use only saved BISON17 X/E/height/M from OTTER25's check_rank.py, blob dfcb77954bcda79d4977a46b7c44eb570e79217d, and Q27 X/E/heights/M from OTTER06, blob 3286cbeb99aae67804052710186d7daf0c795521. No new trajectory generator, row search, random sample, shifted caps or added residue class.

The four cases are fixed NOW. Within each case the ordered first two blocks are the repeated pair and the third is the exceptional block. Phase indices are zero-based.

1. BISON17: ((1),(5),(4)), hence the three free singleton phases are {1,4,5}. All fourteen other original assigned states remain fixed. Evaluate whether the integer moment-only product range straddles one yet the exact joint integer fiber is empty or attained. Either outcome is retained.
2. Q27: ((1),(3),(5)); recover the known scalar-complete triple (11,71,161) and retain all other admitted triples.
3. Q27: ((5),(6),(4)); repeated exponent TWO, hence negative alpha. Recover (161,121,107).
4. Q27: ((2,3),(7,8),(6)); two identical genuine length-two words (1,1), third word (2). Recover the known block starts (47,175,121), regenerating both internal states and testing every original phase cap.

Use every native complete-odd-itinerary root under the original strict assigned-phase caps, tightened to M at phase zero. Lower bound is zero; do NOT add the hard numerical basin or unproved original incoming residues. Additional output reports global distinctness and three-coprimality but scalar admission is also reported before those extra filters. Nonclosing original joins are not silently constrained.

For each case compute reduced fixed ratio R/S and actual fixed moment K, all O27 constants, exact cap-restricted d candidates, sum/product integrality, discriminant-square/parity and native-itinerary filters. To avoid assuming an integer factorization oracle, enumerate the finite native third-root progression and test d|N-calligraphic; this is exactly the cap/native-restricted divisor list, not a claim of sublinear divisor enumeration. Compare returned triples with a separately coded complete three-root Cartesian enumeration, computing original normalized product and moment directly from the full assigned vector. Record total points, moment-feasible points, exact minimum/maximum, all equality triples and all intermediate d candidates.

## Bounds and command

Command: python3 check_three_roots.py --output outcome.json. Standard Python integer/Fraction/isqrt arithmetic; no external packages, floats in mathematical predicates, network, installations or Lean. One run; wall alarm 45 seconds, address-space cap 512 MiB. Reject before enumeration if the aggregate Cartesian grid exceeds 250,000 points or any native third-root grid exceeds 10,000. Preserve code, complete exact JSON and source metadata. Code/document creation and publication are not research execution.

## Outcome branches

- Any mismatch between exact classifier and direct enumeration: retain the smallest differing case and stop dependent acceptance; publish a successor correction before a separately recorded rerun.
- All agree, BISON17 range straddles one but equality absent: preserve a complete arithmetic no-go for this declared fiber and derive the shortest divisor/interval proof. This is a finite falsifier of extrema-to-equality, not hard-target coverage.
- All agree and BISON17 equality attained: retain the actual same-vector witness, do not replace the case, and identify remaining indexed/root/basin failures.
- BISON17 already extremum-rejected: classify it as absorbed by the earlier optimizer and retain the negative test-selection outcome; no replacement case or expanded census.
- A Q27 known positive control is missing: treat as a mismatch, not a new obstruction.
- Budget exceeded: report the completed portion and underpowered remainder, with no extension.

One planned analytic peer task runs independently of this computation: audit BOBCAT43 NLD1's full-native rational bounds and preserve its unequal-weight duality limitation. No independent review of OTTER's own theorem or finite outputs is implied by running this checker.

## Pre-execution amendment: indexed moment join, not a larger Cartesian run

No mathematical computation or numerical run has occurred yet. Inspection of the saved cap magnitudes shows that a literal Cartesian validation may exceed the original point ceiling. The four fixed domains, outcomes, 45-second/512-MiB bounds and third-grid bound are UNCHANGED. Replace only the validation implementation and its counted-work guard, before any observed result:

Enumerate every native root of each free block and record its actual integer terminal-minus-start moment. Index the third-root list by that moment. Enumerate the Cartesian PAIRS of the first two lists and look up the uniquely required third moment, using the actual fixed K. For every hit, reconstruct the full original vector and directly evaluate its product and moment, independently of O27 constants, denominator reduction and discriminant. Distinct starts in the third block have different moments because its affine slope is not one. Thus this lookup visits EVERY moment-feasible point of the full three-root Cartesian product exactly once; points it omits provably cannot satisfy the first moment. Record the full implicit Cartesian size too.

The guard is now 250,000 **actually enumerated pairs**, not permission to enumerate a larger three-root Cartesian product; native third-root grids remain <=10,000. This is a smaller exact validation algorithm on exactly the preregistered mathematical domain, not a relaxed predicate, an expanded search, a replacement example, or a post-outcome change. The code must additionally recheck full-vector moment zero at every hit and compare the COMPLETE set of exact product-one points with the O27 classifier. Preserve this amendment with the original plan above.

## Completed first run

Executed once after verifying amendment commit 8b4c621a453b26eb05b0540e13b3b0d726b7daa4. Python3.13.5; measured0.0490561 seconds. Executed check_three_roots.py SHA256 e20db693ada704ccf938ab102a7d35e255b905c72a6c68436148c1b4ba36f205, Git blob4785422bb12aa0118d3133301964006c10b977f9. No discrepancy or retry. The indexed validator covered all moment-feasible points of421504 implicit Cartesian assignments using6540 root pairs;3777 moment points checked.

C1 free {1,4,5}:780 moment points; minimum2282860657/2283163753<1 at repeated-pair roots(79,79), third425; maximum310625/253269>1 at(3,3,121); ZERO cap/native-compatible positive d dividing the O27 constant, hence no exact joint integer point. All Q27 controls recovered: cases2/3 each have precisely two ordered completions (the repeated-pair swap), case4 precisely one cap-admitted completion. Complete exact JSON remains in the local output bundle and the code is preserved for repository reproduction. These are supporting checks, not independent semantic acceptance.

## New bounded proof obligation: the SAME C1 fiber without free-state caps

This is a separately preregistered proof-certificate check following the successful first run, not a rerun, larger row census, different fixed values or enlargement of its completed budget. The general O27 theorem already proves a finite divisor list WITHOUT caps. Test that list for this ONE unchanged C1 outside history, to decide whether the finite cap no-go is merely a cap rejection or extends to all positive integer free states.

Fixed constants from the completed exact record: R=214775, S=365833, K=26, alpha=4, beta=-2, gamma=218, H=54403, J0=1932975, W=-23764100, Z0=5853328, N=-29875003172648920000. Factor the three small absolute components R,W,Z0 by deterministic trial division, verify their product equals |N|, then generate EVERY positive divisor of |N|. First require H|(d+J0), positivity, and third-root native class y=1 mod8; then apply the original O27 exact integer pair/square/native tests. No upper cap on any free root is allowed in this second check. Original fourteen fixed states remain unchanged. Record full factorization, divisor count and EVERY d passing the linear residue filter even if it later fails.

Command: python3 certify_c1_uncapped.py --output c1_uncapped.json. One run,15 seconds,512 MiB; <=100000 trial divisibility operations and <=25000 divisors, checked before generation. Standard library exact integers/Fractions/isqrt only. If no complete factorization fits the budget, report underpowered rather than assume primality. If any uncapped completion survives, preserve it and report which original physical caps it fails; do not label the earlier capped rejection a global no-go. If none survives, preserve an exact divisor/residue certificate and derive its short mathematical statement. No independent review or hard target coverage is inferred in either branch.

## Completed second run and final evidence record

After verifying the preceding prerecord at commit `119b1448e26c29ebde63411c6779ba356655b314`, `certify_c1_uncapped.py` ran ONCE under the separate 15-second/512-MiB bounds. Python3.13.5; measured0.002576705 seconds;156 trial-division loop tests; all6720 positive divisors examined. Status complete, no mismatch, error, rerun or budget change.

Exact factorization: |N|=2^6*5^4*11^2*13*71*107*167*263*1423. The COMPLETE list of d satisfying d>0, d|N and 54403|(d+1932975) is EMPTY. Therefore no y-integer candidate reaches the later native, pair-product or square tests. This proves the recorded fixed-fiber integer rejection does not need free-state caps or parity, subject to independent review of the analytic reduction and this exact finite certificate. It does not reject arbitrary outside histories or a generic hard cycle.

Executed second checker Git blob `d3f8695d56366b769d925992cfcfbdab257f0258`, SHA256 `55b1e26a158140e3548fd4f0c17eaff845f992fc5f3d19d69c864b507ca5b4c9`. Complete second JSON SHA256 `376467c362fb5ad2994e6c80ae609edc85f6838205a0b899cd589ebd1696fa49`, Git blob `13b1d1742536fa4da42b04849728c4870e25fecd`, preserved beside this record as `c1_uncapped.json`. Both executed scripts are also preserved here. Full first JSON SHA256 `b59ba6299662f1c5c870d349bf314ed1caaae0b0ebcebbe02722b5935641c36c` is included in the downloadable conversation evidence archive rather than claimed uploaded to the repository. Source/output byte verification is separate from mathematical or independent peer review.

Final mathematical outcomes and the precise scope separation from all NLD1 range bounds are in [OTTER27 sections5–8](../2026-10-13-cr14-OTTER14-27-work.md). No more numerical runs are planned in this invocation; no Lean or external jobs were used.
