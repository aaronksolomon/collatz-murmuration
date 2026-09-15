# TRA Literature Comparison Sources

Date: 2026-09-10. Comparison and attribution only; no external theorem is
used in TRA-S97. This register follows the repository reference standard.
The bridge-phase return's novelty assessment remains provisional. The
source register lives in a purpose-specific subdirectory under the current
workspace layout rule.

## Classical parity-cycle framework

Corrado Böhm and Giovanna Sontacchi, “On the Existence of Cycles of Given
Length in Integer Sequences Like $x_{n+1}=x_n/2$ If $x_n$ Even, and
$x_{n+1}=3x_n+1$ Otherwise,” *Atti Accad. Naz. Lincei Rend.* **64**(3)
(1978), 260–264. [Primary archive record](https://eudml.org/doc/290184).
Bibliography agrees with the manuscript's reference file. The archive
returned HTTP 403 on 2026-09-10; no full-text theorem locator was newly
verified. Historical attribution only, not a new logical import.

For the exact rational-cycle formula, the existing repository verification
is Jeffrey C. Lagarias, “The set of rational cycles for the $3x+1$
problem,” *Acta Arithmetica* **56**(1) (1990), 33–53,
[DOI 10.4064/aa-56-1-33-53](https://doi.org/10.4064/aa-56-1-33-53),
[full-text archive](https://eudml.org/doc/206298), Theorem 2.1 and equation
(2.1), p. 36. See the [existing verification record](../../../../references/README.md).
That record reports primary-source visual verification on 2026-07-20;
it is not a fresh full-paper audit here. Local translation: prescribed
parity words determine the rational fixed value $\rho(w)/D$.

## Christoffel comparisons

Kevin Knight, “Collatz high cycles do not exist,” *Discrete Mathematics*
**349**(3) (2026), 114812,
[DOI 10.1016/j.disc.2025.114812](https://doi.org/10.1016/j.disc.2025.114812).
Definition 4.1 and §4 specify the upper-Christoffel high word; Theorem 5.1
and §5 give the reverse-rotation comparison. The same existing verification
record reports primary-source checking on 2026-07-20. Publisher full text
returned HTTP 403 on 2026-09-10; those locators are inherited, not newly
reverified. [Author publication page](https://kevincrawfordknight.github.io/index-old.html).
The project's Knight permutation, boundary and full-phase construction
are not thereby attributed to this paper.

Carlos Fernández and Santiago Ibáñez, “Christoffel words as extremal
structures in Collatz dynamics,” arXiv:2607.24844v1 (24 July 2026),
[DOI 10.48550/arXiv.2607.24844](https://doi.org/10.48550/arXiv.2607.24844),
[version and full text](https://arxiv.org/abs/2607.24844v1).
Inspected 2026-09-10: arXiv abstract and version metadata, not the proof.
The abstract states uniqueness up to rotation of the Christoffel maximizer
of the rotation-minimum functional at fixed length and weight. The
manuscript records Theorem 7.3 as the theorem locator. Comparison only;
this does not establish a DistinctScore extremality theorem or novelty
of any TRA statement.

## Semimodule and path antecedents

Julio José Moyano-Fernández and Jan Uliczka, “Lattice Paths with Given
Number of Turns and Semimodules over Numerical Semigroups,” *Semigroup
Forum* **88**(3) (2014), 631–646,
[DOI 10.1007/s00233-013-9559-7](https://doi.org/10.1007/s00233-013-9559-7),
[full text, arXiv:1209.4797v4](https://arxiv.org/abs/1209.4797v4).
The [SDP source audit](../../../descent-completion/signed-descent-polygon/references/sources.md#sdp-s4-semimodules-lattice-paths-and-generator-counts)
records inspection of v4 on 2026-08-01: Lemma 3.4, p. 4, gives the
lean-set/path correspondence; Proposition 3.5 and Theorems 3.6–3.7,
pp. 6–7, give canonical rotation and enumeration. Rechecked that audit,
not the full paper, on 2026-09-10. These ambient combinatorial antecedents
must be included in a future novelty review. No priority claim for the
whole lattice/semimodule framework follows from a limited Collatz search.

## TRA-PM Logarithmic-Form Import

Added and verified 2026-09-11. **Logical import for TRA-S100**, unlike the
comparison-only sources above.

Yann Bugeaud, “B′,” arXiv:2209.00275v1 [math.NT], 1 September 2022.
[Stable record / DOI](https://doi.org/10.48550/arXiv.2209.00275),
[versioned full text](https://arxiv.org/pdf/2209.00275v1).
Relied locator: Theorem 1.1, equation (1.2), printed p. 2. Inspected the
primary PDF theorem text on 2026-09-11; no audit of the underlying
logarithmic-form proofs is claimed.

The specialization uses two algebraic numbers $2,3$, rational field degree
one, and integer coefficients $(n,-u)$; the source's coefficient maximum
is $\max(3,n,u)\le2u$ in the present domain. Unique factorization gives
nonvanishing. With fixed heights the conclusion is an absolute effective
power lower bound for $|n\log2-u\log3|$. The source's field-degree symbol
$D$ is unrelated to the Collatz determinant. Only this classical estimate
is imported; S100's mechanical-ceiling translation and S98's phase-minimal
principal downsets are derived locally. No sharp constant or priority
claim is asserted.

See [TRA-S100](../results/tra-phase-minimal-results.md#tra-s100--uniform-logarithmic-trimming)
and the [claim audit](../audits/TRA-phase-minimal-audit.md).
