# AGATE4/02 independent review — early mergers and native alignment

Date: 2026-11-20 UTC (2026-11-19 America/Los_Angeles).
Reviewer: `/root/witness_verifier`, noncoauthor of the candidate mechanism.
Disposition: **ACCEPT sections 1–5, including the stated mathematical
scope and finite scientific consequence.**

## 1. Reviewed assembly and evidence

The reviewed [AGATE4/02 work](../2026-11-19-sr04-AGATE4-02-work.md) has
15,377 bytes and SHA-256:

```text
36016288c19baabf41ead9995b9f3e2f58d70eec83ea7026221fba6bd7196284
```

This version explicitly restricts the strict displayed chain in A2.3 to
$a\ge1$. The preceding version, SHA-256
`c83dacc407f0125c13e9ead9231c145ccacdbbe61f0f4b0a8aafc537e0d942e1`,
needed that display guard: its $a=0$ exception was explained in prose, but
the unqualified strict display would otherwise give $0<0$. The correction
resolves the issue and does not change the application with $a=2$.

The independently authored [checker](verify_alignment_controls.py) and
[receipt](verification.json) reproduce exactly the seven controls in the
[preregistration](run.md), published at commit
`3fe82ebf15bdb8035f88bf43d266704b74c99f81`.

| Artifact | SHA-256 |
|---|---|
| Independent checker | `3ccea5e5e43d8f8eb063e86ed7e2bde0f6e9e432441d9915f866f8988e710517` |
| Independent receipt | `afbffeb150616b95eabbf791a4fdc7cb934abcab9c063e743029d91462d28e1e` |
| Producer fixed-control evidence | `8926936569bed9c23e6c62d88454ff2e95eadfb98b18ccb5dc4ea4afea3b43c0` |

The independent run passed **159 of 159 checks**, with exactly 2,910 native
transitions and 485 rational transitions. The producer implementation was
neither read nor imported. Native states and words were regenerated from
the six preregistered entrances. The rational entrance was reconstructed
from the independently obtained W1 affine numerator, and its branches were
selected by actual reduced-numerator parity. Saved evidence was used only
as a comparison target. No extra seed, expanded domain, finite-envelope
replay, source query, or external write was performed.

The cached retained-source bytes reproduce their pins directly:

| Retained source | Git blob |
|---|---|
| Finite recovery checker | `8fedb998ca087adb64ad950edf41483613990da6` |
| Finite recovery receipt | `4a65bdc6fbe353b873cb1269c5d6439dd09633cc` |
| TOPAZ4/01, including the later component/clock results | `ff6da686ca551a406b96809ddeedda3876e80a9f` |

## 2. Proof correctness

### A2.1: accept the exact lifetime boundary

The finite checker uses source time zero. On reaching a state at most two,
it records `alive_last = steps - 1`. Phase B cumulatively covers all odd
integers $3\le m<M=2256663$ and records maximum `alive_last=347`, with a
longest stopping time of 348 transitions. Thus a low odd visit at time
$j\le137$ reaches the excluded set by global time $j+348\le485$.
The terminal state at time 485 is included in the target survival condition.

The boundary is correctly asymmetric: a visit at time 138 is not excluded
by this lifetime fact alone. This early-odd floor needs neither an entrance
cap nor a descending endpoint. The million-seed fact remains an inherited
computer-assisted premise, not a new replay or unconditional recovery law.

### A2.2–A2.3: accept with the explicit zero-odd exception

The actual common state at the same shortcut clock, together with the full
equal signature and identical remaining trajectory, supplies equal prefix
odd counts. Every source time in a prefix ending by 138 is at most 137.
For $a\ge1$, each correction product therefore lies in $(1,A^a]$.
The shared state identity makes the largest entrance correspond to the
smallest product, giving the printed strict entrance-ratio bound.

For $a=0$, an all-even prefix and the common state force identical entrances;
the diameter is zero. The final assembly no longer applies the strict
$a\ge1$ display to this case.

The gap-diameter estimate correctly recomputes each word's own root and
uses the common endpoint. The reverse triangle inequality handles members
on either side of that endpoint. A single reference member with
$\delta\le1$ gives $y\le(1+g)x_0\le(1+g)x_+$, which is sufficient for
the stated estimate. It does not require that every member descend or
every member meet the reference bound. A shared endpoint without a paid
common state and clock would not justify the prefix correction argument.

### A2.4: accept the native normal-word argument

The graph is explicitly the full native isolated-odd-slide graph below
$2^{100}$ at the original cut, with no alignment filter. Its component is
assumed to contain an actual entrance at most $B$; the proof does not
assume this for every member.

T4-C supplies a positive, endpoint-preserving, source-decreasing native
reduction to the normal word. Its endpoint remains above two, so the
normalized path cannot enter the invariant set $\{1,2\}$. This pays the
survival needed to apply A2.1 to the normal word.

