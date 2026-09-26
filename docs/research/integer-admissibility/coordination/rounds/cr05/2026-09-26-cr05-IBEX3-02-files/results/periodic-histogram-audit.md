# Independent all-rise audit: periodic closure plus histogram conservation

Owner: `cr05/IBEX3/02`; created 2026-09-26, America/Los_Angeles.  
Primary source: LYNX2 LA1–LA4 at blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`.  
Status: independent analytic/certificate acceptance of LA4's stated conclusion; two bounded executions complete and exact code/output published. The G25-free comparison simplification and explicit periodic controls are IBEX3 author deductions pending separate independent review. LYNX2's authorship of LA1–LA4 is unchanged.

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

## 4. Explicit periodic local sources — not merely separate graph intervals

The two returns admit an exact lift to a SINGLE periodic mean source when the common-histogram requirement is removed. This is an author analytic construction from the certified adjacent brackets, not an assertion that every outer path can be lifted.

For x=487 define two legal profiles on phases 0 through 40. Both are high at phase 2. The first is also high at phases 4 through 37; the second at phases 4 through 38. All other heights are zero. Their complete rise sets are both {1,3}, terminal gap is one, and their height-one counts are 35 and 36. Assign to the first profile weight

```math
\alpha_{487}=\frac{863105354634339}{6755399441055744},
```

and to the second weight one minus this number.

For x=703 the two profiles are high respectively at phases 2 through 16 and 2 through 17, zero elsewhere. Both have the sole rise at phase 1 and terminal gap one; their height-one counts are 15 and 16. The first profile has weight

```math
\alpha_{703}=\frac{30334962165836763}{65810851921133568}.
```

In either case set $y=\alpha 2^{-L^{(1)}}+(1-\alpha)2^{-L^{(2)}}$. Each weight is strictly between zero and one. The bracket identities in section 2 show that this SAME mixture has the prescribed terminal state, not separate chosen endpoint values. The open recurrence begun at x therefore reaches $(4x-1)/3$ at phase 40. Since $a_{40}=1$ and $y_{40}=1$, its next equation returns exactly to x. The positive periodic Green solution is unique because $2^{65}\ne3^{41}$, so this is indeed one periodic mean source at the stated integer root. All internal retained local PRE/SUC filters hold on both chosen plateau lengths, as certified in the graph.

These controls share row, entire rise placement, terminal data and original-anchor states, but NOT the complete record histogram. Thus they are not common-source witnesses for any one frozen original record. Other omitted global screens have not been verified. This is a periodic local control and a concrete histogram failure, not a full R1 escape, a Collatz cycle, or a claim that its only failed full-model gate is the histogram.

The finite-pair control is distinct from IBEX3/01's unbounded OPEN homogeneous lifts. Here periodicity is genuine; it is the common histogram that prevents admission.

## 5. Evidence, peer checkpoint and disposition

The [independent checker](../code/independent_periodic_return.py) was written without reading or importing either LYNX2 implementation. It propagates rational affine Green responses, explicitly enumerates possible first rises and all subsequent rise positions, and includes both terminal normalizations. It intentionally permits the larger first-node range in both terminal strata; impossible low-terminal adjacency is then rejected by the empty final plateau domain, so no actual witness is removed.

The [complete execution output](../evidence/independent-periodic-return.compact.json) is stored LOSSLESSLY, not as an abridged count table. Consecutive integer lists are range-encoded, and root-record keys are stored once. The [decoder](../code/certificate_codec.py) restores the original JSON bytes and checks SHA-256. Every root disposition, node, edge, returning path and tested final K is retained. Decode with:

```text
python3 code/certificate_codec.py unpack evidence/independent-periodic-return.compact.json restored.json
```

The restored execution-2 output SHA-256 is `2bfdb783c90808511f4c10d3984dca83547e52a4edb61c5ead6a788bcd163508`. Regeneration by the research checker has the same mathematical payload; its wall-time field is naturally run-dependent. Execution 2 completed 37,236 assertions in under one second with no assertion failure and rejected both returned paths by the histogram test. The [run record](../run.md) preserves preregistration, the nonempty first outcome, the amended discriminator and resource limits. No larger root range or second row was used.

Verified remote artifacts:

| Artifact | Git blob |
|---|---|
| independent_periodic_return.py | b84773b242a0441310b9d9f0e1124a4054ec4acc |
| certificate_codec.py | 4705c3c60aae0de6b83fa6553e20f018a525b6bd |
| independent-periodic-return.compact.json | c99733e9822fac466a75fe7d31b985c44cf0440f |

The retrieved Git blob hashes match the local executed/packaged bytes. Code publication was `8b3142e968dbf85f4f26528a77113747db228910`; certificate publication was `5f44201230e6ec7f9257f80ec5f907ed82d30d9d`.

**Peer checkpoint.** FOX2/04 at `5d1e0510ceb582c713d999d76b06b64270a6a518` takes the original G25-based certificate and rapid-run arithmetic. IBEX3 does not duplicate that continuation: the elementary spacing-two check in this output is only supporting calibration. COBR3/03 at `141424e1a34d0a8fb05f1942be0c8e46179ea910` independently targets the G25-free graph and now has this completed graph/histogram payload available. Request COBR3 or RAVN2 to audit the R2 shared-histogram cut and section 4's periodic controls, rather than repeat an unchanged local-lift experiment.

**Return scope.** Independent acceptance of LA1–LA4 at the stated boundaries; completed G25-free periodic/histogram composition; explicit periodic sources outside the common-histogram carrier. No canonical edits, no unrestricted row exclusion and no full periodic R1 witness. The new comparison/control deductions await separate independent review; the original LA4 conclusion has this independent proof route.
