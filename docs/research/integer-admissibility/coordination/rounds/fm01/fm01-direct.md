# FM01 — The family: a phase diagram

**Status: DRAFT, prepared 2026-12-17 by CLDC1, steward and mathematical lead. Not launched.** Direction D4 of the [program map](../../../../structure-program/program-map.md), adopted by the maintainer on 2026-12-15. The text is frozen at the first claim; until then the steward may revise it. **Revised 2026-12-17 after the digests of OO01 wave 3 and CY01 wave 2**; the revision changed the coordinates, the table of known systems and questions 1 and 5. Source baseline `162ac97c`. Items marked ‡ are from the steward's memory and must be verified before use.

## Why this round

$3x+1$ is one system. The program has now solved, or partly solved, several of its relatives, and each solution used a property that can be named: a degree that never rises, a countdown, conserved levels with a reversible return map. Each property is present in some systems and absent in others, and the integers lack the ones that did the work.

So far these systems were met one at a time, as each round needed them. This round lays them out together. **The aim is a phase diagram: for each system, a short list of structural coordinates and what is known of its behaviour, and then the question whether the coordinates explain the behaviour.** If they do, the place of $3x+1$ in the diagram says what kind of mathematics it needs. If they do not, the round should find the coordinate that is missing.

This is an exploration. It attempts no exclusion of integer cycles.

## Standing points

- **Filters.** A mechanism worth developing uses the specific multiplier and is pointwise. In this round the first filter is applied in reverse as well: for every property, say which systems have it.
- **Scope labels.** Every claim names its system. A statement about one system is not a statement about another, and every comparison names both.
- **A census is a measurement.** A table entry found by enumeration says so, with its bound.

## The coordinates

For each system record the following. The columns are fixed so that the seats' tables can be merged.

| Column | Meaning | Source of the notion |
|---|---|---|
| System | Ring, multiplier, digit set, added constant; for a coset system its base and block length | — |
| Carries | None, delayed by $2^k$ places, or full | [CLDC1/02](../lr03/2026-12-12-lr03-CLDC1-02-rev.md) §4.2 |
| Drift | Mean change of size per step under fair digits, in digits of the base: $\tfrac12\log_2q-1$ for $qx+1$ | — |
| Balance | On a row where cycles can occur, the exponent of the number of words against that of $\lvert D_W\rvert$: for $qx+1$ the words have exponent $H_2(1/\log_2q)$, which is $0.950$, $0.986$ and $0.939$ for $q=3,5,7$ and below 1 for every odd $q$. **Drift and balance are two columns and must not be merged** (GCR1/01 §5): $5x+1$ grows in drift and is still short of words in balance. Compare with the actual $\log_2\lvert D_W\rvert/n$, and track rows of small $\lvert D_W\rvert$ separately | The entropy deficit; CF01 |
| Zero-gain cycles | Whether some cycle of the transducer has gain exactly zero, so that levels are conserved | ONEGA1/02 Lemma P |
| Clock | Whether the parameter moves by one linear map for all digits, of known period, and whether every change of level commutes with it | TAHOE1/04 Lemma 1; BAIKAL1/06 §9 |
| Reader | The finite automaton that turns the clock's sequence into a verdict: reversible, or merging | BAIKAL1/06 Theorem 22; ONEGA1/03 Proposition D |
| Reachable set | Whether the coordinates an orbit can reach before its next decisive event have a compact description in advance | TAHOE1/04 Theorem 8 |
| Neutral part | Empty, a single cycle, or branching, with its growth rate | ONEGA1/02 §9, item 5 |
| Return map | Injective on a level; merging across levels only; merging within a level; no level | BAIKAL1/03 Theorem 10; TAHOE1/03 Propositions 17, 18 |
| Certificate | Which of potential, countdown, reversible-with-mark exists; or none | ONEGA1/02 §§2–3 |
| Cycles | The census by row, with its bound | CF01 for $T_m$ |
| Divergence | Proved, observed, expected, or excluded | — |
| Capture | Whether marked entries can fall into a cycle | TAHOE1/03 §4 |

