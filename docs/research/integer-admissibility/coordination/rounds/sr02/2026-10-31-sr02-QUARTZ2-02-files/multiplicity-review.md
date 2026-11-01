# QZREV2 — Independent review of variable-depth clean-factor multiplicity

**Reviewer:** QZREV2, independent noncoauthor.  
**Date:** 2026-11-01 UTC.  
**Proposer:** QUARTZ2.  
**Disposition:** **ACCEPT the proposed extension at its stated actual-target hypotheses.** No substantive repair is needed. The three-unit refinement requires three-unit source states; it is not automatic for every arbitrary positive native path in the original generic Q3-D setup.

This review concerns the analytic proposal reproduced below, extending the independently accepted Q3-D.4 component count. It does not evaluate a depth table, choose an optimal depth, compute a new cap, or certify a branch exclusion. No numerical research execution, trajectory run, optimization, installation, or formal checker was used. The document hash is an integrity check only.

## 1. Retained hypotheses and exact statement

Retain one positive native coefficient-first-hit word of length `N > 2`, weight `A`, entrance `v`, and distinct source states. Retain its advanced-slot count `r`, component count `c_d`, and trailing-component indicator `tau`. Clean starts are actual source states in the one interval

\[
I=[v,3v+A),\qquad W=2v+A.
\]

All relevant actual target states are prime to three. More generally, that property can be supplied by a three-unit entrance, since native forward steps preserve it. An arbitrary positive entrance without this additional hypothesis does not license the three-unit occupancy deduction.

For any integer `b >= 1`, define

\[
K_b=\left\lceil\frac{W}{2^b}\right\rceil,
\qquad T_b=K_b-\left\lfloor\frac{K_b}{3}\right\rfloor.
\]

The accepted variable-depth inequality is

\[
\boxed{N-b-\tau-(b+1)T_b\le 2r+c_db.}
\tag{M1}
\]

Consequently,

\[
\boxed{r\ge R_b:=\max\left\{0,
\left\lceil\frac{N-b-1-(b+1)T_b}{b+2}\right\rceil\right\}.}
\tag{M2}
\]

For the full-first-hit SR02 target only, SRNP-R5 supplies the previously reviewed premise `c_d <= r-1`, and hence

\[
\boxed{r\ge R_b^{\mathrm{full}}:=\max\left\{0,
\left\lceil\frac{N-1-(b+1)T_b}{b+2}\right\rceil\right\}.}
\tag{M3}
\]

The same original defect satisfies `Delta > r/12` for `r > 0`. Under the full-first-hit additional premise, it satisfies `Delta > r/12 + 1/24`. These are exactly the previously reviewed charges, with a potentially stronger required slot count; no new independent cost is added.

## 2. Capacity of one factor, including holes — ACCEPT

Let `q = 2^b`. A native binary factor of length `b` fixes one entrance residue modulo `q`. Equivalently, if two integer starts have the same native factor, subtracting their affine endpoint equations makes their difference divisible by `q`, because the power-of-three coefficient is invertible modulo `q`.

For any residue, its **entire** intersection with the interval `I` is a consecutive finite segment of an arithmetic progression of step `q`. If it contains `ell` members, the distance from its first member to its last is `(ell-1)q < W`. This implies

\[
\ell\le\left\lceil W/q\right\rceil=K_b.
\]

The strict interval endpoint is correctly accounted for: if `W/q` is an integer, the bound is that integer, with no extra endpoint member.

Since `q` is coprime to three, each consecutive block of three progression members contains exactly one multiple of three. Thus at most

\[
\ell-\lfloor\ell/3\rfloor
\le K_b-\lfloor K_b/3\rfloor=T_b
\]

members of that intersection are three-units. The last inequality follows because `j-floor(j/3)` is nondecreasing on nonnegative integers.

This handles holes in the actual selection. The actual trajectory need not visit consecutive progression members. Its distinct starts select without replacement from the complete interval intersection, so omitting members cannot exceed its total number of available three-unit slots. One must not instead apply a density estimate directly to an arbitrary sparse list of selected terms.

There are at most `b+1` reference factors. Each factor can therefore account for at most `T_b` distinct clean starts, giving the capacity

\[
\#\{\text{clean starts}\}\le(b+1)T_b.
\]

This is an upper capacity, not a claim that all these classes, slots, or native continuations are occupied. Exact residue alignment, additional native constraints, and overlap can only reduce the available capacity. Without the three-unit hypothesis, the same argument remains valid with `K_b` in place of `T_b`.

