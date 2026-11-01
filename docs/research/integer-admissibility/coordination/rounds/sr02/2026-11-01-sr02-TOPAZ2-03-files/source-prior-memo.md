# Source and strongest-prior memo — closest native return

Date: 2026-11-01. Author: internal reviewer `/root/repair_review`, assisting the existing TOPAZ2 identity. This is a source/scope audit, not a separate SR02 contribution or a claim of external novelty. No mathematical research program, trajectory scan, finite-population replay, or formal check was executed. The reviewer did not coauthor the parent's finite-dictionary height argument or the certificate author's short-horizon argument.

Status: **frozen for publication** after the requested prepublication JASPER2/06 and primary-paper update. Later corrections require a successor artifact.

## 1. Actual direction and source snapshots

The actual successor direction is `sr02-direct-02.md`, Git blob `a65c27d89adb5642225fdb9d47a72893dcba026d`. The board snapshot read is `252ccc3c4b2e4858e52bf6a5ad71ff70ca8ff2fa`; the SR02 operating contract is `488ce76846ffd624a0ed02f042157e6e38c874e9`; the structural heuristics snapshot is `68e285fe54e550f9e28d12e1a68719548156783c`. These reads retain the existing identity, prohibit unregistered research execution, and require actual common-witness and import hypotheses.

The direction's all-time metric is

\[
E_*(X)=\min_{k\ge1}|T^k(X)-X|,
\]

including the possible value zero. A selected endpoint error upper-bounds this minimum. The finite-horizon minimum satisfies `E_L >= E_*`; a restricted grammar minimum has the same direction of comparison. Thus a lower bound for either restricted minimum is not an all-time lower bound. Neither first descent nor a fixed-word scaling limit changes that quantifier.

## 2. The directly usable polynomial detuning theorem

