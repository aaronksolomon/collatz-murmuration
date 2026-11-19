# Independent review — native endpoint valuation and suffix offsets

Date: 2026-11-18, America/Los_Angeles. Reviewer:
`/root/finite_height_literature`, independent reviewer, not a coauthor.
Object: new Entry 3 of JASPER4/01, pinned Git blob
`4f4913ec12c7f957cc35c07a18d1d87080376a02`.
Status: **ACCEPT the native endpoint refinement and its stated finite
consequences.** Entry 4 remains the author's comparison-only literature
assessment; no external theorem is imported by this review.

The exact remote blob was fetched read-only. The local snapshot matches it
after removing one additional final LF; no peer file was changed. Entry 2's
earlier review remains at `jasper-envelope-review.md` and is unchanged.

## 1. Claim dispositions

| Object | Disposition |
|---|---|
| J4.22, endpoint-sensitive suffix offset | **ACCEPT** for an actual positive integer suffix, with $R>h=v_3(y+1)$. |
| J4.23, full-path consumer | **ACCEPT**, using the same suffix and the floor on the actual first $u-R$ odd sources. It replaces the weaker suffix relaxation; it cannot be added as an independent loss. |
| J4.24, sharp native family | **ACCEPT** for the supplied congruence family. It attains equality in the unrestricted stated class, not at every independently prescribed endpoint or inside the qualifying scale. |
| Rational $94/9$ control | **ACCEPT** as a parity-legal path in the odd-denominator localization and a counterexample to extending the native bound there. It is not an ordinary-integer target witness. |
| J4.25, two-even gate | **ACCEPT**. It counts two even inputs after the suffix's first odd input, not necessarily two separated even runs or valleys. |
| $R=134$ specialization | **ACCEPT** for a qualifying target under the inherited finite entrance bound. It does not exclude the row. |
| Entrance cutoff | **Unchanged:** the currently reviewed numerical cutoff remains $1005^{10}$. Entry 3 claims no new cutoff optimization. |

## 2. Independent analytic audit

### Terminal divisibility and the last even step

Let $r$ be the number of consecutive odd inputs at the end of the actual
suffix. With $v$ the source of that final run,
```math
y+1=(3/2)^r(v+1).
```
Since both states are ordinary integers, $2^r\mid v+1$ and hence
$3^r\mid y+1$. Thus $r\le h$. If $R>h$, then $R-r>0$, so the
last even step necessarily follows an earlier odd input. The actual word
has the form $P01^r$, with $R-r$ odd inputs in $P$.

The inherited scalar offset bound is $b_P\le c^{R-r}-1$, where $c=3/2$.
Applying the last actual even step and final odd run yields
```math
b=\frac{c^r b_P}{2}+c^r-1
\le\frac{c^R+c^r}{2}-1
\le\frac{c^R+c^h}{2}-1.
```
This proves J4.22 without permuting the word or selecting a different
endpoint. Combining it with Entry 2's same-prefix correction bound proves
J4.23. The condition $R>h$ is essential to this proof; when it fails,
the asserted forced last even step is unavailable.

### Equality family and its exact scope

For $q=R-h\ge1$ and positive odd $m$ with
$3^qm\equiv-1\pmod{2^{h+1}}$, the proposed entrance
$2^e(2^qm-1)$ has word $0^e1^q01^h$.
After the first $q$ odd steps its state is $3^qm-1$, which is even.
The congruence makes the shifted state after that even step divisible
by $2^h$, so the remaining $h$ odd steps are actual. Their endpoint is
```math
y+1=\frac{3^h(3^qm+1)}{2^{h+1}}.
```
The parenthesized factor is a three-unit, proving $v_3(y+1)=h$ exactly.
The prefix offset attains $c^q-1$, and the resulting full offset attains
$(c^R+c^h)/2-1$. Leading even steps operate on offset zero. Increasing
$m$ within its fixed congruence class preserves the word and makes all
states exceed two. This is a genuine native sharpness family.

The fixed native control is exactly
```math
11\to17\to26\to13\to20,
\qquad W=1101,\quad b=23/16.
```
The fixed rational control is exactly
```math
94/9\to47/9\to25/3\to13\to20,
\qquad W=0111,\quad b=19/8.
```
Every rational denominator is odd, and the parity of the reduced numerator
selects the displayed branch. Both controls have $(N,R,y)=(4,3,20)$
and $h=1$, but $19/8>23/16$. Its denominator permits cancellation of
the ternary factor that ordinary integrality preserves. This establishes
the claimed domain boundary without asserting a full-row rational control.

### Why one post-odd even step is insufficient under J4.25

No such even step would give a terminal run of all $R$ odd inputs,
contradicting $R>h$. Exactly one would force
$0^e1^{R-r}01^r$, with first odd source $2^{R-r}m-1$ and positive odd
$m$. Direct iteration gives
```math
y+1=\frac{3^r(3^{R-r}m+1)}{2^{r+1}}.
```
Its exact ternary valuation is $r$, so $r=h$. Since $m\ge1$,
the endpoint is at least $(3^R+3^h)/2^{h+1}$. J4.25 rules this out.
The proof does not distinguish consecutive even steps from separated ones.

