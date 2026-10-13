# Independent bounded status review — ASH22 IMDUAL and WILLOW09 HF13

## Scope, source identity and independence

This is a read-only mathematical review by MAPLE04's native independent analytic helper, for the maintainer-authorized MAPLE04 lead. The reviewer did not author either object, does not claim a reserved FR04 identity, and has not edited either source or any shared repository record. This receipt is a scratch artifact for the lead's disposition. No numerical research, enumeration, replay, Lean execution or external mathematical search was performed.

Both complete primary files were read at main commit `7e034eaf2e56ba8d33f69682771e254fdbd56780`:

| Object | Exact repository path | Authoritative remote blob |
|---|---|---|
| ASH04-IMDUAL/r1 | `docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-ASH04-22-work.md` | `12f2046c5e29b721bd7dc01e5c6b7f09331714ee` |
| WILLOW04-HF13/r1 | `docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-WILLOW04-09-work.md` | `441c0ec398d0a8dbda29119f01e7bdf9b97cf2c8` |

The bounded remit was these two new files. Previously accepted source facts are reused at their existing exact scopes, including GNP5/6, ELM-B1.9, the noncut-subpopulation BIRCH-G12 upper, ASPEN-LCLOCK and WILLOW-CHNEAR. This receipt independently checks the new LP characterization and HF13's joins, boundaries and fixed arithmetic. It is not a blanket re-review of WILLOW09's older-result catalog or an independent execution of any upstream certificate.

**Disposition: accept ASH ID.1–ID.2 as exact conditional certification infrastructure; accept WILLOW HF13.1–HF13.9 as a scoped derived necessary-source alternative and its conditional matching corollary. Neither establishes a numerical occupied upper or an exclusion. There is no blocking defect in either new mathematical claim.**

## 1. ASH22: exact result and independent check

Fix one root, one head and one selected length, and a finite candidate edge set \(\mathcal E\). An edge has its fixed later canonical weight \(\omega_e\ge0\), with closed phase interval \(I_e=[a_e,b_e]\cap\mathbb Z\subseteq\{0,\ldots,u-1\}\). The declared outer matching permits exactly collections whose closed intervals are pairwise disjoint, without additional global compatibility constraints between different edges. The claimed identity is

\[
\max_{\substack{J\subseteq\mathcal E\\ I_e\cap I_f=\varnothing\ (e\ne f)}}
\sum_{e\in J}\omega_e
=
\min_{\substack{\mu_j\ge0\\\sum_{j\in I_e}\mu_j\ge\omega_e\ (e\in\mathcal E)}}
\sum_{j=0}^{u-1}\mu_j.
\]

**Accept.** The phase-by-edge incidence matrix has consecutive ones in each column. For an arbitrary subset of rows, alternating signs in increasing phase order make every interval column's selected entries a consecutive block, whose signed sum is \(0\) or \(\pm1\). This verifies the signed-row total-unimodularity criterion. Appending the nonnegativity constraints preserves integrality of the polytope \(y\ge0,Ay\le1\). Every column is nonempty, so each \(y_e\le1\); the polytope is bounded, and its integer points are precisely the permitted 0/1 interval collections. Finite LP duality therefore gives the displayed equality for the actual supplied real weights. Alternative candidate states with identical phase intervals give duplicate columns and remain mutually exclusive, as required.

For the empty edge set, both values are zero with \(\mu=0\). ASH's illustrative dual-feasible choice \(\mu_j=\max_e\omega_e\) should be read for nonempty \(\mathcal E\); this trivial empty-case convention does not affect the theorem.

The exact extra content beyond GNP5 and MAPLE04/07 is the **converse**: an upper on this finite interval relaxation has an equally small nonnegative phase-charge certificate. The sufficient direction was already present. The proof supplies no candidate inventory, target-coverage theorem, numerical optimum or low-total charge. It does not make false-positive outer edges harmless: they can raise both optima equally.

The identity does not characterize endpoint-only graph matchings, global common-orbit collections, or collections with extra nonlocal compatibility/resource restrictions. It remains a valid upper relaxation if a more restrictive genuine model is covered, but equality for that more restrictive model would need another argument. Closed endpoints matter: intervals meeting at a phase cannot be selected together.

**Recommendation:** retain/absorb as a short supporting lemma for the already selected GNP weighted-capacity objective. The author's proposed disposition is appropriate: no separate major FR04 or general IA result, no Collatz novelty claim, and no change in the occupied-upper frontier.

## 2. WILLOW09 HF13: exact same-source join

Fix the one genuine-cycle hypothesis, its one original selected \(1\le\ell\le44\), and the actual exponent-34 head \(1\le k\le34\). The accepted original hard union \(\mathcal H_\ell\) has weight \(>39975191/1088\). Define the single restriction

\[
\mathcal H_\ell^{13}=\mathcal H_\ell\cap\{P_s>38\}.
\]

**HF13.1–HF13.4: accept.** The pointwise bound \(P_s\le s/3\) gives \(s>114\), hence \(s>k+54\), since \(k+54\le88\). Thus the literal incoming54 starts after the actual head. It also removes source-oriented cell-cut indices \(0,\ldots,54\); the remaining cut index \(u-1\) cannot be a reset source. The set is therefore noncut on this fixed root. The clock-prefix estimate, including one boundary source, loses strictly less than \(3\cdot38+1=115\). No separate head-age or cut deletion is required.

ASPEN-LCLOCK's \(m=4\) cutoff is exactly \(\tau_4=2^3+30=38\). Its hypotheses hold for every retained actual source; the previously licensed \(\delta x\) bound also exceeds this cutoff. It gives

