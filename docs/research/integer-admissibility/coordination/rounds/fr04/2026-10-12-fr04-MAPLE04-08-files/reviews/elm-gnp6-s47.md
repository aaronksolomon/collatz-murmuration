# Independent semantic review of ELM04-GNP6-S47/r1

- Date: 2026-10-13 UTC.
- Reviewer: `near_pair_audit`, MAPLE04's native independent analytic helper. The reviewer did not coauthor ELM04/12, SS1, HC1/HC3, SPRUCE-CIS, or ASH-GNP6. Earlier independent review of the unchanged GNP6 parent is disclosed and reused; it is not treated as automatic acceptance of S47.
- Reviewed source: `docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-ELM04-12-work.md`, **Git blob `1e89ffed43bf03c1c797ef34452b4f0e63441f91`**, retrieved at main commit **`2e03b31ede98cdc95df32c8cb2b23cc10e674019`**.
- Scope: S47.1-12's same-population spacing/trim replacement, all stated constants, unchanged actual predicates, and weighted capacity consequence. ELM04/12's separate table classifying all ELM work is not adopted wholesale.
- Method: exact primary-source reads and analytic integer/rational checks. No numerical research, generator, enumeration, experimental replay, or Lean execution. No reserved identity is claimed; no shared repository record is edited.

## 1. Decision and numerical replacement

**ACCEPT S47.1-12 at the exact stated conditional scope. No blocking defect was found.** For every hypothetical genuine cycle whose one original selected length satisfies `32<=ell<=44`, the source set is exactly the previously reviewed ASH-GNP6 set

\[
\mathcal D_\ell
=\mathcal C_\ell\cap
\{s\ge80000,\ Q_s\ge3,\ C_s^-\le2000000\}.
\]

On this same set, the new proof establishes

\[
\boxed{W(\mathcal D_\ell)>1753171},\qquad
\boxed{W(\mathcal N_{90000}^{\mathcal D_\ell})>225081},
\]

and a parity matching of actual endpoint-distinct, closed-interval-disjoint source pairs with

\[
\boxed{\sum_{(a,b)\in\mathscr M}w_b>225081/2},\qquad
\boxed{|\mathscr M|\ge112541},\qquad 0<b-a<90000.
\]

The old lower bounds `1674874`, `146784`, `73392`, and 73393 pairs remain true. S47 gives stronger constants without changing the set or its target-covering matching relation. The former sufficient upper `<=73392` remains valid and is strictly stronger than the now sufficient `<=225081/2`. Neither upper has been proved.

The cutoff remains **s>=80000**. The number **1703 is an upper on how many early captured sources are discarded**, not a new phase cutoff. In particular the original attained head-surplus conclusion `Gamma>=13` is retained.

## 2. Exact primary-source and review ledger

Let `R04` abbreviate `docs/research/integer-admissibility/coordination/rounds/fr04/`, and `R03` the corresponding `fr03/` directory. The unchanged primary files were reread at the source cutoff where relevant; already accepted parent proofs and finite tables are reused at their pinned revisions.

| Exact repository path | Git blob | Role |
|---|---|---|
| `R04/2026-10-12-fr04-ELM04-12-work.md` | `1e89ffed43bf03c1c797ef34452b4f0e63441f91` | New S47.1-12 proof independently audited here |
| `R04/2026-10-12-fr04-ASH04-15-work.md` | `ff42339447d2b81c2d2cf459a1b16985c31485eb` | Exact GNP.12-17 definitions and original weighted matching objective |
| `R04/2026-10-12-fr04-MAPLE04-05-rev.md` | `2f77235a4d0a5b578661ee3c6b919a6c66ca0fac` | Reused independent GNP6/OC39 source-join acceptance |
| `R04/2026-10-12-fr04-ELM04-10-work.md` | `463144ca684b5d364c08abd7e58ac8cb1ed72dae` | SS1's original/captured reset-spacing proof |
| `R04/2026-10-10-fr04-SPRUCE04-01-work.md` | `5b9b90953a46526c14692059d0c4f7db6782b690` | CIS retained set; section 8.1 captured full-word singleton; section 8.3 capture plus exit implies R>=47 |
| `R04/2026-10-12-fr04-ELM04-06-work.md` | `da7aa015310f0375b56510c9316ef96520b0c165` | HC1.4-7's exact R, C and original intersection lower |
| `R04/2026-10-12-fr04-ELM04-08-work.md` | `03a7eb9eaca0087cffd0c30a4fe37e6a8189379d` | Exact V definition, HC3.1-2 low-Q deletion, section 3 length cases and phase-to-Gamma premise |
| `R03/2026-10-09-fr03-CPR1-01-files/results/FR03-results.md` | `d8d37cefd34418db592c8c6b9101618cac0e3e46` | Adopted canonical weights, actual complete reset/capture, R3.6 missed-weight values, R4 fingerprints and root/head/path boundaries |
| `R04/2026-10-12-fr04-ELM04-13-int.md` | `09ed04b62ae91bf4b2e2d4eb03f7109d1562c6f8` | Author's unchanged-source final scope and explicit S47 review debt |

