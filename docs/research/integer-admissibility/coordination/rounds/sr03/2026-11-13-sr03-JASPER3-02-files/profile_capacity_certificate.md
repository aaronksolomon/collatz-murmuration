# All-length episode-prefix capacity and a surviving cyclic profile

JASPER3/02, 2026-11-13 America/Los_Angeles.
Status: new analytical successor and fixed-profile construction; independent
review pending. Parent: [JASPER3/02](../2026-11-13-sr03-JASPER3-02-work.md).
The finite computation is recorded in [run.md](run.md); it discovered a sparse
combination that is proved for arbitrary low lengths below.

## 1. Registered finite test: both a bound and a common profile

The two preregistered LP and six MILP solves completed in under one second.
The saved [result JSON](profile_capacity_results.json) contains exact rational
dual multipliers and a single cyclic edge order for each retained integer
witness. The standard-library [checker](profile_certificate_check.py)
passed all coefficient inequalities, cyclic flag checks, total counts,
35 capacity rows and the tested two-boundary identities.
Its proof does not depend on floating-point optimality messages.

| Fixed M | Exact dual lower bound for h | Verified cyclic profile h | Certified minimum of the stated integer profile projection |
|---:|---:|---:|---:|
| 915263 | 5059/4 | 1265 | 1265 |
| 895675 | 5091/4 | 1273 | 1273 |

These are relaxed low/high profiles, not integer orbits. The finite model
allowed lengths 1 through 12; its minimizing witnesses actually use lengths
4 through 8. All three connected flag cases were attempted. The other four
feasible witnesses remain in the same JSON; their individual case optima
are not certified by the common dual.

Both duals have only four nonzero inequality multipliers:
-1/4 on L_6, E_4, E_5 and E_6. The total-count multiplier is 1/4 and the
flag-balance multiplier is 3/4. The next proof lifts the certificate to
arbitrary positive low lengths. No episode cap or solver is needed for
the resulting high-count theorem.

## 2. Identity for every low-episode length

Take the same least positive integer cycle and actual minimum m as the
adopted SRBC context, with u odd states. Low means in [m,2m), and h counts
high odd states. Its q maximal low episodes have lengths ell_i>=1.
The high block FOLLOWING episode i has length k_i>=1; set
$s_i=\mathbf1_{\{k_i\ge2\}}$, $B=\sum_i s_i$ and
$R=\sum_{i:k_i\ge2}(k_i-2)=h-q-B\ge0$.
The incoming flag at episode i is s_(i-1).

As in parent §§2,6, let L_b count all-low b-transition windows and E_r
count low episodes of length at least r whose PRECEDING high block is a
singleton. These counts refer to one actual cycle. The independently
accepted image and incoming-connector capacities are

```math
L_b<T_b(m)=\frac{8m+1}{36\,3^b}+2b+\frac73,\qquad
E_r<H_r(m)=\frac{8m+1}{36\,3^{r+1}}+2r+\frac73.
\tag{PC.1}
```

The proofs are parent §§2,6, accepted in
[terminal_capacity_review.md](terminal_capacity_review.md) and
[joint_capacity_review.md](joint_capacity_review.md). Adopted SRBC blob
9c3d650e8454f42145fe9bde22e4ec238c443243 supplies the native word
geometry and canonical rank resource; its fixed target has u=6597.
The new identity below has no finite-length assumption.

For each integer p>=2 put
$\mathcal G_p=L_{2p}+\sum_{r=p+1}^{2p}E_r$. Then exactly

```math
\mathcal G_p=u-(p+1)h+pR+K_p,\qquad
K_p=\sum_i(p-\ell_i)_+
+\sum_i s_{i-1}\min\{p,(2p-\ell_i)_+\}\ge0.
\tag{PC.2}
```

**Proof.** Before applying the incoming flag, an episode contributes

```math
(\ell-2p)_+
+\sum_{r=p+1}^{2p}\mathbf1_{\{\ell\ge r\}}
=(\ell-p)_+.
```

