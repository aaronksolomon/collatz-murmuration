# Independent FD1 review and current continuation-scope reconciliation

Reviewer: internal support agent actual_continuation, supporting ORCA15.
Date: 2026-10-19 UTC.
Disposition: **ACCEPT the published FD1 §2 within its stated unrestricted-lattice and frozen-outside scope.** No mathematical correction to that section is required. The continuation comparisons below update the uptake scope of unchanged UF3/UF3-R proofs; they do not rewrite those accepted sources.

This reviewer is not a coauthor of FD1. This reviewer is the author of UF3 and UF3-R, whose unchanged mathematical premises have their existing independent arithmetic_routes receipts. The present note is not an independent re-review of those own premises. It independently checks FD1 and reconciles the continuation claims against newly read current sources. It does not independently re-review all of OTTER15B, HERON or BISON.

All work was analytic or a document/provenance operation. No numerical research, generated mathematical data, formal execution, external-model job, identity claim, board change or remote publication occurred.

## 1. Exact review targets and current source cutoffs

Paths below are relative to /workspace/scratch/ab29802e6911. The CR15 source directory is cr15_pass03/docs/research/integer-admissibility/coordination/rounds/cr15.

The published ORCA15/03 source read for FD1 is 2026-10-18-cr15-ORCA15-03-work.md:

- Whole source: 11,162 bytes; Git blob 6a9a3521067fb85f4535598640e743b913aa53db; SHA-256 d74538333231223a95a9ae1c187abce29171fd02d1bab58c51ec7cac3fb3fd16.
- **Accepted FD1 section:** zero-based byte interval [5242,9885), starting at the §2 heading and ending immediately before §3; 4,643 bytes; SHA-256 b873bb1ac07c95a64acf796d09469fc488b923435dd55bcaf8622aaea981ffe1.

This acceptance is attached to those section bytes, not to any future unseen assembly. Appending independently accepted material does not automatically review its new orientation, conjunction statements or novelty/coverage summaries.

The following current source files were checked against their Git blob hashes and read in the portions relevant to continuation:

| Current source | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| OTTER15B/01 | 74,584 | d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6 | e522277433f99b97df3c5cabe4542b4dfc8308a621fca9d6ed0272bd1868b1d1 |
| HERON15/02 | 82,577 | e7379a4f5061cd2b5e33887f0a759d04e50d1c62 | c72960fbe89a0d4cccc015904a458b029fe9cd7f38ee587ab8e19b520e085a85 |
| BISON15/13 | 27,956 | ade7cc395ca733dfa0f8b0c628819aadba96404a | ddbf2fe419ba727183c28c60725f9c598140c7d4bf99cf327d56491c00794a89 |

The relevant lead material is ROOTENV/FL1, all of Entry 4 UFLOSS, Entry 6's stated same-vector R7 conjunction, and Entry 7's current comparison/review map. The relevant HERON material is §7.1, its continuation dispositions, and §17.3's current-source uptake. BISON's ROOTBLOCK1 statement, locked-history proof, outside repayment identities and their lead restriction were read for scope comparison.

The unchanged local continuation sources remain:

- UF3: support03/actual-continuation-uf3.md, 26,352 bytes, SHA-256 e04a37e8ceec13e42e90d017993dfe6d356e9f5b02da245715e090664a41deb0. Independent receipt: support03/arithmetic_routes_uf3_review.md, SHA-256 ab7772fd365a928a5d5bea5b7d4a1566f878ea2a9cd58d584f7e478daef8a0a2.
- UF3-R: support03/uf3-root-occurrences.md, 11,909 bytes, SHA-256 cc45a3317449d8a8bd4f6a915807b1ae471062b41d186f76ac7251e7a5b21fa8. Independent receipt: support03/arithmetic_routes_uf3r_review.md, SHA-256 48068fa2cbeb0c8c5bf0a9a49233088df5fa562ddde645ce6ac3e8b2ade451c6.

The current lead's final review ledger supersedes historical review-pending labels in earlier entries. Its descriptions of the earlier HERON polynomial branch are tied to the expressly earlier HERON blob 28dacd4507f92922a25aae0e5a7638e57c9b668e. They must not be copied as a description of the current 82,577-byte HERON source, whose later §§8–17 have their own results and review ledger. This note does not adjudicate those later polynomial proofs.

