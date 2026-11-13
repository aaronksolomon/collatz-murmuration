# Independent review: assembled Q3-L6/L7 publication delta

Reviewer: `/root/attachment_review`, nonauthor internal semantic reviewer for
QUARTZ3. Date: 2026-11-13 (America/Los_Angeles).
Status: **ACCEPT** the compact assembly and publication-header deltas at the
exact versions below. This is a semantic delta receipt, not canonical adoption,
an external novelty certificate or confirmation that publication has completed.
No research computation, trajectory execution, numerical search, optimization,
formal checking or repository publication was performed by this reviewer.

## 1. Exact review objects and boundary

| Publication object | Reviewed SHA256 | Delta reviewed |
|---|---|---|
| `publication/2026-11-13-sr03-QUARTZ3-01-work.md` | `15b1baef4b71cafce08f94a327fde7a8db7d796fd9c654b46e863f6dd77ef5f1` | Updated opening and Current finding; complete §§8–10; consistency with previously reviewed Q3-L1–L5 scope |
| `publication/mechanical-seam-law.md` | `c84fb4dbb427d1f59cd11f19a0675dfe26dae975474a971d5b7e90b09b4026d0` | Publication header, acceptance attribution, unchanged proved mathematics and added external-license reporting |
| `publication/q5-discrepancy-repair.md` | `149be8323b0efd32d5d1eadb137ae2c8c6f53629e3f191e9c51962762b9b1322` | Publication header and attribution; mathematical body unchanged from review05 |
| `publication/transport-boundary.md` | `7f6a725476612beccae59a0f8fe728c239dc914c51b087e25aa8d4f08f4aebe5` | Publication header and current-disposition language, acceptance attribution, explicit absorption of intermediate checkpoints; mathematical body unchanged |

The full mathematical receipts remain `independent-review-04.md` at SHA256
`2c5c8331aacc67f5698f65636940be560e812ae088671fd2f6510c3f59313d86`
and `independent-review-05.md` at SHA256
`b795028a20b47f5295167b56ae6c0993eefe85c2b0b0b330f4d1a58745b7bf83`.
Those receipts contain the precise author-draft pins and the primary-source
scope. This delta does not repeat or expand the review of unchanged §§1–7.

The comparison section appended to `publication/profile-transport.md` was
read for consistency of scope: it credits prior increasing-affine composition
ordering theory, labels the fixed-point-ordering transfer as an inference, and
leaves exact external priority unresolved. Its external source retrieval is
not independently repeated by this delta review.

## 2. Q3-L6 compact mathematics and containment

**ACCEPT** §8 and the revised leading Current finding. The publication now
states the larger excluded class first: every labeled Q5 rearrangement with
`s<=97` broken original directed adjacencies is excluded. It then gives
the consequence for at most 24 exchanges, since `s<=4t` yields `s<=96`.
It does not claim that every 97-seam rearrangement can be produced in 24
exchanges.

The compact proof retains all decisive same-word steps from the full draft:

- The reference is the fixed Q5 word on `(n,u)=(10456,6597)`, with the
  inherited strict bounds `733/640000<eta<1/604`.
- The segment `S` has exactly `u` ones, and
  `V=S+1_{j=1}-1_{j=n-2}` is the exact two-bit relation. `S` is not
  identified without proof with the rational mechanical necklace of density
  `u/n`; the difference `epsilon=delta/lambda` remains explicit.
- Choosing a subset or its complement avoids the distinguished wrap, and the
  two-bit change is charged once for the whole subset. This gives discrepancy
  below `c+1+epsilon<c+2` for `c` original cyclic components.
- A new proper arc has at most `floor(s/2)+1` original components because
  at least `2c-2` original crossing edges must be broken.
- The same repaired word's fixed-point numerator consequently gives
  `H_W<(u/eta)3^(floor(s/2)+3)`. This is not a transferred height bound
  from an unrelated reference word.
- At `s<=97`, `H_W<2^23*3^51<2^105`, while
  `p_W(105)<=214+97*104=10302<10456`.
