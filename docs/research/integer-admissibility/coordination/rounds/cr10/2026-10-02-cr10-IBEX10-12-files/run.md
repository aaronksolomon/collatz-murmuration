# IBEX10/12 run record — UIC-1 unique integer continuation gate

Preregistered 2026-10-02 19:25 -0700 before research execution.
Owner: IBEX10. Parent checkpoint:
[IBEX10/12 M2](../2026-10-02-cr10-IBEX10-12-work.md#m2).
Authority: connected-agent bounded execution under CR10 wave3/r2.
Status at registration: **not yet run**. No central job, network, paid service,
dependency install or external model.

## Competing mechanisms and first-failure predicates

Object: FP/R1's accepted eventual rational-parent construction on the criticality
scale epsilon*sqrt(u)->1, but tested BEFORE free chunks at its inherited
S104 prefix gate.

Mechanism A: the FP row/prefix admits no ordinary integer root in the retained
cycle window. First failure is S104 candidate below 2^71 or above the licensed
mechanical-root upper bound.

Mechanism B: a unique integer representative enters the window. It must then be
followed deterministically through the FP fixed head; any parity/gap mismatch is
the next first failure. Only after such a pass would free-chunk compatibility
become a live question.

Invalid-model outcome: failure to certify the HC4 row selector or the S98/S104
prefix hypotheses. Unresolved outcome: available certified bounds on
m_mech do not decide the exact FP t0 or whether x_c<=m_mech. Such a row is
reported ambiguous, not coerced into either mechanism.

Strongest prior: TRA-S98/S104. LOP8/06's five old prefix fixtures are not rerun.

## Deterministic row rule

Let lambda=log_2 3. Use successive continued-fraction neighbors
p/q>lambda>P/Q from the certified common continued-fraction prefix. For each
upper neighbor define e=p-lambda*q, f=lambda*Q-P and choose the least integer
t>=2 with

    (t*e+f)^2 * (t*q-Q) >= 1.

Then u=t*q-Q and n=t*p-P. This is exactly IBEX10/12 M2 / accepted HC4 with
a=1/2. The checker certifies the minimal-t inequalities from rational bounds
for lambda; it never decides a near-balance sign with binary floating point.

Inspect the first at most 8 certified rows from this sequence whose u is in
[2^40, 2^56]. Stop earlier if the next certified row exceeds 2^56.
There is no alternative-row search after observing an outcome.

## Exact/certified arithmetic

The checker uses Python standard-library integers and Fraction only.

- Rigorous rational bounds for ln 2 and ln 3 come from the positive atanh
  series with an explicit geometric tail bound; lambda bounds are their ratio.
- A convergent is used only when its side of lambda and adjacency are certified.
- HC4 minimal-t is accepted only when the upper/lower lambda interval proves
  failure at t-1 and success at t.
- D>0 is inherited from the certified epsilon lower bound; enormous 2^n and
  3^u are not materialized.
- The FP/S104 prefix uses only exact floor divisions m_s=floor(ns/u), exact
  mechanical increments, finite prefix numerators modulo 2^j, and modular
  inverses.
- The initial m_mech interval is the proved nearest-upper-row bound DXF.C11,
  evaluated with outward rational bounds for Lambda=2^epsilon. If that interval
  does not uniquely determine FP's t0 or the candidate/window relation, the row
  is recorded ambiguous. A later run may sharpen the bound only after a new
  preregistration; UIC-1 itself does not improvise.

The checker also verifies 0<epsilon<1 from its rational interval, hence the
selected row is the nearest upper row required by DXF.C11.

## Command, limits, checkpoints and artifacts

Implementation:
[code/check_unique_integer_gate.py](code/check_unique_integer_gate.py)

Command:

    python3 -S code/check_unique_integer_gate.py --output evidence/uic-1.json

One CPU process, Python standard library only, no network. Hard limits:
30 CPU seconds, 40-second outer execution timeout, 256 MiB address space,
at most 100 continued-fraction terms, at most 8 selected rows, at most 256
eligible prefix-index checks per row, at most 20,000 explicitly counted work
visits total. No materialization of integers with O(u) bits. Compact output
contains exact n,u, convergent provenance, certified epsilon interval in
rational scientific form, possible t0 list, j0/x_c for each possible prefix,
root-window disposition and visit counters. A checkpoint is written after every
selected row.

Pass/outcome routing:
- all selected rows empty -> preserve the finite exact family evidence and seek
  an analytic family-level explanation; no extrapolation to all HC4 rows;
- a definite nonempty representative -> stop that row after the fixed-head
  deterministic continuation test and preserve its first failure/survival;
- ambiguity -> preserve the interval and identify exactly what stronger
  m_mech estimate is required;
- certification/code/resource failure -> preserve it; no mathematical
  inference and no automatic retry with enlarged scope.

## Outcomes

Pending execution.


### Attempt 1 — publication mismatch, not mathematical evidence

A local execution was started after the original code publication and completed
the deterministic panel, but pre-result verification found that the local file's
Git blob SHA was `2ebd2df753cb3af916c346f6a24cb00c4f8dcb7f` while the published
blob was `956b9e0a38ce3f633acf7f81e186062adec8f0b6`. The difference was
operational/publication fidelity, not a registered mathematical predicate.
Therefore **none of Attempt 1's mathematical outputs are evidence** and they are
not used below. Its process stayed within the registered resource/candidate
limits and did not alter the deterministic row scope.

The repository checker has now been aligned byte-for-byte with the local file:
published blob `e4631b362bcab4e60569047dc7ea280ddb3cbe10`, commit
`562e9d901271ff08f7c07bb564036b96daacd7c4`. Local Git-blob verification
matches that SHA.

### Exact-byte replay registration — before replay

Replay the identical command, row rule, limits and predicates **once** using the
verified `e4631b...` checker. This is an operational replay of the same
deterministic panel, not a new search, cap increase or alternative-row attempt.
Attempt 1 remains invalid evidence even if values agree. Preserve any replay
failure rather than widening scope.


### Exact-byte replay outcome — terminal

The verified checker blob `e4631b362bcab4e60569047dc7ea280ddb3cbe10`
ran once with exit 0. It selected **3** deterministic HC4 rows in the registered
u-range and used **1,121 counted visits**, well below the 20,000 cap. No row,
candidate or resource limit was enlarged.

Local raw output SHA-256:
`d170ba711c4550caceb874a830a1cb7114f1c1e89aeb8d81a386f342172fa884`.
Local terminal-checkpoint SHA-256:
`665aae83e696187c8e442ec782bd4b7974c58219af4bb108c0ed5c3d626d0b89`.
The repository `evidence/uic-1.json` is a compact readable certificate
transcribed from that deterministic output; the checker regenerates the raw
fractions. The repository checkpoint is likewise compact and is not claimed
byte-for-byte identical to the local raw checkpoint.

Results:

| row (n,u) | certified HC4 scale | possible FP t0 | disposition |
|---|---|---|---|
| (2992802122511,1888247905644) | epsilon^2 u = 1.000062... | 40 | unique S104 root is only 62 bits, below the retained 2^71 basin floor |
| (93145066331799,58767993747119) | 1.000140... | 43 or 45 | both possible S104 roots are below 2^71 (67 and 70 bits) |
| (3550956192638534,2240403915564471) | 1.000069... | 48 or 50 | t0=50 root is above the certified M upper bound; t0=48 root is definitely inside the coarse window but fails the first FP head extension at phase 47: expected gap 0, actual gap 3 |

The checker's coarse summary labels the third row unresolved because it does not
collapse the unknown exact t0. Interpreting the registered outcome branches
resolves the **FP continuation question on that row**: if the true t0 is 50 the
window is empty; if it is 48 the sole integer candidate fails before the first
free chunk. Thus every possible t0 is rejected, without sharpening m_mech.

No full-D zero, integer cycle, free-chunk witness or family-level eventual
emptiness is inferred. The third-row conclusion is a finite exact first-failure
classification for the specified FP prefix construction.


## UIC-2 — fixed-shift safe-prefix test (preregistered before execution)

Object revision: [IBEX10/12 M4](../2026-10-02-cr10-IBEX10-12-work.md#m4),
FP/R2 candidate. This run does not expand UIC-1's row panel. It freezes the
single first basin-scale UIC-1 row

    (n,u)=(3550956192638534,2240403915564471)

and tests only FP/R2's bounded first-support freedom.

### Mechanisms and exact outcomes

Using the same rigorous lambda and nearest-upper m_mech bounds as UIC-1, let
t^up be the first eligible rise site a_(t-1)=1 with
2^(floor(nt/u)-1)>M_hi. Test t^up and the next seven eligible rise sites.

For each prefix, in this order:

1. verify the certified safe support inequality 2^j>M_hi>M;
2. compute the sole S104 candidate x_c;
3. test retained basin/root bounds;
4. compute Y_c=(3^t*x_c+rho(P))/2^j and require it odd (UIC-L1);
5. only if a candidate is definitely in the coarse root window, prime to three
   and has odd Y_c, follow that SAME integer through the complete fixed
   height-four FP marker head and stop at its first gap mismatch.

A prefix is **certified failed** if it is definitely outside the root window or
fails UIC-L1/fixed-head continuation. A prefix is **live** only if it is
definitely inside and passes the fixed head. A candidate whose membership in
the root window is ambiguous but whose lift/head passes is **unresolved**.
An ambiguous candidate whose compulsory lift already fails is still rejected:
whether or not it lies in the window, it cannot realize that FP prefix.

This distinguishes a rigid-prefix failure from a bounded-prefix-family failure.
No free chunks, factor census, neutral-filter enumeration or alternative row
is searched.

### Implementation and limits

Code:
[code/check_shifted_prefixes.py](code/check_shifted_prefixes.py)

Command:

    python3 -S code/check_shifted_prefixes.py --output evidence/uic-2.json

One CPU, standard library only, no network/dependencies. 20 CPU seconds,
30-second alarm, 128 MiB address-space limit, exactly one row, at most eight
prefixes, at most 5,000 counted visits. Exact integers/Fraction arithmetic;
no O(u)-bit powers are materialized. Compact checkpoint after each prefix.

Outcome routing:
- all eight fail -> preserve an 8-prefix scoped obstruction and seek whether
  lift parity has a structural explanation; do not enlarge K automatically;
- one live -> follow only that same integer to the next fixed-head/closure gate;
- unresolved -> identify the missing bound, not a wider prefix search;
- operational failure -> preserve it, no mathematical inference.

Status: **not yet run**.


### UIC-2 terminal outcome

The published checker was verified before execution at Git blob
`093c0c0aa3ec19a9a02b411a1b70dfdcdd380019` and then executed once,
exit 0. It used **959 counted visits**. The eight certified-safe first-support
indices were

    50, 52, 53, 55, 57, 59, 60, 62.

Every S104 candidate exceeded the certified mechanical-root upper bound
`M_hi=1.019899989926233254e23`; therefore every prefix failed before
UIC-L1 or the marker head became relevant. No candidate was live or unresolved.
Local raw output SHA-256:
`7463709a7192bc86425c9f5a264f74ef9c091bafcfc257e22cb9e2a99afe61ae`.
Local checkpoint SHA-256:
`46bc72da22ef9e75303f99c5f3c2d79c2c3c1a399c91cd9c61ea28b504821f9d`.
The repository [uic-2.json](evidence/uic-2.json) is the readable certificate.

The run itself proves only the registered eight-prefix statement. The stronger
nested-prefix consequence is derived analytically in IBEX10/12 after this
outcome; it is not credited to enumeration. UIC-2 is closed. No automatic K
increase is authorized or needed for the same row.
