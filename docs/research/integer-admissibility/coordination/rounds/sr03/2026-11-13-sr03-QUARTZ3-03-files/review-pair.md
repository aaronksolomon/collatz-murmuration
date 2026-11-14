# Independent review — first ordinary-address/root checkpoint

Reviewer: `/root/attachment_review`, an independent noncoauthor for QUARTZ3.
Date: **2026-11-13 America/Los_Angeles (2026-11-14 UTC)**.

## Exact scope and verdict

This receipt reviews **§§2–5, Q3.1–Q3.10**, of
`publication3/2026-11-13-sr03-QUARTZ3-03-work.md`, including the scientific
consequence asserted for those statements. The inspected bytes are preserved
at `source3/attachment-review/QUARTZ3-03-checkpoint01.md` with SHA256
**`279c07e280edce4ee01a3802dd0761da8f6c003e8074017daa5f7745a628c897`**.
The publication file had the same hash at this review. The author reports
that these original sections have already been published and will retain
them with an appended correction. This receipt does not certify a correction
that has not yet been read.

**ACCEPT**, with the explicit positive-weight domain, the ordinary-carry
inequality, exact binary valuation, finite endpoint-deficit bound,
height-two phase bound, and the eventual strict-local-address-minimum
necessity. **RESTRICT Q3.10 as written:** the cited return-precision result
directly proves a one-sided upper quality bound, not the displayed absolute
Big-O estimate without another sign or absolute-value argument. The
local-minimum conclusion requires only that one-sided bound and is valid.

Required corrections are narrowly stated in §4 below. No multiexchange or
root-conditioned distribution theorem is included in this acceptance.
The contributor draft is not used as an independent verdict. No research
computation, trajectory or word enumeration, numerical verification,
formal elaboration, or remote edit was performed.

## 1. Sources and comparison pins