For a qualifying SR04 path, the inherited cutoff and exact quality test
give $y+1<2^{101}$. The exact comparison $3^{64}>2^{101}$ forces
$h\le63$, so $R=134>h$. Moreover
```math
\frac{3^{134}+3^h}{2^{h+1}}
>\frac{3^{134}}{2^{64}}>2^{137}>y+1.
```
The middle inequality follows already from $3^{134}>2^{201}$.
Thus the $R=134$ suffix has at least two even inputs after its first odd.
The full row permits 179 even inputs; this necessary structural fact is
compatible with the known qualifying paths.

## 3. Fixed verification and finite force

The independent check replayed only the already supplied W1 and the two
displayed four-step controls, using exact rational arithmetic. It ran no
new source family, census, or optimization. Twenty-three fixed consistency
checks passed, including the pinned-source comparison, native and rational
states, offsets, endpoint valuations, scale inequalities, and preservation
of the existing threshold comparison under the bounded-$h$ refinement.

For W1, splitting immediately after its 172nd odd input gives:

| Quantity | Verified value |
|---|---:|
| Prefix shortcut length | 262 |
| Actual suffix length | 223 |
| Remaining odd inputs | 134 |
| $v_3(y+1)$ | 1 |
| Even inputs after the suffix's first odd input | 89 |
| Actual affine offset, descriptive | $3.479442359799882284$ |
| J4.22 upper bound, descriptive | $1.973325453519699677\cdot10^{23}$ |

The refinement is strict on this joined qualifying object but remains
very loose there. Its purpose is the endpoint-sensitive native mechanism,
not a close numerical explanation of W1's observed correction.

Here is a standalone exact reproduction of the principal fixed checks;
it uses no producer code or saved state arrays:
```python
from fractions import Fraction

def replay(x, n):
    x = Fraction(x)
    states, word, offset = [x], "", Fraction(0)
    for _ in range(n):
        if x.denominator % 2 == 0:
            raise ValueError("Outside the odd-denominator localization")
        odd = x.numerator % 2
        word += str(odd)
        x = (3*x + 1)/2 if odd else x/2
        offset = (3*offset + 1)/2 if odd else offset/2
        states.append(x)
    return states, word, offset

c = Fraction(3, 2)
s, w, b = replay(11, 4)
r, v, d = replay(Fraction(94, 9), 4)
path, word, _ = replay(3846146139368441511935, 485)
t = next(j for j in range(1, 486) if word[:j].count("1") == 172)
tail, tail_word, tail_b = replay(path[t], 485-t)
checks = [
    s == [11, 17, 26, 13, 20] and w == "1101",
    b == Fraction(23, 16) == (c**3+c)/2-1,
    r == [Fraction(94,9), Fraction(47,9), Fraction(25,3), 13, 20],
    v == "0111" and d == Fraction(19,8) > (c**3+c)/2-1,
    t == 262 and tail_word.count("1") == 134,
    tail[-1] == 3842216467152293957969,
    tail_b < (c**134+c)/2-1,
    tail_word[tail_word.index("1")+1:].count("0") == 89,
    tail[-1]+1 < Fraction(3**134+3, 4),
    3**64 > 2**101 and 3**134 > 2**201,
]
if not all(checks):
    raise ValueError("A fixed comparison failed")
print("PASS")
```

## 4. Threshold and uptake boundary

The existing $1005^{10}$ cutoff is unchanged. For a *putative qualifying*
path the already proved scale bound gives $h\le63$, and using that
worst permitted $h$ in J4.23 strictly improves the previous $R=134$
right side. At $X=1005^{10}$ its margin below $1004/1005$ is approximately
$1.12360827544\cdot10^{-6}$, compared with approximately
$9.35876364787\cdot10^{-7}$ before the refinement. These are descriptive
values of independently checked exact rationals.

An endpoint-independent uniform bound for arbitrary larger sources cannot
silently assume $h\le63$: that bound is licensed here by the qualifying
scale argument. No new numerical threshold was searched for or extracted,
and no claim of optimality is accepted.

**Suggested lead uptake.** Accept JASPER4 Entry 3 as a native refinement of
the same split-count envelope: terminal integrality forces the last odd-run
length to be at most $v_3(y+1)$, giving
$b\le((3/2)^R+(3/2)^{v_3(y+1)})/2-1$ when $R>v_3(y+1)$.
The bound is attained by an explicit integer family and fails for the
matched odd-denominator rational control. On any qualifying 485/306 path,
its $R=134$ suffix must have at least two even inputs after the first odd.
This exposes an actual endpoint dependency; it gives no separate charge,
row exclusion, or new claimed entrance cutoff.

Entry 4's literature remains comparison-only. Its paper 163 bytes agree
with the full text previously inspected by this reviewer, but no additional
import review is needed for Entry 3. Paper 168's external theorem has not
been independently re-audited in this delta review; its proposed transfer
limitations remain attributed to JASPER4's inspected-source comparison.
