# SP15 selection review

Date: 2026-09-15; updated 2026-09-18. Construction selection review.
GC-R6a was excluded from DX-03. The user subsequently authorized excluding
single-row numerical bounds and tiny-row counterexamples without an established
larger-row mechanism from the DC compression draft. Revision 03 is preserved.
Applied DC-04 selections are recorded below and in the
[compression audit](SP15-compression-audit.md). This is not a research queue.

## Selection test

A finite statement can refute a universal implication or discharge a necessary
proof obligation regardless of its size. Conversely, exact arithmetic alone
need not justify packet space. Assess the retained mathematical contribution,
its domain and downstream use, then seek a uniform statement or stronger bound.
For counterexample selection, the user requires rows of order $10^2$–$10^3$
or an established mechanism extending to larger rows. This is a packet
selection rule, not a hypothesis restricting the source theorems. “Underpowered” concerns the
intended cycle-exclusion use, not the validity of a counterexample.

| Input | Contribution and scope | Assessment / replacement | Disposition |
|---|---|---|---|
| GC-R6a.1, DX | Strict rational singleton relaxation gap on $(n,u)=(13,8)$; no integer zero or high-complexity survivor. | Valid witness against exactness of this relaxation, but underpowered for the intended cycle-scale use. Retain GC-R6's exact general geometry. New GC-R6b bounds relative excess uniformly by $1/(12q-6)$; GC-R7 solves legal height-one placement at any support size. Neither new result asserts that a strict gap persists on large rows. | **Excluded from DX-03 by user decision**; qualified local illustration retained. General strict-gap criterion retained; the explicit existence witness is not claimed losslessly subsumed by an upper bound. |
| TFT-R19 finite $(22,13,9)$ specialization, CC | Concrete bottom-singleton spectrum / gap calibration. | Candidate to omit numerical specialization if general TFT-R19.1 and TFT-R20 preserve every used consequence. Check finite partition/tree-gap references before removal. Retain uniform spectrum theorem. | Candidate; retained. |
| OAC-R17.5, DC | Rung floor evaluated on one large row. | Retain R17.1–R17.4, including the uniform closest-row floor. | **Excluded from DC-04 by user selection**; source and DC-03 preserved. |
| OAC-R22, DC | First surviving large-row calibration; exposure does not make its generator bound fire. | Retain general OAC-R19 criteria. The omitted finite non-firing conclusion is not claimed subsumed. | **Excluded from DC-04 by user selection**; source and DC-03 preserved. |
| OAC-R23.2, DC | Two-run cutoff evaluated on a particular very large row. | Retain R23.1/.3/.4 and their hypotheses. The exact finite cutoff is omitted, not declared obsolete. | **Excluded from DC-04 by user selection**; source and DC-03 preserved. |
| TRA-S103, SR | Strict-record-row specialization and finite threshold calibration. | Check dependence on the row's mechanical ceiling and support floor before omitting. General S98–S102/S104 do not license deleting distinct row hypotheses. Potentially retain the reusable bound and omit only arithmetic illustration. | Candidate; retained. |
| RR-R12 / SP14D3.7n, DC | Counterexample to coarse root-box dominance on n=13. | Valid finite witness, but no established larger-row extension was located in source results or dependency audits. Retain RR-R1–R11 without asserting coarse-box dominance. | **Excluded from DC-04 under the user scale rule**; source and DC-03 preserved. |
| OAC-R21 / SP14D3.18, DC | Ambient legal exposure fails the bottom-only neutral condition on n=13. | No established larger-row extension was located. OAC-R20 is a uniform abstract antichain family, not a Collatz-legal extension of this witness. | **Excluded from DC-04 under the user scale rule**, including both packet occurrences; source and DC-03 preserved. |
| TFT-R17.5–7, CC | Four-cell antichain separates partition certificates from tree certificates. | Abstract method-class counterexample, not a low-$n$ cycle probe. Protects a genuine distinction in the theorem interface. | Recommend retaining. |
| TRA-S64, SR | Explicit late-success witness beyond a proposed finite cutoff. | Exact witness refutes that cutoff; no infinite-family conclusion follows. Preserve the witness or an independently sufficient replacement. | Recommend retaining. |
| TRA-S46, SR | Finite certificate used in a named family closure. | Proof-critical finite obligations qualify even when routine numerical examples do not. | Recommend retaining. |

## GC replacement and limits

[GC source statements and derivations](../../direct-exclusion/geometric-complexity/results/GC-response-results.md)
contain GC-R6b and GC-R7. Both use the positive coprime legal-bridge domain.
With $p=|F|$ fixed, GC-R6b gives a relative singleton relaxation excess
$O(n^{-1})$. This proves a shrinking upper bound, not large-row strictness
or exclusion. GC-R7 handles every support cardinality at height at most one;
its optimum remains over legal rational states, with only a necessary floor
bound on the integer-zero subfamily. Higher heights and integer compatibility
are outside the result.

The result index retains GC-R6, adds R6b/R7, and no longer indexes R6a as an
independent result. Its original work-ledger entry and earlier packet drafts
remain unchanged. The new work entry records the qualification and selection.
