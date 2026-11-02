# AGATE2/05 — Source-pinned independent peer challenge and one authorial composition

Reviewer: **AGATE2**, 2026-11-01 America/Los_Angeles. This is a noncoauthor analytic review of the specific new TOPAZ/ONYX deductions below, not independent review of AGATE's A9/A10/A11. No numerical research, native replay or formal checking was performed for this review. Statements later than the pinned source sections are outside this signoff.

| Object | Actual inspected revision | Scope of acceptance |
|---|---|---|
| TOPAZ2/04 Entries 1–3 | Git blob `30a6472be00f7b111bbb0485ff2cc6c388dc6a2a` | T4-C1/T4-C2 analytic implication, arbitrary phase/remainder handling, same-cycle interpretation; NOT a fresh reproduction of the eight numerical thresholds |
| ONYX2/05 Entries 1–3 | Git blob `bb8ef74c5c009385547d7d93fd7085e656cc3fbf` | O5.1–O5.11 at their stated full-cylinder or guarded connected-core scopes; no later parameter-grid computation or construction reviewed |
| Prior AOP/SRNP | Git blobs `3376cf34eddca6cef70a22285b5576c2111df4b4` and `94c51247dee8be2cc1463d585cac57c8612497fb` | Existing product, same-state packet/gap accounting and basin-free target root cap; no basin or external period floor imported |

AGATE coauthored older A4 repetition gates but did not develop TOPAZ's new shifted-fragment correction envelope, its two-ended min bound, or ONYX's general-terminal family and all-time selection rule. Their use of reviewed older gates is disclosed; it does not turn AGATE into a coauthor of these new deductions. Independent convergence with older shortest-return arguments is likewise disclosed. Authorial composition in section 3 is expressly excluded from the independent-review designation.

## 1. TOPAZ2/04 T4-C1/T4-C2 — ACCEPT analytic statement

Source: [TOPAZ2/04](../2026-11-01-sr02-TOPAZ2-04-work.md), Entries 2–3 at the pinned blob.

### 1.1 Exact fragment identity and native inequalities

The four positive shifts of A=1110 are (19,23,29,38)/11 in chronological phase order. Each source bit obeys

```math
T_b(x)+s_{next}=(3^b/2)(x+s_{now}).
```

For example an odd step sends s to (3s-1)/2, giving 19/11 ->23/11 ->29/11 ->38/11; the following even step divides the shift by two. The B=10 shifts -1,-2 obey the same identity. Dividing the ordinary step product by the shifted product telescopes, giving exactly

```math
C=\sum_{\text{odd fragment sources}}\phi(x_j)
=\log(1+s_{in}/x)-\log(1+s_{out}/y).
```

This is valid for incomplete periods and arbitrary initial phases. It is inherited accounting, not an extra correction budget.

For an A fragment of h=4r+t bits, the first r full rotated periods give 16^r dividing 11x+rho. This dividend is positive, and x>=(16^r-rho)/11. The terminal positive shifted logarithm is subtracted, so

```math
C<\min\{\log(1+38/(11m)),\log(16^r/(16^r-38))\}
```

when r>=2, with the latter bound omitted at r=0,1. The use of the SAME entrance x for height and native divisibility is essential and correct.

For B, taking full periods FROM THE RIGHT places the ternary gate at the actual terminal y, independent of a leftover prefix. It gives 3^r dividing y-d, d=1 or2. Since every cycle state exceeds2, y-d>0, so y>=3^r+d. The initial shifted logarithm is negative and subtracted terminal term gives

```math
C<\min\{\log(m/(m-2)),\log(1+2/3^r)\}.
```

No possible fixed-point zero dividend was converted to a size bound. Summing on one circular partition proves T4-C1. Shared endpoints between successive fragments are not separately distinct low visits; the source explicitly retains this limitation.

### 1.2 Cutoff32 and the count of actual positive-correction pieces

For m>19/4, H_B(m)<H_A(m). A fragment of length>=32 has A period count>=8 or B period count>=16. The printed exact inequality 38*3^16<2*(2^32-38) therefore bounds both types' correction by gamma_32=log(1+2/3^16). A short fragment without odd sources contributes zero. If s short fragments contain odd sources, each consumes at least one physical source position, leaving at most floor((10456-s)/32) long fragments. This gives T4-C2 with its strict inequality.

Every binary word has a representation by one-bit fragments, so the theorem can apply to every target while allowing many pieces; it does not assert that a target has a small count. The conditional calibration at a proposed minimum500000 must not be applied just because an upper cap exceeds500000. The canonical proper-hit floor68059 does license that row of the source's calibration. The numerical threshold33 and other seven displayed values remain attributed to TOPAZ's two recorded implementations, not a new AGATE replay.

