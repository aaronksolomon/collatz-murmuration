# Prime-Local Coordination Empirical Results

Date: 2026-07-18  
Status: reviewed exact finite arithmetic evidence; no uniform theorem claimed

## PLC-E1 — Two-Knight prime-local and single-resultant refinement

**Class: exact exhaustive finite arithmetic census.**

**Domain.** The run uses exactly the constrained-$\rho$ E1 population:

```math
n\le60,
\qquad
D=2^n-3^u>0,
\qquad
z\le u<2z,
\qquad
\gcd(n,u)=1,
\qquad
z\ge4,
```

and every CRF-R51 cap having exactly two maximal Knight intervals.  This is `141`
rows and `738,963` legal cap polynomials.

**Method.** For every cap $Q_J$, exact integer arithmetic computes

```math
R_2=\operatorname{Res}(Q_J,X^u-2),
\qquad
R_3=\operatorname{Res}(Q_J,X^n-3),
```

factors $D$, and writes one record for every $p^e\parallel D$.  The record
contains the capped exact Knight and resultant depths

```math
d_p=\min\{e,v_p(Q_J(\gamma))\},
\quad
a_p=\min\{e,v_p(R_2)\},
\quad
b_p=\min\{e,v_p(R_3)\},
\quad
c_p=\min\{a_p,b_p\}.
```

Independent whole-integer divisibility assertions check the cap summaries
against $D\mid R_2$, $D\mid R_3$, $D\mid\gcd(R_2,R_3)$, and
$D\mid Q_J(\gamma)$.  Focused tests reproduce the row predicate, depth
categories, and the known $(32,19)$ switch at $p=11$.

**Result.** Each single resultant is already deficient in every tested cap:

```math
\boxed{
D\nmid R_2(Q_J)
\quad\text{and}\quad
D\nmid R_3(Q_J)
\qquad
\text{for all }738{,}963\text{ caps}.}
```

The `2,064,674` prime-power records divide into:

| Category | Count |
|---|---:|
| clean killer | `2,023,198` |
| exact hit | `41,403` |
| partial-switch killer | `0` |
| switch filled | `73` |

Every cap has between `1` and `6` deficient prime powers for $R_2$, for
$R_3$, and for their shared minimum.  All `73` modulus-relevant overcount
records are switch filled at their individual prime power; other prime powers
still exclude the same caps.

The two norm projections are not ordered on this domain.  Direct recount from
the canonical prime-power CSV gives

```math
\begin{array}{c|r|r}
\text{relation}&\text{records}&\text{caps represented}\\ \hline
a_p<b_p&18{,}093&17{,}581\\
a_p>b_p&18{,}035&17{,}902\\
a_p=b_p&2{,}028{,}546&738{,}963
\end{array}
```

In particular, neither universal inequality $a_p\le b_p$ nor
$b_p\le a_p$ holds.  The first $a_p>b_p$ witness is

```math
(n,u)=(13,8),qquad
J=[2,2]\sqcup[4,4],qquad
p=7,qquad
(a_p,b_p)=(1,0).
```

The first $a_p<b_p$ witness is

```math
(n,u)=(18,11),\qquad
J=[1,1]\sqcup[3,5],\qquad
p=11,qquad
(a_p,b_p)=(0,1).
```

At the full prime-power threshold, `17,135` records from `16,768` caps have
$p^e\mid R_3$ but $p^e\nmid R_2$, while `17,426` records from `17,316` caps
have the reverse pattern.  Put

```math
G_2=\gcd(D,R_2),
\qquad
G_3=\gcd(D,R_3).
```

Across the `738,963` caps, $G_2=G_3$ on `703,528`, proper divisibility
$G_2\mid G_3$ occurs on `17,533`, proper divisibility $G_3\mid G_2$ occurs on
`17,854`, and the pair is incomparable on `48`.  Thus local dual-resultant
equivalence and both proposed nesting directions are empirically false.  The
absence of partial-switch killers concerns the shared minimum $c_p$ and does
not imply any ordering between $a_p$ and $b_p$.

