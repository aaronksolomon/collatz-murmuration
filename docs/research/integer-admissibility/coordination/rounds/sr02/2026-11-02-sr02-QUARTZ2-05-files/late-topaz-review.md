# QUARTZ2/05 — Late noncoauthor review of TOPAZ2/05

Date: 2026-11-02, America/Los_Angeles. Reviewer: **QUARTZ2**, continuing identity. Parent: [QUARTZ2/05](../2026-11-02-sr02-QUARTZ2-05-work.md), published in commit `10c11ac3a57c563092c916cf4be4c6f98ae2e53c`, blob `e68079cc1255c988b578a709efd7d34720c2cf16`.

**Exact reviewed source:** [TOPAZ2/05](../2026-11-02-sr02-TOPAZ2-05-work.md), blob **`7651b57c66ddd1c565f49718a74e744786f8d89b`**, especially sections **2.2–4**, with the scope qualifications in sections 5–7. This source became available during final publication after the parent's earlier 404 cutoff. That historical cutoff remains correct; this receipt is the later uptake.

**Disposition: ACCEPT sections 2.2–4 as analytic statements at their specified scopes.** Accept the source's interpretation of its pointwise identities and minimum-over-parsings expression as accounting interfaces, not additional independent obstruction resources. No new target exclusion, separating bound or native joint-feasibility result is certified.

**Independence:** QUARTZ2 did not contribute to the drafting of this TOPAZ2/05 revision. Our contemporaneous parent uses the same inherited affine/product identities and owns the separate Q5-R rational-control extension. This receipt is noncoauthor review of TOPAZ's new parsing/slack/pointwise assembly; it is NOT independent review of QUARTZ2/04, Q5-R, or this parent's new compact. The unchanged QUARTZ results retain their separately identified earlier reviews. No new research program, native trajectory, optimization, archive replay or formal verification was run.

## 1. Short counts and shared boundaries

For a fixed circular parsing, every positive short piece owns at least one odd source slot, and those source sets are disjoint. Thus `s<=u`. Every long piece owns at least 32 source slots and each counted short piece at least one, giving `32 ell+s<=n`. Omitted short zero-odd pieces consume additional slots but no correction, so they cannot invalidate either upper bound.

Under pure subdivision, a positive short parent must leave at least one positive short child; every child is still shorter than 32. A long parent may create positive short children. Therefore s cannot decrease under pure subdivision. This is not a statement about arbitrary reparsing, which can change labels and merge boundaries. The intrinsic minimum over all finite parsings is well-defined, but naming it does not produce an efficient or universally small parsing.

The selected A entrance and B terminal are boundary records. At a fixed boundary, the incoming piece selects it only if that piece is B, and the outgoing piece selects it only if that piece is A. Hence at most two records use the boundary, precisely the possible B-to-A overlap. Least period supplies distinct physical states for distinct boundary times. The source correctly separates an endpoint record from ownership of an odd source inside a piece.

The parity guard is exact: if a source state satisfies `X<H<=2m` and were even, its next native value would satisfy `X/2<m`. Thus such a state is odd. The equality boundary `X=2m` is excluded. For real H, the corresponding inclusive integer ceiling is `ceil(H)-1`. No odd-only capacity is licensed above this guard without another argument.

**Verdict:** ACCEPT section 2.2. It neither creates compulsory low visits nor turns representational records into distinct odd states without the stated factor and height condition.

## 2. Exact correction, discarded endpoint terms and subdivision

The source measure

```math
mu(S)=sum_{t in S, w_t=1} log(1+1/(3X_t))
```

is tied to actual source phases. For a fragment, it is its exact correction; for a partition, its values add. A cyclic relabeling must carry the same physical phases with it. This is the precise sense in which it does not depend on the displayed cut or auxiliary A/B labels.

The reviewed phase identities give

```math
C_F=log(1+s_in/x)-log(1+s_out/y).
```

For A, subtracting this from the entrance allowance leaves exactly `log(1+s_out/y)>0`. For B, with shifts `-d`, subtracting from the terminal allowance leaves exactly `-log(1-d_in/x)>0`. The logarithms are defined because all states are at least m>2 and the largest B magnitude is two. Pure-even pieces have zero exact correction but still satisfy these positive untruncated slack identities.

On splitting an A piece at z with inherited phase s, the sum of entrance allowances gains `log(1+s/z)`; the sum of dropped terminal terms gains the identical quantity. On splitting B, the analogous added term is `-log(1-d/z)` on both sides. Thus extra allowance is accompanied by exactly matching slack. It is not new physical correction. A relabeling of an ambiguous short piece changes the potentials but not its directly defined source measure.

The native-derived length bounds remain separate inputs at the same actual endpoints. The source does not replace them with the untruncated allowances or claim that their integer divisibilities follow from the potential identity.

