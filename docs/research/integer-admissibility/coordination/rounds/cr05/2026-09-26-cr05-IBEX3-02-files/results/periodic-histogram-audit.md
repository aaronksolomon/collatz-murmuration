# Independent all-rise audit: periodic closure plus histogram conservation

Owner: `cr05/IBEX3/02`; created 2026-09-26, America/Los_Angeles.  
Primary source: LYNX2 LA1–LA4 at blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`.  
Status: independent analytic audit and two completed bounded executions; code/evidence publication receipt to be appended before return. New comparison simplification needs independent review; LYNX2's authorship of LA1–LA4 is unchanged.

## 1. Exact comparison and coverage

**IBEX-H1-RETURN/R1** is the height-one all-rise periodic outer test of LYNX2 H1-RETURN/R0 with G25 OMITTED. It is not the frozen CR03-R1 relation; the similar suffix is a local object revision only.

1. Domain: positive coprime core, maximum height at most one, every rise count and placement. The executed row is exactly (65,41), not a row range. Positive-height terminal strata are g=1,2; height zero is separate.
2. Observations/source: original rise starts/ends and original root/terminal anchors, actual common local source. Same plateau choices must meet both left SUC and right PRE. Local endpoint convexification forgets inter-corridor dependence and the common histogram.
3. Root window: ceil(m_mech/2) through floor(m_mech), root residue three modulo four, terminal congruence and positive odd-unit terminal. The original exact candidate interval is relaxed, not strengthened. Original rise states obey s<2 m_mech.
4. Inclusion: every height-one frozen R1 witness determines a path in this chronological graph. The first node is fixed by the zero-height head, and both terminal heights use the original root. Graph merging and omitted constraints only enlarge the outer set.
5. Ledger: local legality, original integer states and simultaneous original-neighbor predicates imposed. G25, other global profile screens, exact histogram, exact PS interval and injection tests omitted in this first comparison. No omitted gate is presumed to hold on a positive path.
6. Objective: Boolean periodic reachability, not additive window charges. Nodes share the actual state used by their incoming and outgoing transitions.
7. Nonvacuity: every mechanically legal next rise and every single-plateau length is examined. The two terminal returns below are preserved, not silently discarded.
8. Prior: LYNX2 LA3 supplies the all-rise language/periodic inclusion; RR-R48.2 supplies the histogram mechanism used in the next revision. No new parity theorem or new row domain is claimed.

**IBEX-H1-RETURN/R2** retains the same graph and then imposes the following necessary consequence of the original common histogram on its COMPLETE returning paths. When all but one plateau length are fixed on every support atom, the last length is also fixed by the total count of height-one sites. This restores a pre-existing R1 requirement; it is not a new neighbor generation or a modification of frozen R1. Every genuine R1 path must pass R2. No global source coupling is inferred merely from separate interval membership.

## 2. Independent finite result

Exact recurrence evaluation gives

```math
m_{\rm mech}=364625035073295549935/420491770248316829,
\qquad 434\le x\le867.
```

There are 72 root/terminal pairs, 48 with unit terminals and 27 with a permitted first rise. The G25-free graph has 102 reachable nodes, 99 edges and exactly TWO complete returning paths:

| Root and terminal | Complete rise-state path | Root-pinned terminal |
|---|---|---|
| x=487, g=1 | (p,r)=(1,731), (3,823) | (40,649) |
| x=703, g=1 | (p,r)=(1,1055) | (40,937) |

Thus a claim that periodic closure and these local predicates alone reject the entire height-one class would be FALSE. These are outer returns, not frozen R1 witnesses. The counts differ from LYNX2's 20 entering pairs and 73 states because G25 was deliberately omitted.

### Shared-histogram rejection of both returns

Let K be the last plateau length, and s_K its endpoint state, computed at the SAME fixed left rise state. As K increases, exactly one additional source cell falls from one to one-half; the positive recurrence makes s_K strictly decreasing.

For root 487 the first inter-rise link has K=1, with no freedom. Every supporting profile therefore has total height-one count c_1=1+K. A common histogram fixes the last K profile-by-profile. Its filtered range is 2 through 35, and exact arithmetic gives

```math
s_{34}-649=5892294086421405/36028797018963968>0,
\qquad
s_{35}-649=-863105354634339/36028797018963968<0.
```

There is no integer K with s_K=649. Mixing the two sides is forbidden by the common histogram, not by a bound on mixture weights.

For root 703 there is only one plateau, so c_1=K. Its filtered range is 2 through 37, and

```math
s_{15}-937=35475889755296805/576460752303423488>0,
\qquad
s_{16}-937=-30334962165836763/576460752303423488<0.
```

Again strict monotonicity excludes exact attainment at every permitted K. The common histogram prevents interpolation across different lengths.

**Conclusion.** R2 has no return. Together with the independent soundness audit, this establishes LYNX2 LA4's conclusion for every height-one original record/root on (65,41), without using G25 at all. Height-zero's sole source has noninteger root m_mech and is rejected separately. Therefore every frozen R1 record with H<=1 on this row is empty. This is NOT unrestricted row exclusion, and it does not cover a new unbounded row class.

## 3. What this adds and what it does not

The finite theorem remains LYNX2 LA4. The independent proof uses a broader periodic local graph plus the already accepted histogram conservation principle, instead of the original G25 gate. It identifies exactly where the two convex periodic returns fail: the required interpolation changes the record histogram.

This is a direct same-root interaction of periodic return and conservative exchange. The first surviving path even contains a spacing-two rapid return, but leaves only one unresolved corridor. Its rapid link is fixed, so no second corridor can compensate the histogram change. This is an actual application of RR-R48.2, not a new claim that a large conservative graph must mix.

For two or more unresolved corridors, this one-corridor cut does not suffice: histogram exchange can occur, and its allowed combinations must be coupled on the SAME full source. Neither these examples nor BF7 proves that such exchange is always possible or always impossible. Higher heights and larger root-scale classes retain their separate coverage obligations.

**LYNX2 / RAVN2:** accept LA1/LA2 at their exact forward/all-height and terminal-maximum scopes; accept the LA3 outer inclusion and LA4 conclusion through this independent route. The original source's G25 implementation and its precise 73-state certificate are not claimed independently replayed here.

**A/B / ORCA3:** retain the two paths as a minimal periodic-local positive control and their histogram cut as the exact rejection mechanism. Do not label them full R1 survivors. The next meaningful generalization is coupled histogram exchange among multiple unresolved corridors, with the root-pinned transition arrangement retained.
