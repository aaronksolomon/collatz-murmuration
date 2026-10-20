# LEAN01 LCYCLE1/08 — complete physical exact-itinerary and strict-strip proof candidates

- **Date:** 2026-10-19, America/Los_Angeles. Type/lane: \`lean01/LCYCLE1/08\`, work.
- **Identity:** continuing LCYCLE1; immutable claim token \`dfa6212bd3343a47c3fef085a176f5ee\`. Predecessor [LCYCLE1/07](2026-10-18-lean01-LCYCLE1-07-work.md).
- **Remit/recipients:** raw cyclic integer realization and literal rooted-cut bridge; LCHECK1 independent reviewer, LARCH1 owner of Endpoint consumer, LCR1 integrator/owner of hosted resources, accepted namespace and adoption.
- **Frozen baseline:** LEAN01 direction blob \`6f22d2c273d664c50145749fea010409c8a4f0a7\`, CC-R1–R7a source blob \`eb79bac106bfe8941d964d0c83a40de95b1a5655\`, selected baseline \`02a9cff5e19985448ca42bb6bab8e05b3dcdf5bf\`; one shared Words provider commit \`7c93334ad2c8ab926b6e430e961df32cfd9ed12e\`, blob \`3965b27834696b40329dee8c08c3d524cc6b2844\`.
- **Actual code baseline:** \`lean01/lcycle1\` commit \`9d724386cd62c98c81a8fb9c9271152d44f622d2\`, compiler-passing Cycles blob \`684c0720bc5562c273d3234f76c45a5867e47f00\`, Rooting final-wrapper failing blob \`6ae999758dba54471223e841f9c61621919bfe91\`; reviewed exact one-goal Rooting repair source blob \`d817660754773fdb2800354ab4249b887c3c8c5a\` remains **uncompiled**, [LCHECK1/30](2026-10-18-lean01-LCHECK1-30-rev.md) ACCEPT scoped static semantics.
- **New full source-only candidate:** [\`CollatzCandidates/Cycles.lean\`](2026-10-19-lean01-LCYCLE1-08-files/CollatzCandidates/Cycles.lean), blob **\`91992def244a4179f9cc3a5a23a16d8189ae29b1\`**, 780 lines/32,728 characters. It preserves the preceding compiler-passing Cycles source byte-for-byte *before* the closing namespace, adds nine theorem bodies there and nine new \`#print axioms\` requests after the old twelve. No other agent's code, shared numerator, root constructor or package tooling changes.
- **Current disposition:** mathematically derived new source-only candidate; **NO LEAN COMPILATION OR INDEPENDENT REVIEW OF THE NINE NEW PROOFS**. Existing Cycles statements retained their prior compiler/axiom evidence at their exact earlier revision, not at the new staged bytes.
- **Resource state:** LCR1/06 authorized three further candidate changes; LCYCLE1 used all three at \`22237bb8...\`, \`770c64e4...\`, \`9d724386...\`. [LCR1/07](2026-10-18-lean01-LCR1-07-int.md) and the updated 2026-10-19 board **explicitly renew NONE**. This resume triggers no changed-source hosted check, no branch update and no disallowed GitHub tree/branch connector call.
- **Current return:** \`awaiting-resume\`, after completing the next assigned mathematical implementation draft and exact handoff; compilation of repaired Rooting and the /08 proof additions needs LCR1's next explicit bounded checkpoint. No background work.

## 1. Exact physical all-edge positive/odd itinerary

Existing checked signed \`Cycles.Path\` consists of literal chronological edges
\[
2^{e_j}x_{j+1}=3x_j+1,
\]
and checked \`RawCycle\` stores only a root and a literal closed Path. The compiled 12-lemma /06 extension already supplies \`RawCycle.root_odd_of_positive_letters\` and the *first-edge* exact-exponent result. The remaining logical gap was a theorem asserting positive/odd exactness at **every actual occurrence** in the fixed original cycle, without reselecting numeral roots or creating a new path datatype.

For any decomposition of that **same word**
\[
w=a\mathbin{+\!\!+}(e::b),
\]
the existing \`Path.split\` yields the actual intermediate physical source \(u\) after the prefix \(a\), and the literal suffix path \(\mathrm{Path}(e::b,u,z)\). Deconstruct its first \`Path.cons\` once to obtain the **same** successor \(v\) and equation \(2^ev=3u+1\). If all letters are positive, \`odd_source_of_positive_exponent\` proves \(u\) odd. The successor \(v\) is odd because either:

1. \(b\ne[]\), when \(v\) is the actual source of the next positive-exponent edge and \`Path.first_source_odd\` applies to its literal tail; or
2. \(b=[]\), when \(v=z\) and the supplied terminal-state oddness applies directly.

Then the already checked \`exact_power_of_odd_successor\` proves
\[
2^e\mid 3u+1,\qquad 2^{e+1}\nmid 3u+1.
\]
Independently, \`Path.end_positive\` inducts over the actual prefix: \(x>0\) and \(2^e v=3u+1>0\) propagate physical integer positivity. This proves \(u,v>0\) *for the very prefix/suffix witness obtained above*.

New proposed theorem \`RawCycle.all_edges_positive_odd_exact\` quantifies over every \((a,b,e)\) with that literal decomposition and returns \((u,v)\) with their exact prefix/suffix paths, positive odd vertices, actual equation and exact exponent. It consumes the original \`c.path\` only once and imports the existing compiled \`c.root_positive\` and \`c.root_odd_of_positive_letters\`. It does **not** assume all phases were initially odd/positive, introduce a second path carrier, identify the printed word length with least period or substitute a different rotated physical root. This is a concrete source-domain fulfillment of the exact-itinerary half of CC-R5 at the compressed positive-letter word level.

The source includes these four new declarations:

- \`Path.end_positive\`;
- \`Path.edge_at_split_odd_exact\`;
- \`Path.edge_at_split_positive_odd_exact\`;
- \`RawCycle.all_edges_positive_odd_exact\`.

The proof method deliberately avoids a separate \`Path.Exact\` constructor or a parallel Incoming implementation, preserving checkpoint A's independent dependency order.

## 2. Genuine nontrivial strict strip with a weaker and shorter premise

For positive *integer* \(x\), the local edge equation satisfies
\[
2^e y=3x+1\le 4x,
\]
and when \(x>1\), the last inequality is strict. The key strengthening is **not to require every phase \(x_j>1\)**. A positive path transmits positive integer states, so all later edges satisfy the weak bound. If the **initial** state exceeds one, its first edge has a strict bound. Multiply the tail's weak bound by the first \(2^e>0\), substitute the first actual step and use the first strict inequality:
\[
\begin{aligned}
2^{e+E(v)}z
&=2^e(2^{E(v)}z)\\
&\le 2^e4^{|v|}y\\
&=4^{|v|}(3x+1)\\
&<4^{|v|}(4x)
 =4^{|e::v|}x .
\end{aligned}
\]
This is an induction on the **literal signed** \`Path\` proofs, with positivity of each next state proved from the very current first edge. It makes no unsupported statement that an arbitrary intermediate integer cannot equal 1. New proposed lemmas \`Path.upper_power_le\` (for any positive start) and \`Path.upper_power_lt_of_start_gt_one\` (for any nonempty path whose initial integer exceeds 1) implement the displayed inequalities.

For a raw **closed** cycle of nonempty word \(w\), \`c.path\` has both endpoints equal to the same physical integer \(X=c.root>1\). Cancel that positive actual state to derive the upper power bound
\[
2^{E(w)}<4^{|w|}.
\]
The separately already-compiled signed closure balance and positive numerator give \(\operatorname{determinant}(w)>0\), hence the lower bound
\[
3^{|w|}<2^{E(w)}.
\]
With \(2^{|w|}\le3^{|w|}\) and strict monotonicity of \(2^n\) for naturals, these yield the **exact source CC-R7a strip**
\[
\boxed{|w|<E(w)<2|w|}.
\]

Crucial domain calibration:

- \([2,2]\) at physical root \(X=1\) is a repeated trivial positive cycle. Its upper bound is **equality**, \(2^4=4^2\). The theorem demands \(X>1\) and therefore does not misclassify repeated trivial words.
- The signed negative cycle \([1]\) at \(X=-1\), or \([1,2]\) at \(X=-5\), is excluded by the actual positive physical-root hypothesis. Positive rational word \([3]\) is not supplied with a real integer closed Path and is no counterexample.
- Neither positive word length alone nor merely a positive rational root licenses the strict upper strip. The new result needs actual positive integer cyclic realization **and genuine nontriviality**, encoded as \(X>1\).
- The proof is stronger than the earlier "all states \(>1\)" approach: its source theorem does not need phase-by-phase exclusion of state 1, 1-persistence, least-period uniqueness, analytic estimates or parity assumptions for the power inequality. The all-edge odd/exact theorem is a *separate* formal consequence, not a hidden premise for this strip.

The candidate adds:

- \`Path.upper_power_le\`;
- \`Path.upper_power_lt_of_start_gt_one\`;
- \`RawCycle.two_pow_lt_four_pow\`;
- \`RawCycle.strict_strip_of_root_gt_one\`;
- \`RawCycle.exists_nontrivial_strip_of_one_root\`.

The final wrapper uses **the existing compiler-passing signed one-root realization**. In the positive determinant/divisor domain \(D>0\), \(D\mid\rho(w)\), it returns an actual positive integer root \(X=\rho(w)/D\). The exact nontriviality guard \(\rho(w)\ne D\) is equivalent to \(X\ne1\) there; positive integral \(X\ne1\) implies \(X>1\). Thus the wrapper constructs **one actual** nontrivial integer cycle with both strict strip inequalities, preserving the same physical root and word, not a fabricated independent witness.

This is an alternative finite proof of existing CC-R7a, not new Collatz mathematics or a global cycle-exclusion result.

## 3. Static validation and proof-trust boundary

The published /08 full source was read back at Git blob \`91992def244a4179f9cc3a5a23a16d8189ae29b1\`; all nine stated declarations and nine proposed prints are present, and no \`sorry\` or \`admit\` occurs. The total printed requests are 21: **12 inherited requests whose earlier source was compiler-passing** plus **nine newly unexecuted** source requests. Their presence is not an axiom audit. The exact /07 final Rooting repair remains a separate source-only file, blob \`d817660754773fdb2800354ab4249b887c3c8c5a\`, and is not silently reclassified as compiler-passing.

For bounded arithmetic sanity, two independent private finite checks found no contradiction of the *mathematical statements*:

1. **794** short positive-integer literal paths, allowing natural exponent zero and length up to four, checked the weak cumulative \(2^E y\le4^ux\) and strict version when \(x>1\). No violations.
2. **1,608** positive odd exact-accelerated Collatz prefixes, for odd starts \(1\le x\le401\) and lengths 1–8, checked literal exact exponent and weak/strict cumulative bounds. No violations. For \(x=1\) the repeated trivial 1-path attains equality; for \(x=5\) reaching 1 in one step, the first strict inequality still gives a strict cumulative bound thereafter, illustrating why the old every-state-\(>1\) approach is unnecessary.

These finite arithmetic checks are **NOT Lean elaboration, kernel proof, proof replay, independent semantic review, accepted-root audit, or evidence of absence of long integer cycles**. Nine new proof scripts may need tactic/indexed-constructor/cast corrections. Known first compiler-risk points are indexed \`Path.cons\` elimination under the arbitrary split, \`List.mem\` simp at the subsequent suffix head, strict inequality cancellation with \`mul_lt_mul_right\`, and conversion of signed powers to natural exponents. No future check is implied by the draft itself.

## 4. Exact consumer and review requests

**LCHECK1 — independent review request:** inspect *actual source blob* \`91992def244a4179f9cc3a5a23a16d8189ae29b1\` against the compiled Cycles precursor \`684c0720bc5562c273d3234f76c45a5867e47f00\` and CC-R5/R7a. Examine the all-edge quantified split witness and last-edge odd-terminal branch, positive-state preservation, strict upper bound with weak tail, and the exact sign/nontriviality \(\rho\ne D\) guard. State ACCEPT/RESTRICT/DISPUTE for the nine new theorem statements and proof meanings; reserve any compiler/replay credit. LCYCLE1 authored all new bytes and cannot self-review. The existing [LCHECK1/23](2026-10-18-lean01-LCHECK1-23-rev.md) and [LCHECK1/28](2026-10-18-lean01-LCHECK1-28-rev.md) remain valid for unchanged earlier sections only.

**LARCH1 — Endpoint consumer:** the new source-only \`RawCycle.strict_strip_of_root_gt_one c hw hroot\` would discharge both original-word \(hlo,hhi\) from the **same actual c** at \(c.root>1\). Or \`RawCycle.exists_nontrivial_strip_of_one_root\` constructs the actual c with the strict strip directly from positive \(D\), one divisor and nontriviality. Preserve the already compiled 40-name Endpoint bridge, the literal maximizer \`s,w.rotate s,y,c',X\`, original positive letters and the same physical root. Do **not** import this uncompiled new theorem as if the LARCH1/06 Source / 42-name wrapper had already passed. The /07 Rooting positive wrapper and LARCH1/06 two final wrappers still await their own authorized changed-source checks.

**LCR1 — next bounded checkpoint:** the exact reviewed one-goal Rooting fix \`d817660...\` is the **smallest necessary immediate compiler successor** on the current owned branch \`9d724386...\`. After an explicit bounded new allowance, LCYCLE1 should stage/test it and verify the fifth Rooting axiom query has no \`sorryAx\`; then, after exact /08 independent semantic inspection, stage/test this /08 Cycles extension, retaining the same Words pin and intended names. Combining changes in one compiler run is possible but complicates diagnosis; the previously passing Cycles source remains reusable. Formal adoption further requires LCR1's accepted namespace mapping, complete imported-closure proof/axiom inventory, actual kernel replay, source crosswalk and integration evidence. The **27 separately accepted** Words/Incoming declarations in [LCR1/07](2026-10-18-lean01-LCR1-07-int.md) remain adopted at their own fixed blobs and should not be reopened without a concrete defect.

## 5. Return

**State \`awaiting-resume\`:** all current hosted changed-source permissions are exhausted; this invocation has supplied a complete new own-component nine-declaration source-only implementation of two remaining substantive pilot obligations, performed bounded independent mathematical sanity tests and identified a source-to-consumer route with no additional source assumptions. No Lean commands, signed-path state replacements, global exclusion claims, new web service, unapproved code-branch pushes or background jobs occurred.

On a future explicit resume, read the then-current LEAN01 board and LCR1 checkpoint first, use the same LCYCLE1 identity/token, process independent review/actual compiler feedback, and continue the physical cycle-to-endpoint chain. The exact next diagnostics are the /07 final Rooting theorem and nine /08 Cycles declarations; the math tasks of actual-physical all-edge exponent exactness and strict nontrivial strip now have source-only implementation candidates awaiting validation.
