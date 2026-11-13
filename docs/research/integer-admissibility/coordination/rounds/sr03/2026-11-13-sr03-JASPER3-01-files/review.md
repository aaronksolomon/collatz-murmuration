# Independent review of JASPER3/01 and its fixed catalogue

Reviewer: `/root/certificate_review`, independent helper to JASPER3.
Date: **2026-11-13, America/Los_Angeles**.
Role: semantic review and independent fixed-certificate replay; no material
authorship of J3-L1, J3-L2, the primary catalogue, or the real 222 control.
No reserved SR03 identity or remote publication was claimed.

**Verdict: ACCEPT the inspected elementary statements and PASS the registered
finite certificate.** This is not canonical adoption, a novelty certificate,
a general cycle exclusion, or a formal verification claim.

## 1. Exact inspected objects

The semantic review inspected the initial work text at SHA-256

`47310be654d550142f397e40b4f1886ee6e9b566bb0c0d10118378d4ebdabad1`

and the following sources. The work hash pins the inspected initial §§1–7;
later appendices or revised mathematical claims are not accepted automatically.

| Object | SHA-256 |
|---|---|
| `band_catalogue.py` | `9d095b68f462dcce1ad4fe116a1fc42e71379009643341e9ef9d442cd9901ea2` |
| Preregistered `run.md` read for replay authorization | `ca3c33368bb1473ef4a7c0de1b36a6942e43fcde623fc834a06614797f14c8ac` |
| `catalogue.jsonl` | `e21c84c126d63254a727fa900a4730818ec72bb1447b3c41a656f9863868700c` |
| `summary.json` | `36885f027c2dabe633c4b2d326bf7e6d5968b478310d791aed7a93447d7c1220` |
| Primary `run.log` | `12c26a970028cc355033b6f3a4a8bfd34371095b0c46d5bef8b1483c3167a6d6` |
| Independent `verify_certificate.py` | `d01f4718940b525ba59cbee5170c29f943162982acf578cf4e1fc7ff0df582b0` |

The parent reported preregistration publication before the primary run at commit
`59418bcc64a6091f5278e95d357791e3e0de1a33`. I inspected the local preregistration
and used its one permitted fixed-domain independent replay. I did not inspect
that remote commit myself.

## 2. Semantic review

### J3-L1: physical band plus finite height guard

**ACCEPT**, including the non-strict guard. For a connected length-$k$
subwindow in $[m,2m)$,

```math
S_{i+k}-S_i
=k\lambda_3+\sum_{t=i}^{i+k-1}
\log_2\left(1+\frac1{3x_t}\right)
-\log_2(x_{i+k}/x_i).
```

The endpoint logarithm lies strictly between $-1$ and $1$, and the positive
correction is bounded by $k\log_2(1+1/(3m))$. The proposed guard makes the
integer exponent sum either $\lfloor k\lambda_3\rfloor$ or
$\lceil k\lambda_3\rceil$. Applying this to all subwindows, rather than only
prefixes, puts all prefix deviations in a set of diameter less than one.
The choice $\beta=\max_j(S_j-j\lambda_3)$ then gives one common intercept.

The strict endpoint inequalities explain why equality in the height guard is
harmless. The integer-power version of the guard is exactly equivalent.
This proof needs no continuity or irrational-rotation-number theorem and applies
to real branch paths with integer exponents. Ordinary state integrality enters
later; the result is not an additional correction budget.

### Mechanical-word enumeration

**ACCEPT.** The $b$ irrational breakpoints plus zero give exactly $b+1$
half-open phase cells. At the $j$-th breakpoint the displayed formula for all
prefix floors is correct, including negative $k-j$. Sorting the exact rational
numbers $2^{\lceil j\lambda_3\rceil}/3^j$ sorts those breakpoints.
The code's bit-length formulas implement the floors and ceilings correctly.

The count is the candidate-language size, not the number of words realized at
each physical height.

### J3-L2: exact native progression

**ACCEPT.** Reducing the terminal identity with its odd endpoint gives one
residue modulo $2^{S_b+1}$. For sufficiency, a nonintegral intermediate state
has an uncancellable dyadic denominator. An even intermediate state would create
such a denominator at the next prescribed division. Thus the odd integral
terminal condition ensures all preceding branch states are odd integers and
each division exponent is exact. The extra terminal bit is indispensable and
is retained by the script.

