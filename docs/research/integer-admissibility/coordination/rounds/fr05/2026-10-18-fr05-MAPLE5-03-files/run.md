# MAPLE5/03 — preregistered exact root-stratified source-capacity comparison

Author: MAPLE5. Date: 2026-10-18 (America/Los_Angeles).
Remit: evaluate a finite analytic source-code upper against the stronger
root-dependent lower on the same original ARR-selected population.
Status at this entry: **preregistered, not executed**.
Owned work: [MAPLE5/03](../2026-10-18-fr05-MAPLE5-03-work.md).
Source: adopted FR03 results, Git blob
`d8d37cefd34418db592c8c6b9101618cac0e3e46`, C6–C7 and R1–R2;
accepted MAPLE5-M11 logarithm lower, reused without rerunning its certificate.

## Frozen mathematical discriminator

For the one genuine selected length, use

$$
W(\mathcal A_\ell)>\frac{23343}{5440000}\frac{\delta x}{\Lambda}.
$$

At a licensed root in a dyadic band $2^{J-1}\le x<2^J$, with
$J\in\{72,73,74,75\}$, the same-root height interval has width
$<2^{h+J}$. A genuine stopped prefix reaching exponent $h+J$ therefore
occurs at most once at that height and fixed initial run. For the frozen
length domain below every genuine complete word reaches this threshold:
$\ell\ge34$ and the original cone imply total exponent $E\ge81$;
for $J>72$ any failure of uniform capture must be flagged and those entries
are not used as valid upper bounds without a separately proved correction.
In particular $35\le\ell\le46$ has $E\ge84$, so every $J\le75$ is valid.

For $r=1,\ldots,47$ and $h=0,\ldots,9$, put

$$
R=r+\ell,\quad k=\lfloor Rz/u\rfloor,\quad
t=Rz-ku,\quad\tau=u-t,
$$
$$
q_c=\lfloor(3r+29-2\ell)/5\rfloor,\quad
q_- =\min(q_c,h+k-\ell),\quad
q_+=\min(q_c,h+k+1-\ell).
$$

Define $N(L,q)=0$ for $q<0$ and otherwise the actual stopped-transcript
inventory, with exact positive letters preceding a terminal saturation symbol:

$$
N(L,q)=\sum_{j=\max(1,\lceil(L-q)/2\rceil)}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1}.
$$

The implementation must separately verify this formula by counting possible
total prior surplus $a$ at each stopping position $j$, using the weak
composition count for $j-1$ preceding letters and the exact constraints
$0\le a\le q$, $2(j-1)+a<L$, and $\max(a,L-2j)\le q$.
This check sums combinatorial counts; it does not enumerate words or roots.

Use the adopted rational bound
$b(v)=1-4v/7$ for $v\le1/2$, and $b(v)=13/14-3v/7$ otherwise, and calculate

$$
B_{\ell,J}=\sum_{r,h}2^{-h}
\left[b(\tau/u)N(h+J-r,q_+)
+(1-b(\tau/u))N(h+J-r,q_-)\right].
$$

Where uniform capture holds, the candidate upper is
$W(\mathcal A_\ell)\le1+B_{\ell,J}$. Independently, the coarser
fixed-$72$ code with at most $K=2^{J-72}$ occurrences per code gives the
candidate upper $1+K B_{\ell,72}$ for every $34\le\ell\le44$ and every
licensed band. The root term is charged once.

Reuse $\delta>1036078/2^{60}$ and $\Lambda<1+2^{-40}$ to set

$$
c_0=\frac{23343\cdot1036078}
{5440000\cdot2^{20}(2^{40}+1)}.
$$

The stronger genuine lower is $W(\mathcal A_\ell)>c_0x$. For each valid
upper $U$, report the exact threshold $x<U/c_0$ that any surviving genuine
class must satisfy. Compare against the actual dyadic band before describing
it as empty or partially excluded. All heads remain; only the one actual
selected length is used. A source-capacity contradiction is exclusion of
the declared class, not compensation and not an H8 matching count.

## Fixed execution domain and stopping rule

- Exactly $\ell=34,\ldots,46$, $J=72,73,74,75$, $r=1,\ldots,47$,
  $h=0,\ldots,9$, with surplus bounded only by the displayed finite formulas.
  Lengths45–46 are adopted controls; no additional length or root domain.
- Check uniform capture using the cone and height-specific viable surplus
  strata. Mark any failing $(\ell,J)$ invalid for the direct upper; do not
  silently repair it by treating an unattained stop as observed.