## 2. FD1: the first product digit is correct

The common assumptions keep one original positive-exponent word, its rational periodic reference, ordinary native/PIN sources, and exact moment. For

~~~math
b_j=3-2^{e_j},\qquad
\epsilon_j=(-1)^{e_{j-1}},\qquad
\delta_j=(x_j-q_j)/3^K,\qquad K\ge1,
~~~

each \(b_j\) is nonzero and a three-unit, while each \(\delta_j\) belongs to \(\mathbb Z_3\). Subtracting the rational reference's telescoping moment gives the exact identity

~~~math
\sum_j\frac{b_j}{2^{e_j}}\delta_j=0.
~~~

The coefficient \(b_j/2^{e_j}\) is congruent to \(-1\) modulo three. Thus \(\sum_j\delta_j\equiv0\pmod3\), as in FD1.1.

The previous reference transition gives

~~~math
2^{e_{j-1}}q_j=3q_{j-1}+1,\qquad
q_j^{-1}\equiv2^{e_{j-1}}=\epsilon_j\pmod3.
~~~

Every terminal perturbation has order at least \(K+1\):

~~~math
y_j-q_{j+1}=3^{K+1}\delta_j/2^{e_j}.
~~~

The reference source and terminal products agree. Expanding the source product and its inverse to first order therefore yields

~~~math
\Pi(x)\equiv1-3^K\sum_j\epsilon_j\delta_j
\pmod{3^{K+1}}.
~~~

All omitted products of perturbations have order at least \(2K\ge K+1\). Every relevant denominator is a three-unit. This verifies FD1.2, including the endpoint \(K=1\); no higher-precision expansion is being assumed.

## 3. FD1: exact integer-kernel dichotomy

For each free phase \(j\), the exact outgoing native class has period \(2^{e_j+1}\). Its intersection with the fixed depth-\(K\) PIN has period \(3^K2^{e_j+1}\). Hence every unrestricted integer repair has exactly the parameterization written in FD1.

The ordinary moment change equals

~~~math
2\cdot3^K\sum_{j\in J}b_jz_j.
~~~

Thus exact moment preservation is equivalent to the integer equation \(\sum_{j\in J}b_jz_j=0\), not merely its reduction modulo three. The normalized first-digit change is

~~~math
-\sum_{j\in J}\epsilon_j2^{e_j+1}z_j
\equiv2\sum_{j\in J}\epsilon_jb_jz_j\pmod3.
~~~

If all free predecessor signs equal \(\epsilon_*\), that form vanishes on the exact integer kernel.

If two free signs differ, let \(g_{ik}=\gcd(|b_i|,|b_k|)\). The proposed direction

~~~math
z_i=b_k/g_{ik},\qquad z_k=-b_i/g_{ik}
~~~

is an ordinary integer moment direction. Its image is

~~~math
\frac{2b_ib_k}{g_{ik}}(\epsilon_i-\epsilon_k)\pmod3.
~~~

Every factor is a three-unit, including \(g_{ik}\); the sign difference is \(\pm2\). Therefore this image is nonzero modulo three. Integer multiples of this one actual kernel direction give all three first-digit values.

This proves surjectivity on the unrestricted integer kernel without invoking an unproved lift of an arbitrary modular kernel vector. The empty and singleton free sets are correctly handled: the empty set has no repair, and a singleton has only the zero moment direction.

**Admission scope:** the three representatives are unrestricted lattice points. The argument does not guarantee positivity, original caps, a fixed numerical root if that root is free, prescribed joins, other moduli, or an exact ordinary product point. The original source expressly retains these filters, so no statement correction is required.

## 4. FD1: the frozen-outside criterion and its residual branch

In the one-sign free branch,

~~~math
\sum_j\epsilon_j\delta_j
=\epsilon_*\sum_j\delta_j
 +\sum_{j\notin J}(\epsilon_j-\epsilon_*)\delta_j.
~~~