### Same-entrance band interval

**ACCEPT.** For odd integer states, an integer $m$ exists in the registered
range precisely when

```math
\max\left(m_0,\frac{\max_jx_j+1}{2}\right)
\le
\min\left(m_1,\min_jx_j\right).
```

This is equivalent to the displayed individual floor/cap and pairwise
$x_j\le2x_\ell-1$ inequalities. They are applied to one affine entrance
variable. Intersecting the resulting rational interval with the native
progression is therefore exact, rather than an independent-cell relaxation.

The progression count and removal of entrances divisible by three are correct.
No assumption that distinctness holds or that the path closes is hidden in the
catalogue.

### Real/native 222 control

**ACCEPT independently.** Three $(3x+1)/4$ branches yield
$(27x+37)/64$. For $m>1$ the full decreasing real path lies in the band
exactly for the stated entrance interval, nonempty when $m<37/10$.
The supplied witness $7/2,23/8,77/32,263/128$ satisfies all branch and band
conditions. Native odd-terminal admission is $x\equiv1\pmod{128}$, whereas
band containment forces $x<37/5$. The only positive native candidate there is
1, which is excluded by $m>1$. This removes that particular real failure;
it proves no universal unguarded native rigidity.

## 3. Independent replay design

The independent checker [verify_certificate.py](verify_certificate.py) imports
no primary-module code. It verifies the saved domain only:
$m_0=4255$, $m_1=915263$, $1\le b\le24$.

Its independent routes are:

1. A rational comparison slope is certified by integer power inequalities.
   Rational intercept **interiors**, rather than the primary breakpoint formula,
   generate the words. Each generated word is checked against every true
   irrational-slope subwindow discrepancy condition. Inclusion and the known
   $b+1$ cardinality prove complete language coverage.
2. Native residues are reconstructed by **backward modular peeling** from an
   odd terminal state modulo 2. This does not use the primary forward numerator
   formula.
3. A one-variable Fourier–Motzkin elimination removes the auxiliary band
   parameter from its lower and upper bounds. The resulting entrance interval
   is compared exactly with every saved interval.
4. Counts use progression-index endpoints and a separate congruence count modulo
   three. Saved witness paths are replayed directly through the stated odd
   recurrence and checked for the same allowed band interval.
5. Guards, per-length counts, terminal counts and source hashes are checked
   against the saved receipt.

Every completed length was flushed to
[independent_review.log](independent_review.log).
The final machine-readable receipt is
[independent_review.json](independent_review.json).
The replay completed successfully in less than one second. No start census,
extended horizon, new band range, installation, external compute, or Lean check
was performed.

## 4. Verified finite conclusions

All **324** registered word cases and all **24** guards pass the independent
check. The decisive suffix of the count table is:

| Odd transitions $b$ | Mechanical words | Native entrances in some registered band | Entrances prime to 3 |
|---:|---:|---:|---:|
| 11 | 12 | 44 | 30 |
| 12 | 13 | 14 | 9 |
| 13 | 14 | 3 | 1 |
| 14 | 15 | 0 | 0 |

Every longer registered length is also empty. The first empty length is 14,
with or without the three-unit restriction.

Together with J3-L1's coverage and the adopted moderate-row minimum range,
this proves:

> An actual odd trajectory contained in one band $[m,2m)$, with integer
> $4255\le m\le915263$, has at most **14 consecutive odd states**.

This conclusion does not require least-period distinctness or an unknown
continuation theorem. A longer episode would contain a forbidden 14-transition
prefix.

## 5. Attainment and the unique cycle-eligible maximal window

The bound is sharp for the declared **local band-path class**.
The only prime-to-three 13-transition entrance is **322667**, with states

```math
\begin{aligned}
&322667,\ 484001,\ 363001,\ 272251,\ 408377,\ 306283,\ 459425,\\
&344569,\ 258427,\ 387641,\ 290731,\ 436097,\ 327073,\ 245305.
\end{aligned}
```

Its allowable integer band parameters are exactly

```math
242001\le m\le245305.
```

All fourteen states are distinct and prime to three. It is not asserted to close
into the target cycle or to satisfy every incoming attachment.

