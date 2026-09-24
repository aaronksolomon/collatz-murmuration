# Wide-corridor lift — singleton seed fiber and all-source separation

Date: 2026-09-24. Status: candidate analytic strengthening, proved below; independent review and canonical promotion pending. This file follows the [results standard](../../../../../../results-file-standard.md). Owner/provenance: [cr03/RABT1/02, Entry 2](../../2026-09-24-cr03-RABT1-02-work.md), initial construction commit `b8a17724778631fefc6c5cf09819299cb7dba594`, blob `b0cea1f1f80db616697874b851f296f7433b8257`. Shared comparator remains **CR03-R0**, frozen at `32d5e452228f845071ddcc066934bcf8dd2f1ed1`. No R1 or new original observation is introduced.

## Prior comparison and exact delta

| Claim | Strongest prior | Relationship | Delta / limitation |
|---|---|---|---|
| WM-SEED and positive moment charge | RABT1/02 WM-DOM–WM-GAP; TIGR-M2 | imported candidate | Parameterized full-seed WITNESS with positive gap already supplied |
| Width-below-one integer endpoint pinning | PS/cylinder integer endpoints; GC Green recurrence | elementary specialization | Explicit widths 255/256 and 87/128 pin EVERY seed's two remaining anchor states |
| Exhausted top-height inventory fixes support | Exact source hull and extremality; RABT1 narrow support principle | corollary with different geometry | Top extrema, not arbitrary interior dyadic means, condition all support |
| Entire seed fiber is one fractional source | WM construction plus new pinning proof below | strengthening | Rules out alternative mixtures or anchored tuples at the SAME theta,x |
| All-source source-moment rejection | TIGR-M2 plus singleton fiber | strengthening from relation strictness to root-fiber separation | Not all-root/record coverage; fixed-R global-factor limitation remains |

No new theorem ID or historical novelty is claimed for elementary integer pinning or convex extremality. The contribution is the complete common-model consequence and its quantified scope.

## Common context

Retain ALL hypotheses and definitions WM-DOM–WM-WIT from the owning primary: u>=28, 19/12<n/u<27/17, positive coprime row, delta=D/3^u, fixed R=7, g=1, histogram (3,u-17,8,6), exact original anchor/rise sets, the three legal profiles L^(0),L^(1),L^(2), their sources z_0,z_1,z_2, and z_*=(2z_0+3z_2)/5. The source root interval is (r_1,r_*), with r_i=Green(z_i)_0. Choose the SAME integer root x by WM-CRT/WM-WIT, and write tau=(x-r_1)/(r_*-r_1) in (0,1).

Let X_t^ref be the integer odd state at reference phase t in the finite actual prefix P from x. This is well defined through phase22 by the specified binary cylinder. At the terminal anchor use the actual suffix state (4x-1)/3. These are finite integer segments prepared by the common CRT, not an assumed whole reference cycle. The reference legal source itself has root r_1, generally not x; its affine PREFIX from x is used only to pin integer endpoints.

## 1. Every seed witness has the reference anchor tuple

**Bound Result. Status: proved candidate.** For any source y in the COMPLETE CR03-R0 relation at this same theta,x, all its original anchored states equal the prepared reference states.

**Proof.** In any representation of y by same-record legal sources, the three zero-height entries are already at anchors0,1,u-1. Hence every hidden coordinate has height at least one and at most three, so

```math
1/8<=y_t<=1/2\qquad(t\notin A).
\tag{WF.1}
```

The anchor sources at phases0 through6 are fixed, so the exact mechanical Green recurrence starting at v_0=x pins their states to the reference prefix states. The only unfixed source entries between anchors6 and11 are7,8,9,10. Their contribution to the odd endpoint state is

```math
x_{11}=C_{6,11}(x_6)
 +\frac{2}{2^{17}}\bigl(27\,2^{11}y_7+9\,2^{12}y_8
 +3\,2^{14}y_9+2^{15}y_{10}\bigr),
\tag{WF.2}
```

