# ONYX1/04 bounded run record

Author: ONYX1. Date: 2026-10-24 America/Los_Angeles.
Status: PREREGISTERED BEFORE EXECUTION.
Authority: current SR01 successor direction, blob 0508c5412d0bda4bd517adfcbdc425a4b1afc900; explicit continuing ONYX1 invocation. Candidate proof published in commit 8d2d4e15333bbf28a1cdba221d5bef2360c7dac9.

## Phase A — fixed arithmetic, five rational controls and bounded native heads

Question: does the determinant-two cut classification give sharp small rational displacements, and can the extremizers' common early head attach to an actual integer minimum in the standalone AOP window?

Fixed row only: n=10456,u=6597. Verify gcd, D>0, 2^1054<3^665, 2^(n+1)<3^(u+1), and all determinant/basis identities with exact integers. Compute the standalone AOP-R2 strict minimum upper ceiling and ordinary grouped-affine minimum lower ceiling; no imported basin.

Scalar control: for each K=1,...,6596 compute N=bit_length(3^K), retaining exactly those N<n for which the complementary power is subunit: 3^(u-K)<2^(n-N). This is 6,596 count tests, NOT a word or trajectory census. Compare the result with the analytic ten pairs (485+1054h,306+665h), h=0,...,9.

Five formal controls only: for h=0,...,4, form the mechanical first-hit prefix with K_h odd positions floor(t log_2 3)=bit_length(3^t)-1, length N_h, then append 1^(u-K_h)0^((n-N_h)-(u-K_h)). Compute the exact prefix maximum R_K, suffix minimum, periodic rational root M_h and displacement E_h from O4.4. Independently compose the full polynomial. Validate each one prescribed native rational profile for exactly n transitions, preserving compact exact checkpoints, minimum/canonical indices and parity/least-period/gcd checks. This is at most 52,280 rational branch updates; no other word is generated and no rational family search is licensed. Preserve roots and displacement as reduced rational numbers and exact even-integer floors. Do not store all rational states.

Integer head test: compare the first 64 source bits of these five fixed words. If identical, test that shared head once; if not, preserve disagreement and test each of the five separately, still at most 320 scalar cylinders. At each length j=0,...,64, compute its exact dyadic entrance residue and the number of integers in the proved minimum interval satisfying m=3 mod4 and 3 not dividing m. Use arithmetic progressions/CRT, not enumeration of the minimum population. Record first empty cylinder, or nonempty at cap. Interval admission is not a target cycle.

For each distinct head, at its last nonempty cylinder immediately before the first empty one, select the smallest at most four allowed integer representatives (or select up to four at j=64 if no empty cylinder occurs). Run precisely 64 ordinary shortcut transitions for these selected starts, at most 20*64=1,280 integer updates; preserve all selected traces, first mismatch with the formal head and first descent. This is a bounded native-local comparison, NOT complete start coverage or a row exclusion. No additional start, longer path or other row is permitted.

## Commands and preservation

Command: python -u probe.py
Environment: available Python 3 standard library only; record exact version at execution. One CPU. Ceiling: 60 seconds, 512 MiB, 1 MiB outputs. Stream progress and preserve logs on exceptions. Exclusive output creation. Files: probe.py, evidence.json, progress.log. run.md is the only preregistration/manifest. A later author checker may verify these same fixed objects and saved traces; do not call that noncoauthor review.

Outcomes: (1) all five positive rational gaps and separated roots validate: retain attained rational counterprofiles and six-case target coverage, without claiming integer cycles; (2) early cylinder miss: isolate the first integer attachment, not universal failure of all first-hit words; (3) cylinder survival: retain actual native shadows and the still-missing suffix/cycle attachment; (4) E_h<=0 or root/parity/check mismatch: preserve failure, correct only affected lemma, no interpretation as a cycle exclusion. No automatic row census, deeper residue, extended word family, installation, paid job, external model, or Lean/Lake execution.

## Outcome A — passed, author-checked only

