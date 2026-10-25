# ELM7/02 run record — one fixed prescribed O7-F connector

Owner: ELM7; date2026-10-25 America/Los_Angeles.
Parent: [ELM7/02](../2026-10-25-fr07-ELM7-02-work.md).
Status: **preregistered, not yet executed**.
Standing authority: FR07 AGENTS and the explicit2026-10-25 resume. This is
one bounded local diagnostic, not a root/word/row census, paid/external job,
installation, Lean/Lake check or automatic panel expansion.

## R1 — preregistration before scientific execution

### Question, sources and exact singleton

Can the FIRST prescribed interior gap of O7-F join its integer endpoints on
the unique native orbit, and where does an exact necessary condition first fail?

Sources: OAK7/01 blob23440d48fc04ccd7023c146854998cd761ad87e5 §§5,7,9,11;
OAK7/02 blob20b928a149329fb90e62b167e8217967824d531d §4 identifies the same
numerical input and finite head; ELM7/02 §4 records the residual minimum.
The OAK/02 claims are candidate analytic work; the fixed input arithmetic,
head and local controls are checked directly here rather than assumed.

The entire domain is fixed in advance:
- Exact row(n,u,z)=(217976794617,137528045312,80448749305).
- ONE numerical root x0=2^73-1. Its first35 odd edges have exponent1,
  giving the finite head through k=34 and a one-edge guard.
- Auxiliary s0=30000,p0=4096. Construct ONLY sources i=1,2 by
  s_i=min{t>=s_(i-1)+800:0<q_t<u-z}, checking at most3 indices each.
- At L_s=0, A_s=3^s/2^(s+U_s). X_i is the least integer greater than
  A_s(x0+p_(i-1)+4), congruent to27 modulo32 and prime to3;
  p_i=X_i/A_s-x0. Implement as the least of residue59 or91 modulo96.
- At both sources retain their exact packet(1,2). At the SECOND source
  generate exactly54 native backward edges by the existing least e in2..7
  that makes(2^eY-1)/3 a positive odd integer prime to3.
- The prescribed gap starts at a=s1+2 with integer Y=(9X1+5)/8,L_a=0.
  It ends at b=s2-54 with integer Z from that native backward chain and
  height L_b inherited from the same canonical index.
- Put g=b-a, E=g+U_b-U_a-L_b. Controls require744<=g<=746, E>=g,
  0<=L_b<=185, and prescribed clock increment2<DeltaP<68.
- Run the unique native odd map from Y for EXACTLY g edges, even after a
  necessary condition fails. This is at most746 edges, not an adaptive depth.

No other root, pair, source, ancestry depth, connector length or word family
is authorized by this preregistration. Do not choose a replacement if it fails.

### Exact scalar certificate and input controls

Use128 terms each of
log2=2 sum[(1/3)^(2j+1)/(2j+1)] and
log3=2 sum[(1/2)^(2j+1)/(2j+1)].
For r in{1/3,1/2}, the omitted positive tail is at most
2r^257/(257(1-r^2)).
Rational lower/upper bounds for s=n log2-u log3 give
s_low<delta<s_high/(1-s_high) when0<s_low<s_high<1.
Check delta*x0>B_*, delta<2^-40, delta*x0<2^33 and
u*s_high/log2_low<1/4 using rational cross multiplication.
This is a fixed256-term arithmetic certificate, not parameter search.

Validate the head formula, two source residues and minimal rounding, strict
flat phase, packet valuations, incoming54 divisibility/oddness/prime-to3,
canonical heights, state floor and endpoint exponent/multiplier relation.
If any control fails, report MODEL_CONTROL_FAILURE and preserve the outputs;
do not interpret a connector exclusion.

### Observations and outcomes fixed before execution

Record every native edge: absolute index, state, exponent, cumulative exponent,
canonical height, and exact flags for:
1. first negative canonical height;
2. first state at or below x0 at a nonroot index;
3. first prefix clock exceeding the prescribed endpoint clock;
4. first failure of ELM7's optimistic residual-price minimum;
5. first insufficient remaining exponent budget.
Also record final state, final exponent sum, prescribed Z,E and exact equality.

The normalized comparison is C*=2^E Z/3^g-Y and
C_d=2^p_d Y_d/3^d-Y; the residual criterion is
2^(E-p_d)Z>=3^(g-d)(Y_d+1)-2^(g-d) when the exponent budget permits it.
If the exponent budget has already failed, record that fact rather than a
negative integer-shift error.

Classify the first observed failure against OAK's candidate Q4 condition
X1 mod128=59. If it is the same fourth-source-edge obstruction, explicitly
absorb it into that source instead of claiming a new mathematical restriction.

Possible outcomes:
- **REJECTED_SINGLETON:** exact necessary condition or final equality fails;
  excludes only this prescribed gap, not all roots or O7-F populations.
- **ATTAINED_SINGLETON:** endpoint/exponent equality and all inherited guards
  pass; certifies only this local connector, not head attachment, ARR or return.
- **MODEL_CONTROL_FAILURE:** controls fail; no scientific connector verdict.
- **INCOMPLETE_LIMIT/ERROR:** retain last checkpoint and every partial row;
  no absent-row claim or automatic enlargement.

A whole-population capacity upper, a frequency law, original selected-set
membership and canonical adoption are outside every possible result.

### Commands, environment and hard ceilings

Expected environment: existing system Python3, standard library only.
No package installation, network job or formal checker.

Producer command from repository-analogue working directory elm7:
    timeout --signal=TERM --kill-after=2s 30s python -u 2026-10-25-fr07-ELM7-02-files/connector_probe.py --out-dir 2026-10-25-fr07-ELM7-02-files/producer

Independent checker command on exactly the same singleton:
    timeout --signal=TERM --kill-after=2s 30s python -u 2026-10-25-fr07-ELM7-02-files/connector_check.py --out-dir 2026-10-25-fr07-ELM7-02-files/checker

One producer and one independently authored checker are allowed, with no
scientific repeat or domain change under R1. A failed launch or syntax failure
must be preserved and described before a corrected invocation.

Per process:30seconds wall/CPU,256MiB address-space ceiling, at most2MiB
aggregate output, at most4096bits per native state, at most746 forward
connector edges,54 backward edges, two packets and35 head edges.
All arithmetic is exact integer/rational; no floating estimate decides a claim.
Large multipliers are stored by their defining index/height rather than
unbounded decimal expansion.

Stream JSONL rows and flush; write a replaceable current checkpoint after
each edge. The checkpoint is operational state, not a substitute for the
append-only scientific row log. Run under a platform-managed execution session;
inspect completion or partial output. Use terminal redirection to preserve
stdout/stderr launch logs. No background process persists after return.

### Preservation and independent check

Publish the producer/checker source, finite rows, summaries, checkpoints and
launch logs in this matching artifact directory. Preserve failed/partial
evidence. Record exact source/output SHA-256 and Git blobs in the parent or
the outcome appendix. An independent checker reconstructs the fixed inputs
and uses a separately written arithmetic path; agreement is only evidence
at this singleton. Independently review the mathematical scope and assembled
published result. Author rereads are not independent review.

## R2 — outcome

Pending execution after verified publication of R1.