- Reproduce the three published controls at $J=75$:
  $B_{44}=634391158453785979889/61612564299776$,
  $B_{45}=125292584731082421473/15403141074944$,
  $B_{46}=49363946710860102891/7701570537472$.
- Python 3 standard library only: exact integers, `fractions.Fraction` and
  `math.comb`; no floating-point decisions, orbit iteration, root census,
  modular representative search, stochastic sampling or external jobs.
- Command from repository mirror:
  `python docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files/root_source_capacity.py`.
- One complete evaluation with the specified controls and two inventory
  formulas. Stop on a failed identity/control. No automatic expansion,
  tolerance change, rerun with a larger domain or new experiment.
- Record Python version, script identity, output identity, exact rational
  results, whether each comparison fires, and any invalid-capture rows.
  Document/publication checks are separate from research execution.

## Predicted branches and successor

If any target-containing root/selected-length class is empty, state its exact
hypotheses and complement, obtain noncoauthor semantic review of stopped-code
inclusion and the root-dependent lower, then test the residual classes
analytically. If no comparison fires, record the precise nonfiring inequalities
and continue a different joint-admission route. Either result leaves any
uncovered shorter selection and every unprovided actual attachment open.

No empirical frequency, actual occupancy or external novelty will be inferred
from this finite arithmetic. Proofs remain candidate until independent review.

## Outcome — one exact evaluation completed within the preregistered domain

The prerecord was published in commit
`faaca1260707d6e641cf64b05831f2fca14d1303` and read back exactly at blob
`2935b0fa121b40dfdb7ca6e17f8ca7e1f63a32f4` before execution.
Environment: Python3.12.14, standard library, arbitrary-precision integers
and exact `Fraction` arithmetic. The specified command completed once,
exit0, with the same domain and no enlargement or follow-up run.

- All three adopted $J=75$ control fractions at lengths44–46 were exactly
  reproduced.
- The two stopped-inventory formulas agreed at every queried argument;
  the memoized inventory had1015 distinct arguments and47865 cache hits.
- Fixed72 threshold attainment passed for every tested length34–46.
  The direct higher-precision entries at $(\ell,J)=(34,73),(34,74),(34,75)$
  failed uniform attainment and were flagged invalid. They were not used
  as source uppers. No new exclusion on34 was inferred.
- All root bands at each selected length41–44 fired. This is the
  candidate implication $1+B_{\ell,72}<9000000<c_0 2^{71}$ plus the
  proved multiplicity scaling, subject to independent review of the
  entire source transfer in M17.
- Direct valid band comparisons also excluded portions of the numerical
  root classes at35–40. Full exact thresholds and nonfiring bands are
  preserved in the output; no band is silently removed.

Artifacts are [the exact script](root_source_capacity.py),
[full rational output](root_source_capacity.json), and
[readable output](root_source_capacity.txt). The readable decimals are
truncated diagnostics; they were never used as decision thresholds.

| Artifact | SHA-256 |
|---|---|
| `root_source_capacity.py` | `1958f76b8012d48b6fe004a0b3b95fa0df37933640dadd44558e9b38a8c05a35` |
| `root_source_capacity.json` | `74d3d0c5b82daae96afd078495cccf39485da0b1f928af161459243c62804348` |

No positive orbit, actual selected population, root or complete-word census
was constructed or enumerated. No Lean/Lake or other formal check ran.
The next step is semantic review and an exact residual-class statement,
not further numerical testing or automatic enlargement.


## M19 — preregistered two-precision source capacity and fixed-row root corollary

Prepared for **MAPLE5 / NN03** by internal collaborator
**/root/semantic_review**, 2026-10-19 UTC. This is a local draft for appending
to the existing MAPLE5/03 evidence `run.md` after independent static review.
**Status at this entry: prepared, not executed.** The analytic TP and VR
inputs have independent acceptance at the exact pins below. The script and
this prerecord await independent static review and the lead's separate
execution decision. Preparing, reading or hashing these files is not an
invocation of the evaluator.

This is a new, bounded formula discriminator under the current connected
researcher authority. It is not an extension or replay of the completed M17
checker. The existing M17 program, output and run entry remain unchanged.
No M17 program is imported or executed. Its already saved JSON supplies only
the two declared baseline integrity controls and their provenance/constants.

### Fixed target and source boundary

