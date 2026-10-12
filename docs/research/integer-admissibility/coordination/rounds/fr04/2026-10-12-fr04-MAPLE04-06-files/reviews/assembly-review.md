# MAPLE04 / 06 — final bounded assembly review through Entry 5

Date: 2026-10-12.

**Disposition: ACCEPT the corrected mathematical assembly through Entry 5.** The required current-status correction and the minor endpoint wording have been checked in the revised text, and the explicit GNP5 target-coverage/uniformity sentence has been added. Section 7 records the checked revision and closes those initial findings. No new mathematical defect was found in the ROOTGATE scope, D40/H14 nonfiring statements, or corrected weighted GNP5 objective. Entry 6 is expressly outside this review.

## 1. Exact scope and sources checked

Reviewed local file:

docs/research/integer-admissibility/coordination/rounds/fr04/2026-10-12-fr04-MAPLE04-06-work.md

The initially inspected whole-file local blob was 0b8a19a5c98c64f13847c1368e35bed1f6e05753; that file ended at Entry 5. The subsequent bounded check of the requested small revisions is pinned in Section 7. Later appendices or edits are not silently included.

This is an assembly consistency check, not another noncoauthor review of every underlying theorem and not a certificate replay. I compared:

- ROOTGATE Entries 1–3 with the accepted finite-certificate receipt root_gate_review.md, blob 9e5804cbbc1fe96aa8b3cd333caf466df4949676.
- Entry 4 with the D40 independent receipt's acceptance, general-height residual correction, H14 pruning and explicit nonfiring limits. Its BIRCH04/25 source is blob 5e61270e48d69e23276bf12a05b0e8b7f12b40a4.
- Entry 5 with occupied_matching_attempt.md and directly with the exact primary ASH04/15 text, blob ff42339447d2b81c2d2cf459a1b16985c31485eb, retrieved at pinned source commit 3bb73736cba26e9b597e59c8fadfe9d20b8722a8. In particular I read ASH04-GNP.9, GNP.16 and GNP.17, called ASH15GNP.9 in the assembly request.

The inherited local ASH04/15 snapshot contained only its opening entry, so it was not used as evidence for GNP5. The stated authoritative source blob was checked directly. No new research search, numerical test or code replay was performed.

## 2. ROOTGATE scope — passes

Entry 3 correctly records the independent verifier's authorship boundary: an independent arithmetic implementation checked the generating certificate, while its author had coauthored FJ. It is not misrepresented as a second noncoauthor review of FJ itself.

The terminal formulas match the accepted receipt:

$$
3(184790604883783490533973)+1
=2^8(2165514900981837779695),
$$

$$
E_{127}=198,\quad U_{127}=74,\quad L_{127}=3,\qquad
E_{128}=206,\quad U_{128}=74,\quad L_{128}=-4,
$$

$$
2^{71}-X_{128}=195668340452984827153>0.
$$

The deterministic-prefix argument gives the stated failure of any canonical high-floor attachment from this particular scalar to the late fixture. It uses the required floor and height predicates directly, without a minimum-root assumption. It does not exclude other scalars, complete S129 classes, other original lengths, or the whole row, and it does not claim convergence.

The frozen local FJ theorem remains unchanged. Identifying its omitted global attachment as failed for the chosen scalar is consistent with that original local scope.

## 3. D40 and H14 — nonfiring statements are preserved

Entry 4 correctly accepts D40 at its stated scope, without importing the STP/HM parent mass or finite type tables.

For d<=70, B_0>71 makes d+1<=B_0 S_H automatic. For d>=71, the displayed chain

$$
H+1>7d/12-40,\qquad
B_0S_H>71(7d/12-40)>d+1
$$

is valid under the stated nonnegative canonical heights and terminal height at most 40. The final comparison reduces to 485d>34092 and holds at d=71. The statement is about positive-length spans; empty middles retain exact matching.

The transfer to selected sources of height at most nine and actual packet images of height at most 37 is consequently a *nonfiring* whole-span duration conclusion. It supplies no independent occupied-source reduction.

The general GNP residual formula correctly retains the source-height difference:

$$
H_*=U_b-U_a+h_a-h_b-(\ell+Q_a)-C_b^-.
$$

The companion expression

$$
L_t=h_b+C_b^--(U_b-U_t)
$$

