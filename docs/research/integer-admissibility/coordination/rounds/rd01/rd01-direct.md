# RD01 — symbolic simplicity and rational denominators

Status: prepared pilot, not launched; no IA program direction change. SR04 stays
paused. Scientific selection is based on [GTRA1's scout](../sr04/2026-11-20-sr04-GTRA1-01-rev.md)
at `846a40667c24a9f435c9d7cf9796c6e9f6a8df31`, not an adoption of its proposed theorem.

## Explanatory question

**What prevents a simple cyclic parity language from cancelling its rational
closing denominator, and what part of that mechanism is not already explained
by existing arithmetic results?** Understand cancellation on one actual closed
rational orbit. An effective bound is a possible consequence, not the pilot's
promised output. Novelty, a specific failure of transfer, or proof that the
suggested family is already covered are useful outcomes.

This variable-row problem deserves its own small pilot: it is not SR04's fixed
485/306 open-path root-alignment problem, a new SR exclusion, or a precision
optimization. SRRA-R8 supplies an algebraic interface, not automatic transfer
of SR04 carrier/attachment bounds to rational cycles.

## Objects and clocks

Use a nonconstant binary shortcut word $w$ of least period $n$, with $u$ ones,
$D=2^n-3^u>0$, and chronological affine numerator $\rho(w)$. Its positive
rational closing root is $\rho(w)/D$. Define the local descriptive invariant
$\operatorname{den}(w)=D/\gcd(D,\rho(w))$ (GTRA1 writes $q(w)$; this is NOT the
canonical sheet count). It is shared by all cycle phases. Let $x_{\min}$ be
the actual minimum of that cycle and $p_w(\ell)$ its number of distinct cyclic
length-$\ell$ factors, including seam-crossing factors and periodic extension.

Entry family: $w_j=1\{[aj+c]_n\in B\}$ with $\gcd(a,n)=1$ and $B$ a union of
two cyclic intervals containing $u$ residues. Reduce repeated presentations
before invoking least-period bounds. Coprime $(n,u)$ is sufficient for
primitivity, not necessary. The candidate elementary bound is
$p_w(\ell)\le\min(n,4\ell)$; it is not a claim that this family is novel.

Armstrong's division words instead record the positive powers of two between
successive odd states: $u$ odd-only steps with exponents summing to $n$.
Prove the same-word conversion, phase convention, least-period handling,
reduced denominator and mismatch correspondence before importing a theorem.
Two intervals in shortcut phase do not mean two defects in the division word.

## Comparison gates and finite pilot

**N — prior coverage.** Compare the proposed family against GTRA1's elementary
capacity and shortcut two-mismatch bounds, applicable Armstrong cancellation
results after translation, and existing Farey/height results on their actual
integer-cycle domains. A theorem excluding denominator one is not necessarily
a general denominator-growth theorem. Keep both comparisons explicit. Rauzy
induction for non-Sturmian two-arc codings is already a published proposal in
the comparison source; it is not a novelty claim here.

**T — translation.** QUARTZ4 establishes or pinpoints failure of the exact
shortcut/odd-only dictionary on the same word. A generic parameter analogy or
unverified family membership does not pass this gate.

**P — external theorem.** FLINT1 audits Paper 173/v1's finite theorem and the
cycle-minimum specialization, including denominator dependence, uniformity,
quantifiers, finite versus cyclic factors, and imported arithmetic hypotheses.
Its aperiodic infinite-orbit corollary is not applicable to periodic cycles.
Unknown constants are not numerical thresholds. The scout's review is not a
complete import audit. A gap holds only the conclusions dependent on that gap;
elementary comparison and translation may still stand independently.

First deliverable: one precise **covered / residual / unresolved** comparison,
with proof locators. A residual answer must specify an actual family and why
each strongest applicable prior leaves the claimed implication open. Do not
call unchecked coverage an uncovered family. If a residual family survives,
analyze one exact joint-boundary identity or formulate one falsifiable effective
inequality with its remaining proof debt; do not promise a full new theorem.

Fixed controls are the known denominator-295 cycle and one-interval codings.
The former tests false universal cancellation claims; it is not automatically
a member of the two-interval parity family or a counterexample to an asymptotic
statement with an unknown threshold. Preserve these distinctions beside it.

## Outcome branches and durable payload

| Branch / discriminator | Preserve | Disposition or next precise question |
|---|---|---|
| N covered after T | Exact theorem/family coverage dictionary | Close this proposed novelty target; retain only a useful clock/statement bridge |
| N residual, T passes | Family, quantified remaining inequality, jointly constrained boundary identity | Recommend a bounded follow-up on whether the same invariant gcd can divide all boundary differences at the proposed size |
| P passes | Exact finite statement and independently checked minimum specialization | Use only as a qualitative benchmark; determine separately what makes constants effective |
| P gap/unresolved | First unsupported implication, required arithmetic statement, conditional deductions | Hold 173-dependent claims; finish elementary comparison and export that specific repair question |
| T fails or remains partial | Explicit mismatched object/clock or missing map | Restrict to the proved common domain; ask which coding property survives inducing on odd states |
| Proposed bound fails | Exact rational counterfamily, cancellation mechanism, applicability record | Replace only with an explicitly weaker conjecture or scoped method-limit conclusion; no automatic larger search |
| Algebra returns only the closure identity | Exact reduction and surviving free cancellation parameter | Conclude this representation supplies no new denominator control; identify the additional arithmetic input it would require |

Boundary complexity may grow to evade any fixed-language theorem. No opposing
upper bound on complexity is assumed. No finite probe can certify the external
Subspace/S-unit argument or a universal denominator bound. Preserve attribution
and method limits even if no new inequality survives this pilot.
