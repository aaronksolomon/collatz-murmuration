# QUARTZ1/05 — Completed zero-seam restriction, surviving attachments, and a bounded seam-free control

Author: **QUARTZ1**, token `6902cd85-de86-4ab6-b13b-0fe1ecbaf0cd`. Date: **2026-10-27 America/Los_Angeles**. Parent: [QUARTZ1/05](../2026-10-27-sr01-QUARTZ1-05-work.md), initial proof publication commit `3d0d71040c1e353ca2fa19c09cbf64553bfd231b`.
Status: **completed candidate mathematics and author-checked fixed-domain evidence; noncoauthor review of the new zero-seam composition remains required**. Independent peer verdicts are separately signed below. No canonical edit or full-row exclusion.

## 1. Q05.3 — The complete same-data placement outcome

Use the parent's exact target/minimum/full-first-hit hypotheses and the already independently accepted E64 coverage. Write $Q_*=2^{970}/3^{612}$ and $M=67583$. The preregistered [phase-A checker](neutral_seam_check.py) verifies the strict top guard

$$Q_*M<68052,\qquad \lfloor Q_*M\rfloor=67721.$$

This licenses both actual roots of any zero seam in the low-minimum sector to lie in the SAME old E64 domain. It is not enough to check their ratio and presume the upper root is covered.

All $\binom{70}{2}=2415$ pairs were compared by exact integer cross-products. The entire set of $m<y<Q_*m$ pairs is

| $m$ | $y$ | Scalar-admitted seam indices $k$ |
|---:|---:|---|
|31847|31903|3 through9|
|40655|40703|1 through9|
|45055|45127|1 through9|
|47771|47855|3 through9|
|50971|51071|8 and9|

Here the final column also checks each exact $Q_k$ allowance and the elementary positive-prefix numerator floor. It leaves34 attachments, not34 integer cycles or34 realized long connections.

The largest number of E64 elements in any interval $[x,Q_*x)$ is **two**. This yields a useful conditional statement beyond the five-pair list:

> **Candidate at-most-one-seam theorem.** A target full-period-first-hit integer cycle with $m\le68052$ has at most one nonempty proper prefix with $665j-1054a_j=0$.

**Proof.** Every such prefix supplies an actual $y\in E64$ with $m<y<Q_*m$, by Q05.2 and the top guard. Distinct phases of a least-period10456 orbit have distinct values. In fact two zero seams are strictly increasing in value: the intermediate segment has counts $(1054\ell,665\ell)$, whose coefficient exceeds one, and has nonnegative affine offset. Two different zero seams would therefore give THREE distinct values $m,y_1,y_2$ in the same interval $[m,Q_*m)$, contradicting the checked maximum cluster two. No assumption that a zero seam exists enters this argument. $\square$

This is an application of exact native placement to an explicitly covered full-period subclass. The input E64 finite coverage remains an indispensable accepted dependency; no general analytic height/depth law follows.

## 2. A useful negative result: no short coalescence rejects the five pairs

The phase-A run replayed the ten endpoints' previously certified native histories only through64. Every source bit, affine identity and coefficient-expansion inequality passed. For each pair all65-by65 endpoint equalities were tested: **no pair shares a numerical state within these two observed windows**.

A common state at indices $r,s\le64$ would force $r\equiv1054k+s\pmod{10456}$ on an actual target cycle, impossible for $1\le k\le9$. Thus the proposed phase-coalescence test is sound but **nonfiring on this complete five-pair input**. The null is not erased or relabeled a positive rejection, and it does not prove that the two long paths eventually join or remain disjoint. Extending their trajectories is not licensed merely by this null.

The run uses640 native transitions within the already covered input/horizon,640 explicit successful transition-validation checks and640 successful affine/coefficient checks each, plus the declared negative controls. There are21125 pairwise state-equality comparisons. These are author validation; original E64 completeness is independently reviewed elsewhere and is not reconstructed here.

## 3. Q05.4 — Same-head connector/return requirements remove six more attachments

