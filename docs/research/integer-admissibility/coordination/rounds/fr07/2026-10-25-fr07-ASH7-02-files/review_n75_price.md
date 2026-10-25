# ASH7/02 — independent optional N75 price check

Reviewer: **`/root/independent_review`**, noncoauthor. Date: **2026-10-25 UTC**.

**ACCEPT**, with the weak middle inequality specified below, the optional
pulse-price extension to the incoming75 ancestry/formal-hull setting.
This is a source-level arithmetic/proof delta; an exact ASH7/02 published
addendum is not yet covered.

The exact OAK7/02 source inspected is
**20b928a149329fb90e62b167e8217967824d531d**, §3.1–3.4, O72-N75 r1.
Its later §5.1 receipt, inspected at current work blob
**d9a0cfe51bf31bbdf171efb302fa8ca88cc7c87c**, records independent analytic
acceptance of the exact initial source. The initial historical pending
header is not used to erase that later receipt. The imported N75 theorem
and the new pulse-price check remain distinct.

## 1. Exact paired-amplitude check

On the unmodified zero-height plateau, two consecutive departures have
inverse amplitudes summing to more than $23/20$.

If the intervening mechanical increment is zero, then
$A_{t+1}=3A_t/2$ and $A_t<4/3$, so the sum exceeds $5/4$.
If it is one, then $A_{t+1}=3A_t/4$ and $A_t<2$, so the sum exceeds
$7/6$. Both are strictly larger than $23/20$.

Partition a plateau of L departures into $\lfloor L/2\rfloor$ adjacent
pairs and ignore any remaining positive departure. Each pulse removes
less than $1/6$ of clock price and their number is at most $L/40+1$.
Therefore

```math
\Pi'_{\rm high}>
\frac{23}{60}\left\lfloor\frac L2\right\rfloor
-\frac{L/40+1}{6}
\ge\frac{45L-86}{240}.
```

**Required notation correction:** the second comparison is $\ge$, not
$>$. For odd L its two sides are equal; in particular L=409 is possible
in N75. The first strict comparison remains, so the final conclusion
$\Pi'_{\rm high}>(45L-86)/240$ is unchanged.
For $L\ge408$ this is strictly greater than 68. At L=408 the numerator
margin over $68\cdot240$ is 1954.

## 2. N75 boundary and scope check

The exact N75 source keeps the original marked numerical centers and
extends their native ancestry from 54 to 75 edges. Its interpacket gaps
have lengths 723–725 and endpoint height at most 183. Reserving the final
313 edges for ascent leaves a zero-height plateau of length at least
$g-315\ge408$. Its prescribed increment remains strictly between two
and 68. Thus the checked price margin is sufficient for the corrected
pulse replacement at those endpoints.

The corrected pulse guard $p+2<B$ remains required. No observed ancestry
edge is modified; the pulses lie inside the remaining plateau. The initial
gap is still long enough for the earlier initial-price margin, and the
terminal gap retains the already checked terminal margin. The low words
remain below the prescribed increments. This supports the ancestry/formal
price-hull extension and its rebuilt mean accounting at the declared scope.

**RESTRICT:** this check does not supply O72-Q4, a later actual boundary
exponent, a four-edge future at every source, native gap attachment or
an individual return. N75 itself is stated to hold independently of Q4;
a longer native past does not cure a failing actual future edge. No Q4
compatibility is transferred from this price inequality.

**Resources:** exact analytic comparisons and source inspection only.
No arithmetic script, numerical execution, ancestry/pulse/trajectory
enumeration, finite diagnostic replay, installation, formal check or
remote write was performed.
