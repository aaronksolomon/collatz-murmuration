# Independent assembly review — AGATE4/02 §§6–7

**Proof verdict: ACCEPT. Scientific-consequence verdict: ACCEPT within the
specified first-low-cut scope.** This review covers the assembled §§6–7,
including their source comparisons, after the ONYX entrance-cap wording was
corrected. It does not extend the prior checkpoint review to §8.

## Reviewed snapshot and evidence

The inspected [AGATE4/02 work](../2026-11-19-sr04-AGATE4-02-work.md) had:

| Snapshot | Bytes | SHA-256 |
|---|---:|---|
| Entire file at review | 37,892 | `6d3343a14625bd4ded5cb91da0f7984e1aaf56a86b573d8ff807687b525203e9` |
| Prefix strictly before §8 | 34,664 | `05ed5d2ada4e60aacbfd9be2d807e5c104ed37ef433350b50929434d25d11637` |
| §§6–7 only | 18,308 | `468a73814a774f72d3df89a367ee1d010968e9a716df1e6a6c0695f775fdeeeb` |

The independent empirical and scalar receipts are distinct:

| Authorized object | Independent result | Scope |
|---|---|---|
| Three inherited recovery prefixes | 217/217 checks PASS; 239 native transitions | Reproduce the original two exclusions and Phase A relaxed pass |
| Forced-pair scalar for the retained Phase A record | 66/66 checks PASS; zero native transitions | Check the additional density bound and its strict threshold crossing |
| Assembled exposition §§6–7 | Semantic/proof ACCEPT | Check that the displayed conclusions preserve those hypotheses and outcomes |

Programs and receipts:
[original replay](verify_recovery_records_independent.py),
[original receipt](recovery-independent-verification.json),
[original proof review](recovery-independent-review.md),
[pair scalar checker](verify_forced_pairs_independent.py),
[pair receipt](forced-pairs-independent-verification.json),
[pair proof review](forced-pairs-independent-review.md).
Neither producer implementation was read or imported. This assembly audit
performs no additional trajectory replay or candidate enumeration.

## §6: first-low corridor

The assembled guards are correct. The low-source lifetime bound forces
$j\ge138$ and $L\le347$ in a surviving 485-step window. The entrance bound
and that clock rule out an all-even prefix, so $p>0$. Native propagation
after an odd step gives $3\nmid m$. This is a finite surviving-window
argument, not an inference that eventual convergence prevents a finite
eligible path.

For the **first** odd source below $M$, every earlier odd source is at least
$M$, and
\[
 1<C_{\rm pre}\le A^p,\qquad
 C_{\rm tail}=\frac{2^Ly}{3^qm}.
\]
The source interval is closed at its lower endpoint and open at its upper
endpoint. The endpoint-ratio interval has the opposite pattern. The
displayed tail selector for $0\le\varepsilon\le\alpha$ correctly retains a
closed lower bound and a strict upper bound. The original Phase A
intersection is closed at both ends because the smaller closed
near-alignment upper bound truncates the open correction corridor.

All three tabled clocks, odd counts, endpoints, correction factors,
modulo-three values, and dispositions agree with the independent replay.
The displayed Phase B maximum cross-product comparison is algebraically
equivalent to the independently verified ratio comparison. Its redundant
powers of three cancel without changing the strict sign.

The original Phase A pass is expressly historical to the floor-only tests.
Its 16,654 integers are a necessary interval, not native occupancy. §7 is
correctly presented as a separately preregistered added condition, not a
revision of the original evidence.

## §7: forced pairs and its exact consequence

The counting lemma is valid for arbitrary binary length $j$ and weight
$p$: a fixed adjacent-position partition gives at least
$\max(0,p-\lceil j/2\rceil)$ disjoint $11$ pairs. It counts actual neighboring
source positions and requires no word enumeration.

An actual pair at $v$ contributes exactly $1+5/(9v)$. Selecting the guaranteed
disjoint pairs and bounding the remaining single factors proves the stated
product ceiling. The improvement identity
\[
 \frac{P_2}{A^2}
 =1-\frac{M+1}{(3M+1)^2}<1
\]
is exact. The pair suppression is a recurrence and timing consequence,
also valid on positive prescribed rational branches with the same floor;
it is not presented as an integrality-only obstruction.

