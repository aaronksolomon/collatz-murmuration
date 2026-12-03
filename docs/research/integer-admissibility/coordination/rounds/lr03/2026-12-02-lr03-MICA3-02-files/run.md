# MICA3/02 bounded native-join probe

## Preregistration — 2026-12-02, America/Los_Angeles

**Proposed implication tested.** Do the explicit critical endpoint, correction,
boundary-run and height inequalities below, on the same integer boundary
data and coupled count row, already imply an admitted ordered middle?
A surviving relaxed candidate whose deterministic native continuation fails
a required join is an informative adverse result. It is not a native retained
counterfamily. An empty finite selection does not prove asymptotic exclusion.

**Sources.** Frozen MICA3/01 Git blob
`14a011cbf96509bff19daa749e5b78a996463bae`, especially §§13,16;
SLATE3/01 blob `6d03c5dd6c59b3a0b34b194767f6200132655295` §§3–4,8–9.
The scientific direct remains blob
`b4da32d3bca1218bb1758b18e05190ccb2255cfc`.
The existing LR02 evaluator is unchanged and will be used only for any
selected complete native request, not to score an unadmitted boundary proxy.

**Fixed finite domain.** Set kappa=1/4. Enumerate B in {1,3,5}, k=2,...,20,
r=1,...,k and J=1,...,2k+8, retaining L=J-k+r>0.
For each tuple take the positive odd integer immediately below and immediately
above 3^r B/2^L. These are the only candidate values A.
Set h=k-r,
x=2^J A-1, z=3^J A-1, m=2^k B-1, y=3^r 2^h B-1,
e=2^L A-3^r B. Keep distinct tuples with x>m>2 and e nonzero.
The elementary native gate 3 not dividing m is applied before continuation:
after the initial odd step all later states are three-units. The small
80+1=81 boundary proxy (x,m)=(79,15) already fails this gate and is retained
only as a hand-worked first failure, not as a strongest-baseline survivor.

**Coupled count rows.** For n=3,...,512 take the largest u with 3^u<2^n.
Require ell=n-J-r>0 and b=u-J-r>0 with b<ell.
These closest contracting rows are a deliberate selection bias; this is not
all contracting rows, all boundary cofactors or all words. No 1539 or 2593
held-back observation is checked.

**Exact scalar gates.** Compute the full correction implied by endpoints
C=2^n y/(3^u x), root share R=(2^n y-3^u x)/((2^n-3^u)x),
prefix correction Cpre=2^(n-r)m/(3^(u-r)x), and middle correction
CV=2^ell m/(3^b z). Require:
- 1/4<=R<=7/4 and C<=(1+1/(3m))^3;
- CV>1; the two native boundary-run corrections have product at most C;
- Cpre-1-1/x<=8/m^2 and CV-1<=80/m^2;
- z>=m^2/72-1 and (2/3)^(J+r)<=384/m;
- AB|e|/N<=4x/2^(J+k), N=max(2^L A,3^r B).
All comparisons are exact rational/integer comparisons. Record the complete gcd
G, primitive height M=N/G and radical when affordable within the limit.
The unit-constant test rad^24<=M^23 is a labeled finite diagnostic, not a
substitution for the theorem's uniform constant or its full asymptotic scope.

**Native continuation and evidence selection.** For the first at most 16
distinct boundary tuples passing all scalar gates, ordered lexicographically
by (m,x,J,r,B), select their shortest passing n. Trace the deterministic
shortcut orbit from the actual x for at most n steps (n<=512), stopping at
a state<=2. Preserve complete observed words and states, the first failed
required boundary/minimum/join, the actual full correction, actual first
odd minimum and root share if the intended row is attained. Do not replace
the actual entrance with its least representative. If a selected observation
is a complete eligible native word, construct a request and replay it with
the frozen evaluator in a separately recorded fixed-list step; otherwise
retain the failed join as boundary evidence without a false native record.

**Budgets.** At most 50,000 boundary tuple candidates, 512 count rows,
16 selected continuations of at most 512 steps, 60 seconds wall time and
5 MiB total output. Abort the bounded probe on a limit; do not expand it
silently. No seed census, basin campaign, optimization over all parity words,
external model call, Lean work or canonical change.

**Command/environment.** Python standard library, exact integers and Fraction;
`python .../2026-12-02-lr03-MICA3-02-files/probe.py`.
Record Python version, source hash, counts, elapsed time and outcome after run.
The code and compact outputs live in this owned artifact directory.

