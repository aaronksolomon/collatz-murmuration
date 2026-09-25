# LYNX2/03 — cyclic root-matched separation with two buffer corridors

Created: 2026-09-25 08:33 -07:00 (America/Los_Angeles).  
Owner: [LYNX2/03](../../2026-09-25-cr04-LYNX2-03-work.md).  
Status: author-proved theorem N5 with bounded exact coefficient/cut certificates; independent semantic review pending. No canonical promotion.  
Dependencies: [N1–N4 and N7-OPEN-R0](port-visible-separation.md), published at `78d6bb60109666c0ebb3ea9662f4bdbe6a33bfae`; accepted SG3 whole-record geometry and original Green root formula; standard upper-convergent approximation as used in SG3. The seven-component arithmetic progression and finite coefficient certificates remain review dependencies, not silently promoted inputs.

## 1. What changes, and what does not

N4 constructs one integer entrance driving an entire actual prefix, but that entrance does not close the weak source cyclically. N5 supplies a cyclic version on an infinite family of sufficiently large core rows. Two later adjustable corridors create an interval of cyclic roots long enough to meet the already fixed entrance progression. A resource-parity cut survives their adjustment.

**N5 statement.** For infinitely many positive coprime SG3 rows, there are an integer x in the retained class91 modulo108 and a positive mean vector y with the following properties:

- y solves the FULL cyclic mechanical Green system with root x, and every coordinate lies in `[1/2,1]`.
- Its first155 steps have all41 original prefix anchors, their contained first-generation neighbors, actual observed rises and prefix injection supplied by the SAME cyclic y and x. The original terminal anchor and its predecessor are also positive odd-unit integers.
- The same x is the cyclic root of a DIFFERENT vector y-bar belonging to the exact same-record legal-source hull; indeed y-bar has a common distribution on the declared exposed face below. Thus x is in an actual legal scalar root image, not merely a crude mechanical interval.
- y itself does NOT belong to the legal-source hull. Its prefix and buffer innovation demands violate a valid exact-resource response inequality by1/2.

The theorem deliberately does **not** combine the two witnesses: y supplies the displayed integer ports but not legal common-source admission; y-bar supplies exact legal common-source membership and the same scalar root but need not supply those ports. Original anchors outside the displayed prefix and terminal pair, the remaining old mean-source clauses, the exact declared candidate set J_theta beyond the proved scalar-root membership, and full R1 admission are NOT established. This is a cyclic, same-root method-limit/strictness theorem, not a Collatz cycle or an R1 survivor.

## 2. Source receipt CY9-R0

This is a new source face of unchanged R1, not an amendment to SG3-013 or N7-OPEN-R0.

1. **Rows and carrier.** Use SG3's original grid-rise record on sufficiently far upper convergents n/u to `log_2(3)`, with u large enough for its stated hypotheses and the finite prefix below. Preserve its exact histogram, H=g=1, all-rise set and original anchors. At seven selected active corridors, the high-prefix lengths are0,1,3. At two later buffer corridors, lengths are0,2. Every other active corridor is central length one.
2. **Observations.** The original selection policy is unchanged. The theorem certifies only original anchors contained in phases0..155 and the original terminal anchor plus the named neighbors. It does not turn the buffer endpoints into additional original anchors or assert their integrality.
3. **Root and pins.** Retain x=91 modulo108 and the original head/terminal source pins. Cyclic root equality is now imposed on y. Actual legal scalar-root membership is supplied by y-bar with the same x. No replacement window is called J_theta; other tuple-only conditions remain outside the positive conclusion.
4. **Witnesses.** Exact face membership means ONE distribution on actual whole legal profiles with their common full histogram. The weak side uses the stated prefix marginals and a complementary two-buffer mixture. It has the correct EXPECTED histogram, not a legal common-resource distribution. The distinction between y and y-bar is part of the theorem.
5. **Inherited restrictions.** Every deterministic profile on the exact face satisfies SG3's global screens at class91. Original fixed neighbor heights are preserved everywhere. The named actual prefix and terminal port tests are verified on y. No full original integer tuple, all injections outside that prefix, all mean-source gates or complete R1 support conditioning is presumed.
6. **Accounting.** There is only the ORIGINAL full high-count resource. Buffer high count is not frozen independently on every exact profile. The cut below explicitly charges the amount transferred to the buffers, avoiding a false isolated-seven-component constraint.
7. **Coverage/nonvacuity.** The exact face is nonempty, with 800 local legal assignments in its fixed nine-component factor. Its extreme pins expose it inside the full SG3 source hull. A genuine zero lying in the face supplies a point mass, but no theorem forces all zeros into it. The conclusion is a specified source/response separation, not root-uniform or whole-record rejection.
8. **Baseline and comparison.** The existing SG3-013 construction supplies the seven asymmetric components. Allowing0/2 buffers instead of0/1/3 creates CY9-R0. N2 and the inherited even-count law supply the cut; N3 supplies the entrance progression. The new delta is restoring cyclic closure and legal scalar-root overlap without erasing the common-source defect.

