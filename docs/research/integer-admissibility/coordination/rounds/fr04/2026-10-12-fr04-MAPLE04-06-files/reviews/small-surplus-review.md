# Independent exact-text review of the small-surplus connector criterion

Date: 2026-10-12. Reviewer: `near_pair_audit`, acting as an independent
analytic helper for MAPLE04. This reviewer did not coauthor the criterion.
No reserved identity is claimed; no shared repository record is edited.
No numerical research, enumeration, executable implementation, or Lean
execution was used. File inspection and a content hash are document checks.

## 1. Object and decision

The reviewed object is the complete, unchanged
`/workspace/scratch/a451f31a3501/small_surplus_connector.md`, whose local
Git blob is **`9884816225fe4aafc690a82f9cb6548d31785c7c`**. The hash was
checked directly after reading the exact file. This receipt independently
accepts its mathematical specification, rather than changing the author's
pending-review header in place.

**Accept:** SC1's exact fixed-middle decision procedure; its bounds of at
most `H+1` exponent-one run batches and H nonone exponent queries, including
rejection; preservation of canonical height and supplied physical-floor
conditions; SC.5's sparse endpoint identity; the H=0 and H=1 endpoint
criteria with their stated indexed conditions; and the inherited FIVE
two-edge rejection.

**Restriction, already present in the draft:** the input fixes one pair of
positive odd integers, one indexed interval, one exponent total, and the
same retained prefix/suffix and root data when those are imposed. SC1 does
not supply original ARR membership, head attachment, a target-covering
candidate list, compulsory mass in `H<=13`, or an occupied matching-capacity
upper. No blocking defect was found.

## 2. Exact runs, termination, and rejection-inclusive counts

For positive odd X, write `v=nu_2(X+1)` and `r=v-1`. For `0<=q<=r`,

\[
F_q(X)+1=3^q(X+1)/2^q,
\qquad \nu_2(F_q(X)+1)=v-q.
\]

Thus `F_q(X)` is positive odd. When `q<r`, this valuation is at least two,
so the current state is 3 modulo four and its next exponent is exactly one.
At `q=r` the state is 1 modulo four, so the next exponent is at least two.
This proves the maximal-run claim, including `r=0`. In step 2, advancing
by SC.1 includes the indicated exact state update `X <- F_q(X)`.

Capping the run at remaining length n is essential and correctly done.
If it exhausts the interval, the terminal test occurs before any query of
the next event. If it does not, the next event is necessarily nonone.
At zero remaining surplus it is rejected before a further exponent query.
At positive remaining surplus, the exact event is either charged by its
actual `e-1`, or rejected if it overspends. Consequently every advanced
edge belongs to the unique deterministic orbit; every rejection obstructs
the stated tuple, and a legal actual tuple cannot trigger a rejection.

After j advanced nonone events, at least j surplus units have been spent.
Before a queried event the remaining surplus is positive, so at most
`H-1` events were previously advanced. This bounds even the final
overspending query by H. There is one run batch before each queried event
and at most one additional final batch. A zero-length run is followed by
an event or rejection, so it cannot produce a loop. The accepted and
rejected cases therefore both satisfy the claimed H and `H+1` bounds.

The bounds count these mathematical operations and compressed events.
They do not bound the bit lengths of the intermediate integers or assert
constant bit complexity. The draft states this limitation correctly.

## 3. Indexed heights, floors, and boundary conditions

For the canonical legality condition `0<=L_i<=U_i`, an exponent-one run
has `L_(i+q)=L_i+U_(i+q)-U_i`. Its heights are nondecreasing and the
difference `L-U` is unchanged. A nonone event decreases `L-U` by
`g=e-1>=1`; hence its canonical upper bound remains true. Only the
post-event lower height can newly fail. These arguments require the
initial legal canonical height, as the draft's input rejection stipulates.
They do not assert preservation of an unrelated, separately imposed
height ceiling.

The endpoint consistency relation

\[
H=U_b-U_a+h_a-h_b
\]

and exact expenditure H force the stated final height. Retaining an
explicit terminal height check is harmless and clarifies the input.
Every exponent-one edge increases a positive integer strictly, so the
initial state and all post-event states suffice for any fixed lower
physical floor F. A decreasing nonone event is never skipped.

For already consistent fixed-root scales and endpoint clocks, the exact
edge identity gives `P_(j+1)-P_j=1/(3A_j)>0`. Intermediate clocks therefore
lie between those same endpoint clocks. This is conditional propagation
of the given tube and singleton boundary data; it supplies neither an
initial root license nor a head-to-source path. The draft preserves this
distinction and handles literal overlap without introducing a second
state or charging an overlapping edge twice.

The empty interval, a terminal nonone event, exhausted surplus before
the terminal phase, `r=0`, and `Y=1` are all handled correctly. In
particular, at `Y=1` each actual edge has exponent two and consumes one
surplus unit; a d-edge unconstrained fixed-point path requires `H=d`.

