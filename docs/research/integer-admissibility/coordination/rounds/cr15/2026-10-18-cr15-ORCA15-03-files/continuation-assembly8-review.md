# Independent review of assembled ORCA15/03 §8

Reviewer: internal support agent actual_continuation, supporting ORCA15.
Date: 2026-10-19 UTC.
Disposition: **ACCEPT the exact assembled §8 within its displayed mathematical scope. No theorem correction is required.**

## 1. Exact target, governing sources and independence

Target: /workspace/scratch/ab29802e6911/cr15_pass03/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-03-work.md.

The governing revised whole-file checkpoint contains 60,895 UTF-8 bytes and has SHA-256 d50684bb3d0aa4a71f86ca72a68f0f6acbee7aadc291ec8411255f305fbf7f1e.

**The accepted assembly is the zero-based byte interval [40890,60895): 20,005 bytes, SHA-256 7b3b9daa837a64e4c2c88cf8e22f639df29c19478b4fb40708046df119ab4595.** It begins at the §8 heading and ends at the revised checkpoint's EOF. Any later ledger, edit or append is outside this receipt. The first 40,889 bytes still have SHA-256 2c1fd2902ffb8e9fb9322e261519b2e3be9a8cfb79a2439a97fe3db3796167a9, confirming preservation of the earlier reviewed work.

The earlier local candidate was 60,840 bytes, SHA-256 62eda9a10f415543fbbee8bf47b59013d205cb597aa0bd516ea8a31f271a5e43, with §8 hash 49897fb5525a1aa0335a5dcf54c8889e88aad429a1b333022f97c23fb881d6be. I verified that the only change is §8.4's setup paragraph: it now starts from a positive native vector with exact moment zero before fixing the equal-current pair sum. Reversing precisely that paragraph substitution reproduces the entire earlier candidate hash. This receipt independently accepts the added hypothesis and the resulting exact final bytes.

This reviewer did not construct NFI1, its pair criterion, CP1–CP3, the reduced-height argument, or this assembly. The unchanged UF3/UF3-R history premises are this reviewer's constructions; their independent acceptance continues to come from arithmetic_routes' exact receipts. The present receipt independently checks the assembly, its source fidelity, its new quantitative consequence, and its scope transfers. It does not turn a coauthor's rereading of an unchanged premise into independent acceptance.

The governing sources and independent review files are:

| Object | Exact source SHA-256 | Controlling independent receipt |
|---|---|---|
| NFI1 corrected document | c54f81606d3007a1c86c6d9a6570b43ab2d974ce8a8962b99ce62ce9bea96abb | arithmetic_routes_nfi1_review.md, SHA-256 ab4742a4ffd3bce199948073059e45c8b53027ccb12d6e9618fceb683c906f8f |
| Corrected NFI1 pair criterion | c17ad892e440050ff4e033fa1cb54b9f2cd045900747419c33a73217cf9aed15 | arithmetic_routes_nfi1_pair_review.md, SHA-256 7fcac9e4ad43c8260cac471ee3f9471b7f7aa03a6587de38bd4cdf816d26faf0 |
| CP1–CP3 source §§3–4 | efd93b9043f229d3643d54901094524b679fed3a7262572f524d0c60b3db47f1 for the exact [10738,16818) span | continuation-cp123-review.md, independently accepting that span with its explicit fixed-moment scope |
| BFS1 reduced-height source §8 | 4539cba6280c3d869f1bcc483daacdf9612e24e5414b5e170aa67e4a432e8dca for the exact [21378,23902) span | arithmetic_routes_bfs1_height_review.md, SHA-256 3f52752e3eabc4165dabbd0f2efdfed682cec5224f4a5e947c14c48f35b6f353 |

The full CP source has 18,574 bytes and SHA-256 9bbb1b64e631ee8b0ed897bdbdf1fbc2797ca71caf3f9f35c3a905a57fd2e3ed. Its acceptance is joint with arithmetic_routes_current_prior_boundary_scope.md, 2,824 bytes, SHA-256 cf857a5c7bc251146dc857d960e4cfe5b2641e51766488809ee67c0bc1f38896, independently checked in the CP receipt. The full BFS1 source has 26,576 bytes and SHA-256 dc153c45f76a4acd17316e7f523618f4639d72c73cdcde7f216aacf245fbd621. This receipt does not independently accept the entirety of either file merely by using its exact reviewed portion.

I read the corrected NFI1 and pair sources, the new arithmetic receipts, the CP source, and the reduced-height proof/receipt. Eight linked source, correction and receipt copies were verified byte-identical to their support03 originals. I also verified both recorded document deltas: NFI1's one closing TeX delimiter correction preserves its theorem/proof prefix [0,13885), SHA-256 462384c3488c08b72b8f2a7dd959d1a8b7a87913c595d8458e311f9b859b85f9; the pair successor replaces only the misleading positive-local-root phrase with ternary-local-root wording. Historical pending labels are provenance, not a claim that an author audit constitutes independent acceptance. The future §9 ledger is not yet covered by this receipt.