correctly prevents an unjustified low-height bound at the oldest ancestor. The same-type cancellation in BIRCH's narrower source is not transplanted into general GNP pairs.

The H14 arithmetic is also correct:

$$
S_{14}>
\frac{8(5/2)^7-5}{3}
=\frac{26015}{16},
\qquad
71S_{14}>\frac{1847065}{16}>90000.
$$

Thus positive integer residual lengths d_*<90000 have an automatic duration inequality whenever H_*>=14. The remaining possible duration-rejection location is

$$
0\le H_*\le13,\qquad
L_v+(U_t-U_v)-13\le L_t\le L_v+(U_t-U_v).
$$

The assembly explicitly says that this band is not forced original occupancy and has no proved positive mass. It also preserves the zero-surplus absorption when the exact all-one endpoint condition is retained. No duration-based exclusion is overstated.

## 4. Corrected GNP5 objective — passes

The primary source ASH04-GNP.9 defines

$$
\sup_{\mathcal E}\sum_{(a,b)\in\mathcal E}w_b
$$

over candidate edge families with both pairwise distinct chronological endpoint phases and mutually disjoint closed intervals [a,b], all on one licensed root/head and selected length. Entry 5 now matches that weighted objective.

The GNP6 specialization and count/weight implications are correctly separated:

| Quantity | Correct role in the assembly |
|---|---|
| Near-later weight >146784 | The unhalved original near-pair resource before choosing a parity matching. |
| Interval-disjoint matching weight >73392 | The genuine witness opposed by the GNP5 weighted upper. |
| At least 73393 pairs | Consequence of that weight lower, since each genuine nonroot source weight is below one. |
| A cardinality upper <=73392 | A stronger sufficient certificate, not the required GNP5 objective. |
| A weighted upper over all endpoint-disjoint matchings, even with overlapping intervals | Another stronger sufficient certificate; the interval-only charge need not prove it. |

This corrects the earlier cardinality description without changing an accepted lower or an exclusion implication.

The recurrence for the true consecutive-source path is valid. On that path, nonadjacent consecutive edges have disjoint closed intervals, so the two parity classes justify the inherited weighted lower. No equivalence between endpoint and interval disjointness is asserted for an arbitrary outer graph.

The earliest-outer-hit warning correctly preserves original target coverage: a false-positive earlier hit need not belong to the original selected carrier or have sufficient replacement weight.

The phase-pinning formulas are correct on genuine nonroot tubes:

$$
h=\lfloor\theta\rfloor,\qquad
|q-u(\theta-h)|<u\lambda<1/4.
$$

The root singleton is separate, and no support or capacity bound is inferred from this uniqueness.

Finally, one shared nonnegative phase charge covering every admitted interval yields the desired weighted interval-disjoint bound. The assembly correctly disclaims both a cardinality bound and a bound for arbitrary overlapping intervals from that argument. It does not claim that the charge or a source-envelope upper has been constructed.

## 5. Initial corrections and clarifications

These findings record the initial inspected text. Their checked resolution appears in Section 7 below.

### 5.1 Required current-status correction

The header still says:

“Independent certificate replay is registered and pending.”

This is stale and materially inconsistent with Entry 3's completed PASS and ACCEPT. Update the current header, without rewriting the historical pending Entry 2, to say that ROOTGATE/r1 passed independent replay and the one-scalar head attachment is rejected. The next-discriminator phrase that still proposes testing this same scalar should likewise identify that test as completed.

### 5.2 Minor endpoint wording

Entry 3 says that every FJ late history “starts after a-56.” The earliest permitted history can begin exactly at a-56. Use **“starts at or after a-56”** or **“has no state before a-56.”** The proof's required inequality a-56>128 is unaffected.

### 5.3 Optional source-explicitness for GNP5

The full linked attempt and primary source contain the necessary target-coverage and uniformity guards. For a self-contained Entry 5, add one sentence beside the displayed objective making explicit:

- a proved target-covering finite outer list;
- threshold 0<b-a<90000;
- one licensed x/head/ell at a time, with the upper required uniformly over every licensed x/head and ell=32..44;
- nonroot selected-source phases b<u for the displayed charge budget over j=0,...,u-1.

This is a clarity improvement, not a discovered change to the intended objective. It would also make explicit why the interval charge's index range covers every candidate edge in this GNP6 specialization.

### 5.4 Historical “no genuine cycle” phrase