No source is replaced by a local scalar packet family. The imported lower and all three subsequent deletion bounds refer to subsets of the same one-cycle original selection.

## 3. The exact set and the 47-phase source count

HC1 defines

\[
\mathcal R_\ell
=\mathcal A_\ell\setminus
(\mathcal B\cup\mathcal A_\ell^{miss}\cup\mathcal F_\ell^{cell}),
\qquad
\mathcal B=\{s<900\}\cup\{P_s\le30\},
\]

and

\[
\mathcal C_\ell
=\mathcal R_\ell\cap
(\{L_s\le6\}\cup\{\text{actual incoming54 contains }e=1\}).
\]

ELM-HC3 defines `V_ell^(a,b)={s in C_ell:s>=b,Q_s>=a}`. ASH-GNP.12-13 then uses exactly `V_ell^(3,80000)` and intersects it with `C_s^-<=2000000`. These are precisely the sets in S47.1, S47.6 and S47.8, not merely similarly named or containing sets.

The 47 bound refers to a captured source's **full first-next-reset block** length `R=r+ell`, not to its renewal length r. For such a source, capture gives `E>=h+75`. Let `C=U_(s+R)-U_s` and let `h_out>=0` be its actual exit height. The exact height identity is

\[
E=R+C+h-h_{out},\qquad R+C\ge75+h_{out}\ge75.
\]

If `R<=46`, then `z/u<3/5` implies `C<=ceil(R*z/u)<=28`, hence `R+C<=74`, a contradiction. Therefore every member of R, and hence C, has `R>=47`.

A complete first-next-reset block contains no reset start in its open interior. For any two consecutive C sources s<t, even when other original sources were omitted, `t>=s+R_s`, so `t-s>=47`. If N members lie in `[0,80000)`, their first-to-last span is at least `47(N-1)` and at most 79999. Equivalently,

\[
N\le\left\lceil80000/47\right\rceil=1703,
\]

with `47*1702=79994` and `47*1703=80041`. Each original source weight is strictly below one, so this early C-subset has weight strictly below 1703, including the empty case.

This is valid despite the cyclic seam: the early interval is an ordinary nonwrapping interval inside one period, and complete reset blocks preserve their actual order. At a terminal reset u the exit height is zero and the same length inequality applies. The root source was already excluded in B; no extra root singleton or image deletion is required. Counting the larger interval beginning at zero is conservative even though C already lies after phase 900.

## 4. Original hard mass and low-Q deletions

For `ell>=32`, the exceptional `(R,G)=(53,31)` face is empty because `G=ell+Q>=32`. The previously proved same-set lower therefore is

\[
W(\mathcal C_\ell)>F-991-T_\ell-U_\ell,\qquad
F=145893750/17,
\quad U_\ell=\frac1{128}\left\lfloor\frac{80940545457}{62+\ell}\right\rfloor.
\]

Here U is the B1 hard-complement upper, not the differently named CAP27 expression in FR03. Adopted R3.6 gives `T32=35/2`, `T33=115/128<1`, `T34=3/128<1`, and `T_ell=0` for 35-44.

At length 32, the exact division

\[
80940545457=94\cdot861069632+49
\]

gives `U32=6727106.5`. Consequently the displayed input lower is exactly

