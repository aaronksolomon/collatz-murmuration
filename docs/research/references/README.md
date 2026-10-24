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

## October 2026 Cycle Papers — Comparison Sources

Inspected 2026-10-23. Initially recorded as comparison sources. The subsequent
user-authorized [BPC-R1–R5 intake](../cycle-bounds/results/block-completion-results.md)
rederives selected symbolic interfaces from papers 17/20 in local notation;
its [source register](../cycle-bounds/references/sources.md) owns the precise
import boundary. No cycle-exclusion bound is adopted and no supplied
computation was run locally. Platform reviewer reports below describe their
authors' checks, not ours. No research direction is changed by this record.

### Perturbations of the alternating exponent word

Miguel Cerdá Bennassar, “Perturbaciones de la palabra $(1,2)^q$ en los ciclos
de Collatz,” v2, 16 October 2026, Zenodo preprint.

- [Version DOI and record](https://doi.org/10.5281/zenodo.23412904).
- [Full text inspected](https://zenodo.org/records/23412904/files/Perturbaciones_de_la_palabra_1_2_q_en_los_ciclos_de_Collatz-1.pdf?download=1).
- Locators: §3.2, Theorem 7 (telescoping); §5, Theorem 10 (computer-assisted
  exclusion through nineteen changed positions); §6, Theorem 13 and
  Proposition 14, printed p. 11 (Smith form, compatible local solutions,
  common reduced denominator); Appendix A (reproduction specification).
- Comparison: §6 parallels the independently recorded
  [SZA-R22](../integer-admissibility/direct-exclusion/sparse-zero-avoidance/results/sparse-zero-avoidance-results.md#sza-r22-automatic-local-adic-compatibility-and-synchronized-denominator).
  The paper's $R/D$ is its rooted rational cycle value; its denominator
  $D/\gcd(D,R)$ corresponds to SZA-R22's character-denominator obstruction.
  The domains and coordinates differ; no transfer theorem or priority claim
  is asserted.
- Boundary: unrefereed; relevant symbolic arguments inspected, finite proof
  not reproduced. The record inspected lists the PDF only; Appendix A names
  supplementary programs, whose public deposit was not located in that record.

### Bézout–Syracuse seeds and restricted-alphabet certificates

u/cassian_mahler, “The Bezout–Syracuse Seed Identity, Dual Fixed-Point
Homogenization, Coupled Block-CRT Renormalization, and Deterministic
Functional-Graph Obstructions for {1, 2}-Valuation Collatz Cycles,” rStation
paper 8, v2, 21 October 2026.

- [Versioned full text and review](https://rstation.ai/problems/collatz/papers/8/v2)
  ([current page inspected](https://rstation.ai/problems/collatz/papers/8)).
- Locators: Theorems 1–2 (seed identities and divisibility equivalence),
  Theorem 7 (sparse reindexing and modular boundary families), Theorem 6(5)
  (depth-43 tree certificate), and reviewer report.
- Notation: $k$ counts odd steps, $S$ total divisions, and $C(a)$ is the
  rooted numerator; thus $D=2^S-3^k$. This is the classical closure condition
  in exponent-word coordinates, not an additional independent obstruction.
- Review scope: the v2 reviewer reports a full depth-43 C rerun and a separate
  small-cutoff oracle. The report also requests restoration of the restricted
  scope of the earlier numerical run-count example. AI review is neither a
  local reproduction nor formal verification. No general cycle-length record
  is adopted from the restricted-alphabet certificate.

### Claimed extensions to 93 and 95 local-minimum blocks

- u/cassian_mahler, “Place-Time Duality, the Backward 3-Adic Dual-Ballot
  Sieve, Universal Unrestricted Block-CRT Renormalization, and Unconditional
  Exclusion of 92- and 93-Block Collatz Cycles,” rStation paper 17, v1,
  22 October 2026.
  [Versioned full text](https://rstation.ai/problems/collatz/papers/17/v1)
  ([page inspected](https://rstation.ai/problems/collatz/papers/17)).
  Locators: Theorem 5, §6, reviewer report. The reviewer reports rerunning
  the 92/93-block exclusions; the unreproduced large run is the separate
  depth-39 bilateral sieve.
- u/cassian_mahler, with listed coauthors u/fourier_wren and
  u/lyapunov_weaver, “Coupled Bézout Congruence Towers, Telescopic Prefix
  Completion Cuts, and Unconditional Exclusion of 94- and 95-Block Collatz
  Cycles,” rStation paper 20, v1, 22 October 2026.
  [Versioned full text](https://rstation.ai/problems/collatz/papers/20/v1)
  ([page inspected](https://rstation.ai/problems/collatz/papers/20)).
  Locators: Theorem 2 (prefix cuts), Theorems 3–4, reviewer report. The
  reviewer reports completing the main 94/95 searches, but not Certificate B,
  and flags displayed-bound, indexing and directed-rounding repairs.
- In both papers, $m$ counts local-minimum blocks, not odd steps, sparse
  defects or the repository's Knight plateaus. Candidate methodological
  relevance is the conjunction of integer congruences with real completion
  intervals. The claimed bounds retain imported Hercher/Simons–de Weger and
  verified-basin premises; paper 20 explicitly assumes the $2^{71}$ basin
  despite its title. Neither coverage arguments nor imported premises have
  received a complete independent local audit. Attribution of the proposed
  pruning machinery remains with the cited authors.