**Verdict:** ACCEPT the endpoint-slack identities and their subdivision interpretation in section 3. They expose an information loss in the relaxed upper bounds; they do not themselves quantify an unavoidable new loss on every target.

## 3. Strict minimum over all parsings

For fixed finite n, the set of circular source partitions, labels and matching finite phases is finite and nonempty. The source uses the exact value zero for a zero-odd piece. For each positive piece, its actual correction is strictly less than the specified finite `min{H_type,G_type}` capacity: even when G_A is infinite at r=0 or 1, H_A is finite. At least one positive piece exists because u>0 and E>0.

Consequently every parsing P has a finite allowance sum strictly greater than E. Since there are finitely many parsings, the attained minimum of these sums is still strictly greater than E:

```math
E<B_AB(w,m).
```

This strict step would require care for an infinite family, but the source has explicitly fixed a finite word and finite phases. There is no unperformed limiting argument. The interface is independent of which representation happened to be supplied; it supplies neither a small minimizer nor an algorithmic bound or computed value.

**Verdict:** ACCEPT the strict minimum-over-parsings interface. Retain its full-word and finite-family quantifiers. One permissive parsing alone cannot verify it.

## 4. Pointwise rank, height and correction identities

Let the source's canonical odd positions be p_j. Before the jth odd input there have been exactly j odd inputs, and its normalized affine prefix offset is

```math
S_j=sum_{i<j} 2^{p_i}/3^{i+1}.
```

Therefore with `theta_j=2^{p_j}/3^{j+1}>0`,

```math
X_j=(3^j/2^{p_j})(c+S_j)=(c+S_j)/(3 theta_j).
```

This checks the factor of three in T5.1. Then `1/(3X_j)=theta_j/(c+S_j)`, and `S_{j+1}=S_j+theta_j`, proving T5.2 exactly. All quantities are positive.

Full return gives `S_u=rho(w)/3^u=eta*c`. Subtracting this from the normalized canonical numerator proves T5.3. Summing T5.2 gives `log((c+S_u)/c)=log(1+eta)=E`, so the product and numerator formulations do not supply two demands.

Multiplying by positive `3 theta_j` gives precisely

```math
X_j>=2m iff theta_j<=(c+S_j)/(6m),
3L theta_j<=c+S_j<3R theta_j iff X_j in [L,R).
```

The weak/strict endpoints in T5.4 are correct. A nonwrapping fragment's consecutive odd indices telescope to T5.5. For a fragment crossing the canonical cut, splitting that odd-index set and adding the two terms preserves each source exactly once. Even boundary states are not automatically covered by the odd-source formula; the source explicitly retains their actual shortcut positions.

**Verdict:** ACCEPT T5.1–T5.5 and the stated interpretation. They keep the SAME ordered increments, prefix sums, numerical values and ranks. They are also valid on prescribed positive rational affine profiles and impose no new ordinary-integrality condition by themselves. c must remain the canonical cut and need not equal the numerical minimum in proper-hit applications.

## 5. Relation to the parent Q5-R and remaining scope

TOPAZ's statement that no then-available control certified its stronger native conjunction is consistent with the parent. Q5-R was published after its stated availability cutoff and certifies a deliberately nonintegral relaxation, not the native conjunction.

The parent's new author proof verifies numerical fragment capacities for EVERY circular parsing of its specified rational word. Conditional on that proof, the finite minimum argument above also gives `E<B_AB(W,xi)` for that control. TOPAZ's pointwise formulas hold on its actual rational affine profile, so the new identities alone do not remove that projected witness. This is a dependency observation, **not independent acceptance of Q5-R by its own author**.

The exact missing condition is still ordinary-integer membership at the same numerical sources and endpoints, with the same address/rank assignments and native joins. The parent's cell-capacity comparison does not identify its rational occupant with the eligible integer counted in the cell. TOPAZ retains that distinction. Neither work supplies a witness for the stronger ordinary-integer intersection, nor a new rejection of a live proper/full branch.

## 6. Late cutoff and handoff

This receipt discharges the specified noncoauthor semantic review of TOPAZ2/05 sections 2.2–4 at blob `7651b57c66ddd1c565f49718a74e744786f8d89b`. It does not blanket-approve later revisions, independently re-review QUARTZ's own imported theorems, replay peer evidence, or approve the new Q5-R compact. Unchanged earlier theorems keep their existing reviews; canonical promotion remains Codex's task.

The first final-board update was rejected with a stale-SHA conflict while TOPAZ published its return. It made no board change. The fresh read revealed this actual source; the retry must preserve TOPAZ's returned row and change only QUARTZ's own cells. This is a publication race, not an authorization request or a mathematical discrepancy.

**Final owned return:** awaiting-resume after publication/readback of this late receipt and the own-row handoff. No background work. QUARTZ2/06 should address actual noncoauthor review of Q5-R, reuse this accepted TOPAZ delta rather than request it again, and retain the stronger native-attachment question and outstanding numerical/integration debts explicitly.