The target is the same original ARR-selected source population
`A_ell` on one genuine cycle in the complete adopted FR04 context. All
licensed roots, all sixteen head classes, original selection, actual
heterogeneous complete words, physical and canonical clocks, heights,
integer attachments and genuine endpoint conventions remain in force.
At the selected length in question, accepted M17 already gives

```math
x\ge2^{71}+3,\qquad y=x/2^{71},\qquad
1<y<Y,
\qquad
Y=\begin{cases}3/2,&\ell=39,\\6/5,&\ell=40.\end{cases}
```

The new upper applies to this actual union. Source mass from different
lengths is never added. The one possible phase-zero source receives one
unit charge; a packet ending at the terminal root does not introduce a
second root source. This is not a capacity bound for the separate H8 outer
matching family, and neither compensation nor different-witness code
uniqueness is used as a source-mass upper.

The directly used adopted sources are FR03 C6–C7/R1–R2, blob
`d8d37cefd34418db592c8c6b9101618cac0e3e46`; FR04, blob
`7a71a7c90c2973d10769afacb71fe3ffbb05c642`; the accepted M17 candidate,
blob `25d4e988a030725495f232bbf2b491c1df958cfc`, with independent receipt
blob `0c08cba4eb5d26fc845caca50e50f998bf1376c7`; and the accepted M11
logarithm lower already imported by M17 from frozen MAPLE5/01, blob
`48cd258914c22f7998596804b52c6d471ec86954`. No logarithm certificate is
rerun. The computation contract is `docs/workflow/computation.md`, blob
`d95a5944314543143af72a29616a759eabf66018`; the checkpoint protocol below
implements its streaming and preservation requirements.

### Immutable program and mandatory input files

All five runtime inputs and the program live in
`docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files/`.
These are durable relative names for the published evidence directory.
The program must verify the byte count, SHA-256 and Git blob of every input
before inventory work. Missing or different bytes are an `invalid_input`
outcome; there is no fallback to an unpinned local draft.

| File | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| `root_pair_capacity.py` | 36,235 | `8382bfe0c902d600b383b531856fdbb78497fed4` | `5bc3a996e288c6ca0f0c635580619398e690cf6474aa2bccd2c29390aef3db31` |
| `m19-reviewed-input.txt` | 22,203 | `c6b59f7585d7b2d728b26fc87c48a1281868181e` | `252ba3493c35dbd4fb87e2546ead2d0e5771f4aec420678c281e8f2e22a4cf22` |
| `m19-analytic-review.txt` | 24,219 | `c584bb4a3474fd138bfee0d71d5a052575617955` | `19ff0ebb28a0c1c4dac9ef2c8f63db0c8e92b132208d83595888744d0db354e6` |
| `m19-variable-root-input.txt` | 4,699 | `2da0a651737a13620e7f77ea60f359c7e0c024ec` | `40cd82fadba13b242393ef3e548a19308acd3795cf31a99b8ec3d10835923ccb` |
| `m19-variable-root-review.txt` | 7,027 | `144b9848ff139fd354e05681933576a865ad6deb` | `f39f2cf44d49c930ced630e329fc94e72a358bf020e95585d39a12e1b5ca718d` |
| `root_source_capacity.json` | 87,280 | `f70ffd8dcf7878d1bdd29f88b849b16de425ada3` | `74d3d0c5b82daae96afd078495cccf39485da0b1f928af161459243c62804348` |

The TP input is the exact coauthored candidate
`maple5_nn03_two_precision_source_candidate.md`; the independent reviewer
is `/root/joint_obstruction`, who accepts TP.1–TP.32 in the stated genuine
domain. The separate MAPLE5-authored VR input is the exact
`maple5_nn03_variable_root_corollary.md`; that same noncoauthor reviewer
accepts VR.1–VR.7. Neither receipt asserts that an unevaluated comparison
fires. The program author is a TP coauthor and does not supply its sole
independent acceptance. The forthcoming program/prerecord review is a
separate static review, with no evaluator invocation.

The lead must verify the published program against this exact script pin
before the single invocation. The program records its own byte count,
SHA-256 and Git blob in the first event and final JSON. A different source
pin cannot be treated as the preregistered program.

### Exact domain and finite inventories

There are precisely two cases, in this order:

| Selected length | Fixed root-slice ceiling `Y` | Fixed sufficient phase gate | `kappa_Y` | Strata |
|---:|---:|---:|---:|---:|
| 39 | `3/2` | `tau/u <= 5/7` | `3/5` | `47 * 10 = 470` |
| 40 | `6/5` | `tau/u <= 6/7` | `6/11` | `47 * 10 = 470` |

