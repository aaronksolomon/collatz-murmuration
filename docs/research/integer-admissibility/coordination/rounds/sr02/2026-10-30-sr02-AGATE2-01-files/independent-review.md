# Independent review: determinant-strip transfer

Date: 2026-10-30 (America/Los_Angeles).
Reviewer: internal noncoauthor `/root/strip_review`, supporting the invoked AGATE2 lineage; not an independently invoked reserved SR02 researcher.
Object: AGATE2's proposed strip-transfer lemma and the fixed $K=4$, $h=64$ application supplied in the review request.
Scope: analytic semantic review only. No numerical research or formal checks were run by this reviewer. The new exact scalar checks remain a separate proof obligation.

## Verdict

**Accept the analytic implication, conditional on the named exact scalar checks.** The proposed low-minimum result is a genuine extension of the existing entrance-transfer interface: a boundary need not be a zero seam or start a full first-hit returning suffix to have the first 64 native bits required by E64. A short contraction determinant gap supplies those bits. The resulting packing argument is the already proved SRNP-R7 mechanism, with a newly established anchor class.

Do not call the new restriction an independent arithmetic obstruction, a full-row exclusion, or proof that the anchors exist. The new aggregate 44-of49 statement does not replace the stronger old restriction of at most one zero seam; both should be retained.

## Sources inspected

- `SR01-native-placement-results.md`, common context, R1–R7; parent intake identifies Git blob `94c51247dee8be2cc1463d585cac57c8612497fb`.
- `SR01-attainment-results.md`, common context and R3; parent intake identifies Git blob `dda26f5427b55aac9c179a15e02db4944cf015a2`.

The local source bytes were read directly. The hashes above are the parent's source-pin metadata, not independently refetched Git objects.

## 1. General transfer: accepted

Use one actual minimum-rooted integer cycle on the stated row. For a full-period first coefficient hit, SRNP-R6 gives

```math
\delta_j=665j-1054a_j\le0\quad(0<j<n),\qquad \delta_n=2.
```

For a fixed positive integer $h$, define the finite arithmetic gap

```math
G_h=\min\{665k-1054b:1\le k\le h,\ 0\le b\le k,\ 2^k>3^b\}.
```

Every term is positive because $1054/665<\log_2 3$. The set is nonempty, for example at $(k,b)=(1,0)$, so $0<G_h\le665$.

Take $K\ge0$ with $K+2<G_h$ and a proper boundary $j$ with $-K\le\delta_j\le0$.

**Terminal-boundary guard.** The actual suffix from $y=x_j>m$ back to $m$ is coefficient-contracting; an expanding or unit coefficient with nonnegative affine offset cannot return a state above the global minimum to that minimum. Its determinant is $2-\delta_j\le K+2$. If its length $n-j$ were at most $h$, the definition of $G_h$ would force $2-\delta_j\ge G_h$, a contradiction. Consequently $j+h<n$.

**Native history.** If any next prefix of length $1\le k\le h$ were contracting, with odd count $b$, then

```math
\delta_{j+k}=\delta_j+(665k-1054b)\ge -K+G_h>0,
```

contradicting the proper-boundary bound. Nonempty powers of 2 and 3 cannot agree. Therefore every such prefix expands. This argument needs no suffix-record premise and does not prove that the complete suffix is itself first-hit.

## 2. Multiplicative window: accepted, with strictness made explicit

Write $L=n-j$, $V=u-a_j$, and $\beta=665\log_2 3-1054>0$. Then

```math
L-V\log_2 3=(2-\delta_j-\beta V)/665.
```

The actual return has $V>0$: otherwise its determinant is $665L\ge665$, contrary to $2-\delta_j\le K+2<G_h\le665$. The positive numerator of that actual suffix, or already the strict $-\beta V$ term, yields

```math
m<y<2^{L-V\log_2 3}m<2^{(K+2)/665}m.
```

No absolute bound on every cycle state is imported. This is a bound only for the selected actual strip states in terms of the same actual minimum.

## 3. E64 admission and packing: accepted conditional on fixed arithmetic

For $h=64$, $K=4$, the named new arithmetic obligations are

```math
G_{64}=24,\qquad
2^{6/665}\,67583<68052,\qquad
(40703/40655)^6>2^{6/665}.
```