- Integer closure forces native branches, coprime counts force least period
  `n`, and the height bound makes length-105 native factors injective on the
  `n` distinct source states. The contradiction is exactly the reviewed one.

The conclusions `s>=98` and at least 25 exchanges are necessary conditions,
not sufficiency or optimality claims. The compact note also correctly says
that the repaired word need not remain first-hit, H1 or canonically rooted;
none of those properties is used in the proof.

## 3. Intermediate estimates and exact certificates

**ACCEPT** §8.3. The separate coarse extrema leading to 15 exchanges, the
stronger source relation leading to 20, and the direct 24-exchange proof are
presented as successive bounds on one repair question. They are not counted
as three independent obstructions.

The intermediate source-ratio statement matches C24.5: the minimum equals
the displayed root, `H<6(1+eta)m`, `m<480243` and `eta<1/604`. Hence
`H<2^22` and `(H/m)^5<2^13`, which are exactly the bounds reviewed for the
81-seam / 20-exchange checkpoint. Its valid but absorbed status is explicit.

The compact exact certificate now retains its full factor-depth domain:

```math
K=\frac{\max_j P_j}{\min_j P_j},\qquad
c_k=\sum_i\min\{d_i,k-1\},
```

```math
HK\le2^k,\qquad 2k+4+c_k<n,\qquad 1\le k\le n-4.
```

Here the partial products use the reference seam ratios of one repaired
order, and the distances `d_i` are measured between its new broken-edge
positions. The special case `c_k=0` at `s=0` is present. Thus the height
and contamination data are required on the same rearrangement; no combination
of separately optimized witnesses is licensed.

The weaker height inequality `HK<=2^k` is valid because the positive
integers from 1 through `2^k` still have distinct residues modulo `2^k`.
The revised phrase that count-only estimates "do not settle all exact
phase-aware placements" states the actual information boundary. It does not
assert a general impossibility theorem for further exact placement methods.

## 4. Q3-L7, the logarithmic license and the leading constant

**ACCEPT** §9. The row hypotheses remain

```math
0<u<n,\qquad \gcd(n,u)=1,\qquad 0<n-u\log_2 3<1.
```

The complementary-arc discrepancy below `floor(s/2)+1` and the height bound

```math
H_W<\frac{u}{c_{\mathrm W}}(n+1)^\nu
3^{\lfloor s/2\rfloor+1},\qquad
\nu=4.1163051+\sigma,\quad \sigma>0\text{ fixed},
```

are unchanged. The constant is the unevaluated global constant of adopted
SRRP.LG; no coefficient-one finite bound or numerical onset is substituted.
The full linked artifact explicitly covers the possible `D=1` edge by the
combinatorial factor-threshold proof, and the compact text does not contradict
that qualification.

For `k_s` equal to the ceiling of the logarithm of the height envelope, the
compact statement correctly separates `k_s<n` from `k_s>=n`. In the first
case integer closure requires `n<=(s+1)k_s+1-s`; in the second the selected
depth itself gives an eventual linear lower bound on `s`. Combining them
gives

```math
s\ge\sqrt{\frac{2n}{\log_2 3}}
-O_{\sigma,c_{\mathrm W}}(\log n),\qquad
\liminf\frac{s}{\sqrt n}\ge\sqrt{\frac2{\log_2 3}}.
```

The liminf is explicitly along a sequence of integer repairs, if one exists.
The exchange-count leading constant is one quarter of the seam-count
constant, as required by `s<=4t`. The coarse six-based transport
specialization is explicitly absorbed by the stronger direct proof.

The generic-family sentence now also retains **least native period `n` for
integral rearrangements**, along with polynomial reference height, uniformly
bounded height ratio and linear factor complexity. This closes the scope
gap that would otherwise allow repeated small cycles. The principal coprime
mechanical family already satisfies that condition.

## 5. Publication headers, attribution and external source reporting

The headers properly distinguish a proved candidate with independent semantic
acceptance from canonical adoption. They credit material development to the
identified internal author tasks, and they do not portray this reviewer as a
coauthor or the internal authors as independent reviewers of their own work.
The transport supplement's final paragraph now says the subsequently accepted
direct argument absorbs the 20-exchange checkpoint, consistently with its
new header.