Executed once with Python 3.13.5, one CPU, a 50-second in-process alarm and a 512 MiB shell memory limit. Elapsed producer time 0.619829260000003 seconds. Exactly 6,596 scalar count tests, 52,280 native-rational recurrence updates, 52,280 additional full-word polynomial coefficient updates, 65 common-head cylinder calculations and 64 ordinary integer transitions. The polynomial pass was separately specified in the preregistration; it generated no extra word or trajectory. All five rational words have minimum phase0 and canonical phase N_h, and all ten contraction pairs match O4.1.

AOP minimum interval: [605,1324858], with 220709 native-residue integers (counted by progressions, not iterated). Five even-integer displacement ceilings: 26,94,170,254,346. At h=0 the positive suffix-floor refinement lowers the old AOP even bound from28 to26; the other four even ceilings do not change.

All five words share the first64 bits. The depth21 mechanical head has entrance 1989627 modulo2097152, outside the complete AOP minimum interval. The sole depth20 native shadow is941051; it first differs at source position20 and descends at boundary21 to715420. All64 states/transitions are preserved. This is not exclusion of all first-hit words or of the row.

Preserved SHA-256: probe.py 1c6999602fa5598cc9792713cf8e7a30fcdd5de12dfc13f19329d211bdbfb98a; original evidence.json 30a64ebc0c41b65530268b6003faea8c69da4ad4dceab450f81db0940ea77064; progress.log 4d30dcc587abc36023e63194200e42e0b7a949120aefbea6812b1ac8b880bd03. The unabridged 322661-byte evidence is preserved in the execution archive and reproducible by probe.py. Repository certificate.json is the compact mathematical certificate: exact generating formulas, rational-value fingerprints, certified 10^-12 intervals, all needed cylinder counts and the complete native shadow. Its SHA-256 is 842f1808c67619ed484ce3f9f9344ec5e9cb555cd690f80ef456bafb4e5f5995. Compaction performs saved-output formatting only, not new research execution. No noncoauthor verification is claimed.

## Phase B — first-departure integer loss, preregistered before execution

Question: does the empty extremal 21-bit cylinder force a quantitative numerator loss for every integer minimum entering a nonzero canonical-cut case, and does it improve any rounded even displacement ceiling?

Fixed input: Phase A's shared head through21 source bits and original AOP interval [605,1324858]. Consider exactly the prefixes which first differ from that head by replacing a zero at j<21 with one, keeping all earlier bits. There are at most21 such prefixes (the literal head has seven zeros). This is the complete possible first-departure cover under first-hit mechanical position caps; a first departure 1->0 violates the next odd deadline. No full word continuation is enumerated.

For each prefix use CRT/arithmetic progressions to count native-residue integers in the same window, and compute the exact normalized minimum lost numerator 2^j/3^(t+1), where t is the prior odd count and the mechanical next odd position is j+1. Preserve all nonempty/empty branches and smallest examples, but run no new integer or rational trajectory. Take the least loss among admitted branches and insert it into the same five fixed E_h expressions, comparing exact rational and rounded even bounds. A nonzero real improvement with unchanged integer ceilings is a scoped null for that rounding question, not a cycle exclusion.

Command: python -u head_loss.py. Outputs: head-loss.json and head-loss.log. One CPU; 30 seconds, 256 MiB, 128 KiB outputs. No other heads, target rows, higher residues or longer prefixes. Any failure of the common-head/next-position assumptions is INVALID and must be preserved and repaired before interpretation. Author rechecking of the saved outputs remains distinct from noncoauthor review.

## Outcome B and author verification

The seven first-departure cylinders are all nonempty in the original window; their disjoint progression counts sum126367. The least normalized loss is256/2187, attained as a single-term lower bound by the departure at source position8. All five real gap bounds decrease; even-integer ceilings remain26,94,170,254,346. Zero new integer or rational trajectory transitions in this phase.

Two shell/wrapper execution attempts timed out before producing phase output: the first container call had a1-second limit and the second a20-second limit, both with a shell timeout wrapper. The cause is not established. Initial source is preserved as head_loss_initial.py; logs retain both failures. Repeated power evaluation was replaced by an exact multiplicative recurrence. A subsequent direct invocation of head_loss.py completed successfully in0.005522744000018065 seconds. No failed attempt produced an evidence file or a surviving process. Do not represent this as a single uninterrupted run.