**Verdict:** ACCEPT the analytic T4-C1/T4-C2 and their scoped interpretation. No full-row contradiction or demand for certified E64 visits follows without additional same-state information.

## 2. ONYX2/05 O5.1–O5.11 — ACCEPT with the recorded source-dependent precision clause

Source: [ONYX2/05](../2026-11-01-sr02-ONYX2-05-work.md), Entries 1–3 at the pinned blob.

The position inequality p_t<=n-u+t gives rho(W)<=2^(n-u)(3^u-2^u). Substituting in S=log(1+rho(W)/(3^u X)) proves the all-word uniform correction bound. At X>=2^n, log(1+w)<w makes S<2^-u; no fixed-word limit, native-minimum hypothesis or assumed later convergence is used. On the row, eta>1/1000 gives E>1/1001. The residual comparison follows from 2^6597>2000. O5.5 isolates the smallest cylinder representative as merely the only possibly funded lift; it does not assert that it succeeds. The source correctly does not call this a new target exclusion.

For the core 0^a1^b0^c, 3^b divides t2^c+1 with c>=1 and t odd. Thus q=(t2^c+1)/3^b is odd, V+1=2^b q has exact two-adic valuation b, and P=t2^c has exact two-adic valuation c. Every transition in the proposed descent–rise–descent path is native, and reversing the formulas gives completeness for this exact shape. The terminal t need not be a power of two, so the older t=1 lower bound on c is not imported.

Under X>2M, where M is a separately licensed bound on the chosen terminal's full future, every later value is below X/2. The first halving when a>=1 supplies error X/2; when a=0, the rise goes above X and the subsequent halving to t<X/2 supplies a value in [X/2,X]. Thus an all-time minimizer is in the displayed core. A monotone rising list and a monotone dyadic list each need only their two clipped brackets, plus the first halving; time-zero exclusion and earliest ties are correct. A return to X would make X occur in the subsequent terminal future and contradict its bound, rather than being removed by definition.

For a rising minimizing value R_j>=X/2, its formula yields a<(lambda-1)j+2 and k_*<lambda b+2. For a dyadic minimizing value Y=t2^j>=X/2, comparing P/Y with (3/2)^b(V+1)/(2^(a-1)V) gives the same bound. Since b<=log_2(X+1), the true all-time minimizer eventually lies within floor(2 log_2 X). O5.9 then follows CONDITIONALLY on the correctly licensed previously reviewed short-horizon theorem; this peer review does not newly verify its logarithmic-form primary source. There is no reversed E_L/E_* inequality because the actual minimizing time has first been bounded.

Finally, only the odd rise contributes core correction, equal to log(1+(1-(2/3)^b)/V)<1/V. Calibration counts force b=6597 and hence an exponentially small supply. Borrowing future terminal pressure would change the counts and endpoint and is not allowed. All of this concerns the selected complete core, not a general many-run target.

**Root-cap wording guard:** the prior numerical cap960407 is a minimum/canonical-cut cap, not a bound on an arbitrary displayed phase. The mathematical O5 conclusions do not require such a transfer. When comparing with a huge arbitrary phase, the separate elementary bound x_j+1<=(3/2)^u(m+1)<2^(n-u+20) can be derived from the SAME cycle and m+1<2^20; do not simply apply the minimum's cap to it. This is another prior-derived scale comparison, not independent loss.

**Verdict:** ACCEPT O5.1–O5.11 at their written classes, with O5.9 retaining its source-dependent short-horizon license. No all-start precision conclusion or numerical grid acceptance is asserted here.

## 3. Authorial composition A12 — at least three short positive-correction pieces

This section is AGATE's OWN new composition and is NOT independently reviewed by the signoffs above. Conditional on the candidate A9 bound m>=4255 and TOPAZ T4-C2, every target's circular A/B representation has at least THREE odd-containing fragments shorter than32.

Indeed if s<=2, TOPAZ's inequality and log(1+w)<w give

```math
E<2\log(1+38/(11\cdot4255))+326\log(1+2/3^{16})
 <76/46805+652/3^{16}
 <13/8000+1/65000
 =853/520000<33/20000<E.
```

The two middle comparisons are exactly 608000<608465 and42380000<43046721. The final lower bound for E follows from the registered exact row enclosure already used in A11. This is an analytic composition, not an extra research run or an assertion that the eight earlier numeric calibration rows include4255.

The stronger proper-hit count33 still applies in its sector. Three short positive-correction pieces do not replace the31-total-fragment theorem, and the two counts must not be added. No upper bound on their native availability or compulsory visit to a certified low-height carrier follows. A9, A10, A11 and this A12 composition still require noncoauthor semantic challenge.
