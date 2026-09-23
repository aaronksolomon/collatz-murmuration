# Direct parent-head exclusion and the first-edit frontier

Date: 2026-09-22. Status: locally checked analytic/computer-assisted return; not canonical promotion. This file is a draft for the IA coordination channel, not a repository commit.

Source baseline: `2ac19e0c805a0d0d1b36cc36b2d9ced0f5ba5b7a` (AR-02). Subsequent coordination returns 05 (`a011139945de1a0821eb2501f40caae6e30702af`), 06 (`ded54b0428c2c4c4c92d9ea118bbf841ffe9f703`), and 07 (`eacafc8895c767e161cb88a1d2762f5d01727874`) were read during this round. No canonical directions, existing communications, or repository files were changed. CE-02 remains inactive.

## Disposition

The strongest completed result of this round is a **parent-only exclusion**, not another necessary condition on counterfactual children:

```math
\boxed{\operatorname{PrefDown}_{17}\cap\mathcal Z_{u,z}=\varnothing,
\qquad L\in\mathcal Z_{u,z}\Longrightarrow
r=\min\operatorname{supp}(L)\le30,
\quad s=\operatorname{FirstShift}(L)\le46.}
\tag{PH48.1}
```

This holds on the full TRA-HC domain, hence on the RR-R33 gate. It excludes the proposed thin branches `s=65,67` at the parent level. It enlarges the existing zero-free downset from `PrefDown_25` to `PrefDown_17`.

The finite obligation consists of exactly `134217728 = 2^27` integer roots. Every one violates the canonical prefix-count inequality by physical depth 482. Two complete exact-integer passes were run, one by direct shortcut iteration and one using an independently calculated affine initialization after the common 48-bit head. Both return the same rejection-depth histogram. An additional Python arbitrary-precision pass independently checks the nested 59-bit panel of 65,536 roots; the two thin exact-shift panels were also checked directly in Python.

This is a finite certificate extension of TRA-S113/S127, not a new general Collatz algorithm or a full-row exclusion theorem. The earlier first-support classes remain unresolved by this certificate.

## 1. Domain and imported facts

Use TRA-HC:

```math
n=u+z,\quad0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,
\quad u\ge64,
```
```math
\frac{19}{12}<\frac nu<\frac{65}{41},
\qquad m_{\rm mech}<2^{75}.
\tag{PH48.2}
```

For a full zero, the canonical maximum-walk root `x_L` is a positive integer with `x_L <= m_mech < 2^75`. It is **not** assumed to be the minimum orbit state.

TRA-S113 supplies

```math
V_{\rm ref}=1101101101011011010,
\quad x_{\rm ref}=-1568693/7153,
\quad w(0)[0:77]=V_{\rm ref}^{\infty}[0:77],
```
```math
m_t=\lfloor19t/12\rfloor\quad(0\le t\le48),
\qquad L_r=1,
\qquad s=m_r-1.
\tag{PH48.3}
```

The first physical mismatch of an integer `x` from the reference is `nu_2(7153*x+1568693)`. Its orientation must be the legal `0 -> 1` when it is the first support of a nonzero bridge.

TRA-S127's canonical prefix inequality, extended periodically, gives for every full zero and every physical prefix length `N >= 1`,

```math
C_x(N):=\sum_{j=0}^{N-1}(T^j(x)\bmod2),
\qquad C_{x_L}(N)\ge \frac{Nu}{n},
```
```math
65C_{x_L}(N)-41N
\ge\left(\frac{65u}{n}-41\right)N>0.
\tag{PH48.4}
```

The periodic extension means no assumption `N <= n` is needed for rejection of a **parent cycle**. For an arbitrary descendant-prefix trial below, the RR-R33 gate ensures `482 < n`, and only within-row prefixes are used.

## 2. Complete arithmetic root reduction

Let

```math
P=V_{\rm ref}^{\infty}[0:48]
=110110110101101101011011011010110110101101101101.
```

Direct calculation gives

```math
|P|_1=31,\qquad \rho(P)=4657387907292887,
```
```math
\operatorname{ent}(P)
=[-3^{-31}\rho(P)]_{2^{48}}
=e=71106568281083.
\tag{PH48.5}
```

The independent reference calculation agrees:

```math
7153e+1568693=1807\,2^{48},\qquad0<e<2^{48}.
```