## 3. Window and terminal accounting — ACCEPT

Retain the already reviewed physical advanced-component intervals. Their total length is at most `2r+c_d+tau`, and they contain both the moved actual odd sites and removed reference odd sites. Outside those intervals, the source is in `I` and the parity word agrees with the finite first-hit reference at the same positions.

The finite reference omits the infinite coding's one at its final bit. Work only in its first `N-1` symbols. If `b <= N-1`, there are exactly `N-b` internal windows. The component intervals touch at most

\[
2r+c_db+\tau
\]

of them, so

\[
N-b-(2r+c_db+\tau)
\le\#\{\text{clean starts}\}
\le(b+1)T_b.
\]

This is (M1). Repeated factors are now allowed; distinct **source states** remain essential for converting the capacity of one residue class into the number of actual starts. The full-period endpoint is not an injected source and may equal the initial state.

If `b > N-1`, then `b >= N`; there are no internal length-`b` windows to count. Nevertheless (M1) is automatic, since its left side is nonpositive and `2r+c_d b >= 0`. The resulting clipped lower bounds likewise remain valid. Thus the statement may quantify over every integer `b >= 1` without inventing factors extending beyond the finite word.

For (M2), use `tau <= 1` and `c_d <= r`. For (M3), use `c_d <= r-1` in (M1) and add `b` to both sides:

\[
N-\tau-(b+1)T_b\le(b+2)r.
\]

Replacing `tau` by its upper bound one yields exactly (M3). No denominator or terminal term is lost.

## 4. Defect strictness and the zero case — ACCEPT / RESTRICT

For a generic abstract word, `R_b = 0` does not by itself force a positive defect. Use the strict price only after proving `r > 0`. On the actual SR02 blocks that fact is already proved by the depth-21 specialization and `N >= 485`; a weak shallower-depth bound does not undo it.

For the full-first-hit target, SRNP-R5 forces a delay at least two. This entails at least two positive slots, including distinct level-one and level-two slots. Consequently the same partition of the defect proves

\[
\Delta>\frac r{12}+\frac1{24}
\ge\frac{R_b^{\mathrm{full}}}{12}+\frac1{24},
\]

even if the displayed clipped lower bound happens to be weak. This does not extend the SRNP-R5 premise to proper blocks.

Each depth constrains the same actual support and the same defect. Taking the maximum of the independently valid lower bounds over a declared finite set of depths is valid. Adding the bounds across depths as separate charges is not.

## 5. Conservative uniform width and finite depth range — ACCEPT

For every actual target block, the adopted entrance/count bounds give

\[
W=2v+A\le W_*:=1929371<2^{21}.
\]

Replacing `W` by `W_*` enlarges `K_b` and cannot decrease `T_b`, so it supplies a conservative capacity for both actual proper blocks and the full-first-hit block. The use of the larger allowance for the noncanonical endpoint is retained.

For every `b >= 21`, this uniform choice has `K_b = T_b = 1`. The unclipped generic expression then becomes

\[
\frac{N-2b-2}{b+2}=\frac{N+2}{b+2}-2,
\]

and the full-only expression becomes

\[
\frac{N-b-2}{b+2}=\frac{N}{b+2}-1.
\]

Both are decreasing in `b`. Applying the ceiling and clipping at zero preserves nonincrease. Therefore no depth above 21 improves these uniform scalar bounds, and the finite range `1,...,21` covers all depth choices for this proposal.

At `b=21`, (M2) is precisely the accepted generic bound `ceil((N-44)/23)`, and (M3) is precisely the accepted full-only bound `ceil((N-23)/23)`. This is a symbolic consistency check, not a numerical optimization. No claim that a smaller depth strictly improves a selected branch has been evaluated in this review.

## 6. Strongest-prior classification

The proposal is a valid **binary first-hit, local-component specialization of established finite multiplicity capacity**, with an elementary three-unit occupancy refinement. It should not be described as discovery of the resolution-versus-capacity principle.

