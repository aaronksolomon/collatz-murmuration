# IA Direction 15 Prime-Local Theory Audit

Date: 2026-09-03

Status: exact local reduction plus proposed `PL-1` interface; no new
cycle-exclusion theorem and no computation authorization

## 1. Prime Collapse Of Divisor Pressure

Let $D$ be prime. For every integer endpoint representative $E$,

```math
\gcd(D,E)\in\{1,D\}.
\tag{IA15-PLA.1}
```

Consequently the CBR/RBN divisor deficit

```math
\mathfrak d_D(E):=\frac{D}{\gcd(D,E)}
```

obeys

```math
\mathfrak d_D(E)
=
\begin{cases}
1,&E\equiv0\pmod D,\\
D,&E\not\equiv0\pmod D.
\end{cases}
\tag{IA15-PLA.2}
```

Thus the exact divisor-deficit coordinate that supplied a graded pressure on
composite rows becomes the original zero predicate on prime rows. It cannot
rank nonzero prime-row survivors or guide a proper zero exclusion. The same
collapse applies to the cyclic endpoint cofactor and to every proper-factor
carry summary.

This is a method boundary for divisor-pressure coordinates, not for the CBR
legality, response-sign, or packing inequalities themselves.

## 2. Local Contact At The Selected Prime Row

`PL-0` retained the conditional probable-prime row

```math
(n,u,z)=(116,73,43),
\qquad
D=15491551101739718820967497643203613.
\tag{IA15-PLA.3}
```

This is also the row of the previously preserved CBR-E2 height-two record
closest to the CBR-R5 boundary:

```math
M=2,
\qquad
K=29,
\qquad
\log_2(\text{CBR-R5 ratio})
=0.00065100860396682947\ldots.
\tag{IA15-PLA.4}
```

Its response is positive and octave ordered, while its endpoint gcd with $D$
is one. Under the conditional prime hypothesis this is forced by
(IA15-PLA.2), so its maximal divisor deficit contains no additional geometry.
The useful retained information is instead its near-critical CBR-R5 slack,
canonical bridge, full endpoint residue, and legal neighborhood.

## 3. Proposed `PL-1` State

The next local fast-fail state should be the **absolute-phase legal
neighborhood** of the record in (IA15-PLA.4), together with the strongest
analogues on the remaining `PL-0` rows.

For a legal bridge $L$ and declared local legal edit radius $r$, retain

```math
\mathcal P_r(L)
:=
\left\{
[E_D(L')]_D:
L'\text{ is legal and }d_{\mathrm{Hasse}}(L,L')\le r
\right\},
\tag{IA15-PLA.5}
```

the signed least residues, exact edit increments, CBR-R5 slack, CBR-R7 sign,
bridge height, plateau support, and compatible prefix/suffix boundary data.
Compare the fixed zero target with preregistered translated occupied and empty
targets under the identical neighborhood.

The local question is not merely whether $0\notin\mathcal P_r(L)$. It is
whether legality creates a target-zero gap larger or qualitatively different
from matched target gaps before the neighborhood identifies $L$ or its full
endpoint phase.

## 4. Required Dispositions

| Branch | Discriminator | Durable payload | Theory route |
|---|---|---|---|
| `PL-1S` | Zero has a strict legality-derived phase gap outside every matched-control envelope | Minimal row, bridge, radius, exact gap, control distributions, independent inequality candidate | Prove a row-uniform gap and then the prime plus exact-window transfer |
| `PL-1X` | Zero lies inside the matched target-gap envelope or a target-moving translate preserves the state | Complete overlap or alias witness | Close the declared absolute-phase neighborhood statistic; preserve the missing target correlation |
| `PL-1R` | Separation begins only when the accumulated neighborhood data reconstructs the bridge or exact endpoint | Earliest reconstructing radius/state and decoder | Noncompression boundary for the declared neighborhood class |
| `PL-1N` | The radius-$r$ neighborhood is too sparse or phase gaps never fire for any target | Worst non-firing witness and neighborhood growth | Replace radius by a theorem-defined local family, not by post-hoc feature accumulation |
| `PL-1A` | Any legality, endpoint, CBR identity, primality tag, or control audit fails | First complete failure witness | Correct the model; no transfer |

The expected adversarial outcomes are `PL-1X` or `PL-1R`. Either is useful:
it would locate the first local point at which absolute target phase becomes
ordinary or reconstructive. `PL-1S` would instead supply the severity
mechanism sought by Direction 15.