The initial zero count satisfies $s\le36$ from $x_{\rm N}\le B<2^{37}$.
Its first odd state is therefore at least $M$, implying
$2^sM\le B<M2^{16}$ and $s\le15$. The finite residue/carry description
then permits only the two weights 2 and 6. The 15 possibilities count words,
and each word has at most one entrance below $2^{100}<2^{485}$.
This proves the asserted vertex upper bound. It is neither an occupancy
claim nor a bound on the number of components.

Members with entrances above $B$ cause no gap in the proof. The small
entrance anchors the normal-word budget, while A2.1 applies to every
surviving member regardless of entrance height. Conversely, the argument
does not classify an uncapped move graph, an arbitrary coordinated-edit
graph, or an alignment-conditioned induced subgraph.

### A2.5: accept the exact common cut and strict constant

The initial gap is $s-2k_0-6k_1$, and the first two post-odd gaps are
$r_0+2k_0$ and $r_1+6k_1$. The source of the third odd input is consequently
at the invariant time $s+r_0+r_1+2\le23$. This is before applying the third
odd map, so exactly two odd inputs precede the cut.

All later symbols agree. The actual common endpoint and the injective
common suffix map force equal states at this same clock. Thus the use of
A2.2–A2.3 with $a=2$ is paid by an actual synchronized merger, not by a
formal word comparison.

The fixed exact checks confirm $g>1/1024$,
$1025(A^2-1)<1/3000$, and every scalar comparison used in the coarser
printed proof. The diameter remains conditional on at least one member
having $\delta\le1$. The claim about any low odd visits belonging to the
shared tail follows from the verified separation between clocks 23 and 138;
no existence of a low visit is presumed.

## 3. Independent fixed-control validation

Every native control reproduced all 486 saved states, its complete parity
word, 306 odd sources, survival, endpoint, first descent, affine numerator,
root, signed root offset, relative root gap, and correction product.
The affine numerator was accumulated from the branches independently of
the endpoint equation; the correction product was multiplied over the
actual odd sources and compared with the endpoint ratio identity.

The exact checks confirm:

- The common even phase preserves alignment while changing normalized quality.
- The common odd phase improves alignment by its printed exact factor.
- The reverse-three phase worsens alignment.
- The unit-smaller actual merger improves alignment over both that phase
  and W1, with the new comparison paid by $4E<3x$.
- The edited pair first merges at synchronized time three and then shares
  the full actual tail.
- The positive lift retains W1's word and root while worsening alignment.
- All six native controls lie above $B$.

The verifier uses 240-digit direct logarithms rather than the producer's
small-ratio logarithm summation. It independently resolves the positive
lift's alignment bonus near $6.332024584\cdot10^{-143}$ bits. All saved
descriptive metrics agree to the tested relative tolerance $10^{-40}$;
the decisions themselves use exact integers or fractions.

The rational control is also exact. Starting from the independently
reconstructed noninteger root, reduced-numerator parity chooses W1's word.
All reduced denominators are odd, all 486 states exceed two, and the endpoint
equals the root. Every proper prefix coefficient expands, every proper
state exceeds the root, and the correction product equals $1/\theta$.
The first source is an odd-localization value below $M$ at time zero,
so ordinary integrality is genuinely the missing hypothesis for importing
the native stopping certificate. No logarithm was evaluated at its zero gap.

These controls validate exact recalibration and the domain boundary.
They do not instantiate a component touching $x\le B$, establish small-source
occupancy, or experimentally prove the universal component theorem.

## 4. Scientific delta and remaining freedom

The finite receipt already supplies the lifetime clock and the $x>B$
separation. TOPAZ4 already supplies the native normal form, full capped
component classification, a 7,929-vertex upper bound and coalescence by 107.
The existence of early coalescence is therefore not new here.

The accepted additional coupling is the use of certified survival to bound
the normal word's initial zero budget for a component touching $x\le B$.
It reduces the variable prefix to two odd inputs, puts its common cut by
23, and bounds variation of the absolute relative-root gap through the
single actual correction resource. This is a certificate-dependent finite
consumer combining retained results, with a new scoped alignment consequence;
it is not an independent arithmetic penalty or an external-priority claim.

The assembly correctly preserves the following limitations:

- An absolute bound on $\operatorname{diam}\delta$ does not uniformly
  bound logarithmic bonus changes near $\delta=0$.
- A component may already be very well aligned; the theorem does not
  prove universal poor alignment of the unresolved branch.
- Small-source occupancy, sharpness of the constant, prevalence, and
  cross-component optimization remain open.
- Phase changes and arbitrary coordinated mergers remain outside the
  declared local graph.
- Genuine tiny alignment gains in the saved controls do not answer the
  low-entrance question.

The second, actual-low-suffix route in section 5 is correctly labeled a
future discriminator, not a proved result or a newly attained full-row path.
No statement about that later investigation is accepted by this review.

**Final disposition: ACCEPT sections 1–5 at the pinned assembly hash.**
Future mathematical appendices or substantive changes require their own
review. Factual status and receipt-link updates do not enlarge this scope.