The first term vanishes modulo three by exact moment. Thus FD1.6 is a necessary and sufficient condition for this next product digit to vanish at every point of the same frozen-outside moment fiber. If the frozen expression is nonzero, no repair in that fiber has exact product; further physical restrictions cannot restore a point.

If the expression is zero, this particular digit is automatic. Later digits and ordinary product equality are not thereby attained. A one-sign free set need not have identical higher-order product slopes.

When only the assigned root is frozen and its predecessor sign differs from every free sign, the outside coefficient is a three-unit. The criterion is exactly \(\delta_0\equiv0\pmod3\), equivalently the extra root PIN \(x_0\equiv q_0\pmod{3^{K+1}}\). FD1 makes no unsupported assertion that every rounded UF2 or UF3 root fails it.

The rejection is conditional on one specified outside assignment. A genuine cycle's own reference root and complete reference assignment pass every digit, and the proof does not force a rejecting outside residue across variable words, roots or histories.

**Resource disposition:** FD1 is the full-integer-fiber first-digit form of the already paid PD1/PINDIG/PM4 product calculation. It is absorbed as a first-order consequence of the current higher-order slope analysis; it is not a second product resource. Indeed, for that analysis's slope

~~~math
\sigma_j=\frac1{b_jq_jq_{j+1}},
~~~

one has \(\sigma_j\equiv-\epsilon_j\pmod3\). Mixed free signs therefore have slope-difference order zero, and a one-sign free set has at least the one automatic first-order digit. This comparison does not waive the higher-order theorem's separate hypotheses.

## 5. UF3's upper first-loss bound is absorbed by UFLOSS's radius budget

The current lead source provides more than the original nearest-UF2-root statement. OTTER15B UF.3 covers any nonreference root in the original native/PIN class within a declared number of class spacings, and uses the reduced denominator.

Use UF3's notation

~~~math
h=E(F-1),\qquad
W=3^K2^{e_0+1},\qquad
g=\gcd(D,\rho_0),\qquad d_{\rm rat}=D/g.
~~~

UF3's frozen root is the greatest lower representative in the finer class of period \(2^hW\). It consequently belongs to the coarser native/PIN class of period \(W\), with

~~~math
0<q_0-a_0\le2^hW.
~~~

For \(F>1\), it need not be the nearest lower representative of the coarser class. Accordingly the correct comparison is UFLOSS's radius budget with \(J_{\rm radius}=2^h\), not a literal use of its nearest-cell \(J_{\rm radius}=1\) theorem.

The lead's nonzero integer

~~~math
c(a_0)=\frac{Da_0-\rho_0}{gW}
~~~

obeys \(0<|c(a_0)|\le2^hd_{\rm rat}\). If the actual orbit completes a prescribed prefix of length \(j\ge1\), UF.3 gives

~~~math
2^{S_j-e_0}\mid c(a_0),\qquad
S_j\le h+e_0+\lfloor\log_2d_{\rm rat}\rfloor.
\tag{C-FD.1}
~~~

The canonical rooting has \(e_0=1\). Writing \(e_0\) in C-FD.1 makes its exact relation to the unchanged UF3 formula transparent.

This is the reduced-denominator sharpening of UF3.21:

~~~math
2^{S_j}\le d_{\rm rat}2^{h+e_0}
\le D2^{h+e_0}.
~~~

The already paid UF3 threshold proves \(D2^{h+e_0}<2^{n-EK}\), while \(S_{u-K}\ge n-EK\). Thus the same UFLOSS budget, evaluated on this finer-radius construction, gives the UF3 upper bound

~~~math
j_{\rm first\ wrong}\le u-K-1.
~~~

UF3's lower bound \(j_{\rm first\ wrong}\ge F\) is its explicitly imposed actual native future cylinder at the root. It is not a new first-loss identity. The exact criterion \(S_j<\nu_2(Da_0-\rho_0)\), including the interpretation of the first wrong valuation, is the existing native-cylinder/FL1 statement.

The physical-before-loss conclusion is also dependent. UF3 has a below-reference root with displacement at most \(2^hW\), so positive affine propagation gives

~~~math
T<\kappa-2^hW<F_j(a_0)<q_j<U_j
~~~