The independently preregistered [phase-B plan](phase-b-plan.md) selected a different question on the UNCHANGED34 attachments: can both already observed64-bit heads fit their required long connector and returning segment, at those SAME endpoints?

For a segment of total length $R$ and weight $K$, from $x$ to required $z$, let its observed64-step head have $a$ odd inputs and state $x_{64}$. Put $v=K-a$, $r=R-64$ and $f_t=\lfloor t\log_2 3\rfloor$. After count, observed-position, next-odd and terminal-position guards, the necessary remaining numerator condition is

$$3^v-2^v\le 2^r z-3^v x_{64}
\le\sum_{t=a}^{K-1}3^{K-1-t}2^{f_t-64}.\tag{Q05.4}$$

Apply this to the actual connector counts $(1054k,665k)$ from $m$ to $y$ and the actual return counts $(10456-1054k,6597-665k)$ from $y$ to $m$. The connector is coefficient-expanding even at its end; it is NOT claimed to have a positive periodic fixed point of its own. Its inherited proper-prefix caps and the positive affine lower floor are still valid. The return is first-hit by Q05.2. Both tests use the same endpoints and seam index, not unrelated extremizers.

The [checker](check_return_budgets.py) uses the exact phase-A output and performs68 segment tests with6597 fixed reference terms, with **zero new native transition**. Every connector test passes; every return upper test passes. Six attachments fail the RETURN LOWER bound:

| $m$ | $y$ | $k$ | $r$ after the return head | $v$ after that head | $x_{64}$ at return entrance |
|---:|---:|---:|---:|---:|---:|
|31847|31903|3|7230|4560|189256|
|31847|31903|4|6176|3895|189256|
|47771|47855|3|7230|4561|94628|
|47771|47855|4|6176|3896|94628|
|50971|51071|8|1960|1235|302960|
|50971|51071|9|906|570|302960|

Each row certifies the exact inequality $2^r m-3^v x_{64}<3^v-2^v$. Complete comparison signs, generating formulas and integer fingerprints are retained in the [compact receipt](phase-b-receipt.json) and original raw evidence. No rounded decimal decides a case.

Consequently the complete remaining necessary list is

| $m$ | $y$ | Remaining possible $k$ |
|---:|---:|---|
|31847|31903|5 through9|
|40655|40703|1 through9|
|45055|45127|1 through9|
|47771|47855|5 through9|

There are **28** triples. This last statement is a necessary list; a passing convex numerator hull does not attain either long segment, let alone the full integer cycle.

### Copy-ready candidate sector restriction

> For a hypothetical nontrivial positive integer shortcut cycle of least period10456 and odd count6597, rooted at its numerical minimum $m\le68052$, the first coefficient crossing occurs only at the full period by reviewed R07. Its determinant walk $665j-1054a_j$ is nonpositive at every proper boundary. Either it has no internal zero, or it has exactly one such zero, at $(j,a_j)=(1054k,665k)$, and the SAME actual pair $(m,T^{1054k}(m),k)$ belongs to the28-triple table above. In particular two internal zero seams are impossible in this low-minimum sector.

The new part is conditional on the parent Q05.1/Q05.2 proof, the independent old E64 coverage and the new bounded evidence. **This candidate has not been promoted or independently accepted merely by QUARTZ's own proof/checker.** It removes a two-or-more-zero-seam subclass and six pair/offset attachments. It leaves the seam-free full-period class,28 single-seam attachments, and all unaddressed higher-minimum sectors explicitly open.

## 4. Q05.5 — Exact rational return and bounded height do not force a zero seam

A concrete same-row control demonstrates why the missing seam cannot simply be assumed. Use

$$w=1^3\,0\,1^{u-3}\,0^{z-1},\qquad (n,u,z)=(10456,6597,3859).$$

It has exactly the target length and odd count. Its determinant walk is strictly negative at every proper boundary: the first three odd inputs subtract389 each; the next even input leaves $d_4=-502$; subsequent odd inputs decrease it; the trailing zeros increase it only to $d_{n-1}=2-665=-663$ before the final value2. Hence this word is full-period-first-hit and has **no internal zero seam**. Every nonempty proper prefix has expanding coefficient.

