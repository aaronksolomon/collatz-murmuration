# H15B1 independent review — infinite fixed-depth moment family

Date: 2026-10-19 UTC.

Reviewer: H15B1, internal analytic reviewer and noncoauthor of the upper-convergent word family and the bounded integer moment correction. Earlier source-delta auditing and the separate native-alias contribution are not authorship of this candidate. H15B1 made no edit to the candidate or any remote file.

## 1. Exact review object and verdict

The reviewed object is the complete revised candidate:

`/workspace/scratch/0c542c9e4156/h15_moment_family_candidate.md`

| Identifier | Exact value |
|---|---|
| File length | 12934 bytes |
| SHA256 | `6ba0cd5a344df816e58ed6cbb3052ba9ff6fffa4e3005af28fbb2f3ec87808e2` |
| Git blob | `e013eca6baa9c2d43561501e91a2f6bbdf16ff8f` |

All identifiers were checked directly against the candidate bytes. The earlier 12577-byte draft is not the acceptance object. Its period-notation collision has been corrected to $\Lambda_a$, its size threshold has been strengthened to $u>36B_a$, and its endpoint statement now expressly distinguishes vector-specific endpoint failure from the unproved statement $D\nmid\rho(e)$.

**Verdict: ACCEPT the complete revised candidate within its declared original-indexed singleton and per-center past-history domain. No mathematical correction remains required.**

For every fixed positive integer past depth $a$ and fixed basin threshold $Q\ge1$, the proof supplies infinitely many primitive canonical legal words and two entire ordinary-integer source vectors. Each vector pays all assigned singleton native histories, all incoming depth-$a$ residues, the exact first moment, all stated physical caps and basin inequalities, and the sharper root cap at every assigned or reconstructed occurrence with phase label zero. Their product ratios lie strictly on opposite sides of one.

The accepted theorem does not identify reconstructed past interiors at shared original phases, establish global distinctness, supply product-one attainment, prove nonintegrality of the word's rational root, or produce or exclude a nontrivial integer cycle. This is independent semantic acceptance of a scoped candidate, not canonical adoption.

## 2. Infinite supply and canonical word audit

The irrationality argument for $\alpha=\log_2 3$ and $\beta=(\alpha-1)/3$ is valid. A rational logarithm would contradict unique prime factorization. Infinite continued fractions give infinitely many upper convergents with unbounded denominators, reduced numerator-denominator pairs, and

```math
0<\frac{s}{u}-\beta<\frac1{u^2}.
```

The standard alternating-convergent argument stated in the candidate is sufficient. No special partial-quotient bound, prime supply, or subsequence with unusually small approximation constant is used.

The elementary bounds $3/2<\alpha<8/5$ give $1/6<\beta<1/5$. For $u\ge3$, the upper error bound keeps $s/u<1/5+1/9<1/3$. Thus $s/u\in(1/6,1/3)$, and for $m=u-s$ one indeed has $2s<m<5s$.

The binary lower mechanical increments of slope $s/u$ are zero or one, so the displayed word has exactly $s$ exponent-four positions and $m$ exponent-one positions. Its cumulative exponents and original physical heights satisfy

```math
E_j=j+3\lfloor js/u\rfloor,
\qquad
L_j=\lfloor3\{js/u\}\rfloor\in\{0,1,2\}.
```

This proves the claimed canonical legality at phase zero. The maximum-walk rooting is also apparent from $E_j-jn/u=-3\{js/u\}\le0$; it is not a claim that phase zero is a numerical minimum of an assigned source vector.

A proper cyclic repetition would make its repetition factor divide both $u$ and the count $s$ of exponent-four positions. Reducedness excludes it. The word is primitive, its actual exponent-gap gcd is three, and $\gcd(u,n)=\gcd(u,3)\in\{1,3\}$. Finally

```math
n=u+3s,
\qquad 0<n-u\log_2 3<3/u,
\qquad u<n<2u.
```

These conclusions do not select an infinite coprime-row subfamily, prime determinants, the stronger detuning constant $1/u$, or the additional BISON absorbed-word gate.

## 3. Rational-reference lower bounds and cap room

I checked both the rotated mechanical numerator argument and the comparison to the actual word.

