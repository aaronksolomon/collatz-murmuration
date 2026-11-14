# Independent review: joint placement envelopes and clean-factor capacity

Reviewer: `/root/attachment_review`, independent noncoauthor semantic reviewer
for QUARTZ3, SR03 wave 2. Date: **2026-11-13 America/Los_Angeles
(2026-11-14 UTC)**.

**Verdict: ACCEPT** JP.1–JP.24 and §§1–10 of the exact artifact identified
below, with their stated static-relaxation and conditional-family scopes.
The moment and support bounds, interior interpolation, clean-factor matching
tests, mixed-sign 452-swap guarantee, and bounded-local-code consequence are
mathematically valid. The final pointwise-sharpness clarification correctly
limits what the relaxed control proves.

This receipt does **not** accept the subsequently appended §11 claim about a
particular all-010 Q5 labeling's scalar nonfiring. That claim depends on the
separate `q5-local-rewrites.md` proof assigned for another actual review.
Nor does it accept a not-yet-reviewed fully discharged mechanical all-010
specialization or infer the existence of Q5 sites from the parameter table.

No numerical computation, trajectory execution, search, catalogue replay,
formal check or remote mutation was performed. This is semantic review, not
coauthorship, canonical adoption or an external novelty certificate.

## 1. Exact object and source scope

The actual file read is `publication2/joint-placement.md`, including the
appended §§8–10 and the later pointwise-sharpness clarification. Its reviewed
whole-file SHA256 is

`94e6318077003a1e7def276f51d05e28999c95f420aa993308456d8563410e06`.

A copy is preserved at
`source2/attachment-review/joint-placement-review02.md`. The hash includes
the short §11 cross-reference, whose substantive scalar-nonfiring assertion
is outside this receipt as specified above. Earlier read versions had hashes
`8c12828084ae52963394be850947e934145b97a9b398b8f8198aeb625490e7ca`
before §§8–10, and
`005456c62f247327329ede8fd95316f0924d4997c32725a8db5ecec3a513b67f`
after those additions but before the final clarification/cross-reference.

The principal source pins are:

| Source | Git blob | Use retained in this review |
|---|---|---|
| Frozen `/01` profile transport | `20b0a711c344cb5104152aa6c51e7a76a0ec66c1` | Exact boundary recurrence, interior affine relation and native distinctness gate |
| Frozen `/01` exact certificate supplement | `4ace20ef3e52448ec8b9c044f807841377398e6c` | Partial-product range and same-word affected-start counting |
| Frozen `/01` mechanical seam law | `9cb9c259e2b902ba45cec13fe05e16f003b5b3d2` | Mechanical factor complexity, uniform height ratio and polynomial peak with the actual SRRP.LG constant |
| Q5 primary connected-compensation proof | `759a6568d21449316390bd720b64336b7fd0921c` | Exact reference minimum `xi`, C24.5, and both strict bounds on `eta` |
| AOP results, R16/R39/R45 | `3376cf34eddca6cef70a22285b5576c2111df4b4` | Existing distinct-state matching and its static-assignment boundary |
| RWZ results, R31/R32/R33 | `697a98dcd882bb78991d0fd5e1029f5b414854f8` | Existing factor complexity, absolute mechanical fibers and their phase-cover scope |

The frozen transport/certificate inputs and primary Q5 bounds were inspected
in the preceding actual reviews. The mechanical proof and relevant matching
and phase-cover passages were read again for this delta. The native-cylinder
mechanism is also proved directly below, so no odd-state-only AOP hypothesis
is silently transplanted to all shortcut source positions.

## 2. The normalized recurrence and active support

The fixed labeled rearrangement has positive reference endpoint values,
piece maps `F_i(x)=alpha_i*x+beta_i` with `alpha_i>0`, `beta_i>=0`, and

```math
\theta_i=\frac{\alpha_i v_i^-}{v_i^+}\in(0,1],\qquad
c_i=1-\theta_i,\qquad
P_{i+1}=r_iP_i,
```

```math
\prod_i r_i=1,\qquad\prod_i\theta_i=a\in(0,1).
```