They can be checked by exact integer comparisons; the review does not certify them by agreement.

The minimum first belongs to E64 using the original interval $605\le m\le68052$, SRNP-R2 residues, and full-period expansion through 64. Thus $m\le67583$ before the top guard is used. Each selected $y$ is above $m$, and the top guard puts it below 68052. Its first two expanding native bits must be $11$, giving $y\equiv3\pmod4$. Three-freeness follows because it is a state of the same positive integer cycle. Its first 64 native prefixes expand by §1. Hence $y\in E64$ with all admission predicates paid.

Least period makes every selected state and $m$ distinct. If there were six selected proper boundaries, sorting these seven E64 states would force largest/smallest at least $(40703/40655)^6$, contradicting their common strict window. Thus at most five proper strip boundaries occur.

This is exactly a new application of the SRNP-R7 packing theorem, not a new packing principle or a replacement for the existing E64 certificate.

## 4. Odd-slot translation: accepted

The complete proper count pairs for the five determinant levels are

| Level | $(j,a)$ | Parameter |
|---|---|---|
| $0$ | $(1054k,665k)$ | $1\le k\le9$ |
| $-1$ | $(569+1054k,359+665k)$ | $0\le k\le9$ |
| $-2$ | $(84+1054k,53+665k)$ | $0\le k\le9$ |
| $-3$ | $(653+1054k,412+665k)$ | $0\le k\le9$ |
| $-4$ | $(168+1054k,106+665k)$ | $0\le k\le9$ |

The determinant equations hold directly; shifting by $(1054,665)$ gives every integer solution. One more negative shift has negative physical position, and one more positive shift exceeds $n$, in each listed range. The odd-index residues modulo 665 are pairwise distinct, so the table gives exactly 49 distinct odd indices.

At a listed pair with determinant $-s$, $0\le s\le4$, the imported $0<\beta u<2$ gives

```math
a\log_2 3=j+(s+\beta a)/665,\qquad 0<s+\beta a<6<665.
```

Thus $f_a=\lfloor a\log_2 3\rfloor=j$. An actual strip boundary must be followed by an odd input; this follows either from its first expanding native bit or because an even input would raise the determinant by 665 at another proper boundary. Therefore a realized listed boundary is exactly the equality $p_a=f_a$. Conversely that equality realizes the listed count pair. The usual full-first-hit inequality $p_a\le f_a$ then turns at most five equalities into at least 44 specified strict advances.

## 5. Scope, comparison, and exact non-firing control

The conclusion adds location information beyond the nine zero-seam indices in SRNP-R7. It does not by itself imply the old at-most-one-zero-seam result, since five permitted strip hits could hypothetically include several zero hits. The joint necessary condition is the conjunction of both bounds. Neither bound should be counted as an independent cost merely because the anchor sets differ.

The seam-free SRAT-R3 rational control already avoids the entire new strip. Put $A=1110$, $B=10$. On $A^{1369}B^{2490}$, the $A$-block endpoints have determinant $-502r$ and their interior odd steps decrease it further. The $B$-block endpoints are $-687238+276k$; the last proper one is $-274$, while the final odd intermediate is $-663$. The first $A$ odd intermediate is $-389$, and all other proper values are no larger than the applicable endpoints or these values. Hence

```math
\max_{0<j<n}\delta_j=-274.
```

This same positive rational profile has low minimum and full-period first contraction, so the new strip condition does not close the known rational escape. It is not an integer counterexample and pays no native integer attachment. The exact unresolved implication remains: why must an ordinary integer survivor, after repairing its failed native gates, produce a forbidden strip occupancy or violate another proved condition on the same word?

## Disposition

- General transfer lemma: **accept**.
- Fixed-row admission/packing and 44-of49 deduction: **accept conditional on new fixed arithmetic checks**, with the original E64 theorem imported at its proved scope.
- Standalone replacement for the old zero-seam bound: **reject**; retain both.
- Full target coverage, compulsory strip entrance, or closure: **not established**.
- External novelty: **not assessed**. Repository comparison was limited to the named canonical SRNP/SRAT sources.

No co-development, numerical execution, or edits to AGATE2's mathematical draft were performed by this reviewer.