For the mechanical profile $Z_i$, every rotated prefix exponent is $m_j$ or $m_j+1$. Therefore $M\le Z_i<2M$. In the numerator for $2M-Z_i$, every term is nonnegative and the zero-prefix term is exactly $3^{u-1}$, so

```math
2M-Z_i\ge\frac{3^{u-1}}D.
```

At the original root, $E_j=m_j-L_j$ and $0\le L_j\le2$ give $M/4\le R_0\le M$. The normalized actual recurrence has forcing $2^{-L_i}\in[1/4,1]$. Comparison with the mechanical recurrence, beginning at phase zero, consequently gives

```math
\frac{Z_i}{4}\le2^{-L_i}R_i\le Z_i,
\qquad
R_i\ge M/4,
\qquad U_i-R_i\ge\frac{3^{u-1}}D.
```

The conversion into explicit growing margins is correct. Each term of $\rho_{\mathrm{mech}}$ is at least $3^u/6$, so $\rho_{\mathrm{mech}}\ge(u/6)3^u$. Also $D=3^u(2^\eta-1)$ and $2^\eta-1\le\eta<3/u$, since $0<\eta<3/u\le1$. Hence

```math
M>u^2/18,
\qquad \min_i R_i>u^2/72,
\qquad \min_i(U_i-R_i)>u/9.
```

The sharper original-root margin is also justified. Some $L_j$ is positive, since otherwise the actual word would be mechanical and could not contain exponent four. At such a term,

```math
2^{m_j}-2^{E_j}\ge2^{m_j-1}\ge3^j/4.
```

That one term contributes at least $3^{u-1}/4$ to the root numerator difference, yielding

```math
M-R_0\ge\frac{3^{u-1}}{4D}>u/36.
```

No ordinary root integrality is used in any of these comparisons.

## 4. Native CRT compatibility and the exact moment lattice

The outgoing native singleton congruence is modulo $2P_i$, with $P_i\in\{2,16\}$. Its unique residue is odd. The incoming original depth-$a$ congruence is modulo $3^a$, coprime to $2P_i$. Thus there is one complete class $\mathcal C_i$ of period

```math
T_i=2P_i3^a=\Lambda_aP_i,
\qquad \Lambda_a=2\cdot3^a.
```

For positive selected centers, the incoming congruence pays a complete positive native past. Appending the outgoing actual step and dropping the oldest edge yields a true past of length $a$ at the outgoing terminal, with exactly the chronological word ending at phase $i+1$. Therefore that terminal and the next assigned source lie in the same past class. Both are odd, so

```math
z_i-x_{i+1}\in\Lambda_a\mathbb Z.
```

Cyclic summation gives $\mathcal M(x)\in\Lambda_a\mathbb Z$. This verifies the key divisibility that makes the later correction target an integer. It does not require the predecessor of one selected source to be the separately assigned preceding source. Positive selections are available under the independent size bounds in section 6; no circular integrality assumption is needed.

Because $a\ge1$, all assigned sources have a true incoming native step and are three-units. Every outgoing terminal is a three-unit for the same elementary reason. The oldest reconstructed past source has no extra incoming step in the declared window and is correctly exempted from a three-unit claim.

## 5. Independent check of the bounded integer correction

For each sign, the nearest class member strictly on that side of $R_i$ exists, with distance $0<\theta_i\le T_i$. If $R_i$ itself is a class member, choosing the next one on that side gives distance exactly $T_i$ and preserves the strictness required by the product argument.

The candidate's normalized moment calculation is exact:

```math
\frac{\mathcal M(x^{(0)})}{\Lambda_a}
=\sigma\sum_i(3-P_i)\frac{\theta_i}{T_i}.
```

Therefore $b=-\sigma\mathcal M(x^{(0)})/\Lambda_a$ is an integer in $[-m,13s]$. The two normalized weights are precisely $1$ and $-13$.

Moving farther on the same chosen side by $k_iT_i$ changes the normalized moment by $\sigma(3-P_i)k_i$. The aggregate equation is consequently

```math
K_+-13K_-=b.
```

Both constructive branches fit the stated capacities:

