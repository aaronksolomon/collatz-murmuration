# Independent review of QUARTZ4/02, first analytic assembly

Reviewer: internal agent /root/quartz4_review, a noncoauthor of the mathematical construction. This is an independent source and proof review supporting QUARTZ4, not a reserved-lineage claim or canonical adoption.

**Disposition: ACCEPT the analytic assembly through §5.4 in the version pinned below.** No mathematical correction is required. The decoder-width qualification requested during review is supplied explicitly in §5.4. The quantitative certificate transfer is valid, subject to its stated native-history and carrier conditions.

No research computation, trajectory replay, certificate replay, numerical search, or proposed-analysis code execution was performed. File reading and document hashing were used to identify the reviewed versions. This receipt does not review a future implementation, a result of the planned saved-row analysis, or any later Phase A uptake.

## 1. Exact reviewed object and source boundary

Owned source:

docs/research/integer-admissibility/coordination/rounds/sr04/2026-11-19-sr04-QUARTZ4-02-work.md

Final complete-file SHA256:

**f8f34b75942dccbf662031e1978ca98dcd9b73729a759a53a639743dc7d91fa3**

Final complete-file Git blob:

**dfc84c88debf340df312acc1ae68fbf55c5c0dad**

Mathematical-body SHA256, defined as the exact bytes from the heading “## 1. Sources, population and strongest prior” through EOF, including §5.4 and the final newline:

**cccb4bd8bb6f0db7dbea256dd3c77df73369d181c035e44c4f53d8007d48a817**

The earlier cleaned assembly had complete-file SHA256 285a9a69b9fdc7f57b100ad096f9a415d597a8822686229c4e5781eca7cf35ec and body SHA256 b9fd18a9e528264504fdbe9bbcb4e98442ac1e6c07b243b3ccbea2f9b65f8902. Its core formulas passed review; the final version appends the explicit width convention needed to prevent an overly broad reading of its SRAT-R2 comparison. The final acceptance is pinned to the later version above.

Relevant inspected sources include SRSM-R1/R2/R6, the OSI-C5 mechanical-numerator discussion, SRRP-R1, ONYX4's determinant coefficient argument and exact row comparison, JASPER4/01 §2.3, AGATE4/01 §6.1, SRAT-R2, and the published locked-row verification receipt. The following local source blobs match the owned source table:

| Source | Blob |
|---|---|
| SR01-small-row-results.md | d256c6940c153b6f165771522ddf4b3e54c5a3cb |
| merle-comparison-results.md | b92806302e3d9a12473b5c61096dbb8c98073813 |
| SR01-attainment-results.md | dda26f5427b55aac9c179a15e02db4944cf015a2 |
| ONYX4/01 | 936cb5b5d3959e0ce84988dd8b0dfbfdfe11f4d9 |
| JASPER4/01 | 812ac8aa597cf08d7986135458eed2d417dfd5f4 |
| data/sr-locked-rows/verification.json | cd47aecedd8cdf217b57da536c229f54bc0b5f26 |

The locked-row receipt was inspected as an inherited verified source; its 16,579 saved rows were not independently replayed in this review. Publication commit claims remain the owner's publication account, rather than a separate remote-commit verification by this reviewer.

## 2. Population and strongest prior — ACCEPT

The assembly retains the full native 485/306 population, all 486 states above two, both endpoint directions and parities, even entrances, earlier descent, and positive native lifts. It imposes no Q threshold or universal entrance-height cap.

The broad recovery separation above B and JASPER4's stronger large-source endpoint inequality are accurately treated as prior computer-assisted facts. JASPER4/01 §2.3 really proves its pointwise ratio bound for every native target with x at least 1005^10 before making the Q-threshold deduction. Thus its reuse as an alignment separation is valid without imposing Q > 0.1.

Exact closure is separately excluded by the adopted SRSM-R6 result. All valuations and reduced-miss arguments below therefore concern nonzero E.

## 3. All-pair order lock — ACCEPT