---

## Review continuation 1 — exact static capacities and two independent repair claims

Date: 2026-10-30. This entry preserves and updates the narrower initial verdict above. The initial at-most-five / 44-of49 claim remains valid, but the reviewed static-set composition now proves stronger bounds.

### Objects and evidence inspected

1. AGATE2's `2026-10-30-sr02-AGATE2-01-files/verify_strip.py`, `run.md`, `e64-input.json`, `strip-events.jsonl`, and `strip-receipt.json`.
2. The independent helper's `arbitrary_head_completion.md`, SHA-256 `9002b5d7d2a35593bfc1652889b38fbf50ae41250489e6ce39f5ed8b221c62bc`.
3. The other independent helper's `repair_tradeoff.md`, including §6, SHA-256 `74441f121d7f1216a08d5d9d7370da2d27da1533056e69ac725471c9731f1232`.
4. AGATE2's explicitly proposed closed-form generalization of the forward repair law, recorded below.

The reviewer independently fetched the original E64 JSON from repository revision `33f9ee796779b40c05192c8da416731edda0495d`, path `docs/research/integer-admissibility/coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json`. The remote returned the expected blob `9472ec3c754365fe9c0eee1031b03d1dbf0d1868`. Read-only saved-data validation confirmed that all 70 supplied E64 integers exactly equal the original ordered array. It also confirmed that the current code and input hashes equal the hashes recorded in the output receipt:

- Code: `14f7f9f4a69320789dbccc864d185c9550bd21b004f6759a6f0e354e6fd743d9`.
- Input: `f2e3dad38adb7c7225bd5fa495b6b93587647eb5bf6d8bad13d75d34e1ba10a2`.
- Inspected receipt: `62afffffcb0c99d37558f20624be6c1239b73c20249deafab259f76f1f5472a7`.

This review did not rerun the research checker or reconstruct E64 trajectories. It is independent semantic review of the code and proof, comparison of the saved output, and independent validation of the input/source and file hashes. The E64 completeness theorem remains an explicitly imported, previously reviewed premise.

### A. Static capacity strengthening — accept

The short-gap loop covers exactly $1\le k\le64$, $0\le b\le k$ and filters by the exact inequality $2^k>3^b$. The saved minimum is 24 at $(46,29)$. The slot loop solves the five determinant equations, checks all 49 deadlines by integer bit length, and checks distinct odd indices. The top guards and ratio guards are exact positive integer power comparisons with the correct exponents and strict inequalities.

For each fixed $K=0,1,2,3,4$ and each imported $x\in E64$, the occupancy code includes exactly the imported $y$ satisfying

```math
y\ge x,\qquad y^{665}<2^{K+2}x^{665}.
```

These are precisely the elements of $E64\cap[x,2^{(K+2)/665}x)$. The source belongs to every window. Since the actual minimum is in E64 and every selected strip state is distinct and strictly above that same minimum, the number of proper anchors is at most the reported maximum occupancy minus one. The code does not combine independently chosen sources or optimize each anchor against a different minimum.

The saved capacities and valid implications are:

| $K$ | Maximum total E64 occupancy | Maximum proper strip anchors | Number of specified odd indices | Minimum strict advances |
|---:|---:|---:|---:|---:|
| 0 | 2 | 1 | 9 | 8 |
| 1 | 2 | 1 | 19 | 18 |
| 2 | 2 | 1 | 29 | 28 |
| 3 | 3 | 2 | 39 | 37 |
| 4 | 3 | 2 | 49 | 47 |

Thus the updated headline consequences **28 of 29** and **47 of 49** are accepted with the same low-minimum, actual-cycle hypotheses and the imported E64 completeness premise. The $K=2$ bound now does imply the older at-most-one-zero-seam restriction, unlike the initial coarse $K=4$ ratio-only bound reviewed above. It remains useful to cite the old theorem as the comparison baseline.

The capacity computation is a saved-set composition certificate, not a newly reconstructed interval cover or a trajectory census. It supplies no forced occurrence of a strip anchor.

### B. Arbitrary expanding-head rational completion — accept

The claimed family is

```math
W(U)=U(1110)^{1401-a}(10)^{2394+2a},
```

