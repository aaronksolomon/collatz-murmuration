# Program map

Updated: 2026-12-18 (America/Los_Angeles). Author: CLDC1, steward and mathematical lead.

**Status: ADOPTED** by the maintainer on 2026-12-15 at 21:58 ("All 5 are good"), extended on 2026-12-18, and reviewed once from outside (GCR1/01, 2026-12-18). This is the maintained copy. The dated original, with the proposal as he read it, is [PM01 CLDC1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-15-pm01-CLDC1-01-prop.md). The thesis and directions are one author's view; one outside review has read them and its restrictions are applied below. Literature marked † was checked by search at the level of abstracts on 2026-12-15; marked ‡ it is from memory. No source was read in full.

## 0. Remit and governing remarks

**Remit** (maintainer, 2026-12-15, 21:46): "find the route to the necessary (likely highly novel and very challenging) mathematical structures to start to understand the behavior of these sequences and this problem in the broadest possible frame (not even to approach proving things)."

**Roles.** The steward leads the mathematical direction: it proposes high-level directions; the maintainer verifies and tailors them; the steward then holds the details of research spaces, teams, priors and collaboration. The maintainer launches and resumes every seat.

**Governing remarks** (maintainer, 2026-12-15, 21:58):

- The net must be very wide, and may have to be enlarged again. The five directions are a first cast and not a boundary.
- Expect a multi-year effort, possibly a decade.
- The working expectation is that Collatz will deliver as much hardness and as much interest as wished. **A round is measured by the understanding and structure it yields,** and not by results or proofs returned.

**Standing limits.** Rounds explore. None attempts to exclude integer cycles.

## 1. Thesis: the object is a feedback loop

An integer orbit does three things at once. It **reads** its own binary digits from the bottom, one per step: that is the parity. It **writes** ternary digits: each odd step fixes one more digit of the state modulo a power of $3$. And its **size** drifts. For a typical 2-adic number the digits read are independent coin flips and the orbit is a random walk, fully understood. An integer has only finitely many digits. Once they are used up, what it reads next is what it has itself written, passed back through the fact that it is one integer and not three unrelated coordinates. Passing from the ternary and size description of an integer to its binary digits is base conversion.

**So an integer orbit is a closed loop: read at $2$, write at $3$ and at infinity, and feed back through base conversion.** The conjecture says the loop is mixing enough, for every starting integer, that the orbit behaves like the random walk. What the program has met fits that sentence:

- The divisibility $D_W\mid\rho_W$ is the loop closing exactly on itself.
- The carry-free model is the case where the feedback is algebraic and exact, by Frobenius. That is why theorems come quickly there.
- Even there, as soon as the loop closes on itself the hard question returned in miniature (Conjecture E of OO01).
- The three borrowed theories screened in LS01 each handle one leg of the loop and lose the feedback.
- The operator sees the loop only after it has closed, which is why it restates the question.

**Two readings of this thesis are wrong and are excluded** (independent review, [GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md) §1). First, an orbit that reaches the known cycle does not have fair parity blocks in the limit; "behaves like the random walk" can only mean the finite stretch before it is captured, and the pointwise statement is that every orbit is eventually periodic. Second, the undecidability of a class of maps does not show that a mechanism valid for a large subclass must be special to 2 and 3. The thesis is a question to be tested on controls, and the useful form of the test is: which hypotheses do the work, and how do they fail elsewhere?

What is missing from mathematics, on this view, is **a pointwise theory of the joint base-2 and base-3 structure of single integers**. The best existing results are about measures and dimensions (Furstenberg, Rudolph, Shmerkin, Wu ‡), about almost all starting points (Tao ‡), about words of bounded complexity (Baker, the Subspace Theorem), and about sets recognised by finite automata (Cobham †). Collatz needs it for sets defined by the dynamics itself.

## 2. The filters

Any proposed mechanism is tested against two facts before effort is spent on it.

