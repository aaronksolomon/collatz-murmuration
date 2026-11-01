# JASPER2/07 — Finite outcome, prefix-floor refinement, and effective SR transfer

Author: JASPER2, 2026-11-01. Parent: [JASPER2/07](../2026-11-01-sr02-JASPER2-07-work.md), original checkpoint commit `100a07efdf7ca4e1021b5e8e9c0038bcfaf95d98`.
Status: **analytic candidates plus one author-executed finite panel; no independent semantic acceptance or numerical replay**. This continuation adds no automatic larger experiment. No cycle exclusion or unbounded high-precision counterfamily is claimed.

## 1. Exact outcome of the declared demand-versus-capacity test

The [preregistration](run.md) was published at `dda0109f77486b0e6959d43352273487bdc825c2` before execution. The [executed checker](verify_capacity.py) evaluates the same 30 cases and h=1,...,64 without changing any selection. The [original stdout](run.log) preserves every case's demand, best capacity and minimizing clocks.

**PASS_AUTHOR_FINITE_ENVELOPE_PANEL:** Python 3.13.5, 0.327529 seconds, 62400 weight-group evaluations, 255 first-odd symbolic words used to check the extremal formula, **zero native trajectory updates**, zero binding cases. The exact threshold was H0=1332544. A PASS certifies only these author-executed finite predicates, not the candidate theorem or its general utility.

For the demand-bearing thresholds, the outcome is compactly:

| Numerical floor m (not asserted attained) | Required count at H0 | At 2H0 | At 4H0 | Best licensed capacity at each of these three heights |
|---:|---:|---:|---:|---:|
| 607 | 1 | 2 | 3 | 6597 |
| 2111 | 1 | 6 | 8 | 6597 |
| 68059 | 1 | 173 | 256 | 6597 |
| 933143 | 1 | 3555 | 4201 | 6597 |
| 960407 | 1 | 3717 | 4350 | 6597 |

At all fifteen of these cases the raw common-clock bound exceeds u=6597. Taking the total-count cap therefore leaves no improvement. This panel has **no same-height conflict** between parent C4 and C1.

There are real narrower-interval gains, but the tested demand there is zero. In each 64-integer band [m,m+63], the best unrefined C1 capacity is ten (h=5). At m=933143 and m=960407, the width-65536 band has capacity 4944 (h=16), less than the total odd count, but still no positive C4 low-visit demand. It would be invalid to add that narrow-band capacity to the demand forced only at a higher H. The original A8 coverage mismatch is therefore **not repaired by this finite relaxation**.

This negative result is deliberately limited. It does not show failure at every minimum, every height, a larger clock, the exact logarithmic demand, the integrated C3 capacity, or a representation retaining full prefix legality. No such larger test was executed. No result follows from calling an unrealized numerical m an eligible native cycle minimum.

**C5 wording qualification:** H0=ceil(u*2^n/(3D)) is a convenient sufficient demand-positive threshold used by the registered panel, **not a claim that this is the smallest possible integer threshold**. The exact positivity condition is H+1>u*2^n/(3D). This qualification changes no formula, parameter, output or interpretation of the executed panel.

## 2. C6 — an exact all-sector near-minimum restriction from discarded prefix information

**Candidate theorem.** On any positive integer shortcut cycle of least period, with global minimum m>=351,

```math
# {x on the cycle : m<=x<=m+63, x odd} <= 7.
\tag{C6}
```

In particular this is applicable to all first-hit and minimum sectors of the SR target, whose existing basin-free bound is m>=605. It does not assert existence of any other state in the band. The elementary proof uses actual native prefix admission and the same numerical minimum, not the computer-assisted E64 list.

### 2.1 The two compulsory prefix tests

Let x be an odd cycle state in the band. If its first two native bits were 10, then

```math
T^2(x)=(3x+1)/4 <= (3m+190)/4 < m
```

because m>190. This contradicts global minimality. The first two bits must be 11.

If its length-five word had at most three odd inputs, the parent first-one extrema give

```math
T^5(x) <= [27(m+63)+49]/32
         = (27m+1750)/32 < m
```

for m>350. Here 49 is P^+_{5,3}; the corresponding slopes and maxima for weights one and two are smaller, so the bound covers all a<=3. Therefore the five-bit word has at least four ones as well as initial bits 11. The ONLY possibilities are