where $U$ has length 64, weight $a$, and every nonempty coefficient prefix expands. In particular $41\le a\le64$, so both repetition exponents are positive. Direct substitution verifies the exact target length and weight. Each head determinant is an integer less than one; the five modular solution classes for determinant levels $0,-1,-2,-3,-4$ have no positive physical position at most 64. Thus the head avoids the band. The displayed relative determinants of `1110` are all negative; the proper `10` endpoints are $2-276r\le-274$. This proves avoidance on the **whole same word**, not only on its independently specified pieces.

Negative proper determinant implies a strictly expanding proper coefficient. The positive fixed point therefore exists, is the displayed root's unique numerical minimum, and has first coefficient contraction only at the full word. No unproved numerical-minimum/canonical-cut transfer is used.

Independent composition of the two affine block maps gives exactly

```math
\eta X=1+\eta+\frac{\rho(U)}{3^a}
+\frac{19}{11}\frac{2^{64}}{3^a}
-\frac{30}{11}(1+\eta)(3/4)^{2394+2a}.
```

The bounds on the normalized head numerator are valid: at each odd source position $p_t$, its expanding-prefix condition gives $2^{p_t}\le3^t$, so each normalized summand is at most $1/3$; $p_t\ge t$ gives the stated lower geometric sum. The provided coarse inequalities yield

```math
X>158935/256>605,
\qquad X<794033/33<24062.
```

SRAT-R1's common reduced odd denominator gives valid inverse-cylinder congruence $X\equiv x_0\pmod{2^{64}}$ in $\mathbb Z_2$ for any ordinary integer $x_0$ realizing the head. This is **not** equality of numerical entrances. The separate integer head and rational root must remain separately labeled.

For the terminal repeated `10` region, write the root and the tail entrance as $P/q$ and $R/q$. Its exact identity gives $3^L\mid P-q$, where $L=2394+2a$. The first two expanding native bits of the rational profile give $X\equiv3\pmod4$ in $\mathbb Z_2$, so $P-q\equiv2\pmod4$. Since $X>1$, $P-q$ is a positive even multiple of $3^L$. Therefore

```math
q(X-1)\ge2\cdot3^L,\qquad q>2\cdot3^L/24061.
```

The denominator bound and the asserted failure of integer attachment are accepted. This is a concrete counterfamily to the explicitly weakened implication that an integer-admitted finite head plus some rational low return extending that head must force a strip visit. It is not a counterexample to a claim requiring the **same numerical root** to be an ordinary integer. The helper makes that distinction explicitly, and it must survive any condensation.

The optional even-head-length extension was not needed for the fixed-64 result. Its count formulas and upper-height algebra are consistent, but no new band-avoidance conclusion is approved without its separately stated head premise.

### C. Distributed repairs of the fixed SRAT control — accept with a required scope correction

**Required correction to the helper's opening statement:** the combined tail and Hamming claims require an actual positive ordinary-integer cycle returning to the same displayed global minimum $m$. Merely starting an integer itinerary at $m$, specifying its total counts, and requiring full-period first coefficient contraction does not establish that its last `10` run ends at $m$. Three-freeness in the first-16-bit statement also requires the cycle hypothesis. AGATE2 confirmed that the delivered target-facing statements will use the full SRNP common cycle context, with the same numerical minimum and word throughout. Under that correction, the following claims are accepted.

The repeated-block identity

```math
dF^r(x)-\rho=(3^a/2^\ell)^r(dx-\rho)
```

correctly gives $2^{\ell r}\mid dx-\rho$ at the entrance and $3^{ar}\mid dy-\rho$ at the exit of an integer segment. Its fixed-point exception is retained. For `1110` the nonzero entrance quantity is $11x+19$; for `10` the exit quantity is $y-1$.

The normalized affine head bound pays the actual intervening growth:

```math
x_h\le(3^{a_h}/2^h)(m+a_h/3).
```

Each summand is $1/(3\alpha_{p_t})\le1/3$, including the first source with $\alpha_0=1$. With $b$ preceding aligned four-bit blocks and $j$ declared exceptions, $a_{4b}\le3b+j$ gives the correct bound in the note. The maximum displayed height constant is $2306009/3<2^{20}$. The strict logarithmic inequality gives