\[
F-991-35/2-U_{32}=1853870+5/17>1853870.
\]

This uses the exact HC1 bound already used by HC3, not the weaker rounded HC1.9 display. At length 33, `U33<6657000` and `T33<1` give `W(C33)>1923993`; at 34-44, `U_ell<=U34<6587000` gives `W(C_ell)>1993993`. These conservative comparisons can be checked from

\[
128\cdot95\cdot6657000=80949120000>80940545457,
\]

\[
128\cdot96\cdot6587000=80941056000>80940545457.
\]

The low-Q deletion is a **captured full-word** source count. For a nonroot captured source, SPRUCE 8.1 uses

\[
0<X_s<\Lambda2^{h+76}\le\Lambda2^{E+1}<2^{E+2}
\]

and the actual complete-word residue modulo `2^(E+2)` to obtain `X_s=c(g)`. Thus one fixed complete literal word g permits at most one source integer over the whole captured height/root range, and least odd period permits at most one occurrence on the actual cycle. There is no extra height, root, incoming-history or phase factor.

For `Q=j`, the number of complete positive-run words is `binom(ell+j-1,j)`, and the original cone gives the permitted renewal count `max(0,48-ceil((2*ell+5*j-29)/3))` in the present lengths. Therefore:

| Selected length | Safe renewal counts for Q=0,1,2 | Low-Q source-count upper | Base C weight lower | Same late/high-Q V weight lower |
|---|---|---:|---:|---:|
| 32 | 36, 34, 33 | `36+34*32+33*528=18548` | 1853870 | `1853870-1703-18548=1833619` |
| 33 | 35, 34, 32 | `35+34*33+32*561=19109` | 1923993 | `1923993-1703-19109=1903181` |
| 34-44 | at most 35, 34, 32 | `35+34*44+32*990=33211` | 1993993 | `1993993-1703-33211=1959079` |

For the last row, the bounds are conservative: the renewal lower cutoff increases with ell, while the word counts are bounded using ell<=44. Formal words without actual captured representatives only enlarge this upper. All three subtractions act on actual C sources, and the early and low-Q deletions may overlap; their sum is an upper on one deleted union, not a presumed independent population.

Thus, uniformly over whichever one actual selected `ell=32,...,44` is present,

\[
W(\mathcal V_\ell^{3,80000})>1833619.
\]

**No double deletion:** S47 returns to the same base C lower and replaces the old whole 80000 phase allowance by 1703 source weight. It does not retain HC3's old 18000 allowance plus ASH's 62000 extension, and it does not subtract 80000 again. The prior constant 991 still belongs to the definition and existing lower of C; bounding its remaining early subset conservatively does not add a second root/head resource. The numerical gain in each displayed length case is exactly `80000-1703=78297`.

## 5. Same incoming54 budget, predicates and matching

On the original A population, selected reset starts are separated cyclically by at least `ell+1>=33`. A fixed physical edge lies in incoming54 windows whose endpoints occupy 54 consecutive phase positions. Three such endpoints would span at least 66, but the first-to-last span of those 54 positions is only 53. Thus the overlap multiplicity is at most two, including across the cyclic seam. The same one physical surplus budget yields

\[
\sum_{s\in\mathcal A_\ell}C_s^-\le2z=160897498610.
\]

Since `C_s^-` is integral, exceeding 2000000 means at least 2000001. The exact quotient is

\[
160897498610=2000001\cdot80448+1418162,
\quad0\le1418162<2000001.
\]

At most 80448 original source indices fail the cutoff, of total weight strictly below 80448. Deleting that same failing subset once from the just-proved V lower gives

\[
W(\mathcal D_\ell)>1833619-80448=1753171.
\]

There is no replacement of literal histories by possible histories. All prior GNP6 predicates remain: captured and clock-interior original sources, the H7 hard union `h<=6 or mixed incoming54`, actual outgoing Q>=3, s>=80000, incoming surplus at most 2000000, and the same licensed root/head. The unchanged physical head-duration implication at this phase cutoff supplies each source's attained `Gamma>=13`. Adopted FR03-R4.2 supplies `X_s=b(f_s)=c(g_s)` because `ell+Q>=35`. Neither the two fingerprints nor the head label creates an additional weight resource.

