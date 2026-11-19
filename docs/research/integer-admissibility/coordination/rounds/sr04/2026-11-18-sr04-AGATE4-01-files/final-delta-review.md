# AGATE4 independent final assembly review — section 12

Date: 2026-11-19 UTC.
Reviewer: `/root/witness_verifier`, independent reviewer of the assembled
uptake, not a coauthor of the three peer proofs.
Disposition: **ACCEPT the mathematical assembly through section 12 at the
exact hash below, with the hypotheses and limits printed there.**

## Reviewed object and source pins

The reviewed object is
[AGATE4/01 work](../2026-11-18-sr04-AGATE4-01-work.md), 52,406 bytes,
whole-file SHA-256:

```text
e321485481f422525f76e2a4a60fe0e79bfb327c501a73a5469cb5d733fde29e
```

This is an assembly delta review of section 12 against the pinned originals
and the three independent source reviews. It reuses the previously accepted
proofs and fixed arithmetic; it performs no new orbit computation, source
search, or external write. Later peer revisions are outside this cutoff.

The first 44,146 bytes reproduce exactly the earlier accepted assembly
through section 11, whose SHA-256 is
`6d0b9e69b2413bb143ea7d5011182bdabd2d8c3b3aa2ed82a63da6c29ea1ecbb`.
Two newline bytes separate that unchanged prefix from section 12.

The original-source pins are:

| Source | Adopted portion | Git blob |
|---|---|---|
| ONYX4/01 | Entry 4, G1–G3 | `535b50b1fa12d865b62527fcdaedfce902d372b4` |
| JASPER4/01 | Entry 2, split-count envelope and finite cap | `a9b39645243b355ef16c9ae93dfaa733c2fad586` |
| QUARTZ4/01 | Sections 6–8 | `f7837b5b2ea264c25324bc14ebdbb5a5c4f488f6` |

Each supplied local source copy contains one additional terminal LF.
Removing exactly that one byte reproduces its stated Git blob. Earlier
terminal newlines remain part of the source and were not stripped.

The source reviews used here are:

| Review | SHA-256 |
|---|---|
| [onyx-geometry-review.md](onyx-geometry-review.md) | `9d00db0a1b6f765d4562d79f6e9f2fd19b2a9d0e164f2c1f9f4aa988e4d898cf` |
| [jasper-envelope-review.md](jasper-envelope-review.md) | `aeb649978855c8ae62a7f354d0078c6073522a85bcd65ec644572a2633f5f305` |
| [quartz-transfer-review.md](quartz-transfer-review.md) | `05088c9fbde4f4668af8ad0ad453ad22b5075443c9c0ae96816c9a86caa59cb9` |

## ONYX4 uptake: accept

The summary retains the actual descending-path hypothesis, the specified
485/306 row, and the proper-boundary range. Its two determinant equivalences
match G1. First numerical descent is therefore determined by the word's
first contracting coefficient, including the full endpoint when no proper
prefix contracts.

The added exact coefficient-gap inequality is the G2 guard specialized to
this row. Together with the already paid neighboring-ratio and determinant
conditions, it gives the unique closest return among times 1 through 485.
The quality consequence is explicitly confined to that window and to
entrances greater than two. No later-time minimum or ascending-path
specialization is imported.

Absorbing PL.13 and its first-descent lift consequence is justified. A
positive lift of W1 preserves its word and remains descending, so G1
already fixes its first-descent time. Retaining the saved power checks as
fixed-object validation does not present the absorbed lemma as a separate
proof resource. The five descending plateau variants each meet G3, while
their earlier first descents remain as independently verified. The
valuation-duration and attached suffix-rotation statements are distinct
from the determinant geometry.

## JASPER4 uptake: accept with the inherited certificate

The direct envelope is stated for one actual path and needs a floor only
on its first $u-R$ odd sources. Its prefix and suffix refer to that same
path. The assembly correctly separates this direct affine proof from the
guarded telescoping explanation and identifies the latter as a finite
consumer of REC1.

The finite cap retains the existing $M=2256663$, $F=78457189112$
certificate and the $R=134$ exact comparison. On the target paths, the
certificate pays the odd-source floor when $x\ge X=1005^{10}$; the
accepted comparison then gives $y/x<1004/1005$. The implication has the
correct strict direction:

```math
E>x/1005\quad\Longrightarrow\quad
E^{10}>x^{10}/1005^{10}\ge x^9
\quad\Longrightarrow\quad Q_{\rm end}<1/10.
```