The active set consists exactly of pieces with a positive affine translation,
equivalently pieces containing a one-branch. It is nonempty because `u>0`.
Dividing the previously proved normalized seam recurrence by `P_{i+1}`
gives exactly

```math
h_{i+1}=\theta_i h_i+\frac{c_i}{P_i},\qquad
h_i=\frac{y_i}{P_i v_i^-}.
```

Unrolling one circuit to boundary `j` gives

```math
(1-a)h_j=
\sum_i\frac{c_i}{P_i}\prod_{t\in(i,j)}\theta_t.
```

The interval convention is the forward cyclic arc after `i` and before
boundary `j`; when `i=j`, it includes all other `q-1` indices. When
`j=i+1`, it is empty. The coefficients
`c_i*product(theta_t)` sum to `1-a` by telescoping. Dividing by `1-a`
therefore expresses `h_j` as a convex combination of the active values
`1/P_i`. This proves JP.6, including a single active piece and pure-even
inactive pieces.

**Disposition: ACCEPT JP.1–JP.6.** All reference labels, ratios and piece
translations belong to one word. Changing the normalization origin rescales
`P` and `G` together and rescales `h` and the bounds inversely. Inserting
an intact cut repeats the same `P` value, so it does not change the active
support extrema; no analogous invariance of the aggregate moments is claimed.

## 3. Aggregate bounds, gamma ratio and interior positions

For each term with index `i`, its product of subsequent `theta` factors
contains some subset of the other indices. Since every factor is in `(0,1]`,

```math
\frac a{\theta_i}
\le\prod_{t\in(i,j)}\theta_t\le1.
```

Thus, with the exact declared grouping,

```math
T_+=\sum_i\frac{c_i}{P_i}>0,\qquad
T_-=\sum_i\frac{c_i}{\theta_iP_i}\ge T_+,
```

one obtains

```math
\frac{aT_-}{1-a}\le h_j\le\frac{T_+}{1-a}.
```

Intersecting these bounds with the support bounds gives the stated positive
`gamma_-` and `gamma_+`. The interval is nonempty because the unique cyclic
solution satisfies both pairs of bounds. In particular

```math
\frac{\gamma_+}{\gamma_-}
\le\frac{T_+}{aT_-}\le\frac1a.
```

This is the correct direction of the ratio bound; no estimate of the small
detuning has been reversed.

For an interior prefix of piece `i`, let its reference affine map be
`alpha_pre*x+beta_pre`, and let its reference endpoint be `X`. Put
`vartheta=alpha_pre*v_i^-/X`. Then

```math
\frac{Y}{P_iX}=\vartheta h_i+(1-\vartheta)/P_i.
```

The remaining suffix has nonnegative translation. Factoring the full
homogeneous contribution through that suffix gives `theta_i<=vartheta<=1`.
When `theta_i<1`, the interior expression can therefore be written explicitly
as

```math
\frac{\vartheta-\theta_i}{1-\theta_i}\,h_i
+\frac{1-\vartheta}{1-\theta_i}\,h_{i+1}.
```

Both coefficients are nonnegative and sum to one. At the piece exit the
normalization is consistent with the next piece, because

```math
P_{i+1}v_{i+1}^-=P_i v_i^+.
```

Thus no equality of the repaired and reference numerical endpoints is being
assumed. A purely even piece has `theta_i=1`, all prefix `vartheta=1`, and
constant `h`. This proves the same interval at every physical source, not
only at cut boundaries:

```math
\gamma_-G_j\le Y_j\le\gamma_+G_j,
\qquad
\frac{\max_j h_j}{\min_j h_j}\le1/a.
```

**Disposition: ACCEPT JP.7–JP.10.** For Q5, the source inequality
`a^{-1}=1+eta<605/604` is correctly used. These intervals concern the
phase function `G_j`, not a claim that all physical state values are nearly
equal. Discarding the active support and actual phases recovers the old
`HK` bound, as stated.

## 4. Native clean-factor capacity and its precise relaxation

For a clean length-`k` start, the new labeled window follows consecutive
original labels, so its bit factor is exactly the indicated reference factor.
Each binary factor `f` determines one native entrance residue modulo `2^k`.
Using its least positive representative `a_f in {1,...,2^k}` correctly
includes residue zero through the representative `2^k`.

