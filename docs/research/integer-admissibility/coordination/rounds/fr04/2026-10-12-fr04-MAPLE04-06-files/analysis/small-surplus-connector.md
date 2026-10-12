# Small-surplus exact attained-middle criterion

Date: 2026-10-12. Analytic helper lemma for MAPLE04, prepared by
`hard_carrier_audit`. **Author proof; independent exact-text review pending.**
No reserved identity is claimed and no shared source file is edited.
No numerical research, executable implementation, or Lean execution was
used. The finite procedure below is a mathematical specification.

## 1. Scope, prior and outcome

Fix positive odd integers Y and V, an integer length `d>=0`, and total
exponent `E=d+H`, with integer `H>=0`. The task is to decide whether the
unique positive odd accelerated Collatz trajectory from Y reaches V after
exactly d edges with total exponent E, retaining the supplied indexed
height conditions. In the duration slice of interest, `0<=H<=13`.

**Lemma SC1.** This exact fixed-middle test uses at most `H+1` all-one
run batches and at most H queries of a nonone exponent. These bounds
include rejected candidates. On acceptance it supplies an exact compressed
word with at most H nonone events and a proof of all intermediate height
and positive-odd conditions. In particular, at `H<=13` there are at most
fourteen run batches and thirteen nonone exponent queries.

This is a computational corollary of deterministic forward iteration,
the existing forced-prefix formula in OAK-J2.1 (attributed there to
FIR04-RV1), and the exact attained-word interface FR03-R6.3. It is not
a new invariant, an occupied-capacity theorem, or a proof that a small-H
class contains any original selected mass. The small count concerns
large-integer operations and a compressed certificate; it is not a claim
of constant bit complexity or a measured running time.

## 2. Exact maximal one-runs

For every positive odd integer X put

\[
r(X)=\nu_2(X+1)-1\ge0.
\]

Its next exactly `r(X)` odd edges have exponent one. For every integer
`0<=q<=r(X)`, their endpoint is

\[
F_q(X)=\frac{3^q(X+1)}{2^q}-1.
\tag{SC.1}
\]

These are positive odd states. For `q<r(X)`, the current state is
3 modulo four and its next valuation is exactly one. At `q=r(X)`, the
state is 1 modulo four and the next exponent is exactly

\[
e=\nu_2(3F_r(X)+1)\ge2.
\tag{SC.2}
\]

Indeed the valuation of `F_q(X)+1` is `nu_2(X+1)-q`; this proves every
claim, including `r=0`. The next nonone edge is taken only when it lies
strictly inside the remaining requested interval. Ending exactly at the
last state of the one-run does not require or charge that next event.

## 3. Indexed input and the finite decision procedure

For a canonical span, fix `0<=a<=b=a+d<=u`, its exact mechanical
`U_j=floor(jz/u)`, and supplied endpoint heights `h_a,h_b`. Reject
inconsistent input, including nonintegral/negative budgets, illegal
endpoint heights, or

\[
H\ne U_b-U_a+h_a-h_b.
\tag{SC.3}
\]

Use current phase i, state X, height L, remaining length n and remaining
surplus h, initially `(a,Y,h_a,d,H)`. An optional physical floor F is
checked initially and after each nonone event. The generic positivity
version takes `F=1`; genuine FR04 data may impose `F=2^71`.

Repeat the following exact rules:

1. If `n=0`, accept exactly when `h=0`, `X=V`, and `L=h_b`.
2. Compute `r=nu_2(X+1)-1` and `q=min(r,n)`. Advance the q actual
   exponent-one edges by SC.1, update
   `L <- L+U_(i+q)-U_i`, `i <- i+q`, and `n <- n-q`.
3. If `n=0`, apply the terminal acceptance rule in step 1. Do not take
   a nonone event outside the requested interval.
4. Now the next actual exponent is nonone. If `h=0`, **reject before
   querying or advancing that event**. Otherwise compute
   `e=nu_2(3X+1)` and `g=e-1>=1`. If `g>h`, reject without advancing it.
5. Advance the one exact event:
   `X <- (3X+1)/2^e`,
   `L <- L+(U_(i+1)-U_i)-g`,
   `i <- i+1`, `n <- n-1`, `h <- h-g`.
   Reject a failed height or floor condition; otherwise repeat.

This is a deterministic test. It does not enumerate alternative event
locations or split the surplus into independently chosen pieces.