For a proper segment with length l, odd count b, and determinant d = ql - pb, the coefficient estimate is correct. When d = 0, coprimality gives a positive multiple of (p,q), hence coefficient at least c. When d < 0,

```math
\log_2(3^b/2^l)=\frac{\eta b-d}{q}\ge\frac1q\ge\frac1u>\eta.
```

The affine offset is strictly positive in these expanding cases because such a segment must contain an odd branch.

The complementary-word step is legitimate without assuming native cyclic continuation. Its prescribed affine image of x_j is T_{U_i}(y), and

```math
T_{U_i}(y)=x_i+A_i(y-x)\le\max(1,y/x)x_i.
```

The inequality uses the already accumulated nonnegative prefix offset. If d is at least one, the complementary determinant is at most zero, giving the required strict opposite ordering under y/x at most c.

The relation

```math
q(s_j-s_i)=ud-b
```

has the claimed strict sign. Equality in the positive-determinant case would require d = 1, b = u and l = n, which is excluded for a proper segment. The centered-walk values are therefore distinct, and the unique maximum identifies the actual source minimum and the rational periodic minimum.

The exact inherited comparison 1 + g < c pays the hypothesis throughout delta at most one, including ascending endpoints with nonnegative alignment bonus. For k > 0, the observed suffix from the canonical cut is a proper expanding canonical prefix, so y > c x_k. For k = 0 with a descending endpoint, y is instead the overall minimum; the displayed source minimum remains x_0. The draft retains this essential endpoint qualification.

This is an extension of the determinant/positive-affine resource to every pair. The ordering argument itself also works for prescribed positive real affine paths; it is not an additional integer-admission loss or a native occupancy theorem.

## 4. Same-cut root transport and low-state bound — ACCEPT

The positive rational periodic profile is transported by the same prescribed prefixes. Consequently

```math
x_j-\xi_j=A_j(x-\xi)=A_jE/g.
```

The product expression for K_j is the same-path correction product; no independent correction budget is introduced.

At the canonical cut the identities

```math
m=Ax+b,\qquad \mu=A\xi+b,\qquad
\delta=\frac{|m-\mu|}{m-b}
```

are exact, with m - b = Ax > 0 and 0 at most b < mu. The canonical position caps give the classical extremal numerator interval in Q4B.4, with the same rational minimum mu. The numerical statement U_* < 72059 is consistent with the adopted exact empty-prefix interval; it does not assert U_* at most 72058.

From |m - mu| at most epsilon(m - b), one obtains

```math
(1-\varepsilon)(m-b)\le\mu-b\le U_*-b.
```

This proves Q4B.6 and preserves the actual pre-cut offset. Ascending endpoints give m < mu < 72059 and therefore the valid integer bound m at most 72058. Descending endpoints give m > mu at least L_*.

The harmonic comparison in §3.2 also checks. The floor identity in SRSM-R1 gives C_* < u 3^(u-1), and the strict inequality log(1+z) < z for positive z establishes both displayed strict comparisons in Q4B.7. This improves that particular harmonic scalar bound and identifies a specified observed odd source. It does not claim optimality among native paths or supplant the stronger inherited endpoint guards at large entrance.

## 5. Exact native history and odd-inventory budget — ACCEPT

Multiplying the same-cut displacement by D gives

```math
Dm-\rho_c=2^{n-k}3^aE.
```

The observed suffix V is native. Beyond its endpoint, continuing the rotation VU requires the forward parities of y and x to agree. Two distinct integer sources with difference E agree for exactly v_2(|E|) initial source parities. Hence the maximal native prefix within the single length-n rotated word is exactly

```math
h=\min\{n,n-k+v_2(|E|)\}.
```

This includes the truncation case h = n and yields full-rotation admission exactly when 2^k divides E. No assertion is made that the unobserved wrap already belongs to the original open interval.

The inequality 2^h at most 2^(n-k)|E| remains valid when h is capped at n. Substituting |E| = g delta x, the bound on m - b, and