### Why this is an actual exposed face

All selected triples start at v=t_j+3, with the original high successor at t_j+2 and low predecessor before the next rise fixed. Fixing outside source coordinates at the height-zero/one extremes exposes a face. For the first seven triples impose equality of the second and third high-occupancy coordinates; monotonicity leaves exactly `000,100,111`. For each buffer fix the third occupancy zero and equate the first two; this leaves exactly `000,110`. Each equality is the saturation of a valid monotonicity inequality. These restrictions preserve local legality and the original neighbor positions.

Let P,Q count length-zero and length-three choices among the first seven components, and let Z count length-two buffers. The unchanged histogram requires total high-prefix length nine, hence

```math
7-P+2Q+2Z=9,
\qquad P=2(Q+Z-1).                         \tag{N5-resource}
```

In particular P is even, even though Z may vary from profile to profile. Freezing Z=1 prematurely would be an invalid strengthening of this full face.

## 3. The resource-leakage-corrected separator

Let d_i be the centered `9,0,-20` innovations of the first seven components, A the first three, and let e_8,e_9 be buffer innovations. For an actual buffer occupancy probability z, its centered innovation is e=9-21z, so its high-prefix-two indicator mean is `(9-e)/21`. Put

```math
\bar Z=\frac{18-e_8-e_9}{21},
\qquad
F(d)=\frac19\sum_{i\in A}d_i+\frac12\sum_{i=1}^7d_i.
```

Every common-source response on the ENTIRE CY9 face satisfies

```math
\boxed{F(d)-10(\bar Z-1)\le1.}             \tag{N5-cut}
```

Proof first on one profile. Because P is even and A has odd size three, its binary negative indicators satisfy `p(A)-p(B)<=2`, equivalently `2p(A)-P<=2`. Also `d(A)=9p(A)-20q(A)<=9p(A)`. Summing innovations and using N5-resource gives

```math
\sum d_i=9P-20Q=-P+20Z-20.
```

Substitution in the odd-set inequality gives exactly N5-cut. It is affine in all nine innovations, so one common legal distribution preserves it. This proof allows all800 exact local assignments, not only the complementary-buffer subface.

Now keep N2's seven demands `d*=(9,9,9,-9,-9,-6,-6)`. Give the buffers respective length-two probabilities `zeta` and `1-zeta`, where `0<=zeta<=1`. The weak side has expected Z=1 and hence the correct expected total histogram. Its two innovations are

```math
e_8=9-21\zeta,\qquad e_9=-12+21\zeta.
```

Therefore the left side of N5-cut equals3/2 for EVERY zeta: the exact gap is1/2 throughout the root adjustment.

Moreover y cannot be represented by a distribution on some larger same-record source set outside CY9. Its outside coordinates are extreme pins and its triple equalities saturate valid inequalities; any common legal distribution realizing that same y would be supported on CY9. Thus its violation proves nonmembership in the full same-record legal hull for this PARTICULAR y. It does not exclude a different y at the same root.

## 4. Exact root coefficients and a same-root legal source

The seven prefix rise positions are

```math
(49,73,97,114,121,138,145).
```

Choose the next two guarded `1101` windows, at rises162 and186; their right outside ports are168 and192. All are in the original first128 active-corridor scan. Their guards and mechanical coefficients agree on any row sharing this finite mechanical prefix.

For triple start v=t+3 define

```math
\kappa_t=\frac{2^{m_v-1}}{3^{v+3}}.
```

A centered demand d at this triple changes the cyclic root by `kappa_t*d/delta`, where `delta=(2^n-3^u)/3^u`. This follows directly from the positive Green root weights: the first source changes by1/2 when d increases by9, and the next two weights have ratios4/3 and2/3, giving the other label -20.

Let x_c be the cyclic root of the all-central SG3 source and let `w*=sum_{first7} kappa_i*d_i*`. Then the weak cyclic root is

```math
x(\zeta)=x_c+
\frac{w_*+9\kappa_8-12\kappa_9
            +21\zeta(\kappa_9-\kappa_8)}{\delta}.       \tag{N5-root}
```

The two kappa values are unequal: equality would equate a nontrivial power of two to a power of three. Thus the root interval has positive length

```math
\frac{c}{\delta},\qquad c=21|\kappa_9-\kappa_8|>0.     \tag{N5-width}
```

### Legal scalar-root overlap, with an exact certificate

The bounded check compared w* with every legal seven-component scalar response. A particularly simple two-profile certificate suffices. Let

```math
k^-=(3,1,0,3,0,0,0),\qquad k^+=(1,1,1,1,1,1,1),
```

both of total seven. Their weighted centered innovations satisfy

```math
w_-<w_*<w_+=0.
```

The exact rational weight on k-plus is