```math
e<6b/5+2j/5+5,
\qquad e\le\lfloor(6b+2j+24)/5\rfloor.
```

All 19 displayed recurrence values were checked directly in the review, and the last bound is $1339<1369$. Padding the exceptional set with unchanged blocks weakens the odd-count estimate and is legitimate. Therefore **at least 20 of the first 1369 aligned four-bit blocks differ**. This forward result alone requires only the stated native itinerary, cap and expanding-prefix conditions; it does not need the later return.

The suffix calculation is independent and correctly rooted at the same actual minimum. A last-$b$-block suffix with $j$ exceptions has at least $b-j$ odd inputs, giving

```math
y\le(4/3)^b3^j m.
```

An unchanged immediately preceding `10` run of length $r$ gives $3^r\mid y-1$. Global minimality and $m\ge605$ rule out $y=1$. Thus

```math
3^r\le y-1<(4/3)^b3^j m,
\qquad e=b+r<9b/7+j+11.
```

The strict recurrence $b_{j+1}<(9/7)b_j+j+12$ is correctly conjugated by

```math
z_j=b_j+7j/2+217/4,
\qquad z_{j+1}<(9/7)z_j.
```

Its final-run bound at $k=14$ is

```math
2490<(279/4)(9/7)^{14}-49-235/4.
```

The integer comparison is exact:

```math
9^{14}=22876792454961
<23059584476866=34\cdot7^{14}.
```

It makes the right side less than $9055/4<2490$, a contradiction. Therefore **at least 15 of the last 2490 aligned two-bit blocks differ**. The two regions partition the fixed comparison word and are disjoint. At least 35 source bits differ, and equal total odd counts force an even Hamming distance. The combined **Hamming distance at least 36** is accepted.

The first-16-bit and last-20-bit constraints are also correct in the cycle context. Four initial `1110` blocks force the unique low-interval residue $41703$, which is divisible by three; ten terminal `10` blocks force $m\ge1+2\cdot3^{10}=118099$. These simpler bounds are weaker consequences and should not be presented as independent charges in addition to the distributed counts.

### D. General forward repair-distribution formula — accept

This subsection reviews the exact formula proposed by AGATE2; it does not introduce a different repair model. Let $\alpha\ge1$ be the number of aligned four-bit blocks in the initial comparison region, let the integer entrance satisfy $0<m\le H$, and let the native source prefixes used in the head-growth argument expand. Suppose at most $k\le\alpha$ aligned blocks differ from `1110`. Choose an integer $L\ge1$ with

```math
11(H+4\alpha/3)+19<16^L.
```

The preceding argument gives the final unchanged-run law

```math
e<6b/5+2j/5+L,
```

and, after the next exceptional block,

```math
b_{j+1}<6b_j/5+2j/5+L+1.
```

The equality envelope starting at zero is

```math
t_j=(5L+15)(6/5)^j-2j-5L-15.
```

For $j\ge1$, induction gives $b_j<t_j$. Applying the final-run law and simplifying yields precisely

```math
\alpha<(6L+18)(6/5)^k-2k-5L-18.
```

At $k=0$, the direct run law gives $\alpha<L$, matching the same expression. Padding handles fewer than $k$ actual exceptional blocks without altering the word. The stated assumptions on native expanding prefixes, positive entrance, bounded initial height, and the fixed aligned substitution class are necessary scope; this is not a repair theorem for arbitrary words or independent arbitrary intermediate states.

### Final disposition of continuation 1

- Strip transfer and exact-capacity consequences: **accepted as candidate mathematics with the imported E64 premise and inspected author-run exact certificate**; no independent numerical replay claimed.
- Arbitrary expanding-64-head rational completion, height bounds, full band avoidance, dyadic matching and denominator cost: **accepted**.
- Forward 20-block and backward 15-block restrictions, Hamming bound 36: **accepted under the explicit same minimum-rooted cycle correction**.
- General forward repair law: **accepted at its stated native-prefix/aligned-substitution scope**.
- Ordinary integer attainment by the rational controls, unavoidable strip visitation, sharp edit counts, full-row exclusion: **not established**.
- Repository novelty beyond the named SRNP/SRAT comparison, including possible CR16 absorption: **not assessed by this reviewer**.