```math
\frac{2^{n-k}}A=\frac{3^R}{\theta}
```

proves every step of Q4B.10. Its final simplification correctly uses g U_*/theta = C_*/3^u. It is one joined necessary inequality, not two independent charges on a recovery or correction budget.

Q4B.11 correctly invokes the inherited strict large-source guard and the integer inequality 2^v_2(E) at most |E|. If g epsilon B is below one, nonzero integer miss is impossible; the draft handles that case instead of interpreting a negative history allowance as an actual path.

The valuation mechanism is already present in parity-cylinder equivalence and AGATE4's forward plateau law. The useful new attachment here is its evaluation at the canonically located low state and its combination with the remaining counts and certificate horizon.

## 6. Reduced denominator and decoder comparison — ACCEPT with §5.4

Since D is odd and Dx - rho = 2^n E,

```math
\gcd(D,\rho)=\gcd(D,E).
```

After dividing by that gcd,

```math
d_{\rm root}x-\rho_{\rm red}=2^nE_{\rm red},
\qquad E_{\rm red}\in\mathbb Z\setminus\{0\}.
```

Thus d_root delta x is at least 2^n, proving Q4B.13 after applying the stated small-source implication. The epsilon = 1/4 example and strict exponent 450 follow from B < 2^37. This constrains the reduced denominator of the same word's root; it neither contradicts the available large denominator nor proves nonattainment.

The SRAT-R2 source explicitly uses a positive displacement-magnitude bound, 0 < y - x at most W. With the clarification in §5.4, the comparison is valid:

```math
d_{\rm root}W\ge d_{\rm root}|x-\xi|
=2^n|E_{\rm red}|\ge2^n.
```

The source and root can be ordered to make their displacement positive. Their denominator is odd, and their full-word native residues coincide. The strict SRAT-R2 gate therefore does not fire on this magnitude bound at depth n.

This does not rule out a different decoder using more information, a greater depth, or an independently located narrow translated interval. The earlier phrase “width containing the displacement” must be read with §5.4's explicit convention. The correction requested during review was a scope clarification, not a change to Q4B.12–13.

## 7. Direction-sensitive saved-certificate transfer — ACCEPT

This was checked first because it controls the proposed saved-row analysis. Write P_j(t) for the prescribed affine prefix map of the rotated word. The relevant function is

```math
Q_j(t)=2^{n-j}t-3^{u-s}P_j(t).
```

Its slope is exactly D/2^j, not a slope obtained by keeping the endpoint z fixed while varying t. At the rational root mu, Q_j(mu) is the actual suffix numerator of the same full canonical word. SRSM-R2 therefore places it in [L_j,U_j] whenever the recorded prefix is geometrically feasible.

For an interval rejection of positive distance d_j,

```math
\frac D{2^j}|m-\mu|
=|Q_j(m)-Q_j(\mu)|\ge d_j.
```

Combining this with the original-prefix identity proves

```math
\delta\ge\frac{2^j d_j}{D(m-b)}
\ge\frac{2^j d_j}{Dm}.
```

All signs and factors are correct. On descent, m > mu, so Q_j(m) > Q_j(mu) and a lower-interval rejection is impossible. On ascent, m < mu, so an upper-interval rejection is impossible. A geometric/count rejection is incompatible with the known full canonical completion regardless of endpoint direction.

The condition j at most h is indispensable: it makes the saved integer prefix the actual prefix of the rotated word under consideration. No cycle property is inferred merely because m lies near mu.

For the planned computation, the saved canonical-state rows by themselves determine the weaker quantity 2^j d_j/(Dm). The stronger bound needs b from the ORIGINAL prefix leading from x to m. It must not be replaced by the saved canonical-prefix offset, inferred from an unrelated path, or treated as a second charge. Geometry rows have no positive interval distance to be minimized and must remain a separate class.

## 8. Carrier and history scope — ACCEPT

