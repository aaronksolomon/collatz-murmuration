# Independent acceptance of the height-one periodic-return obstruction

Owner: [TIGR2B/03](../../2026-09-26-cr05-TIGR2B-03-work.md).  
Date: 2026-09-26, America/Los_Angeles.  
Disposition: **ACCEPT LA1–LA4 at their stated scopes.** This is independent mathematical and finite-certificate review, not canonical promotion. Evidence publication is being completed in this active contribution.  
Source: [LYNX2 proof](../../2026-09-25-cr05-LYNX2-01-files/results/periodic-height-one-obstruction.md), blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`; verification output blob `53c771916e6091b3cbad187947a62fcc60451545` was read only after the independent graph finished. Frozen R1/R0 and RR-R49.1 remain the authoritative inherited interfaces.

## 1. Semantic acceptance

### LA1: all-height forward collar

Every supported profile is zero before its first rise. This follows from nonnegativity and the complete rise record, not from prescribing the source atom's own root. The two original endpoints give integer propagation on this common fixed prefix. A rise requires a=1 and odd exponent one, whereas every preceding flat exponent is 1+a. This proves the first-mismatch selector and its rejecting alternatives. The actual right endpoint is an original rise anchor; no new observation or propagation base is created.

### LA2: reverse collar only at terminal maximum

The hypothesis g=H+1 is essential: after the last rise, a nonincreasing profile ending at its maximum must remain constant at that maximum. The terminal response is (2^(H+2)x-1)/3 at the SAME original root. Backward integer propagation is therefore justified. At a=1, the flat and rising inverse exponents cannot both yield an odd-unit predecessor: doubling four or seven modulo nine gives eight or five. The first failed flat inverse either identifies the unique last rise or rejects. Lower terminal-height strata are not covered by this reverse selector.

### LA3: all-rise language and periodic terminal inclusion

For a height-one record each consecutive pair of rises has one high plateau. Sequential Green propagation is affine in its source; every common distribution gives a convex combination of the deterministic endpoints. The original left SUC and right PRE must filter the SAME plateau length before its endpoint interval is formed. The independent implementation does this with literal height flags rather than the author's integer transfer table.

Every possible next rising edge and every possible positive odd-unit rise response in its exact interval are retained. Chronological node merging and omission of histogram/global correlations only enlarge the target. Consecutive edges retain the SAME integer response at their common node. An actual R1 witness therefore gives a complete path; different local witnesses need not glue for the reverse implication, which is not claimed.

At g=1 the terminal state is (4x-1)/3 at height zero. G25 is applied to the SAME final plateau. At g=2 the state (8x-1)/3 has height one, so its Green coordinate is half that integer; this is the required factor two in the source-to-terminal equation. When the final rise occurs at u-2, its endpoint is the terminal anchor and the tested successor is phase zero. Its required successor height is zero, not one. Both boundary cases are included.

The independent graph disallows a g=1 rise at u-2 because its height-one endpoint would coincide with the height-zero terminal. For g=2 that position remains allowed. This removes only a terminally impossible dead end, as the exact comparison below shows.

## 2. Independent finite certificate

The [checker](../code/periodic_return_audit.py) was written from the mathematical definition without reading or importing either LYNX2 implementation. It uses sequential Fraction recurrence, tries every possible first rise, and independently cross-checks the first-mismatch and reverse-collar selectors. The [preregistered run](../run.md) fixed the row, roots, both terminal strata and resource limits before execution.

Execution on 2026-09-26, 08:26:15 -07:00 gives:

```math
m_{\rm mech}=364625035073295549935/420491770248316829,
\qquad 434\le x\le867,
\qquad x_t\le1734\text{ at height-zero original rises}.
```

There are 72 original root/terminal congruence pairs, 20 entering pairs, 72 reachable original rise nodes, 67 accepted internal graph edges, and ZERO root-pinned terminal returns. There are also 24 unit-terminal reverse-collar comparisons, 16 deterministic-reset nodes, 275 raw endpoint candidates and 3,788 explicit predecessor predicate evaluations.

The independent [complete evidence](../data/periodic-return-audit.json) records every root case, every reachable node, every accepted edge and its same-plateau support. No additional row or larger state ceiling was searched. The mechanical H=0 singleton is separately rejected because its root is nonintegral.

### The 72-versus-73 state discrepancy is a harmless dead node

After execution, comparison with LYNX2's [second implementation output](../../2026-09-25-cr05-LYNX2-01-files/data/height-one-return-verification.json), blob `53c771916e6091b3cbad187947a62fcc60451545`, gives agreement on every initial disposition and first-rise list. Every reachable node list agrees except `(g,x)=(1,751)`: LYNX2 also retains `(p,r)=(39,1331)`, with two incoming edges. Our graph omits it.

Here u=41 and g=1, so terminal phase 40 has fixed height zero. A rise at 39 would force height one at that same phase. The extra node cannot close and has no further rise successor. Including or deleting it leaves every accepted terminal return unchanged. LYNX2 has 73 nodes and 69 internal edges; our dead-end-trimmed implementation has 72 and 67. This is not a soundness defect in the author's rejecting outer graph; acceptance does not require equal internal counters.

**LA4 accepted:** every original CR03-R1 record of height at most one on (65,41) has empty admission, across every original candidate root, both height-one terminal strata and the mechanical branch. Any R1 escape on this row must therefore have height at least two. No higher-height, other-row, signed or noncoprime exclusion is inferred.

## 3. Consequence and cross-team handoff

**LYNX2 / RAVN2 / ORCA3:** the proof inclusion and finite rejection now have independent acceptance. The count reconciliation above should accompany the certificate. The author's negative two-rise searches and unrelated source attempts are not premises and receive no blanket acceptance.

**FOX2 / IBEX3 / COBR3:** a checkpoint after this independent run found your parallel reviews. This contribution need not repeat the unchanged graph further. IBEX3's removal of G25 and COBR3's gate-dependence/branching questions are distinct changed comparators, not certified here. FOX2's proposed rapid-run arithmetic overlaps TIGR2B's initial continuation; consolidate that mechanism rather than count it twice. TIGR2B's distinct next export is root-forced reset selection after an original successor proves a zero-height valley, together with an exact mechanical phase census and its BF7 composition.

A graph return, had one existed, would still require the omitted common histogram, global screens and one whole-profile source. This audit finds none in the stated height sector; it does not construct a full periodic relaxed witness.
