# Independent review of AGATE4's phase/edit merger

Date: 2026-11-18, America/Los_Angeles. Reviewer:
`/root/finite_height_literature`, acting solely as an independent reviewer of
the newly supplied phase/edit construction. No coauthor role in this
construction, no repository publication, and no producer imports.

Sources: the unchanged W1 `result.json`; the exact construction in AGATE4's
review request; and TOPAZ4/01, blob
`a09f932b0e071f002bab252ab474e7c453686801`, Claim T4-A and its declared
fixed-cut local-edit graph. The source hash and checker hash are recorded in
`merger-verification.json`.

## Disposition

**ACCEPT the explicit native unit-gap, common-endpoint pair and its exact
quality improvement.** The canonical terminal cut is also identical on the
two actual paths. These conclusions follow directly from the recurrence;
they do not depend on T4-A, a recovery certificate, or a statistical assumption.

**ACCEPT the isolation implication conditional on T4-A.** This review does
not change the publication or independent-review status of TOPAZ4's source.
The claimed graph isolation is restricted to its exact move set and cut.
Transporting the observation window changes both the cut and endpoint, so
the construction does not violate its graph invariant.

## 1. Native construction and exact attachment

Write the saved W1 word as $W=U100$, with $|U|=482$ and $|U|_1=305$.
The independently replayed W1 indeed ends in $1100$. Its entrance, endpoint
and positive miss are
```math
x=3846146139368441511935,\qquad
y=3842216467152293957969,\qquad
E=x-y=3929672216147553966.
```
The same replay confirms $v_3(E)=1$. Since the suffix $100$ is actual,
```math
m=T^{482}(x)=\frac{8y-1}{3}
 =10245910579072783887917.
```
The proposed attached predecessor is integral and has the actual prefix
```math
p=\frac{8x-1}{3}=10256389704982510698493,
\qquad p\longmapsto4x\longmapsto2x\longmapsto x.
```
It therefore realizes $100U$, with endpoint $m$. The neighboring integer
```math
p'=p-1=10256389704982510698492
```
is divisible by four and satisfies
```math
p'\longmapsto\frac{p'}2\longmapsto\frac{p'}4
 =\frac{2x-1}{3}\longmapsto x.
```
Its prefix is $001$ and its remaining actual word is the same $U$.
These two prescribed paths first coincide at synchronized step 3, at $x$;
their entire remaining state lists agree. The same-endpoint claim is thus
an explicit joined integer construction, not a comparison of independently
feasible words or an unchanged-entrance symbolic edit.

Both paths have 485 steps, exactly 306 odd sources, all 486 states above two,
and entrances below $2^{100}$. Both descend to $m$. Their first numerical
descents occur at steps 2 and 1, respectively, so the derived controls belong
to the full SR04 population and are not first-descent-at-485 controls.

## 2. Quality and its comparison

Their positive misses are
```math
E_p=\frac{8E}{3}=10479125909726810576,
\qquad E_{p'}=E_p-1=10479125909726810575.
```
The independent replay checks both exact inequalities
```math
E_p^{10}<p^9,\qquad E_{p'}^{10}<(p')^9.
```
For the comparison, $0<m<p'<p$ and
```math
\frac{p'-m}{p'}<\frac{p-m}{p}<1.
```
Consequently the precision numerator increases strictly while the positive
logarithmic entrance denominator decreases strictly. Hence
$Q_{\rm end}(p',m)>Q_{\rm end}(p,m)$, without a floating-point decision.
Descriptively, the two qualities are approximately
$0.1358716187767807220530300585$ and
$0.1358716187767807220549112629$. The improvement is over $p$; this
comparison makes no claim of improvement over the original W1 entrance.

## 3. Shared canonical terminal cut

The integer test equivalent to REC2's cut is
```math
k=\min\{t:x_t+1\ge2^{486-t}\}.
```
The replay checks every preceding boundary and obtains, for both paths,
```math
k=409,\quad x_k=262043727992937387432935,\quad
N=485-k=76,\quad q=45,\quad \ell=3.
```
Here $q$ is the number of odd sources in the actual remaining suffix, and
```math
\ell=\left\lfloor\frac{x_k}{2^{76}}\right\rfloor,
\qquad
r_V=35370136815194417175527,
\qquad x_k=r_V+3\cdot2^{76}.
```
The first four states of both paths are below $2^{100}$; in particular,
neither cut occurs before their merger. Their later state lists and clocks
are identical, which explains why the cut, cut state, remaining counts and
endpoint agree. The same fixed-data replay also verifies
```math
\left\lfloor\frac{m}{3^{45}}\right\rfloor=3,
\qquad 2\cdot3^{45}<m<2\cdot3^{46}.
```
Thus the endpoint-quotient and ternary-index tests mentioned in JASPER4's
interface hold on this exact pair, away from the boundary. No universal
endpoint decoding theorem is inferred from these two checks.

## 4. Fixed-cut isolation and phase transport

Conditional on T4-A, an edge within the declared source interval can relocate
only an odd input with at most three earlier odd inputs. If a word starts
with at least five consecutive ones, none of its first four odd inputs
adjoins a nonempty even block across which it can be moved; there are also
no leading even inputs across the fixed initial cut. Therefore it has no
edge in that fixed-cut, single-isolated-odd-relocation graph.

W1 has exactly 63 initial ones and is consequently isolated under that
conditional graph statement. Its attached reverse-three window $100U$,
however, permits the first-odd relocation $100U\mapsto001U$, with
$j=a=0$ and $d=2$. The general gap formula then gives
$(2^2-1)/3=1$, in agreement with the direct recurrence proof above.

The first operation changed the observation cut and endpoint from $(x,y)$
to $(p,m)$. The second operation preserves the newly chosen endpoint $m$.
The example therefore shows why fixed-cut graph isolation does not imply
isolation after allowed phase transport. It does not establish a global
normal form, an optimum entrance, or confluence of the enlarged move set.

## Independent evidence and scope

`verify_merger.py` replays exactly the three prescribed entrances W1, $p$,
and $p'$ from the shortcut recurrence. It reconstructs W1 before comparing
its word and every saved state, and imports no producer or previous checker.
`merger-verification.json` reports **PASS, 35 checks**, including the exact
quality inequalities, first merger, shared complete suffix, canonical cut,
and unchanged W1 source bytes. The run is saved-source validation and
verification of two fixed algebraic controls under the existing run record;
no new source panel, search, or external theorem computation was performed.

The scientific gain is a fully attained small-source merger at the target
row and a same-object demonstration of how changing phase exposes a local
edit that the original cut forbids. The native-cylinder and short merger
algebra are prior mechanisms; their joined attainment on this high-quality
485/306 witness is the present finite consequence. External novelty and
canonical promotion are not asserted.