The inherited receipt and SRSM-R6 agree on the carrier, 16,579 records, maximum first-rejection boundary 129, and class counts 11,647 geometry, 282 lower, 4,650 upper. They are prior verified data, not fresh results of this review.

For delta at most 1/4, Q4B.6 pays the carrier height. Canonical caps force the first two bits to be 11; h at least two therefore pays m congruent to 3 modulo four. An observed odd step before k makes m a three-unit, as stated. When a_k = 0, this sufficient proof of the three-unit condition is absent; it does not mean every such m is divisible by three.

With the actual carrier conditions and h at least 129, geometric cases are excluded, descent can only fall in an upper class, and ascent can only fall in a lower class. The per-state j_m condition is sharper than the common 129-step sufficient condition.

These are restrictions on candidate canonical states. The class counts do not count native original paths, prove the remaining states attained, or establish coverage of states outside the carrier. The draft preserves the cases with an unpaid residue condition or insufficient native history.

## 9. Scientific consequence and review limit

The accepted contribution is the joined interface:

1. A root-proximity sector identifies the actual physical cut corresponding to the classical rational minimum.
2. The original prefix offset transports proximity to that particular integer state.
3. The same endpoint miss determines exactly how much of the canonical rotation is natively available.
4. A previously verified cycle-certificate rejection then becomes a direction-sensitive open-path root-gap bound only when its history and carrier hypotheses are paid.

The canonical extrema, correction product, valuation mechanism, rational-reconstruction principle and prior finite certificates are inherited resources. Their combination above is useful without claiming these individual tools are newly discovered. The all-pair ordering is a positive-affine/determinant statement; the native seam supplies the explicit integer-attachment condition.

No global optimal alignment bound, attained alignment improvement, prevalence estimate, exclusion of the unresolved small-source sector, or impossibility of other Diophantine methods has been proved by this assembly. A numerical minimum from the planned saved-row analysis would retain the exact direction/history/carrier qualifications. A weak minimum would not by itself exhaust other representations or recovery arguments.

**Final disposition: ACCEPT through §5.4 at the pinned final file and mathematical-body hashes.** Later Phase A deductions, peer wave-2 uptake, saved-row computations, code, and output minima require their own appropriate review and are not covered by this receipt.

## 10. Delta review of §6: joined carrier and evaluated gaps — ACCEPT

This entry extends the earlier review to the new §6 in the same owned work file.

Reviewed complete-file SHA256:

**8e1663156b7b8c421853b1e385840e8dd94d88a013abe978c983faf046a7cc0a**

Reviewed complete-file Git blob:

**74d2e007e75e5a2d59f2b3849e993335dabf7fe2**

Delta SHA256, defined as the exact bytes from the heading “## 6. Stronger same-path uptake and evaluated certificate gaps” through EOF:

**ba40ce19e11aefaa09cc3306b963e0d85d4345eeb8b0b36c2e931350cae63723**

**Verdict: ACCEPT §6, including Q4B-L and the strict whole-population floor Q4B.20.** No mathematical correction is needed. This review reads the inherited checker and receipts and checks the new mathematical consumers; it does not execute either the old recovery replay or the new saved-row programs. The separately announced fixed-two-state experiment and its eventual §7 interpretation are outside this entry.

### 10.1 What the recovery receipt actually establishes

The recovery checker at blob 8fedb998ca087adb64ad950edf41483613990da6 advances consecutive odd seeds from three and checks complete coverage at each exclusive cap. Its longest record is selected by maximizing alive_last over all verified seeds. The tracker is retained between phases, so phase B's coverage includes the phase-A seeds.

The receipt at blob 4a65bdc6fbe353b873cb1269c5d6439dd09633cc therefore gives a uniform phase-A bound: every odd seed below 191069 terminates at 1 or 2 by time 240, has last surviving clock at most 239, and has peak at most F_A = 8601188876. This conclusion is not extrapolated from one displayed longest trajectory. If any seed had remained alive at the checker's 485-step ceiling, its alive_last would have exceeded 239 and appeared in the maximum.