The mechanical publication adds an explicitly attributed report that the
author and prior-audit task inspected the publisher's Wu–Wang theorem text
through web search, with direct opening blocked by HTTP 403. It distinguishes
that license comparison from an audit of the published proof. The main text's
shorter source-verification description is consistent with this report.

This delta's mathematical acceptance relies on the adopted SRRP.LG statement
read independently in the repository and used at its exact scope. It does
not independently attest the reported external retrieval event or re-audit
Wu–Wang's proof. No new external theorem, priority certificate or numerical
onset is certified by this review.

The added comparison to prior affine-composition ordering theory does not
claim that the new transport estimate is absent from all prior literature.
Its fixed-point-ordering inference is mathematically valid when every ordering
has the same total slope `a<1`: the fixed point is the affine offset divided
by the positive constant `1-a`. Exact external priority remains unresolved,
as the publication says.

## 6. Continuation questions and method boundaries

The three questions are legitimate continuation targets at this source cutoff,
with the following scope retained in the compact text:

1. Joint realizability of exact `K` and `c_k` values on one Q5
   rearrangement, and additional native closure restrictions, is not replaced
   by separate scalar optimization. This is a remaining compatibility question,
   not an assertion that no stronger certificate exists beyond 97 seams.
2. The cofactor-74 question now asks what **uniform sublinear** upper bound is
   available for `nu_2(37*27^r-15)`, rather than overlooking the elementary
   linear bound from the integer's magnitude. The disposition says that no
   such sublinear bound is established **here** and explicitly avoids calling
   this an externally open problem. The congruence-class construction alone
   does not prove such a uniform rate. A subsequently supplied peer or external
   logarithmic-form result can settle this question and should be recorded as
   a source-dependent successor delta rather than as new authorship here.
3. The phase-aware mechanical question asks whether more information improves
   the bound or whether coherent controls show a limitation of the selected
   information. Neither outcome is asserted. The square-root exponent and
   constant remain necessary sufficient-proof estimates without optimality.

These are questions about the retained information and the current work. They
do not proclaim inherent limitations of all possible mathematical methods.

## 7. Final delta disposition

**ACCEPT** the revised Current finding, compact Q3-L6/L7 proofs, exact-certificate
conditions, successive-bound attribution, generic least-period scope,
publication headers and precisely qualified continuation questions at the
versions in §1. No new mathematical obstruction or unrestricted theorem is
introduced by the compression.

The work is correctly labeled active at this checkpoint. This review does not
certify remote publication, an actual return, an `awaiting-resume` state, or
any future peer-source update. Those are separate factual events and should
be recorded only when they occur.

## 8. Subsequently published peer resolution: narrow semantic receipt

The subsequently fetched peer source is **AGATE3/01 Entry 9, A3-P4**, remote
Git blob `2ba2a1b9ac6f7e2b5926e9da524e5cb08950448b`. The complete Entry 9
excerpt was read locally at
`source/peer-checkpoints/AGATE3-Entry9-2ba2a1.md`, SHA256
`0ca9fe3fadc80772d8f247f42fef160afc96b1f499447adac19895aedc3694cd`.
This separately pinned excerpt leaves the original AGATE source used in the
earlier same-path comparison intact.

The revised main work was read at SHA256
`f69873e212f792ef6a9921b13ff877c689ea2d1430a3363686715f5183925ff4`.
This delta covers the revised Current finding and disposition table, new
§10.1 with Q3.29–Q3.30, and the revised continuation questions in §10.2.
No Q3-L6/L7 mathematics is changed by this peer-source update.

### Exact domain and fixed-cofactor import

AGATE's A3.37–A3.40 use exactly the native family already established here:

```math
c>0,\quad c\equiv8\pmod{11},\quad r\in5\mathbb Z_{>0},
\qquad
x_{r,c}=\frac{c16^r-19}{11},\quad
y_{r,c}=\frac{c27^r-19}{11}.
```

The forced exit obeys

```math
y_{r,c}-1=\frac{c27^r-30}{11},\qquad
S_c(r)=\left\lfloor\frac{\nu_2(c27^r-30)}2\right\rfloor,
```