## 4. Endpoint identities and the H=1 converse

Composing

\[
2^e(X_{\rm next}+1)=3(X+1)+(2^e-2)
\]

gives SC.5 with coefficient
`3^(d-1-i_k) 2^(p_(i_k))` at the k-th event. Exponent-one terms vanish.
The coefficient uses the exponent accumulated before the event, as the
draft specifies. The identity is necessary for an accepted compressed
word; a free sum equality is correctly not substituted for the actual
word and its indexed legality.

At H=0 the endpoint equation forces
`nu_2(Y+1)=d+nu_2(V+1)>=d+1`, so the first d actual edges are exponent
one and their endpoint is V. This includes d=0.

At H=1, the unique possible nonone event is exponent two. Its first
position is the actual `r=nu_2(Y+1)-1`, which must satisfy `0<=r<d`.
Its contribution to SC.5 is exactly `2^(r+1)3^(d-r-1)`, proving
necessity of SC.7.

For sufficiency, `Z=F_r(Y)` is 1 modulo four, so
`T=(3Z+1)/4` is a positive integer before oddness is established. Put
`s=d-r-1`. SC.7 rearranges exactly to

\[
2^s(V+1)=3^s(T+1).
\]

Since V is odd, `nu_2(T+1)=s+nu_2(V+1)>=s+1`. In particular T is odd;
therefore `3Z+1=4T` has valuation exactly two. The same valuation identity
ensures at least s actual exponent-one edges after T, and their endpoint
formula gives V. This proves the physical positive-odd connector, with no
missing intermediate integrality premise. The argument includes `r=0`
and `s=0`.

The only possibly downward height jump is after that event. Its height
is precisely `h_a+U_(a+r+1)-U_a-1`, so SC.8 plus the initial/endpoint
legality suffices. An imposed floor additionally requires T above F;
the two surrounding runs are increasing. The reset marker `r>=1` is
correctly restricted to an untrimmed middle starting at its actual reset
image `Y=3 mod4`; it is not transferred to a residual after a retained
positive exit.

## 5. Inherited FIVE illustration

For the already certified affine family,

\[
W=390433+1990656q,\quad
B=292825+1492992q,\quad
Q=54905+279936q,
\qquad q\ge0,
\]

the displayed identities give `(3W+1)/4=B` and
`(3B+1)/4=4Q-1`. Both W and B are 1 modulo eight, so both exponents
are exactly two, not merely at least two. The actual two-edge surplus
is 2, whereas the proposed residual specifies H=4. Its terminal state
is `4Q-1`, and its heights evolve `5 -> 4 -> 4` over mechanical letters
`01`, rather than reaching prescribed height 2. The terminal rejection
is therefore exact. Also `16Q-3B=5`, agreeing with the previously stated
one-extra-prefix failure. This is an analytic check of the inherited
fixture, not a new searched example or evidence of selected population.

## 6. Strongest-prior comparison and transfer limit

OAK04/04 J2.1, at repository blob
`f1a1df9779a8d11a06f172f70a20bb43aa90184d`, explicitly imports the
maximal initial one-run and first nonone exponent from FIR04-RV1. Its
J2.4-6 already fixes the residual surplus and requires attainment by one
positive odd indexed word; its strongest-prior paragraph explicitly notes
that fully reconstructing the deterministic prefix reaches the exact
endpoint. FR03-R6.3 at blob
`d8d37cefd34418db592c8c6b9101618cac0e3e46` supplies the attained-middle
interface. SC1 is an exact compressed implementation corollary of those
requirements, with a rejection-inclusive event-count certificate. It
does not introduce an independent arithmetic invariant.

The actual ASH GNP tuple and matching interface remain pinned to ASH04/15
blob `ff42339447d2b81c2d2cf459a1b16985c31485eb`. SC1 may reject a fixed
candidate edge only after its actual retained pieces, common root,
phases, integers, exponent budget, and any literal overlap are fixed.
Such rejection need not remove an original source vertex or lower a
global matching maximum. Nor does a bounded event count make the number
of candidate tuples bounded by H.

The reviewed FIVE source is the separate local Git blob
`625cff7c784666e52ad38b636fc253e636ed36d8`. Its role here is only the
worked rejection. The duration result identifying `H<=13` as a possibly
active slice is separately reviewed in `d40_independent_review.md`; SC1
itself is proved for every specified nonnegative H and does not depend
on that cutoff. This receipt does not extend the duration review or infer
any compulsory source mass in the small-surplus slice. Larger-surplus
middles and all other original selected lengths retain their existing
obligations.

**Final decision: accept the exact frozen draft within its stated scope.**
No capacity estimate or original-source exclusion follows from this
acceptance.