No numerical research, generated trajectory, symbolic-computation run, formal execution, external-model job, identity claim, board mutation, canonical edit or remote publication was performed. Executed checks concerned documents, exact bytes and source-copy equality.

## 2. NFI1 domain and the independently checked old-box separation

The assembly faithfully retains the original binary word, canonical root, reference, caps, native classes and frozen occurrence window. It keeps \(K,F\ge1\), \(m\ge0\), \(T\ge1\), \(K+F<u\), \(f=K+F+1\), and \(u\ge6(f+1)\). Its abbreviations are exactly

~~~math
Q=3^K2^{2(F-1)},\quad h=3^m,\quad N=Qh,\quad
A=\max\{4^K,(3/2)^F\},\quad
S=\left\lceil4(9/4)^f\right\rceil.
~~~

The stronger allowance \(\kappa>2T+2^{36}AfS^2N\) is retained. Neither an R7 height restriction nor the R7 detuning interval is silently inserted into the unrestricted binary branch.

The requested new consequence follows directly, with the stated strictness and constants. The realized-error lower bound and structural threshold give

~~~math
b(x)\ge3\sqrt{\kappa N}
>3\cdot2^{18}\sqrt{Af}\,SN.
~~~

The old BFS3 radius is \(B_f=2^{16}fSN\). Dividing therefore gives

~~~math
\boxed{\frac{b(x)}{B_f}>12\sqrt{\frac Af}\ge6\sqrt2>1.}
~~~

The final inequality uses \(f\le2A\). All quantities divided by are strictly positive. This proves that every constructed NFI1 member actually lies outside the old \(B_f\) box. It is stronger than merely saying the new proof uses a larger allowed radius. The assembly correctly uses this fact to keep old-box attainment separate.

The elementary estimate \(f\le2A\) is valid for all the displayed depths: \(4^K\ge4K\), \((3/2)^F\ge F\), and \(A\ge4\) suffice. Also \(A\le4^{f-1}\) and \(S^2>64A\). These inequalities have substantial slack; no exceptional smallest-depth case is omitted.

## 3. The larger box has a fully paid physical margin

From the one structural threshold, the assembly obtains both

~~~math
\kappa>2^{24}f^2S^2N,\qquad
\kappa>(192A)^2N.
~~~

With \(R=\lceil\sqrt{\kappa h/Q}\rceil\), the square-root argument exceeds one, so

~~~math
R\ge4096fSh,\qquad
QR\ge\sqrt{\kappa N},\qquad
B=16QR\le32\sqrt{\kappa N}.
~~~

The first inequality pays the later pair moves in units of the actual larger radius. The second structural estimate gives

~~~math
3AB\le96A\sqrt{\kappa N}<\kappa/2.
~~~

Together with \(2T<\kappa\), this proves \(T+3AB<\kappa\), exactly the sufficient original source/history physical margin. Since \(A\ge4\), it also gives \(B<\kappa/24<q_{\min}/24\). Thus the source box is inside the Taylor domain. The assembly does not spend the old small radius while constructing points at the new scale.

In the extra reference-profile branch, \(q_j\le8M\) and the reference reciprocal estimate imply \(\kappa u/M\le16\). Hence, for \(\beta=uB^2/(3888M^3)\),

~~~math
\beta
\le\frac{1024\cdot16}{3888}\frac{N}{M^2}
<\frac{5N}{q_{\min}^2}.
~~~

The unrestricted branch has \(\beta=0\). These are the precise bounds used later; the additional reference profile is not needed in the unrestricted branch.

## 4. Ordinary rounding, correction sizes and same-vector gates

The enlarged polytope uses the already feasible two group totals and first-variation value from BFS3. The previous feasible parameters lie inside the new box because \(R\ge16f\). At an extreme point, rank at most three leaves at most three interior coordinates. A nonempty fractional group needs at least two fractional coordinates because its total and all endpoint coordinates are integers. Thus all fractional coordinates lie in one exponent group and can be rounded to adjacent integers preserving that total.

The resulting bounds on \(H(b_0)\), source errors and signed total agree with the source. At least \(u-f-3\) mutable coordinates remain at \(\pm R\), with displacement at least \(4Q(R-1)\).

The transverse pair stays outside the same frozen window; its modulo-three unit derivative depends on the native/PIN residue and is unaffected by the larger box. Its centered finite product lift costs at most \(4N\) per changed source, preserves the two group totals and gives the displayed bound \(|H(\widehat b)|\le24fN/q_{\min}^2\).