where C is the fixed part from the pinned entrance and source at phase6. Its precise value cancels in endpoint comparisons. The entire interval allowed by (WF.1) has width

```math
\frac{2}{2^{17}}(27\,2^{11}+9\,2^{12}+3\,2^{14}+2^{15})\frac38
=\frac{255}{256}<1.
\tag{WF.3}
```

The reference prefix endpoint X_11^ref is an integer in this interval, because its reference source coordinates obey the same range. R0 requires x_11 to be an integer in that interval, so x_11=X_11^ref. This uses neither a full-word computation nor a uniqueness assumption about a legal completion.

The fixed sources at anchors11,12,13,14 then pin their states. Between anchors14 and18 the hidden coordinates are15,16,17, with floor values m_15=23,m_16=25,m_17=26,m_18=28 and endpoint height one. Their total endpoint interval width is

```math
\frac{2}{2^{28}}(9\,2^{23}+3\,2^{25}+2^{26})\frac38
=\frac{87}{128}<1.
\tag{WF.4}
```

Again the prepared reference endpoint is an integer in the interval, and R0's integer endpoint must equal it. Fixed sources at anchors18,19,20,21 then pin their states. The terminal anchor is independently pinned to (4x-1)/3 by the mechanical Green equation and its fixed source. This exhausts the original anchor set. The conclusion concerns EVERY seed source, not just the previously exhibited segment.

## 2. The complete seed source support reduces to the three published profiles

**Status: proved candidate.** Every seed source at this theta,x is a convex combination of z_0,z_1,z_2.

**Proof.** Section1 fixes all original anchor states, so the one-generation successor rule forces y_7=y_15=y_22=1/8, exactly as in the reference prefix. Height three is the maximum height anywhere in the original carrier. These coordinate values are therefore GLOBAL coordinate minima. Every positive-weight legal source in ANY representation must have height three at those three positions.

The original anchors already have height three at6,14,21. The total histogram has exactly six height-three entries. Consequently no OTHER position in a supporting profile has height three. Likewise no hidden position is height zero, because the original anchors already consume all three zeros.

The endpoint x_11 was pinned to its reference value. In (WF.2), y_7=1/8 equals its reference value. Each of y_8,y_9,y_10 is at most1/2, which is its reference value; all coefficients are positive. Equality of the endpoint therefore forces

```math
y_8=y_9=y_{10}=1/2.
\tag{WF.5}
```

These are maxima within the available hidden source interval, so every supporting profile has height one at8,9,10. Thus the entire first hidden corridor is fixed.

All six anchored height-two positions are also fixed, leaving exactly TWO height-two entries in the residual histogram. Their only possible locations are phases16,17 or the final corridor starting after phase22. Both corridors are nonincreasing, and all remaining hidden heights are one or two. Let k be the number of twos at16,17. Then k is0,1 or2, they occupy its first k positions, and the final corridor has exactly2-k twos occupying its first2-k positions23,24. Every other height is fixed as above. These three possibilities are EXACTLY the original L^(k). No other support allocation remains. This is a support-level conclusion based on extrema and exhausted inventories, not an illicit inference from an interior dyadic mean.

## 3. Prefix cancellation and root pinning leave a singleton fractional fiber