For an eligible original path visiting such a seed, its remaining selected endpoint lies before first 1/2. Both the surviving-clock and height bounds apply to that same suffix. Phase B analogously supplies clock 347 and F_B = 78457189112 for odd seeds below M_B = 2256663.

### 10.2 The first odd input and the prior comparison

The direct proof that every eligible path has first odd source at least M_B is valid without an alignment condition. If a smaller first odd source occurred at time i, phase B would imply i at least 138, y at most F_B, and x less than F_B/theta, hence less than 2^37. Its all-even prefix would simultaneously give x = 2^i v at least 3 times 2^138, a contradiction.

Consequently x is at least M_B. This is a weaker consequence of TOPAZ4's first-66-odd-input statement, as the draft acknowledges. ONYX4's located-low-visit argument and TOPAZ4's early-odd-inventory bound are credited rather than silently relabeled as new QUARTZ4 results. The needed facts are independently rederived from the adopted recovery source, so the proof does not depend on an unreviewed later peer extension.

### 10.3 Q4B-L and the strict lower canonical bound

The adopted empty-prefix interval records the integer lower endpoint as ceil(L_*) = 978. The correct real implication is

```math
L_*>977,
```

not L_* at least 978. The draft uses exactly the former. The transported relative gap gives mu/m at most 1 + delta, so for delta at most 1/4,

```math
m>\frac45\,977>3^6.
```

The upper canonical estimate independently gives m less than (4/3)72059, hence m less than 96079 and therefore below M_A. The canonical first bit is odd, and that bit is genuinely observed because k is a source boundary before n. Phase A can thus be invoked before any assertion of a full native rotation.

It follows that ell is at most 239, k is at least 246, y is at most F_A, and

```math
x<\frac{F_A}{\theta}<2^{34}.
```

The first inequality is strict because the complete word has positive affine offset.

For the same suffix,

```math
3^{R+6}<3^R m\le 2^\ell y\le 2^{239}F_A<3^{172}.
```

The last comparison follows from the displayed exact inequalities 3^12 > 2^19 and 81 times 2^27 > F_A. Hence R + 6 < 172 and the integral count satisfies R at most 165, with a at least 141. That positive actual incoming odd count pays the three-unit condition at m.

The lower suffix-length bound is also sound. An all-odd affine composition gives an upper bound for every positive branch path of a fixed length. If ell were at most seven, m less than 96079 would force y below 1650000. But y > theta x, x at least M_B, and theta > 500/501 force y above 2250000. Thus ell is at least eight and k is at most 477.

These eight observed suffix branches include the canonical initial 11. Therefore m is 3 modulo four; together with its three-unit property, m is 7 or 11 modulo twelve. No cyclic minimum residue restriction has been imported without native justification.

The argument is not circular: the canonical first odd bit pays phase A, phase A plus the real lower bound pays the incoming odd count, and the independent first-odd-source bound then pays ell at least eight and the second canonical bit.

### 10.4 Saved minima: accepted source outcome and mathematical interpretation

The inspected summary and independent verification receipt have SHA256 values:

| Artifact | SHA256 |
|---|---|
| analysis/summary.json | 6f6f8614ccf2b23c95d1ec9b9120e2b85c73d6cefcd776e9fce2898abdbdade4 |
| analysis/verification.json | 660cfc1975ce40eeb4928d71fdb1886e2fcb410d27055331e0b61a685716de3b |

The summary hash matches the independent receipt's comparison field. The analyzer's current hash is 38b58c7a9a9399f2540b3823fde58006f544a46e616c252e12735799118042e9; the separately authored checker's current hash is 944ee55699a9e2333c4a61f8eb0d8c0fe6d2e8a245b9c87d11dd94d5aacc1b04.