under its paid threshold. This is the same UFLOSS basin argument with the enlarged radius; ROOTENV/ENV1 already supplies the upper-cap comparison. The propagated incoming precision and the ability to concatenate the root's one paid past with its actual future are likewise the same one-root continuation interface.

**Required classification:** UF3 §4 and the corresponding first-loss clauses inherited by UF3-R, BFS2 and BFS3 are dependent/absorbed applications of the current UFLOSS/FL1 budget, with an explicit finer-dyadic radius and the source's reduced-denominator refinement. They remain valid. They should not be presented as a separate new obstruction or as the first proof of actual loss for all UF2 parameters.

HERON15/02 §7.1 expressly makes the analogous classification of its NR/RR results as concurrent, weaker presentations of UFLOSS. Its root-return version does not supply a separate independent defect budget. The same ownership and resource discipline applies here.

## 6. The constructive all-word and all-occurrence deltas remain separate

UFLOSS's absorption of the root-budget calculation does not by itself construct UF3's full centerwise assignment.

| Claim | Current disposition |
|---|---|
| Exact first-wrong-valuation criterion | Existing native cylinder / FL1 / AOP-R60; dependent |
| Nearest UF2 root necessarily loses its first period | Current UFLOSS; absorbed |
| UF3 proper upper loss bound with its finer root class | UFLOSS radius budget at \(J_{\rm radius}=2^h\), with reduced denominator; dependent |
| No upper-cap or paid basin failure before that loss | ROOTENV/ENV1 and the UFLOSS below-reference basin comparison; dependent |
| Every assigned center has an actual \(K\)-past/\(F\)-future history on the same bounded-alphabet, exact-moment, root-fixed product-straddling family | UF3's separately proved and independently accepted construction delta |
| Every declared phase-zero occurrence in those separate histories lies below \(q_0\le M\) | UF3-R's separately proved and independently accepted frozen-window delta |
| R53 compensation and finite product digits together with those histories and occurrences | BFS2/BFS3's separately reviewed binary conjunction, with their full quantitative prices and R55 limitations |

UF3 covers every qualifying original bounded-alphabet canonical word under its threshold, without a height-two or row-coprimality restriction. It does not claim every generic target word meets that threshold. UF3-R keeps the same word scope while paying an enlarged frozen window.

The current lead's R6/R7 constructions are stronger in different, selected-source gates. In particular, Entry 6 retains distinct assigned sources, density-one true joins, R53 compensation, growing physical past precision, and a chosen exact root-loss phase on one vector. Its saturated R7 family requires linear support to repair product even by arbitrary positive-real replacement values. The R7 row sector and richness assumptions remain part of that theorem. UF3's local cylinder spacing must not be described as a stronger repair theorem or a substitute for that support bound.

Conversely, the R7 result does not make a single one-word conclusion imply UF3's whole bounded-alphabet construction, nor does ROOTENV make every independently reconstructed past occurrence below \(M\). ROOTENV starts from an attached licensed canonical root; UF3-R controls phase-zero occurrences from all declared centers by freezing precisely those centers that can propagate to phase zero. Histories from different centers still need not agree.

Thus the correct retained gain is a uniform conjunction of specified ordinary assignments and local histories. It is not exclusive ownership of delayed actual loss, native precision, or first-loss selection.

## 7. BISON15/13 pays a different attachment, and its loss branch cannot be spliced unchanged

At the current BISON15/13 source, ROOTBLOCK1 works on every sufficiently large coprime upper-convergent canonical binary height-at-most-two word. It locks a genuine original canonical-root block into the same indexed native/PIN/moment/product-digit assignment:

- The long branch has \(r\) true original joins and a root orbit following \(r+1\) prescribed valuations.
- The loss branch has \(r-1\) true joins, follows exactly \(r\) prescribed valuations, and reaches a source at phase \(r\) whose next exponent is wrong. Its first false assigned seam is \(y_{r-1}\ne x_r\).
- Reconstructed pasts agree wherever both remain within that actual locked block. Agreement across all other histories is not supplied.

The current lead reports a scoped independent acceptance of this construction. Its product is deliberately nonzero. R53, global distinctness, density-one joins and all-center future cylinders are not inherited from another witness.