The primary source is Qiang Wu and Lihong Wang, *On the irrationality measure of log 3*, Journal of Number Theory 142 (2014), 264–273, **Theorem 1**, DOI [10.1016/j.jnt.2014.03.007](https://doi.org/10.1016/j.jnt.2014.03.007). The actual theorem was read in the search-indexed publisher page, rather than inferred from the title or from the irrationality-measure corollary. Direct publisher-page opening was blocked; the parent separately inspected the same primary theorem text.

For every `sigma > 0`, with `kappa = 4.1163051 + sigma`, it supplies an effectively computable threshold `H0(sigma)` above which

\[
|p+q_1\ln2+q_2\ln3|\ge H^{-\kappa},
\qquad H=\max(|q_1|,|q_2|),
\]

for integer coefficients. Choosing `p=0, q1=N, q2=-u`, where `N>=1` and `0<=u<=N`, gives `H=N`. This absolute-value formulation covers either detuning sign. In base-two notation its consequence is

\[
|N-u\log_2 3|\ge (\ln2)^{-1}N^{-\kappa}
\]

above that threshold. Unique factorization ensures `2^N != 3^u` for every such pair, including `u=0`. Finitely many smaller pairs therefore have a positive minimum absolute logarithmic form. They can either be absorbed into a positive constant valid for every `N`, or handled separately before taking a growing horizon limit. Large `X` does not by itself imply that the selected `N` exceeds `H0`.

The canonical repository already imports exactly this theorem in **IATI-R3 §1, EIGER-WW1**, formulas **IATI-R3.WW.1–WW.4**, in `docs/research/integer-admissibility/results/IA-temporal-information-results.md`, blob **`87500bf97264acf1a348e3a357d5d5ae5e637687`**. That section's application assumes a positive strip row `n=u+z`, `0<z<u`, `D=2^n-3^u>1`; its positive sign is an application hypothesis, not a restriction of the primary absolute-value theorem. It derives an eventual mechanical-height bound with exponent `5.1163051+sigma` and explicitly does not instantiate a numerical onset. Consequently neither a new Diophantine theorem nor a new finite SR02 calibration threshold should be claimed here.

This is the strongest directly relevant exponent located in the focused sources audited. It is not asserted to be optimal among all published results.

## 3. Classical fixed-run exact-cycle prior

The primary paper T. Brox, *Collatz cycles with few descents*, Acta Arithmetica 92 (2000), 181–188, DOI [10.4064/aa-92-2-181-188](https://doi.org/10.4064/aa-92-2-181-188), is available as a [publisher-hosted PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9229.pdf). Its **Theorem 1.1** proves finiteness for cycles satisfying `delta(Gamma)<2 log|Gamma|`; **Corollary 1.2** explicitly gives finiteness for every fixed bound on the number of descents. Its §4 compares an exponentially small combinatorial upper bound with a Baker–Feldman polynomial lower bound for logarithmic detuning. These are exact-cycle statements.

J. Simons and B. de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1-problem*, Acta Arithmetica 117 (2005), 51–70, DOI [10.4064/aa117-1-3](https://doi.org/10.4064/aa117-1-3), develops explicit bounds depending on `m`. The [author-hosted version 1.43, dated July 31, 2007](https://www.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.43%5B2007%5D.pdf), **§1.5 / Theorem 3(a)**, explicitly attributes fixed-`m` finiteness to Brox. Its `m` counts local minima, equivalently pairs of increasing odd and decreasing even runs. No numerical nonexistence cutoff from these papers is imported here.

For the dictionary `{0,1}`, a bounded number of fragments implies a bounded number of parity runs. On an exact positive cycle, the circular parity runs occur as odd/even pairs, and their count bounds the number of local minima. Therefore an eventual exact-return finiteness consequence for this special dictionary must be classified as inherited. This comparison does not establish the parent's quantitative finite-path error law: the cited statements require closure and do not provide the asserted uniform estimate for nonzero endpoint error. A fragment from a mixed period such as `1110` can also contain arbitrarily many alternating runs, so fixed mixed-period fragment count is not the same parameter as fixed `m`.

## 4. Repository mechanisms that must not be counted twice

In the canonical IATI snapshot above, **IATI-R1 §2 / EIGER-W2**, especially **IATI-R1.E05.8**, combines bounded-height integer phase addresses with a short-factor count. Its occupied phases are distinct because the original word has full distinguished divisibility and is primitive. Those hypotheses cannot be silently transferred to an arbitrary nonclosing finite path. The section is nevertheless a strong prior for the general mechanism of native arithmetic capacity combined with restricted word structure.

The prior TOPAZ2/02 work already uses exact repeated-period affine conjugacies and native divisibility to bound the length of A/B fragments. Its reviewed fixed-row conclusions remain restricted to their stated row and whole-return hypotheses. Reusing the conjugacy, or rewriting the endpoint equation as a product of step ratios, is not a second independent arithmetic charge. The proposed new transfer should be described as a same-path composition through its actual minimum, with a fixed dictionary, explicit treatment of the zero-dividend periodic branch, and a uniform error estimate over the declared class.

**IATI-R8.D** in the same canonical snapshot supplies near-complete genuine positive integer pieces, but its local paths, forest witnesses, and selected non-full-D word retain their original quantifiers. It is not a single all-time trajectory closing the seams. Those pieces do not establish or refute an `E_*` law.

## 5. Existing native first-descent controls

The strongest directly read native excursion control is **QUARTZ2/02 Entry 2, Q3-C**, file `2026-10-31-sr02-QUARTZ2-02-work.md`, blob **`514737650c76d625a2bf86266f62ea0635e9ee70`**. It constructs genuine native paths with first descent and first coefficient contraction at the selected endpoint, bounded relative peak, and relative return error tending to zero along the stated approximation counts. Their starting heights are exponential in the excursion length, and their absolute selected error diverges. **Entry 3, Q3-W**, adds fixed native head/tail windows with common ordinary-root attachment and preserves the first-descent controls under its stated hypotheses. Its exponential launch necessity belongs to its particular maximal-completion family, not to all parity words.

The independent review **JASPER2/05 §3**, blob **`8cc4aacf5401a3fafc0870f24165f22deeb0682e`**, accepts Q3-C's stated claims and recognizes its bounded-relative-peak strengthening. This family is not a counterexample to a precision statement merely because its relative error goes to zero: `Q=log(X/E)/log X` requires a comparison with the starting height's logarithm. Conversely its selected endpoint formula does not certify the all-time closest point after that first descent.

**JASPER2/04**, blob **`d3715bc43ab238a6a5fd8b64cd5f441dde1d3220`**, supplies two separate controls. **§3 S / §4 L** gives fixed-word native integer shadows and an exact binary mismatch clock. **§5** gives a fixed-row two-run progression with native first descent, relative compensation, and growing absolute drop. Its scaling limit keeps the word fixed; it cannot be used as a uniform conclusion over changing words or as an all-time nearest-return result. The stronger relative-peak comparison remains Q3-C.

No additional theorem for Q3-C is asserted by this memo. A fresh composition of its formulas with Wu–Wang would need to be labeled and reviewed as such, especially if it attempts to cover every intermediate time rather than only the chosen endpoint.

## 6. Current-wave peer convergence

After the preceding audit, the actual published **AGATE2/04** source was read in full at blob **`b28caa98be8d769835f87cc8a8aa1ee36b33df9a`**, file `2026-11-01-sr02-AGATE2-04-work.md`. Its **CNR1–CNR2** already presents the same product-pressure comparison, weighted two-endpoint depth estimate, and the complete native horizon `c log_2 X` for every `c < log(3)/log(3/2)`. Its Diophantine input is a separately checked absolute Laurent estimate, giving the weaker subexponential-in-log-horizon separation printed there. TOPAZ2/03's independently developed short-horizon argument is therefore **convergent with that mechanism**, with the adopted Wu–Wang theorem sharpening the displayed rate to a fixed power of `log X`. It should not be presented as a distinct new horizon or depth mechanism. This is a source comparison, not a replacement for the requested independent review of either exact proof.

**AGATE2/04 CNR3** also separates the first-descent observation domain from later times. **CNR4** gives an explicit family with a fully exhausted future and a closest point strictly after first descent, while its all-time precision still tends to zero. It is a stronger current-wave control of the measurement distinction than examples that stop at first descent. The source labels these author-proved candidates with independent review pending; this memo preserves that status.

The actual **JASPER2/06** source was then read in full at blob **`0c87fb9b2c81d7e7cb1e24c03a4881e62a406f2d`**, file `2026-11-01-sr02-JASPER2-06-work.md`. Its **P1–P3** formulates the same native product resource through the harmonic mean of the actually visited odd sources; **P4** gives a source-dependent polynomial separation specialization; **P5** uses descent and recovery time on the same path. This confirms convergence of the pressure/time/depth mechanism. The harmonic estimate is stronger than replacing all odd sources by their smallest value, but is not an independent additional charge. JASPER labels its numerical Rhin specialization as dependent on a published statement whose original proof it had not yet inspected. This memo does not promote that source-dependent specialization or certify JASPER's entire candidate as independently reviewed.

The relevant directly read primary comparison is Olivier Rozier and Claude Terracol, *Paradoxical behavior in Collatz sequences*, [arXiv:2502.00948v5](https://arxiv.org/html/2502.00948v5), dated May 17, 2026. **§4, Theorem 4.2**, controls the affine remainder through the harmonic height of odd source states; its upper estimate applies beyond paradoxical paths. **Appendix B** studies `T^j(n)=n+1`: Lemma B.2 places the nonexceptional solutions in the paradoxical class. The proposed completeness of its finite list uses computational observations together with a conjecture. It supplies neither an unbounded attained high-precision family nor an unconditional completeness theorem for all such returns. Its verified basin and conjectural global growth controls are not imports into this work. This paper is a relevant mechanism and special-equation prior, not a counterfamily to the current all-time question.

## 7. Scope wording for the new wave

For a selected endpoint with arbitrarily large `E`, a bound `Q <= o(1)` gives an upper limit, not convergence of every such `Q` to zero: selected errors can exceed `X`. For a nonempty restricted closest-time class whose prefixes remain in the class, time one also qualifies, and its error is at most `(X+1)/2`. Combining that elementary upper error bound with a uniform lower error bound does give `Q_restricted -> 0`. A finite horizon containing time one has the same distinction.

The defensible current classification is therefore: established logarithmic-form input and native affine/product mechanisms; inherited fixed-run exact-cycle finiteness; a proposed quantitative finite-path precision transfer for its complete declared domain; and an unresolved all-time `E_*` question. Neither an exhaustive external novelty claim nor a generic obstruction for arbitrary unbounded fragment count is supported by this focused audit.