If the new fixed profile is integral, its branches are native by the
uncancellable-dyadic-denominator argument. The explicit coprimality hypothesis
then gives least period `n` and `n` distinct positive source states. In a
clean fiber, the states must consequently be distinct members of the finite
sets

```math
\mathcal I_j=
\{a_f+2^kz:z\ge0,\ z\in\mathbb Z,\ L_j\le a_f+2^kz\le U_j\}.
```

Hall's union-size condition for every subset of the fiber is therefore
necessary. When all these Hall conditions hold, they give a matching only
for the static clean-state assignment problem. They do not supply the branch
recurrence, compatibility with dirty states, or cycle closure. Different bit
factors determine different residues and hence have disjoint native progressions.

For upper bounds alone, sorting the caps gives nested eligible sets. The
criterion

```math
U_{(r)}\ge a_f+(r-1)2^k\quad(1\le r\le m)
```

is necessary because the first `r` slots need `r` distinct positive members
of that progression. It is sufficient for this upper-cap-only relaxation by
assigning its `r`th smallest positive member to the `r`th smallest cap.
This sufficiency is not asserted after reinstating lower bounds or dynamics.

Both advertised simple rejection tests follow:

- More than `p_V(k)` clean starts with caps at most `2^k` force a repeated
  factor whose two distinct states would have the same sole possible positive
  representative in `[1,2^k]`.
- For two distinct starts in one fiber, a common containing interval shorter
  than `2^k` cannot contain two integers in their progression. The strict
  inequality on the hull width is required and is correctly stated.

**Disposition: ACCEPT JP.11–JP.13 and both simple tests.** No cap on dirty
states is needed for these subset contradictions. AOP-R16/R45 already provide
the distinct-assignment mechanism at their own scopes. The present binary
factor version is proved directly rather than treating all shortcut states as
the odd states of an unrelated AOP model.

## 5. Reset composition and conditional swap guarantees

JP.14–JP.17 agree with the band-reset and two-bit formulas accepted in
`drafts2/independent-review-01.md`. The new artifact explicitly says that
reference endpoint data are retained while repaired values need not be.
The global partial-product range is the pooled maximum divided by the pooled
minimum, and the required unchanged separators supply its common baseline.
The `x>=2` guard also covers the forward equality case `x=2`, for which
the intermediate forward product equals 2.

For separated adjacent swaps, unchanged physical sources have `P=1`.
An odd label moved forward has `P=2`; one moved in the reverse direction
has `P=1/2`. Under the natural cut into swapped bits and unchanged runs,
every other active value is one. The support bound therefore gives

```math
Y_j\le X_j\quad\hbox{on unchanged phases for forward-only swaps},
```

and `Y_j<=2X_j` there when reverse swaps occur. These inequalities remain
valid if no unchanged active piece is present, since the corresponding
support extrema only improve them.

For `k>=2`, a pair beginning at `a_i` changes precisely the three original
directed adjacency positions `a_i-1,a_i,a_i+1`. Their affected-start union
is the cyclic interval `[a_i-k+1,a_i+1]`, of size `k+1`. Every clean
start is therefore an unchanged physical source. For `m` separated swaps,
the total dirty-start count is at most `m(k+1)`; overlaps can lower it.

Combining the source `H<2^22` and `p_V(k)<=2k+4` with the valid global
or clean-only caps proves the stated conditional table:

| Class and selected cap | Depth | Sufficient inequality | Guaranteed swap count |
|---|---:|---|---:|
| Forward, global | 23 | `50+24m<10456` | `m<=433` |
| Forward, clean-only | 22 | `48+23m<10456` | `m<=452` |
| Mixed, global | 24 | `52+25m<10456` | `m<=416` |
| Mixed, clean-only support bound | 23 | `50+24m<10456` | `m<=433` |

**Disposition: ACCEPT these sufficient guarantees**, conditional on the
declared sites. The endpoints and strict inequalities are correct. They do
not demonstrate that sites exist for every displayed `m`, or exhibit a word
on which the exact older `HK/c_k` test fails. The artifact correctly preserves
that distinction.