- For $b\ge0$, $K_+=b\le13s<13m$ and $K_-=0$.
- For $b<0$, $K_-=\lceil-b/13\rceil\le s$ because $-b\le m<13s$. Then $K_+=b+13K_-\in\{0,\ldots,12\}\subseteq[0,13m]$.

Every integer aggregate between zero and thirteen times the number of positions can be distributed with each individual $k_i\in\{0,\ldots,13\}$. Thus the proof constructs actual integer source coordinates, not a real convex combination or merely a necessary gcd condition.

The original residues remain intact, all movements preserve their strict displacement side, the moment becomes exactly zero, and

```math
0<\sigma(x_i-R_i)\le14T_i\le448\cdot3^a=C_a.
```

This is a valid bounded-capacity construction for the unequal native moment weights. It does not assume the signed-unit common-step optimum of AOP-R60 without paying a refinement.

## 6. Full stated local-history caps, basin and root bounds

Let $B_a=448\cdot16^a=C_a(16/3)^a$. A reconstructed predecessor $j\le a$ steps before a selected center differs from the corresponding original rational reference by

```math
\frac{2^{E^-_j}}{3^j}(x_i-R_i).
```

Since each exponent is at most four, its absolute value is at most $B_a$. The incoming full congruence makes the oldest start integral and odd. The reference lower bound then makes it positive and greater than $Q$. The full-endpoint native converse gives every integral odd intermediate state and every exact prescribed valuation; the same perturbation formula bounds all of them at their original phase labels.

The outgoing terminal has perturbation $(3/P_i)(x_i-R_i)$, of absolute value at most $(3/2)C_a<B_a$. The assigned sources have the smaller bound $C_a$.

The revised thresholds

```math
u>36B_a,
\qquad u^2/72>Q+B_a
```

therefore imply all of the following simultaneously:

- Every stated source, past state and outgoing terminal is greater than $Q$.
- Every such occurrence is strictly below its original physical cap, because $U_i-R_i>u/9>B_a$.
- Every such occurrence labeled phase zero is strictly below $M$, because $M-R_0>u/36>B_a$.
- The past-plus-singleton window is proper, since these thresholds also give $a+1<u$.

For fixed $a,Q$, these are finite lower bounds on $u$, so infinitely many of the selected convergent denominators satisfy them. This proves the large-basin quantifiers and the claimed root strengthening without assuming additional continued-fraction supply.

Each reconstructed past is one genuine history. Different reconstructed pasts are not proved to agree where their original phase labels overlap. Even at phase zero, all such values fitting below $M$ does not make them the same ordinary integer. This is the exact unshared-interior limitation retained in the theorem.

## 7. Product signs, endpoint failure and remaining gates

For $v>0$, each factor $f_i(v)=(3v+1)/(P_iv)$ is strictly decreasing. The rational profile is cyclic, so its product is one. Every corrected coordinate remains strictly below or strictly above its own reference according to the common chosen sign. Hence

```math
\Pi(x^-)>1>\Pi(x^+),
\qquad \mathcal M(x^-)=\mathcal M(x^+)=0.
```

The common displacement sign is relative to $R_i$, not a one-sign assumption on the original seam defects. If $\delta_i=x_i-R_i$, those defects are $(3/P_i)\delta_i-\delta_{i+1}$ and may have both signs. Thus this construction does not contradict ORCA GL3's different one-sign seam criterion.

Since $x_0^\sigma\ne R_0$, neither constructed vector pays the original full rooted endpoint. This does not prove $D\nmid\rho(e)$ for the word itself. The candidate now states that distinction explicitly.

Product failure rules out complete indexed joining for each constructed vector. The theorem supplies no global distinctness or complete join-count classification. It also supplies no exact product-one point between the two integer vectors, no shared global collection of all reconstructed past interiors, and no nontrivial closed trajectory. Both-scalar attainment remains outside the construction.

## 8. Strongest-prior comparison checked directly