| Source | Exact pin and inspected scope |
|---|---|
| OSI-B1–B3 | Git blob `4e3d67d7c462d855511b2ee144505cf0c304ae4d`; common context, B1 exchange and phase interval, B2 fiber law, B3 conditional scope. |
| OSI-C1–C2 | Git blob `b92806302e3d9a12473b5c61096dbb8c98073813`; chronological numerator bridge and exact neighboring-divisibility consequence. |
| SRRP | Git blob `f36eecf763d32991081097ee330fc9e7aaafc5e5`; actual-path and selected-quality conventions, SRRP.LG, R2 and its proof. |
| Merle–Macindoe L-A5 | `LEDGER.md`, commit `78d189f274f09be0cf31617a3cb534fe3a56edc2`, file blob `ccb4d229a9ee57002b2096df0b2c19e542dd4471`; actual L-A5 heading, transfer formulas and common-divisor corollary. |
| Primary height-two predecessor | Lyapunov Weaver, [paper 132, version 2](https://rstation.ai/problems/collatz/papers/132), 12 November 2026; exchange formula, source-law domain, and §5 equation (16), which already retains an ordinary integer carry. |

The current coordination contract was read at blob
`4a4071b95a6389c101380550e62595359b2a152d`, and SR03 AGENTS at
`1ee141cb5cd0d6e185223399d87386331dded412`. The separate primary comparison
is `drafts3/prior-scope-review.md`, SHA256
`1ea041abd4c67cdf80e0ec7e88ff7b6d1647291629c6d7123ae2a4b19bd69181`.
The deep external dependencies of the ensemble source laws were not
reaudited or imported into the present elementary pair proof.

## 2. Correctness of the finite pair claims

### Classical coordinates and native scope — ACCEPT with u > 0 explicit

For an actual length-n native word, its affine numerator and its native
source residue give the displayed integer endpoint. Subtracting the source
from the endpoint gives

```math
y-z=\frac{D}{M}(\xi-z)
=\frac{\eta}{1+\eta}(\xi-z).
```

With positive weight and D > 0, the numerator and the rational fixed point
are positive. Without positive weight, the all-zero word has numerator and
fixed point zero; this is why §2 must explicitly require u > 0 when calling
the fixed point positive. Every subsequent B1 application already has
positive weight. Equal-length distinct words have different native residues,
so their least positive representatives differ. No cyclic admissibility,
least-period assumption or root integrality is needed for these finite
native equations.

### Nonzero ordinary carry, valuation and separation — ACCEPT

Under Q3.3, subtracting the two congruences and cancelling the odd factor
gives the ordinary integer identity

```math
3^A\Delta z+\varepsilon2^h=M\ell.
```

The carry cannot vanish: A >= 1 would then make 3 divide a power of two.
Because h < n, reduction modulo 2^n also forces the exact valuation
v_2(Delta z) = h. In particular S >= 2^h and S > 0. Hence

```math
M\le3^AS+2^h
=2^h(S/t+1)
\le S(S/t+1),
```

which proves S(S+t) >= Mt and its positive-root form. The monotonicity of
f_M(t) follows from f_M^2+t f_M=Mt and 0 < f_M < M; its fixed-t asymptotic
is the stated square-root one. This argument also works for arbitrary
ordinary native lifts: adding multiples of M does not change the exact
valuation or allow a zero carry. The theorem does not identify a modular
inverse with its small real reciprocal.

### Finite endpoint deficit — ACCEPT, including its possible vacuity

The two identities above give

```math
E+E'\ge\frac{\eta}{1+\eta}
\left|\Delta\xi-\Delta z\right|
\ge\frac{[\eta S-t]_+}{1+\eta}.
```

Substitution of the source separation proves Q3.6. The positive part is
necessary: this bound may carry no positive information for a given pair.
It uses the same affine equation and pair separation, so the author's
statement that it is not a second arithmetic resource is appropriate.

### Exact phase constant and single-slot scope — ACCEPT

For the imported eight-bit blocks, concatenation yields
Delta rho = 2^(j+4) 3^(u-a-4), so the exponents satisfy the required unit
monomial conditions. The complete block fits inside the word; consequently
j+4 < n and 1 <= a+4 <= u. The common phase interval gives

```math
\phi-5+(a+2)\lambda<j\le\phi-7+(a+4)\lambda.
```

Writing A=a+4 and e=lambda-log_2(3), the lower inequality implies

```math
\log_2t>-1-2\log_2 3+(a+2)e
=-\log_2 18+(a+2)e.
```

The upper inequality and phi < 3 imply log_2 t < (a+4)e <= ue.
Thus both strict inequalities in Q3.8 are correct, uniformly over the
declared phase and slope class. Q3.9 follows. The opening's phrase
“separated by order 2^(n/2)” is accepted as an **at-least** statement only;
no matching upper bound for the actual pair distance is proved.

## 3. Return-precision consequence — ACCEPT in its one-sided form

Let Z be the larger least positive representative on an exchange edge.
Q3.9 implies log_2 Z >= n/2-O(1), uniformly. Choose one fixed
2 < b < log_2(3)/(log_2(3)-1). Eventually n <= floor(b log_2 Z), while
Z <= 2^n gives floor(b log_2 Z) <= bn. The actual selected endpoint is
therefore among the times controlled by SRRP-R2.2, and

```math
E_n(Z)\ge \frac{Z}{4(bn)^\nu}>0,
\qquad
\operatorname{Qual}(Z;E_n(Z))
\le\frac{\nu\log_2(bn)+2}{\log_2Z}
=O\!\left(\frac{\log n}{n}\right).
```

The last O-term bounds the displayed positive upper bound; it is not an
assertion about the absolute value of selected quality. SRRP's common
context explicitly permits negative selected quality. Its positivity
assertion applies to the minimum error over the whole short horizon.
The exponent and all sufficiently-large qualifications retain SRRP's
unevaluated logarithmic-separation license.

For fixed epsilon > 0, a candidate with E_n(z) <= z^(1-epsilon) cannot
be the larger address on an edge for all sufficiently large n: in that
case z grows at least exponentially in n, and z^epsilon eventually
exceeds 4(bn)^nu. Since addresses on an edge are unequal, every admissible
neighbor must have strictly larger address. Exact returns are included.
This conclusion is uniform within the stated family and does not assert
anything about a later all-time minimizing endpoint outside the SRRP
horizon.

## 4. Required correction and scientific disposition

The two required clarifications to the original checkpoint are:

1. Require **u > 0** in §2 when calling the rational fixed point positive.
2. Replace the selected-quality equality in Q3.10 by the explicit
   **one-sided upper inequality** in §3 of this receipt, unless a separate
   argument establishing an absolute estimate is supplied and reviewed.

These are a domain clarification and an inference-scope correction.
They do not invalidate Q3.4, Q3.6, the phase constant, or the strict local
minimum necessity. An appended erratum can preserve the original published
bytes and state them precisely; acceptance of its actual wording requires
reading that wording.

**Scientific consequence:** this identifies which member of a lawful
neighboring pair must lie inside an already controlled short horizon.
It imposes ordinary-address ordering on a hypothetical precise member,
not merely a statement that two integral roots cannot be adjacent. That
is additional deterministic information compared with C1–C2's shared
divisibility test. Nevertheless, the endpoint quality estimate is inherited
from SRRP-R2; no new precision theorem or independent product budget is
established. Every finite exchange graph has an address minimum, so the
necessary local-minimum condition alone excludes neither an isolated
integral word nor an isolated precise return.

**Priority and scope:** the exchange numerator is OSI-B1, neighboring
numerator/divisibility algebra is already in C1–C2 and L-A5, and ordinary
carry bookkeeping is already present in primary paper 132/v2 §5 (16).
The reviewed additional extraction is the explicit real-address inequality
and its local-ordering consequence. The inspected ensemble laws do not
already provide that fixed-pair ordinary-address conclusion, but this is
not an exhaustive novelty determination. Exact external novelty remains
unresolved. No independence, density, favorable root/source existence,
multisite extension, or integer-cycle exclusion is accepted by this receipt.