The largest prime divisor of $D$ is a shared-resultant killer for
`738,962/738,963` caps.  The unique exception is

```math
(n,u)=(37,21),
\qquad
J=[5,8]\sqcup[10,11],
```

where the largest prime $719$ is an exact Knight hit but $457$ is a clean
killer.  Individually, the largest prime kills $R_2$ in `738,961` caps and
$R_3$ in `738,959` caps.  These selector counts are finite clues, not a
canonical-prime theorem.

The paired killer sets

```math
K_2(J)=\{p^e\parallel D:a_p<e\},
\qquad
K_3(J)=\{p^e\parallel D:b_p<e\}
```

have nonempty intersection on every cap:

```math
\boxed{
\forall J\ \exists p^e\parallel D:
\qquad
a_p<e
\quad\text{and}\quad
b_p<e.}
```

The distribution of $|K_2\cap K_3|$ is

| Common killers | Caps |
|---:|---:|
| `1` | `96,801` |
| `2` | `191,255` |
| `3` | `311,687` |
| `4` | `126,385` |
| `5` | `8,285` |
| `6` | `4,550` |

All `48` incomparable pairs still have a common killer.  They occur in rows
$(25,14)$, $(33,20)$, $(50,27)$, $(55,34)$, and $(57,32)$ with respective
cap counts `7`, `1`, `1`, `37`, and `2`.  This common-prime statement is a
finite property of the census, not a uniform theorem.

**Artifacts and reproduction.** All files are updated during the detached
run.

- cap table:
  [`two_knight_prime_local_n60_20260718_caps.csv`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_caps.csv)
- prime-power table:
  [`two_knight_prime_local_n60_20260718_primes.csv`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_primes.csv)
- switch witnesses:
  [`two_knight_prime_local_n60_20260718_switches.jsonl`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_switches.jsonl)
- progress and summary:
  [`two_knight_prime_local_n60_20260718_progress.json`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718_progress.json)
  and
  [`prime_local_coordination_summary.md`](../../../../../../working_data/prime_local_coordination/prime_local_coordination_summary.md)
- logs:
  [`stdout`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718.stdout.log)
  and
  [`stderr`](../../../../../../working_data/prime_local_coordination/two_knight_prime_local_n60_20260718.stderr.log)
- tool/test: `tools/probe_two_knight_prime_local.py` and
  `tests/test_probe_two_knight_prime_local.py`; paired-killer refinement:
  `tools/probe_paired_norm_killer_sets.py` and
  `tests/test_probe_paired_norm_killer_sets.py`
- paired-killer cap table and incomparable witnesses:
  [`paired_norm_killer_sets_n60_20260718_caps.csv`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_n60_20260718_caps.csv)
  and
  [`paired_norm_killer_sets_n60_20260718_incomparable.jsonl`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_n60_20260718_incomparable.jsonl)
- paired-killer progress, summary, and logs:
  [`progress`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_n60_20260718_progress.json),
  [`summary`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_summary.md),
  [`stdout`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_n60_20260718.stdout.log),
  and
  [`stderr`](../../../../../../working_data/prime_local_coordination/paired_norm_killer_sets_n60_20260718.stderr.log)
- reproduction:
  `screen -dmS two_knight_prime_local_n60_20260718 /bin/zsh working_data/run_two_knight_prime_local_n60_20260718.zsh`
- paired-killer reproduction:
  `screen -dmS paired_norm_killers_n60 /bin/zsh working_data/prime_local_coordination/run_paired_norm_killer_sets_20260718.zsh`

**Boundary.** PLC-E1 proves only the displayed finite statements on the exact
declared E1 domain.  It supplies no all-row theorem, no higher-rank theorem,
and no reason that either resultant must remain deficient as $n$ grows.  The
finite depth data do not select one norm projection over the other.