| Comparator | Verified relation to this candidate |
|---|---|
| AOP-R60.B.1–3, source blob `7726e50008a7e30f054a41757f4dc0953fee2a10` | Native progressions, paid residue refinements, integer moment weights and the product factors are existing machinery. The candidate explicitly constructs a bounded unequal-weight moment solution on its chosen family; it does not add a conserved resource or infer nonemptiness from gcd divisibility alone. |
| BISON15/04 §§1–2, 4–5, source blob `7a04f665677b60f7593d7e53af2c0bb3e77a4f9d` | The opposite-side collar mechanism and quantitative mechanical margin are already there. Its displayed sign witnesses do not pay moment or original receiver past-PIN admission. The candidate adds those stated gates on its own independently supplied family, while not retaining BISON's additional small-$C_q$ absorbed-word condition or its stronger negative-side distinctness/long-block conclusions. It is not an unconditional supersession of BISON's domain. |
| BOBCAT15/02 Checkpoint 3 PINSIEVE1, source blob `d789480dc76902232d76515d0efe4151d01c9626` | A finite original-indexed native/past/cap moment witness failing product already exists. The candidate correctly claims the infinite large-basin, arbitrary fixed-depth extension of that phenomenon on a different family, with both strict product signs. |
| PUMA15/03 LOC3, source blob `8d01bbfa335a8fd2d478cf70d6dbb02783bc1d40` | LOC3 uses one genuinely shared complete native history throughout a bounded cluster, with consistent overlaps and local distinctness/three-units. The candidate globally assigns all centers and pays the moment, but does not share their reconstructed past interiors. Neither domain is silently substituted for the other. |
| H15-AFF and H15-CB | These fixed-small-block architectural classifications do not supply this growing-number-of-singletons construction. The new family still deliberately fails product equality. |

The BISON and PUMA mirrors were read directly and their canonical Git blobs checked after removal of the known extra final LF. No proof of the present family depends on accepting BISON15/03's separate family construction. No claim of external priority or general novelty was reviewed or is made by this receipt.

## 9. Review method and final disposition

The audit used independent analytic derivations, direct mathematical source reading, and document byte/hash checks. It used no numerical search or experiment, no Lean, no external model call, no installation, and no remote write. The candidate remains unmodified by this reviewer.

The revised exact candidate is accepted with all quantifiers and scope restrictions above. A later renumbered append requires a delta check against this object; this receipt does not silently accept new mathematics added during that transfer.

# H15B1 independent assembled-delta review — H15-COMP2 and H15-MOM

Date: 2026-10-19 UTC.

Reviewer: H15B1, internal analytic reviewer. This is independent review of the assembled guard comparison and of the moment-family construction and source comparison. H15B1 is a noncoauthor of the upper-convergent family and its bounded integer moment correction. H15B1's earlier contribution to the separate native-alias analysis is not offered as the sole independent acceptance of H15-NR1/CAP1/PIN1. No owned HERON text or remote file was edited by this reviewer.

## 1. Exact object and verdict

The assembled object reviewed is:

`/workspace/scratch/0c542c9e4156/Collatz_Project/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-HERON15-01-work.md`

| Identifier | Exact value |
|---|---|
| Full file length | 95655 bytes |
| Full SHA256 | `6b646c70ca217ad7606c9a235696e0dffe8195a000d3ae55ed7eaccf4583762e` |
| Full Git blob | `bbbe19b081ecde06ad78fcffd087f2d88c939368` |
| Sections 14–15 append, zero-based start offset | 64043 |
| Append length | 31612 bytes |
| Append SHA256 | `fce62dcafae9620a7ee2ce962a06b7e4a88563f8d974c9d71b5e7c483ab717bc` |
| Section 14.2, zero-based start offset | 67707 |
| Section 14.2 length, stopping immediately before the 14.3 heading | 2623 bytes |
| Section 14.2 SHA256 | `e9fda8f3f10df41296a8a0981511ce87b1d01f24733ea7326b0c8ff5caea07ed` |
| Section 15, zero-based start offset | 77223 |
| Section 15 length, through end of file | 18432 bytes |
| Section 15 SHA256 | `b0c58799797a298de1b10ee98abc6be23b2ba5d64715c99b049635e33a0c1c13` |

All identifiers were checked directly from the actual assembled bytes. The append is exactly the contents of `h15_checkpoint4_append.md`. The byte at zero-based offset 64042 is the separating LF; the append begins at offset 64043, which is byte 64044 in one-based notation. This resolves the earlier one-byte start/length ambiguity without changing any mathematics.

