# Independent review of the registered cyclic-profile certificates

Date: 2026-11-13, America/Los_Angeles.
Reviewer: `/root/certificate_review`, independent noncoauthor helper to JASPER3.
Scope: the published 49-variable, two-cap projection; its actual implementation,
saved rational duals, cyclic profile witnesses, and standard-library checker.

**Verdict: ACCEPT the two certified integer projection optima.** The registered
model has minimum high-state count **1265** at $M=915263$ and **1273** at
$M=895675$. Exact rational dual lower bounds and verified common cyclic
profiles establish these statements independently of the solver's numerical
optimality messages. These are optima of the specified relaxation, not native
integer-orbit realizations or cycle-existence claims.

## 1. Actual evidence and review boundary

The following saved bytes were inspected:

| Artifact | SHA-256 |
|:---|:---|
| [Probe](profile_capacity_probe.py) | `389b6b719aa95e1ddc4355fd79d6914b6d7f74b7e705cb14742a25c18d2c1483` |
| [Standard-library checker](profile_certificate_check.py) | `2403de881f59248508fc3f90ec9cb1749fd0647d03945d2e2d0db1c2cf9407c5` |
| [Saved results](profile_capacity_results.json) | `a04ddd9a93caf55c1c938391f7f8610d5c5c504ba5bab5605abcbfc445cada62` |
| [Progress record](profile_capacity_progress.jsonl) | `f0ae8904258d5ebea5990a3d6920c20fc1d6754d2d387cf3478c105ca0c75725` |
| [Saved exact-check output](profile_capacity_check.json) | `e944815eaebbb982da25d4c361b1257a8a99f78a8b99a36fd295eb03922cfd65` |
| [Run record, with outcome](run.md) | `d481403df7171d6160e1b5afcfdcc50b5f0c1744fb4097a625bb17ecfc32e74c` |

The result JSON records the pre-execution `run.md` SHA-256 as
`de4514e08ccc763dd6712d7abf0d31826382bf0d1482b3305da8903343c77f84`;
that was also the local run record inspected before its outcome appendix.
The owner records preregistration publication at commit
`592e04d3fbab10f7b4311727e8a6cb8b2727db26`. Current code hashes agree with
the execution hashes saved in the results.

The mathematical inputs are the adopted SRBC bounds, the separately accepted
terminal and connector capacities, and the independently reviewed JASPER3/01
episode cap for $4255\le m\le915263$. The connector assembly and the
$895675$ calibration were accepted at work-file SHA-256
`fd2f43ef72afc2a41144d3059f77f9f55bef77b2d7bf70df11a6f58b0095ac17`
in [joint_capacity_review.md](joint_capacity_review.md).

This reviewer inspected both source files before execution and then the saved
results, progress, and exact-check output. I checked the sparse dual and
witness arithmetic by hand, but did **not** rerun the solver or checker.
Document parsing and hashing were used only to inspect existing evidence.
The saved checker JSON preserves the owner's already-returned successful
standard-library check, identified in the run record as output chunk `32e57e`;
it was not produced by an additional run for this review.

This receipt is restricted to the preregistered caps and lengths. It does not
review the later all-length identity, the $893735$ successor, or their
analytical assembly. Those have a separate review scope.

## 2. Fidelity of the actual-cycle relaxation

**ACCEPT the model inclusion.** For each actual low episode, let $a$ mark
whether its preceding high block is nonsingleton, let $b$ mark whether its
following high block is nonsingleton, and retain its length $\ell$.
Under the imported cap, $1\le\ell\le12$, giving the 48 specified types.

Let $N_{a,b,\ell}$ count these episodes, $q=\sum N$, and
$B=\sum bN$. On one cyclic ordering, incoming and outgoing flags have the
same total, so $\sum(b-a)N=0$. If $R$ counts high states beyond two in
nonsingleton blocks, then

```math
h=q+B+R,\qquad
\sum(\ell+1+b)N+R=6597.
```

These are precisely the objective and two equality rows in the code. The
minimum lies in a low episode, so the required $q\ge1$ also holds.

The implemented observables agree with their actual cyclic meanings:

- $L_j$ counts all-low windows using $(\ell-j)_+$.
- $W_j$ subtracts the outgoing nonsingleton flag only when the episode has
  a terminal $j$-window, namely when $\ell>j$.
- $E_r$ selects an episode using its incoming singleton flag, $1-a$.