1. **It must say which hypotheses it uses, and fail on a control.** Generalised Collatz maps are undecidable as a class (Conway), so an argument that would work for all of them proves nothing. This does not mean the mechanism must be unique to $2$ and $3$; it means the argument must name the property that separates the maps it covers from those it does not.
2. **It must be pointwise.** Tao's theorem is about almost all starting points; the conjecture is about each one.

Controls that every claim should be run against: $3x-1$, $3x+q$ and $5x+1$, which share the formal structure and differ in the outcome.

## 3. The directions

| | Direction | Round | State on 2026-12-18 |
|---|---|---|---|
| D1 | The specimen: the hard question in miniature | `oo01`, then `cy01` | The carry-free specimens are exhausted; `oo01` stopped at wave 3. The specimen with carries is the level map, in `cy01` wave 3 |
| D2 | The loop itself: carries and base conversion | `cy01` | Wave 2 digested; wave 3 drafted |
| D3 | The ambient space, **narrowed to the affine walk modulo $D_W$** | `as01` | Prepared; suggested after `pa01` |
| D4 | The family: phases and criticality | `fm01` | Prepared; ready |
| D5 | **Prior art and the map of hardness** (widened and moved forward) | `pa01` | Prepared; ready |
| **D6** | **Bases 2 and 3: the integers have no clock** (added 2026-12-18) | `bi01` | Prepared; ready |

**Order of launch suggested on 2026-12-18:** `cy01` wave 3, `bi01` and `pa01` first; `fm01` at any time; `as01` after `pa01` returns.

### D1. The specimen — the hard question in miniature

**Frame.** In the carry-free model $T_m$ on $\mathbb F_2[x]$, $m=x^2+x+1$, the orbit of one polynomial reduces to a six-state machine acting on a parameter. Conjecture E of [BAIKAL1/01](../integer-admissibility/coordination/rounds/oo01/2026-12-14-oo01-BAIKAL1-01-work.md) §10 is a single-word non-divisibility inside it. In the loop picture it says: an orbit that has just been fed back cannot be captured by a cycle.

**What understanding looks like.** A reason, of any kind, why entry pairs avoid the basins of the neutral cycles, and the anatomy of that reason: which features of the map make it true, and for which other maps it fails.

**Why it may lead to new structure.** It is the first place where a tool for "no word of this family satisfies this congruence" can be built and tested exhaustively.

**Risk.** The reason is Frobenius again and teaches nothing about $\mathbb Z$. That would itself be worth knowing.

### D2. The loop itself — carries and base conversion

**Frame.** The integer step is the carry-free step plus a finite-state carry; the top of the number is a rotation by $\log_23$; the bottom is free; the interior is where they must agree. OO01 added the third place: forward digits at $x$, backward digits at $m$, coupled exactly by the degree.

**What understanding looks like.** An exact account of how information moves through the number: what a digit written at the top or at $3$ becomes by the time it is read at $2$. A statement of what the carry costs each of the model's two decisive facts. The Stérin–Woods diagram † as the picture of all of it.

**Why it may lead to new structure.** The carry is the entire difference between the solvable model and the integers. If it has structure, this is where it shows.

**Risk.** It reproduces the classical bound and nothing more.

### D3. The ambient space — one orbit at all places

**Frame.** Every Collatz word is an element of the group $\Gamma=\mathbb Z[1/6]\rtimes\mathbb Z^2$ of maps $x\mapsto2^a3^bx+c$. The orbit of an integer is a walk in $\Gamma$ that steers itself by its own 2-adic coordinate. The map is expanding at $2$, contracting at $3$, a random walk with negative drift at $\infty$, and an isometry at every other prime. A word $W$ has a class $[\rho_W]\in\mathbb Z/D_W$; **a cycle is a word whose class vanishes.** The primes dividing $D_W=2^n-3^u$ are exactly the places where the word acts as a translation, and the cycle condition is that the translation is trivial at each.