For $(j,p)=(450,274)$, the counts are 49 pairs and 176 singles. The power
cancellation in the compact scalar is correct, and the independent exact
integer comparison gives the strictly positive margin
\[
 \frac{1023}{1024}-U_{\rm pair}
 \approx4.77807352934072534\cdot10^{-7}.
\]
The strengthened source lower endpoint therefore strictly exceeds the
closed near-alignment upper endpoint. There is no equality or open-endpoint
exception. The conclusion that a full aligned target containing this same
suffix at clock 450 needs an **earlier** odd source below $M$ is the correct
contrapositive of the first-low exclusion.

The joint conclusion is exactly a failure of the three declared records
as first-$2256663$ attachments in the chosen alignment sector. It gives no
new global entrance cutoff, alignment optimum, exhaustive small-source
classification, or attained full-row path.

## Prior and peer comparisons

### REC1 and JASPER

The REC1 proof at blob
`e384b067e73bc9c9c881f4a3944d92380c008fb5` explicitly gives
\[
 \exp(\mathcal C_i)=1+\frac{1-(2/3)^{a_i}}{z_i}
\]
and allows actual cuts within an observed odd block. Its $a_i=2$ case is the
pair factor. The assembled text correctly identifies the density coupling
and fixed-control consequence as the consumer, while absorbing the
underlying identity.

JASPER4/01, inspected at blob
`812ac8aa597cf08d7986135458eed2d417dfd5f4`, has the cited high-prefix
$A^p$ allocation in Entry 2, endpoint-valuation offset bounds in Entries 3
and 5, and actual merger controls and prefix-attachment continuation in
Entry 6. The assembled comparison preserves those distinct hypotheses.
It does not add their bounds as separate correction charges or infer a
unique entrance from one tail.

### ONYX

The full locally saved ONYX4/02 source has verified Git blob
`ee73e878dff9cd98b85c3e235fce13b570395cf6`. The assembly uses its Entry 1
low-visit consequence and Entry 2 fixed-tail diagnostic; this audit does not
replay its bounded family or inverse construction.

ONYX's located low-visit cap $x<F/\theta$ applies to any eligible path with
such an actual low visit, without the AGATE alignment condition. It is not
a numerically tighter upper bound than $B$ in the aligned sector:
$\theta<1023/1024$ gives
\[
 F/\theta>1024F/1023>B.
\]
The earlier adjective “stronger” was therefore inappropriate for numerical
tightness. The corrected assembly says the cap is low-visit-specific and
applies without the alignment condition. That wording is accurate. Its
least-native-prefix-representative consequence remains valid.

ONYX's longest-record inverse diagnostic fixes the same
$1723519\to23285935970$ suffix but uses the weaker global odd-source floor
$191069$ and the target $\varepsilon=9/10$. Because the endpoint exceeds
the Phase A recovery ceiling, that weaker floor is justified for any
eligible completion. It still permits earlier odd visits in
$[191069,2256663)$ before the named suffix. The reported real overlap is
therefore compatible with AGATE's exclusion conditional on having no
earlier visit below $2256663$.

The inverse diagnostic retains a limited exponent grammar and a truncated
set of states; its failure is explicitly not exhaustive. The assembly
correctly leaves unrestricted attachment of that fixed tail unresolved.
An actual earlier low visit supplying enough correction on a prefix with
the required clocks and odd count remains a serious adverse possibility.

## Acceptance boundary

Adopt A2.6 and A2.7, the three original fixed-control dispositions, the
separately checked forced-pair exclusion, and the stated same-product
scientific interpretation. Preserve all first-low, signature, survival,
and same-tail hypotheses. Retain the original relaxed Phase A pass in its
own receipt and the earlier-low fixed-tail alternative as unresolved.

This acceptance is for §§6–7 at the recorded snapshot. §8's independently
assigned review and any later changes have their own review responsibility.