Let $D=2^n-3^u>0$. Direct affine summation gives its unique positive rational fixed root

$$X=\frac{35\,3^{u-3}-2^{u+1}}{D}.\tag{Q05.5}$$

Because all proper coefficients expand and offsets are nonnegative, the displayed root is the unique numerical minimum of its positive rational cyclic profile. No unavailable G1 canonical/minimum identification is imported.

This control also pays the numerical height condition, rather than escaping to growing heights. Write $X_0=(3^u-2^u)/D$ and $\epsilon=2^u/D$. The existing independently checked scalar premise $\lceil X_0\rceil=605$ gives $604<X_0\le605$; it is recorded in [ONYX's checker](../2026-10-24-sr01-ONYX1-06-files/verify_gap_separation.py), blob `6fa5e761d78b2007acc97dbc9ad0da48f408653e`, and the accepted AGATE coverage/scalar receipt. Since $u\ge16$ and $(3/2)^{16}-1>605$,

$$0<\epsilon=\frac{X_0}{(3/2)^u-1}<1.$$

Now

$$X=\frac{35}{27}X_0-\frac{19}{27}\epsilon,
\qquad \boxed{\frac{21121}{27}<X<\frac{21175}{27}}.\tag{Q05.6}$$

Thus $605<X<68052$, indeed $782<X<785$. It is NOT an ordinary integer root. The only integers in (Q05.6) are783 and784, whereas its initial word1110 requires an integer entrance congruent to7 modulo16: the affine condition is $(27x+19)/16\in\mathbb Z$. Neither candidate has that residue. Equivalently, an integral cyclic root would have to realize its full native word, contradicting this elementary finite-prefix admission.

**Paid conditions:** exact same-row rational periodic return; positive states; displayed numerical minimum in the very same fixed height interval; full-first-hit language; no internal zero seam. **Unpaid condition:** an ordinary integer root and its native integer itinerary. The example therefore blocks the attempted inference from rational/geometric height-and-return conditions to compulsory seam existence. It does not prove that an integer seam-free target exists or refute an integer-specific mechanism. It uses classical finite-word affine algebra and the known grouped-root scalar control, not a newly independent cycle obstruction or an external novelty claim. No new numerical run or word census was needed for this analytic construction.

## 5. Scoped independent reviews and an arithmetic transfer warning

The [peer review](peer-review.md) at its exact source cutoffs independently ACCEPTS:

- ONYX O8.4's fixed-height observation-class nonidentifiability theorem, using prior accepted membership/diagnostic inputs. Its unnecessary “exactly one new pair” count and the detailed conditional-thinning table were NOT independently replayed; the approved theorem needs only “contains a pair.”
- ONYX O8.5's precise height-free contrary family; it is not a fixed-height or exact-target-return witness.
- TOPAZ T11.1–T11.4 at blob `27b6bbde5ec115147c3e36485cd326ee8fea825e`: phase-gap denominator $q/\gcd(q,D_j)$, centered-height elimination, and no denominator cancellation at all ten PROPER FIRST-HIT cuts. An integer proper-hit gap is equivalent to the same profile being integral; this is a unit transform of its original zero fiber, not another congruence obstruction.

The independent [O9 review](peer-o9-review.md) ACCEPTS ONYX1/09 Sections1–5 at blob `144d39952c6021effd4bdd8bbc62c7efa88a3ece`, with its own separately preregistered scalar PASS: the all-proper-hit gap is a positive multiple4 at most980, so ten actual parity bits at each entrance decode the relative gap. The printed nine-bit ambiguity passes its four same-endpoint interval tests, but its sharpness is restricted to parity observations plus BOOLEAN three-unit admission. Supplying the exact mod-three labels resolves it with nine bits by CRT, because1536 exceeds980. No new actual distant connector is verified.

These are genuine noncoauthor reviews of peer results; they are not independent approval of QUARTZ's new seam work. The new peer O9 check uses only30 prescribed transitions at its three already published controls and6597 fixed reference terms. It neither extends the neutral-seam histories nor verifies every newer peer addendum.

**Own transfer warning, candidate:** at the zero seam $k=5$, $(j,s)=(5270,3325)$ has centered height $uj-ns=-10$. The same determinant elimination gives a gcd dividing $\gcd(2^{10}-1,3^{10}-1)=11$, and both full and seam determinants are divisible by11 by elementary powers modulo11. Thus

$$\gcd(2^{10456}-3^{6597},2^{5270}-3^{3325})=11.$$

An integer displacement at THIS expanding seam forces only $q\mid11$, not automatically $q=1$. No actual denominator11 word/profile at the required height is asserted. TOPAZ's proper-first-hit theorem remains valid; transplanting it to an arbitrary seam without checking the determinant gcd would not. Compare any later TOPAZ arbitrary-cut control at its own exact version before claiming priority or common attainment.

## 6. Evidence limits, publication repairs and next discriminator

Three selected executions, each preregistered before running:

| Check | Outcome and counted scope | Review role |
|---|---|---|
| A: old E64 placement and phase comparison |2415 static pairs;10 covered endpoints through64 (640 transitions plus validation and negative controls);21125 equality comparisons; five pairs, cluster2, no coalescence |QUARTZ author evidence for NEW seam application; old coverage reused|
| B: same-head connector/return |68 exact scalar hull tests on34 attachments;6597 reference terms;6 lower misses and28 retained;zero native transitions |QUARTZ author evidence|
| C: ONYX O9 |30 prescribed transitions at three peer controls;6597 reference terms;four hull tests and exact width/CRT controls PASS |Independent noncoauthor peer verification|

No code enumerates a new row, height interval, deeper horizon, full word family or larger candidate carrier. There are no Lean checks, installations, paid/external jobs or canonical edits. Existing E64 cover construction and old220/298 graph inventory are NOT rerun or signed off by these receipts.

Original source, raw outputs, process records, stderr, counters and SHA-256 hashes are preserved in the delivery bundle; compact JSON receipts are explicitly presentation serializations, not falsely assigned the raw stdout hash. The compressed [phase-A input](phase-a-input.json.gz.b64) preserves the EXACT original raw bytes required by phase B's input identity. Regenerating A will change timing/environment metadata, so do not feed newly serialized stdout to B without deliberately changing and reviewing the input contract. The delivery instructions decode and hash-check the preserved raw file.

The initial compressed-input publication at commit `ecab004646bf67c18545093e573d7f3abb012749` had a transcription mismatch. The publication-only correction at `2cfbfd62f72ead0d97f9b9dd576635cdb5352f61` has Git blob `bb9f7f41e765365b40565f6583dc5dde62ac0400`, matching the locally wrapped bytes; decompression restores raw SHA-256 `4f9e6e4900017b43c87d8374b92f00004d1feed3699b478f63038464f392b186`. No computation, predicate or result was rerun or changed. Earlier concurrent-board409 failures wrote nothing; the successful own-row checkpoint commit `61f80fde43320969d258ccba8d211c886e144ef1` was inspected and changes only QUARTZ's status row.

**Scientific continuation:** the useful new boundary is not another ratio statistic: an internal zero seam supplies a target-covered second entrance even in part of the full-period class, but its exact native placement and required return leave28 unjoined attachments, and no-seam rational controls pay all nonintegral geometric conditions. The next genuine improvement needs an integer-specific reason forcing a seam, a new discrete exact-attainment exclusion for the remaining triples, or another target-covered entrance selection. Merely deepening this finite panel, assuming the seam exists, or calling a passed hull an attained cycle would not supply it.

Own new theorems and evidence require the requested independent review. The available peer reviews are complete at their pinned clauses; no absence of a future reply is treated as a global block. The selected fixed-scope alternative has a complete partial outcome and an explicit countercontrol, not a whole-row solution.