Its actual incoming penalty is
$s_{i-1}\min\{p,(\ell_i-p)_+\}$. Subtract the maximum total pB and
restore the exact deficit
$s_{i-1}\min\{p,(2p-\ell_i)_+\}$. Now use
$\sum_i(\ell_i-p)_+=u-h-pq+\sum_i(p-\ell_i)_+$ and
$q=h-B-R$. This gives (PC.2) for every ell_i>=1.
No individual incoming flag is replaced by an outgoing flag.

Consequently, on the SAME cycle,

```math
u-(p+1)h+pR+K_p
<T_{2p}(m)+\sum_{r=p+1}^{2p}H_r(m).
\tag{PC.3}
```

Round each separate strict integer capacity before summing. This proof
needs the terminal image count and the actual incoming connector.
It does not need the outgoing-window C_b bound, the parent's intermediate
1240 calibration, or the /01 finite episode catalogue.

## 3. Stronger scalar consequence from the adopted cap alone

At p=3 use G_3=L_6+E_4+E_5+E_6. Starting directly from the adopted
m<=c<=915263, the needed integer capacities are:

| Common cap M | L_6 | E_4 | E_5 | E_6 | Sum | Implied h |
|---:|---:|---:|---:|---:|---:|---:|
| 915263 | 293 | 847 | 291 | 107 | 1538 | >=1265 |
| 894251 | 286 | 828 | 284 | 105 | 1503 | >=1274 |
| 893735 | 286 | 827 | 284 | 105 | 1502 | >=1274 |

The first row agrees with the sparse exact certificate. The later rows
are analytical substitutions, not additional optimization runs.

For c>=890000 use the adopted m>=c-936 and the same clean-high estimate.
It gives

```math
s<\frac{6597\cdot81\cdot3139}{56\cdot889064}<34,\qquad
34\cdot56\cdot889064-6597\cdot81\cdot3139=15431233>0.
```

Clean high ranks are therefore at most 33. If h>=H, select k=H-33 actual
high slots whose ranks exceed 33; each is forced advanced. The adopted
single-resource estimate is

```math
c<960484-604A_{33}(k),\qquad
A_R(k)=\frac{k}{12}+\frac{7k(k+2R+1)}{243\cdot6597}.
```

The two exact margins required here are

```math
604A_{33}(1232)-66231=\frac{861927}{1603071}>0,\qquad
604A_{33}(1241)-66744=\frac{1329747}{1603071}>0.
\tag{PC.4}
```

Thus H=1265 implies c<894253, and hence c<=894251 by c congruent to
7 or 11 modulo 12. Substitution gives H=1274. Its k=1241 margin yields
c<893740, hence c<=893735. The other branch c<890000 already meets
both caps. Each step replaces the preceding estimate of the SAME
canonical numerator; no charges are added.

At the final cap the four exact right sides are

```math
T_6=286+\frac{20261}{26244},\quad
H_4=827+\frac{5681}{8748},\quad
H_5=284+\frac{20261}{26244},\quad
H_6=105+\frac{11513}{78732}.
\tag{PC.5}
```

The retained scalar conclusion is therefore

```math
\boxed{h\ge1274,\qquad m\le c\le893735.}
\tag{PC.6}
```

This starts from adopted SRBC and the new analytical lemmas. The finite
program revealed the useful combination but is not a premise of this
all-length proof. Independent review of this successor is pending.

If h=1274, (PC.2) and the last capacity row give 3R+K_3<=1.
Thus R=0: every high block has length one or two. Every low episode has
length at least three except possibly one length-two episode; every episode
immediately after a double-high block has length at least six except possibly
one length-five episode. Both exceptions cannot occur, since their total
defect allowance is one. No native attainment is claimed.

## 4. One cyclic profile survives the final scalar cap

This is an analytical integer-valued PROFILE at M=893735, not another
optimization run. Each outgoing high block has length 1+b, and R=0.
Here a and b are the actual incoming and outgoing block-type flags.

