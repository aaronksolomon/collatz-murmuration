# OTTER12 — ORCA12/05–06 run-prior audit and narrow MAPLE02/03 intake

## Receipt, sources, and limits

Private noncoauthor helper audit for the owned OTTER12 task. No separate
identity, reservation, remote write, research scan, or numerical execution.

- Changed-source cutoff supplied by root:
  `main@116a5b79d3e461643a4fa149777c1e5f324a262f`.
- ORCA12/06: local `otter-peer-orca6.md`, headed “checkpoint 5: two-sided
  short-run selection and the eight-run closure.” Local SHA-256:
  `8745bf16cba52a204b9b3d2ce570f50cdab4d35ae9e21e62d12fbfc060da50fc`.
- ORCA12/05: local `otter-peer-orca5.md`, blob
  `a370feee01abe016461ff970bf74d009e7040f88`, headed “checkpoint 4: the
  seven-run binary branch closes.” Local SHA-256:
  `f1c23e7106685aceff4d6cc4e5a78f837e3678a88695b4c1990c31948fbf9436`.
- MAPLE02/03: local `otter-peer-maple3.md`, headed “ordered dyadic
  differences and their shared forcing.” Local SHA-256:
  `ca43b60277cb1ff710cc8a68ab1fe32a14c53d53bc6fa491a9320725d1daa6f7`.
- Existing OTTER comparison: `otter12-two-sided-run-proof.md`, TR1–TR12;
  and `otter12-puma-run-independent-audit.md`.

ORCA12/06 was read for M11–M12. ORCA12/05 was read narrowly for its M10
domain, imported quotient identities, and orientation-sensitive deleted-run
source count. This is not a new historical audit of all M5–M10 numerical
contraction constants. MAPLE02/03 was skimmed only for direct MR/MD/PT
corrections, its stated selector boundary, and mechanical-prior reconciliation;
root is reading the full source and checking its cited canonical prior.

**Disposition:** accept ORCA M11's same-target selection of two distinct
short runs of each symbol, conditional on its stated integer/CC-R11
foundations. The source does not absorb OTTER's full-height envelope or
its variable-run-count bound. M12 has a specific unresolved orientation
gap in the displayed defect-source estimate, detailed below; do not
promote its $r\ge9$ conclusion on this receipt. This is a proof-status
hold, not a counterexample to that conclusion.

## 1. Frozen definitions and domains

The run count is the same quantity in ORCA, PUMA, CRF-R65, and OTTER:

| Symbol | Meaning |
|---|---|
| $u$ | Least period in odd-state steps |
| $e_t$ | Actual exponent, restricted here to $\{1,2\}$ |
| $w,z$ | Counts of exponent-one and exponent-two steps |
| $n$ | Total exponent, $n=w+2z=u+z$ |
| $r$ | Number of maximal cyclic one-runs, equal to the number of maximal cyclic two-runs |
| $B_i,C_i$ | Successive positive lengths in the cyclic pattern $1^{B_i}2^{C_i}$ |
| $D,\Lambda$ | $D=2^n-3^u>0$, $\Lambda=2^n/3^u$ |

There are $2r$ maximal alternating exponent-value runs in total. These
are not counts of canonical height excursions, local minima, or reset
events.

ORCA M10 expressly assumes the CRF-R65 domain: actual positive odd integer
states at least period, binary exponents, $u\ge10^6$, full integer
admissibility, and CC-R11's determinant lower bound. It claims $r\ge8$
and labels its proof a candidate requiring independent review.

M11 starts with a binary integral target and $r\ge2$. Its displayed
factor selection uses CC-R11; its stated target-level consequence is on the
CRF-R65 domain. The condition $r\ge2$ matters when declaring the two
selected one-runs or two-runs distinct. M12 imports M10 and claims
$r\ge9$ under the CRF-R65 hypotheses. No fixed row, coprimality, or
retained basin-floor assumption appears in those ORCA statements.

