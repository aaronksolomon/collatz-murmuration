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