For any supplied noninterfering `1010 -> 1100` cells, each cell adds one
cyclic `00` edge and one cyclic `11` edge while leaving exterior edges
unchanged. Any label assignment must create at least that many edges of each
type, so at least `2m` new edges are necessary. This conditional inventory
argument is valid, including minimization over occurrence labelings. It is
not proof that the needed Q5 cells exist; mixed orientations need their own
such argument if a beyond-97-seam claim is made.

## 6. Aggregate mixed-sign bound through 452 supplied swaps

This additional calculation correctly fixes the cut into individual bits.
At an odd reference source `x`,

```math
\theta(x)=\frac{3x}{3x+1},\qquad c(x)=\frac1{3x+1};
```

at a zero-bit source `c=0`. Permutation preserves the sum `S` of these
reference coefficients. The active `P` values yield exactly

```math
T_+=S-\tfrac12S_F+S_R.
```

This uses the actual disjoint sets of moved odd labels; it does not optimize
the three sums independently. Every suffix product in the expansion of
`1-a` is at least `a`, so `aS<=1-a`. Also, for `R>0` reverse swaps,

```math
S_R<\frac{R}{3\xi},
```

because each reference value is at least the same `xi`. The weak zero case
is harmless. Dropping the negative forward term gives, at unchanged phases,

```math
Y_j\le H\frac{T_+}{1-a}
\le H\left(\frac1a+\frac{R}{3\xi(1-a)}\right)
<(1+\eta)^2\left(6\xi+\frac{2R}{\eta}\right).
```

The last substitution is exact: `a=1/(1+eta)` and the primary source
has `H<6(1+eta)xi`. These are reference-profile properties, not an assumed
peak of the changed word.

The conservative estimates `eta^{-1}<1000`, `xi<481000` and
`(1+eta)^2<21/20` follow from the stated source bounds. At `R<=452`,

```math
Y_j<\frac{21}{20}(2886000+904000)
=3979500<4194304=2^{22}.
```

For a supplied arrangement with total `m<=452`, one has `R<=m` and all
clean length-22 sources obey this cap. Since
`48+23m<=10444<10456`, the clean-factor test excludes an integer fixed
point. The argument allows either or both swap orientations and does not
require a common sign for their offset changes.

**Disposition: ACCEPT JP.20–JP.22.** This absorbs the weaker mixed-sign
guarantees in the earlier table as guarantees. It is not a certificate of
site existence or strict fixed-word separation from the strongest prior tests.
The same affine correction weights are being estimated; no independent
charge has been added.

## 7. Exact reconstruction, one-sided absorption and relaxed sharpness

Retaining every seam ratio and contraction coefficient determines the unique
cyclic solution. Undoing normalization gives the usual affine fixed point

```math
Y_0=\frac{\sum_i\beta_i\prod_{t>i}\alpha_t}{1-a}.
```

Thus JP.19 is a coordinate expression of the classical exact predicate;
checking those exact values is not an additional integer-admission condition.

The one-sided swap application also has the simpler comparison stated in
the artifact. Its band maps are
`F_01(x)=3x/4+1/2` and `F_10(x)=3x/4+1/4`. At any unchanged phase,
all modified bands are complete bands in the rooted traversal. Replacing
them preserves each slope and lowers offsets, so the full return offset and
its fixed point decrease. This already supplies domination at unchanged
phases. Combining it with the existing clean-factor gate absorbs the
forward-only application. The primary monotonicity comparison was checked
in review01; this receipt makes no new priority claim from that comparison.

For the relaxed sharpness claim, keep only `P`, the nonempty active support
and total product `a`, allowing the individual normalized contraction factors
to vary. Choose one active `j`, make all other active factors tend to one
from below, and set

```math
\theta_j=a/\prod_{i\ne j}\theta_i.
```

For sufficiently small perturbations the denominator exceeds `a`, so all
active factors remain in `(0,1)` and the product remains exactly `a`.
Inactive factors stay one. In the limit, only the `j`th recurrence has a
nonzero translation; cyclicity forces the constant solution `h=1/P_j`.
The explicit finite cyclic formula has denominator `1-a>0`, so the solutions
converge at all phases. Choosing either extremal active `P_j` approaches
the corresponding support endpoint. If there is one active index, that
constant solution already holds exactly.