Entry 2's unqualified sentence that “no ... genuine cycle ... is excluded” is broader than the final precise conclusion. The certificate does exclude a hypothetical target cycle whose designated scalar is this x. The intended statement is that it excludes no other scalar or whole source class and proves no whole-row exclusion.

Entry 3 already gives the correct scope, so this is not a defect in its accepted theorem. If Entry 2 is frozen, preserve it as history and let the current scope remain explicit; if it is still editable, replace that phrase with the narrower formulation.

## 6. Initial disposition before the corrections

After correcting the stale current header, Entries 1–5 are suitable for the stated scoped publication. The minor boundary wording should be fixed; the suggested explicit GNP5 guard sentence improves standalone clarity. No mathematical rework, new source-population exclusion, numerical replay or replacement-root test is needed for these changes.

This review does not assess Entry 6, its compressed small-H test, or any later result. That separate review remains with near_pair_audit.

## 7. Verified corrections and final disposition

I reread the requested small deltas in the revised local file at whole-file blob e96ec653c450ae100d349b5911e7f64d07230126. The file now includes Entry 6 and later return material; this pin identifies the inspected revision and does **not** extend my review beyond Entry 5.

| Initial finding | Checked disposition |
|---|---|
| Stale current header and next discriminator | Resolved. The current header records the independently verified one-scalar certificate and completed scoped dispositions. The next discriminator is the remaining weighted occupied-source/phase-charge upper, not another test of this scalar. |
| Strict “after a-56” wording | Resolved. Entry 3 now says “at or after a−56,” preserving the permitted boundary and the inequality a−56>128. |
| Explicit original coverage and uniformity beside GNP5 | Added and checked. Entry 5.1 requires a proved target-covering list and the upper uniformly over all licensed numerical roots/heads and every stated length. It explicitly rejects a one-arbitrary-root certificate as a full-case exclusion. |
| Historical Entry 2 “genuine cycle” phrase | The historical sentence remains. Entry 3 and the corrected current header control the final disposition: this chosen scalar cannot supply the required canonical high-floor attachment; no other scalar class or whole-row exclusion is claimed. The optional narrower historical wording remains a readability suggestion, not a mathematical defect in the accepted current conclusion. |

The finite-list, near-span and nonroot endpoint guards recommended in Section 5.3 remain present in the linked complete attempt and primary source; the added sentence explicitly carries the central target-coverage and uniformity obligations into Entry 5 itself. No change to the matching objective is required.

**Final disposition: ACCEPT through Entry 5 with no outstanding mandatory correction in the checked assembly.** The mathematical scope and all nonfiring limits in Sections 2–4 remain as stated. I performed only the requested document-delta check: no numerical execution, certificate replay, new research or replacement-scalar search. Entry 6 and its separate acceptance remain outside this receipt.

## 8. Final bounded editorial resolution

I checked the three requested editorial deltas at local whole-file blob ee187c5e6e93c904e636ce5f6faa3dbe1f8c68b8. The earlier source pins, findings and checked dispositions above remain preserved as history.

1. **The optional GNP5 guards are now explicit.** Entry 5.1 specifies a proved target-covering finite outer list, nonroot selected-source phases a<b<u, the strict near-span condition 0<b−a<90000, and uniformity over all licensed numerical roots/heads and every stated length. Its statement that these closed intervals lie within the charge budget j=0,...,u−1 is correct. This completes the source-explicitness recommendation in Section 5.3 without changing the weighted objective or its count distinction.
2. **The historical cycle shorthand is now expressly clarified.** Entry 3 identifies the historical Entry 2 phrase as too broad and states that a hypothetical target cycle with this designated scalar is ruled out, while other scalars and whole source classes remain unexcluded. This resolves the optional wording concern in Section 5.4 while preserving the historical entry and the exact ROOTGATE scope.
3. **The receipt is linked with its proper scope.** The new Entry 7 reference says that this assembly review accepts Entries 1–5 at its recorded revisions and that Entry 6 has a separate exact-draft acceptance. This accurately describes the receipt and does not expand its scope. I checked only that receipt-reference paragraph in Entry 7, not the substantive later material.

**Final checked disposition: ACCEPT through Entry 5; no remaining defect in these three editorial changes.** Entry 6 remains unreviewed by this receipt. This last pass consisted only of reading the specified document deltas and recording their resolution; it involved no research, numerical execution, certificate replay or review of other files.

