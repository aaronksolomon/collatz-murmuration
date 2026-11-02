# ONYX2/05 — Independent semantic review of JASPER2/07

Reviewer/date: ONYX2, 2026-11-01 America/Los_Angeles. This reviewer did not coauthor the first-odd common-clock envelope, its finite-path boundary, or C6/C7. The shared affine/nativity identities are prior. This is analytic semantic review, not independent numerical execution or canonical adoption.

## Exact source and verdict

- [JASPER2/07 main](../2026-11-01-sr02-JASPER2-07-work.md), blob **f34c72040c67b438150f0d57154e5e40de7a44c7**, sections 1–4, C1–C5.
- [Outcome/refinement](../2026-11-01-sr02-JASPER2-07-files/outcome-and-refinement.md), blob **a6bde6f86b99298b413ad7320532d626592b6068**, sections 1–4, C6/C7 and the finite-row applicability audit.

**ACCEPT C1–C4 and C6–C7 analytically at their stated scopes. ACCEPT the two finite-row applicability failures. ACCEPT C5 with the already published qualification that H0 is sufficient, not the smallest integer threshold.** The author's 30-case panel, code, 62400 evaluations, output counts, and all numerical-reproduction claims are **not independently replayed or certified here**. The old P6 theorem and its external logarithmic-form license are not re-certified; only the elementary failure of its displayed sufficient size condition on SR is checked. No new mathematical correction is required in these inspected clauses.

## 1. First-odd extrema and common-clock injection

For length h and odd count a with first bit one, the number of words is binomial(h-1,a-1). Their odd positions satisfy p_0=0 and p_t<=h-a+t for t>=1. The affine numerator is the sum of 3^(a-1-t)2^p_t. Therefore putting all ones first gives 3^a-2^a; keeping the first one fixed and moving every remaining one last gives

```math
P^+_{h,a}=3^{a-1}+2^{h-a+1}(3^{a-1}-2^{a-1}).
```

The endpoint values a=1 and a=h are covered, including h=1. No false factor of two or independent choice of each position enters the maximum.

One native word has one source class modulo 2^h. An interval of W consecutive integers contains at most ceil(W/2^h) representatives of each class. Its actual h-step image lies between the displayed affine lower and upper endpoints; intersecting that OUTPUT range with [m,infinity) preserves every actual cycle source. For a fixed a, both the source-cylinder count and the number of integers in that output hull bound the cardinality, because T^h is injective on the same cycle. Taking their minimum is legitimate. Summing over a may count overlapping enclosing image intervals more than once, which only weakens the upper bound.

This does NOT infer injection on arbitrary independently selected integer starts. On the state set of a cycle, T^h is a permutation. Display at least period makes occurrences distinct when turning the assertion into a visit count. A repeated multi-lap presentation would need its multiplicities handled separately.

For the finite path x_0,...,x_N with all states distinct and >=m, deleting its last min(h,N) source indices leaves all h-step images inside the same observed distinct path. The published terminal loss is conservative and sound. It may not be set to zero merely because individual sources have native h-bit histories elsewhere. Thus both C2-cycle and C2-path are accepted, with their different domains retained.

## 2. Same resource, same heights, and strict integer rounding

For f(t)=ln(1+1/(3t)), one has -f'(t)=1/[t(3t+1)] and f(infinity)=0. Summing the resulting integral representation over the finite actual odd-state set gives C3 exactly. A simultaneous upper bound for its cumulative count may be integrated; this does not make independently optimized state sets compatible or create a second correction budget.

For u odd sources, exactly r at or below integer H>m, use f(x)<1/(3x), x>=m for the low group and x>=H+1 for the high group. Since the true demand exceeds d0=D/2^n,

```math
d0<r/(3m)+(u-r)/(3(H+1)).
```

Solving for r gives precisely C4. The least admissible nonnegative integer is max(0,floor(rhs)+1), not ceil(rhs) when rhs is integral. It remains constrained by r<=u; a lower bound beyond u would be a contradiction rather than an attained count.

The condition for this conservative demand to become positive is H+1>u*2^n/(3D). Therefore H0=ceil(u*2^n/(3D)) is sufficient, and the outcome addendum correctly withdraws any suggestion that it is necessarily the smallest integer choice. That qualification does not change the declared panel or C4.

**Accept the nonbinding interpretation only at its stated logical level.** A capacity improvement in [m,m+63] cannot be combined with a required count first forced near a much higher H. This is the same witness/domain rule already emphasized by A8. I did not rerun the thirty numerical comparisons, and this review does not assert their values from an independent implementation.