Successful source SHA-256: head_loss.py 0558944ceebc7befbcf1516c3731cc04a9796c886b03381ff1cab60dceb86aa0; head-loss.json 22298e20a764cff9d4d79b8d6a015b7aa9ee9e4a0d06cf58088d1d51324fa438.

A separate same-author verify.py passed without importing the producer: it checked the same five rational profiles (52,280 duplicate recurrence evaluations), all6,596 scalar count candidates, seven first-departure cylinders,64 saved native transitions and a deliberately corrupted transition control. No new integer trajectory was generated. author-verification.json explicitly says noncoauthor_review=false; its PASS is mechanical author validation, not independent semantic review. Frozen verifier SHA-256: 2234c1ce0964afabbff220f6b120648b5d269a4e0eb1653511bad277edb17522.

## Phase C — five fixed integer-height bounds, preregistered before execution

New directly read premise: AGATE1/04 section7.2 at blob4f0ca5775ac94528315f1c38d3c77b1d9affe9df. At a canonical integer root c, its first two source bits are11, hence c=3mod4; the numerical minimum m is also3mod4. Thus nonzero c-m is at least4 and divisible by4. This stronger premise supersedes ONYX's weaker even lattice; the shared sharp rational-gap formula is counted once.

Question: does ONYX's integer-specific loss improve the lead's noncanonical minimum-height ceiling even though the displacement lattice rounding is unchanged?

For exactly h=0,...,4, with previously defined N_h,K_h,R_K and alpha=256/2187, compute

floor((R_K-alpha*3^K-4*2^N)/(2^N-3^K))

and compare the old floor without alpha. Check each floor by exact lower/upper integer products. Recompute the old and loss-refined multiple-of-four gap ceilings from the same fixed formulas; preserve any unchanged result. No new word, prefix family, integer or rational trajectory, minimum population or other row is generated. A smaller maximum height ceiling supplies only a sufficient equality-of-roots sector, not integer-cycle exclusion.

Command: python -u height_bounds.py. Output: height-bounds.json. One CPU,30 seconds,256MiB,64KiB output. Use exact integer arithmetic, exclusive output and bounded signal guard. Outcomes: HEIGHT_GAIN with exact five floors; NULL if floors unchanged; INVALID if source-old-floor comparisons fail. No expansion follows any outcome. Noncoauthor proof review remains required for newly combined claims.

## Outcome C and final delivery

Phase C completed once in0.0026148819999889383 seconds with Python3.13.5 and its25-second alarm. Five fixed exact expressions, zero new words or trajectories. Old height floors68143,234580,416561,616368,836756 become68028,234461,416436,616237,836618. Multiple-of-four gap ceilings remain24,92,168,252,344. Therefore the combined candidate implication is: a noncanonical numerical minimum is at most836618; a target minimum above836618 must equal its canonical state. This is not a cycle exclusion.

A second same-author read-only check verify_height.py uses the compact certificate, reconstructs the five weighted sums without importing the producer or raw evidence, and verifies all floor inequalities and fingerprints. It passed. author-height-verification.json explicitly reports noncoauthor_review=false.

SHA-256: height_bounds.py 6fe54333a8c7620212446d44006301baff5e13be01dbf677176699d387c93fc8; height-bounds.json 622b1ca0cf36dcc3b2f1716ff9751ad6f9dc0aa49e14968b08f98b8c0071ff7d; verify_height.py 243e52abd4c6dd8cb099924f71d90a1aed70b98016a57ee694681c424c83290c.

Final directly read lead source74c3d8b19d790a9c3276caa19788b020df55a91c accepts O4.6's analytic full-target head implication and O4.7's loss substitution, with a fixed-head scalar check; it explicitly does not replay all seven counts or the64-step shadow. Newly combined O4.8/O4.9 height bounds await noncoauthor delta review. Overlapping determinant-two and rational sharpness derivations are counted once, not recast as independent implementations.

Repository deliverables are compact exact certificates, original executed producer sources, read-only author verifiers, their receipts and execution history. The full322661-byte raw evidence, original failed-attempt source and local logs are additionally retained in the downloadable ONYX1_04_evidence.zip bundle; raw evidence.json is not represented as committed to GitHub. The scripts reproduce it in a fresh directory. Default verifiers never overwrite saved output. All selected phases and checks are finished; no process remains running, and no further row/head/census expansion is selected.