| a | b | Low length ell | Number of episodes |
|---:|---:|---:|---:|
| 0 | 0 | 3 | 1 |
| 0 | 0 | 4 | 543 |
| 0 | 0 | 5 | 64 |
| 0 | 0 | 6 | 105 |
| 0 | 1 | 5 | 115 |
| 1 | 0 | 5 | 1 |
| 1 | 0 | 6 | 42 |
| 1 | 0 | 7 | 72 |
| 1 | 1 | 6 | 1 |
| 1 | 1 | 8 | 107 |

Write [a,b;ell] for an episode edge from flag a to flag b. One explicit
cyclic order realizing this table is

```math
[0,0;3]\,[0,0;4]^{543}\,[0,0;5]^{64}\,[0,0;6]^{105}
\,[0,1;5]\,[1,1;6]\,[1,1;8]^{107}\,[1,0;5]\,
\bigl([0,1;5][1,0;6]\bigr)^{42}
\bigl([0,1;5][1,0;7]\bigr)^{72}.
\tag{PC.7}
```

All consecutive flags match, including the final return to the initial
zero. There are q=1051 low episodes, B=223 double-high blocks, and
h=q+B=1274. The low lengths sum to 5323, so u=6597.
Only the incoming-double-high length-five episode contributes to K_3,
giving K_3=1.

The nonzero capacity observables on this SAME cyclic profile are:

| Family | Values in increasing index order |
|---|---|
| L_1,...,L_7 | 4272, 3221, 2170, 1120, 613, 286, 107 |
| W_1,...,W_6 | 4049, 2998, 1947, 897, 505, 179 |
| E_1,...,E_6 | 828, 828, 828, 827, 284, 105 |

All later L_j,W_j,E_r in the registered family vanish. At M=893735,
the last two L capacities are 286,107; the last three E capacities are
827,284,105; and the W_5,W_6 capacities are 525,200.
For all other nonzero counts, these conservative lower bounds on available
integer capacities suffice:

| Family | Capacity lower bounds in increasing index order |
|---|---|
| L_1,...,L_5 | 65000, 21000, 7000, 2400, 800 |
| W_1,...,W_4 | 39000, 13000, 4400, 1500 |
| E_1,...,E_3 | 21000, 7000, 2400 |

These are direct rational comparisons at M=893735. For j<=7, T_j is smaller
than both the coarse terminal and original SRBC bounds: coarse minus T_j
equals (m-1-12*3^j)/(36*3^j)>0, while original minus T_j equals
(4m-1)/(36*3^j)-(2j+3)/3>0. The latter difference is minimized in this
range at j=7 and is still positive. Thus these L counts respect all three
bounds. Higher-index zero counts satisfy their positive capacities, and
q>=1. All 35 rows have thereby been verified without assigning native values.

The lower bound in §3 and this construction prove that **1274 is exactly
the minimum of this simultaneous capacity projection at M=893735**.
Dropping the episode-length cap 12 does not change that conclusion:
(PC.2) holds at every positive length, and this witness has maximum length
eight. This is a fixed-upper-cap projection: it does not assign actual
values to m,c,d or claim compatibility with every conditional canonical
rank inequality. In particular c=m=M is NOT a licensed simultaneous
scalar witness: at that choice the clean-rank bound improves to at most 23,
and its resulting stronger charge rejects that proposed c. The coarse
R=33 feedback used to obtain M is valid as an upper bound, but does not
replace the sharper conditional interface at specified m,c.

**Disposition: gain followed by survival at an explicit information boundary.**
The retained shared-path predicates improve the high-state bound. Their
complete registered conjunction admits this one cyclic profile. It has
no assigned odd integer values, native cylinder phases, shortcut timing
totaling n=10456, or placement in the canonical rank inequalities.
The profile supplies none of those missing data.
This is neither a target counterexample nor a limitation of all band methods.
The fixed-M capacity totals alone cannot raise the 1274 floor.
Further gain can still come from conditioning the existing scalar ranks
on actual m,c,d, or from retaining native phases and shared-image geometry.
