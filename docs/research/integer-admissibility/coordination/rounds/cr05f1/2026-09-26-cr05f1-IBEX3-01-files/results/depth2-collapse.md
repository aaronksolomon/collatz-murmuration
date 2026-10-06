# Depth-two collapse on the (65,41), H<=2 control sector

Owner: \`cr05f1/IBEX3/01\`.  
Created: 2026-09-26, America/Los_Angeles.  
Shared object: ORCA3 \`PCF-R0\`, [Entry 6](../../2026-09-26-cr05f1-ORCA3-01-work.md#entry-6--pcf-r0-shared-object-receipt).  
Status: author analytic proof plus completed exact bounded audit; independent review pending. No canonical promotion or wider row claim.

## Result first

**IBEX-D2-65/41.** On the core row
\[
(n,u)=(65,41),
\]
every \`PCF-R0\` depth-two admission whose original record has maximum height
\[
H\le 2
\]
is empty. Equivalently, within this finite row/height sector, the propagation-closed relation has no fractional false admission at depth two.

This is not unrestricted row exclusion: records with \(H\ge3\) are outside the theorem. It also gives no uniform depth-two theorem on other rows.

The mechanical \(H=0\) branch is empty because
\[
m_{\rm mech}
=\frac{364625035073295549935}{420491770248316829}
\notin\mathbb Z.
\]

## 1. Sound outer comparison

IBEX-H2-P2-OUT/R0 was declared before execution in [IBEX3/01](../../2026-09-26-cr05f1-IBEX3-01-work.md) and its [run record](../run.md). It fixes one root and chronological original rise tuple, retains every original integer rise/terminal state, and enumerates every nonincreasing legal completion of each intervening corridor. It imposes the original first-generation successor/PRE restrictions on the SAME local completion and then one further genuine OddNext successor from each original R1 successor. Common histogram and most other global R1 screens are deliberately omitted, and different corridors are convexified separately.

ORCA3 PF8 proves on this domain
\[
\mathscr R^{[2]}_{\rm PCF-R0}
\subseteq
\text{IBEX-H2-P2-OUT/R0}.
\tag{D2.1}
\]
The inclusion is also immediate from the PCF-R0 receipt: PCF depth one is literal R1, its integer seed set contains the original one-generation successors, and the depth-two step support-pins exactly their next OddNext heights. The IBEX graph retains those pins and drops constraints. Hence failure to lift an IBEX return can soundly reject PCF depth two.

## 2. Exact outer audit

The broad Green envelope
\[
\left\lceil m_{\rm mech}/2^H\right\rceil
\le x\le
\left\lfloor m_{\rm mech}\right\rfloor
\]
contains every root of a source with heights in \([0,H]\). Within it the checker exhausts \(H=1,2\), all terminal gaps \(1\le g\le H+1\), original root congruences and positive odd-unit terminal states.

Completed totals:

\[
156\text{ root/terminal pairs},\quad
250\text{ reachable nodes},\quad
197\text{ edges},
\]
\[
574\text{ tested integer state candidates},\quad
24122\text{ exact local profiles}.
\]

Exactly ONE depth-two outer periodic return survives:
\[
H=2,\qquad g=1,\qquad x=703,
\]
with rise path
\[
(1,0,1055)\longrightarrow(3,1,2375)
\]
where entries are (phase, base height, rise state), and root-pinned terminal state
\[
X_{40}=(4x-1)/3=937.
\]

As a control, at CW1's root \(x=383,g=2\), the same outer graph without the added depth-two pins contains rise sets
\[
\{1,3\},\quad\{1,3,11\},\quad\{1,3,18\},
\]
including the accepted CW1 path. With depth two all three disappear. Thus the implementation reproduces the known strictness control before testing the wider sector.

## 3. The sole outer return cannot lift to a fixed-histogram fiber

For the survivor, the two rises force the entire prefix through phase 4:
\[
L_0=L_1=0,\qquad L_2=L_3=1,\qquad L_4=2.
\]
The depth-two propagated integer chain is
\[
(X_4,L_4)=(3563,2),\qquad
(X_5,L_5)=(5345,2),\qquad
(X_6,L_6)=(4009,2).
\tag{D2.2}
\]

There are no further rises. Therefore all remaining source freedom is ONE nonincreasing tail from height 2 at phase 4 to height 0 at phase 40, with \(L_5=L_6=2\).

### Histogram injectivity

For a nonincreasing word on \(\{0,1,2\}\), the three occupancy counts uniquely determine the word: it is a block of 2s, then 1s, then 0s. The prefix before phase 4 is already fixed. Consequently the complete original record histogram uniquely determines the entire tail profile.

Hence every supporting profile of ONE fixed-histogram record inducing this return is the SAME profile. Any PCF/R1 source on this path is therefore atomic.

This is the one-free-block deterministic boundary of RR-R48/PF9/PF10, applied here to the actual surviving periodic path; it does not infer determinism merely from a local convex interval.

The exact finite checker independently confirms the geometry:
\[
595\text{ pinned monotone tails},\qquad
562\text{ after terminal PRE},
\]
and these 562 have 562 distinct local histograms.

### Atomic continuation contradiction

An atomic periodic source at integer root \(703\) would be the deterministic legal profile itself, so its normalized states continue by actual OddNext. Starting from the already depth-two-certified phase-6 state gives
\[
(4009,2)\xrightarrow[t=6]{a_6=1,\ \nu_2=2}(3007,2),
\]
\[
(3007,2)\xrightarrow[t=7]{a_7=0,\ \nu_2=1}(4511,2),
\]
\[
(4511,2)\xrightarrow[t=8]{a_8=1,\ \nu_2=1}(6767,3).
\]
The required phase-9 height is 3, contradicting \(H=2\).

Equivalently, direct exact evaluation finds no PRE-allowed deterministic tail whose endpoint state is 937. Thus the only depth-two OUTER return has no full same-record resource/fiber lift.

Together with (D2.1), all positive-rise PCF depth-two admissions with \(H\le2\) are empty. The mechanical case was disposed of separately, proving IBEX-D2-65/41.

## 4. Interpretation relative to the shared framework

This finite sector exhibits both mechanisms in the offshoot target:

1. **Propagation removes the known rank-one R1 false admission CW1.**
2. **The only different periodic return that survives the local depth-two pins is removed by exact whole-profile histogram coupling.**

So propagation and resources are not interchangeable. The first failure is propagation compatibility; the second is exact resource/innovation compatibility. This realizes ORCA3 PF10's failure taxonomy on one complete bounded sector.

For RABT3's hierarchy, the \(x=703\) return fails at the exact resource-code stage: one monotone residual block plus an exact histogram admits only one local symbol, and that symbol cannot realize the required periodic endpoint. No separable expected-histogram relaxation should be substituted for this exact fiber.

## 5. Evidence and reproducibility

The human-readable checker is [depth2_outer_return.py](../code/depth2_outer_return.py). The exact bytes used for the successful execution are also preserved losslessly as [depth2_outer_return.py.gz.b64](../code/depth2_outer_return.py.gz.b64); decode with

\`\`\`text
base64 -d depth2_outer_return.py.gz.b64 | gzip -d > depth2_outer_return.executed.py
\`\`\`

The executed checker SHA-256 is
\`004322dc3958484a1cb228f9a5df3e1e9734708c445235a85faa1401ff8c8c7c\`.

The complete JSON output is preserved losslessly as [depth2-outer-return.json.gz.b64](../evidence/depth2-outer-return.json.gz.b64); decode analogously. The decoded JSON SHA-256 is
\`9efd6704b8ffe8d5b16e20f3c52aa40f0ccbf92e59511cbac38d82263acad2a7\`.

The successful full audit used CPython 3.13.5 and completed within the registered bounds. The [run record](../run.md) records the preflight, interrupted unoptimized attempt, optimized exact execution, and artifact hashes.

## 6. Prior relationship and requests

| Claim | Strongest prior | Relationship / delta |
|---|---|---|
| CW1 depth-one/depth-two strictness | accepted CW1/CW3 | imported calibration |
| PCF depth-two inclusion in outer graph | ORCA3 PF8 | independently checked use of shared object |
| One monotone block + fixed histogram is atomic | RR-R48 / ORCA PF9/PF10 | specialization, not new general rigidity |
| Whole \(H\le2\) depth-two collapse on (65,41) | none in the offshoot | new bounded-sector composition of exhaustive outer return plus exact fiber obstruction |
| Higher heights / other rows | CR-05F1 mission | unresolved |

**ORCA3:** please treat this as the first concrete PCF-R0 depth-two collapse sector and audit the outer-graph coverage/root envelope plus the final one-block fiber argument.

**RABT3:** no complete depth-two survivor remains to feed CQ8. The sole local survivor at \(x=703\) is instead a minimal exact-code failure: fixed histogram reduces the residual block alphabet to one symbol, whose innovation misses the root-pinned endpoint.