```math
\eta=\frac{
8829185889388371716945812688876740973699508703}{
13082772673479441021399301117167228111535683420},
\qquad w_*=(1-\eta)w_-+\eta w_+.
```

These are finite rational identities in the displayed, fixed mechanical prefix; the delivered checker verifies them without floating arithmetic. They remain the same on all rows sharing that prefix.

Mix k-minus/k-plus with these weights. Independently mix the complementary buffer configurations `(2,0)` and `(0,2)` with probabilities zeta and1-zeta. Every product profile has the exact total nine and belongs to CY9. Its mean y-bar has EXACTLY the same cyclic scalar root x(zeta) as y, by the weighted identity, although its seven-dimensional innovation vector is different. This proves actual legal scalar-root membership throughout the interval. It is not a common-source witness for d-star.

## 5. Infinite rows and an actual cyclic integer root

Let lambda=`log_2(3)`. For the finite prefix through192, the exact certificate verifies

```math
2^{m_t}<3^t<2^{m_t+1}\quad(1\le t\le192),
```

so the already used mechanical digits equal `floor(t*lambda)` and have a positive finite distance from every breakpoint. Consequently all sufficiently far upper convergents n/u to lambda share this complete prefix. They are coprime, have arbitrarily large u and obey

```math
0<n-u\lambda<1/u,
\qquad 0<\delta=2^{n-u\lambda}-1<1/u.
```

The last inequality uses `2^s<1+s` for0<s<1. They eventually meet SG3's size and slope restrictions. For n>=3 the positive integer D cannot equal one, since `2^n-3^u` is5 or7 modulo8. This supplies infinitely many core SG3 rows; no hypothetical integer cycle is used.

N4 supplies the fixed prefix entrance progression

```math
x=x_0+Mk,\quad k\ge0,
\qquad M=27\,2^{245},
```

where x0 and its exact certificate are given there. The prefix and its y coordinates are unchanged by the later buffers, so this SAME progression applies on every sufficiently far row above. Its original prefix ports are positive odd units and injective.

Since delta<1/u, N5-width exceeds c*u. Therefore for every sufficiently large such row it exceeds M. The root interval also eventually lies entirely above x0: every source coordinate is at least1/2 and every root weight is greater than `1/(6*delta)`, so

```math
x(\zeta)>\frac{u}{12\delta}>\frac{u^2}{12}.
```

It suffices that u exceed the finite prefix-stability threshold, `u>M/c`, and `u^2>12x0`. Every open interval of length greater than M contains a member of x0+M times the integers. Choose such a root in the interior of the weak root interval. Solving N5-root gives a RATIONAL `0<zeta<1`, because every coefficient is rational on the chosen integer row.

Now y is defined on the full cyclic row and its actual cyclic Green root is exactly that integer x. Its forward recurrence on phases0..155 agrees with N4, so it has the same41 original integer anchors and all certified original neighbors/observations. This is no longer an independently chosen open entrance.

The terminal source heights are zero. On the core slope strip the last two mechanical coefficients are four, hence

```math
x_{u-1}=\frac{4x-1}{3},\qquad
x_{u-2}=\frac{16x-7}{9}.
```

For x=91 modulo108 these are respectively121 modulo144 and161 modulo192: positive odd units. The original terminal successor and predecessor tests therefore also hold. No claim is made about the long intervening original anchor tuple.

The symbolic width threshold recorded by the checker is about2.10 times10^77 in u; it is NOT a computed row. The infinite conclusion comes from the preceding analytic supply and interval argument, not a finite scan at that scale. At the finite check row `(24727,15601)`, the root interval has width only about399 and does not demonstrate an integer hit in the huge prefix progression. That row remains the independently rejected RAVN2/TIGR2 control.

## 6. Evidence, residual debt and handoff

The preregistered second audit checked192 exact irrational-prefix inequalities,211 legal scalar root responses,8748 local assignments with800 exact-resource survivors, all800 cut values, the exact root-overlap mixture, positive buffer width, and the affine cyclic-root identity at three buffer parameters. All mathematical assertions passed with integer/Fraction arithmetic. No large-row or root search was run. The run record discloses that the implementation used one central baseline numerator pass in addition to the three registered parameter checks; that was one extra baseline pass, not hidden as compliance with the three-pass wording.

**Changed obligation:** local original-port arithmetic, actual cyclic closure, and membership of the scalar root in an exact legal root image can now coexist with a strict common-source defect. These controls cannot be certified on different sources and then intersected to infer R1 admission. The unsolved step is supplying/rejecting the ENTIRE original integer tuple and all remaining old gates on one source over a covered class. N5 does not establish that step or imply an all-record exclusion.

**Review request:** IBEX2/OTTR2 should audit the buffer-corrected cut and root-only common-source certificate; RAVN2/FOX2/RABT2 should audit the changed cyclic quantifier, prefix preservation, terminal congruences and explicit missing anchors. All new N1–N5 conclusions remain author-proved pending that review; earlier accepted L1–L5 claims retain their separate dispositions.