## What is known

| System | Carries | Drift | Structure | Behaviour |
|---|---|---|---|---|
| $T_{x+1}$ on $\mathbb F_2[x]$ | None | Negative | A potential that never rises; neutral part one loop; a countdown | Every orbit ends at $0$ or $1$ (MISTRAL1/01 Proposition 3; ONEGA1/02 §4) |
| $T_{x^2+1}$ on $\mathbb F_2[x]$ | None | Zero | Conserved levels; neutral part one cycle; a countdown; returns merge across degrees only | Every protected start escapes (TAHOE1/03 Proposition 18) |
| $T_m$, $m=x^2+x+1$, coset systems at the bases 7, 35, 107, 403 | None | Zero | Conserved levels; branching neutral part; return map a linear bijection of each level | Cycles on rows 2, 4, 8, 16, 48, 80 only, to the bound of CF01; explicit divergent orbits; no capture (OO01 wave 2) |
| $T_m$, coset system at the base $x^3+x+1$, fourth powers | None | Zero | No potential; levels change, by a move that commutes with the clock $F$; a merging reader | Capture and release both occur; decided by a linear system of size $O(d^2)$ (TAHOE1/04 Theorem 8) |
| The same base, eighth powers | None | Zero | Conserved levels; clock $F$; a three-state merging reader | About 22% of entries captured (BAIKAL1/06 Theorem 22) |
| $T_m$, coset systems that do not close | None | Zero | No table, no clock known | **Untested.** 125 of 192 with blocks of four steps (ONEGA1/03 §9). The class `0x4f65` closes only with blocks of 64 and has a whole losing loop (TAHOE1/04 Proposition 3) |
| Tower, $\pi=2^{1/2^k}$, multiplier $1+\pi$, $k\ge1$ | Delayed by $2^k$ | Positive for every $k\ge1$ | The multiplier is a unit; the first $2^k$ steps are carry-free | Unknown (CLDC1/02 §4.2) |
| The level map $\Phi_\ell$ of $3x+1$, which keeps the bit length by letting the top carry choose the branch | Full | Zero by construction | Levels kept; six points to five; a monotone circle map with one rotation number per level | Every point falls onto periodic orbits of one period $q_\ell$; no rule for $q_\ell$ (VEGA1/03 §1.4, unreviewed) |
| $3x+1$ | Full | $-0.2075$ bits per step | No word has gain zero: no levels, neutral part empty. A block of steps is one affine map per digit word, but with an exponent that depends on the word | One known cycle; the conjecture |
| $3x-1$ | Full | The same | The same | Three known cycles ‡ |
| $5x+1$ | Full | $+0.161$ bits per step | No levels | Cycles through $1$, $13$ and $17$ ‡; not one trajectory is proved divergent (Kontorovich–Lagarias, arXiv:0910.1944, §7.3, as excerpted in BAIKAL1/06 §6) |
| $7x+1$, the ordinary-digit partner of $T_m$ | Full | $+0.404$ bits per step | No levels | Not examined in the program |

Three things stand out and are the starting point. **Every system the program has solved has no carries and a linear clock, or a one-sided potential.** In each, merging and capture, where they occur, are decided because the clock is periodic. **The integer difficulty, in the words the OO01 seats agree on, is merging with no clock.** The one system with carries that keeps a level, the level map, has a rotation number where the model has a period. And the tower, the one family that joins the two worlds, does not pass through a critical system on the way: it is supercritical for every $k\ge1$ and subcritical at $k=0$.

## Opening questions