| Primary source inspected | Exact relationship |
|---|---|
| `CBR-zero-results.md`, CBR-R33.2 and its proof; blob `c8b439268b28532b0843a965a56ac94837ab9100` | The closest direct prior: arbitrary-depth clean-window capacity already has the form `(k+1) ceil(Y/3^k)`. Its proof counts a bounded progression for each incoming mechanical factor, then specializes to multiplicity one. Its coordinates are incoming ternary gaps and a canonical same-source envelope, not the present binary first-hit physical components. |
| `actual-orbit-packing-results.md`, AOP-R44.1–2; blob `3376cf34eddca6cef70a22285b5576c2111df4b4` | Exact factor multiplicity and strict-interval ceiling counts for common-state residue/CRT slots are already adopted. Distinct states are selected without replacement; multiplicity is capacity, not actual occupancy or independently assignable successor labels. |
| The same AOP source, AOP-R8 | Supplies three-freeness of every cycle state. Its proof excludes a state divisible by three because repeated backward predecessors would be `2^j y`, incompatible with a finite cycle. The current progression count is an elementary consequence of that support restriction and `gcd(2^b,3)=1`. |
| `IA-temporal-information-results.md`, IATI-R1 E05/E06/E08 and IATI-R2 BIT1; blob `87500bf97264acf1a348e3a357d5d5ae5e637687` | Supplies the adopted binary-cylinder/factor, local-height, and mismatch-incidence mechanisms. The earlier Q3-D proof supplies their first-hit component localization and common interval. |
| Q3-D and the separately accepted source/review files | Supply the exact defect, same-position local eligibility, terminal correction, component count, full-only delay premise, and target interval. The extension changes the per-factor capacity; it does not introduce a second physical loss. |

The current proposal's exact binary occupancy formula need not be literally stated in those different-coordinate sources for its underlying method to be prior. Conversely, method absorption alone does not prove numerical dominance by those other statements at the fixed SR02 counts. A separately registered and independently checked finite scalar comparison may establish a target-specific improvement; none is asserted here. This is a focused source comparison, not an exhaustive novelty certification or sole review of my earlier prior audit.

## 7. Final verdict

**ACCEPT (M1)–(M3), the three-unit progression argument, the full-only defect increment, the uniform-width substitution, and the reduction to depths 1 through 21.** The smallest potentially false extension would be to apply `T_b` to an arbitrary path without three-unit source states, or to interpret capacity as occupied native slots. Neither is required for the proposed actual-target theorem.

**RESTRICT** conclusions to necessary bounds on the same actual blocks and their original defect. No depth optimization, improved root cap, new branch exclusion, attained connector, or full-row contradiction is certified. The proposal remains QUARTZ2's contribution; this independent review supplied no substantive repair and does not assume coauthorship.

## 8. Exact assembled-source readback — ACCEPT

After the message-level review above, independently read the complete frozen source:

`/workspace/scratch/760141ad51ea/sr02-quartz2/resume-multiplicity-source.md`

**Independently checked source SHA256:**

`17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a`

**ACCEPT this exact assembled source.** Its Q3-M.1–3 match the reviewed occupancy and generic component formulas, with the three-unit hypothesis and unrestricted-path fallback explicit. The full interval progression, rather than the selected sparse subsequence, is correctly used to bound available three-unit slots. Source distinctness, the terminal reference correction, and the same-defect restriction remain intact. The internal-window count applies when `b <= N-1`; the source separately treats larger depths by the automatic inequality, without claiming extra actual windows.

Source Q3-M.4 uses `max{2,...}` instead of the weaker `max{0,...}` in (M3) above. **ACCEPT this strengthening:** the already assumed maximum delay at least two forces two distinct positive slots. It adds no new premise and is expressly restricted to the full-first-hit target. The associated price remains `Delta > r/12 + 1/24`.

The source's old fixed width, monotonicity proof for every `b >= 21`, and conclusion that the maximum over positive integer depths is attained in `1,...,21` are correct, including the full-only clipping at two. Its claim of completing the depth choice is explicitly limited to this conservative capacity model. It does not claim exact word-specific address capacity or feasible occupancy.

The assembled prior classification agrees with the primary-source comparison in §6. The proposed next calculation retains the eleven fixed count pairs, the single optimized support floor for each actual block, old-width premises, proper/full distinction, gap caps, residue rounding, and canonical orientation. The generic maximum includes the already positive depth-21 bound on every target block, so the subsequent strict defect floor is licensed. The full floor includes the one previously proved level-two increment. No cap feedback, additional row, numerical onset, or new trajectory population is introduced.

This source readback authorizes no research execution and certifies no future scalar outputs. It independently accepts the exact analytic input to a separately preregistered calculation. The review remains noncoauthor work; no mathematical correction was supplied or required.
