# QZNUM2 independent delta review — balanced finite-excursion envelope

Date: 2026-11-01. Reviewer: QZNUM2, an independent reviewer distinct from the author QUARTZ2. This review concerns Entry 1, B1–B7, and the qualitative fixed-base input L1 used by that entry. It does not adopt or independently review the remaining entries of the work file.

## Source and disposition

Reviewed source: repo/docs/research/integer-admissibility/coordination/rounds/sr02/2026-11-01-sr02-QUARTZ2-03-work.md, as read before publication.

- Whole-file SHA256 at review: 253f64a52d3319295db7df4290d57283fead364cba86faa963e00f76a2fa3b20.
- Entry 1 payload SHA256: 31704a71f54d340aef8340de4da55ee6e2d6e02a209072f2a2e0e1c3db878daf.
- Payload convention: UTF-8 source bytes after the first literal heading prefix “## Entry 1 ” and before the next literal heading prefix “## Entry 2 ”, including the remaining first-heading text and intervening newlines. This section fingerprint permits unrelated later additions to the surrounding work file without silently changing the reviewed theorem.

**ACCEPT B1–B7 as a finite-path theorem for the stated native cylinder representatives.** The exact candidate set includes every relevant proper odd-count block and the final endpoint. The affine constants and strict inequalities are valid. The qualitative polynomial detuning bound follows from the cited fixed-base logarithm theorem. The limit is uniform over lifts satisfying B1.

**RESTRICT the conclusion to positive times through N.** It gives no upper bound on the all-time precision Q associated with E_*. It also gives no corresponding theorem for small cylinder representatives failing B1. These restrictions are already explicit in the author's text.

I did not materially author this envelope. My separately supplied general affine-residual decomposition is an existing identity and was not needed to establish this entry. The previous Q3-C construction and its frozen reviews remain unchanged. No numerical research, trajectory evaluation, root enumeration, formal compilation, or bounded experiment was executed for this review.

## 1. Native positions and the complete minimum

Let λ=log₂3, f_j=floor(jλ), N=ceil(Aλ), and let the odd inputs of W_A occur at positions f_0,…,f_(A−1). Irrationality gives f_A=N−1. Adjacent f_j differ by one or two.

For 1≤j<A, the positive times having exactly j odd inputs are precisely

\[
f_{j-1}+1\le s\le f_j.
\]

For j=A the proper times are

\[
f_{A-1}+1\le s\le N-1=f_A.
\]

The initial j=0 block contains no positive time because f_0=0. Therefore the list f_1,…,f_A covers the last proper time in every odd-count block; it does not omit the final proper time N−1.

At every proper time in the j-th block,

\[
R_s=\frac{3^j}{2^s}\ge \frac{3^j}{2^{f_j}}>1.
\]

The native state is strictly above x since the affine translation is nonnegative. Within each fixed-count block the transitions between its states are even steps, so the states decrease toward its last time f_j. Their smallest positive distance above x is exactly the distance at that time. The only remaining positive time in the specified horizon is N, whose residual is negative under B1. Thus B4 is the exact minimum over the one actual path, with no substituted endpoints.

## 2. Affine translation and the large-lift hypothesis

Directly unrolling the affine recurrence at f_j gives

\[
B_{f_j}=\frac{3^j}{2^{f_j}}
\sum_{t=0}^{j-1}\frac{2^{f_t}}{3^{t+1}}.
\]

Each summand is at most 1/3, and 1<3^j/2^(f_j)<2. Consequently B_(f_j)<2j/3≤2A/3, including j=1 and j=A. The strict inequality does not rely on every summand being strictly below 1/3: the first is exactly 1/3, while the external coefficient is strictly below 2.

At the endpoint,

\[
0<B_N=
\frac{3^A}{2^N}
\sum_{t=0}^{A-1}\frac{2^{f_t}}{3^{t+1}}
<\frac A3.
\]

The positive integer D_A=2^N−3^A is at least one. Therefore B1 yields

\[
\frac{B_N}{x}<\frac1{3\,2^N}
\le\frac{D_A}{3\,2^N}
=\frac{\delta_A}{3}.
\]

This independently verifies the reuse of B2 for every permitted lift, not only for the original A or A+1 lift. In particular, the endpoint is positive and below x, its miss exceeds 2δ_Ax/3, and no proper state is below x.

## 3. The two-sided envelope

Every proper candidate residual is at least Δ_Ax. The endpoint residual is strictly greater than 2δ_Ax/3, hence strictly greater than or equal to the required 2Δ_Ax/3 bound with strictness retained. Taking the minimum proves the strict lower inequality in B5.

If Δ_A is realized by some κ_j, evaluate that actual candidate and use B_(f_j)<2A/3. If Δ_A is realized by δ_A, the endpoint miss is δ_Ax−B_N<δ_Ax. Either case gives the stated weak upper inequality. Ties cause no issue.

The endpoint miss is in (0,x), so E_N is nonzero and less than x; the logarithmic Q in B7 is well defined and positive.

## 4. Verification of the external logarithm input

I directly opened and read Theorem 2.1 and Corollary 2.3 on printed page 1219, PDF page 3, of E. M. Matveev, “An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II,” Izvestiya: Mathematics 64:6 (2000), 1217–1269:

https://www.mathnet.ru/php/getFT.phtml?jrnid=im&option_lang=eng&paperid=314&what=fullteng

For the fixed rational bases 3 and 2, field degree and algebraic heights are constants. Their real logarithms are linearly independent over the integers by unique prime factorization. Ordering the coefficient of log 2 last makes the nonzero-final-coefficient condition automatic for k≥1. Matveev's coefficient parameter is O(k), so the displayed lower bound for log|Λ| is −O(log(k+1)). Exponentiating gives L1 after decreasing its positive constant to cover finite small cases. The a=0 case is elementary.

For the proper candidates use Λ=j log 3−f_j log 2; for the endpoint use Λ=A log 3−N log 2. All coefficient magnitudes are O(A). The corresponding power ratios lie in (1,2) and (1/2,1), respectively, so absolute logarithmic separation and relative detuning are comparable with fixed positive constants. Hence one positive c and finite C work simultaneously for every candidate, yielding B6.

This review accepts only that qualitative consequence. No value of c or C, effective onset, external basin result, or external period floor is imported.

## 5. Uniformity and the missing all-time transfer

The lower half of B5 and B6 give

\[
Q(x;E_N)\le
\frac{C\log_2(A+1)+O(1)}{\log_2x}.
\]

Because B1 implies log₂x≥N+log₂A and N grows linearly with A, the right side tends to zero uniformly over the allowed lifts. Increasing the lift does not weaken this upper bound.

Since E_*≤E_N, the all-time Q is at least this finite-horizon Q whenever both are nonzero. Thus the finite-excursion upper bound does not transfer to an all-time upper bound. Future exact returns, later better approximate returns, and small representatives are outside this review's accepted theorem. The author's final scope paragraph states the needed restriction correctly.

## Probe readiness

The suggested fourteen-start probe has not been run by this reviewer. Its preregistration should separately cap state integers and affine-counter integers; distinguish a completed excursion from a censored one; retain the closing update and previous index when a state repeats; and specify the tall lift's three-unit convention independently. These are measurement and implementation checks, not changes to the theorem above.