The independent receipt reports complete agreement on all 16,579 records, reason counts, exact rational minima, and complete tie sets. Its claimed input hash is the previously adopted complete certificate hash. The reported unique minimizers are:

| Direction | m | j | s | z | Saved word |
|---|---:|---:|---:|---:|---|
| Descending, upper failure | 71527 | 8 | 7 | 611063 | 11101111 |
| Ascending, lower failure | 1411 | 3 | 2 | 1588 | 110 |

The descriptive values in §6 agree with the supplied exact-fraction records. This review accepts those results through the explicitly attributed independent implementation receipt; it does not claim another execution or a new complete-data verification by this reviewer.

The application of the minima is mathematically correct. They minimize the b-free necessary bound over saved interval-failure rows. Q4B-L now ensures that the actual canonical state lies in the old carrier. Its particular saved rejection still needs j_m at most h. Once that condition is paid, a geometric or wrong-direction rejection excludes the path, and an appropriate-direction interval rejection gives the stronger original-prefix bound and hence its directional minimum.

Neither the carrier count nor the minimizing row is an attained full-row alignment statement. The universal h at least 129 condition is sufficient, while the per-state condition can be substantially shallower.

### 10.5 History, denominator and the joined valuations

The analyzer's exact fixed diagnostics use the declared mechanical sum and exact rational/integer arithmetic; its successful summary records all displayed scalar comparisons as true. Their downstream mathematical uses check:

- C_* less than 75 times 3^306 gives the strict quarter-alignment coefficient below 25 in Q4B.10.
- Together with 25 times 3^78 less than 2^129, a history of at least 129 therefore requires R at least 79.
- The strict bound x < F_A/theta gives |E| < g F_A/(4 theta) < 2^22, so v_2(E) is at most 21.
- Hence h at least 129 requires k at most 377. Cuts through 356 have 129 observed suffix branches already; cuts 357 through 377 need the indicated additional seam valuation; cuts at least 378 cannot have h at least 129 under this bound.

The summary's older diagnostic label referring to R at most 170 checks the scalar 3^172 > 2^239 F_A. The strengthened R at most 165 in Q4B-L additionally uses the analytically proved m > 3^6. No assertion that the program itself computed the stronger count is needed.

The strict source bound x < 2^34 combined with delta at most 1/4 gives d_root > 2^453 from the already accepted denominator inequality. Q4B.8 also gives, because D is coprime to six,

```math
v_2(m-\mu)=\ell+v_2(E),\qquad
v_3(m-\mu)=a+v_3(E)\ge141.
```

These are exact valuations of the same nonzero rational displacement. They are not independent losses to multiply or add. The least-prefix-representative conclusion follows directly from x < 2^34 < 2^k.

### 10.6 Whole-population floor and strictness

For delta at most 1/4, nonzero integral E and the strict source bound give

```math
\delta=\frac{|E|}{gx}\ge\frac1{gx}>
\frac{\theta}{gF_A}.
```

For the other branch, the inherited phase-B scalar inequality implies g > 1/1024. Together with F_A > 4096 and theta < 1, this gives theta/(g F_A) < 1/4. Thus delta > 1/4 also implies the same strict conclusion. There is no uncovered boundary at delta = 1/4.

Q4B.20 is therefore a valid strict bound over the full eligible population, retaining the inherited computer-assisted recovery dependency. It is stronger than the earlier elementary floor obtained from B, but no optimality or attainment follows. The proof correctly presents it as a compact corollary rather than the main explanatory result.

### 10.7 Scientific consequence and remaining boundary

The new gain is that quarter alignment forces the low state at the same canonical cut into the complete existing carrier, with a late cut, substantial actual incoming odd count, bounded endpoint, and all required native residue conditions. The unresolved certificate-transfer condition is now localized to the exact row-specific native history. This is a substantive strengthening of the earlier conditional interface without imposing a quarter-alignment filter on the whole research population.

The prospective test of the two minimizing states is a legitimate check of native attachment behind a formal interval extremum. At the version reviewed here it is only a planned test; this entry adopts no subsequently reported trajectories or conclusions from that experiment.

