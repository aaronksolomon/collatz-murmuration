# Independent semantic receipt — ORCA15/02 §4, RSL1–RSL3

Reviewer: internal support `seam_review`, not a CR15 claimant.
Constructor of the reviewed result: internal support `source_frontier`.
Scope: the actual manuscript's §4 only. The reviewer's earlier BISON-specific
moment-straddle construction is not part of this result or this review.
Disposition: **accept at the stated nonconstant/common-rational/two-type
hypotheses, with the scope and comparison clarifications below**. No defect was
found in the theorem proofs or attained native guard.

## Exact reviewed bytes

Manuscript:
`cr15_resume/docs/research/integer-admissibility/coordination/rounds/cr15/2026-10-18-cr15-ORCA15-02-work.md`.

- Section begins with `## 4. RSL1` and ends at the then-current EOF, including
  the final LF: 9993 bytes, zero-based half-open byte interval [25992, 35985).
- **Section SHA-256:**
  `8714dfc212318ba119d0ddf7e29494d9e73d91846112be480ba51c0d95a45c30`.
- Whole-file SHA-256 at extraction:
  `4b8350afb6e2add5b40e71aa416dc71e8084f295647117c62d0e0f62bcc4adb5`.
- Comparator: the current local HERON15/01 file has verified Git blob
  `bbbe19b081ecde06ad78fcffd087f2d88c939368`. Its AFF and CB statements were
  inspected directly.

The receipt covers these bytes, not later changes. No numerical research code,
numerical panel, Lean check, external model, or remote write was performed.
Executed checks were source inspection and document hashing.

## Semantic findings

### RSL1: rational identity, commutator and poles — accepted

For each fixed type, equality at infinitely many defined ordinary inputs
forces equality of the two rational functions. The input sets can differ.
The derivation of inverse intertwining does not require an inverse for S:
from S F = H S one obtains S F^{-1} = H^{-1} S using only affine inverses.

For affine maps F_e and F_f, their displayed commutator has intercept

    a_e b_f + b_e - a_f b_e - b_f = b_e - b_f,

so h = 2^{-e} - 2^{-f} is nonzero. The corresponding replacement commutator
is a translation. The resulting identity S(x+h)=S(x)+h' makes the finite
complex pole set invariant under translation by h. A finite nonempty set
cannot have that invariance. Thus S is a polynomial, and its finite difference
is constant only if its nonzero degree is one. This also handles a commuting
replacement pair: h'=0 is impossible for nonconstant affine S and h != 0.

With S(x)=p x+q, p != 0, slope comparison gives
3^{ell_i}/2^{N_i}=3/2^i. Prime valuations at two and three force ell_i=1 and
N_i=i, so the positive-exponent word is exactly the original singleton.
Constant comparison gives q=(p-1)/(3-2^i). The two distinct nonzero
denominators then force p=1 and q=0. No positivity of inverse histories was
used or claimed.

### RSL2: finite menus and exceptional inputs — accepted

Finite pigeonhole extraction supplies one word used on infinitely many
inputs of each type. RSL1 applies to that pair. After S=id, every nonoriginal
native word has slope different from the original singleton; equality at an
input is therefore one nonzero affine equation with at most one root. The
total number of exceptional input values is at most the number of distinct
nonoriginal menu words, separately for each type. Native and positivity
filters can reduce that count. No uniform count over an unbounded menu is
obtained.

### RSL3: bounded length, growth and quantifiers — accepted

For S tending to positive infinity, its rational degree difference is an
integer d>=1 and S(F_i(x))/S(x) tends to (3/2^i)^d>0. The intercept estimate
0<b_W<=(3/2)^L-1 is uniform over every positive-exponent word of length at
most L, regardless of its exponent sum. Consequently b_W/S(x) tends to zero
uniformly over those words, and the slope is eventually greater than half
the positive ratio limit. The stated bound on 2^N follows. Bounded N and L
leave only finitely many positive-exponent words, so RSL2 applies after
discarding finitely many small inputs.

The automatic-growth argument is valid. Infinite sets of positive ordinary
integer inputs are unbounded. A finite rational limit would confine the
positive integer output values to a finite set on the tail. One value would
occur infinitely often, making S constant. Negative infinite limit conflicts
with infinitely many positive outputs. Thus the nonconstant lift class has
S tending to positive infinity.

The final quantifier is also valid: if each of the two types had some length
bound admitting infinitely many successful inputs, the maximum of their
two bounds would contradict RSL3. Hence for at least one fixed type, every
fixed length bound admits only finitely many successful inputs. This is not
a growth rate or an existence theorem for unbounded replacements.

### One-type native guard and second-type failure — accepted

For S_d(x)=(x+1)^d-1, F_1(x)+1=3(x+1)/2 proves the displayed intertwining
with the all-one word of length d. At x=12k+11, the input itself has outgoing
valuation exactly one. For 0<=j<=d, the displayed v_j+1 has at least d powers
of two, since x+1 is divisible by four, and is divisible by three. Hence
each v_j is positive odd and equals two modulo three. The recurrence with
odd successors makes all d valuations exact. Within each history the states
strictly increase and are pairwise distinct, and their minimum grows with k.

The hand calibration is exact:
11 -> 17 -> 13 has exponents (1,2), while S_2 sends the first edge to
143 -> 215 -> 323. The desired next terminal S_2(13)=195 is divisible by
three. The last step of any nonempty ordinary native history has
2^E y=3v+1, so its terminal cannot be divisible by three. The second edge
therefore has no native replacement of any positive length. The displayed
control supplies no cyclic scalar, canonical cap or original joining claim.

## Restrictions and publication clarifications

1. **Keep the nonconstant hypothesis explicit.** It is already a standing
   assumption in §4.1, so the reviewed theorem is sound. Summaries that say
   merely “nonidentity rational formula” should say “nonconstant,
   nonidentity rational formula.” Otherwise S identically one with the
   singleton replacement word (2) for both types is a counterexample: every
   transformed edge is the actual positive odd return 1 -> 1. The concluding
   sentence of §4.4 is best made explicit in the same way.
2. **Tighten the HERON comparator sentence.** CB1–CB2 fix one ordinary
   native leg **and one other native block map**. CB1 gives divisor finiteness
   in the nonclosing branch; CB2 supplies the exceptional closing relations,
   with its stated outside-history premises where needed. The current short
   sentence attributes both alternatives to CB1 and omits that second fixed
   map. This is a comparison clarification, not a change to RSL.
3. **Retain the present target limitation.** A finite target word in u<n<2u
   does contain exponent one and another type, but this does not put it in
   one fixed rational lift family with infinitely many inputs of each fixed
   type. RSL uses and supplies neither exact product nor first moment. Caps,
   basin for a cycle, root, determinant, detuning and cyclic overlap do not
   follow. The one-type control's basin statement concerns its local growing
   histories only.

The comparison to AFF/CB is correctly presented as a different construction
class, not a generic nonlinear extension or an external-priority claim. The
stated complement—finite seeds, varying S, nonrational changes, unbounded
replacement lengths and unrelated boundary formulas—must remain open.