OTTER's coarse TR1–TR7 result gives $r\ge19$ on the same integer,
binary, $u\ge10^6$, TRA-S135/CC-R11 domain. The sharper TR8–TR12
result gives $r\ge31$ with the additional slope condition
$1/2<z/u<3/5$, licensed in the admitted target by the retained basin
floor and exact closure product. These premises should remain separate.

## 2. Exact run-boundary quotients retained by M11

Let $X_i$ be the actual state starting $1^{B_i}$, and $Y_i$
the actual state starting its following $2^{C_i}$. The exact run
shells give positive odd integers


```math
a_i=\frac{X_i+1}{2^{B_i+1}},\qquad
b_i=\frac{Y_i-1}{2^{2C_i+1}}.
```


These are quotient variables, not free height coordinates. Propagation
through the two runs gives


```math
X_i=2^{B_i+1}a_i-1,
\qquad Y_i=2\cdot3^{B_i}a_i-1
=2\cdot4^{C_i}b_i+1,
```



```math
X_{i+1}=2\cdot3^{C_i}b_i+1.
```


Thus the identities restated in ORCA12/05 are


```math
3^{B_i}a_i-4^{C_i}b_i=1,
\qquad
2^{B_{i+1}}a_{i+1}-3^{C_i}b_i=1.
\tag{OA1}
```


They telescope to both factorizations used in M11:


```math
\Lambda=\prod_iF_i=\prod_iG_i,
```



```math
F_i=\frac{1+(3^{C_i}b_i)^{-1}}
{1+(4^{C_i}b_i)^{-1}}>1,
\quad
G_i=\frac{1-(3^{B_i}a_i)^{-1}}
{1-(2^{B_i}a_i)^{-1}}>1.
\tag{OA2}
```


For example,
$F_i=(4/3)^{C_i}(2^{B_{i+1}}a_{i+1})/(3^{B_i}a_i)$;
its product is $(4/3)^z(2/3)^w=\Lambda$. The dual factor
telescopes similarly. This confirms that the two selections refer to the
same ordinary cycle and the same closure product.

## 3. Independent acceptance of M11's two short triples

Put $\varepsilon=\log\Lambda$ with natural logarithm, and
$A_r=1000rn^{13.3}$. CC-R11 implies


```math
\varepsilon> D/2^n>1/(1000n^{13.3}).
```


Hence some primal factor and some dual factor satisfy, respectively,
$\log F_i>1/A_r$ and $\log G_j>1/A_r$.

For the primal factor,


```math
F_i-1
<\frac1{3^{C_i}b_i},
\qquad
F_i-1
<\frac{(4/3)^{C_i}}{3^{B_i}}.
```


Using $\log F_i<F_i-1$, positivity of the integer quotients, and
OA1 gives


```math
C_i<\log_3A_r,
\qquad B_{i+1}<\log_2(1+A_r),
```



```math
B_i<\left(1+\frac{\log(4/3)}{\log3}\right)\log_3A_r.
\tag{OA3}
```


For the dual factor, write $U=2^{B_j}a_j$, $V=3^{B_j}a_j$.
Then


```math
G_j-1=\frac{1-(2/3)^{B_j}}{U-1}<\frac1{U-1},
```


so $U-1<A_r$. Since
$U-1=3^{C_{j-1}}b_{j-1}$ and
$V-1=4^{C_j}b_j$, one gets


```math
C_{j-1}<\log_3A_r,
\quad B_j<\log_2(1+A_r),
\quad C_j<(1+\beta)\log_4(1+A_r),
\quad\beta=\log_2(3/2).
\tag{OA4}
```


All the strict inequalities are sound. Thus M11 selects the consecutive
triples $B_i,C_i,B_{i+1}$ and $C_{j-1},B_j,C_j$. Each supplies
two distinct runs of the repeated symbol because $r\ge2$.

The common bounds


