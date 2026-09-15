# Enlarged Head Rejection And Adjacent-Root Audit

Date: 2026-09-11. Status: analytic review complete; TRA-S113–S119 promoted.

## Received Scope

The user supplied the final GPT return in the phase-minimality round, focused
on the preceding return's numbered coverage and residual-rejection claims.
This is a claim-level integration, not a verbatim transcript. The full
mathematical payload is in
[the results file](../results/tra-head-closure-results.md) and
[work Entry 31](../work/tractable-row-atlas-work-02.md#entry-31-head-rejection-and-adjacent-roots).
No new probe, external model invocation, or strategy reconciliation occurred.

The uniform domain matters: positive coprime rows with $u\ge64$,
$19/12<n/u<65/41$, and $m_{\mathrm{mech}}<2^{75}$. The displayed row
satisfies these conditions using the two supplied integer slope identities
and the existing packet ceiling. The result is not a rejection of the same
head downsets on every positive coprime row without those hypotheses.

## Claim Disposition

| Received claim | Verification and disposition |
|---|---|
| Downset cuts (2), mechanical head (9)–(10) | Correct. The Farey-neighbor determinant is one; an intervening rational has denominator at least 53. Floors through odd index 48 agree, giving cuts 45,47,48 and the required physical bits. S113 preserves this argument. |
| First departure and parity isometry (5)–(8) | Correct. The first legal displacement is one unit at an allowed rise; later one positions cannot create an earlier difference. Odd-denominator rational parity congruence gives the exact mismatch valuation. The negative reference is purely arithmetic. |
| Original 75-bit rejection (11) | Correct. There is one candidate under the supplied root ceiling; its first mismatch is at mechanical one 76. S114.9 retains the short certificate, also identifiable as one case of the larger rejection. |
| Enlarged 73-bit rejection (12)–(16) | Correct. Exactly four coefficients survive the prefix congruence and interval. Two have forbidden first-mismatch orientation; one delays the 49th one beyond its legal deadline; the fourth has only 63 ones by physical prefix length 100, where 64 are necessary. S114 contains all four arguments. |
| Strict-record specialization (3)–(4) | Correct. It rejects the entire enlarged downset and therefore the original downset, with no height, support, plateau, lower-state-window or minimality assumption. This closes the earlier rejection claim in the stated domain. |
| Coverage equivalence and 26 classes (17)–(21) | Correct. The first supported coordinate is at most 45; 46 is not an allowed first rise. The listed 26 zero positions give the first-mismatch valuation classes. They are necessary classes, not occupied populations. S115 records the equivalence between coverage by the now-rejected downset and full-row exclusion. |
| Adjacent progression (22)–(25) | Correct. The residue class modulo $2^{70}$ and exact odd multiplier give 16 possible roots spaced by $2^{71}$. The lower window removes the base candidate only when explicitly assumed. Every candidate still requires the actual mechanical ceiling and legal realization. S116. |
| Three fixed terminal odd positions (26)–(27) | Correct. The suffix congruence leaves one progression index; the next ternary digit makes the entering odd state divisible by three. S117 rederives the absent-lift obstruction directly and covers every permitted middle geometry. |
| Two terminal positions (28)–(30) | Correct necessary conditions. Suffix arithmetic leaves indices 3 and 12. The preceding odd state's integrality and nondivisibility by three give the two height residue pairs. These conditions do not establish occupancy. S118. |
| Conditional minimality and exact neutral move (31)–(35) | Correct. Downward closure and strict root monotonicity prove full minimality for any realized larger root. For a smaller-root parent, the only possible proper zero descendant has the larger root; the existing exact dyadic and ternary-divisor identities fix changed endpoints 46 and $u-3$. S119 expands the one-position argument that forces the first endpoint. |

No mathematical correction to the supplied conclusions was required.
The proof expansion makes the following boundaries explicit:

- $u\ge64$ ensures $n\ge102$, so the 100-bit contradiction stays inside
  the declared word; no unproved extension to multiple laps is needed.
- The short itinerary beginning at 272449 certifies only 21 parities through
  an exact congruence. It is not the candidate's asserted physical state
  or an ancestor that must occur in its integer orbit.
- The modular argument divides a congruence by 64 only after working modulo
  $2^{27}$, leaving exactly $2^{21}$ precision.
- S118 supplies necessary height classes. S119 supplies conditional
  minimality and necessary removal endpoints, not the existence of a legal
  bridge or removal with those data.
- The scope of S114 is wider than the displayed row but narrower than the
  unrestricted positive coprime domain of S98. No global debt closure is
  inferred beyond the new hypotheses.

## Symbol Reconciliation

| Received notation | Retained notation and meaning |
|---|---|
| $\mu$ | Existing $m_{\mathrm{mech}}(n,u)$, the canonical-root ceiling. |
| $V$ | Local declared word $V_{\mathrm{ref}}$, not a reduced ternary power. |
| $d=7153$ | $D_{\mathrm{ref}}=2^{19}-3^{12}=-7153$ is the reference row determinant. Positive 7153 is written explicitly in congruences; the sheet divisor $d$ is not reused. |
| $R=1568693$ | $\rho_{\mathrm{ref}}=\rho(V_{\mathrm{ref}})$, preserving the translation-numerator family rather than the rooted-residue $R$ family. |
| $y_*$ | $x_{\mathrm{ref}}=\rho_{\mathrm{ref}}/D_{\mathrm{ref}}$, an explicitly negative rational reference. |
| $\kappa$ | Local integer coefficient $k$ in $7153x+\rho_{\mathrm{ref}}=k2^b$; it is not a physical carry. |
| $\xi_{75}$, $\eta$, $x_s$ | $x_{75}$, $x_{\mathrm{base}}$, $x^{(i)}$ with local progression index $i$. No repayment-error or sheet-index meaning is introduced. |
| $\mathscr D_c$ | Existing $\operatorname{PrefDown}_c$. |
| $\mathcal J_*$ | Local $\operatorname{FirstDef}_{\mathrm{ref}}$, a set of physical mismatch positions, not a bridge superlevel set. |
| $\mathscr A$ | Local $\operatorname{HeadTail}_2$, with both head and suffix conditions displayed. |
| Entering states $Y,Z,y$ | $X_k^{\mathrm{in}}$ and $X_k^{\mathrm{prev}}$ for the declared $k$-one suffix; no Knight indeterminate or unrelated state variable is reused. |
| $r,s$, $h$, $\Delta$ | Explicit first/last changed odd indices, tail height $h=L_{u-3}$, and existing root difference $\Delta x=x_K-x_L$. |

All new objects are theorem-local. The global symbol registry is unchanged.

## Dependencies, Overlap And Verification

The review used S98's downset definition, S112's neutral-difference divisors,
Packet 14 `MW14.19b` numerator injectivity and `MW14.XRS30.3` displayed ceiling,
and Delta 02 §3.1 (`SP14D2.11`–`.14`) prefix/suffix arithmetic. The absent
zero ternary lift and ordinary parity congruence are existing mechanisms,
not newly promoted foundational theorems. Their concrete reference and
head–tail incompatibilities are the new claims. No external literature
import is added.

Exact direct checks verified the reference word's weight, numerator, rational
fixed point and phase-16 value; both displayed slope differences; all four
73-bit coefficients and the 75-bit candidate; the phase-73 and phase-79
congruences; the modular identity with multiplier 6495; every segment of the
21-bit itinerary; the next-layer base residue and root difference; the
suffix residues and all six tail-height residue classes; and the cardinality
26 of the displayed mismatch set. These checks evaluate supplied finite
identities, not an exploratory search or empirical result.

The proof text also displays the reference prefix-of-length-16 numerator
479207, the residues $3^{47}\equiv43$ and $4187950\equiv46\pmod{64}$,
and the elementary canonical prefix-count derivation. These make the short
certificates independently checkable without reconstructing a large orbit.

## Preserved Remaining Questions

The earlier residual-rejection question is closed for the original head
principal downset, and even for its one-layer enlargement, under the new
common context. Coverage by that rejected downset remains unproved and is
now equivalent to exclusion of the full zero fiber. The 26 first-departure
classes give a different, proved coverage statement; none is asserted
occupied or collectively rejected.

The adjacent two-terminal class retains at most one legal bridge for each
of two specified roots. The larger-root candidate, if realized below the
actual ceiling, is already fully minimal and outside the rejected head
region. A smaller-root candidate has at most the larger-root candidate as
a proper zero descendant, with the exact endpoint constraints already
preserved. The remaining tasks are realization/rejection of those fibers
and, conditionally, existence of the allowed globally coordinated descent.
They are recorded as theory payloads without activating a new strategy,
compute companion, handoff or probe.