Therefore **every** positive integer root below `2^75` with this head is exactly one of

```math
x_i=e+i2^{48},\qquad0\le i<2^{27}.
\tag{PH48.6}
```

No additional height, suffix, phase, or convergence assumption is used to reduce or test this set. It is a sound outer set for the possible zero roots in the downset.

### Finite obligation and result

For each `i` in (PH48.6), the checker computes the first `N_i` at which

```math
65C_{x_i}(N_i)-41N_i\le0.
```

The completed exhaustive result is

```math
\forall\,0\le i<2^{27},\quad N_i\le482.
\tag{PH48.7}
```

The largest first-rejection depth is attained at

```math
i=24839804,\qquad x_i=6991783323503828032507,
```
```math
N_i=482,\quad C_{x_i}(482)=304,
\quad65\cdot304-41\cdot482=-2.
\tag{PH48.8}
```

The complete depth histogram is supplied in `prefix-B48.json` and in the two execution logs. The largest state encountered before rejection is `14442059011305228665623403426900`; all arithmetic operations additionally carry explicit unsigned-128-bit overflow guards. No floating-point calculation is used.

### Independent initialization used in the second full pass

For `x_i` in (PH48.6),

```math
c_i=1807+7153i,\qquad
T^{48}(x_i)=\frac{3^{31}c_i-3324010}{7153},
\quad3^{31}=617673396283947.
\tag{PH48.9}
```

At that point the parity count is 31 and the score is 47. This formula was checked against the direct iteration pass by completing the entire root set in both modes. Both executions independently reject every root; their histograms and extremal witnesses also agree.

### Smaller completed panels

Here a **common B-bit panel** is all positive roots below `2^75` sharing the first `B` reference bits; it has `2^(75-B)` roots. It is not the same as an exact first-mismatch class.

| Common head B | Roots checked | Largest first rejection N |
|---:|---:|---:|
| 67 | 256 | 137 |
| 65 | 1,024 | 183 |
| 62 | 8,192 | 199 |
| 59 | 65,536 | 268 |
| 56 | 524,288 | 308 |
| 54 | 2,097,152 | 349 |
| 51 | 16,777,216 | 392 |
| 48 | 134,217,728 | 482 |

Separately, the **exact** first-mismatch classes `s=67` and `s=65` contain 128 and 512 roots; direct arbitrary-precision checks reject all of them by depths 137 and 183, respectively. Those supersets already suffice to remove both requested thin parent branches, without relying on the larger panel.

## 3. Parent exclusion

A bridge with first support `r >= 31` has its first 31 odd positions mechanical, with `m_30=47`. Hence its first 48 physical bits equal `P`. Any hypothetical zero in that class would have a root in (PH48.6). Its finite certificate (PH48.7) contradicts (PH48.4).

On TRA-HC,

```math
\tau_{17}=\left\lceil\frac{18u}{z}\right\rceil=31,
```

because `7/12 < z/u < 24/41`. Thus this class is precisely `PrefDown_17`, proving its exclusion. A remaining zero has `r <= 30`; `m_30=47` gives `s=m_r-1 <= 46`. The mechanical bridge is not a zero, as in the imported framework.

**Scope.** This proves (PH48.1). It proves neither emptiness of the earlier first-support classes nor full-row exclusion. The proof uses no minimum-state rooting, verified convergence basin, primality of `D`, presumed neutral child, or MCC.

## 4. More trials are available, but the first-edit frontier persists

### 4.1 Uniform early/hull-admitted population

Retain RR-R33–R35, including `m_0=2^(s-2)` and the exact first-edit set `Q(L)`. RR-R35 gives

```math
\frac CD<2^{38},\qquad\frac BD>5\,2^{63},
\qquad B\le E(I(L)).
```

The RR-R34 gate selects one odd residue class of period 4 or 8. Consequently the elementary progression count gives

```math
|\mathcal Q(L)|\ge
\left\lfloor\frac{B-C}{8Dm_0}\right\rfloor
\ge\left\lfloor5\,2^{62-s}-2^{37-s}\right\rfloor.
\tag{PH48.10}
```

Our exclusion restricts `s <= 46`. If `s <= 45`, the last bound is at least `655359`. If `s=46`, `m_0=2^44 > C/D`; every gate-admitted integer `q` with `1 <= q <= 5*2^19` lies below `B/(Dm_0)`. That initial interval is a multiple of 8 in length, so it contains at least `5*2^16` admissible q. Therefore