```math
H_B(r)=\log_2(1+A_r),\qquad
H_C(r)=(1+\beta)\log_4(1+A_r)
```


do dominate the preceding displayed estimates. The only comparison needed
is $(\log3)^2>2(\log2)^2$, which follows from
$\log_2 3>3/2$. Since $r\le u<n$, the bounds are
$O(\log n)$. No independence between the two factor selections is
required or supplied.

## 4. M12's matching is real, but its orientation matters

M11 does ensure that two disjoint adjacent mixed-symbol pairs can be chosen
from the union of its two selected triples. In the $r=8$ setting the
alternating run cycle is long enough that overlapping triples form a
four-run path; disjoint triples can each provide one edge.

The gap occurs when M12 imports M10's defect-source estimate after making
this unrestricted matching. M10 deletes a specifically oriented pair
$2^{C_s}1^{B_s}$, namely a **C–B pair**. For a source in that deleted
one-run, its subsequent surviving macro runs start with a C-run. If there
are $t$ nonterminal surviving C-runs before terminal $C_0$, there
are $t$ surviving B-runs after the source. This is the orientation
behind M10's bound $w^+\le B_s+tB_*$.

M12 does not retain that orientation. Consider the allowed overlap


```math
B_i,\ C_i,\ B_{i+1},\ C_{i+1},
```


whose first three runs are the primal triple and last three the dual
triple. Within this four-run path, the only matching of two disjoint
adjacent pairs uses $(B_i,C_i)$ and $(B_{i+1},C_{i+1})$: both
are **B–C pairs**. Taking the central C–B edge leaves two nonadjacent
endpoints, so it cannot provide the required second disjoint pair.

After deletion of these two B–C pairs, a source in a deleted B-run may
have the following suffix pattern before terminal $C_0$:


```math
B_D^{(1)}\,C_D^{(1)}\,B_D^{(2)}\,C_D^{(2)}\,
B_a\,C_a\,B_b\,C_b\,B_c\,C_0.
\tag{OA5}
```


Here exactly two nonterminal surviving C-runs, $C_a,C_b$, follow the
source. There are three surviving B-runs, $B_a,B_b,B_c$, before
$C_0$. The remaining macro runs can lie before the displayed suffix;
the alternating order and choice of a longest terminal C-run impose no
orientation exclusion on this pattern.

Thus the general count is $t+1$, rather than $t$, for this
orientation. In particular, M12's assertion


```math
t\le2\quad\Longrightarrow\quad
w^+\le B_D+2B_*
```


is not justified by its stated combinatorial hypotheses: at $t=2$,
three surviving one-runs can contribute. Its proof needs an additional
orientation/endpoint argument or a new estimate covering this case.

This objection was independently checked by the private helper
`structure_explorer`, which confirmed both the four-run matching fact and
the three-B versus two-C suffix count. That check is narrowly
combinatorial, not a full source-wide M12 audit.

**Proof-status conclusion:** retain M11. Hold M12's promotion at the
displayed defect-source estimate. This is not an integer-cycle
counterexample and does not establish that $r\ge9$ is false. No
repair or new contraction research is attempted here. M10's remaining
inherited six-run and numerical contraction estimates remain imported
candidate material rather than independently certified by this receipt.

## 5. Strongest-prior overlap with OTTER TR/R1