The code does not substitute an outgoing flag for an incoming flag.
All capacities use the same histogram, $R$, and upper bound $M$.
Their right-hand sides are increasing in the actual minimum, so substituting
$m\le M$ is valid. For an integer count $X<t$, the implementation correctly
uses $X\le\lceil t\rceil-1$; taking the minimum of the three rounded
$L_j$ bounds retains all three valid inequalities.

There are 35 inequality rows: eleven $L_j$, eleven $W_j$, twelve $E_r$,
and $q\ge1$. Longer observables vanish under $\ell\le12$. Thus the fixed
index ranges do not discard an additional nonzero long-episode constraint.
Every actual cycle in the declared adopted-plus-/01 scope maps into this
relaxation for either licensed cap.

The continuous relaxation additionally allows disconnected histograms and
can permit $R>0$ without a nonsingleton carrier. These extra possibilities
enlarge its feasible set; they do not invalidate a lower bound on actual
profiles. They are not accepted as cyclic witnesses.

## 3. The three integer cases and common cyclic ordering

**ACCEPT the case split and construction.** An actual cyclic sequence of
high-block types is either all singleton, all nonsingleton, or mixed. The
first two cases use only type edges $0\to0$ or $1\to1$. The singleton
case correctly fixes $R=0$.

In a mixed cycle there is at least one $0\to1$ and at least one $1\to0$
transition. The balance equation makes their counts equal. Requiring
$N_{01}\ge1$ therefore ensures both directions are present. For the two-state
multigraph, this and balance give a connected Eulerian support, including any
self-loops. The case split excludes a disconnected mixture of only $00$ and
$11$ loops, which would not be one common cyclic profile.

The probe constructs an Euler circuit with each edge representing one low
episode. Adjacent edge endpoints enforce that an episode's incoming flag is
the previous episode's outgoing flag. Assigning outgoing high length $1+b$
and putting all $R$ extra states on one $b=1$ edge preserves those flags and
the total state count. The code rejects positive $R$ with no such edge.

The checker independently reconstructs the low and high length arrays from
the saved edge order. It checks edge frequencies against all 48 counts,
cyclic incoming/outgoing consistency, high-excess placement, total $u$, and
the reported $h$ and $q$. It recomputes all observables from that actual cyclic
order and verifies all 35 inequalities and the two-boundary identity for the
registered available indices. A histogram alone is not its acceptance test.

The checker does not itself require the exact three case-name keys or check
every redundant domain-label field. These are nonblocking metadata-hardening
opportunities: the actual results were inspected and contain precisely the
three registered cases at each of the two registered caps, with the declared
types and length range. The mathematical reconstruction uses fixed local
types rather than trusting those metadata labels.

## 4. Exact dual logic, independently checked

Write the primal model as $\min c^Tx$ with $Ax\le d$, $Ex=f$, and
$x\ge0$. A multiplier $\lambda\le0$ and unrestricted $\nu$ give a
valid lower bound when

```math
c-A^T\lambda-E^T\nu\ge0.
```

Indeed $c^Tx\ge\lambda^TAx+\nu^TEx\ge\lambda^Td+\nu^Tf$.
Both source implementations use this sign convention correctly and verify
all coefficient inequalities with `Fraction` arithmetic.

For both saved certificates the only nonzero capacity multipliers are
$-1/4$ on $L_6,E_4,E_5,E_6$. The total-state multiplier is $1/4$ and
the flow multiplier is $3/4$. Direct substitution in the registered 49
columns gives these coefficient slacks, independent of $b$:

| Columns | Exact slack |
|:---|:---|
| $a=0$, $\ell=1,2$ | $1/2,\ 1/4$ |
| $a=0$, $3\le\ell\le12$ | $0$ |
| $a=1$, $\ell=1,2,3,4,5$ | $5/4,\ 1,\ 3/4,\ 1/2,\ 1/4$ |
| $a=1$, $6\le\ell\le12$ | $0$ |
| $R$ | $3/4$ |

All match the saved slack vectors and are nonnegative. This is an exact
finite-column certificate, not an acceptance of a floating-point marginal.
The resulting lower bound is

```math
h\ge\frac{6597-\overline L_6-\overline E_4-
\overline E_5-\overline E_6}{4}.
```

The actual integer capacity values and exact evaluations are:

| $M$ | $\overline L_6$ | $\overline E_4$ | $\overline E_5$ | $\overline E_6$ | Exact lower bound | Integer lower bound |
|---:|---:|---:|---:|---:|:---:|---:|
| 915263 | 293 | 847 | 291 | 107 | $5059/4$ | 1265 |
| 895675 | 287 | 829 | 285 | 105 | $5091/4$ | 1273 |