For each case use `r=1,...,47` in order and `h=0,...,9` in order. All
940 strata, including empty strata represented by negative surplus caps,
must be retained. There are no root samples, complete-word or residue
enumerations, trajectories, alternative gates, adaptive changes of `Y`,
additional selected lengths, or additional numerical discriminators.

Reuse the exact adopted constants

```math
u=137528045312,\qquad z=80448749305.
```

For every stratum compute

```math
R=r+\ell,\quad k=\lfloor Rz/u\rfloor,\quad
t=Rz-ku,\quad\tau=u-t,\quad v=\tau/u,
```

```math
q_c=\lfloor(3r+29-2\ell)/5\rfloor,\qquad
q_-=\min(q_c,h+k-\ell),\qquad
q_+=\min(q_c,h+k+1-\ell).
```

Let `N(L,q)=0` for `q<0`; otherwise use the accepted stopped-transcript
inventory

```math
N(L,q)=
\sum_{j=\max(1,\lceil(L-q)/2\rceil)}^{\lfloor(L+1)/2\rfloor}
\binom{\min(q,L-2j+1)+j-1}{j-1}.
```

The standalone implementation also verifies this value by the separately
grouped prior-surplus sum: at each `j`, sum the weak-composition counts for
`j-1` preceding positive-tail surplus letters over
`0 <= a <= q`, `2(j-1)+a < L`, and `max(a,L-2j) <= q`. For `j=1`,
only `a=0` contributes. This is an independent grouping of finite
combinatorial counts, not enumeration of words or their integer witnesses.
The two formulas are checked at each new memoized inventory argument
required by these 940 strata. There is no call of the old checker.

Set the two actually attained precisions and their inventories to

```math
H_c=h+71,\quad H_f=h+72,\qquad
F_\pm=N(H_f-r,q_\pm),\quad C_\pm=N(H_c-r,q_\pm).
```

The program must verify `r < H_c < H_f`, and whenever `q_+ >= 0`,
`r+2ell >= H_f`, so even the minimal viable surplus reaches both stops.
It also verifies the cone cap and all budget/precision nesting inequalities
`0 <= C_- <= C_+`, `0 <= F_- <= F_+`, `C_- <= F_-`, `C_+ <= F_+`.
A failed actual-capture check is not repaired by appending an unobserved
letter or endpoint bit.

### TP.25 translation and declared controls

Use exactly the adopted rational phase majorant

```math
b(v)=\begin{cases}1-4v/7,&v\le1/2,\\13/14-3v/7,&v>1/2.\end{cases}
```

For the fixed case, let `kappa_Y=Y/(1+Y)` and compute the normalized
allowances

```math
A=bF_+ +(1-b)F_-,\qquad
P=\kappa_Y F_+ +(1-\kappa_Y)C_+,
```

```math
J=\kappa_YF_+ +(b-\kappa_Y)C_+ +(1-b)C_-.
```

`J` is calculated and used only on the declared sufficient phase gate.
Outside that gate use `min(A,P)`; an exact tie is labelled `tie` and fixes
the `A` branch. The gate is checked without logarithms through

```math
2^5\,3^7=69984<78125=5^7\quad(\ell=39),
\qquad
2^6\,6^7=17915904<19487171=11^7\quad(\ell=40).
```

The signs needed for `J` and the inequalities `0 <= J <= A,P` are checked
where it is used. Off the gate, `J` is recorded as two JSON nulls and is
not evaluated as a purported upper. The source-height factor is applied
exactly once, giving

```math
\mathcal U_\ell(Y)=
1+\sum_{r=1}^{47}\sum_{h=0}^{9}2^{-h}
\begin{cases}J,&\text{fixed gate holds},\\\min(A,P),&\text{otherwise}.
\end{cases}
```

For each selected length compare the new baseline sum
`sum(2^-h A)` only with the exact already saved M17 precision-72 fraction:

```math
B_{39,72}=\frac{2119222744900746685}{157174908928},\qquad
B_{40,72}=\frac{668989280491891193923}{61612564299776}.
```

The input JSON's original-domain flags, lack of capture failures, direct
and fixed-72 agreement, source blob, old script SHA-256, and rational
constant fields must also agree. These are integrity controls, not a
request to reproduce the old 44–46 control panel or any other old case.
Each total saving from `1+B_ell,72` must recover at least the already
proved sparse decrement `7/1280` at 39 or `35/5632` at 40.