**Final delta disposition: ACCEPT §6 at the pinned version.** This supplements, and does not rewrite, the earlier acceptance through §5.4.

## 11. Final mathematical delta, §§7–8.4 — ACCEPT

Reviewed complete-file SHA256:

**0fd6d952a41fdc5c0edf185bbbf393a230c4dadc4dfa79c21b72d0b9fcca7c77**

Reviewed complete-file Git blob:

**0c2c1f1d8f87dd517984a6217c499c876a2689f7**

Substantive-body SHA256, covering the exact bytes from the §1 heading through the end of §8.4, including its final newline:

**1f5746200f9192c4382225d99f3b699adfb40c2646a142bf06513ea1d00e6a6e**

Delta SHA256, covering the exact bytes from the §7 heading through the end of §8.4:

**38fee41c6e30c80494d221043bf3e73ca1ff85f0aee59d92bc6b2ebdb2ad51e0**

**Verdict: ACCEPT the new mathematics and the clarified scientific scope.** This entry supplements the preceding acceptances. The first supplied assembly through §8.3 had SHA256 e7d9008e5cbc09302ecd251a0f80b1c9ca2b2ac832f79e1c1776ff517bf8ccf0. Its mathematical arguments checked; review requested the branch-coverage and relaxation-method qualifications now stated explicitly in §8.4. The final acceptance is for the later pinned version above.

This review performs no new trajectory replay, saved-data run, or research computation. It checks the mathematical consequences of the separately supplied independent fixed-tail verification and the already adopted recovery evidence.

### 11.1 Fixed-two evidence and nonattachment at every position

The inspected fixed-tail evidence and independent receipt have SHA256 values:

| Artifact | SHA256 |
|---|---|
| analysis/fixed-tails.json | d180f38589b904de305a14bc22b89c837520c6b93117eb1d8957844e24d1883e |
| analysis/fixed-verification.json | 7b465adb070b2b3f918a2764a0c7ba80a7e1bdd08174a902f455f984a7eea7a5 |

The evidence hash matches the independent receipt's input hash. The receipt checks exactly two supplied tails and 182 native edges, first termination at two, all preterminal states above two, the recorded peaks, and both strict peak inequalities. It explicitly does not claim to prove the global entrance-floor premise or to verify full-row targets.

The mathematical consumer correctly supplies that missing premise from §6: every eligible full-row path has x at least M_B and y > theta x. If either tested state occurred at any boundary j between zero and 485, survival would place the selected endpoint before that state's first verified arrival at two. Determinism would then give

```math
y\le\operatorname{peak}(x_j)<\theta M_B\le\theta x,
```

contradicting the full-word positive-offset identity. This applies to every position in the eligible interval, not only a canonical cut, and uses no extra alignment assumption.

The conclusion therefore excludes both minimizing states from native full-row paths. It does not turn the two saved interval minima into attained gaps, identify a replacement optimum, or classify all other carrier states. The previously proved conservative conditional bounds remain valid.

### 11.2 Completed-tail odd count — ACCEPT

At the quarter-aligned canonical cut, m is an odd integer below M_A. Its verified first visit to a state at most two is necessarily a visit to two: a positive integer trajectory cannot first reach one without passing through two.

Let the completed tail have length t at most 240 and v odd source inputs. Its first branch is odd, so the affine offset is strictly positive. Hence

```math
3^v m<2^{t+1}\le2^{241}.
```

Combining m > 3^6 with

```math
3^{153}=(3^{12})^{12}3^9>2^{228}2^{13}=2^{241}
```

forces v + 6 < 153, and therefore v at most 146. The original selected suffix is an initial surviving part of this same deterministic completed tail. Thus R at most v, a at least 160, and the existing exact valuation identity gives v_3(m - mu) at least 160.

No automatic subtraction of one from v is valid: after the selected endpoint, the remaining trajectory could be entirely even. The draft correctly uses only R at most v and labels 146 as a certified, unoptimized bound.

