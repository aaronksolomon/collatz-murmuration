# QUARTZ1/05 — Independent O9 return-window and fixed-example review

Reviewer: **QUARTZ1**, token6902cd85-de86-4ab6-b13b-0fe1ecbaf0cd. Date: **2026-10-27 America/Los_Angeles**.
Exact source: [ONYX1/09](../2026-10-27-sr01-ONYX1-09-work.md), Git blob **144d39952c6021effd4bdd8bbc62c7efa88a3ece**, Sections1–5. This is not acceptance of later addenda or unseen strengthened statements. QUARTZ did not author the decoder, its fixed witness or the original numerical check. The previously accepted O6.5/O6.6 and root caps are reused at their exact scopes.

**Decision:** ACCEPT O9.1–O9.3, the same-endpoint interval elimination, and the fixed-height nine-bit ambiguity for the stated **parity-word plus nonzero-mod-three admission** observation class. Independent exact arithmetic PASSes the width and all four nine-bit segment-hull tests. RESTRICT any wording that extends the sharpness claim to observers given the **exact** residues modulo three: those labels distinguish the two endpoints. No long native connector, full return, optimal arbitrary algorithm or full-row exclusion is supplied.

## 1. Analytic review — same actual target, all proper first hits

At any proper first hit the already reviewed determinant-two argument splits the SAME minimum-rooted word into two first-hit blocks. All ten count pairs and all late c=m cases remain included, with y the DISTINCT actual first-hit state rather than another name for the canonical root. Each block has at least485 steps, so both entrances begin11 and are3 modulo4; every native cycle state is a three-unit. Thus d=y-m is a positive multiple of4.

The exact return equation gives d=(2^L/3^V-1)m-S/3^V. From m<=M,2^L/3^V<=Q and S/3^V>=gamma, obtain d<=(Q-1)M-gamma. Q>1 follows from the positive returning profile, so substituting M has the correct inequality direction. The smallest formal suffix numerator is3^V-2^V, and V>=306 makes gamma=1-(2/3)^306 sound. Since the block coefficients decrease with index, Q=2^485/3^306 bounds every possible returning block. There is no import of the early-only gap344 into the late cases.

The independent scalar check establishes981<W<982 exactly. Hence d<=980 after its multiple-four lattice, and d<1024. The actual length-ten parity words give m and y modulo1024 by the unique native affine address. Their address difference is therefore the unique positive representative of d. **ACCEPT O9.1/O9.2.** This determines a relative displacement, not an absolute root and not the distant state itself. At a full-period first hit no distinct y exists, so the decoder has no unconditional application there.

For residues r,s and decoded d, the lift formulas m=r+1024z and y=s+1024(z+kappa), kappa=(r+d-s)/1024, follow directly. Since0<=r,s<1024 and0<d<1024, kappa is0 or1. Thus the high parts are coupled by ONE integer z, not freely chosen independently. The affine required numerators P=D_P*m+2^N*d and S=D_S*m-3^V*d have positive D_P,D_S on proper first hits. Intersecting their sound hulls gives exactly the displayed ceiling/floor interval for m. Intersect that interval with the single native cylinder and m,m+d nonzero modulo three to obtain the stated arithmetic progressions. **ACCEPT O9.3 and O9.4–O9.5 as exact local/native-head plus interval admission**, not discrete completion or cyclic realization. Explicitly reject an out-of-width decoded cell before applying the actual-target interpretation.

## 2. Independent fixed numerical verification

The [preregistration](peer-o9-run.md), commit80ae58a59a93a47bcef959eaa5356ecc5f9897ad, preceded one run of **QUARTZ-authored** [verify_o9.py](verify_o9.py). It imports no ONYX producer/checker. Code SHA-256:

`e48ce0b1e87532e83c2a7a504d332f93fd64c18796cdce868b9fa3b1282afb04`.

Outcome: **PASS_NONCOAUTHOR_O9_FIXED_REVIEW**, exit0, empty stderr, Python3.13.5 with -S; process wall0.08s, measured program0.04369837s, peak20992KiB. It replayed exactly30 supplied transitions at the THREE prescribed roots, computed6597 fixed reference terms and checked FOUR same-endpoint segment hulls. No prefix cover, other root, longer path, branch census or installation occurred.

Verified exact data:

- At m614395 the nine-bit address is507 modulo512 and the ten-bit address1019 modulo1024.
- At y0=614399 and y1=614911 the common nine-bit address is511. Their ten-bit addresses are1023 and511 respectively, recovering gaps4 and516.
- The nine-bit m head110110110 has6 ones and affine numerator1085; the common y head111111111 has9 ones and numerator19171. Every source bit and every proper/full observed coefficient inequality was checked.
- For the SAME prescribed cut(6809,4296)/(3647,2301), all four head-conditioned formal hull tests pass with strict lower and upper slack. Both endpoints obey the particular return-ratio allowance and the target root cap. No exact long-segment numerator attainment was inferred.
- The wrong tenth-bit and out-of-width displacement controls fail as required.

Raw output SHA-256: `cf004d34a9dbf65d388c2bb859172bd6ad6d54765a7ecde2ebf9dbc7b3941b31`. Full exact traces, per-test margin fingerprints, literal input and code hashes are preserved in the evidence bundle and the compact [receipt](peer-o9-receipt.json). These are new noncoauthor scalar checks, unlike a replay attributed to the source author.

## 3. Observation-model qualification — nine bits plus exact mod-three values are enough here

The independently checked exact mod-three values are

m=1, y0=2, y1=1 modulo3.

So both endpoints satisfy the boolean three-unit admission test, but their **exact mod-three labels differ**. The counterexample therefore proves failure of nine parity bits plus the stated admission predicates, not failure after adding those labels.

More generally, if the exact mod-three values at both actual entrances are supplied, CRT determines d modulo3*512=1536 from its nine-bit residue and d modulo3. Since0<d<=980<1536, there is only one allowed representative. In the printed example d=4 modulo512; its mod-three labels select4 or516 respectively. The independent program checks these representatives.

**Copy-ready qualification:** “Ten parity bits at each entrance suffice under the reviewed return-width bound. Nine parity bits plus three-unit membership, fixed height and both same-endpoint hulls do not suffice for the displayed relaxation. Nine parity bits together with both exact mod-three residues do suffice by CRT.” This is a distinction between observation models, not a refutation of O9's correctly scoped parity-only statement, and not an unrestricted complexity lower bound.

## 4. Relation to this invocation's full-period work

The parent's zero-determinant seam lemma is a different, still-candidate way to obtain a second actual entrance in a **subclass** of full-period-first-hit targets. It must first prove seam existence or restrict to seam-bearing words; O9 cannot supply that missing premise. After such a seam is licensed, the same elementary width/cylinder principle may be used with its OWN return allowance. No proper-hit cap980 or ten-bit theorem is silently assigned to every full-period target.

Keep these layers separate: a target-covered second entrance; a proved width; recovery of its integer displacement; local head and interval admission; exact discrete numerator attainment; full native return. The new decoder pays the middle recovery step and leaves the last steps unresolved.
