# MCC Return: Verification And Promotion Audit

Date: 2026-09-11. Status: analytic review complete; TRA-S120–S126 promoted.

This records the additional user-supplied GPT return on MCC, following the
three phase-minimality and head-rejection returns. It is a claim-level
integration, not a verbatim transcript. The proof record is
[the results file](../results/tra-mcc-results.md); the complete condensed
research disposition is in [Entry 32](../work/tractable-row-atlas-work-02.md#entry-32-mcc-audit-and-parent-only-bounds).

## Claim Disposition And Overlap

| Claim | Verified disposition |
|---|---|
| Root increment $4m$ and available rung | OAC-R2 and Packet 14 `MW14.OAC1`–`MW14.CTF1` already give the exact identities. S120 retains the factor four explicitly. Exposure supplies real mass, not divisibility. |
| MCC, no-wrap minima, and finite descent equivalence | Correct; S120 uses the packet's precise MCC quantifier. With independent no-wrap exclusion it is equivalent to full-row exclusion. This is not an unconditional exclusion theorem. |
| First-crossing overshoot and restoration budget | Already OAC-R5 and OAC-R15. The new S121 conclusions are the cofactors anchored at a zero parent, including the maximum cofactor at least $2r_{\mathrm{cross}}-1$. Rank at least two and exclusion of unit carry are explicit. |
| First disagreement within five bits | Correct on the explicitly assumed OAC-R13 strip. S122 combines the seam with rational parity isometry. It rules out itinerary stability from small real error, not every completion mechanism. |
| Fixed-boundary repair congruence | Correct as a necessary condition for full rational roots. S123 derives both prefix and suffix congruences directly, with denominators coprime to six. A target-covariant quotient must not be silently substituted for the full root. Seam restrictions are additional hypotheses. |
| Existing neutral-removal span and rank bounds | Retained as imports, not new results. S112 (and RWZ-R6/R29b) already gives the ordinary-cut span. OAC-R11 assumes an existing comparable integral pair. Its rank is not the rank of a first crossing. |
| Exposed cap adverse control | Uses S98, S107 and S125.5. Same-prefix divisibility excludes every proper neutral removal, independent of its rank. This does not establish growing first-crossing rank. |
| Global clean-window packing | New S124 strengthens the earlier separate-run support floor. All clean starts share at most $k+1$ mechanical block types; integral-state separation permits each type at most once globally. |
| Support-to-mass, exposure and rung | The full-mass inequality is OAC-R17.1, not new. S125 adds the exposure estimate and combines the new support floor with the existing loss/rung identities. The no-wrap criterion needs no basin floor or global cycle-size exclusion. |
| Height-one few-component rejection | New S126. Deletion seams and inserted zeros bound the factor language; integral-state separation rejects the class. No neutral endpoint, minimality or exposure is assumed. |
| Discovery-scale examples | Correct conditional inequalities, not sampled populations. No probe or empirical result is created. |

## Required Qualifications

- The strict exposure estimate requires $\sigma\ge2$. For the cap this means
  $v=u-\tau_c\ge2$. The allowed endpoint $v=1$ is a singleton with $E=0$;
  it would contradict the unqualified strict inequality in the return.
- The near-critical exposure conclusion is an $\Omega(u^2)$ lower bound.
  The stated condition on $\Lambda_{n,u}-1$ supplies no matching upper bound.
- Nonempty support is established before counting cyclic zero components:
  the mechanical empty ideal is not phase zero. The hypothesis $1\le k<u$
  keeps the clean windows within distinct odd-clock vertices.
- Minimal-zero reduction allows choosing an inclusion-minimal witness if a
  zero exists. It does not imply that every surviving zero is minimal.
- The neutral-removal span is measured in the ordinary linear index interval
  at the canonical cut. It does not exclude a short cyclic interval crossing
  that cut, nor imply many removed cells or components.
- The first-crossing/restoration mass inequalities are known imports. Their
  denominator conclusions use the zero parent; a general parent residue
  adds to the child numerator and does not give the same cofactor formula.
- A completion conjecture needs a legally attained carry, not just a carry
  lying in the admitted progression and width. No claim here proves MCC.

## Endpoint Audit

| Imported route | Exact hypothesis retained |
|---|---|
| OAC-R5 first crossing | Exposure gives a crossing; rank at least two bounds its overshoot. It gives no exact neutral endpoint. |
| OAC-R13 binary seam | Restricts masses of removable filters on its stated strip; excludes unit carry without producing another carry. |
| Delta 03 response (`SP14D3.5`–`.7`) | Tests integrality of the response to a supplied legal source. Parent integrality does not produce a second integral source. |
| OAC-R16 defect walk | Starts with an already-existing exact higher-carry filter. Its final zero defect follows from that supplied total mass. |
| OAC-R11 growing rank | Starts with comparable, integral parent and child. Neither first-crossing rank nor existence is a conclusion. |
| OAC-R14 complete-chain skip bound | Assumes the declared chain, including its terminal rung where used. Exposure does not supply the chain. |

The pasted attachment names in the return are provenance aliases, not usable
repository theorem references. Their mathematical imports have been resolved
to [OAC results](../../../descent-completion/order-apery-carry/results/order-apery-carry-results.md),
Packet 14's exact rung/MCC statements, and the retained TRA S98–S112 layer.
No new external literature import is required.

## Symbol Reconciliation

| Received symbol | Retained symbol |
|---|---|
| $\mu$, scalar $U$ | $m_{\mathrm{mech}}(n,u)$ and its explicit floor; $U_t$ remains the mechanical profile. |
| $\Lambda$ | Existing $\Lambda_{n,u}=2^n/3^u$, distinct from the logarithmic gap in earlier returns. |
| $R_L$ | $\operatorname{RootWidth}_L$; $m$ remains a mass carry, so the root increment is $4m$. |
| $\mathcal N$ | Explicit bridge predicate $\operatorname{NoWrap}(I(L))$, avoiding comparison of bridge minima with a set of ideals. |
| Crossing $r$, exact-carry $k$ | $r_{\mathrm{cross}}$ and, in the ledger, $k_{\mathrm{neu}}$. Neither rank is transferred to the other. |
| Child ideal $K$ | Bridge $K$ with $I(K)=I(L)\setminus F$. |
| Restoration $d_i$ | $e_i^{\mathrm{rest}}$, a local positive error, not the sheet divisor $d$. |
| Suffix $q$, cofactor $q$ | $k_{\mathrm{tail}}$ and $\operatorname{Cof}_D(w)$, respectively. |
| Repair $Q=M/4$ | $M_{\mathrm{carry}}=2^{p-2}3^{k_{\mathrm{tail}}}$. |
| Support floor $Q_k$ | $\operatorname{SuppFloor}_k$. |
| Cap $Q^{(c)}$, $\mathscr D_c$ | Existing $L^{\mathrm{cap},c}$ and $\operatorname{PrefDown}_c$. |
| $G$, $j(I)$ | Imported OAC positive residue representative and rung; $G$ is not the Green operator. |

New notation is theorem-local; no canonical glossary change is required.
Review checked algebra, strict endpoints, rank and integrality hypotheses,
and the deletion/insertion proof of the height-one factor bound. The finite
scale constants are direct substitutions, not a search. No full test suite,
probe, external model run, directions update, packet rebuild or manuscript
change accompanies this promotion.