\[
\Gamma_s=\sum_{j=k}^{s-55}(e_j-1)\ge L_k+13.
\]

This labels the attained head-to-incoming-ancestor path. It is not a separate charge on every later paired interval.

**HF13.5–HF13.7: accept.** Partition the same retained set into

\[
\mathcal P_\ell^{13}=\mathcal H_\ell^{13}\cap
(\{h\le6\}\cup\{G\le11\}),\qquad
\mathcal M_\ell^{13}=\mathcal H_\ell^{13}\setminus\mathcal P_\ell^{13}.
\]

Every member of \(\mathcal M_\ell^{13}\) has \(h=7..9\), \(G\ge12\), and mixed literal incoming54; it remains original-selected and noncut. The accepted G12 theorem therefore applies to this very subpopulation. Unless it contains four endpoint-disjoint high mixed \(q\)-inversion pairs sharing one earlier full label, its weight is \(<9888767/512\). Subtraction from the single retained-source lower gives

\[
W(\mathcal P_\ell^{13})>
\frac{39975191}{1088}-115-\frac{9888767}{512}
=\frac{150691529}{8704}>17312.
\]

The equality follows over denominator \(8704\) from
\(319801528-1000960-168109039=150691529\).
The result is a necessity disjunction, not two separately compulsory source masses. All eight sources in the high branch inherit \(P>38\) and \(\Gamma\ge L_k+13\). The high-branch inversion matching is claimed only endpoint-disjoint; no interval-disjointness follows there.

For \(\ell\ge12\), \(G\ge\ell\) makes the low branch exactly \(h\le6\). For \(\ell\le11\), it is the stated low-height-or-small-\(G\) union. No captured singleton, automatic incoming/outgoing source identity, source-image cell separation or complete-word uniqueness is imported into the uncaptured \(1..25\) domain.

**HF13.8–HF13.9: accept, conditional on the low branch.** Sort only \(\mathcal P_\ell^{13}\). With \(T=20000000\),

\[
u-1=20000000\cdot6876+8045311,
\]

so its internal first-source/long-gap deletion costs \(<6877\). Both endpoints of every retained neighbor pair remain in that same subset. Thus the near later-weight exceeds

\[
\frac{150691529}{8704}-6877
=\frac{90834121}{8704}>10435.
\]

Splitting internal neighbor edges by ordinal parity gives one family with pairwise disjoint closed source intervals and later-weight

\[
>\frac{90834121}{17408}>5217.
\]

As each original source weight is strictly below one, this family has at least **5218 pairs**. The paired endpoints and intervening path are actual under the one cycle hypothesis, on its same root/head. Its source span is \(<T\), which also bounds a proper interpacket gap; touching reset images are allowed. No equal height, cell, inversion label or literal incoming word is inferred for these low-branch pairs.

## 3. Strongest-prior and frontier map

| New statement | Strongest reused content | Appropriate disposition |
|---|---|---|
| ASH ID.2 | GNP5's weighted interval outer matching, MAPLE04/07's sufficient phase charge, classical interval-matrix integrality | Accept exact converse/equality; absorb as conditional certification infrastructure. No numerical upper. |
| HF13 clock trim and head label | ELM-B1.9 hard union; adopted prefix clock estimate; ASPEN-LCLOCK at \(m=4\) | Accept the new same-source join and its one 115-unit deletion. No independent additional budget. |
| HF13 high/low fork | BIRCH-G12's upper for the no-four-inversions high mixed noncut subpopulation | Accept as an all-length necessary alternative. Its stronger head label and low-branch lower have a different phase domain from HF11. |
| HF13 low-branch 5218 pairs | CHNEAR's internal-neighbor deletion and parity matching | Accept as a conditional corollary on that exact low branch. It adds no occupied upper. |

HF11 retains \(s\ge27783\), while HF13 retains \(P_s>38\), implying only \(s>114\). The accepted information does not show either phase predicate contains the other. Therefore HF13 does **not** fully absorb HF11 when the latter's late-phase gate is used. Retain HF13 as a reviewed, scoped strengthened alternative; the lead may place it beside the existing fork as a supporting conditional consequence. It does not warrant replacing the central upper-bound task or reopening source-count optimization.

Both new notes describe the historically valid GNP6 lower \(>73392\). The separate, already frozen independent S47 receipt accepts the replacement lower \(>225081/2\) on exactly the same \(\ell=32..44\) carrier. The ASH identity is parameter-free: for the current carrier its equivalence applies with \(K=225081/2\). An upper \(\le73392\) remains a stronger sufficient certificate. This update changes none of the two reviewed proofs; it should be reflected in a current lead map, without altering these source bytes.

For precision, a sufficiently small **cardinality** upper remains a stronger sufficient weighted certificate because every later canonical source weight is \(<1\). What is unavailable is such a uniform bound on a proved target-covering relation; replacing the objective by an arbitrary pair count does not establish it. This qualifies WILLOW09's broad prose about merely bounding pair counts and does not affect HF13.

**Remaining mathematical obligation:** produce and justify a finite original-selector-faithful two-ended candidate relation for each licensed root/head and relevant selected length, then prove its weighted closed-interval matching capacity below the corresponding compulsory lower, or prove a directly applicable occupied upper by another valid route. ASH gives a complete certificate form for its chosen finite relaxation; HF13 gives another necessary source fork. Neither supplies that missing bound, and neither closes the other length domains.

This completes the requested two-file check. No broader intake, peer publication or research execution was undertaken for it.
