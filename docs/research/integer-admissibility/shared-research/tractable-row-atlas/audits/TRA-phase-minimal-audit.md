# Full Phase-Minimal Counterfamily Audit

Date: 2026-09-11. Status: analytic verification and promotion complete.

## Received Scope And Disposition

Source: the user's pasted GPT theory return, “full phase-minimality permits
almost maximal legal geometry,” reported as the response to the
[latest TRA handoff](../prompts/2026-09-11-TRA-phase-minimality.md).
This is a claim-level review, not a verbatim return snapshot. Its complete
mathematical content is retained in
[TRA-S98–S104](../results/tra-phase-minimal-results.md) and
[work Entry 29](../work/tractable-row-atlas-work-02.md#entry-29-full-phase-minimal-counterfamilies).
The source's “proved” labels were checked against definitions, hypotheses,
and dependencies before promotion. No numerical search was run.

| Received claim | Verification and promotion |
|---|---|
| Downset certificate, equations (1)–(3), (9)–(12) | S98: correct. Fixed physical prefix gives divisibility by a power of two; the numerator span and odd determinant give phase injectivity. Downward closure is what upgrades this to full minimality. All legal descendants, including empty ideals, are covered. |
| Cap geometry and meet retraction, (4)–(6) | S98: correct, including exact area deficit and bottom count. The meet is legal and fixes the downset. Its phase is uncontrolled. |
| Population, (7)–(8), (13) | S99: correct. Expanded the necklace-root argument, zero-indexed one-position convention, legality of concatenation and each binomial deletion ratio. Includes noncoprime suffix counts and the degenerate one-letter suffix. |
| Uniform logarithmic trimming, (14)–(17) | S100: correct with a new external import, now verified at Theorem 1.1 (1.2) of Bugeaud's B′. Constants are effective, but no practical cutoff has been calculated. |
| Near-critical mass and exposure, (18)–(19) | S101: correct for sufficiently large upper-convergent rows. Kept the factor four between numerator loss and normalized mass and the factor eight for the retained bottom cell. The numerator-span certificate is finer than an ordinary mass interval. |
| Cube and Knight plateaus, (20)–(21) | S102: correct. The exceptional rank count includes the first active rise, whose optional bit is fixed to zero. Linear plateau count is distinct from cyclic variation. The small-parameter negative lower bound is allowed to be vacuous. |
| Rational-state window, (22) | S102: correct. Expanded the cyclic arc bound and positivity/gauge derivation for every odd root, then the power-of-two relation for intermediate states. This does not establish integral parity genealogy. |
| Strict-record row, (23)–(24) | S103: correct symbolic specialization. Exact floor inequalities, geometry, cube dimension and plateau value agree. Nonzero phase uses the imported actual-cycle defect floor 92 and a separate coprime primitive-period argument. No determinant primality is assumed or inferred. |
| Unique zero-root candidate, (25) | S104: correct exact compatibility equivalence, not a new rejection theorem. Reuses the canonical prefix-state operator. Zero is at most one phase occupant in the downset, not proved absent throughout it. |
| Uniform geometric nonimplications | Verified for support, height, bottom count, area and linear plateau sublinear bounds; unbounded exposure refutes the ambient no-wrap implication. These do not refute all structural restrictions or zero-restricted neutral-removal hypotheses. |

No mathematical correction to the stated main conclusions was required.
Proof expansion and notation/scope clarification were required before
promotion. In particular, the tall exposed cap and the window-compatible
height-two cube are separate subfamilies: the return does not establish
that every cube member is exposed, or that the tall cap meets the lower
window. The claim of near-maximal ratios concerns support, height, bottom
count and area, not the plateau ratio.

## Symbol Reconciliation

| Received symbol | Retained symbol and type |
|---|---|
| $\mu=\rho_{\rm mech}/D$ | $m_{\mathrm{mech}}(n,u)$, the existing mechanical root ceiling; avoids the parent-phase minimax $\mu(K,J)$ and spectral measures. |
| $Q^{(c)}$ | $L^{\mathrm{cap},c}$, a legal bridge. Do not overload the persistent polynomial/modulus $Q$ family. |
| $\mathscr D_c$ | $\operatorname{PrefDown}_c$, explicitly a theorem-local principal downset, not a determinant. |
| $\tau,b$ | $\tau_c,b_c$, local cut index and physical prefix length. The cut's $c$ is a trim parameter, not a suffix-weight parameter. |
| $U_t,m_t$ | Retained local mechanical zero-prefix count and physical one position. Neither is a sheet power or the mechanical minimax value. |
| $P_c$ | Local word $w(0)[0:b_c]$, equivalent to the canonical prefix operation at length $b_c$, with weight $\tau_c$; not the gap poset. |
| $\pi_c$ | $\operatorname{Ret}_c$, local meet retraction, not the Knight permutation. |
| $\Lambda=n\log2-u\log3$ | $\log\Lambda_{n,u}=(\log2)\varepsilon_{n,u}$; retain the reserved multiplicative expansion $\Lambda_{n,u}=2^n/3^u$. |
| $\varepsilon$, $\log_2 3$ | $\varepsilon_{n,u}$, $\lambda_3$. |
| $H$, $\delta(L)$ | $\operatorname{ht}(L)$, $r_{\mathrm{def}}(L)$; the packet's scalar $\delta(L)$ is an exact alias for the latter. |
| Cube selector $\epsilon_t$ | Local binary entries $k_t$, to avoid confusion with the row separation. |
| $\xi_c$ | Local $x_c=\operatorname{PrefState}_{b_c}(P_c)$; this is a least nonnegative residue, not a centered repayment error. |
| $a$, $E$ | Scalar raw phase $a$ is distinct from the mechanical increments $a_t$. Proper-filter exposure $E(I)$ is distinct from the normalized endpoint coordinate $E_D(I)$. |
| $\sigma,b_{\min},\operatorname{rise},\operatorname{plat}_{\mathrm K},S_+,\omega_t$ | Retained with exact temporal/Knight, linear/cyclic and normalized-mass definitions. |

The new cap/downset/retraction are theorem-local constructions. No global
symbol-registry amendment is needed. The degree called $D$ in Bugeaud's
source is $1$ here and must never be substituted for the row determinant.

## Dependency And Overlap Review

- Packet 14 `MW14.19b`: exact integer numerator/mass injectivity and coarea.
  The new contribution is the large legal principal downset on which a
  familiar dyadic/span argument controls every descendant.
- The existing legal bridge/ideal correspondence supplies the order and
  cell coordinates. Bottom elements are verified directly from
  $\langle u,z\rangle$; no cyclic carry statistic replaces them.
- Existing coprime legal enumeration supplies the ambient count. The
  suffix count does not require coprimality.
- Bugeaud supplies only the effective polynomial separation bound; it
  does not supply any Collatz geometric or minimality theorem. See the
  [source register](../references/sources.md#tra-pm-logarithmic-form-import).
- Delta 03 `SP14D3.7a`–`.7b`: inverse positivity and the exact gauge are
  applied to rational fixed profiles, without an integrality assumption.
- Packet 14 `MW14.XRS30.3`, `MW14.AOP2`: the ceiling and actual positive-cycle
  defect floor are imported only at their stated scope in the displayed-row
  nonzero proof. The latter is not applied to arbitrary rational controls.
- S104 is a specialization of the existing prefix quotient pinning; it is
  retained as an exact boundary, not an independent exclusion mechanism.

## Strategic Payload For Later Reconciliation

The return identifies a verified complex-minimum counterfamily and proposes
examining an explicit phase or boundary hypothesis that distinguishes it.
Preserve the following question: which independently justified zero-necessary
condition restricts these mechanical-prefix downsets beyond their geometry
and rational-state window? A selected terminal class still requires both
coverage of all hypothetical minimal zeros and a separate rejection theorem.
If the stronger condition merely names a special family, preserve that exact
coverage implication; if it only tests numerator membership, preserve the
decoder boundary; if no extra condition is available, the terminal conclusion
is the scoped refutation of the proposed uniform geometric bounds.

This review records the recommendation without activating a new direction,
compute companion, probe, packet revision or manuscript revision. The work
ledger retains the same payload without mirroring program-level debt IDs.