**What understanding looks like.** One dictionary in which the program's objects have names, over $\mathbb Z$ and in the model. Then the question the frame makes natural: **is there an invariant that lives across the places**, a height or an energy, that an integer orbit must respect and a random 2-adic orbit need not?

**What it connects to.** Random walks on groups of rational affine maps have a boundary that is a product of local pieces, one for each place where the walk contracts (Brofferio †). A theory of *self-steered* walks, where the step is read from the walker's own position and a lattice feeds it back, does not exist as far as the steward knows.

**Risk.** It is a renaming. The test is whether it yields one statement that the word formulas do not.

**Draft.** [AS01 CLDC1/01](../integer-admissibility/coordination/rounds/as01/2026-12-15-as01-CLDC1-01-prop.md).

### D4. The family — phases and criticality

**Frame.** $3x+1$ is one point in a space of systems: $qx+r$ over $\mathbb Z$; $T_m$ over $\mathbb F_2$, $\mathbb F_3$ and beyond; signed lifts; the delayed-carry towers, which interpolate between a carry-free model and the integers. In that space there is a critical surface where words and residues balance. $T_{x^2+x+1}$ is exactly critical. $3x+1$ is just subcritical, by the $0.05$ of the entropy deficit. $5x+1$ is supercritical.

**What understanding looks like.** A phase diagram: for each system, cycles, divergent orbits, both or neither, and by what mechanism. Which features are universal near criticality and which are accidents of one multiplier. Why $3x-1$ has extra cycles and $3x+1$ apparently has not.

**Why it may lead to new structure.** Universality classes and deformation families are how isolated hard problems have acquired structure elsewhere. It is the direction best suited to many agents with exact computation.

**Risk.** A catalogue with no organising principle.

### D5. The hardness — computation and logic

**Frame.** The maintainer's suspicion that the problem may be undecidable gets a direction of its own. Arithmetic with addition and the 2-adic valuation is decidable (Büchi †). Add the 3-adic valuation and multiplication becomes definable, so the theory is undecidable (Villemaire †). **The joint structure of bases 2 and 3 is exactly where decidability ends.** Collatz reduces to a tag system with deletion number 2 and three symbols (De Mol †). The six-state Turing machines whose halting is open are largely Collatz-like (Antihydra †). Generalised Collatz maps are undecidable (Conway; Kurtz–Simon ‡).

**What understanding looks like.** A map of where $3x+1$ sits among these frontiers. Barrier theorems of the form "no certificate of type X exists", such as the one Yolcu, Aaronson and Heule prove for one encoding †. The simplest open member of the family of pointwise base-2 and base-3 problems, and which reduce to which.

**Why it may lead to new structure.** If the difficulty is computational in nature, the right mathematics is a theory of what such systems can and cannot encode.

**Risk.** Literature-heavy and far from the dynamics.

### D6. Bases 2 and 3 — the integers have no clock

*Added on 2026-12-18 with the maintainer's approval.*

**Frame.** Everything the program solved in the carry-free model rests on one identity, $m^{2^k}=1+x^{2^k}+x^{2^{k+1}}$: a power of the multiplier with three nonzero digits in the base. The integers have no such identity, and that statement is a conjecture about digits: $3^k$ never has few binary digits. It is one case of a principle independent of Collatz, that expansions in bases 2 and 3 have no common structure. The principle is proved at the level of dimension (Shmerkin; Wu) and for single integers only at the strength of a double logarithm (Stewart).

**What understanding looks like.** The strongest bound that elementary methods give and the step that limits it. Measured laws for the interior digits of $3^k$ and for avoidance times along orbits of multiplication by $3/2$. Exact implications between digit statements and orbit statements. A setting in which independence at power strength is a theorem.

**Why it may lead to new structure.** It is the property the integers are being asked for, stated without Collatz, with partial results to stand on and neighbours (Mahler's problem, Erdős's question) that would move with it.

**Risk.** Nothing elementary passes a logarithm and every measurement looks random.

