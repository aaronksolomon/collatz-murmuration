# Retained independent literature-transfer review

The following is the independent J4ATT review, reproduced without alteration
from its reviewer-owned scratch note. It covers only Entry 4.

## Independent review — JASPER4/01 Entry 4 only

Reviewer: **J4ATT**. Date: 2026-11-18, America/Los_Angeles.
Review scope: the newly appended finite-transfer literature comparison in
Entry 4 of `2026-11-18-sr04-JASPER4-01-work.md`, at whole-file SHA-256
`12d6b2fb5e1abad29a35e02f597d28e727c64ae81d008f66e4e5fed548c57de2`.
The hash matched on inspection. I was not a material coauthor of Entry 4.
This review does not independently review Entries 1–3, to which I contributed
earlier analytical work, and does not adopt either external theorem.

**Disposition: ACCEPT the finite-transfer comparisons as written.** No
material correction is required. Proof correctness and scientific consequence
are assessed separately below.

### Supplied sources and review boundary

I read the relevant definitions, statements and proofs in the supplied local
full texts, as well as both supplied public reviews. Their hashes match the
entry's records:

| Supplied source | SHA-256 |
|---|---|
| `collatz-163-v1.md` | `c007241b6e38fab0ba0ff60bfb1fdbe609cdf4ef0317f762eb3b804f5fc31ed3` |
| `collatz-163-v1-review.md` | `06b00bdbc61188e4f57bb7e586b4fba0b22b6ef612759d0deddd0fb56e0fb20b` |
| `collatz-168-v1.md` | `435c1c10fc331741b29e25be9158b49d666bb08a56d0aa16840677214b8c1b32` |
| `collatz-168-v1-review.md` | `31468792784bea52fd22ce490f439664659378306059e7dbf7356d04a7460dd0` |

For paper 163 I inspected Theorem 1, the inherited-input declaration in §2,
Lemma 4 and proof, and the partition/height-cut proofs in §§4–5. For paper 168
I inspected §§3–5, including the clock convention, plateau definitions and
Theorem 2(3), and §7 Theorem 5, Corollary 6(1), Proposition 7 and their proofs.
The preceding public reviews are supporting source context, not a substitute
for this transfer check. Paper 160's local Sidon theorem was not independently
audited; Entry 4 expressly preserves that dependency boundary. No external
lookup, research computation, source audit program or remote write was used.
The only executed checks beyond reading were file-byte identity checks.

### Proof correctness: paper 163

1. **Population and sample parameters — ACCEPT.** The source uses an arbitrary
   sample `A` of `a` states from an ambient block of `N` distinct consecutive
   accelerated odd states. Its height is `min A`; intervening unselected
   states need not share that height. Entry 4 retains all these qualifications,
   keeps ambient `N` distinct from sample `a`, and correctly reports the
   effective but unevaluated absolute constant. It does not treat distinctness
   as automatic for every open SR04 window.
2. **State ceiling (J4.26) — ACCEPT.** For shifted height `b_j=x_j+1`, an odd
   shortcut multiplies by `3/2`, while an even shortcut sends `b_j` to
   `(b_j+1)/2<=b_j`. There are at most 306 odd steps in any prefix. Because
   the source is an integer below `2^100`, `x+1<=2^100`. Consequently
   `b_j<2^(100+306*24/41)=2^(279+5/41)<2^280`, using the stated
   `log_2 3<65/41`. This bounds every actual intermediate state, including
   odd-to-odd valley states. No return endpoint or independent maximum is
   substituted in this argument.
3. **Division clock and local height mismatch — ACCEPT.** The 306 odd source
   occurrences form 306 consecutive odd iterates within the shortcut window,
   with 305 intervening accelerated transitions. Each transition has division
   exponent at least one, so the internal division cost is at least 305.
   This remains true even if distinctness has not been proved; the latter is
   a separate applicability gate. Lemma 4 requires minimum at least
   `2^(16*k*d)` for a bound `d` on that total cost. At `k=2`, even the least
   possible bound `d=305` requires `2^9760`, contradicting the state ceiling.
   For any nontrivial admissible local block and `k>=2`, the same ceiling
   requires `32*d<280`, hence `d<=8`. The entry carefully calls this a limit
   of that direct local lemma, not a disproof or non-applicability of the
   general energy theorem.