For the second pair, the inherited derivative gap is \(\gamma>1/(256S q_{\min}^2)\), with \(d\in\{4Q,8Q\}\) and \(c=dh\gamma\). The exact ordinary ceiling

~~~math
t=1-\left\lceil\frac{H(\widehat b)-\beta}{c}\right\rceil
~~~

places \(H(x)\) in \((\beta,\beta+c]\), including the integer-quotient endpoint. It is a linear first-variation step, not an intermediate-value argument for product. The upper step bound \(c\le8N/(3q_{\min}^2)\) is valid.

The displacement estimate follows from

~~~math
dh|t|
\le256S(24f+5)N+8N
<8192fSN.
~~~

Adding this to the original enlarged-box error and centered product lift gives

~~~math
|x_j-q_j|\le8QR+8204fSN<11QR<B.
~~~

The proof allows the two correction pairs to overlap. Each pair preserves the two group totals and frozen coordinates. The second move is a multiple of \(h\) full native steps, so the already paid global product congruence is retained.

At most four sources move after rounding. Therefore at least \(u-f-7\ge5f-1\ge14\) endpoint coordinates survive, each with displacement at least \(3QR\). This proves

~~~math
3QR\le b(x)<11QR,\qquad
3\sqrt{\kappa N}\le b(x)<22\sqrt{\kappa N}.
~~~

The surviving endpoints give absolute displacement above \(240Q\), while the signed total stays at most \(6Q\), yielding the exact \(39/41\) compensation ratio. The inherited common-box coefficient remains below \(2/3\), because every enclosing box still contains the reference minimum and its exponent-one successor. Thus the R53 transfer is on this actual vector.

The frozen window is unchanged and its width covers exactly every center whose declared past/future history has a phase-zero occurrence. Positive affine propagation keeps those occurrences below \(q_0\le M\), while the physical allowance already gives positivity and basin. All current/native/PIN/future claims, the oldest-past extra-digit qualification, and the absence of a global overlap claim are retained.

The nonreference fixed root precludes full joining, and zero moment precludes exactly one false assigned seam. The first-loss interval remains the inherited UFLOSS application on that unchanged root, not a new independent obstruction. In particular, no choice of a new prescribed wrong exponent or a dense true-join pattern is imported into NFI1.

## 5. The two necessary inequalities and the supply statements

The realized displacement gives

~~~math
\frac{8b(x)^2}{\kappa q_{\min}^2}
\ge\frac{72N}{q_{\min}^2}.
~~~

The ceiling step gives \(0<H\le(8/3)N/q_{\min}^2\) in the general branch and \(0<H<8N/q_{\min}^2\) in the reference-profile branch. Hence NFI-A.3 holds on the same vector, using its realized maximum error.

In the second branch, \(B<M/24\) and \(M/8\le q_j\le8M\) put sources and references inside \([M/16,9M]\). The large threshold also ensures \(M\ge16\). Since \(V(x)\le uB^2\), the definition of \(\beta\) proves

~~~math
\frac{V(x)}{3888M^3}\le\beta<H(x).
~~~

This checks the particular adopted AOP-R55.2 lower bound and the displayed coarse Taylor upper bound together. Neither argument identifies \(H(x)\) with its actual curvature remainder. The assembly correctly leaves exact product, product sign, and survival of every sharper R55 condition unproved.

The upper-convergent supply calculation uses the earlier sufficient equal-depth growth inequality, which makes the structural term less than \(u/12\). The revised \(u>12T\) gives \(2T<u/6\), and \(\kappa>u/3\) pays their sum. Counts and proper histories remain visible.

The extra reference-profile supply is correctly typed to the separate R7 population. On that population \(0<\eta<6/u\), with \(\eta\le1\) eventually, the convex chord inequality \(2^\eta-1\le\eta\) gives \(\kappa>u/18\). Fixed or sufficiently slow growing depths can meet the pointwise threshold. This is a new constructed assignment on that word population, not the lead's old saturated vector with its distinctness, density of true joins, controlled wrong valuation, positive product sign or linear-support repair conclusion.

## 6. The old-box spacing limit and exact same-pair criterion

The selected-pair mesh calculation is correct:

~~~math
c>\frac{N}{64S q_{\min}^2},\qquad
\frac{W_f}{c}
<\frac{2^{41}f^2S^3N}{\kappa},
\qquad
W_f=\frac{8B_f^2}{\kappa q_{\min}^2}.
~~~

At fixed depths the last expression tends to zero along the stated close-row supply. This defeats the sufficient rounding guarantee into the old interval; it does not prove that the actual affine offset misses it. The assembly retains that distinction.