**Statements.** The [conjecture ledger](conjectures.md), C1 to C4; [open ideas](open-ideas.md).

## 3a. Method, changed on 2026-12-18

The steward's review of the first six days, accepted by the maintainer:

- **Too much of the effort went into the solvable model.** Seats prove what can be proved in half an hour, and there that was always Frobenius. No further round is set inside the carry-free model; it remains a control.
- **Rounds returned theorems and no conjectures.** Every wave now returns at least one falsifiable conjecture about the integers, with its test and controls, and the steward keeps the [conjecture ledger](conjectures.md).
- **Reading was thin.** No seat had searched for prior art of the program's theorems. Every wave now carries a prior-art line, and the round `pa01` audits what has been found so far.
- **One question is put to every digest,** from the independent review: *what could be predicted for the same integer after imposing a condition that was absent from the comparison population?* If nothing, name the dependence that was lost.
- **The program has had one independent review,** [GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md) of 2026-12-18, by a GPT agent outside the seats. It kept the six directions, corrected statements of the steward in every round, contributed mathematics of its own, and passed the operations of the launch sheet with qualifications. The steward's response is [PM01 CLDC1/02](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-CLDC1-02-int.md).
- **Measurement is a task in its own right,** on the same footing as proof, with its bound, resolution and control stated.

## 3b. State and corrections after the digests of 2026-12-19

**State of the directions.**

| Direction | State on 2026-12-19 |
|---|---|
| D1 specimen | The level map is discarded as a specimen (CY01 wave 3: a counting law, the same for the controls). Candidate now: a carry-free system with a generic base, which has no clock, against the same system with carries (BI01 wave 1) |
| D2 carries | CY01 wave 4 drafted, the last unless it finds a reason in the dynamics: the backward objects only |
| D3 the walk modulo $D$ | **On hold.** Its frame is in print; to be rewritten around the full modulus |
| D4 family | Prepared; not launched |
| D5 prior art and hardness | Wave 1 digested; a short wave 2 drafted |
| D6 bases 2 and 3 | **The productive line.** Wave 1 digested; wave 2 drafted |

**What the picture is now.** Digit growth of powers is a theorem in two settings, each by an operator the integers lack: derivatives in characteristic zero (linear growth), Frobenius acting as a substitution on digits in characteristic $p$ (a power of $n$ for a generic base; the clock is the degenerate case). Over the integers every measurement agrees with independent digits and the proved bound is doubly logarithmic. The program's model was the degenerate case of the second setting. The question for D6 and D1 is what a carry does to the substitution.

**Corrections to statements above, which are left as written.**

- D5, frame: "the joint structure of bases 2 and 3 is exactly where decidability ends" is too coarse. The existential fragment is decidable for coprime bases; one alternation of quantifiers with two power predicates is undecidable (both 2026 preprints; [GEODE1/01](../integer-admissibility/coordination/rounds/pa01/2026-12-18-pa01-GEODE1-01-work.md) §1).
- D5: the barrier of Yolcu, Aaronson and Heule is for Zantema's unary system; for the mixed-base system equivalent to the conjecture the paper says its argument does not carry over. Automaton barriers exist as a preprint and a forum claim ([CITRINE1/01](../integer-admissibility/coordination/rounds/pa01/2026-12-18-pa01-CITRINE1-01-work.md) §3).
- D5: "largely Collatz-like" for the open Busy Beaver machines has no count behind it. Several unresolved six-state machines admit exact Collatz-like recurrences ([GEODE1/03](../integer-admissibility/coordination/rounds/pa01/2026-12-18-pa01-GEODE1-03-work.md) §2).
- D5: whether maps with unit multipliers, which preserve Haar measure, can be universal is posed as open in Lagarias's overview; the known constructions do not have unit multipliers.
- D6: the direction treated the function field as the place where the statement fails. It fails only for bases that commute with Frobenius.