Strictness is preserved at $x=X$. The resulting upper cap for qualifying
entrances is correctly distinguished from W1's certificate-independent
exact witness proof. The summary makes no optimum claim and does not
identify the relaxed all-odd affine extreme with an attainable native
endpoint. It accurately reports inspection and reuse of the existing
finite checker and receipt, rather than a new million-seed replay.

## QUARTZ4 uptake: accept after the interval clarification

The attained selection claim uses the uniform fixed-weight word law and
its complete-record posterior. W1 supplies positive occupancy of
$I_{\rm A}=\{B+1,\ldots,x_{\rm A}\}$. The strict bound
$\mathrm{TV}>1-2^{-281}$ and its normalization match the source and
review. Only the interpretation that every native hit qualifies uses the
inherited recovery certificate. No integer-uniform sampling law or
universal instability of coarser observables is asserted.

The coarsening threshold correctly requires at least one occupied bucket
with more than $2^{384}$ addresses and more than $2^{324}$ fine records
under the specified absolute-discrepancy certificate. These are necessary
support bounds; the assembly does not turn them into a runtime lower bound
or a sufficient counting construction.

The initial assembly's phrase about the full population's "displayed
occupied interval" was ambiguous after defining only $I_{\rm A}$. The
reviewed version explicitly names the source's distinct interval
$I_*=\{B+1,\ldots,2^{80}-1\}$ and its comparison

```math
\binom{485}{306}\frac{\#I_*}{2^{485}}>2^7.
```

It explicitly declines to substitute $I_{\rm A}$ into that comparison.
This resolves the scope issue. The restricted binary-exponent family's
probability-quantum obstruction and the full fixed-count population's
absence of that particular obstruction remain separate; no relative-count
estimate follows merely from removing the obstruction.

The transfer summary retains the fixed-count hypergeometric strata,
complex phases, and weight-dependent tail laws. The exact elimination of
conductors at most $2^h$ applies to the initial interval
$\{0,\ldots,2^h-1\}$, not automatically to $I_{\rm A}$. The text neither
claims a bound on the remaining signed sum nor excludes an independently
proved low-to-high-conductor transfer. The distinction between an exact
identity and a population estimate is preserved.

## Consequence map and final disposition

The updated map faithfully separates constructive attainment, the
finite-window closest-return result, plateau persistence, the conditional
fixed-cut move gate, the unconditional attached merger, the
certificate-dependent entrance cap, and the unresolved population
estimate. In particular, it retains the absence of a uniform quality bound
over every shifted lifted entrance and imports no sharpness, prevalence,
global confluence, or asymptotic conclusion. Its literature row remains a
claim about the particular finite representations already reviewed.

No material mathematical overclaim remains in section 12 at the pinned
assembly hash. **ACCEPT.** This disposition does not extend to later peer
appendices or to subsequent substantive edits of the assembled work.

## Append-only review of section 13

Date: 2026-11-19 UTC. Same independent assembly reviewer.
Disposition: **ACCEPT section 13 with its printed domains and guards.**
No mathematical correction is required.

The complete reviewed AGATE4 mathematical assembly through section 13 is
57,568 bytes, SHA-256:

```text
41d5890d6788136dbff7e948fcd2b65637fd0640c5c1490ad0d8246bace4bb26
```

Its first 52,406 bytes reproduce the accepted through-section-12 file
exactly, with SHA-256
`e321485481f422525f76e2a4a60fe0e79bfb327c501a73a5469cb5d733fde29e`.
This appended disposition preserves the preceding review text. No new orbit
computation, phase study, source search, or external write was performed.

### Source and review cutoff

The TOPAZ4 source is Git blob
`e91ec8a5fe6f276d3c17d97456531d83d77cabd1`; the JASPER4 source is Git blob
`4f4913ec12c7f957cc35c07a18d1d87080376a02`. Each supplied local copy
reproduces its pin after removing exactly one transport-added terminal LF.

The source reviews inspected for this delta are:

| Review | SHA-256 |
|---|---|
| [topaz-components-review.md](topaz-components-review.md) | `7237517fe3a89fe1a2096a4f4b23d72faf70b1a2b4b09b78560285007fd2de48` |
| [jasper-endpoint-review.md](jasper-endpoint-review.md) | `36cf1278f36bcb00e2d86d99564ba6eb346663aa8149a136f8bc90f2bd9f09d8` |