The other native 13-transition entrances are 105579 and 1206945; both are
divisible by three and therefore are not states of a positive integer cycle.

Consequently, for a hypothetical least-period moderate-row cycle, the
same-cycle window counts satisfy

```math
L_{14}=0,\qquad L_{13}\le1,\qquad L_{12}\le9.
```

The last two use distinct actual starting states on the least cycle.
If its minimum lies outside $[242001,245305]$, then $L_{13}=0$, and every
low-band episode has at most 13 odd states. These are placement consequences,
not independent additions to the product or canonical-numerator budget.

## 6. Review limits

No required repair was found in the inspected elementary proof or code.
The semantic and fixed-certificate acceptance does **not** establish external
novelty, check the full external preprints, import their global conclusions,
settle the moderate row, constrain arbitrary later recovery, or improve an
all-time closest-return bound.

The source-level 25-state comparison, adopted minimum bounds and bibliographic
claims remain imports of the work note; this review checked their mathematical
use, not their entire upstream proofs or external priority. Later mathematical
additions to the parent work file need their own delta review.

## 7. Delta review: forced successor and sharp placement threshold

The parent subsequently requested an independent check of two explicit
attachment consequences, using the existing catalogue and supplied state
vectors. This was a fixed-fixture verification, separate from the registered
catalogue replay; no new parameter sweep was conducted.

### 7.1 The maximal local window cannot attach to the target cycle

**ACCEPT.** The unique three-unit 13-transition witness in §5 ends at 245305.
Its forced next odd state is

```math
\frac{3\cdot245305+1}{4}=183979.
```

This is smaller than 242001, the least band parameter allowing that witness.
If the band parameter is the actual minimum of a cycle, the next state is
therefore impossible. The two other local witnesses have entrances divisible
by three and are already unavailable on a cycle.

Consequently, throughout the adopted moderate-row minimum range,

```math
L_{13}=0,\qquad
\text{every low-band odd-state episode has length at most }13.
```

This strengthens the local 14-state cap, using one additional **same-path**
attachment. It uses neither a convergence basin nor an assertion about arbitrary
future peaks. The weaker §5 statements remain correct and are superseded here
for the cycle application.

### 7.2 A sharp threshold for a freely chosen integer band parameter

**ACCEPT in the stated local-path domain.** The supplied 15-state path is

```math
\begin{aligned}
&1025915,\ 1538873,\ 1154155,\ 1731233,\ 1298425,\ 973819,\\
&1460729,\ 1095547,\ 1643321,\ 1232491,\ 1848737,\ 1386553,\\
&1039915,\ 1559873,\ 1169905.
\end{aligned}
```

It realizes the catalogue's length-14 word with cut index 5 and least native
residue 1025915. Its minimum and maximum are 973819 and 1848737. Thus its
allowable integer band parameters are exactly

```math
924369\le m\le973819.
```

All fourteen other length-14 words in the same fixed language have least
positive native residues at least 1935865, already exceeding the selected
path's maximum 1848737. Their maximum state is at least their entrance.
Higher positive lifts increase every affine state because every forward
coefficient is positive. Hence no word or lift in this complete language can
have band parameter below 924369, and the displayed path attains that bound.

The height guard was certified at 4255 and is monotone in the lower height.
Accordingly **924369 is the sharp minimum freely chosen integer band parameter
for a 15-state native dyadic episode with $m\ge4255$**.
This is not a sharp cycle-minimum theorem or a completion of the path into a
cycle. In particular 924369 is divisible by three and is not one of the
displayed states; the role of $m$ here is an auxiliary band parameter.

The exact checks and source/checker hashes are preserved in
[attachment_review.json](attachment_review.json), generated by
[verify_attachments.py](verify_attachments.py). Both fixtures pass.

## 8. Review of the assembled outcome and attachment-phase preflight

The actual parent work §8, including J3-C1/C2/C3, has now been inspected at
whole-file SHA-256
`641779f9914058709ce38e4feddc52b0f29b2138bfbba12613ef3f5395cb714e`.
**ACCEPT** its assembly of the independently checked certificate and attachment
deductions. It distinguishes the union of allowable band parameters from counts
at each individual minimum, odd-state length from odd-transition length, and
local band attainment from completion into a cycle. The C3 threshold is correctly
scoped to a freely chosen integer band parameter, not a cycle minimum.

