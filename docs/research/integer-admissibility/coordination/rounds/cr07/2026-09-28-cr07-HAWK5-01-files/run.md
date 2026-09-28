# HAWK5/01 bounded research run — F5 vs Q7(k=1)

Preregistered: 2026-09-28 16:08 -07:00.

## Question

Does candidate H5-F5 exclude any deterministic-zero physical-support strata that the retained OTTR4-Q7 criterion with `k=1` does not exclude at the same support-root ceiling, on a bounded panel of closest positive-D coprime rows?

This is a **criterion-comparison scan**, not a cycle search and not evidence of generic exclusion.

## Domain

- odd-period counts: integers `3 <= u <= 512`;
- row: exact closest positive-D row `n=min{m:2^m>3^u}`, then retain only `gcd(n,u)=1` and `0<z=n-u<u`;
- physical support: every integer `1 <= s <= z`;
- height threshold: `0 <= h <= 12`;
- deterministic-zero root floor: `F=7` (no verified-basin import in the primary comparison).

Rows/support strata already excluded by the inherited Q4 root ceiling `X_s<=7` are counted separately and removed from the F5-vs-Q7 comparison.

## Predicates

Use OTTR4-Q4/Q7 exactly:
- `m_s=ceil(z/s)-1`;
- `B_s=(m_s-1+2^{-m_s})/6` for `m_s>=1`, else zero;
- `R_s=[u-2s/(1-2^{-z/u})]/6`;
- `A_s=max(0,Psi_g(s)/(6 log 2))` with the canonical `G(u)`;
- `D_s^new=max(0,A_s,B_s,R_s)`;
- `X_s=m_mech-D_s^new/(Lambda-1)`.

For each `(s,h)`, use the **least** integer
`b=ceil(2^h Lambda X_s/3)`, which is the best candidate at that height because it is the smallest `b` satisfying the common threshold `X_s <= 3b/(2^h Lambda)`; both Q7 and H5 upper ceilings weaken monotonically as `b` increases.

Q7(k=1) fires when
`u-(z-s)-2b>0` and
`U_Q7=m_mech-phi_h[u-(z-s)-2b]/[12(Lambda-1)] <= 7`.

H5-F5 fires when
`P_sb=min(s,b)+min(u-2s+z,b)<u` and
`U_H5=m_mech-phi_h[u-P_sb]/[6(Lambda-1)] <= 7`.

Record the first firing `h,b` for each criterion.

## Numeric method

- CPython 3, standard library only.
- Determine `n=ceil(u log_2 3)` by an initial floating estimate followed by exact big-integer comparisons `2^n > 3^u >= 2^{n-1}`.
- Compute `D`, `sum omega_t`, and `m_mech=(sum omega_t)/D` with Python integers before final double conversion.
- Transcendental row quantities are evaluated with IEEE-754 doubles. Every reported newly separated stratum must have a margin of at least `1e-8` in the decisive `U<=7` comparison; smaller-margin cases are reported as numerically unresolved, not hits.

## Command

`python h5_f5_scan.py --u-max 512 --h-max 12 --floor 7`

## Limits/checkpoints

- at most 510 candidate `u` values;
- at most `sum z <= 512^2` support strata before coprime filtering;
- at most 13 height tests per stratum;
- no multiprocessing, network, dependency installation, or external jobs;
- terminal counters: rows retained, support strata, Q4-preexcluded, Q7(k=1)-excluded, H5-F5-excluded, H5-only, Q7-only, neither, unresolved-margin.

## Intended evidence

A bounded falsifier/power check for H5-F5:
- **positive:** explicit `(u,n,s,h,b)` certificates where H5-F5 crosses the deterministic floor and Q7(k=1) does not;
- **negative:** evidence that the strict analytic dominance has no practical firing gain on this panel, triggering a pivot away from scalar support-band optimization.

No theorem status changes solely from this run.


## Run 1 outcome — F5 vs Q7(k=1)

Completed on the preregistered `u<=512`, `h<=12`, deterministic-floor-7 panel.

Terminal counters:

- retained closest coprime rows: **312**
- support strata: **46,939**
- preexcluded by inherited Q4 root ceiling `X_s<=7`: **30**
- Q7(`k=1`) exclusions among remaining strata: **1**
- H5-F5 exclusions among remaining strata: **10**
- both: **1**
- H5-F5 only: **9**
- Q7(`k=1`) only: **0**
- neither: **46,899**
- decisive-margin unresolved: **0**

All nine H5-only strata occur on `(n,u,z)=(31,19,12)`, at
`s=3,...,11`, with `h=0,b=5`. Their H5 upper ceilings range from
`6.3481` to `6.5448`, i.e. margins `0.4552`–`0.6519` below the
deterministic floor 7. Q7(`k=1`) first fires only at `s=12`.

Artifact: `data/h5_f5_scan_hits.csv`.

Interpretation: bounded positive evidence that the strict analytic dominance
can create actual criterion crossings. It does **not** yet show gain over
full Q7, because deeper `k>1` genealogy was not part of Run 1.

## Run 2 preregistration — H5-F5 vs full retained Q7

Question: do the nine Run-1 H5-only strata, or any other H5-F5 hits on the
same bounded panel, survive optimization over **all Q7 genealogy depths**?

Use the identical row/support/height domain and numeric method as Run 1:
`3<=u<=512`, closest positive-D coprime rows, all `1<=s<=z`,
`0<=h<=12`, deterministic root floor 7.

For each `(s,h,k)`, with `1<=k<u`, use the least integer
`r=ceil(2^h Lambda X_s/3^k)`. Test retained Q7 exactly:

