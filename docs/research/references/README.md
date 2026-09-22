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
