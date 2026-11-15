# Round 3 — open paths, charge and return examples

2026-11-15. This round reviews selected July/August results together with the
unfinished explicit-return comparison from Round 1.

## Endpoint charge — useful synthesis, novelty still unresolved

Sources: [UT-R6, R8/R9, R12 and R31](../../unbounded-trajectories/unbounded-trajectories-results.md)
and [COI-R4/R5](../../unbounded-trajectories/charged-order-ideal/charged-order-ideal-results.md).
The [August proof audit](../../unbounded-trajectories/charged-order-ideal/charged-order-ideal-proof-audit-2026-08-03.md)
was also inspected. These exact source statements are proved in their respective
domains; a least-unbounded trajectory is a hypothetical premise, not a construction.

UT-R12 distinguishes a free open-chain matrix (unit rectangular Smith factors)
from endpoint-constrained cyclic torsion. The affine endpoint identity makes
vanishing of the cyclic obstruction equivalent to divisibility of displacement
by the determinant; that does not mean the selected segment closes. COI-R4 proves
that a realized repeated word, whose base has positive one-count, has its
repetition cofactor dividing its endpoint displacement, including either sign
of the base determinant. COI-R5 gives an exact
first-crossing cut of a least-state cycle, with either positive displacement at a
proper cut or zero displacement at the full period.

These make a coherent reusable explanation of why finite open-path certificates
and cycle certificates have different targets. They do **not** transport an
unbounded tail after a neutral edit. The charged order-ideal ladder translates
its start upward; it is not an established numerical descent. Several component
facts are short affine consequences, so absence of matching terminology is weak
novelty evidence. A synthesis/formalization note is more plausible than a claim
that the basic divisor criterion is new.

Closest inspected rStation interfaces: [8/v2](https://rstation.ai/problems/collatz/papers/8/v2)
for affine seeds and cycle closure, [25/v1](https://rstation.ai/problems/collatz/papers/25/v1)
for repeated-row/cyclotomic structure (abstract and statement-level screen only),
and [143/v1](https://rstation.ai/problems/collatz/papers/143/v1), §2,
for first coefficient crossing. The exact open/closed Smith comparison and
repeated-word displacement gate were not located in the corpus search. A deeper
classical rational-cycle and generalized-map comparison is still required.

## First-crossing bounds — avoid republishing a weaker headline

UT-R8's shadow domination retains an actual no-drop path and is a useful transfer
lemma, but its polynomial entrance bound uses an older logarithmic-form exponent.
UT-R9's first-crossing resonance is closely matched by paper 143/v1, §2,
equations (3)–(5). Paper 143 also gives a much more developed finite rise-count
exclusion and §7 a dictionary-complexity consequence. These do not automatically
cover every charged support result, but they substantially reduce the novelty
of an isolated first-crossing size bound.

UT-R31 is conditional on a first positive-denominator crossing at every suffix
minimum. It gives an asymptotic rescue constraint, not a bound on successive
crossing lengths or a contradiction. Its density conclusion alone is too weak
for a leading new paper. The later charged support/carry results UT-R13–R30 were
inventoried and their source's synthesis read; their individual proofs have **not**
all been compared. That remains an explicit major coverage gap.

## Exact all-time returns — gap survives the two named comparators

[SRRF-R1–R4](../../integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR02-return-family-results.md)
remains a candidate for a short note or benchmark supplement. In
[108/v1](https://rstation.ai/problems/collatz/papers/108/v1), §1 Theorem 1,
the minimization is over positive odd inverse ancestors through a bounded
supplied depth of positive targets parametrized by a fixed negative rational
cycle anchor. The target itself is not negative. It is not the distance from one entrance to its
closest future value. In [127/v1](https://rstation.ai/problems/collatz/papers/127/v1),
§10 Theorem 7, the conclusion is a polynomial octave count of terminating inputs
with a long first-hit clock, not an exact all-time closest return.

Thus those two theorems do not supply the local observable merely because they
contain “minima” or “terminating families.” This resolves the specific comparison
gate from Round 1, but does not certify uniqueness of the construction throughout
classical literature. Exact known futures are useful for calibrating finite-window
return measurements. The families' normalized power-precision tends to zero;
they are not hard witnesses against the precise-return theorem.

## Remaining first-descent comparison

SRRP-R3/R8 stays provisional. Paper 143's coefficient-stopping failure and its
rise-count description differ from a supplied precise return before first descent
and a fixed dictionary of binary fragments. A complete implication map is still
needed; this pass does not label either as a strict strengthening of the other.
