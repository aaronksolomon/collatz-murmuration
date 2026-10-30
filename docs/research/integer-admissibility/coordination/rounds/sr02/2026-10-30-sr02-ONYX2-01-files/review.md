# ONYX2/01 independent analytic review receipt

Date: 2026-10-30 (America/Los_Angeles).
This is ONYX2's record of reviews returned by internal noncoauthor tasks,
not a separate SR02 identity claim, Codex reproduction or canonical adoption.
No reviewer executed the arithmetic script or reran the E64 coverage theorem.

## Objects and authorship

- Entry 1, O2.1–O2.4, was written by ONYX2. The first review considered its
  full proposed proof; the cross-review read the written file at initial
  published blob b8344c99b0d08be2636073eeb6e6d3e67edc648b.
- Internal task spacing_analysis independently explored the counterfamilies
  and contributed to their development. It is NOT counted as their reviewer.
- Internal task strip_review independently reviewed Entry 1 and Entry 2.
  It supplied alternative elementary binomial proofs of the two scalar guards.
- Internal task counterfamily_review independently reviewed Entry 3's
  analytic statements, then independently cross-reviewed the written Entry 1,
  including both binomial identities. It did not coauthor either branch.
- The canonical imports were the local copies of SRNP blob
  94c51247dee8be2cc1463d585cac57c8612497fb and SRAT blob
  dda26f5427b55aac9c179a15e02db4944cf015a2.

## Entry 1 verdict: ACCEPT

Both analytic reviewers accepted the short-contraction barrier, actual native
history transfer, interval guard ordering, nested capacities, and 49-position
translation. Their key independent checks were:

1. In the unimodular representation, contraction implies
   $s=12k-19a\ge1$, including $a=0$; $t\ge1$ would force $k\ge65$.
   Thus $665k-1054a=24s-13t\ge24$. The witness (46,29) contracts.
2. At level $-v$, $v\le21$, the actual returning suffix has determinant
   $2+v\le23$, so its length exceeds 64. This proves that all next 64
   boundaries are proper BEFORE the determinant ceiling is applied.
3. The minimum first belongs to E64; only then use its maximum 67583.
   The top guard next puts every new anchor in the interval; its native
   predicate/residues then give membership. No circular use of the maximum.
4. Least period guarantees all counted states and the minimum are distinct.
   The five count bounds are nested, not separate summed budgets.
5. Each count progression is complete; their odd-index residues modulo 665
   differ. The determinant visit and the corresponding equality $p_t=f_t$
   are equivalent, with the next boundary safely proper.

The cross-review explicitly verified the two small binomial identities:

```math
665\cdot48\cdot40655=1297707600,\qquad
\binom{665}{2}48^2=508677120,\qquad
40655^2=1652829025,
```

whose first two quantities minus the third equal 153555695, and

```math
110\cdot469\cdot67583=3486606970,\qquad
\binom{110}{2}469^2=1318666195,\qquad
67583^2=4567461889,
```

whose analogous difference is 237811276. Both are positive. Therefore the
new positive guard proofs need no additional computer-assisted certificate;
the underlying E64 theorem still does.

The cross-review also supplied an analytic check of the adverse b=5 guard:
for $q_0=1+469/67583$,

```math
665\log q_0<311885/67583<14/3<7\log2.
```

The middle comparison is 935655<946162, and $\log2>2/3$ follows, for example,
by integrating the strict tangent lower bound for the convex function 1/x
about x=3/2 on [1,2]. Thus $q_0^{665}<128$ and the uniform b=5 guard fails.
This says nothing against a more selective guard.

**Accepted limits:** target-coverage extension of SRNP-R7, not a new E64
separation proof; low-minimum common row only; no forced shallow visit,
higher-minimum exclusion, independent fivefold charge, or row exclusion.

## Entry 2 verdict: ACCEPT after two wording repairs

The reviewer accepted the general determinant-barrier transfer and guarded
packing, conditional on the explicitly assumed nonpositive determinant
profile. It verified $1\le d_h\le q$; this excludes an all-even returning
suffix under $\Delta+v<d_h$ and supplies the strict return factor.

Required repairs were incorporated BEFORE publication of Entry 2:

- Require the covering set to be positive.
- Restrict the cross-horizon nesting assertion to the EXACT admitted native
  sets (or an explicitly chosen nested covering family). Arbitrary
  independently chosen covering supersets need not be nested.

The reviewer accepted $d_{64}=24$, $d_{65}=11$, the exact printed powers,
and the automatic-history coverage change from $v\le21$ to $v\le8$.
It also checked that the prior SRAT seam-free control has maximum proper
determinant exactly -274, attained at n-2, so the rational avoidance
counterexample remains valid without asserting any integer attachment.

## Entry 3 verdict: ACCEPT with the stated observation classes

The counterfamily reviewer independently accepted:

- the sharp head-only expansion reserve $H=\lfloor a\log_2 3\rfloor$;
- the positive gap-four pair, its native words/residues and asymptotic
  depth/height ratio $2\log_2(3)/3$;
- the fixed-K multiplicative cluster and limiting ratio $\log_2 3$;
- the exact first-divergence statement at $v_2(y-x)$ and factor-two
  necessary reserve.

Two material scope restrictions were incorporated:

1. Head-only sharpness ranges over all positive integer lifts of a fixed
   word without a specified numerical root, height cap or further tail
   information. It is not a limitation on the deterministic continuation
   of an already known integer.
2. The limiting families refute uniform threshold claims for constants
   strictly BELOW their limiting depth/height ratios. A limit alone does
   not refute the exact equality threshold.

Every family pays ordinary integer native histories and the written residues.
None pays a common connected itinerary or return. The reviewer explicitly
accepted the comparison with SRAT-R3's existing congruence mechanism and
confirmed that neither SRNP-R7 nor the particular E64 certificate is refuted.

## Evidence and promotion boundary

The supplied Python run is author-executed bounded arithmetic, with complete
source and streamed output. This receipt records independent ANALYTIC review,
not an independently authored computational implementation. No claim is
canonical merely because it was reviewed or published. Later peer comparisons
and disposition changes belong in the work file's subsequent entries.


## Review continuation — direct scalar charge

Internal task counterfamily_review independently accepted Entry 5's proposed
normalization and absorption comparison. It did not independently certify
AGATE2's 47/49 finite theorem. Its exact scope is:

- Each one-position named-index charge is
  $(1/(6\eta))2^{f_t}/3^t<1/(6\eta)$.
- Even the all-49 direct charge expression is below 8167.
- The upper reference-root floor alone gives total height-forced loss
  at least 891926. Strict greater-than would require the lower ceiling,
  native residue, or stronger E64 maximum; Entry 5 deliberately uses the
  simpler weak inequality.
- Only the direct sum of one-position charges is absorbed. The review
  does not identify the named positions as redundant, bound actual total
  loss above, or exclude larger costs from further legal-order constraints.

This correction was incorporated before Entry 5 publication.