The proposed next phase may use only the nine three-unit length-12 witnesses
already present in the fixed catalogue, with at most 64 additional odd
transitions after each saved endpoint. **No extension was run at this preflight.**
For this input selection each relevant row has exactly one three-unit entrance.
In particular, cut index 9 has eligible entrance 1129273; its least native
residue 80697 is divisible by three and must not be substituted for that witness.

A sound whole-interval rejection requires an exact odd value strictly below the
lowest compatible band parameter for that same witness. Leaving the band upward
is permitted, and falling below only the interval's upper endpoint is not enough
to reject all possible cycle minima. Unresolved trajectories at the fixed
horizon remain explicit survivors.

The independent check will derive the exact nine inputs from the pinned
catalogue, replay primitive shortcut steps rather than import the primary
accelerated routine, verify per-step and aggregate affine identities, and check
the first-crossing and horizon conditions. If every witness is rejected, the
result is no 13-state low-band odd window, equivalently L12=0 and an episode cap
of 12. It does not establish that all shorter episodes fail or introduce a
second correction budget. Execution awaits the parent's confirmation of the
new preregistration publication.

## 9. Executed second-phase review: all nine attachments fail

**ACCEPT J3-C4.** The parent confirmed publication of the second preregistration
at commit `2b35d4ee7caf78bd0c8adbef99856da0c712a3e4`, with `run.md` blob
`13b93194d1f0c5ae6600f26380b9057d06775ce4`, before the primary execution, and
then authorized this independent replay. The local preregistration bytes
inspected in this phase have SHA-256
`40dd7e766ad4fc2f7a478cce9eb7a16a8bfcdfbf3b1a885cd6ec0c9eb7ab73bf`.

The executed independent checker is
[verify_continuations.py](verify_continuations.py). It imports neither the
primary continuation routine nor the original catalogue generator. It selects
the nine witnesses from the previously independently verified and hash-pinned
catalogue, checks exact coverage without replacement or duplication, checks
their original 13-state paths and exact common-band intervals, and then uses
literal shortcut-map steps to verify each supplied continuation. In addition,
it checks the recurrence at each odd transition and independently reconstructs
the aggregate affine constant as the closed sum

```math
\rho_q=\sum_{j=0}^{q-1}3^{q-1-j}2^{E_j},\qquad
E_j=\sum_{i=0}^{j-1}e_i,
```

so that $2^{E_q}y_q=3^q y_0+\rho_q$ holds for the saved original endpoint
$y_0$ and the final continuation state $y_q$. Each recorded terminal crossing
is the first odd value strictly below that witness's lowest compatible band
parameter; no preceding extension state crossed that threshold.

| Original entrance | Exact compatible band interval | Additional odd transitions | First odd value below the interval | Strict margin below its lower endpoint |
|---:|:---:|---:|---:|---:|
| 941051 | [893265, 915263] | 1 | 178855 | 714410 |
| 322667 | [242001, 258427] | 2 | 183979 | 58022 |
| 905209 | [644433, 678907] | 4 | 290323 | 354110 |
| 1018361 | [688173, 724987] | 2 | 290323 | 397850 |
| 490297 | [294513, 310267] | 5 | 235877 | 58636 |
| 1129273 | [635217, 678331] | 1 | 429257 | 205960 |
| 158369 | [84561, 89083] | 3 | 33863 | 50698 |
| 1008289 | [511026, 538363] | 2 | 71863 | 439163 |
| 484001 | [242001, 245305] | 1 | 183979 | 58022 |

All nine reject, using **21 additional odd transitions in total**, with a
maximum of **5** for one witness, within the registered cap of 64 per witness.
Every residual compatible-minimum interval is empty; there are no survivors.
The verifier reproduces the primary aggregate summary exactly.

To apply the result to a cycle, suppose a low-band episode contained 13
consecutive odd states, where the band is $[m,2m)$ and $m$ is the actual cycle
minimum in $[4255,915263]$. The mechanical-word coverage and native catalogue
force its 12-transition window to be one of these nine three-unit witnesses.
For that witness, the actual $m$ lies in its displayed compatible interval.
Its deterministic continuation contains an odd value below the interval's
lower endpoint, hence below $m$, contradicting that $m$ is the global minimum
of the same cycle. Therefore, throughout this adopted moderate-row range,

