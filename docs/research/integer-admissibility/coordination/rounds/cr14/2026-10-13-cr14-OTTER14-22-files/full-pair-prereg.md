# OTTER14/22 — complete nonsingular singleton-pair predicate

Preregistered 2026-10-13, same identity, source snapshot and resource boundary as run.md. This is the broader successor to the executed restricted q_t in {1,2} contraction selector; no new word length, modulus or trajectory domain is introduced.

## Previous outcome

The four double-avoidance radii were E0+E1 1.65289165028107 (certified 27/16); E0+C1 1.766869688308348, C0+E1 1.8097560609436119, C0+C1 1.8246204626741638 (no tested certificate below 7/4). Thus the restricted-pair entropy argument does not establish simultaneous 2/3/5 selection.

## Changed predicate, fixed finite domain

Retain the same 20-state graph and the two complementary following-pattern branches: E0=211 with C0=122; E1=212 with C1=121. Permit q in {1,2,4} at both singleton phases; these are exactly the residues with nonzero start and output. For these residues the prime-5 two-scalar Jacobian is nonzero for every E/C pair EXCEPT expanding q in {1,2} with contracting q=4. In particular q=4 at BOTH phases is admissible and was needlessly discarded by the earlier selector.

For each following-pattern branch i, absence of an admissible pair is covered by exactly three maximal classes: (A) no E_i at any of {1,2,4}; (B) no C_i at any of {1,2,4}; (C) no E_i at q=4 AND no C_i at q in {1,2}. Take the nine combinations of these three classes for branches 0 and 1. Construct exactly nine transition-avoidance matrices. This is a complete logical expansion of the actual nonsingularity predicate on the chosen unit-endpoint domain, not an assumption that a narrower pairing suffices.

## Execution and proof test

`python prime5_full_pairs.py`; Python 3 and installed NumPy for discovery, fractions for exact proof certificates. At most nine 20x20 matrices, and the same six rational lambda candidates 27/16,17/10,55/32,87/50,349/200,1749/1000. Accept only strictly positive rational v with Av<=lambda*v and lambda<7/4, verified exactly. Preserve every matrix, numerical radius and exact accepted certificate or failure in full_pairs.json. No additional search beyond those nine predicates; no Lean, internet, installations, external models or paid jobs.

## Decision

If all nine avoidances have certified rate below 7/4, prove a nonempty original-word supply of compatible nonsingular pairs using the R2 population bound. Address bounded root/overlap exclusions and the ordinary outgoing state domain explicitly. If any avoidance lacks a certificate, retain that logical class and do not assert the full selection theorem. In either case preserve the new-prime-versus-global-integrality distinction and row/cap transfer debt. A numerical radius alone is not a theorem.

Status: NOT RUN at publication.
