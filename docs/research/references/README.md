# External References

This directory may contain local, ignored copies of papers used for private
verification. Do not commit third-party PDFs to the repository.

Repository documents that rely on an external paper must provide:

1. complete bibliographic data;
2. an exact theorem, equation, section, or page locator for each relied claim;
3. a DOI or stable publisher record; and
4. a lawful online full-text source when available.

## Workspace-Local Source Registers

An active research workspace that uses external literature should maintain a
`references/sources.md` file inside the workspace's references folder. Research
workspace roots remain directory-only containers. It is the authoritative local
bibliography and claim-locator map for that workspace.

The local register must:

1. apply the four requirements above to every source;
2. distinguish a logical import from a verification source or comparison-only
   precedent;
3. map each external claim into local notation and identify the repository
   result that uses or independently reproves it;
4. state the attribution boundary for project-specific constructions; and
5. identify the exact full-text version inspected and the verification date.

A local `sources.md` does not replace citations in a relying results file. The
results file still carries a prominent compact bibliography, status-explicit
imports, and its closing source map. Append-only work ledgers should repair an
older incomplete citation in a new entry rather than rewrite history.

The manuscript attribution ledger records claim-level verification status:
[`../integer-admissibility/manuscript/attribution-ledger.md`](../integer-admissibility/archive/manuscripts/manuscript/attribution-ledger.md).

## Lagarias Rational Cycles

Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$ problem,”
*Acta Arithmetica* **56**(1) (1990), 33–53.

- DOI: [10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53)
- [Publisher record and download](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/56/1/106574/the-set-of-rational-cycles-for-the-3x-1-problem)
- [EuDML record and full text](https://eudml.org/doc/206298)
- Relied locator: Theorem 2.1 and equation (2.1), printed p. 36
- Verification: user-verified by visual inspection of the primary source,
  2026-07-20

## Knight High Cycles

Kevin Knight, “Collatz high cycles do not exist,” *Discrete Mathematics*
**349**(3) (2026), article 114812.

- DOI: [10.1016/j.disc.2025.114812](https://doi.org/10.1016/j.disc.2025.114812)
- [Publisher record](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25004200)
- [Author publication page](https://kevincrawfordknight.github.io/index-old.html)
- Relied locators: Definition 4.1 and §4 for the upper-Christoffel high word;
  Theorem 5.1 and §5 for the reverse-rotation comparison
- Verification: primary-source locators verified, 2026-07-20
- Terminology boundary: “Knight order” and “Knight unit” are attributional
  project terms. The residue permutation, Bézout unit, Laurent character,
  boundary, and repayment constructions are not statements from Knight's
  paper.

## Eliahou Formal-Verification Companion

The repository continues to import Eliahou's published 1993 theorem, not the
formalization below. The following Lean development is an independent
verification companion:

- tangentproofs, `eliahou-collatz-bounds`, inspected at commit
  [`24c01e975c34cc371a4930034535f8b45ad14305`](https://github.com/tangentproofs/eliahou-collatz-bounds/commit/24c01e975c34cc371a4930034535f8b45ad14305),
  2026-09-25.
- Central locators: [`Results.lean`](https://github.com/tangentproofs/eliahou-collatz-bounds/blob/24c01e975c34cc371a4930034535f8b45ad14305/Results.lean)
  and [`Collatz/LinearForm.lean`](https://github.com/tangentproofs/eliahou-collatz-bounds/blob/24c01e975c34cc371a4930034535f8b45ad14305/Collatz/LinearForm.lean),
  especially `results_eliahou_bound_card`, `results_eliahou_theorem_1_1`,
  `eliahou_bound_card`, and `rational_linear_form`.
- Verified scope: for an injectively indexed compressed Collatz cycle whose
  minimum exceeds $2^{40}$, the orbit cardinality has Eliahou's full linear
  form and is at least $17{,}087{,}915$. The development proves positivity of
  the odd-step count and the indexed-length/cardinality bridge.
- Trust-boundary repair: commit
  [`db804ce6`](https://github.com/tangentproofs/eliahou-collatz-bounds/commit/db804ce6)
  replaced the reported `native_decide` uses with proof-producing tactics and
  added the full linear form. The upstream
  [audit issue](https://github.com/tangentproofs/eliahou-collatz-bounds/issues/1)
  remains open, so this is not recorded as a completed independent audit.
- Boundary: the Lean theorem retains the hypothesis that the cycle minimum is
  greater than $2^{40}$; it does not formalize the external verified-basin
  computation needed to remove that hypothesis. No manuscript theorem or
  local result is changed by this companion record.
- Local verification: source inspection found no `sorry`, `admit`, explicit
  `axiom`, or `native_decide` in the Lean files at the inspected commit. A
  local rebuild was not performed because the Lean `lake` executable was not
  installed in the verification environment.

## Exact Certificates for the Eleven-Variable Vasc Inequality

Dakai Guo, Ruichen Qiu, Yichuan Cao, Ruyong Feng, and Xiao-Shan Gao,
“Exact rational certificates and a Lean formalization of the eleven-variable
Vasc inequality,” arXiv:2610.13463v1, 9 October 2026.

- [Stable arXiv record](https://arxiv.org/abs/2610.13463v1)
- [Full text inspected](https://arxiv.org/html/2610.13463v1)
- [Certificate data and Lean project](https://github.com/EonMath/Vasc-n11-cert),
  article-associated commit `1aa3b2c61cdddd85e196948e15ff01b7c2b8db31`.
- Status: comparison-only methodological reference; no theorem is imported
  into the Collatz results or manuscript.
- Relevant locators: §2, Lemma 3 (common-translation and boundary reduction);
  §3.2, Lemma 4 (exact integer congruence and strict diagonal-dominance
  certificate for matrix positivity); §§4–5 (weighted Gram identities and
  positive multipliers); §6.1 (rational reconstruction and exact coefficient
  repair); §7.3 (formal verification trust boundary).
- Potential relevance: exact certificates for joint incompatibility of
  state-window, shared-root, or repair constraints. A Collatz application
  would need a faithful domain encoding and a separate coverage argument;
  the eleven-variable inequality alone supplies no integer-specific exclusion.
- Attribution boundary: the cited certificate constructions belong to this
  paper; no Collatz transfer or new repository result is asserted here.
- Inspection: v1 HTML read on 2026-10-17. The paper reports use of
  `native_decide` and generated native-computation axioms. Certificate replay
  and a local Lean rebuild were not performed.