**Disposition: ACCEPT the pointwise sharpness control at this relaxed scope.**
It does not preserve the original Collatz piece multipliers, individual
contractions or aggregate moments. It is not a Q5 permutation or integer
orbit. The final clarification correctly says that it prevents a strictly
tighter uniform pointwise endpoint bound of the JP.6 kind from those relaxed
inputs alone; it does not prevent stronger joint phase relations. JP.10 is
itself an example of additional joint information retained from `a`.

## 8. Conditional fixed-local-code and bounded-band family consequence

The family in §9 retains the frozen mechanical domain

```math
0<u<n,\qquad\gcd(n,u)=1,\qquad0<n-u\log_2 3<1.
```

The frozen proof gives `p_V(k)=k+1` for `1<=k<n`, uniform `C<6`, and
`H<3u(n+1)^nu/c_W`. Thus constants `C_0,A,d` fixed across the family
exist with `C<=C_0` and `H<=A(n+1)^d`. This uses one fixed positive
`sigma`, `nu=4.1163051+sigma`, and the actual unevaluated global `c_W`;
no coefficient-one separation estimate is inserted.

Both new hypotheses are necessary for the stated consequence and are explicit:

1. One fixed binary rule, of fixed memory and anticipation, produces `W`
   at every physical phase of `V`.
2. This same `W`, with actual occurrence labels, is also a permutation within
   disjoint bands of uniformly bounded length, with unchanged separators.

A length-`k` output factor is determined by an input factor of length `k+r`.
Therefore `p_W(k)<=k+r+1` whenever `k+r<n`. Each band has at most `L+1`
seam factors, all in `[C_0^{-1},C_0]`. The reset identity consequently gives
the valid deliberately loose bound

```math
K\le K_0:=C_0^{2(L+1)},\qquad
\max Y\le K_0A(n+1)^d,
```

independently of the number of bands. Identity/no-band cases satisfy it as
well. Choose the depth in JP.24. It is `O(log n)`; for sufficiently large
rows, both `k_n+r<n` and `k_n+r+1<n` hold. Integer closure would be native
with least period `n`, since the band permutation preserves the coprime
counts. The height bound would then require `p_W(k_n)=n`, contradicting
the local-code factor bound.

**Disposition: ACCEPT JP.23–JP.24 and the eventual exclusion**, uniformly
over words satisfying both hypotheses on sufficiently large declared rows.
The theorem does not assert that such words or nontrivial integer cycles
exist, and it supplies no evaluated onset. An arbitrary choice of many small
bands need not be one fixed local code, and a local code need not preserve
counts or admit the required labeled-band realization. Neither missing
hypothesis may be inferred for an application. A later concrete all-010
family requires its own review.

## 9. Prior comparison and final scope

The artifact credits the right mechanisms. Exact affine reconstruction is
already the classical fixed-point equation. Native cylinders, distinct-state
packing and Hall constraints are established tools. AOP-R39 explicitly treats
an independent-cylinder assignment relaxation and does not transport an
actual root or recurrence. RWZ-R32/R33 retain absolute mechanical fibers and
their displayed-row phase-cover consequences, including separated edit bands;
they do not identify the full Q5 word with that rational mechanical model.
The source comparisons were checked at those stated domains.

The retained contribution is a lawful phase-specific envelope on a specified
rearrangement, its reset composition, and consequences drawn without mixing
independently optimized witnesses. The one-sided application and exact-weight
reconstruction are correctly classified as absorbed. The mixed-sign estimate
and conditional local-code consequence use the same resource; they are not
independent correction budgets or externally certified new mechanisms.

**Final verdict: ACCEPT JP.1–JP.24 / §§1–10 at the pinned version.** Retain
all same-word, least-period, source-height, band-separation, fixed-rule and
unevaluated-onset conditions. The relaxed sharpness claim has the correct
pointwise boundary after its clarification. **No verdict** is supplied here
on §11's particular scalar-nonfiring example, unreviewed site constructions,
or a later fully discharged local-code family. Exact external novelty and
strict separation from the strongest combined prior on an individual word
remain unresolved by this receipt.