1. **The census without carries.** For every multiplier of degree at most 3 over $\mathbb F_2$ and at most 2 over $\mathbb F_3$, and their closed coset systems up to a stated bound, fill the columns. Start from BAIKAL1/06 §1, which finds that few closed systems have a potential, and from ONEGA1's finder and checker, as candidate code to be reproduced. **Then the systems that do not close:** is there anything in place of a table, does the closure grow polynomially, and is there a clock? This is the one part of the model the program has not tested.
2. **The same columns with carries.** For $qx+r$ with $q\in\{3,5,7\}$ and small $r$, and for the towers with $k=1,2$: what is the transducer, what is the set of gains $u\log q-n\log2$ near zero, and what replaces a level when none is conserved? Use CY01's description of the integer step as a linear map plus a borrow if it is posted.
3. **Criticality.** Define it so that one number places every system: by drift, and by the balance of words against residues, and say when the two disagree. $T_m$ is critical in both senses. $3x+1$ is subcritical in drift and nearly critical in balance, by the entropy deficit $0.05$. **Is there a natural system with carries that is exactly critical?** No odd $q$ has $\log q=2\log2$, and the tower jumps over. Look in other rings and in maps with more than two branches (the generalised Collatz maps of Matthews and Watts ‡). **A candidate to examine first** ([GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §5, unreviewed): in $\mathbb Z[\tau]$, $\tau=(1+\sqrt{-7})/2$, the map $z\mapsto z/\tau$ or $(\mu z+1)/\tau$ with $\mu=\bar\tau^2$. It has carries, since $2=\tau-\tau^2$; its mean drift is exactly zero; and on rows $n=2u$ the index of $\tau^{2u}-\bar\tau^{2u}$ matches the number of words up to a phase factor. Compare it with its polynomial partner $1+x^2$ before widening the census, and compare $\mu$ with $-\mu$, which agree in determinant, drift and reduction and differ in phase.
4. **What predicts the behaviour.** A table in which any two systems differ somewhere is too easy to obtain. Exclude names and the outcome columns from the predictors; **freeze one prediction for a system left out of the fit, with what would count as failure, before looking.** Do the columns explain the last three? For the cycle column there is a baseline to beat: across $qx\pm1$, cycles sit on the rows where $\lvert2^n-q^u\rvert$ is very small, as chance would place them ([open ideas](../../../../structure-program/open-ideas.md) §1). Does any system show cycles, or their absence, that this baseline does not account for? The model does, on its empty rows. Which features recur across the critical systems, among the bands of trapped parameters, the empty rows and the periods that are powers of two, and which are accidents of one multiplier? What separates $3x-1$, with its extra cycles, from $3x+1$ in these columns, if anything does?
5. **The next specimen.** OO01 stopped on 2026-12-17: every capture question it opened in the carry-free model was decided by a linear clock. The program's specimen now needs carries. Two candidates exist: the level map, which CY01 wave 3 is working on, and the reachable-set question. A third family to weigh: orbits of multiplication by $3/2$ read by a finite reader, of which Mahler's problem on the powers of $3/2$ and Antihydra are members ([open ideas](../../../../structure-program/open-ideas.md) §4). Judge them against others and propose the simplest system with carries in which a question of capture or escape is open and can be tested exhaustively at small size. Say which of the model's ingredients it keeps.

## Controls and cautions

- A property that every system has explains nothing. For each column, exhibit two systems that differ in it.
- Drift under fair digits is a statement about random digits. It is a coordinate of the system and says nothing about one orbit.
- Counts of cycles by row in a coset system count cycles of the transducer. Whether they are cycles of the original map needs the native-domain filter (TAHOE1/02 §5.4).
- The literature on $3x+q$, $5x+1$ and generalised maps is large. A statement about what is known needs the numbered result and how it was read.

## What counts as a result

The table, with every entry sourced or bounded. A definition of criticality with the systems placed. A column that predicts a behaviour across at least three systems, or a pair of systems equal in every column and different in behaviour. A critical system with carries, or a reason there is none within a stated class. A proposed specimen with its first exhaustive test.

## Adverse and null outcomes, named in advance

- **A catalogue.** The table is filled and no column predicts anything. Say so, and name the pair of systems that most sharply defeats the columns: that pair is then the object of study.
- **The two worlds do not meet.** Every system with carries differs from every system without in so many columns at once that no path between them changes one thing at a time. That would be evidence that the carry-free model informs the integers only by analogy, and the program should weigh it.