`u-k(z-s)-2^k r>0`

and

`U_Q7=m_mech-phi_h[u-k(z-s)-2^k r]/[12(Lambda-1)] <= 7`.

Because both admissibility mass and the upper ceiling weaken as `r`
increases, the least threshold-satisfying `r` is optimal for fixed
`(s,h,k)`. Stop increasing `k` once
`k(z-s)+2^k >= u`, since `r>=1` then makes Q7.3 impossible.

Compare the union of full-Q7 hits over `k` against H5-F5 hits. Report:
full-Q7 count, H5 count, overlap, H5-only-after-full-Q7 certificates,
and whether the `u=19,s=3..11` panel survives.

Command:
`python h5_f5_vs_full_q7.py --u-max 512 --h-max 12 --floor 7`

Limits remain bounded by the same 46,939 support strata, at most 13 heights,
and fewer than `u` depths per height with the stated early stop. No network,
multiprocessing, dependency installation or external jobs.

Intended evidence: resolve whether H5-F5 adds exclusion power beyond the
**full retained Q7 theorem**, rather than merely improving its depth-one arm.


## Run 2 outcome — H5-F5 vs full retained Q7

Completed on the preregistered `u<=512`, `h<=12`, deterministic-floor-7 panel.

Terminal counters:

- retained closest coprime rows: **312**
- support strata: **46,939**
- preexcluded by inherited Q4 root ceiling `X_s<=7`: **30**
- full-Q7 exclusions among remaining strata: **2**
- H5-F5 exclusions among remaining strata: **10**
- both: **2**
- H5-F5 only after optimizing all Q7 depths: **8**
- full-Q7 only: **0**
- neither: **46,899**

The eight H5-only-after-full-Q7 strata are exactly
`(n,u,z)=(31,19,12)`, `s=3,...,10`, all with `h=0,b=5`.
The H5 ceilings are:

- `s=3`: `U_H5=6.348106527506204`, margin `0.6518934724937964`;
- `s=4`: `U_H5=6.446414426087712`, margin `0.5535855739122884`;
- `s=5,...,10`: `U_H5=6.54472232466922`, margin `0.45527767533078034`.

Full Q7 recovers `s=11` at `h=0,k=2,r=2` with
`U_Q7=6.9871078683...` and `s=12` at `h=0,k=1,r=5`.
No full-Q7-only stratum occurred.

Artifact: `data/h5_f5_vs_full_q7_hits.csv`.

Interpretation: bounded evidence that H5-F5 is not merely a depth-one rewrite:
it can cross the deterministic floor where the full retained Q7 criterion does
not. This still does **not** establish net canonical coverage, because stronger
whole-row priors such as AOP-R2/R8 may already exclude the row.

## Run 3 preregistration — strongest-prior disposition of F5-only hits

Question: do any Run-2 H5-F5-only support strata survive the canonical
whole-row actual-orbit-packing restrictions AOP-R2 and AOP-R8?

Domain: exactly the **eight** Run-2 H5-only-after-full-Q7 certificates.
No enlargement of rows, support strata, height, or root floor.

Use deterministic-zero floor `x_min>=7` only; do not import the verified
`2^71` basin.

For each certificate row put
`epsilon=n-u log_2 3`.

AOP-R2.4 with `x_min>=7` requires
[
2^{6epsilon}
<
1+rac{2u}{6}
=
1+rac u3.
]
A row violating this inequality is already excluded by AOP-R2.

AOP-R8.2 with `x_min>=7` requires
[
2^{9epsilon}
<
1+rac{3u}{7-5/2}
=
1+rac{2u}{3}.
]
A row violating this inequality is already excluded by the stronger
three-free packing theorem AOP-R8.

Numeric method: CPython 3 standard-library double evaluation of the two
displayed inequalities. Because this is a finite prior-disposition check,
also report each side and the absolute/logarithmic margin; no classification
within `1e-10` of equality is accepted.

Command:
`python h5_f5_prior_disposition.py`

Limits: 8 certificates, one row, no search, no network, no multiprocessing.

Intended evidence:
- if any certificate survives both priors, it is a bounded instance of net
  canonical support-stratum gain;
- if none survives, record H5-F5 as a strict Q7 strengthening whose observed
  finite crossings are prior-dominated, lower its exclusion-power assessment,
  and pivot away from scalar band optimization.


## Run 3 outcome — AOP prior disposition

Completed on exactly the eight preregistered Run-2 certificates.

For `(n,u,z)=(31,19,12)`,
[
arepsilon=n-ulog_2 3
=0.8857124862980328.
]

AOP-R2 with only `x_min>=7` requires
[
2^{6arepsilon}<1+u/3.
]
Numerically,
[
39.7883706943937 < 7.333333333333333
]
is false; logarithmic violation margin
[
log(39.7883706943937/7.333333333333333)
=1.6911445112951178.
]

AOP-R8 requires
[
2^{9arepsilon}<1+2u/3.
]
Numerically,
[
250.9771788239218 < 13.666666666666666
]
is false; logarithmic violation margin
[
2.9104022359417874.
]

Therefore **all eight** H5-F5-only-after-full-Q7 support certificates are
already excluded whole-row by AOP-R2, and independently by the stronger
AOP-R8. No certificate survives the strongest-prior disposition.

Interpretation: H5-F5 is an exact strict strengthening of the retained Q7
`k=1` arm and has bounded crossings beyond full Q7, but **Run 1–3 find no
net canonical coverage gain**. Do not use the `(31,19)` hits as evidence
for a new excluded row or family.