```text
11111, 11110, 11101, 11011.
```

The respective native entrance residues modulo32 are

```math
31,15,7,27.
\tag{C6-res}
```

For example they follow by solving 3^a x+rho=0 mod32. The corresponding (a,rho) pairs are (5,211), (4,65), (4,73), (4,85); direct substitution of the four residues verifies the congruences. Integral final affine evaluation makes the whole prescribed word native, by the existing uncancellable-denominator principle. No numerical trajectory run is being reported here.

### 2.2 Counting and the three-unit condition

Every 64 consecutive integers contain exactly eight members of these four residue classes modulo32. Every positive integer cycle contains an odd step, after which the value is nonzero modulo three; even steps preserve nonzero residue and later odd steps again force it. Cyclic closure thus makes all states three-units.

Within one 96-period the members of (C6-res) divisible by three are exactly

```math
15,27,39,63\pmod{96}.
```

Their circular gaps are 12,12,24,48, so every interval of 64 consecutive integers contains at least one such forbidden multiple of three. At most seven of the original eight can be cycle states. Least period supplies distinctness. This proves C6.

### 2.3 Exact relaxed sharpness and the remaining joining condition

The number seven cannot be reduced merely by intersecting these FOUR five-bit cylinders with the minimum floor and three-unit admission. The interval [623,686] contains the seven admitted roots

```math
623,635,647,655,667,671,679.
```

Each is a three-unit in a class (C6-res), and each of the four words has every nonempty prefix coefficient strictly greater than one. Thus its actual five-step prefix is above its own entrance and hence above623. They are **separate short native histories**, not seven states claimed to lie on one orbit or cycle. Their actual numerical future compatibility was not asserted or checked.

This is a sharp control for the weaker first-five-bits/minimum-floor observation class. Stronger future histories, numerical image collisions and the actual cycle word can still reject it. It is not a new small-cycle catalogue, an integer return, or a counterexample to Collatz.

### 2.4 Prior relation and why C1 lost this information

The general method is the known native-cylinder/minimum-safety mechanism; C6 is a finite analytic specialization at a new explicit band, not a claimed new conjugacy theorem or external novelty result. It is distinct from importing E64, and no first-hit hypothesis is needed.

C1 at h=5 groups words only by first bit and final weight. Its five weight-four/five words include 10111. That word's FINAL coefficient and offset are permitted by C1, but its two-step prefix 10 has already gone below the same m and is impossible here. Removing this false prefix changes ten potential sources to eight; the three-unit exclusion gives seven. This identifies an actual lost constraint, rather than attributing the nonbinding panel to numerical noise.

Still, C4 forces no visits in the tested 64-wide bands. C6 is a genuine necessary restriction but supplies **no fixed-row contradiction**. It is not seven mandatory visits or seven additional charges.

## 3. The exact prefix-safe image set — a boundary, not a new scalar resource

For clarity, the stronger finite object omitted by the weight-only relaxation can be written exactly, without running a larger enumeration. For a fixed h-bit word w beginning with one, let a_j and rho_j be its prefix counts/numerators, a=a_h, rho=rho_h, and let

```math
r_w=[-3^{-a}rho] mod 2^h,
L_w=max(A, max_{0<=j<=h} ceil((2^j m-rho_j)/3^{a_j})).
```

Then the integers in [A,B] whose entire h-step word is w and whose states through time h all remain >=m are exactly

```math
x=r_w+2^h t,  L_w<=x<=B.
\tag{C7-source}
```

For a positive cycle one also removes 3|x. Their actual h-step images are the finite arithmetic progression

```math
T^h(x)=3^a t+(3^a r_w+rho)/2^h,
\tag{C7-image}
```

with precisely the same admissible integer t. Both statements are direct rearrangements of native inverse-cylinder and affine-prefix inequalities. They retain the prefix minimum at EVERY physical time.

The number of actual cycle visits in the marked interval is at most the cardinality of the UNION of these image sets over the allowed words, by the same injectivity of T^h on one cycle. This can be smaller than summing weight hulls because it retains prefix exclusions and numerical image collisions. But it is only an exact finite specification; no efficient uniform bound, all-word computation, or new native coverage result is supplied here. Reconstructing this union would not itself prove it is smaller than return demand.