For example, the two $E_6$ right-hand sides are
$107+26273/78732$ and $105+27033/78732$, respectively; the strict
integer rounds are therefore 107 and 105. The integer lower bounds use
ceilings of the exact dual values, as required.

Both saved recoveries are direct rationalizations followed by exact
verification; neither used the permitted repair. The numerical LP objective
is not used as a proof. An exact continuous primal-optimum certificate is
unnecessary for the integer-optimum argument below and is not certified here.

## 5. Actual cyclic witnesses and attained integer optima

The six retained witnesses have the following exact counts:

| $M$ | Case | $q$ | $B$ | $R$ | $h$ |
|---:|:---|---:|---:|---:|---:|
| 915263 | Singleton | 1307 | 0 | 0 | 1307 |
| 915263 | Nonsingleton | 821 | 821 | 1 | 1643 |
| 915263 | Mixed | 1056 | 209 | 0 | 1265 |
| 895675 | Singleton | 1314 | 0 | 0 | 1314 |
| 895675 | Nonsingleton | 824 | 824 | 0 | 1648 |
| 895675 | Mixed | 1051 | 222 | 0 | 1273 |

The exact-check receipt reports all 35 rows passed for every witness. The
histograms, totals, observables, and connected supports were also inspected
directly in this review. The two mixed witnesses have only these nonzero
episode types:

| $(a,b,\ell)$ | Count at $915263$ | Count at $895675$ |
|:---:|---:|---:|
| $(0,0,4)$ | 556 | 544 |
| $(0,0,5)$ | 84 | 65 |
| $(0,0,6)$ | 107 | 105 |
| $(0,1,5)$ | 100 | 115 |
| $(1,0,5)$ | 1 | 1 |
| $(1,0,6)$ | 24 | 41 |
| $(1,0,7)$ | 75 | 73 |
| $(1,1,8)$ | 109 | 107 |

The cross-edge counts are respectively $100=1+24+75$ and
$115=1+41+73$, proving balanced connected support. Their low-state totals
are 5332 and 5324; adding $h=1265$ or $1273$ gives 6597 exactly.
Both have $R=0$. Their decisive observables attain

```math
(L_6,E_4,E_5,E_6)=(293,847,291,107)
```

and

```math
(L_6,E_4,E_5,E_6)=(287,829,285,105),
```

respectively. The remaining saved observables also satisfy their capacities.
The Euler construction supplies one common cyclic order for each histogram,
rather than separate favorable incoming and outgoing arrangements.

Each mixed witness attains the ceiling of the exact dual lower bound.
Consequently it proves the optimum over the registered integer cyclic-profile
class, even though the dual was obtained from a larger continuous relaxation.
The four singleton/nonsingleton witnesses prove feasibility of their recorded
profiles. Their individual case optima are not accepted merely because the
MILP solver printed an optimality message.

## 6. Execution evidence and thread-setting limitation

The progress record contains the two registered LP phases and six registered
MILP phases, with the two specified caps and no expanded parameter family.
The probe records elapsed time $0.6760075229976792$ seconds; the owner's run
appendix records the platform observation as approximately $0.68$ seconds.
The phases completed within the registered wall budget. The saved exact-check
output has status `exact_checks_passed`, with the two certified integer
projection optima and all six witnesses.

The environment record gives Python 3.12.14, NumPy 2.3.5, and SciPy 1.17.0.
It records `OMP_NUM_THREADS=1` and `OPENBLAS_NUM_THREADS=1`, consistent with
the launcher command preserved in the outcome. The inspected solver calls
do not set a HiGHS-specific thread-count option, and no measured worker count
is preserved. Thus this review **does not certify that HiGHS used exactly one
worker thread**. The two environment settings are the recorded controls;
they are not substituted for an observed solver-thread guarantee. This is an
operational evidence limitation, not a defect in the exact mathematical
certificates.

## 7. What this acceptance does and does not establish

The standard-library certificate proof is the rational dual plus exact
cyclic-witness validation. Solver success messages merely record how those
objects were found. No solver-infeasibility certificate is used or claimed.

The projection is nonempty and has the two stated exact integer optima.
Its surviving profiles are common cyclic arrangements of low/high lengths
and boundary flags. They do not provide ordinary integer state values,
native residue admission at all joins, the shortcut timing $n=10456$,
canonical rank compatibility, or integer closure. Survival of these licensed
capacity inequalities therefore does not imply native survival.

The finite-model inclusion here retains the imported $\ell\le12$ scope.
Removing that dependency or proving a later scalar successor requires the
separate analytical argument and its own review. No such later theorem is
implicitly accepted by this computational receipt.