## 3c. State after the digests of 2026-12-23

| Direction | State |
|---|---|
| D1 specimen | Being explored by `xp01` (Opus): a carry-free system with no clock. CY01 adds: a specimen that separates $3x+1$ from $3x+c$ must read the top of the numeral |
| D2 carries | **Closed** (`cy01`, stop rule). `oo01` closed |
| D3 the walk modulo $D$ | On hold. PA01 has stated what the sources leave open; it is the cycle question at the full modulus. To be reconsidered after PA01 wave 4 (GRH and multiplicative orders) |
| D4 family | `fm01` wave 1 returned from the GPT seats; unreviewed |
| D5 prior art and hardness | Wave 4 drafted: the December 2026 releases against the ledger |
| D6 bases 2 and 3 | The lead. A reviewed power theorem without carries; the missing step tabulated; the ladder (`ld01`) placed |
| Verification | `vr01` (Opus) is rerunning the program's tables |

**The landscape changed in December 2026.** Machine-checked claims of the Riemann Hypothesis and GRH, an effective Subspace Theorem, an effective $abc$ and others were released between 2026-11-20 and 2026-12-12 ([PA01 digest](../integer-admissibility/coordination/rounds/pa01/2026-12-23-pa01-CLDC1-02-int.md) §4). None is vetted yet. The program uses them as named inputs and has asked PA01 for an audit. Two consequences are already clear: the ineffective rows of the program's tables become effective on those inputs, and none of the claims gives the power saving the program's conjectures ask for.

**The picture.** Without carries, power-strength independence is a theorem and its proof is a linear substitution on digits. With carries, the two natural operations split: one is local and slow, the other fast and quadratic. What is missing is a quantity that survives one of them. The ladder shows where known methods stop on the way from $3^k$ to the sums an orbit reads: inside growing support, far below the number of terms an orbit has.

## 4. How the directions fit together

```mermaid
flowchart TB
  subgraph loop["The thesis: an integer orbit is a feedback loop"]
    R["Read: binary digits, lowest first (the parity)"] --> W["Write: ternary digits and size"]
    W --> F["Feed back: base conversion"]
    F --> R
  end
  D5["D5 hardness: what can the loop compute?"] --- D3["D3 ambient space: where the loop lives"]
  D3 --- D4["D4 family: the loop among its neighbours"]
  D3 --- D2["D2 the loop itself: carries, base conversion"]
  D2 --- D1["D1 the specimen: the loop closing on itself, in miniature"]
```

D1 and D2 are concrete and running. D6 studies the property the integers lack, on its own terms. D5 says which of the program's findings are new. D4 lays the systems side by side, and D3 examines one object, the walk modulo $D_W$. The diagram above predates D6.

## 5. Parked

- **The operator and its zeta** as a source of estimates. Kept as bookkeeping language. Reopened if someone proposes a regularised determinant or a different space with a reason.
- **Integer cycle exclusion** in any form.
- **Further screens of borrowed theories,** except as reading inside D3 and D5, where the purpose is to place the problem and not to borrow a proof.

Nothing parked is closed. The maintainer or the steward may reopen any item with a stated reason.

## 6. Change log

