# SR02 Native Head and Minimum Bound

Date: 2026-11-04. Status: canonical integration; destination review and fixed
certificate verification recorded in [CPR1/06](../../../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-int.md).
This file follows the [results standard](../../../../results-file-standard.md).

## Common Result Context

Use shortcut branches $T_0(x)=x/2$, $T_1(x)=(3x+1)/2$.
A prescribed binary word $U$ of length $h$, with $a$ odd positions $p_t$,
has numerator $\rho(U)=\sum_{t=0}^{a-1}3^{a-1-t}2^{p_t}$ and
$2^hT_U(x)=3^ax+\rho(U)$. The fixed-row target has least period
$(n,u)=(10456,6597)$, $D=2^n-3^u>0$, and actual minimum $m$.
[SRNP-R2/R3/R4](SR01-native-placement-results.md) provide the basin-free
minimum floor 605, $\eta=D/3^u<1/604$, and complete E64 coverage for any
minimum $m\le68052$. The first five E64 values are
$703,1055,1583,2111,4255$. Higher minima remain a separate sector.

<a id="srna-r1"></a>
## SRNA-R1 — Forced even boundary in the same-root lower envelope

**Status:** Proved. **Bound Result.** More generally let an actual positive
integer cycle of length $n$, odd count $u$, $D>0$ return to $x$.
For its actual head $U$, endpoint $y$, and $v=u-a>0$, put $s=\nu_2(y)$.
The remaining counts must fit, $s+v\le n-h$, and

```math
Dx\ge3^v\rho(U)+2^{h+s}(3^v-2^v).
\tag{SRNA-R1}
```

**Proof.** The remaining word begins with exactly $s$ even divisions, so
is $0^sV$, where $V$ has $v$ odd sources. Their positions are at least
$0,\ldots,v-1$, whence $\rho(V)\ge3^v-2^v$. Concatenating gives the
inequality. The symbolic minimizing word need not be native at $y/2^s$.
If there is no room for the even block and remaining odds, closure is
already impossible. This conditions the existing numerator on the actual
endpoint valuation; it is not an additional product budget.

<a id="srna-r2"></a>
## SRNA-R2 — All-sector minimum floor

**Status:** Proved. **Bound Result.** On the fixed row,

```math
m\ge4255.\tag{SRNA-R2}
```

**Proof.** The following exact 64-bit words have the indicated ordinary
integer endpoints. Their affine identities certify native admission:
a first wrong parity branch would create an uncancellable dyadic denominator.

| $x$ | Native source word $U$ | $a$ | $y$ | $\rho(U)$ |
|---:|---|---:|---:|---:|
| 703 | `1111110101111110110101110010001111011111011101110010100111011110` | 44 | 37624 | 1746354794169473285041 |
| 1055 | `1111101011111101101011100100011110111110111011100101001110111100` | 43 | 18812 | 709048913387468103707 |
| 1583 | `1111010111111011010111001000111101111101110111001010011101111000` | 42 | 9406 | 299814962127977872249 |
| 2111 | `1111110001111110110101110010001111011111011101110010100111011110` | 43 | 37624 | 1089840859380399129787 |

Each row satisfies $3^ax+\rho(U)=2^{64}y$.
For the first three, $604\rho(U)-x3^a$ equals, respectively,
$362504351443283167449421$, $81954443084794117742543$,
$7877977330114570210549$, all positive. Positive remaining numerator
would require $\eta x>\rho(U)/3^a$, contradicting $\eta<1/604$.
For $x=2111$, $s=3$, $v=6554$ and $1-(2/3)^v>1/2$;
SRNA-R1 would require $2111/604>(\rho(U)+2^{66})/3^{43}$.
But

```math
604(1089840859380399129787+2^{66})-2111\,3^{43}
=9880754577975580225007>0.\tag{SRNA-R2.1}
```

The adopted E64 coverage therefore excludes every minimum below 4255.
For $m>68052$ the conclusion is automatic. No new coverage census or
unreplayed A10 finite specialization is required.

**Compute Support.** The four fixed head identities and positive margins
are checked in the [integration arithmetic receipt](../../../coordination/rounds/sr02/2026-11-04-sr02-CPR1-06-files/checks.json).
The complete ambient E64 cover is the already adopted SRNP-R3 certificate.

## Open boundary and sources

This lower bound and [SRBC-R2](SR02-band-capacity-results.md#srbc-r2) give
$4255\le m\le c\le915263$. They do not exclude the remaining row or bound
its peak. Proper splits retain SRNP's stronger sector floor $68059$.

Sources: [AGATE A9 proof](../../../coordination/rounds/sr02/2026-11-01-sr02-AGATE2-05-files/valuation-budget.md),
[TOPAZ independent A9 review](../../../coordination/rounds/sr02/2026-11-01-sr02-TOPAZ2-04-files/late-agate-review.md),
and [TOPAZ A7 proof/replay](../../../coordination/rounds/sr02/2026-10-31-sr02-TOPAZ2-02-work.md#entry-8--independent-a7-review-and-the-three-exact-witnesses).