**Soundness and completeness.** Each run is exactly the initial maximal
one-run, capped only by the requested terminal phase. Each following
event has its exact valuation and hence a positive odd quotient. Thus
every advanced edge is an edge of the unique true trajectory from Y.
A surplus overshoot, a necessary further event after the budget is
exhausted, an illegal induced height, a failed floor, an unspent terminal
budget, or a wrong terminal integer rules out the specified tuple.
Conversely a true path of the specified length and exponent total cannot
trigger any such rejection and necessarily reaches the acceptance rule.

**Count, including rejection.** Each advanced nonone event consumes at
least one surplus unit. With h still positive, at most `H-1` earlier
events can have been advanced, so even a final queried event that
overspends the remaining budget is at most the H-th query. Once h is zero,
step 4 rejects without another event query. There is at most one one-run
batch before each queried event and at most one final batch. Hence the
bounds are H event queries and `H+1` run batches. Length decreases at
every event and at every nonempty run; zero-length runs cause no loop.

## 4. Why the compressed height and floor checks are exact

During an exponent-one run from phase i,

\[
L_{i+q}=L_i+U_{i+q}-U_i.
\tag{SC.4}
\]

The mechanical count is nondecreasing. Hence nonnegative starting height
ensures nonnegative height throughout that run. Also
`L_(i+q)-U_(i+q)=L_i-U_i`, so the canonical upper bound `L<=U` is
preserved. At a nonone event the new difference `L-U` decreases by g;
its upper bound is preserved too. Thus only the post-event lower heights
need checking, together with the supplied endpoint and root boundary
conditions. SC.3 and exact surplus expenditure force the terminal height;
retaining its explicit check makes the specification unambiguous.

Every exponent-one edge strictly increases a positive integer. Therefore
checking the floor at the initial state and after nonone events checks it
throughout the entire path. A nonone event can decrease the integer, so
its resulting state must not be omitted from this check.

If the input also carries one fixed numerical root, its indexed scales,
and correctly ordered endpoint clocks within that root's allowed interval,
every exact edge gives `P_(j+1)-P_j=1/(3A_j)>0`. Intermediate clocks then
lie between the fixed endpoint clocks. This is the existing FR03-R6
propagation of the fine-phase tubes, not another budget or a root license.
An endpoint at phase zero or u retains its exact singleton boundary;
no unspecified cyclic lift or earlier head attachment is supplied.

## 5. Terminal and degenerate cases

| Case | Required behavior |
|---|---|
| `d=0` | Accept only `H=0`, `Y=V`, and matching endpoint heights/boundaries; no run or event query |
| Remaining interval ends before or exactly at the end of a one-run | Stop there; require zero remaining surplus and the exact fixed endpoint |
| Last requested edge is a nonone event | Take it, charge its actual `e-1`, and use the terminal test immediately |
| `r=0` | The next event is immediate; no fictitious exponent-one edge is inserted |
| All surplus spent before the end | The rest must fit within the next actual one-run; otherwise reject without another event query |
| `Y=1` | `r=0`, `e=2`, next state 1; positive length consumes one surplus per edge, so termination still holds |
| Supplied final root integer or a literal overlap | Acceptance must satisfy that same boundary/overlap record; the procedure does not replace it with another local witness |

For the unconstrained positive-odd fixed point `Y=V=1`, a d-edge path
therefore has `H=d` and `E=2d`. Additional canonical-height or FR04-floor
requirements can reject it independently, as they should.

## 6. Compact endpoint identities

An accepted word has the form

\[
1^{r_0}e_1\,1^{r_1}e_2\cdots e_m1^{r_m},\qquad
e_k\ge2,\quad m\le H,
\quad\sum r_j+m=d,\quad\sum(e_k-1)=H.
\]

Let `i_k` be the zero-based position of event k and `p_(i_k)` the
accumulated exponent before it. The endpoint identity has at most H
nonzero terms:

\[
\boxed{
2^E(V+1)-3^d(Y+1)
=\sum_{k=1}^{m}
3^{d-1-i_k}2^{p_{i_k}}(2^{e_k}-2).}
\tag{SC.5}
\]

It follows by composing
`2^e(X_next+1)=3(X+1)+(2^e-2)`; all exponent-one terms vanish.
This is a sparse rewriting of the existing affine numerator, not a new
invariant. The run/event certificate also specifies the actual word;
an arbitrary sum equality without its word and legal indexed conditions
is not substituted for that certificate.

At `H=0`, this reduces to

\[
2^d(V+1)=3^d(Y+1).
\tag{SC.6}
\]