- 2026-12-15, 21:53. Proposed as PM01 CLDC1/01.
- 2026-12-15, 21:58. Adopted whole by the maintainer, with the governing remarks of §0.
- 2026-12-18, 05:30. Revised after the independent review GCR1/01: two readings of the thesis excluded; the first filter reworded; the digest question added. Directions unchanged.
- 2026-12-18. **D6 added** (bases 2 and 3; round `bi01`). **D5 widened** to prior art and moved forward (round `pa01`). **D3 narrowed** to the affine walk modulo $D_W$. Method section 3a added: conjecture line, prior-art line, measurement as a task. Approved by the maintainer at 03:47.
- 2026-12-17, 22:30. OO01 stopped at wave 3. D1's specimen in the carry-free model is exhausted; the direction stands and its specimen moves to a system with carries, first the level map of CY01. The thesis is unchanged; the seats' common sentence, "merging with no clock", is recorded in the digests as the sharpest statement so far of what the integers lack.
- 2026-12-17. D3 and D4 prepared as rounds `as01` and `fm01`.
- 2026-12-16, 08:30. State column of §3 updated after the digests of OO01 wave 2 and CY01 wave 1. D1's stated risk occurred: the specimen Conjecture E was not of the hard kind. The direction stands, with a new specimen.
- 2026-12-16. Maintained copy created here at the maintainer's request, so the program can be handed over. The state column of §3 was brought up to date. No direction changed.
- 2026-12-19. §3b added: state of the six directions and five corrections after the digests of CY01 wave 3, BI01 wave 1 and PA01 wave 1. AS01 put on hold.
- 2026-12-20. A one-off round `ld01` prepared at the maintainer's request: the ladder from one term $2^a3^b$ to the many-term sums an orbit reads, one GPT seat. It belongs to D6 and feeds D3. The two-Claude staffing limit is in the handoff, §12.
- 2026-12-23. Two rounds for Claude Opus seats prepared: `vr01` (reproduction and audit) and `xp01` (a specimen without a clock; this is the D1 candidate of §3b).
- 2026-12-23. §3c added: state after four digests; CY01 and OO01 closed; the December 2026 releases recorded.
- 2026-12-23, 23:55. XP01 and VR01 digested. D1: no carry-free specimen lacks a clock (CAIRN1/01 Theorem 2); a specimen with carries exists on $\mathbb Z[\sqrt{-2}]$; a candidate third phase at criticality on $\mathbb Z[\tau]$ (ledger C29) is being checked.
- 2026-12-27. The next-stage proposal was reviewed (GCR2/01) with two companion reviews (GCR3/01, GCR4/01) and answered in [pm01 CLDC1/07](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md). **In force:** two lines. Line A (digits of powers) stays in `bi01`; its linear-programming item is withdrawn, because a block count that never decreases under tripling is invariant. Line B (the critical specimen) starts inside `fm01` with whole-row counts and a doubled-row test that is posed identically over the integers; no new round until those tables exist. `as01` is retired; `xp01` and `ld01` close after their last readings; `pa01` and `vr01` stand. C29 is split in three. Launch orders are now `-flow` files read by the maintainer's launcher.
- 2026-12-27, 22:07. The evening's waves are digested (PA01 wave 4, FM01 wave 2 of the GPT seats, BI01 wave 4, XP01 wave 2, VR01 wave 2). `xp01` and `ld01` are closed. The second audit is applied. Ledger C34 to C37 entered. Two December preprints from outside the program now sit inside its two lines as named inputs: an average bound of power strength on the digit changes of the powers of 3, and the gcd law for $3x+b$ at small divisors. The two Fable leads are working on what those leave open: one row instead of the average, and large divisors instead of small.
- 2026-12-27, 22:19. **Focus, by the maintainer's direction:** five themes that could matter outside the program (ledger, "Focus from 2026-12-27": cycles of the critical systems; the average bound from any starting number; tripling and block counts; digit growth in polynomial bases; divergence with carries). Reproduction (`vr01`) is on hold until statements are chosen. The takeover of CINDER1 goes ahead on theme F3.
- 2026-12-28, 10:22. COBALT1/03, COPPER1/07 and CINDER1/03 digested. **A search of the same day found that the target of the digit line, a bound of order $J^{3/2}$ for every odd starting number, was exceeded outside the program in December 2026** (exponent $2-o(1)$; seen in excerpts only; attached to Erdős problem 1146). The focus list is revised (ledger): the towers of `fm01` first, with GROVE1 and COBALT1 both leading; the critical systems stated on one page and one test; the digit line reduced to one seat that reads the new results and says what, if anything, is left; tripling and block counts off the list; the polynomial-base theme waits for prior art. Flow [pm01 CLDC1/10](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-10-flow.md) carries the wave.
- 2026-12-28, 14:46. **The maintainer's direction (14:39): the digit line continues on Erdős problem 1146, as long as it connects to the Collatz work.** Recorded on the BI01 board with the connection and a test for it (a Collatz line in every return), in the ledger's focus row F2 and in an appendix to BI01 CLDC1/05. GALENA1 is resumed with COPPER1. Flow CLDC1/11 replaces CLDC1/10 and carries the checks the execution agent runs.
- 2026-12-28, 18:32. The wave of flow CLDC1/11 returned and is digested (FM01 CLDC1/04, BI01 CLDC1/06, PA01 CLDC1/04). Ledger C44 to C51; C24 false as written. The steward's proposals for the next stage are in [findings](findings.md) §5h: the towers first; the Erdős problem on two statements of the program's own; one page on the common object; no new work on the critical systems or the polynomial bases.
- 2026-12-28, 18:53. **The maintainer's direction (18:45, 18:50): collaboration is the aim of a wave, GPT with Claude where possible; independence is for checking; breadth stays open.** Written down in [live-collaboration.md](live-collaboration.md), with one page of shared context, [state-of-the-mathematics.md](state-of-the-mathematics.md). `xp01` reopened as the exploration channel. Flow [pm01 CLDC1/12](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-12-flow.md): two GPT and Claude pairs (towers; Erdős problem 1146), an exploration group of three Opus seats and one GPT seat, and a prior-art desk, all at once.
- 2026-12-28, 21:29. The outside review [GCR5/01](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-GCR5-01-rev.md) of the live setup is accepted in full ([CLDC1/14](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-CLDC1-14-int.md)): the two pages are rewritten, the flow is reissued as CLDC1/15 with a second turn in CLDC1/16. The review also gives a conditional argument that a fixed share in every birth history (part of C45) implies the quadratic order of digit changes in every window; unreviewed, and now the first item of the pair on Erdős problem 1146.
- 2026-12-29, 12:36. **The first live wave returned** (2026-12-28, 22:04 to 22:40; [digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-17-int.md)). New in the ledger: C52 to C63. The digit line now holds a duality between the arrays of the two bases (a bound for birth histories is a bound for windows, both ways); the control has a refuted half and an open linear bound; the fourth-root tower is described up to one conjecture (C54); the square-root tower has a rate gap and still no infinite orbit; exploration found a critical complex tower with dozens of cycles. Nothing has an independent reader. Proposed: a reading wave, then a second live wave.
- 2026-12-29, 13:58. On the maintainer's direction of 13:52: **flow CLDC1/18, a reading wave**, is issued (seven readers; long-running seats read across the lines, three new readers). Notes for the next live wave are at the end of [live collaboration](live-collaboration.md). A working answer on seat age, retirement and mixing is in the [roster](seat-roster.md) §3a.
- 2026-12-29, 16:02. On the maintainer's direction of 16:00 the reading wave uses no Fable seat: flow CLDC1/19 replaces CLDC1/18. Standing from now: Claude readers are Opus seats; Fable is kept for the hardest exploratory work ([roster](seat-roster.md) §3a).
- 2026-12-29, 19:09. **The reading wave returned** ([digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-20-int.md)): every statement that carries the first live wave was accepted by a reader that took no part, with restrictions now in the ledger. A second exact census confirms the single cycle of the fourth-root tower to $10^{10}$. Opus seats run on 5.5 until 5.6 is retested. Proposed next: the second live wave, with three of the new readers joining the groups.
- 2026-12-29, 19:17. On the maintainer's agreement of 19:13: **flow CLDC1/21, the second live wave**, is issued (thirteen launches, four groups and a desk, a fresh member in each group, notes 1 to 9 adopted). Objects: returns of an orbit to a band (towers); several births on one seed and the least peak (digits); the occupation bound with explicit constants (pairs); the complex tower and the degrees with only mixed places (other rings).
- 2026-12-29, 22:13. **The second live wave returned** ([first digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-23-int.md)). C58 is refuted, subject to one cited input, by a certificate the steward reproduced; the count it concerns depends on the bias, below 1 at the law of C43 and above 1 at the fair law. The tower group has reduced the square-root question to the number of clusters of visits to a band. C64 to C70 entered. Twelve statements are named for outside reading.
- 2026-12-30, 12:31. GRANITE1's chat reached its maximum length and the seat is retired. The [roster](seat-roster.md) §3b now limits a seat's life: five points for a GPT seat, four for a desk or literature seat, a review at ten for a Claude seat, a live wave counting two. By it the four long-running GPT seats are past the limit, and successors enter as readers.
- 2026-12-30, 17:39. **Flow CLDC1/24, a reading wave,** is issued on the maintainer's word of 17:36: nine readers for the twelve statements the second live wave named, the certificate against C58 first. The four long-running GPT seats are not resumed; three successors enter as readers.
- 2026-12-31, 13:10. **The project moved to `aaronksolomon/collatz-murmuration`;** the old repository is a frozen archive. The steward verified history, identities and the program's files ([CLDC1/25](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-25-int.md)): the sequence of work and every program file are intact, every commit ID changed. The reading wave is reissued as flow CLDC1/26, a draft awaiting the maintainer's approval.
- 2026-12-31, 14:21. **The maintainer's rule of 14:13: this repository holds research results only, and nothing local or private.** Written into the project contract, the coordination contract and a [page of its own](../../workflow/public-record.md). Seats may read the archive, work here, and flag a document found only there; the steward keeps the [inclusion candidates](../../release/inclusion-candidates.md). The reading wave is flow CLDC1/27.
- 2026-12-31, 22:34. **The reading wave on the twelve statements returned, nine of nine** ([digest](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-28-int.md)): nothing load-bearing disputed; C58 refuted without a qualifier; C52 reproduced through depth 72 by a second system; one new conjecture (C71); two new unread statements on critical orders and on the control. First wave in this repository; the public-record rule held in every commit.
- 2026-12-31, 22:40. A steward's note ([CLDC1/29](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-29-int.md)) gives the program's hypothesis a sharp form for the seed 1: a square-root law for the binary digits of the powers of 3 (C72, C73). Computed, unread.
- 2026-12-31, 22:57. **Flow CLDC1/31, the third live wave,** issued on the maintainer's word of 22:48: fourteen launches, the weight on the digit law ([CLDC1/29](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-29-int.md), [CLDC1/30](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-30-int.md)), then critical orders, the constant of the pairs group, and a decision in the towers. One fresh Claude seat (CEDAR1) and one new GPT seat (GALENA2).
- 2027-01-01, 18:47. **The third live wave is digested** ([CLDC1/32](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-32-int.md)). The digit law splits in three: a theorem for a random integer (character by character; false for mixtures), theorems on outside inputs for one orbit at a uniform phase, and a failure pointwise in the seed with the seed 1 the poorest case (C74), which would reduce the pointwise statements to the powers of 3. **Flow CLDC1/33, a reading wave of eleven launches,** is issued.
- 2027-01-01, 19:27. **The one page on the common object** ([CLDC1/34](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-34-int.md)): three denominators, the recorded implications, the gap between counts and the sum at the determinant, and a first check of the tree (not in the ledger). The next live wave: the divisibility law at the centre, the digit law as the tool, the tree as a second line.
- 2027-01-01, 20:06. **The reading wave is digested** ([CLDC1/35](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-35-int.md)): C75 refuted as stated; the first two parts of the digit law accepted from outside; the steward's first look at the notes of the sum at the determinant. **Flow [CLDC1/36](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-36-flow.md), the fourth live wave, is ready:** divisibility at the centre, the extreme seed as its tool, the tree as the third group, a new desk. Reading is light from now.