ONYX4's exact independent review was supplied from commit
`538092bfee236fe5544ba64fc467096abe14d459`. Removing its one transport-added
terminal LF reproduces review blob
`db153e88d76be2ba9b5d13fe29ef1878ece43e76` and SHA-256
`0755089cd01798c47d5d5b363c5f55bc082b984a4e2bf077e33c09da010d41dd`.
Its section 8 independently accepts G4–G6 in the exact mathematical source
assembly with SHA-256
`fcf0308ce4e82691a080e210a1035440c029d1cfacd49b329e08f49e228de016`,
work blob `d07042ecf1a9382af320669e8d9283441f5140d3`.
The supplied Entry 5 proof and this exact review agree on every hypothesis
and conclusion imported by AGATE4 section 13.3.

### TOPAZ4: declared components, isolation and changed-window scope

Section 13.1 accurately distinguishes two move classes. The residue-vector
normal form and complete components concern the fixed-cut, source-capped
isolated-odd-slide graph. Original-cut isolation of W1 and ONYX4 additionally
holds in the larger graph allowing a single symbol to move through a run
of the other symbol. The text does not transfer the component classification
to that entire larger graph.

Within the declared odd-slide graph, right reductions preserve the actual
endpoint, attain a positive least native source without wrapping, and stay
inside the source cap. This supports the stated unique normal word and
least source. The assembly retains both essential exclusions: restricting
to a quality subgraph need not preserve connectivity, and arbitrary
coordinated mergers need not preserve these residue classes. Consequently
source minimization is not relabeled as quality maximization or a
classification of full endpoint fibers.

The original-cut isolation upgrade is supported by the independent proof
review and the inspected receipts for the two actual target words. It
removes the earlier unreviewed dependency in section 10.2, while leaving
the original cut and move alphabet fixed. Section 10's phase change still
changes the selected endpoint before the admitted unit-gap edit. No
contradiction with that merger, or phase-invariant isolation, is inferred.

The phrase "two already native small returning paths" retains T4.18:
the common 485/306 signature, $2<x,x'<2^{100}$, and
$0<E<x$, $0<E'<x'$. Under these ranges, a common suffix containing
64 odd inputs gives equal endpoints and equal actual suffix entrances at
the same shortcut clock. It does not supply a second native path.
The 144-odd lower bound applies to the entire changed window of an
endpoint-changing pair in these ranges. It bounds neither changed bits
nor individually moved symbols and permits sparse distant changes.
The owner's announced five-phase study is correctly kept separate from
the completed proof and fixed original-cut evidence.

### JASPER4: native endpoint refinement of the same resource

Section 13.2 retains ordinary integer states and the hypothesis
$R>h=v_3(y+1)$. Terminal integrality bounds the final odd run by $h$;
the last actual even step after an earlier odd input then yields precisely

```math
b\le\frac{(3/2)^R+(3/2)^h}{2}-1.
```

The refinement replaces the weaker suffix relaxation in the same-path
affine envelope. The assembly does not add it as a second independent
loss or select a favorable suffix from another path.

The qualifying-scale bound $h\le63$ and its $R=134$ consequence retain
their finite entrance-scale dependency. Two even inputs after the first
odd input do not require two separated valleys. The native equality family
establishes sharpness in its stated unrestricted class; the rational
control identifies the integrality boundary. Neither is presented as an
attainment statement at W1's endpoint or inside every qualifying fiber.
The strict, loose W1 comparison is accurately reported from the independent
review. No improved numerical entrance cap is asserted, and $h\le63$
is explicitly withheld from arbitrary larger sources.

### ONYX4: conditional endpoint-direction extension

Section 13.3 matches G4–G6 and the exact independent review. On the same
actual positive row path, the determinant alternatives give strict proper
state bounds $x_j>cx$ or $x_j<y/c$, where $c=3^{53}/2^{84}$.
The sufficient ratio interval

```math
2-c\le y/x\le\frac{2c}{c+1}
```

then places every proper miss strictly above the endpoint miss. Equality
at either guard is allowed because those state bounds are strict. The
existing descending theorem pays its lower guard automatically; the
ascending specialization retains the additional upper guard.

The assembly claims neither necessity nor optimality, supplies no ascending
attainment or coverage of all quality-above-0.1 targets, and evaluates no
logarithmic quality at zero miss. The conclusion remains unique closest
return through time 485, with no later-time consequence.

### Updated disposition

The final paragraph properly updates the former open fixed-graph question:
the declared local normal form is now accepted. It does not assert a normal
form invariant under phase changes or arbitrary coordinated mergers.
Population prevalence, a quality-sensitive description beyond the
declared graph, and useful quantitative endpoint-dependent recovery
estimates remain unresolved. **ACCEPT the mathematical assembly through
section 13 at the pinned hash.** Later substantive edits require their own
review; factual lifecycle text cannot expand this mathematical disposition.