Reuse, without a fresh logarithm calculation,

```math
c_0=\frac{23343\cdot1036078}
{5440000\,2^{20}(2^{40}+1)},\qquad
\alpha_0=c_0\,2^{71}
=\frac{106367497058991174844416}{11682311045130625}.
```

The genuine strict lower remains `W(A_ell)>c0*x=alpha0*y`.
Report the exact rational comparison `U_ell(Y) <= alpha0`. A firing
comparison excludes that entire remaining original selected-length class;
otherwise report the exact necessary strict ceiling `x < U_ell(Y)/c0`,
intersected with the existing root slice. A positive slack in a relaxed
upper does not certify a surviving root or an occupied source family.

### Explicit preregistered amendment — fixed-row affine corollary

Within this same single invocation, after the fixed 940-row table and its
baseline controls are complete, read that table once to recover the
coefficients of the already selected branches. Do not call `N` again,
change a branch, change a gate, choose a new `Y`, solve for a numerical
root, or repeat the inventory phase. Preserve the exact-tie choice of `A`.

| Saved branch | Normalized coefficient `a_(r,h)` | Normalized coefficient `d_(r,h)` |
|---|---|---|
| `baseline` or `tie` (`A`) | `b F_+ + (1-b) F_-` | `0` |
| `pair` (`P`) | `C_+` | `F_+ - C_+` |
| `joint` (`J`) | `b C_+ + (1-b) C_-` | `F_+ - C_+` |

Apply `2^-h` once to each coefficient, put the one root charge in `a`,
and calculate exactly

```math
a_\ell=1+\sum_{r,h}2^{-h}a_{r,h},\qquad
d_\ell=\sum_{r,h}2^{-h}d_{r,h}.
```

Check nonnegativity, all saved-stratum identities at the original
`kappa_Y`, and the whole identity
`U_ell(Y)=a_ell+d_ell*kappa_Y`. Also check that the inventory cache's
hit/miss statistics are unchanged during this coefficient pass.
Its only new comparisons and coefficients are

```math
2a_\ell+d_\ell\le2\alpha_0,
\qquad
f_\ell(y)=\alpha_0y^2+
(\alpha_0-a_\ell-d_\ell)y-a_\ell.
```

Report `a`, `d`, both sides of the rational comparison, its truth value,
and the exact ordered quadratic coefficients. By the independently
accepted VR proof, a firing comparison excludes the full original slice.
If neither this nor the constant comparison fires, preserve both necessary
conditions `x < U_ell(Y)/c0` and `f_ell(x/2^71)<0`, with the original
root floor, slice and all genuine licenses. VR.6 is a sufficient exclusion
test; its failure is not an attained-survivor assertion, even after the
integer root floor is restored. No positive quadratic zero is evaluated
and no adaptive root iteration is authorized.

### One invocation, hard limits and exact command

The program uses **Python 3.12 and its standard library only**, with exact
integers, `fractions.Fraction` and `math.comb` for every research value and
decision. Floating-point elapsed-time/CPU diagnostics are labelled as
runtime data and never enter an inventory, threshold or comparison.
No network, subprocess, external model, trajectory, census, numerical
root finder, Lean/Lake process, compiler or test runner is invoked by it.

Working directory for the declared command is the repository mirror
`/workspace/scratch/66f91e6aec6a/source`. After publication/readback and
independent static review, the lead may decide to invoke **exactly once**:

```bash
timeout --signal=KILL 15s python -I -B docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files/root_pair_capacity.py
```

The standard `timeout` wrapper supplies a hard 15-second wall limit,
including interpreter startup and final evidence output. It does not
launch another research evaluation. The script enforces Python 3.12,
refuses CLI parameters, sets address-space usage to at most
**256,000,000 bytes**, and sets a 14-second soft/15-second hard CPU limit.
An internal wall alarm at 14 seconds reserves the remaining wall budget
for a failure report. During finalization its internal alarm becomes a
hard deadline at 15 seconds from entry; it is not disabled for evidence
serialization. The outer hard timeout remains in force throughout.

The command was not run during preparation. Locating `python` and
`timeout` as executable paths was a document/environment preparation check;
the evaluator was not run, imported, compiled, parsed by a Python parser,
or tested. If the declared runtime, wrapper or required resource-limiting
facilities are unavailable, record `invalid_input` and stop. There is no
unguarded fallback command or installation step.