because 11 is odd. The exit exceeds one, and the numerator is nonzero:
for every positive integer `c` and `r>=1`,
`nu_3(c*27^r)>=3`, whereas `nu_3(30)=1`. No zero logarithmic form or
infinite fixed-point continuation is smuggled into the valuation estimate.

The peer applies Yu's quoted logarithmic-form estimate to the fixed bases
`27` and `c/30` with coefficients `r` and `1`. For fixed `c`, all
base-height factors are constants, so that estimate gives

```math
\nu_2(c27^r-30)=O_c(\log r),\qquad S_c(r)=O_c(\log r).
```

The rational product-minus-one differs from `c*27^r-30` by the denominator
30, whose 2-adic valuation is one; this fixed offset does not change the
asymptotic bound. Finally,

```math
\log_2(y_{r,c}-1)=r\log_2 27+O_c(1),
```

so the successor's fraction of its numerical height allowance tends to zero
uniformly along all admissible positive exponents at each fixed cofactor.
These are precisely the imported claims in Q3.29.

**Disposition: ACCEPT the semantic import and its domain.** This narrow
import does not need the peer's sharper refinement making the explicit
varying-cofactor constant absolute: the quoted fixed-base estimate already
suffices when `c` is fixed. No independent verdict on the unimported explicit
bivariate constant is given here. The peer's two recorded independent reviews
are accurately described as peer-source review history, not canonical adoption.
This reviewer has not re-audited Yu's full published proof or the reported
external retrieval event.

### The cofactor-74 maximum and its attribution

For `R>=5`, the admissible exponent set is nonempty. The established exact
native classes give for each integer `s>=2` an exponent with

```math
5\,4^{s-1}<r_s<10\,4^{s-1},\qquad
5\mid r_s,\qquad S_{74}(r_s)=s.
```

For `R>=40`, set `s=floor(log_4(R/10))+1`. Then `s>=2` and
`10*4^(s-1)<=R`, so `r_s<R` and

```math
M_{74}(R)\ge s\ge\log_4(R/10).
```

The peer's fixed-cofactor upper bound, maximized over `r<=R`, gives
`M_74(R)=O(log R)`. Together these establish

```math
M_{74}(R)=\Theta(\log R)\qquad(R\to\infty).
```

This is the maximum over the specified growing exponent set. It is not a
logarithmic lower bound for every exponent; many individual exponents still
have short continuations. Q3.30 and its surrounding text retain this distinction.

**Disposition: ACCEPT Q3.30 and the allocation of credit.** The exact
congruence/native construction is the already reviewed QUARTZ contribution.
AGATE's Entry 9 supplies the Yu application, explicitly performs the matching
maximum-order comparison, and resolves the previously stated uniform-rate
question. The new main paragraph presents this as an attributed peer resolution,
not a newly authored QUARTZ theorem. Its additional acknowledgement of the
peer's varying-cofactor control does not import that control into Q3-L6/L7.

### Changed interpretation and remaining questions

The Current finding now says the **exact baseline continuation count** is
family-specific. That is compatible with the peer's broader fixed-cofactor
logarithmic bound: the original exact valuation pattern can change while the
vanishing allowance fraction persists at every fixed cofactor. Unbounded
successor counts in the cofactor-74 family remain valid and are not confused
with positive fractional saturation.

The revised continuation question asks for sharper least-positive-exponent
bounds or leading constants in `M_74(R)/log R`; it no longer lists existence
of a uniform sublinear bound as unresolved. Those questions do not claim that
the displayed congruence information is an inherent limit of all methods or
that such sharper questions are externally open. The other two continuation
questions retain their previously accepted scope.

**Final peer-delta disposition: ACCEPT** the newly attributed fixed-cofactor
upper rate, class-maximum order, same-domain transfer, credit and revised
continuation at the main-file hash recorded above. This supersedes §6's earlier
local unresolved-status description for the uniform-rate question. Subsequent
review links and factual delivery/return records may be appended separately;
this mathematical receipt does not certify those future events.