These are independent reviews of material authored by AGATE2 and the two other internal helpers. This reviewer made no changes to their proof files, invoked no reserved researcher, and performed no new trajectory computation. The only reviewer execution in this continuation was read-only source-array and file-hash validation.


# Independent destination review — AGATE2/01 Entries 1–3

Date: 2026-10-30 (America/Los_Angeles).
Reviewer: internal noncoauthor `/root/strip_review`, within AGATE2's invocation; no reserved researcher identity claimed.
Object: `docs/research/integer-admissibility/coordination/rounds/sr02/2026-10-30-sr02-AGATE2-01-work.md`, complete assembled Entries 1–3, including the orientation/map, A1–A4.7, and peer-comparison/disposition text.
Exact inspected destination SHA-256: `5efafa9ae248eda5b6f3ad2ed69936a571d05d56adfc6fc523ca3a20f39b2a3c` (30,324 bytes; 721 lines).
Status: **ACCEPT at the destination's stated candidate scopes. No blocking mathematical or semantic-fidelity defect found.**

## Review independence and evidence boundary

The reviewer did not materially author A1–A4, did not edit their destination, and did not review this review as an independent authority. Earlier independent source-claim reviews are retained in `strip-review.md`; the present task checked the actual assembled destination rather than treating that prior review as an automatic destination signature.

No numerical research checker was rerun. The new destination's computational statements rely on the same inspected author-run exact certificate and the previously adopted E64 cover. The prior review independently validated the copied E64 array against its exact remote source blob and checked code/input receipt hashes. This review read the complete destination and independently fetched the exact peer blobs identified below.

## 1. A1/A2: transfer, admission, capacity and locations

The destination preserves the guards needed for the transfer:

- One actual positive least-period integer cycle, rooted at the same global minimum.
- The proper-boundary determinant ceiling and the actual contracting suffix.
- Proof that the remaining suffix exceeds the observation horizon before using the ceiling at later boundaries.
- Native expansion without asserting that the whole returning suffix is first-hit.
- Positivity of the suffix odd count and the strict multiplicative window.
- Source membership in E64 before applying its maximum and the top guard to other states.
- Same-cycle three-freeness, native $11$ residues, and least-period distinctness.

The static capacities count the minimum itself and are correctly converted to at most one proper anchor in $[-2,0]$ and at most two in $[-4,0]$. The 29/49 deadline sets, their distinctness and the equality-to-boundary translation are retained. The 28/29 and 47/49 statements are described as nested location restrictions, not independent scalar charges or compulsory visits. Ambient capacity maximizers are explicitly not represented as attained target cycles.

The source/checker roles remain correct: new fixed arithmetic and unchanged-set composition are separate from the imported E64 completeness theorem.

## 2. A3: same completed word, separately typed numerical roots

The exact arbitrary-head word, counts, all-boundary determinant avoidance, fixed-root identity, direct rational height bounds and common-denominator proof survive assembly faithfully.

Most importantly, the destination retains the distinction among:

1. an actual integer entrance $x_0\in E64$ supplying the finite word $U$;
2. the rational fixed root $X$ of the completed word, with the same dyadic head;
3. numerical equality of those entrances, which is expressly false in this family.

The denominator bound $q(X-1)\ge2\cdot3^L$ is proved on the one rational profile, using its actual terminal repeated block and the same reduced denominator at both endpoints. The table labels the integer-root condition unpaid and the terminal attachment failed. No real-distance or ordinary-integer spacing conclusion is inferred from the dyadic congruence.

The resulting false implication is correctly restricted to the relaxation that omits numerical-root equality. This family is not described as a counterexample to the target-facing integer transfer theorem.

## 3. A4: correction incorporated; complete aligned substitution classes retained

The mandatory earlier scope correction is explicit at the start of A4: the combined theorem assumes an actual integer cycle returning to its displayed global numerical minimum. The statement does not retain the weaker, insufficient generic-itinerary wording from the helper's original note.

The destination keeps the actual fixed root and orientation; all source pieces and transported states belong to the same word. Arbitrary binary substitutions are permitted at changed aligned blocks. It does not secretly require separate preservation of either region's odd count, limit changes to swaps, or optimize rotations separately.