### Streamed evidence, exact output names and no-overwrite guard

The only new execution artifacts, all in the owned evidence directory, are:

| Artifact | Purpose |
|---|---|
| `root_pair_capacity.events.jsonl` | Exclusive invocation marker; flushed/fsynced progress and interpretable partial evidence. |
| `root_pair_capacity.json` | Final metadata, exact case results/coefficients and 940 compact stratum arrays. |
| `root_pair_capacity.txt` | Readable exact results, branch counts, coefficient comparisons and scope. |

Before any inventory call the script refuses an existing file at any of
these three names and reserves all three with exclusive creation. An empty,
partial or interrupted file counts as an existing reservation. No output
is removed, overwritten, silently resumed or reused as permission for a
second invocation.

The first event is written, flushed and synchronized before inventory
work; it records the fixed domain, schema, program identity, proof pins and
requested resource limits. Each frozen input verification is recorded.
After every run value `r`, the ten completed height strata, their starting
global index, total completed count and exact partial sums are appended as
one flushed/synchronized checkpoint before the next run is processed.
A successful inventory phase therefore preserves **94 ten-stratum chunks**.
Case-complete and coefficient-pass events are also persisted. Standard
output is flushed at startup, input verification, each case start, runs
10/20/30/40/47, the coefficient milestones and the final readable report.
The available execution session may be polled for this stream; no detached
service, screen installation or second job is needed.

Each final JSON stratum is one 26-field compact array in fixed order:

```text
ell, r, h, k, tau, q_cone, q_minus, q_plus,
F_minus, F_plus, C_minus, C_plus, b_n, b_d,
gate, branch, A_weight_n, A_weight_d, P_weight_n, P_weight_d,
J_weight_n, J_weight_d, used_weight_n, used_weight_d,
saving_weight_n, saving_weight_d
```

The last five numerator/denominator pairs already include `2^-h`.
The JSON also records the input manifest, script identity, Python version,
exact constants, branch counts, both final comparisons, residual necessary
conditions, inventory cache information and resource diagnostics. The
coefficient pass leaves these original 940 arrays unchanged. Its exact
coefficients are separate per-case fields.

The final event is written only after the final JSON and text have been
flushed and synchronized; it records their byte counts, SHA-256 values and
Git blobs. A completed certificate requires **exit 0**, JSON status
`completed_exact_formula_evaluation`, all 940 rows and controls, and the
matching final `complete` event. A case checkpoint by itself carries no
final mathematical disposition. Parent publication may hash the entire
event file afterward as a document operation; there is no circular
self-hash requirement inside that file.

### Predeclared stopping outcomes and successor

| Outcome | Recorded disposition and action |
|---|---|
| `invalid_input` | Missing/wrong pinned bytes, malformed or mismatched frozen controls, existing outputs, wrong interpreter/arguments, or unavailable limits/wrapper. Stop; no mathematical conclusion and no automatic repair or retry. |
| `invalid_formula` | The two inventory formulas, signs/nesting, baseline sums, sparse controls, row/schema counts, affine identities or unchanged-cache check fail. Preserve the discrepancy and all completed evidence; no source upper is certified. |
| `invalid_capture` | An asserted actual stopping threshold is not uniformly attained or lies outside the required positive tail. Do not add an artificial continuation or change the domain. |
| `resource_limit` | Memory, CPU or wall budget reached. Preserve the last complete event chunks and any final/partial files. An interrupted run has no final mathematical disposition. |
| `invalid_execution` | I/O, serialization or other unexpected execution failure. Preserve all evidence and reservations; do not repair and rerun. |
| Completed, at least one comparison fires | Report exactly which original selected-length class and root slice are excluded, with the pinned proofs and arithmetic evidence. Do not infer exclusion of an uncovered length or an H8 outer family. |
| Completed, both comparisons fail for a case | Report its exact constant root ceiling, necessary quadratic, branch/savings table and unchanged original licenses. This is a residual necessary-condition statement, not an occupied or realizable survivor. |

A controlled failure attempts to persist its class/context and any
uncheckpointed completed rows, then emits failure-labelled final artifacts.
A hard kill may leave only the last flushed chunks and reserved or partial
final files. All are retained. Missing final output is not permission to
run again; no branch authorizes an automatic parameter change, coefficient
reoptimization, expanded inventory, larger budget or second invocation.
Further mathematical work is analytic review of the recorded result and
its precise residual, under the lead's existing task and resource rules.