Positive odd endpoints make this sufficient for the actual all-one word:
the equation forces `nu_2(Y+1)>=d+1`. Its indexed height checks remain.
This is exactly the zero-surplus case already absorbed by OAK-J2/FR03.

### H=1: one exact two-prime endpoint equation

For `d>=1`, exactly one event is possible, and its exponent is two.
Put `r=nu_2(Y+1)-1`. If `r>=d`, no path of this length has surplus one.
If `0<=r<d`, the physical connector exists **if and only if**

\[
\boxed{
2^{d+1}(V+1)-3^d(Y+1)
=2^{r+1}3^{d-r-1}.}
\tag{SC.7}
\]

The unique word is `1^r,2,1^(d-r-1)`. Necessity is SC.5.
For sufficiency let `Z=F_r(Y)` and `T=(3Z+1)/4`, a positive integer.
Writing `s=d-r-1`, equation SC.7 becomes

\[
2^s(V+1)=3^s(T+1).
\]

As V is odd, `nu_2(T+1)=s+nu_2(V+1)>=s+1`. Thus T is odd, the
event at Z has exact exponent two, and T admits at least s further
exponent-one edges ending at V. No intermediate integrality premise is
missing. The only possible downward height jump occurs just after the
event; in addition to the input endpoint relation its check is

\[
h_a+U_{a+r+1}-U_a-1\ge0.
\tag{SC.8}
\]

If a higher physical floor is required, also check T against that floor;
the two one-runs are increasing. The cases `r=0` and `r=d-1` are
included. For `d=0,H=1` the empty-span rule rejects before SC.7.

For an **untrimmed GNP middle starting at its actual reset image**,
`Y=3 mod4` additionally gives `r>=1`. If the unique nonone event occurs
inside such an H=1 middle, then `d>=r+1>=2`. This extra reset marker must
not be imposed on a residual beginning after a retained positive exit,
whose initial state can instead have `r=0`.

### Previously certified two-edge rejection, without a new execution

The reviewed five-edge fixture has the following middle endpoints,
using q solely as its nonnegative affine parameter:

\[
W=390433+1990656q,\qquad Q=54905+279936q.
\]

It prescribes `d=2,H=4,E=6`, with heights 5 and 2 and mechanical letters
`01`. Its existing exact identities give

\[
W\xrightarrow{2}B=292825+1492992q
\xrightarrow{2}4Q-1.
\]

Both W and B are 1 modulo eight, so both maximal one-runs have length
zero and both nonone exponents are exactly two. SC1 therefore ends its
two requested edges with surplus used equal to 2, remaining surplus 2,
integer `4Q-1` instead of Q, and computed height 4 instead of 2. It
rejects at the terminal test. This is the already certified FIVE algebra,
used to illustrate the exact criterion; no new numerical example was
searched or executed. The existing one-extra-prefix numerator test
`16Q-3B=5!=1` rejects the same prescribed attachment as well.

## 7. Relation to the GNP residual and source ledger

Apply SC1 only to the same fixed residual tuple obtained after the actual
retained prefix and suffix, with its own length, exponent sum, integers,
phases, heights and root data. A prefix/suffix overlap is first resolved
by identical literal states and letters; it is not charged twice.

The prior duration pruning shows why `H<=13` is a specific residual slice
of interest on GNP6's less-than-90,000-edge spans. SC1 closes an exact
per-tuple feasibility test on that slice. It does not show that any
compulsory source weight enters the slice, bound the number or weight of
accepted candidates, or dispose of `H>=14` middles. Their duration gate
may be automatic while their exact attained connection remains necessary.

Read source identities:

- FR03 results, exact splice R6.3: repository blob
  `d8d37cefd34418db592c8c6b9101618cac0e3e46`.
- OAK04/04, J2.1–6 and its first-positive-prefix attribution to FIR04-RV1:
  repository blob `f1a1df9779a8d11a06f172f70a20bb43aa90184d`.
- ASH04/15 GNP, actual two-ended tuple and matching scope: repository blob
  `ff42339447d2b81c2d2cf459a1b16985c31485eb`.
- The independently reviewed FIVE fixture, exact scratch Git blob
  `625cff7c784666e52ad38b636fc253e636ed36d8`, supplies only the analytic
  worked rejection above; it supplies no original GNP population.
- The new duration-slice implication is detailed separately in
  `/workspace/scratch/a451f31a3501/d40_independent_review.md`; it is not
  required for SC1, which holds for any specified nonnegative H.

No candidate list, capacity computation or experimental witness accompanies
this proof. Independent review of this concrete mathematical specification
is requested before public acceptance.