**Scientific consequence — ACCEPT, scoped non-firing result.** The entry
identifies the absence of an opposing energy lower bound forced by precise
return. Paying distinctness through a selected RU1 window would not supply
that missing lower bound, nor evaluate the energy constant. Thus the stated
conclusion that no current strengthening of REC1/REC2 is obtained is justified.
It leaves short-block or separately structured sample consumers open.

### Proof correctness: paper 168

1. **Infinite tame class and finite grammar comparison — ACCEPT.** The source
   defines the infinite real shadow and defect window; Theorem 2(3) gives
   accelerated gaps in `{1,2}` and at least three gap-1 transitions after
   each gap 2. In shortcut time each gap 2 supplies `10`, and the next possible
   gap 2 can occur only after four intervening odd source symbols. Hence
   consecutive zeros are at least five positions apart. If a length-485
   window has `z` zeros, `5(z-1)+1<=485`, giving `z<=97` and at least 388
   ones. This grammar cannot be 485/306. The entry does not infer tameness
   from a finite near return or infer target exclusion from the disjointness.
2. **Finite valley theorem and endpoints — ACCEPT.** The notation
   `a_j+1=2^{s_j}3^{h_j} beta_j`, `B_j=j-h_j`, and the count `P` of gaps
   at least two agree with the source. The minimum `nu` is over the actual
   new plateau starts `a_{j+1}` in the stated interval, not a separately
   selected minimum. Theorem 5 and Corollary 6(1) are finite statements for
   arbitrary positive odd trajectories; this application does not import
   the divergent/tame hypotheses of other sections.
3. **Whole-window accelerated clock — ACCEPT.** With an odd initial state
   and an odd selected endpoint, the 306 odd source events correspond to
   exactly 306 complete accelerated transitions `a_0=x` through `a_306=y`.
   The 485 shortcut steps are their division-clock total. Restricting to
   this subclass is explicit and does not cover even endpoints silently.
   In fact the endpoints must be in different plateaus here: all 306 gaps
   equal to one would have total shortcut length 306 rather than 485.
   The entry's conditional wording on different plateaus is harmless.
4. **Valuation bound and vacuity — ACCEPT.** From `y+1<2^101`, one has
   `h_306<=63`. An elementary exact comparison is
   `3^64=81*(3^12)^5>81*2^95>2^101`, using `3^12>2^19`.
   Thus `B_306-B_0=306-h_306+h_0>=243`, since `h_0>=0`.
   With `P>=1` and `beta_0>=1`, the valley upper bound is at least
   `2*3^243`, greater than `2^280` (already `3^2>2^3` suffices).
   Every eligible actual valley is below `2^280` by (J4.26), so the displayed
   whole-window bound is indeed vacuous. This does not speak against a
   short-interval application with different valuation/cofactor data.

**Scientific consequence — ACCEPT, distinct scopes maintained.** The tame
grammar is outside the finite target, while the genuinely finite valley
principle needs numerical valuation cancellation not supplied by the whole
window. Entry 4 states that precise missing consumer and preserves the
already verified native witnesses. Its comparison does not claim to refute
paper 168, supersede its theorem, or adopt its result into Entries 1–3.

### Overall assessment

Entry 4 supplies a faithful, useful finite applicability assessment of the
two selected sources. Its claims are stronger than a title-level analogy
and weaker than external theorem adoption, exactly as stated. No clock,
distinctness, population, minimum or endpoint hypothesis is silently changed.
The useful outcome is a pair of explicit non-firing tests and a precisely
identified short-interval successor; neither test revives the already refuted
universal 0.1 hypothesis.