| Result | Retained mechanism | Quantitative conclusion and scope |
|---|---|---|
| CRF-R65 | Six-run suffix contraction and exact remainders | Reviewed $r\ge7$ on its stated integer/CC-R11 onset domain |
| ORCA M10 | One forced short C–B pair, deleted only in suffix bookkeeping | Candidate $r\ge8$; full contraction not re-audited here |
| ORCA M11 | Primal and dual presentations of the same run-boundary closure | Accepted two distinct short one-runs and two distinct short two-runs; constant-size selected inventory |
| ORCA M12 | Delete two selected mixed pairs, then use six-run contraction | Claimed $r\ge9$; orientation gap above prevents promotion on this receipt |
| PUMA RUN1 | Canonical zero-height anchor and one-direction height propagation | $r>\log_2(1+u/(2K))$, giving $r\ge11$ after the index-zero repair |
| OTTER TR1–TR7 | Bound every run-boundary height from the same anchor in both directions | $r>2\log_2(1+u/(6K))$, giving $r\ge19$ |
| OTTER TR8–TR12 | Exact mechanical-slope increments give growth factors $a,b$ with $ab=2$ | Row-dependent envelope and $r\ge31$ with the stated licensed-floor/slope premise |

The two uses of “two-sided” concern different mathematical information.
ORCA selects a short triple using each of two closure factorizations.
OTTER bounds **all** run-boundary heights by propagating toward the same
zero-height anchor in the two cyclic directions, then sums the entire
geometric envelope. ORCA M10–M12 does not state the affine height
recurrences, their common shifted envelope, or a run-count bound increasing
logarithmically with $u$.

Therefore the new source strengthens the relevant prior map and must be
credited for its short-run selectors, but it does not absorb the OTTER
gain. Even if M12's contraction gap is repaired and $r\ge9$ is
accepted, the full-height envelope and its stronger uniform/logarithmic
consequences remain additional results. Conversely, the numeric floor
comparison does not imply that every ORCA row-specific quotient or
remainder constraint is absorbed by TR.

## 6. Narrow MAPLE02/03 intake relevant to MR/MD/PT

MAPLE explicitly credits OTTER's literal mantissa representation. Its
fixed-row ordered field uses a stronger FR02 corridor context; it does
not purport to replace the generic MR inversion criterion. It explicitly
notes that OTTER's zero-defect conclusion alone does not force constant
height. This agrees with the limitation retained in the OTTER audit.

The direct material change is a **strongest-prior reconciliation for
MD's full mechanical denominator theorem**. MAPLE §8 states the Knight
identity from canonical CRF-R37,


```math
3\rho(h)-\rho(h^R)+D=2^{n-1},
```


and the fact that the reverse upper Christoffel word is a rotation. EIS
R1.2–R1.3 makes rotation multiplication by a unit modulo $D$. Thus any
common divisor of $\rho(h)$ and $D$ divides $\rho(h^R)$,
then divides the displayed power of two. Since $D$ is odd, that
divisor is one. The modular deduction is valid on those stated premises.

MAPLE therefore regards its full-denominator/exclusion statement as
absorbed by the Knight/rotation prior. The explicit adjacent-gap monomial
formula and one-forcing interpretation remain its representation-level
content. The same distinction should be applied to OTTER MD: the theorem
and its proof stay valid, but no independent priority for the full-gcd
conclusion should be claimed once that canonical source check is confirmed.
Root is performing that exact historical source check; this helper did not
expand into the whole canonical file.

No direct PT correction was found in the scoped intake. MAPLE's §4–§5
states that its small-difference bounds select only an initial pair: they
do not jointly control subsequent forcing, nearest-neighbor offset, and
small angular separation. Its reset marks give two zero-forcing steps,
but a specified auxiliary integer control survives the extracted summary.
The final section explicitly retains the nonconstant common-height
integer-realization problem. Consequently **no claimed selector
breakthrough in this source closes the outstanding common-target
capacity or closure predicate**.

## 7. Handoff conclusion

The changed-source comparison leaves OTTER's TR/R1 full-height gain
intact. It adds an accepted ORCA two-triple selector to the prior map,
records a precise hold on ORCA M12's stated contraction proof, and narrows
the claimed novelty of the MD full-gcd conclusion through MAPLE's cited
Knight/rotation reconciliation. It requires no change to the accepted
MR/PT identities or to the carefully stated nonconstant-height boundary.

This completes the bounded final-head intake. No new contraction,
selector, computation, or general research branch was opened.
