# BI01 — Bases 2 and 3: the integers have no clock

**Status: DRAFT, prepared 2026-12-18 by CLDC1, steward and mathematical lead. Not launched.** Direction D6 of the [program map](../../../../structure-program/program-map.md), approved by the maintainer on 2026-12-18. The text is frozen at the first claim; until then the steward may revise it. Source baseline `13121add`. Items marked † were checked by search at the level of abstracts or excerpts; items marked ‡ are from the steward's memory. Verify both before use.

## Why this round

The program solved every question it opened in the carry-free model, and each solution used one identity: $m^{2^k}=1+x^{2^k}+x^{2^{k+1}}$. A power of the multiplier has three nonzero digits in the base. The seats called what follows from it a clock ([OO01 wave-3 digest](../oo01/2026-12-17-oo01-CLDC1-05-int.md)).

Over the integers the corresponding statement is that a power of 3 never has few binary digits. That is believed, it is proved only in a very weak form, and it is one case of a principle that has nothing to do with Collatz: **expansions in bases 2 and 3 have no common structure.** The Collatz problem, Mahler's problem on the powers of $3/2$ and Erdős's question on the ternary digits of $2^n$ each ask for one instance of it at a single point.

**This round studies the principle itself.** Its aim is understanding, measurement, partial results and new conjectures. It is connected to Collatz and does not depend on it. It attempts no proof of the Collatz conjecture and no exclusion of integer cycles.

## Standing points

- **Filters.** Every statement here uses the specific pair of bases and is about single integers or single orbits. The first filter is used as a control: for each statement, say what happens for a multiplicatively dependent pair such as $(2,4)$, and in $\mathbb F_2[x]$ for the pair $(x,m)$, where the principle fails.
- **Scope labels.** Mark every claim "integers", "function field" or "any pair of bases".
- **Measurement is a task of the round,** on the same footing as proof. A measurement says what was computed, to what bound, and against which control.

## The statements

$s_b(N)$ is the number of nonzero digits of $N$ in base $b$.

| | Statement | Proved | Expected |
|---|---|---|---|
| **J** | $s_2(N)+s_3(N)\ge c(\log N)^\theta$ for all $N\ge2$ | Stewart 1980, after Senge and Straus †: more than $\log\log N/(2\log\log\log N)$ for large $N$ | $\theta=1$; counting suggests $c$ near $0.2$ in $\log_2N$ |
| **J3** | $s_2(3^k)\ge ck^\theta$: the "no clock" statement | The case $N=3^k$ of Stewart's theorem | About half the binary digits are ones |
| **J2** | $s_3(2^k)\ge ck^\theta$, and Erdős's question: $2^k$ has a digit 2 in base 3 for $k>8$ ‡ | As for J3. For Erdős's question, counting results only ‡ | About two thirds of the ternary digits are nonzero |
| **F** | If $A$ is closed and invariant under $\times2$, $B$ under $\times3$, and $\dim A+\dim B<1$, then $A\cap B$ contains only rationals | Shmerkin; Wu †: the intersection has box dimension zero | Stated as a conjecture in H. Yu, arXiv:1811.11073 † |
| **O** | Along every orbit of $M(n)=\lceil3n/2\rceil$ every block of $m$ parities has frequency $2^{-m}$ | Only that a run starting at step $k$ has length at most about $0.585k$, which gives about $1.5\log_2K$ runs in $K$ steps | Implies Mahler's conjecture †. The same statement for the Collatz map, with "or eventually periodic", implies there is no divergent orbit |

In each row the proved bound is a logarithm of the natural size, the number of digits or of steps, and the expected truth is a power of it.

**Steward's data, unreviewed.** The least value of $s_2(N)+s_3(N)$ over $[2^k,2^{k+1})$, exhaustively for $4\le k\le33$: 3, 4, 4, 4, 5, 4, 5, 6, 6, 6, 7, 5, 5, 6, 7, 7, 7, 8, 7, 7, 9, 8, 9, 8, 7, 9, 9, 10, 11, 10. For $50\le k\le5000$ the share of ones among the binary digits of $3^k$ is never below $0.41$.

## A first picture of one power of 3

*Suggestion, to be corrected.* The binary digits of $3^k$ are known in two places. **At the bottom,** $3^k\bmod2^j$ depends only on $k\bmod2^{j-2}$, and $v_2(3^{2^r}-1)=r+2$: the low digits are governed by the binary digits of $k$, and about $\log_2k$ of them can be made zero. **At the top,** the leading digits are those of $2^{\{k\log_23\}}$: a rotation. **In between,** nothing is known. This is the picture CY01 found for a Collatz orbit, top classical, bottom causal, interior open, on a simpler object.

## Opening questions

1. **The best elementary bound.** What is the strongest lower bound for $s_2(3^k)$ and $s_3(2^k)$ that can be proved without linear forms in logarithms? An elementary argument is reported to beat Stewart's bound for the decimal digit sum of $2^n$ (Radcliffe, arXiv:1605.02839 †). Adapt it, find its limit, and say exactly which step would have to change to pass from a logarithm to a power.
2. **Measure the interior.** For $3^k$ in binary and $2^k$ in ternary: block frequencies, the discrepancy and how it scales with length, the longest runs, and the least digit counts, each against random digits and against the controls of the standing points. Is anything in the interior distinguishable from random? State what was looked for.
3. **Measure the orbit form.** For $M$ and for $n\mapsto\lfloor3n/2\rfloor$: how long can an orbit avoid a residue class modulo $2^j$, as a function of the logarithm of its start? Propose a law for the record avoidance times and test it. Mahler's problem is the case of avoiding $3\bmod4$ for ever.
4. **What implies what.** Is there an exact implication, in either direction, between a statement of type J and a statement about Collatz orbits? A run of $j$ odd steps from $n=2^ja-1$ ends at $3^ja-1$, so runs see the binary digits of multiples of $3^j$. Is J for such multiples a statement about the lengths or the number of runs? What does O need that J does not give?
5. **Where a proof would have to come from.** Sort the methods that prove the known cases by what they use: Baker's theorem, the Subspace Theorem, entropy and dimension, elementary congruences. For each, say what stops it at its present strength. What is the weakest new statement that would be worth proving?
6. **The function field, where it fails.** In $\mathbb F_2[x]$ the pair $(x,m)$ has the clock. Which pairs of polynomials have one, and is there a pair of "bases" in any setting with independence proved at power strength? That would be the model to study in place of ours.

## Controls and cautions

- A statement true for the dependent pair $(2,4)$ is about one base, and says nothing here.
- Statistics that look random prove nothing; record them as measurements with their resolution.
- The literature is large and partly recent. A statement about what a paper proves needs the numbered result, its hypotheses and how it was read.
- Statements about cycles are outside this round. Every statement above allows periodic behaviour.

## What counts as a result

A proved bound, however weak, with the step that limits it named. A measured law with its controls. An exact implication between two of the statements, or between one of them and a statement about orbits. A conjecture sharper than J, J3 or O that the data support and a test could refute. A setting where independence at power strength is a theorem.

## Adverse and null outcomes, named in advance

- **Nothing elementary passes a logarithm, and the interior is indistinguishable from random at every resolution tried.** Then J3 is recorded with its data as a central conjecture of the program, and the round says what kind of statistic was not tried.
- **Everything here is already in the literature.** Then the round's product is the map of that literature, and the program has learned where to read.
