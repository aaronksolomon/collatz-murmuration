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