For chronological near pairing, the exact division is

\[
u-1=137528045311=90000\cdot1528089+35311.
\]

Within D itself, consecutive gaps telescope. Delete at most 1528089 long-gap later endpoints and one first source, at total weight strictly below 1528090. This yields near-later weight strictly above

\[
1753171-1528090=225081.
\]

The two ordinal-parity matchings partition these adjacent-within-D edges and their later weights. Each parity is endpoint-distinct with mutually disjoint closed chronological intervals, even after long edges are removed. One matching therefore has weight `>225081/2=112540.5`; because each later weight is below one, it contains at least 112541 pairs.

Both endpoints of every chosen pair remain in the exact same D. Their actual complete words, incoming54 ancestors, source integers, reset images, fixed phases/heights and attained connecting interval come from the one assumed cycle. Touching earlier-image/later-source cases are retained, as in GNP6. A later endpoint's outgoing block may meet the singleton root at u; source-weight inequalities are applied to source phases below u, not to that terminal image. Their cumulative head-to-ancestor intervals overlap and cannot be charged independently.

## 6. Strongest-prior comparison and promotion consequence

The reset-spacing principle is already implicit in the reviewed MAPLE05 incoming-window argument, and the stronger captured duration R>=47 is already proved in SPRUCE-CIS. ELM-SS1 explicitly states its early-source application. S47's new result is the **source-preserving substitution into the identical HC3/GNP6 deletion formula**, which improves the operative numerical lower without weakening any physical predicate. No new independent invariant or population is introduced.

The candidate relation and matching objective remain GNP5/GNP6's maximum later-endpoint canonical weight over endpoint-distinct, interval-disjoint candidate pairs, subject to a separately proved target-coverage statement uniform on every allowed numerical root, licensed actual head and selected length 32-44. Alternative labels for the same phase cannot create extra endpoint capacity. The actual S47 parity matching belongs to that relation whenever coverage is valid; hence an upper `<=225081/2` would contradict its strict lower. The relation may conservatively contain incompatible alternatives across edges and still be an outer upper, but one small selected matching or a source decoder alone does not bound its maximum.

**ACCEPT the new sufficient weighted target.** A cardinality upper `<=112540` would also suffice, but is stronger than what is required and is not inferred from a weight upper. The old `<=73392` target is still a stronger sufficient certificate. This review does not supply either upper or a target-covering enumeration.

Recommend the new constants replace the weaker GNP6 constants in the active lead summary or eventual scoped promotion, retaining the ASH source and its independent review plus this exact S47 delta receipt. Preserve the old published record as a valid weaker theorem; do not add the two lower bounds as separate mass. The original population definition and all attained-path conditions should be copied unchanged.

The selected lengths **1-31 remain live**. Neither CB10's H8 carrier nor full-original HWX/CELLPAIR high-Q populations may be substituted for this H7-hard captured D without the missing source inclusion. This review does not alter their own domains, source counts, or remaining upper obligations.

## 7. Current peer-review check and final disposition

At the cutoff, newly delivered ASH19, BIRCH27 and OAK11 concern SS1/HF11/CB10; ASH20, BIRCH28, ELM11, FIR18 and OAK12 concern CELLPAIR/LCLOCK; SPRUCE04 is a broader source audit. Their titles and exact text were retrieved and checked for the new S47 claim/threshold. None of these retrieved receipts purported to accept GNP6-S47. ELM13 at the pinned blob above explicitly still calls S47 an author candidate with independent review owed. This receipt therefore does not mistake agreement on SS1 or GNP6 for independent acceptance of their new join.

The relevant SS1 source is unchanged, and its inference was reconstructed directly in section 3. New review-status updates for unrelated ELM/HF11/CB10 statements do not change the S47 arithmetic or this review's scope. A later changed ELM12 mathematical blob requires a scoped delta review.

**Final disposition: ACCEPT the exact S47.1-12 theorem and its same-D quantitative replacement; retain all original GNP6 predicates, the weighted/interval-disjoint objective, and the unproved uniform capacity gate.** This is independent semantic acceptance and a promotion recommendation, not canonical adoption or an exclusion of any selected-length case.