### Preparation record

Only the new program and this local draft were written during this
preparation. The following old artifacts were checked by raw-byte hashing
and remain at their completed M17 pins:

| Existing artifact | Git blob | SHA-256 |
|---|---|---|
| `root_source_capacity.py` | `820e0f0bc9e6fd69634ae443e12c19610ce93d57` | `1958f76b8012d48b6fe004a0b3b95fa0df37933640dadd44558e9b38a8c05a35` |
| `root_source_capacity.json` | `f70ffd8dcf7878d1bdd29f88b849b16de425ada3` | `74d3d0c5b82daae96afd078495cccf39485da0b1f928af161459243c62804348` |
| `root_source_capacity.txt` | `91d7474babc27a7979424337997f5432ed19e858` | `ef7198e1024e3bcd93792e0414948fc1996dcc3a890e894fc1c1bd4222718eb3` |
| `run.md` before the future append | `f93b5bab57500223cd9cf35d468d32258b73beb5` | `c419e2bdafb4180291fbc4840c2e9f3656807558044d88ac6dba2888fd31f611` |

At preparation, none of `root_pair_capacity.events.jsonl`,
`root_pair_capacity.json` or `root_pair_capacity.txt` exists. There has
been no evaluator execution, import or compilation; no trajectory,
source/word/residue census, root sampling, formal check or GitHub write
was performed by the program preparer.
The lead will append/publish this prerecord and record publication/readback
plus the separate execution decision before any invocation.


### Lead pre-execution checkpoint and selected one-invocation branch

MAPLE5 read the complete exact program and prerecord. The noncoauthor
`/root/joint_obstruction` completed its static audit with no required
correction at program blob `8382bfe0c902d600b383b531856fdbb78497fed4`
and prerecord blob `f5c4a13e79e7605a7c53222dfe7a2f6b6211d3d3`.
Its full static receipt will accompany the saved-evidence review in NN04.
The TP and VR proof acceptances are already published at the pinned input
paths. All five runtime inputs and the program were published and verified
before execution. The Python interpreter is 3.12.14; GNU timeout 9.4 and
the required platform resource-limit facilities are available.

The current source/head checkpoint is
`be7f3d0844354b08c5eeffbf2834984fbf625e51`. The board, immutable claim and
relevant intervening paths were inspected; changes outside these owned
artifacts were CR15 review/ledger additions. The directly used adopted
FR03/FR04 statements and M17 evidence are unchanged. Only MAPLE5's owned
program, inputs and this append are part of this execution preparation.
The exact 7,574-byte M17 run prefix remains intact at its old blob
`f93b5bab57500223cd9cf35d468d32258b73beb5`.

Under the already active connected-researcher authority, MAPLE5 selects the
single exact invocation declared above after this appended prerecord is
published and read back exactly. The decision includes the explicit frozen
940-row affine coefficient pass. It includes no other invocation, new case,
root sample, changed branch, expansion of M17, or formal check.
**State at this pre-execution entry: not run.** The actual outcome, process
exit, counters and preserved artifact identities will be appended afterward.


### M19 one-invocation outcome — completed, saved-evidence review pending

Date: 2026-10-19 UTC / 2026-10-18 America/Los_Angeles.

The full pre-execution manifest was published at commit
`dad464d8b07451d00daea5f97129f6b91abf8421`, Git blob
`bf2c2a06dfa53d56c0ee13c5ca94ff9d82294330`, 29,178 bytes, SHA-256
`0101e9119164e93aa357407bf1b62bb69069e3d9664c103a1bd9a4f873a2113f`.
Remote content was read back and matched the exact local bytes before the
invocation. The raw reviewed prerecord inside it retains blob
`f5c4a13e79e7605a7c53222dfe7a2f6b6211d3d3`; its independent static receipt
is 17,831 bytes, blob `c76085f54b47d4580c9a4916a7950a4d9734d092`,
SHA-256 `ce3e0daf858ccdae54272dd695c5c4bf53cebc4b27ae9252b32e29b472fa2fce`.
The lead read that complete receipt before running.

A fresh pre-execution comparison from the preceding source cutoff to
`91878b7349c78a4743e16d750af5a2103869f017` found only the already verified
owned evaluator and M20 successor input additions. A fresh board read
retained blob `950f677ad542382e2dc08d6f7a0b933a0866c450` and the original
MAPLE5 claim token/first link. No adopted mathematical input changed.