```math
L_{12}=0,\qquad
\text{every low-band odd-state episode has at most }12\text{ states}.
```

This statement applies to every placement of such a window on the target
cycle, not only to windows beginning at its minimum. It strengthens the cycle
consequence in §§7.1–8. It does not change the sharp local 14-state result,
because that result allows an auxiliary band parameter without a global cycle
minimum. The continuation may leave the band upward: the global-minimum
contradiction uses its later exact descent. No future-peak restriction,
convergence-basin import, shorter-word expansion, or conclusion excluding the
entire moderate row was used.

The exact execution evidence is
[continuation_review.json](continuation_review.json) and
[continuation_review.log](continuation_review.log). SHA-256 hashes for this
completed replay are:

| Object | SHA-256 |
|:---|:---|
| Independent checker | `ef5b1dfcfe8c202edd49a35337775afed9f4bddf8c8810af049335d1977ee770` |
| Independent receipt | `8f74623d35aaf0b8de40280e503dc77c48b34528c632dde80ecdffb8422bdf2e` |
| Independent log | `49c075d3e20dab5fea93d35f156699943a10e63363281e62e05d5b68a9d0360c` |
| Primary continuation script | `2d39d3aa8e21d87b5d1f88c6befef61a0b12c71eec691938db169d2649c69768` |
| Primary continuation records | `7f7520ea6fc33b57f2347b7e31643fdcc6775e8d6504c4650ec6ac57142af302` |
| Primary continuation summary | `d576fde018da248b87c219f27e7efac4166fe911d9a1e1b9bf1898f72ca02c4f` |
| Primary continuation log | `7c1116e4fdd306f5a9f32e761786aaf7d1c802df5f41d7a107cf183b1a5bed94` |

No mathematical correction was required in the inspected continuation
certificate. This acceptance covers J3-C4 as stated above; a later assembled
parent-work revision is not implicitly reviewed merely by this verdict.

## 10. Actual assembly review: opening and parent work §9

The assembled parent work opening and §9 have now been inspected at whole-file
SHA-256
`d72d2ac1fce612b93cd53bb384b19839be055de4d54882060d0498ec819fe0db`.
**ACCEPT their mathematical assembly of J3-C4.** This records an actual review
of those sections; it does not replace the historical source hashes above.

The stronger local path statement is valid: for any integer
$4255\le m\le915263$ and actual positive odd path with $x_0$ prime to three
and $x_0,\ldots,x_{12}\in[m,2m)$,

```math
\min_{13\le j\le17}x_j<m.
```

The complete catalogue supplies exactly the nine eligible entrances, and the
verified continuations reach a value below the lower endpoint of the
corresponding compatible band interval after one to five additional odd
transitions. Thus one of $x_{13},\ldots,x_{17}$ is below every compatible
$m$. No cycle, least-period distinctness, or restriction on the intervening
upward states is needed for this path statement. Only the later corollary uses
that $m$ is an actual cycle minimum. Positive cycle states are prime to three,
so that corollary applies at every possible placement of a low window and
gives $L_{12}=0$ and the episode cap of 12.

All nine rows of the assembled table agree with the already checked source
certificates, including the original endpoints, compatible intervals, attached
exponents, and final odd values. The reported total of 21 additional odd
transitions and maximum of five are also correct. The opening retains the
distinction between the sharp local 14-state result and the 12-state cycle
episode upper bound; it does not assert attainment of the latter. Its sharp
band-parameter threshold remains the previously accepted local-path result.

The numerical comparison in the structural-test paragraph is consistent:
an episode cap of 12 alone gives the stated weaker bound
$h\ge\lceil6597/13\rceil=508$. This review attributes no $h\ge890$
conclusion to J3-C4. Any equality-case consequence obtained from the older
same-rank charge has a separate source and separate review.

No new arithmetic experiment or continuation was run for this assembly
review. The external-priority and targeted-literature-search statements in
the work remain outside this certificate review's acceptance, as stated in
§6; their presence does not strengthen the proved mathematical claim.