**Verdict: ACCEPT section 14.2 H15-COMP2 and all of section 15, including its source-delta restrictions, at the exact object above. No mathematical repair remains required in this review scope.**

This receipt is not blanket acceptance of the other parts of section 14, of any later appendix, or of a differently hashed version. It is not canonical adoption or an external priority claim.

## 2. Preserved precursor acceptance and transfer

The original complete MOM acceptance remains frozen in:

`/workspace/scratch/0c542c9e4156/h15b1/moment-family-review.md`

Its length is 14661 bytes and its SHA256 is `b8316db26d8472c6ed3d117faa386e3b6662e413bb1ec787a15a70d3bed45c56`. It accepts the 12934-byte candidate at SHA256 `6ba0cd5a344df816e58ed6cbb3052ba9ff6fffa4e3005af28fbb2f3ec87808e2`, Git blob `e013eca6baa9c2d43561501e91a2f6bbdf16ff8f`.

I read the actual assembled section 15 and checked that its renamed H15-MOM labels, period notation $\Lambda_a=2\cdot3^a$, lattice proof and size thresholds preserve that accepted theorem. In particular, the strengthened condition $u>36B_a$ remains present and pays the root cap at **every** reconstructed or outgoing occurrence carrying original phase label zero. This is stronger than merely checking the assigned root $x_0$ and was already independently reviewed in the accepted precursor.

The transfer retains the complete argument: infinitely many reduced upper convergents to $(\log_2 3-1)/3$; primitive canonical $\{1,4\}$ words with physical heights in $\{0,1,2\}$; rational-reference and cap margins; the common future/past CRT class of period $\Lambda_aP_i$ at every original center; exact global moment divisibility by $\Lambda_a$; and the bounded integer correction with weights $1,-13$.

The moment correction still preserves the strict common sign of every reference displacement. It constructs ordinary integers on each side separately. It is neither interpolation between real witnesses nor an assertion that an integer moment fiber intersects the product-one fiber.

## 3. H15-COMP2: both implications and both strict local examples

I checked the assembled hierarchy on its declared nonempty local source/receiver population. Put $A=3^s$, $K=2^\Delta$, $C=U_v/2$ and $R=X_v^{\rm mech}/X_t^{\rm mech}$.

The mechanical segment has positive intercept, so $R>A/K$. The ENV condition $A\ge C\max(1,R)$ implies $A\ge C$ and $A/R\ge C$. Therefore $K>A/R\ge C$, proving

```math
A\ge C\max(1,R)\quad\Longrightarrow\quad\min(K,A)\ge C.
```

The actual segment exponent sum is $N=\Delta+L_t-L_v$. Thus $K\ge C=2^{L_v}M$ gives $2P=2^{N+1}\ge U_t$, and $A\ge C$ gives $2A\ge U_v$. Each positive capped native progression then has at most one rung. Nonemptiness supplies exactly one source rung and exactly one receiver rung. The paired least positive native residues already join, proving the second implication and the uniform local joining conclusion.

The nonemptiness qualifier is essential: empty progressions cannot be assigned count one. The text retains it. These are sufficient tests for uniform joining of all admitted local pairs; they are not necessary conditions for one selected pair to join.

The first strict separator is the already independently accepted H15-COMP1 example on $(u,n)=(27,44)$, with $67/9<M<8$ and the native prefix $11\to17\to13$. Here $\min(K,A)=\min(8,9)>M$, whereas the ENV condition requires $M\le67/9$. The assembled table correctly retains the omitted interior and root gates: $17$ is above its phase cap, and $11>M$.

For the added second separator, ORCA's original word is $e=(1,1,3)$, with $(u,n,D)=(3,5,5)$, mechanical profile $(23,37,29)/5$, and original heights $(0,0,1)$. On its phase $2\to0$ singleton, $A=3$, $P=8$, and the least positive native pair is $(13,5)$ because $3\cdot13+1=8\cdot5$. The caps are $U_2=92/5$ and $U_0=46/5$. Both least rungs occur, while the next source and receiver rungs are respectively $29$ and $11$, above their caps. Hence the exact occupied-rung criterion holds.