Exactly one invocation was issued from the local `source/` mirror:

```bash
timeout --signal=KILL 15s python -I -B docs/research/integer-admissibility/coordination/rounds/fr05/2026-10-18-fr05-MAPLE5-03-files/root_pair_capacity.py
```

The process exited **0**. The execution tool recorded chunk `118bec` and
wall time `0.147734762` seconds. The program separately recorded elapsed
wall time `0.152187` seconds before its report and `0.163598` at the final
completion event, user CPU `0.120560` seconds, system CPU `0.024696` seconds,
and peak Linux RSS 13,184 KiB. These are separate runtime diagnostics, not
research quantities or claims that the timing measurements share an origin.
Python was 3.12.14; all preregistered limits stayed unchanged.

The exclusive evidence contains **940 completed strata**, exactly **94
flushed ten-stratum chunks**, and **109 sequential events**. The inventory
cache records 685 distinct arguments and 3,075 hits; all independently grouped
inventory controls passed. Both exact saved M17 baseline controls, all capture,
cone, phase/nesting and sparse-saving guards passed. The frozen-row affine pass
reports unchanged inventory calls, unchanged branch choices, and every row/whole
identity. Completion event 109 follows final JSON/TXT output and names the same
hashes and byte counts shown below. The final status is
`completed_exact_formula_evaluation`; the failure field is null.

| Selected length | Whole constant upper $U_\ell$ | Necessary constant ceiling $R_\ell=U_\ell/\alpha_0$ on $y=x/2^{71}$ | Frozen coefficient $a_\ell$ | Frozen coefficient $d_\ell$ | Constant / affine exclusions fire |
|---|---|---|---|---|---|
| 39 | `481016952935378557157/38507852687360` | `1123877932434410185801713744618726625/819196781494166041736613659097956352` | `82216335280236551941/7701570537472` | `1549764489/512` | false / false |
| 40 | `6680645792823918546027/677738207297536` | `26015127378037434909039729109429925625/24029772257162203890940667333540052992` | `512713741885038198753/61612564299776` | `1441499413/512` | false / false |

Both declared sufficient exclusion comparisons are **false**. The saved
exact necessary conditions are $y<R_\ell$ and

```math
\alpha_0y^2+(\alpha_0-a_\ell-d_\ell)y-a_\ell<0,
\qquad y=x/2^{71}.
```

The physical lower bound $x\ge2^{71}+3$, the earlier strict root ceilings,
all original root/head/source/packet/clock licenses, and the same selected
population remain in force. The two lengths are alternative selections;
their bounds are not added. A nonfiring upper does not establish an attained
surviving source, numerical root or cycle. No quadratic root was solved and
no branch was reselected after the run. The analytic TP and VR acceptances
are distinct from the saved-evidence review, which is pending at this entry.

| Preserved artifact | Bytes | Git blob | SHA-256 | Verified publication commit |
|---|---:|---|---|---|
| [Event checkpoints](root_pair_capacity.events.jsonl) | 187,816 | `275c933312e5b90e500c99e399231fbccee97108` | `6858f392485bab7842be53b17b893193d88bd66b091bd6d1fab901881999a16f` | `790430c052c80216cb131e7ca71e107ef49329ca` |
| [Exact JSON certificate](root_pair_capacity.json) | 164,759 | `68389e354fcb008dbc6f2c85a78a8f3a9f40668d` | `2427407cfdfde95693e1c923e1af3e2ce7046cd4bae5e82cffcec8b74fa314df` | `686a72c91f33d5f3608e9f665b4556ba67c1a93b` |
| [Readable report](root_pair_capacity.txt) | 3,484 | `dbca8b93d2ce2cf3ec56b4c08f65e04929d8d12b` | `f9feedf5237af0b159522b594a8883ad96813fa3da3e7bdf48a5be27c49b9c7e` | `51f0588c474568da1672d44f2f16411185091d32` |

All three remote files were read back exactly. The unchanged program remains
at blob `8382bfe0c902d600b383b531856fdbb78497fed4`; no source repair or
repeated invocation occurred. The complete published 29,178-byte prerecord
is retained verbatim as this outcome's prefix, including the earlier M17
run evidence. Old M17 code and outputs were not rerun or overwritten.

**Execution disposition:** the one permitted M19 invocation is exhausted.
The saved evidence is preserved for independent review. Continued analytic
work is separate; this result authorizes no retry, adaptive root/phase
calculation, new inventory panel, resource increase or formal check.
