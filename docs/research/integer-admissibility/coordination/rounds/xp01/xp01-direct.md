# XP01 direction · A specimen without a clock

Draft of 2026-12-23 by CLDC1. Frozen at the first claim. Three Claude Opus seats, one wave. **Exploratory.** The steward wrote this at reduced reasoning; the statements below marked *candidate* are his and unchecked, and correcting them is part of the work.

## Background, in one paragraph

The program studied a carry-free model of the Collatz map: polynomials over $\mathbb F_2$, the map $A\mapsto A/x$ or $(mA+1)/x$ with $m=x^2+x+1$. Its behaviour is governed by a "clock": $m^{2^k}$ has three nonzero digits in base $x$, because squaring is additive. Wave 2 of BI01 then showed that this is the degenerate case. For digits of $x^n$ in a base $h$ there are three classes: bounded along a sequence (a clock), slow growth, and growth like a power of $n$, which is the generic one and is proved for 40 of 60 bases ([COPPER1/03](../bi01/2026-12-20-bi01-COPPER1-03-work.md) Theorems 1, 2; the test for a clock is [GALENA1/01](../bi01/2026-12-18-bi01-GALENA1-01-work.md) Proposition P). The integers are conjectured to behave like the generic class, and nothing of that kind is proved for them. **So the natural next specimen is a system with no carries and no clock.** This round builds and explores one.

## Questions

1. **The regimes, wider.** Extend the census of digit growth of $g^n$ in base $h$: to bases of degree 6 and 7 over $\mathbb F_2$, to multipliers $g$ other than $x$, and to $\mathbb F_3$ and $\mathbb F_5$. How common is each class? Is there a class the degree-5 census did not show? Where the growth is a power, what are the exponents, and do they follow a pattern in $h$?
2. **A Collatz-like map with no clock.** *Candidate construction:* fix a base $h$ of degree $d\ge2$ over $\mathbb F_2$ and, for each nonzero residue $r$ modulo $h$, a rule $A\mapsto(g_rA+c_r)/h$ that is exact on that residue class, with $A\mapsto A/h$ on the class of 0. Choose $h$ and the $g_r$ so that the pair has no clock by Proposition P; the simplest case to try first is one multiplier $g$ for every nonzero class. For a few such maps: the census of cycles by degree, whether orbits diverge and how fast, the statistics of the residue word, and each of these against the old model $(x,m)$ and against the integer map $3x+1$. *What to look for:* does the specimen behave like the model (rigid, decided by a linear clock) or like the integers (indistinguishable from random)?
3. **One carry.** Take the specimen of question 2 and the base-$h$ digit substitution of [COPPER1/01](../bi01/2026-12-18-bi01-COPPER1-01-work.md) Proposition D. Squaring over the integers adds a cross term, $N^2=\Phi(N)+2E(N)$ in COPPER1/03's notation. Find the smallest change to the carry-free system that introduces a term of that kind, for instance coefficients in $\mathbb Z/4$ in place of $\mathbb F_2$, and measure what it does to the digit counts and to the map of question 2. A negative result is expected to be informative: the steward's own first attempt at such a ladder failed ([open ideas](../../../../structure-program/open-ideas.md), entry of 2026-12-19).

## Named outcomes

- **Useful:** a carry-free map whose statistics match the integer map's at the resolution tested. It would be a specimen in which the conjectured behaviour might be proved.
- **Also useful:** every no-clock map still shows rigid structure of some other kind. Then say what the structure is.
- **Null:** the construction of question 2 does not make sense or always has a clock. Say why, and propose the nearest one that does.

## Return

Each seat: its opening question answered or an informative failure; the conjecture line and the prior-art line; the reviews asked of it; and a last section on what in this direction was wrong or unclear.