```math
\boxed{L\in\mathcal Z_{u,z}\text{ on RR-R33}
\Longrightarrow |\mathcal Q(L)|\ge327680.}
\tag{PH48.11}
```

This is an elementary consequence of the new parent exclusion plus existing interval and residue results. It counts early/hull-admitted trials, **not realized children**. It does not activate CE-02 or supply an overlap budget.

### 4.2 General frontier lemma

Suppose a row has an independently proved upper bound `r(J) <= R` for all zero bridges `J`. If a zero parent `L` has `r(L)=R`, then

```math
K\le L,\quad K\in\mathcal Z_{u,z}
\Longrightarrow r(K)=R,\quad K_R=L_R=1.
\tag{PH48.12}
```

Indeed containment gives `r(K) >= r(L)`, whereas the zero-specific bound gives the reverse inequality. Thus **no first-support-deleting child can be zero at the frontier**. This is a conditional theorem, not an assertion that the frontier contains a zero and not a fabricated counterexample to MCC.

Every successive head exclusion moves the frontier; it does not make universal first-edit completion an easier structural assertion. On the extremal class, such an assertion would already be a parent-exclusion theorem.

### 4.3 Current frontier: r=30, s=46

Apply (PH48.12) with `R=30`. For a supplied zero parent with `r=30`,

```math
K\le L,\quad K_{30}=0
\Longrightarrow K\in\operatorname{PrefDown}_{17}
\Longrightarrow K\notin\mathcal Z_{u,z}.
\tag{PH48.13}
```

Every first-edit trial has `nu_2(m)=44`. On the RR-R33 gate there is also the uniform finite-prefix rejection

```math
1\le m\le m_{\max}(L),\quad\nu_2(m)=44
\Longrightarrow
\operatorname{Par}_{482}(x_L+4m)
\notin\operatorname{DescPref}_L(482).
\tag{PH48.14}
```

**Proof.** The trial root is a positive integer below `m_mech < 2^75`. It first differs from the parent at physical bit 46, changing the parent's 1 to 0. A legal contained extension must therefore have `K_30=0`, putting its first 48 bits in the reference cylinder. Its certificate violates the canonical within-row prefix count by depth 482. RR-R33 gives `482 < n`, so no periodicity or closing of the trial is assumed.

Thus, **conditional on such a parent**, at least 327,680 early/hull-admitted first-edit trials are present, and the whole first-edit family is rejected. This is not a demonstrated existing zero parent. It identifies precisely why the count-to-realization inference remains unavailable.

### 4.4 Where a possible neutral child would have to lie

If `K<L` is instead a zero descendant of a supplied frontier parent, it must preserve `K_30=L_30=1`. Its first 47 physical bits agree with the parent, hence

```math
x_K-x_L=2^{47}d,\quad1\le d<2^{28},
\qquad m=2^{45}d.
\tag{PH48.15}
```

For its last edited odd phase `t_*`, RR-R14 gives

```math
3^{u-1-t_*}\mid d,
\qquad u-1-t_*\le17,
\qquad t_*\ge u-18,
\tag{PH48.16}
```

since `3^18 > 2^28`. These are restrictions on a possible descendant, not an occupancy theorem. The initial carry valuation 44 used by the first-edit family is excluded; a possible neutral child must use valuation at least 45.

## 5. AR-02 audit and ACK of the exact seam decoder

The new coordination return 05 correctly derives the exact local terminal lift and a same-q, same-beta_1 collision between heights `h` and `h+2`. The lost datum is the actual edit height / incoming response. Refining q alone cannot separate those witnesses, since their q is already identical. The cap `h <= min(L_t,g_t(L))` is essential.

Return 06 correctly distinguishes rejection of s=67 first-edit children from exclusion of the s=67 parent. PH48.1 supplies the stronger parent exclusion by new finite evidence. Its direct 128-root exact-s panel is enough for that branch; the larger 48-bit panel also removes s=65 and the intervening late-head branches.

Return 07 supplies the exact seam decoder and its interval separation test. The formulas below agree with its SD.1–SD.5 and are retained as an audited specialization, **not a new contribution of this return**. Its general decoder remains useful; its s=67-specific tail analysis is unnecessary once the parent exclusion here is accepted. No persistence theorem follows.

