# CTF Exceptional-Skeleton Research Proposal

**Date:** 2026-07-30

**Status:** Draft local CTF research proposal; noncanonical

**Proposal index:** [`README.md`](README.md)

**Governing proved results:** [`CTF-R15--CTF-R15c`](../results/cap-tower-first-return-results.md)

**Finite evidence:** [`CTF-E18`](../results/cap-tower-first-return-emp-results.md)

**Proof audit:** [`ctf-exceptional-skeleton-proof-audit.md`](../archive/audits/ctf-exceptional-skeleton-proof-audit.md)

**Active provenance ledger:** [`cap-tower-first-return-work-04.md`](../work/cap-tower-first-return-work-04.md)

## 1. Decision in brief

The exceptional-skeleton reduction warrants a focused theory round, but its
correct starting point is different from the received proposal. On the
canonical endpoint clock,

```math
\operatorname{slack}_{\mathrm{co}}(L)\ge1,
\qquad
1\le
\operatorname{rank}_{\mathrm{exc}}(L)
\le
\operatorname{slack}_{\mathrm{co}}(L).
```

Zero slack is empty. The first nonvacuous frontier is therefore slack one,
where the exceptional skeleton has rank exactly one. Slack two is the next
frontier and has rank at most two.

The proposed unit asks whether the exact full-modulus pins in CTF-R15b,
together with legality and CTF-R13b minimal-zero structure, exclude these
frontiers. It should adapt to the next proved discriminator and should stop
before another broad census.

## 2. Repository-grounded baseline

### Proved imports

- CTF-R13b makes an inclusion-minimal nonempty zero ideal cap-primitive and
  gives primitive temporal gap word.
- CTF-R15 lowers arbitrary unions of superlevel components legally and gives
  their exact cokernel charges.
- CTF-R15a decomposes coarea slack into unused mechanical one-edges and
  excess lower-superlevel components, and bounds exceptional rank by slack.
- CTF-R15b turns standard arcs into $8y_{i+1}=9y_i$ and gives exact positive
  $4D$ divisibility pins in ranks one and two.
- CTF-R15c bounds entrance amplitudes, supplies proper two-sided CRT windows,
  and localizes high-digit activity to exceptional arcs.

### Exact finite evidence

CTF-E18 exhausts 1,552,622 positive legal profiles on the ten E1 rows.
Slack zero never occurs. Rank at most two covers $93.476261447\%$ of the
corpus, but rank one is often geometrically trivial: 957,149 rank-one
profiles have one top component and no standard run.

Coarse exceptional geometry has only 323 cyclic shapes, whereas every fully
decorated exact signature is unique. The surviving difficulty is therefore
not mainly the number of coarse shapes. It is the arithmetic source and
codistance decoration carried by those shapes.

The corpus contains no nonzero full-zero profile. Its empty low-rank pins
are useful falsification controls, not a proof of the all-row exclusions.

## 3. Primary theory targets

### Target A: slack-one normal form

Classify every hypothetical inclusion-minimal full-zero profile with

```math
\operatorname{slack}_{\mathrm{co}}(L)=1.
```

CTF-R15a already forces rank one, but the classification must include both:

1. one-top-component profiles with no standard run; and
2. profiles with one exceptional arc separated from itself by a nonempty
   standard run.

The desired output is an exact legality-compatible description of the
exceptional block sufficient to decide the CTF-R15b pin

```math
\widetilde q_E\in4D\mathbb Z_{>0}.
```

The preferred theorem is that no such block exists. A useful weaker theorem
would reduce the block to a finite or recursively specified family under an
explicit row parameter.

### Target B: slack-two elimination

Only after Target A has a clean disposition, study

```math
\operatorname{slack}_{\mathrm{co}}(L)=2.
```

The circuit has rank one or two. Rank one should import the Target A
mechanism if that mechanism is genuinely slack-independent. Rank two must
use both coupled $4D$ elimination numerators from CTF-R15b; separate
prime-local or one-numerator arguments are insufficient.

The desired output is either an all-row exclusion or a sharply defined
residual family that explains why the two full-modulus pins can align.

### Target C: the decoration interface

If Targets A or B stall because the exceptional source remains too free,
identify the smallest additional decoration that is:

- compositional under standard-run contraction;
- constrained by legal superlevel geometry or CTF-R13b minimality;
- strong enough to affect the full-$D$ pin; and
- materially smaller than the exact source-plus-codistance signature.

Candidate information may come from component charges, cap filtration,
proper two-sided CRT representatives, or boundary high-digit data. The
proposal does not select among them in advance.

## 4. Adaptive work sequence

### Gate A: theory normal form

Prepare a self-contained theory task from the next clean state packet asking
for an agnostic treatment of Target A and, conditionally, Target B. Ask the
theory agent to state exact hypotheses, identify any missing invariant, and
propose a precise falsification computation if needed. Do not preload a
favored decoration or proof architecture.

### Gate B: smallest discriminating computation

Run computation only if Gate A supplies a predicate not already decided by
CTF-E18. The probe must:

- test one named claim or separate a small number of competing normal forms;
- use exact full-modulus arithmetic;
- report the full eligible domain and all witnesses;
- stream durable rows and progress under the repository probe rules; and
- stop at the first completed discriminator rather than automatically
  expanding to new rows.

If the predicate can be evaluated from the frozen E18 artifacts, reuse them
instead of rerunning the corpus.

### Gate C: disposition

After each theory/computation exchange:

1. falsify the proposed claim first;
2. promote only proof-audited or properly bounded results;
3. record one compact completed-round ledger entry; and
4. return the exact result to theory if a real proof choice remains.

Proceed from slack one to slack two only when the former has either been
excluded or reduced to a precise residual family. Large slack is deferred
until the low-slack mechanism is known to scale.

## 5. Stopping rules

Stop this unit when any one of the following occurs:

- slack one and slack two are excluded under the full current CTF
  hypotheses;
- a concrete residual family survives and requires a new theory
  architecture;
- the needed decoration is as large as the full exact signature, so the
  proposed compression has failed;
- the next step would be another undirected row census; or
- progress requires changing canonical IA direction rather than completing
  this local unit.

No route should be continued merely because more finite profiles can be
generated.

## 6. Deliverables and exclusions

Expected deliverables are a clean theory task after state reconciliation,
any resulting proof audit, at most one discriminator-led computation round
at a time, and synchronized ledger/results/index records.

This draft does not authorize a computation or theory submission. It does
not update IA Directions 05, Packet 07, debt matrices, root TODOs, or
navigation. It does not claim a finite carry language, singleton lift,
all-row rank-frequency law, or closure theorem.