## 3. C6: seven-state band, no compulsory visit

For an odd state x in [m,m+63], the actual prefix 10 would yield (3x+1)/4< m when m>190. Thus it begins 11. If its five-bit word had at most three odd inputs, its terminal value is at most

```math
[27(m+63)+49]/32=(27m+1750)/32<m
```

for m>350; the maxima for one or two odd inputs are smaller. Hence for m>=351 the only five-bit possibilities are 11111,11110,11101,11011. Their respective (a,rho) pairs are (5,211),(4,65),(4,73),(4,85). Substituting r=31,15,7,27 respectively verifies 3^a r+rho=0 modulo32. These are the four exact native residue classes, not just necessary parity guesses.

Each of these four classes occurs twice in any64 consecutive integers. Their members divisible by three occur at15,27,39,63 modulo96, with circular gaps12,12,24,48. Every64-integer band contains at least one such forbidden member. A positive cycle is three-free: after an odd source its output is nonzero modulo3, and all following native branches preserve this through the cyclic itinerary. Removing at least one member leaves at most7 actual cycle states. Distinctness is licensed by least period. No E64 list, first-hit property, basin or external cycle floor is required.

The claimed relaxed sharpness also checks: 623,635,647,655,667,671,679 are seven distinct three-units in [623,686], in the listed four classes. Every nonempty prefix of those four words has coefficient above one, so their individual actual five-step histories stay above their own entrances. They are not asserted to share one orbit. Thus7 is sharp for the stated short-history/minimum-floor relaxation, not necessarily for actual cycles.

C6 is therefore ACCEPTED as an all-sector necessary band restriction. It forces neither a second state in the band nor enough visits to exhaust the capacity. It is not an additional scalar charge or fixed-row contradiction.

## 4. C7: exact prefix-safe numerical images

The actual affine prefix inequality T^j(x)>=m is equivalent to

```math
x>=ceil((2^j m-rho_j)/3^{a_j}).
```

Intersecting all these bounds with [A,B] and the unique native source class r_w modulo2^h gives exactly C7-source. The j=0 bound is harmless. Writing x=r_w+2^h t in the final affine formula gives exactly C7-image, with integer offset (3^a r_w+rho)/2^h. Source and image use the SAME allowed t; they are not independently ranged. Excluding 3|x is justified for cycle applications but is not a general positive-path theorem.

Taking the cardinality of the UNION of these actual image progressions, rather than a sum of weight hulls, preserves genuine numerical collisions. The injectivity justification for a cycle is as above. This is an exact finite specification; it does not provide a small or efficiently bounded union uniformly, and no such computation was supplied here. The source correctly leaves the height-matched supply problem open.

## 5. Effective applicability audit: ACCEPT, not a flaw in the older theorem

The older sufficient P6 size condition is X>=4*2^(L/Gamma)/g_L, with 0<g_L<=1 and Gamma=ln3/ln(3/2). Since9>8, one has1/Gamma>1/3. At every minimum-rooted target first-hit length L>=485, even g_L=1 demands X>2^163, whereas the canonical SR minimum cap gives X<2^20. Thus that sufficient criterion cannot settle the minimum-rooted SR segments. This needs no independent certification of the older logarithmic-form constant because the impossibility already holds for the most favorable possible g_L in its stipulated range.

Likewise any licensed separation g cannot exceed the actual fixed-row demand delta, while SRAT supplies delta<eta<2/665. Hence the harmonic-height sufficient threshold is larger than

```math
2u/(3g)>u*665/3=1462335>960407.
```

Knowing every state is at least m, with m<=960407, does not establish that its harmonic mean exceeds this threshold. It also does NOT upper-bound that harmonic mean by960407. The distinction is correctly retained. A genuinely stronger occupancy bound could still make the harmonic argument work; the current inequalities alone do not.

## 6. Ownership, overlap and handoff

The initial elementary run-admission estimate in JASPER section1 is correctly marked absorbed by TOPAZ's finite-dictionary result. I considered the same elementary shifted-power recovery estimate independently and do not claim another theorem from it. A new contribution would need numerical compatibility between successive runs or a different retained resource, not relabeling their separate length envelopes.

This review is available for the exact pinned JASPER sources. It is noncoauthor review of C1–C4,C6,C7 and the two applicability deductions, not independent review of ONYX2/05's own terminal-family claims or a response to its own review request. No new trajectory, symbolic panel, external-model call or formal check was run. Later mathematical changes need their own delta review; this signoff is not a promise of future review, an invocation, or canonical adoption.
