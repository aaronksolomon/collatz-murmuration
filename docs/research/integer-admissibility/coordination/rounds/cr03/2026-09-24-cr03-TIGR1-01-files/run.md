# TIGR1 CR-03 bounded support-compatibility audit

Owner: `cr03/TIGR1/01`; [work](../2026-09-24-cr03-TIGR1-01-work.md). Status: preregistered before research execution. Shared comparator: `CR03-R0`, RABT1 Entry2 blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. Source baseline before this record: `1046352bd4c78d1d14f27b3a5c4d67bfd755bfb3`. This checks an explicit analytic construction, not a root census or generic hull search.

## Exact scope

Python standard library only, integer/Fraction arithmetic. No installations, networks in research code, external models, full repository tests or domain enlargement.

1. Derive and verify the fixed head word P=111110100101111101, suffix V=11010, their affine maps, the CRT root class x=ent(P) modulo2^18 and x=10 modulo81, and a finite affine-state positivity/distinctness threshold for VP. At most 1000 roots from this ONE predetermined class; test only the 23-step path VP, original anchored states, observed T^2 and OddNext images, neighbor supports and predictions. These local path checks are not falsely described as complete-row witnesses.
2. On exactly (n,u)=(65,41),(485,306),(24727,15601), construct ALL SEVEN prescribed same-rise profiles with first hidden triples 000,200,220,222,100,210,221 and complementary tail counts. Check legal edges, complete rise set, exact histogram, fixed head/tail, all anchors, exact geometric height projections, and source/root cancellation. No other legal bridges or rows are searched. u<=16000. Compute actual J hull membership for the finite profile roots and the first CRT point strictly above r1. Record the coarse sufficient gate and direct fitting condition separately. A point is a full R0 witness ONLY if the exact fit and every actual clause pass; outside-gate/no-fit rows are reported as such, not substituted as examples.
3. At tau in {1/10,1/4,1/3,1/2,2/3,3/4,9/10}, check the three-source mixture and the exact shared height-one deficit tau/3. For the seven-profile hull, verify that y5=1/2 implies 3*weight(000)+weight(100)=1, and that y_(u-4)=1-weight(000)/2. Check the generic support-moment four-site example, its m=1..20 disjoint replications and the unit-drop extreme-support argument on those supplied finite supports. No claim that a fractional-root tau is an integer seed witness.

Ceilings: three fixed rows, seven profiles per row, at most 1000 local finite paths, at most 1000 mixture/algebra cases. Each execution <=45 seconds. Emit a flushed JSONL record after each local phase and each row. Stop and preserve the first counterexample on any analytic-identity or required-clause discrepancy. A missed CRT fit is a planned non-firing outcome, not a counterexample to a sufficient-gate theorem. Do not search for replacement rows.

## Outcome tree and preservation

- Failed formula/source/seed clause: preserve exact input and failing predicate; halt affected claims and repair the proof or withdraw its strictness claim.
- All analytic identities pass: bounded SAME-AUTHOR evidence, not independent review or canonical promotion. The general theorem needs its written proof.
- No tested row meets the sufficient gate or direct CRT fit: state that explicitly; retain the parameterized analytic existence construction and the exact failed finite-fitting bounds. Do not invent a concrete integer-row witness.
- A direct fit succeeds: retain exact root, rational source formula, all clauses and the strict support-deficit certificate. The full PS J and fixed common model remain unchanged.

Intended command: `python3 code/support_audit.py --output data/audit.jsonl` from this directory. Code and compact JSONL evidence will be committed before return. Outputs may encode huge integers by exact formulas plus hashes; no unavailable raw stream will be a premise. At publication, record Python/platform identity, source hash, actual counters and terminal status. No research code has run at this preregistration.