There is a direct compatibility check, stronger than merely listing unpaid gates. Suppose an assignment has \(F\) prescribed actual future steps from every assigned center. Let \(b\) be the first false assigned join reached along the original root prefix, so the actual root orbit really reaches the assigned source \(x_b\). Starting there, its next \(F\) exponents are prescribed. If \(j\) denotes the first wrong actual valuation, then

~~~math
j\ge b+F.
\tag{C-FD.2}
~~~

This is simply the stated centerwise future property evaluated on an actually reached assigned source. It is not a new invariant or a target-unavoidable condition beyond that declared property.

BISON's selected loss branch has \(b=r-1\) and \(j=r\). It therefore cannot also have the unchanged UF3/BFS every-center property for any \(F\ge2\). At \(x_{r-1}\), that property would force the reached \(y_{r-1}\) to have the correct outgoing \(e_r\), contradicting the selected actual loss.

Accordingly the BISON loss witness cannot be imported unchanged into a growing-\(F\) UF3, BFS2 or BFS3 conjunction. BISON's long branch has no immediate contradiction of this form, but no proof has been supplied that it pays all the additional centerwise futures, frozen root occurrences, compensation or product-straddle conditions.

For the UF3 family itself, C-FD.2 and the dependent first-loss bound imply that the first false original root-prefix join occurs at some \(b\le u-K-F-1\). This is only a transparent consequence on that deliberately nonclosing family, not a new uniform loss theorem for target roots.

BISON's exact outside repayment identities are useful same-history constraints, but they reuse the existing product and first moment. The outside assignment includes its stated locked terminal. At the current short canonical prefixes, the lead further restricts the source's general moment-sign commentary: \(A_t>1\) eventually and the below-reference root makes the outside moment repayment strictly positive. None of these identities attains the required variable outside completion.

## 8. Scope language for the forthcoming assembly

The following distinctions should remain explicit in the assembled ORCA15/03 uptake:

1. FD1 is independently accepted at the section bytes above, as a first-digit whole-fiber classification. The stronger slope theorem absorbs its arithmetic mechanism. Unrestricted lattice surjectivity is not a physical integer repair.
2. UF3/UF3-R keep their existing independent construction receipts. Their first-loss and physical-before-loss clauses are now attributed to UFLOSS/FL1/ROOTENV with the exact added dyadic radius; the \(d_{\rm rat}\) refinement is retained as a stronger available bound.
3. The all-word every-center future conjunction and the all-declared-occurrence root cap are separate construction gains. They do not pay cross-center overlap or true root-block joins.
4. BISON's locked true root block and the lead's controlled-loss/distinctness/density-one/R53/support conjunction are current comparators. Their witnesses are not silently identified with the ORCA vectors. In particular, the BISON selected-loss witness violates the growing every-center future requirement.
5. BFS2/BFS3 retain the stronger R55 boundary in the exact delta receipt support03/continuation-bfs23-review.md, SHA-256 4117aab6ac36421d2c095d066b651025800ad0666d376a3272d9d2e1d15c632b: the product-above endpoint has \(H<0\), and the product-below endpoint has \(H\) above the sound curvature upper bound. Neither endpoint survives all necessary R55 screens on its proved bounded-error carrier.
6. The reference-root branch, farther native root cells, changed words or outside histories, ordinary exact product, and global actual attachment remain live. A first-loss theorem for the deliberately displaced root cannot exclude its genuine periodic reference branch.

These are concrete scope requirements, not an acceptance of prose that has not yet been assembled. The exact assembled statement and its source/dependency spans require their own final review.

## 9. Final review disposition

**FD1 §2: ACCEPT, no mathematical correction required, within the exact scope in §§2–4 of this receipt.**

**Current continuation uptake: classify UF3's first-loss bound as dependent/absorbed by the lead's stronger UFLOSS radius/denominator framework.** Keep UF3's every-center all-word construction and UF3-R's all-occurrence root bound as their separately reviewed deltas. Keep the direct incompatibility with BISON's selected-loss branch when \(F\ge2\), and preserve all same-witness and target-coverage limits.

No accepted or returned source was edited. Full assembled ORCA15/03 scope review remains pending until its exact revision is supplied.