**Useful null and adverse outcomes.** No scalar survivors means only that this
fixed cofactor/row selection is empty. Scalar survivors failing the first
native gate identify its exact missing dependence; they are compared with
the strongest already applied filters before any claim of new information.
A native survivor is finite calibration and must still retain every stated
predicate before it can challenge a proposed restriction. No numerical
outcome alone proves an unbounded family or uniform raw decay.

## Outcome of the preregistered boundary probe

Completed under Python 3.12.16 in 0.201648749 seconds, exit 0.
Source SHA256:
`362a2bbc682f77a9b5eac1d55940a74ad023f4420aff3107b60213f0170b7ae3`.

The probe examined 26,071 boundary tuples; 25,957 passed the positive-boundary
test, 17,347 the three-unit minimum gate, 1,601 the static source bounds,
and 1,599 had positive correction slack. There were 327 coupled-row trials.
Exactly 46 boundary tuples passed the complete listed scalar gates, accounting
for 175 passing count rows. The first 16 tuples under the preregistered ordering
were continued. None realized its prescribed complete native target.
Their minima range from 7 to 23; they are small finite controls.
None of these 16 passed the additional unit-constant radical diagnostic.
That diagnostic was not a selection gate, and no claim of survival of a stronger
unit-constant radical predicate is made.

Outputs are `summary.json`, `boundary-candidates.jsonl` and `traces.jsonl`.
These are boundary proxies and actual failed continuations, not official
native witnesses for the unadmitted endpoint targets. The 30 unselected
scalar-feasible tuples were not continued. No inference about their outcome
or about an asymptotic frequency is made.

## Fixed analytic controls — preregistration before replay

The following stage checks three constructions already derived analytically
by the internal helpers. It is a fixed-list verification, not an enlargement
of the boundary catalog or a new search for words.

1. Actual failed-join prefix from x=255, length 19, expected row (19,10),
   ending at 29. It contains the first middle odd source 205 that exceeds
   the critical correction allowance for the proposed m=31 boundary.
2. Pure-even repair: m=31, J=8, r=5,
   q=4273, A=(31*2^q+1)/3^8, x=2^8 A-1,
   word 1^8 0^q 1^5, expected row (4286,13).
3. One-odd repair: middle odd v=661, E=937,
   A=(661*2^E+1)/3^8, x=2^8 A-1,
   word 1^8 0^E 1 0^5 1^5, expected row (956,14).
   The exact join is (3*661+1)/2=992=2^5*31.

For the two repairs check the displayed integrality and exact first minimum,
critical product bound, contraction, survival, actual lift, beta<7 and
R<14/x. For q=4273 and E=937 check the least positive exponent within the
complete period 2*3^7=4374 of the respective fixed congruence; this is only
two specified modular checks. Also recover, for the single x=255 boundary
tuple, its coupled scalar-feasible rows within the already declared n<=512
set, to distinguish a full scalar control from correction slack alone.

Reuse the unchanged frozen LR02 evaluator and schema for exactly these three
requests, preserving every returned field. Source hash must be
`944deb66f85f934c7971078c83d565894c86ad144fb3be6d585a58d7862c19ae`.
Save `requests.jsonl`, `witnesses-01.jsonl`, `verify-controls.py` and
`controls-summary.json`. Maximum total native length is 5261 steps per
evaluation of the supplied observations; least and supplied replay multiplicity
is recorded separately by the evaluator. Limit 60 seconds wall time and 8 MiB
of new output. Stop on a mismatch or limit, without expanding the list.

The complete repairs are already covered by the prior bounded-complexity /
above-third decay mechanism as their even length grows. They explain an
actual join and its entrance cost; they are not retained counterfamilies,
minimum-cost repairs among arbitrary middles, or substitutes for the long
critical middle.


## Fixed-control outcome

Completed in 0.116240613 seconds under Python 3.12.16, exit 0, with zero
verification failures. Three exact official requests cover 5261 supplied
native steps. All actual entrances equal their least addresses (lift zero),
all states remain above two, and all three source lists are distinct.

The observed endpoints/rows are 255 -> 29 on (19,10), the pure-even repair
to 242 on (4286,13), and the one-odd repair to 242 on (956,14).
Both repairs pass the exact critical correction bound, theta<1/4, beta<7
and R<14/x. Least positive congruence exponents are exactly 4273 and 937.
The evaluator reports exactly the preregistered frozen source hash.

The single 255 boundary tuple has no coupled scalar-feasible closest
contracting row with n<=512. It remains a boundary-slack/first-reset control;
it is not labeled a survivor of that complete finite row test.

New output totals 2,969,385 bytes, including 2,964,728 bytes in the unchanged
official witness schema. The exact three-request list and all output fields
are retained. No extra requests or enlarged row range were run.