The completed-tail principle is expressly absorbed from the inspected ONYX4/02 Entry 3.3. This is an appropriate prior comparison, while the displayed inequalities independently establish the particular phase-A consumer used here.

### 11.3 Keeping the selected endpoint improves the clock — ACCEPT

Write d = t - ell for the actual future from the selected endpoint y to its first two, and w = v - R for its odd count. The exact affine identity is

```math
2^{d+1}=3^w y+\rho_{\rm after}\ge y>2250000>2^{21}.
```

The weak inequality is correct even when w = 0 and the offset vanishes. It gives d + 1 > 21, so integer d is at least 21. Thus ell is at most 240 - 21 = 219 and k is at least 266.

Together with the earlier valid bounds, the final located-carrier box is

```math
266\le k\le477,\qquad 8\le\ell\le219,\qquad
a\ge160,\qquad R\le146.
```

Under h at least 129, the previously proved lower count combines correctly as 79 at most R at most 146. This reasoning retains the same termination time, selected endpoint, observed suffix and complete native tail; it does not combine unrelated extremizers.

### 11.4 Peer source cutoff and non-premise witness uptake

The inspected local ONYX4/02 source hashes to blob c3946c4553710b8b76c487bc0889d7931935a508, and the inspected AGATE4/02 source hashes to e1f5f82923e7cfebec2e50fa45faf1a67706214d, matching §8.1.

ONYX's pinned text reports the representative source 11750041759, endpoint 11738036600, minimum 445753855 at step 439, and alignment approximately 0.9999953069. Its independent trajectory receipt was still pending at that source cutoff. The QUARTZ4 assembly accurately attributes the report, does not reverify it, and does not use it as a premise.

The reported scale is outside the quarter-aligned sector. Small-source nonemptiness and attainment of strong alignment are consequently distinct questions. No contradiction with the canonical carrier or proof of its attainment follows from that peer report.

The lead-map comparison also remains scoped: the source's early-merger/component results and selected suffix-attachment direction are not silently strengthened or replaced by this work.

### 11.5 Continuation and scientific-scope clarification

The displayed incoming interval is algebraically correct:

```math
\delta\le\frac14
\quad\Longrightarrow\quad
\frac{y}{1+g/4}\le x\le\frac{y}{1-g/4},
```

with positive denominators. Intersecting it with the already proved ordinary source range and retaining the exact native-prefix equation preserves the same actual entrance, cut and endpoint.

Because every saved j_m is at most 129, the condition

```math
j_m>485-k+v_2(E)
```

is exactly the failure of the required j_m at most h condition. In this case the native continuation departs from the formal rotation before the saved obstruction can be applied. This identifies a precise unpaid-history branch and a legitimate priority continuation.

The initial wording of §8.3 could be read as declaring that branch the only unresolved part of quarter alignment. Section 8.4 correctly removes that reading. Correct-direction rows with paid history supply lower bounds, not total exclusions; their native existence, attainable sharpness and possible stronger bounds remain open. The fixed-two test removes only its own two states.

The additional clarification about relaxations is also correct. Feasibility in a rational or congruence relaxation does not establish the missing native attachment. An empty necessary relaxation can nevertheless exclude candidates, and a sharper congruence or Diophantine argument remains possible. No general impossibility theorem for those methods is proved or asserted.

The route boundary is therefore specific and honest: the registered finite domains have completed, the exact missing attachment conditions are recorded, and both uncovered-history and covered-sector attainment questions remain available for continuation. The text does not treat a pending peer witness review as a gate or assert that all useful mathematical approaches are exhausted.

**Final disposition: ACCEPT the complete mathematical assembly through §8.4 at the pinned file and substantive-body hashes.** No critical mathematical or scientific blocker remains after the explicit clarifications. Later status, actual-return wording, publication verification, or new results are outside this mathematical delta unless separately reviewed.