**Status: proved candidate.** The entire source fiber of the complete seed at this theta,x is

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)
=\{(1-\tau)z_1+\tau(2z_0+3z_2)/5\},
\qquad0<\tau<1,
\tag{WF.6}
```

when the relation is represented by its common source; all anchored states and derived variables are determined by it.

**Proof.** Write an arbitrary seed source as mu_0 z_0+mu_1 z_1+mu_2 z_2 by section2. The pinned anchor18, fixed source15 and known reference anchor14 require the weighted changes at16 and17 to cancel. Relative to z_1, z_0 increases source16 by1/4, while z_2 decreases source17 by1/4. Their coefficient ratio is omega_17/omega_16=2/3. Hence

```math
\mu_0=\frac23\mu_2.
\tag{WF.7}
```

Together with nonnegativity and sum one, this gives (mu_0,mu_1,mu_2)=(2eta/5,1-eta,3eta/5) for eta in[0,1]. The common root is then r_1+eta(r_*-r_1). Since r_*>r_1 and x is fixed, eta=tau. Conversely the displayed source satisfies every seed clause by WM-SEED. This proves equality, not just inclusion or uniqueness among the originally chosen mixtures.

No numerical enumeration of the original carrier, root candidates or full trajectories is used in this proof. The three-source reduction is derived from fixed endpoint widths and exact global counts. The seed's one-generation depth has not changed; no newly derived source position is used to launch another integer transition.

## 4. All-source rejection by TIGR1's existing source-moment inequality

**Bound Result. Status: proved candidate strengthening.** Import TIGR-M2 with every support F_t derived exactly from the SAME original-anchor tuple in CR03-R0, intersected at coincident positions before taking its lower quadratic envelope G_t. Then

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\ne\varnothing,
\qquad
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)
\cap\left\{y:\sum_tG_t(y_t)\le\sum_hc_h4^{-h}\right\}
=\varnothing.
\tag{WF.8}
```

Its exact excess on the unique seed source is

```math
\sum_tG_t(y_t)-\sum_hc_h4^{-h}=\frac{3\tau}{160}>0.
\tag{WF.9}
```

**Proof.** WM-GAP proves the exact excess on the source in (WF.6); section3 proves it is the ONLY seed source at the selected root. Thus no alternative anchored tuple or mixture can evade the inequality there. The source-moment inequality is zero-necessary by TIGR-M1/M2, so this is a sound all-source record/root exclusion with a full old-model feasible witness.

The direct inventory proof is consistent: original anchors and predicted successors consume all height-three supply, so a supported marginal at17 with F_17={1,3} must have height one surely. But the unique source has y_17=1/2-3tau/20<1/2. This is a collective source-mean/count contradiction even though its local convex support and ordinary discrete support-count allocation each pass separately.

## Coverage and review boundary

This strengthens the earlier owning primary's first-wave statement from witness-level strictness to the ALL-SOURCE strength for its selected parameterized record/root pairs. Earlier text explicitly left this implication open; sections1–3 now supply it rather than silently broadening that claim.

It does NOT reject every root in J_theta, every saturated record, or an entire row. The construction uses g=1, H=3 and R=7; general R0 still includes all terminal gaps and its separate mechanical branch. The old omitted DX-R1/18.7 global factor test eventually rejects this fixed-height/fixed-rise zero family. Thus (WF.8) is new strictness of the shared local model and a complete matched source-moment certificate, not a new global Collatz bound or survival of all repository priors. Worldwide novelty is not certified.

The preceding bounded audit checked the construction's finite identities and rational row fixtures, not a huge numerical integer row or a complete implementation of sections1–3. The endpoint widths and support reduction above are analytic. Any new executable verification of these exact added obligations must be separately recorded before execution; no unrecorded search has been run.

Sources: [RABT1/02 construction](../../2026-09-24-cr03-RABT1-02-work.md), [TIGR source-moment proof](../../2026-09-24-cr03-TIGR1-01-files/results/support-moments.md), [frozen shared model](../../2026-09-24-cr03-RABT1-01-work.md), [canonical Green response](../../../../../direct-exclusion/geometric-complexity/results/GC-response-results.md), [DX-R24](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md). RABT1 supplies the geometry/lift/whole-fiber proof; TIGR1 supplies the moment inequality; CFOX1's earlier moment-canceling construction principle is credited in the owning primary. Independent review of this later strengthening is requested; earlier receipt/first-wave review is not automatically certification of it.