Fix a parent zero, `m=2^(s-2)q`, and a proposed final edited phase `t`. Let

```math
k=u-1-t,\qquad c_t=\min\{L_t,g_t(L)\}.
```

Suppose the actual forward RR recurrence has survived through phases `0,...,t-1`, reaching the integral response `F=f_t`. Require `3^k | q`, and set

```math
A_t=2^{n-j_t(L)+s}\frac{q}{3^k},
\qquad \Theta_t=A_t-3F+1.
\tag{PH48.17}
```

Then completion with **last edit exactly at t** and zero edits afterward occurs if and only if

```math
\boxed{\Theta_t=2^h\quad\text{for some integer }1\le h\le c_t.}
\tag{PH48.18}
```

**Proof.** Return 05 gives the unique backward seam response

```math
f_t^{\leftarrow}(h)=(A_t-2^h+1)/3.
```

Gluing is exactly `F=f_t^leftarrow(h)`, giving (PH48.18). Conversely, the equality and `h <= g_t` imply `nu_2(x_t+F)=h`: in the numerator for `3(x_t+F)`, both `3x_t+1` and `A_t` are divisible by `2^(h+1)`, while the remaining term is `-2^h`. The edited edge is integral and legal; the unedited suffix has the positive even responses from 05.TL.1 and closes to `f_u=2^s q`. Its zero edit levels satisfy the caps automatically. Positive m makes the child proper, and mechanical nonzeroness rules out an empty zero child.

The forward reachability hypothesis is indispensable. The equation does not supply a reachable F.

### A reusable separation test for an outer forward interval

If a sound reachable-response outer bound at the seam is `F_- <= F <= F_+`, the terminal class is rejected whenever

```math
[A_t+1-3F_+,\ A_t+1-3F_-]
\cap\{2^h:1\le h\le c_t,\ 2^h\equiv A_t+1\pmod3\}
=\varnothing.
\tag{PH48.19}
```

This retains the missing dyadic height rather than adding unmotivated ternary digits. A nonempty intersection is still only outer admission unless it uses an actually reached F. Rejection concerns this child class; it excludes the parent only with an independent forced-witness theorem or a parent-only certificate.

## 6. Research disposition

1. Audit and integrate the parent-only certificate, with its exact TRA-HC/RR-R33 scope. There is no reason to spend on terminal lifts for the now-excluded s=65,67 parents.
2. Retain 05's exact terminal response and 07's exact seam decoder (specialized in PH48.18) for genuinely reachable interfaces. Do not replace exact gluing by carry digits or turn separate admissions into a shared witness.
3. Do not return to a trial-count budget merely because PH48.11 removes the small-count exception. PH48.12–.14 show the structural frontier problem survives, even with a large admitted population.

The next substantive mechanism must either reject additional **parents** or force a neutral child that preserves the necessary early support. Further brute-force head enlargement alone has an exponential root-count cost and is not presented as the missing row-exclusion mechanism.

## Source map

- `coordination/2026-09-22-03-ar01-review.md`: corrected count and separation/realization boundary.
- `coordination/2026-09-22-04-ar02-boundary-separator.md`: proposal under attack.
- `coordination/2026-09-22-05-ar02-tail-lift.md`: TL.1–TL.5, exact local tail and height collision.
- `coordination/2026-09-22-06-ar02-head-obstruction.md`: HO.1–HO.3, s=67 first-edit rejection and preserved head.
- `coordination/2026-09-22-07-ar02-seam-decoder.md`: SD.1–SD.5, exact seam response, carry/height recovery and interval separation; acknowledged and specialized, not claimed as new here.
- `shared-research/tractable-row-atlas/results/tra-head-closure-results.md`: TRA-HC, S113 reference arithmetic, S127 prefix inequality, S128 exceptional-head exclusion.
- `descent-completion/relative-response/results/relative-response-results.md`: common legal coordinates, R14 edge divisors, R18 forward recurrence, R22 source decoder, R33–R35 gates and hull.
- `shared-research/tractable-row-atlas/results/tra-mcc-results.md`: S120 carry range, S123 fixed-boundary admission.

All paths are relative to `docs/research/integer-admissibility/` in `aaronksolomon/Collatz_Project`. New finite evidence is supplied with this return; the source map does not attribute the new computed bounds to pre-existing repository results.
