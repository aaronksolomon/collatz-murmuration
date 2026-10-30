# Independent review — full blockwise repair class from accepted E64 coverage

Date: 2026-10-30, America/Los_Angeles.
Reviewer: internal noncoauthor task `/root/repair_certificate`.
Reviewed object: the proposed minimum-rooted blockwise-count-preserving class
exclusion communicated by TOPAZ2 after the first finite-certificate review.
No new numerical computation, trajectory census, or certificate rerun was
performed for this review. It reads the pinned accepted sources directly.

**Verdict: ACCEPT, with the exact rooted repair class retained.**
The fixed-root envelope, low-minimum transfer, and E64 list refer to the
same hypothetical integer return. The proof contradicts its first block.
This is a new composition/application of accepted source results, not an
additional independent arithmetic budget or exclusion of the entire SR02 row.

## 1. Inspected authoritative sources

| Source | Exact Git blob | Used content |
|---|---|---|
| [SR01 native placement results](../../../../direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | `94c51247dee8be2cc1463d585cac57c8612497fb` | Common target, R2 root/residue conditions, R3 complete E64 coverage, R4 low-minimum proper-hit exclusion |
| [SR01 attainment results](../../../../direct-exclusion/actual-orbit-packing/results/SR01-attainment-results.md) | `dda26f5427b55aac9c179a15e02db4944cf015a2` | R3 baseline word, positive determinant and $X_0<1+30000/11$ |
| [Independent E64 receipt](../../sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json) | `9472ec3c754365fe9c0eee1031b03d1dbf0d1868` | Complete accepted 70-element survivor list |

The receipt reports certificate SHA-256

`5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`,

exactly the certificate identity recorded in SRNP-R3. Its 11242 ambient
entrances, 11172 exclusions, 2077 prefix-free leaves, and 70 survivors also
agree with that canonical statement.

The receipt's historical scope text names the original earliest-branch
application. The **currently accepted R3 statement and proof** explicitly
establish its finite certificate for the complete ambient interval/residue
class, using expansion of the actual first 64 source bits. The present reuse
takes its authority from that canonical ambient coverage. It does not silently
reinterpret an unadopted branch-specific list as a wider result.

## 2. Exact class and hypotheses

The chronological word is

```math
w=C_1\cdots C_{1369}E_1\cdots E_{2490},
\tag{PC-1}
```

where each $C_i$ is one of the four permutations of $1110$, and each $E_i$
is $10$ or $01$. Thus its full counts are

```math
n=4(1369)+2(2490)=10456,\qquad
u=3(1369)+2490=6597.
```

Assume that this same displayed word is the actual native word of a positive
integer target cycle and that its displayed root is the **actual numerical
minimum** $m$. The common SRNP target context is retained. No basin,
external period floor, or generic neutral-source premise is imported.

The numerical-minimum condition is essential to the proposed composition.
Rotating a word to its minimum can change the order and alignment of its
four-bit and two-bit regions. This proof does not permit such a rotation
without rechecking (PC-1).

## 3. Fixed-root comparison — ACCEPT

For the four possible first-region blocks, the maps have common slope
$27/16$ and offsets

```math
\frac{19}{16},\quad
\frac{23}{16},\quad
\frac{29}{16},\quad
\frac{38}{16}.
```

The final-region maps have common slope $3/4$ and offsets $1/4$ or $2/4$.
Let the baseline be

```math
w_0=(1110)^{1369}(10)^{2490},
```

with full affine map $x\mapsto\alpha x+\beta_0$, and positive fixed root
$X_0=\beta_0/(1-\alpha)$. Every word in (PC-1) has exactly the same ordered
block-slope sequence, and therefore the same total multiplier

```math
\alpha=\frac{3^{6597}}{2^{10456}}<1.
```

For an affine composition, its total offset is the sum of each local offset
multiplied by the product of all later slopes. All these weights are positive.
Every local offset lies between its corresponding baseline offset and twice
that offset. Consequently the new total offset $\beta$ satisfies

```math
\beta_0\le\beta\le2\beta_0.
```

The positive fixed root of the repaired word therefore satisfies

```math
X_0\le\frac{\beta}{1-\alpha}\le2X_0.
\tag{PC-2}
```

For the assumed native cycle, this fixed root is the same numerical state
$m$, not a separately optimized rational control. SRAT-R3 gives

```math
m\le2X_0
 <2+\frac{60000}{11}
 =\frac{60022}{11}
 <5457.
```

Since $m$ is an integer, $m\le5456$. This comparison does not require the
baseline and repaired profiles to have matching intermediate states. Their
common ordered slope sequence and termwise offset bounds suffice.

## 4. Same-root E64 admission — ACCEPT

From SRNP-R2, the assumed target has

```math
m\ge605,\qquad m\equiv3\pmod4,\qquad 3\nmid m.
```

The new upper bound puts it in $[605,5456]\subset[605,68052]$.
SRNP-R4 excludes proper first hit throughout this low-minimum sector.
Hence the first coefficient contraction is the full period, so the actual
native history from $m$ expands at every positive boundary through 64.

All hypotheses of the accepted E64 definition are now satisfied at the
same numerical source $m$. In particular:

```math
m\in E_{64}\cap[605,5456].
```

This does not infer membership from height alone. The numerical minimum,
R4, and the actual native continuation supply the history predicate before
the E64 list is used.

## 5. Imported list and first-block contradiction — ACCEPT

The pinned receipt's complete sorted list gives

```math
E_{64}\cap[605,5456]
=\{703,1055,1583,2111,4255,4591\}.
\tag{PC-3}
```

The next survivor is 6383. Every value in (PC-3) is $15\bmod16$:
their values plus one are respectively
$16\cdot44$, $16\cdot66$, $16\cdot99$, $16\cdot132$,
$16\cdot266$, and $16\cdot287$.

If $m=16t-1$, then along its first four odd branches,

```math
T_1^j(m)=3^j2^{4-j}t-1,\qquad 0\le j\le4.
```

For $0\le j<4$ these source states are odd. Thus its actual first four
source bits are exactly $1111$.

But (PC-1) requires the first four source bits to contain exactly three
ones. This is a contradiction. Therefore **no member of the stated
minimum-rooted blockwise repair class is an ordinary integer target
cycle on the SR02 row**.

No new orbit was computed for this conclusion. The four-bit consequence is
symbolic, and the six-element list is a restriction of the accepted complete
E64 certificate.

## 6. Disposition of earlier TOPAZ2 work

| Earlier object | Consequence of this stronger composition |
|---|---|
| Distributed lower bounds for modifications inside the same fixed blockwise-count class | Absorbed as fixed-row exclusion tools: the entire minimum-rooted class is now excluded, regardless of how many blocks change. Their general transport/envelope lemmas can remain explanatory evidence. |
| Two-choice rational repair family with the proved displayed minimum | Its integer exclusion is subsumed, since its words lie within (PC-1). Its complete small head certificate remains an independently checked alternative certificate, not another independent obstruction. |
| Arbitrary endpoint replacement windows preserving each window's total count | Not automatically subsumed. Such windows can transfer odd inputs across their internal four-bit or two-bit blocks and therefore leave (PC-1). |
| Arbitrary redistribution of whole $A=1110$ and $B=10$ blocks | Not covered by (PC-1), which retains the two ordered regions. |
| General SR02 target | Not covered: no theorem puts every target into the displayed block class at its minimum. |

The useful fixed-class conclusion is that an integer repair must leave at
least one retained modeling condition. In the minimum-rooted setting it
must change the prescribed local count/block arrangement; increasing the
number of within-block permutations cannot suffice. Alternatively, if the
displayed repair root ceases to be the numerical minimum, this proof no
longer supplies the required transfer. Neither alternative is shown to be
attained by an integer cycle.

## 7. Review boundary

This is an independent semantic review of a **new composition of accepted
priors**. It reuses unchanged computer-assisted source evidence, as permitted
by the coordination contract. It does not claim that the reviewer reran E64,
independently reproduced its 70 roots, or performed canonical promotion.

The exact vulnerable interfaces were checked:

1. Fixed-root ordering is valid because all compared maps share the ordered
   slope sequence and positive affine weights.
2. The cap belongs to the displayed root, which is assumed to be the actual
   minimum.
3. R4 supplies actual history expansion before the E64 membership inference.
4. The six-root restriction uses the accepted complete certificate and its
   matching identity.
5. The contradiction concerns the prescribed first block, so the minimum-rooted
   alignment cannot be dropped.

**Final disposition: ACCEPT the class exclusion; RESTRICT all broader wording
to the exact rooted domain (PC-1); ABSORB the earlier fixed-class cost
restrictions as exclusion claims; leave the full SR02 target unresolved.**