After freezing the occurrence window, both group totals and each coordinate's residue modulo its native period times \(h\), same-group basis differences generate exactly the displayed rational gcd lattice for \(H\). Its image is affine. A small homogeneous gcd does not establish interval membership of the affine residue, and even membership does not provide bounded integer coefficients. This is the stated sufficient subfiber, not every possible moment/product repair.

For the ordinary-pair criterion, the actual unchanged outside reduces to positive coprime odd three-units \(A_o/B_o\). With even positive source sum \(S_{\rm p}\), expansion gives

~~~math
D_oP=A_o(3S_{\rm p}+1),\qquad
D_o=2^{2e}B_o-9A_o.
~~~

The integer \(D_o\) is odd and a three-unit, and \(\gcd(D_o,A_o)=1\). Thus positive ordinary completion requires \(D_o>0\) and \(D_o\mid3S_{\rm p}+1\). When those conditions hold, \(P_*>0\) is an integer and the two algebraic candidates have the assembled discriminant and root formula. A square discriminant has even square root because \(S_{\rm p}\) is even, so ordinary root integrality is automatic at that stage. Positivity follows from \(P_*>0\), \(S_{\rm p}>0\), and \(\sqrt\Delta<S_{\rm p}\). The labeled native congruence still enforces the original residue and all designated histories.

The explicit basin/cap interval and optional \(B\)-error interval are necessary parts of admission. Every declared state is affine with positive slope in its own source; after substituting the second source as \(S_{\rm p}-r\), both sets of bounds give the asserted interval intersection. One root's congruence modulo \(2^{e+1}Q\) enforces the other's original labeled congruence. No extra coordinatewise factor \(h\) is needed when exact product is imposed.

Both editable centers lie outside the frozen occurrence window. The root and every phase-zero occurrence center remain unchanged. At least \(u-f-9\ge12\) large endpoints survive a further two-source replacement, and the signed total is unchanged. Hence R53 continues to hold on any admitted pair repair. This remains valid in any common positive enclosing box, by the same reference-minimum coefficient argument.

The already paid ternary congruence only constrains the displayed product residual modulo \(3^{K+m}\). Since \(D_o\) is a three-unit, it does not supply divisibility at primes of \(D_o\), an ordinary square, or labeled physical admission. The assembly correctly presents an exact fixed-outside selector, dependent on AOP-R56, with no successful pair or uniform rejection claimed.

## 7. CP1–CP3 and reduced outside height: faithful conditional transfer

The CP-A.1 algebra and its positivity conclusion agree with the separate CP1 review and its governing supplement. The revised §8.4 now explicitly assumes a zero-moment baseline. Fixed sum preserves that zero moment because the change is exactly \(((3-2^e)/2^e)[s+t-S_{\rm p}]\). On the lead's attained saturated vector, the gap of order \(u^{-1}\) dominates every pair's positive-infinity capacity of order \(u^{-2}\). The resulting two real algebraic sources have opposite signs, despite the compatible ternary parameter root on a suitable same-current pair. This remains a dependent specialization of the stronger lead repair-support theorem.

The Q22 passage retains the missing actual outside trajectory as an explicit assumption. Under it, \(\nu_3(z-q_j)>K=\nu_3(z-1)\) gives \(\nu_3(q_j-1)=K\), and the displayed reference-slope difference has order \(r_I=K\). The swapped ordinary boundary sources preserve their native/PIN-\(K\) classes and the stated immediate phase caps. They do not by this argument preserve an exact minimum PIN depth, reconstruct a full outside, or pay all occurrence-root/history conditions.

The normalized boundary defect is exactly a three-adic unit times \(\tau(\tau-c)\) with \(c\) a three-unit. Its two residue roots are simple. After the assumed attachment, the full native defect differs by the unit \(X_{\rm out}/(16r)\). The assembly correctly distinguishes algebraically attained boundary roots from a full-word native construction, and keeps the strict \(K>r_I\) theorem unchanged.

Finally, the reduced outside-height inequality follows from ordinary coprime divisibility on a nonempty free-block set. The assembly explicitly treats the empty-free-set case separately. If the outside consists of the original complementary true intervals, each ratio telescopes; its terminal and start carry exactly the next free-entrance and preceding free-terminal caps. Their unreduced products already satisfy the coarse bounds, and reduction cannot increase them. Empty intervals contribute one. No equality between newly selected free values and frozen neighboring endpoints is needed for that cap observation.

Thus the assembled §8 faithfully gives one attained enlarged-carrier necessary interval and then identifies the still-unpaid exact ordinary pair conditions. It does not exclude a variable-outside union, construct an exact-product assignment satisfying every gate, or promote the new work to canonical status. The separately reviewed first-loss attribution, UF3 premises, R55 endpoint limitations and peer-source scopes remain intact.