The coarse receiver condition fails because $46/5>6=2A$. ENV also fails: its mechanical ratio is $23/29<1$, so it requires the same false inequality $2A\ge U_0$. The example is genuinely native and locally occupied. It does not satisfy the sharper original-root bound, since $5>23/5$, and the next prescribed exponent one is false at $5$ because $3\cdot5+1=16$. These omissions are printed and prevent any transfer to the complete target.

Thus both inclusions in H15-COMP2 are strict on the stated local domain. The hierarchy is a consolidation of shared native and envelope results, with no new independent scalar or global hard-target separation.

## 4. Added false-join statement

For the singleton vector define its original indexed join defects by $d_i=z_i-x_{i+1}$. Cyclic reindexing gives

```math
\sum_i d_i=\sum_i(z_i-x_i)=0.
```

If every $d_i$ vanished, multiplying $z_i=x_{i+1}$ would give $\Pi=1$, contrary to the strict product inequalities already proved. Hence the defect vector is nonzero and has sum zero. It must contain both a positive and a negative entry. At least two indexed joins are therefore false.

No exact count, distinctness conclusion, or common-interior-history conclusion follows. The assembled statement makes none. Opposite seam-defect signs are compatible with all reference displacements having one common sign, because these are different quantities.

## 5. Quotient coordinates and the precise absorption branch

The actual gap gcd is three. In IAQH-R1 notation, $k=s$ and

```math
b_i=\lfloor(i+1)s/u\rfloor-\lfloor is/u\rfloor,
\qquad q_i=\lfloor is/u\rfloor.
```

Their cumulative sum is exactly $q_i$, so $H_i=q_i-\sum_{j<i}b_j=0$ and $C_q=0$. This is an exact computation on the displayed words, not an inferred bounded-height assertion. Their physical height remains $L_i=\lfloor3\{is/u\}\rfloor$, in agreement with IAQH's relation $L_i=r_i+3H_i$.

In IAQH-R2 notation, $Q_{\rm gap}=7$ and $C_{\rm gap}=\gcd(D,7)$. Since $n=u+3s$ and $2^3\equiv1\pmod7$,

```math
7\mid D
\iff 2^u\equiv3^u\pmod7
\iff (2\cdot3^{-1})^u\equiv1\pmod7
\iff 3^u\equiv1\pmod7
\iff 6\mid u.
```

The residue $3$ has order six modulo seven. Thus $R_{\rm gap}=1$ exactly when $6\mid u$; otherwise it equals seven. Infinite supply of the convergent denominators does not establish infinite supply in the residue class $6\mid u$. The text correctly leaves that further supply unclaimed and keeps these symbols distinct from the basin threshold and rational-reference states.

## 6. Existing eventual endpoint exclusion: all IAQH-R4.3 premises paid

The new source-exclusion paragraph is valid and materially restricts the role of this construction.

Suppose $D\mid\rho(e)$ for one of the displayed primitive words. The adopted full-endpoint criterion gives a positive odd integer cyclic profile with the actual prescribed exponents. A shorter least period would repeat the deterministic exponent itinerary, contradicting the proved word primitivity. The resulting profile is consequently an actual target of least odd period $u$ in IAQH's sense.

The other common hypotheses hold: $a=3$, $k=s>0$, $0<3s<u$, $n=u+3s$, $D>0$, and the given canonical cut. For $u\ge512$, IAQH-R4.3 with $C_q=0$ therefore gives

```math
u-1\le3\log_3 2+\log_3\bigl((1000/3)n^{14.3}\bigr)+1.
```

Since $n<2u$, its right side is $O(\log u)$, so it fails for all sufficiently large selected denominators. This proves eventual endpoint nonintegrality by an existing adopted theorem. Its physical injection depth is logarithmic; its quotient-mechanical factor count is at most depth plus one.

IAQH-R4 does not require the basin condition used later in IAQH-R5–R6, a separate lower-detuning assumption, coprimality of $(u,n)$, the branch $R_{\rm gap}=1$, or prime determinants. The imported polynomial mechanical-root bound is explicitly identified. No missing supply or cap premise has been smuggled into the application.