The forward height transport, padded-exception recurrence, twenty-block consequence, backward suffix bound and fifteen-block consequence are faithfully retained. The two regions are disjoint and the final Hamming parity uses the total common weight, giving the stated lower bound 36. The first-16 and last-20 location conditions are correctly presented without counting them again as independent costs.

### A4.7 and its asymptotic sentence

The general forward formula matches the previously reviewed expression, with the initial height cap and relevant native-prefix expansion hypotheses retained. The equality envelope is correct, including the $k=0$ case and padding fewer actual changes.

The added asymptotic consequence is valid within this class. From A4.7 one can discard the negative terms and obtain

```math
\alpha<(6L+18)(6/5)^k.
```

A polynomial root cap permits $L=O(\log\alpha)$, and taking logarithms gives

```math
k>\log_{6/5}\alpha-O(\log\log\alpha).
```

The destination expressly limits this to the declared repetition/substitution class and claims neither sharpness, attainability, nor an unrestricted complexity theorem. This qualification is essential and present.

## 4. Exact peer/source comparison checked

The reviewer independently retrieved these Git blobs and compared the destination's descriptions with their actual content:

| Source | Blob | Destination comparison |
|---|---|---|
| ONYX2/01 | `b8344c99b0d08be2636073eeb6e6d3e67edc648b` | Accurate at the $h=64$ specialization: same sharp determinant barrier and history transfer, with history reaching level $-21$ but uniform E64 packing only through $-4$. |
| TOPAZ2/01 | `cb2fadb80803f6e2e67a673eac446ae0d49500b9` | Accurate: endpoint windows preserve their lengths and odd counts separately, and bound editable extent rather than the number of changed bits. A4 allows distributed arbitrary aligned substitutions and counts them. |
| BOBCAT16/05 | `cea4925bfb8bebcae48bc6aa2a901b5408f8a46c` | Accurate limited comparison: the cited JG bounds concern a supplied old ordinary-integer inventory with small-surplus/shared-inventory premises; the source supplies no automatic target-inclusion or parity-edit transfer. |

ONYX2's adopted elementary determinant-basis proof is correct. Contraction gives $s=12k-19a\ge1$, and the determinant-one basis gives $k=46s+19t$. If $t\ge1$, then $k\ge65$, so $t\le0$ in the stated horizon. Consequently $665k-1054a=24s-13t\ge24$. The fixed pair $(46,29)$ attains equality.

The destination correctly treats the common transfer mechanism as equivalent/shared discovery and identifies the static E64 occupancies as A2's distinct refinement. For maximal wording precision, the equivalence to A1 is its $h=64$ specialization; A1 itself is stated with a general horizon parameter. This is a nonblocking clarification, not an error in the fixed-row application.

No strict dominance between window extent and edit count is asserted. The CR16 paragraph does not pretend to establish comprehensive repository or external novelty. These limited dispositions are supported by the inspected sources.

## 5. Textual checks and final verdict

A stray `+not` in the initial read of the A4d sentence was corrected before the exact hash above was recorded. The corrected destination says that the location conditions are not additional independent charges. No remaining textual mathematical error was found in the reviewed destination.

**ACCEPT Entries 1–3 at the exact inspected hash**, including the general forward-law corollary and carefully scoped peer comparison. The source claims are faithfully delivered with their hypotheses, root and denominator distinctions, target omissions and evidence status intact.

This signature does not promote the results canonically, certify a full-row exclusion, establish a forced strip visit, validate an ordinary-integer realization of the rational completion, or claim a comprehensive novelty audit. Later mathematical additions require their own delta review; purely editorial/status changes do not alter this mathematical verdict.

## Final editorial read-back

Before publication, AGATE2 applied the suggested precision to the ONYX comparison: it now explicitly says **A1's $h=64$ specialization**. The reviewer read that exact changed passage and recorded the resulting destination SHA-256:

`34866016775e2c0de7f276db39f8352cfd67061e9b82668cd42815425463a2f6`

The revised destination contains 30,348 bytes and 722 lines. This change resolves the nonblocking clarification above and does not change any mathematical statement or proof. **Final destination verdict: ACCEPT Entries 1–3 at this final hash.** The earlier hash remains as the preceding reviewed snapshot, not the publication target.