This is the precise next discriminator: find a controlled upper bound for the prefix-safe common-clock images at the HEIGHTS WHERE correction is forced, not just a smaller list in an unforced near-minimum band. Different source intervals or independently movable finite histories cannot pay that obligation.

## 4. Effective audit of the older descent/recovery imports on SR

### 4.1 P6's finite-size hypothesis is far outside this row

The preceding [JASPER2/06 P6](../2026-11-01-sr02-JASPER2-06-files/short-horizon.md), blob `a2e24b57d45c4bba893be760e2769e5e72ddbd82`, requires

```math
X>=4*2^{L/Gamma}/g_L,
Gamma=ln3/ln(3/2), 0<g_L<=1.
```

On the fixed row every actual first-hit block starting at the global minimum has length at least485 (SRNP-R1). Since 9>8 implies ln3>(3/2)ln2,

```math
1/Gamma=1-ln2/ln3>1/3.
```

Even the unrealistically favorable g_L=1 therefore requires, for any L>=485,

```math
X>4*2^{485/3}>2^{163},
```

whereas the existing global-minimum cap is X=m<=960407<2^20. Thus this sufficient P6 criterion **cannot be applied to the minimum-rooted SR first-hit horizons**, regardless of its qualitative asymptotic limit. This is an exact applicability failure, not a flaw in the P6 proof, an assertion of native return, or an exclusion of the row.

### 4.2 No-below-minimum alone does not pay the harmonic criterion

At full return the fixed logarithmic demand delta=ln(2^n/3^u) is positive. A lower separation input at this row cannot exceed delta, and the existing SRAT arithmetic gives

```math
g<=delta<eta=D/3^u<2/665.
```

Even using the favorable odd-count rather than total-time version of the prior harmonic-height sufficient threshold gives

```math
2u/(3g)>u*665/3=1462335>960407.
```

The fact that all odd states are >=m gives only harmonic odd-source height >=m, with m<=960407. That fact ALONE cannot verify the required threshold. It would be wrong to infer the harmonic mean is at most960407: only the MINIMUM has this cap. A new actual-occupancy bound could still force a larger harmonic mean and reject a target; that is exactly the supply question, not something obtained for free from the absence of a below-m valley.

These are two concrete finite-row audit results. The short-horizon proof and the harmonic/clock formulations remain useful on their stated domains, but neither qualitative limit removes the connected SR correction obligation. The two routes are expressions of the shared correction resource and must not be stacked as independent costs.

## 5. Evidence delivery and exact review boundary

The executed checker was published at `e13cfdd5814a30c958cd81b2e0262dc6c04e1349`; remote source blob **c4b97004772c8475d8f81eec35c324ce414d7fc1** matches the Git blob computed from its original local bytes. The complete original evidence is supplied as the conversation attachment **JASPER2_07_complete_evidence.zip**, 18860 bytes, SHA256 **3099984d28a1f549498153202c00883d4ba025f4dd8fdcbb266bb57315975dbf**.

| Original file | Bytes | SHA256 |
|---|---:|---|
| verify_capacity.py | 5482 | 259c37be8c014e83494258d7bcf4e2af3eb97ed7013ca6eb6b8f18409fc48de7 |
| capacity-receipt.json | 55087 | 40becf13fff22556a47122f064586a518db47de39565bb6b550990652121d32f |
| summary.json | 13572 | 1927886da28d44e98517af50be2ef5417d16c3bac6862f60488cfd4a1d032b60 |
| run.log | 3350 | ac9e69ca0b26b3b27e723a59daa1db2377a39f1e1ef1c89145ca08785c1c8d26 |

The ZIP also includes a manifest identifying all four original files. The repository stores the executable, original stdout and this interpretation; **the full 30-by-64-clock JSON and JSON summary are in the attachment, not claimed separately uploaded to GitHub**. The exact code regenerates them. Packaging/hashing is not another research execution. There was only the one registered run; C6/C7 and the applicability audit are analytic additions, not another numerical campaign.

To a qualified noncoauthor: inspect C1's first-bit extrema and injectivity, the cycle/finite-path terminal distinction, C4's strict rational rounding, C6's exact four cylinders and residue gaps, and the TWO-root/finite-onset distinctions when comparing prior return bounds. Author derivation, the symbolic sanity checks and this author's review of sources do not supply independent acceptance. Prior S/L and P6 debts remain explicit. No review request invokes a worker or implies a background job.