The precursor's statement that $x_0\ne\rho(e)/D$ does not by itself prove $D\nmid\rho(e)$ remains correct. Section 15.8 supplies the latter eventual conclusion by a separate canonical theorem; it does not reinterpret the earlier vector-specific proof. I accept this source-delta strengthening and its attribution as existing rejection, not a new HERON cycle exclusion.

## 7. Strongest-prior disposition

The relevant source pins were checked against the direct local mirrors, removing only their known extra terminal LF when reproducing canonical Git blob identifiers.

| Direct source | Canonical Git blob | Scope checked here |
|---|---|---|
| ORCA15/01 | `9d0ff2d54b051e5c3c43a0c67691c4fb7365eea2` | Sections 7.1–7.2, guard implication and strict native-rung example |
| IAQH results | `d1e5fbaded3d67573075620a1aa6aff64649ce6a` | Common context, R1/R2 coordinates, R4.3 actual-target injection bound |
| AOP integrality results | `7726e50008a7e30f054a41757f4dc0953fee2a10` | R53 reference-displacement masses and product monotonicity; existing R60 moment-fiber accounting |
| IAHS height-two results | `d145e31d753c730af493dec72ab7d0a69198e6a2` | R6/M10–M11, stronger adopted distinctness, attachment and moment witnesses on binary R2-good words |
| BISON15/06 | `fe63cd9076778093ccb69c27da26ae7fb1a16a73` | Exact moment and local native/root/cap/basin claims; missing all-phase incoming past and strict product-sign theorem; author-proved status |

The remaining BISON15/04, BOBCAT PINSIEVE1, PUMA LOC3 and AOP-R60 comparisons preserve the scopes already checked in the precursor receipt and earlier source audit. The assembled text properly says that the earlier BISON-dependent draft is superseded **as the selected deliverable**, with its bounded lattice correction reused. It expressly makes no mathematical inclusion claim between the two different word families.

IAHS-R6 is the relevant adopted global moment-attainment predecessor. It already supplies pairwise-distinct ordinary positive odd three-unit vectors, high basin, physical and root caps, growing partial past precision, long true blocks, prescribed false seams, exact moment, and nonzero product defect on its different binary, gap-gcd-one, R2-good source population. Its two signed reference-displacement masses are asymptotically equal. The complete source places the vectors and reference in a common box and explicitly proves both AOP-R53 necessary mass inequalities eventually. H15-MOM does not supersede those stronger predicates merely because its exponent alphabet or past parameter is different.

For H15-MOM itself, all reference displacements have one strict sign. One of $P_+,P_-$ is zero and the other is positive. On a positive box, AOP-R53 has $\kappa>0$, so one of its necessary compensation inequalities fails immediately. Its unboxed monotonicity statement already gives exactly the displayed strict product signs. This is an existing product rejection. The moment's opposite seam-defect signs do not change it.

BISON15/06 attains exact moment on a different absorbed gap-gcd-three family with native three-units, original physical/root caps and basin. Its stated theorem does not give all original incoming past classes or strict product signs. Its noncoauthor review was pending at the recorded source cutoff. H15-MOM's self-contained proof does not depend on that author-only theorem, and the repaired comparison does not imply a set inclusion between these populations.

The correct retention is therefore exactly the printed one: H15-MOM is a fully specified supporting calibration and a bounded integer moment-correction method on its declared relaxation. Its words are eventually excluded by canonical target conditions, and its vectors fail an already adopted necessary product condition. It is not a stronger generic PIN/moment limit, a first moment-attainment result, a new product obstruction, or a jointly attained hard-domain escape.

## 8. Final restrictions and routing statement

Acceptance requires retaining the distinctions between assigned centers and reconstructed past interiors, between phase caps and the sharper root cap, between opposite seam-defect signs and opposite reference-displacement signs, and between failure of one assigned root and nonintegrality of the original word's rational root.

The useful outstanding common-vector question still requires exact product and moment on the same ordinary assignment, every claimed incoming and overlapping history admission, all physical gates, and a source population not already removed by the strongest adopted target conditions. This receipt does not assert a new attained continuation meeting those combined obligations.

The exact assembled sections 14.2 and 15 pass independent semantic review within these restrictions. The original MOM receipt is preserved unchanged. Only document reads, source-hash checks and this internal review record were used; no numerical research, peer experiment, installation, remote write or research code was performed.
