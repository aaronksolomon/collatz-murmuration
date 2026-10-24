# Independent delta review: incoming minimum and suffix bands

Reviewer: /root/independent_review, noncoauthor of this delta.
Reviewed: 2026-10-23 (America/Los_Angeles).
Disposition: **ACCEPT the analytic boundary conditions, exact small-weight
appendix, finite comparison, and scoped three-odd native-tail example.**
No remote writes, new trajectory generation, word enumeration, larger row,
external model call or Lean check occurred.

## Reviewed objects and reproduction

Reviewed AGATE1/01 Entry 4 as locally supplied, boundary_compare.py, every
boundary-witnesses.jsonl record, boundary-summary.json, and the parent-supplied
analytic appendix and fixed native-tail example.

The independent verifier recomputes all 192 by 66 saved prefix positions,
using direct sums over extreme one-position lists for the suffix bounds and
direct rational products over the observed odd sources for the completion
cap. It imports no producer code. Every complete first-failure record,
stored witness interval, upper-product value, selected record and aggregate
comparison agrees.

| Artifact | SHA-256 reviewed |
|---|---|
| boundary_compare.py | 5dbae773c44d363273ed5fc17772dcbb9fd8719084451dbd17aaa9c609213878 |
| boundary-witnesses.jsonl | 868db61730110461788ca06274f402caf053d95d8a0e444167805b15294d46c6 |
| boundary-summary.json | 76b292942a3fe71f00b824dc0c5463b04e2e7c33d9188fe076747e188b2de37a |
| prefixes.jsonl | 17b4fa02c325e3d6ec1612de1d73d5926dce92fcde4c16409dad398c2c96bd69 |

Independent code: sr01_boundary_verify.py.
Receipt: sr01_boundary_verification.json.
Its first argument is the author's artifact directory; --output selects the
receipt destination. It does not alter the evidence.

## 1. Incoming predecessor arithmetic — ACCEPT

Let m>1 be a global minimum of a positive integer cycle, and let y be the
last odd state before the return. The odd-accelerated incoming edge satisfies
2^e m=3y+1, with y>=m. If e=1, then y=(2m-1)/3<m, a contradiction.
Therefore e>=2.

Since both m and y are three-units, the necessary native conditions are

```math
2^em\equiv1\pmod3,\qquad
2^em\not\equiv1\pmod9.
```

Conversely, these congruences make y an integer three-unit; with odd m
and e>=2, y is odd and y>m. This verifies the local incoming-edge
condition, without asserting that y belongs to an actual full cycle.

The six powers of two modulo nine give exactly the stated table:

| m mod 9 | e mod 6 | Least e>=2 |
|---:|---|---:|
| 1 | 2,4 | 2 |
| 2 | 1,3 | 3 |
| 4 | 0,2 | 2 |
| 5 | 3,5 | 3 |
| 7 | 0,4 | 4 |
| 8 | 1,5 | 5 |

The number of zeros following the last odd input in the shortcut word is
e-1, so the terminal-zero interpretation has the correct off-by-one.

## 2. Mandatory-zero hull and exact-e bands — ACCEPT

With remaining length L and positive odd count v, requiring at least h
terminal zeros leaves all one-positions at most L-h-1. The minimum numerator
uses positions 0,...,v-1; the maximum uses L-h-v,...,L-h-1. Thus

```math
3^v-2^v\le\rho(V)
\le2^{L-v-h}(3^v-2^v),\qquad L\ge v+h.
```

For exact last-odd exponent e, set q=L-e and write
V=U1 0^(e-1), where |U|=q and |U|_1=v-1. Direct composition gives
rho(V)=3 rho(U)+2^q. The generic extreme numerators for U yield

```math
3^v-3\cdot2^{v-1}+2^q
\le\rho(V)
\le2^{q-v+1}(3^v-2^v),
\qquad 2\le e\le L-v+1.
```

Each endpoint is attained within its exact-e formal family. The interval
interior is not asserted attainable, and the union over allowed e remains
a necessary relaxation.

For v=0, the remaining suffix is exactly all-even and its numerator is zero.
There is no condition L>=e_min-1: the prefix may already contain part of the
mandatory trailing zero segment. The mandatory-zero tests correctly check
any such observed positions. The union implementation's v=0 branch checks
only residual=0, dropping incoming-exponent information already in the
prefix; this is a sound relaxation, not a complete test of the full incoming
boundary. Do not call that branch a complete incoming classification.

## 3. Guards and strongest-prior comparison — ACCEPT

ONYX1.1's completion cap is used only while:

- every observed state is at least m;
- the traversed source states are distinct;
- the remaining count is feasible.

Under these guards the number of occupied odd sources equals s_j, so the
producer's use of len(used) in the affine product denominator and remaining
factor count is correct. The least unused odd three-units form a valid upper
completion envelope. A null recorded cap after a failed guard is not a
surviving legal completion.

The separate current-state parity check correctly requires the remaining
counts to fit after the next forced branch. For a zero-length suffix it
requires exactly the completed odd count.

The implemented repeated_source guard checks x_0,...,x_(j-1); it does not
immediately reject a repetition by x_j. This is a weaker observation convention
than checking all visited states at a proper prefix, but is sound and is named
accurately in the data. It creates no false claimed improvement here.

I additionally checked the original three-test baseline
minimum + guarded occupied product + generic suffix hull, without the
extra current-parity and repeated-source rejection channels. Its first-failure
time is identical to baseline_onyx on every one of the 192 records.
Therefore the reported zero improvement is not an artifact of those additions.

### Source cutoff

I fetched the exact ONYX1/01 baseline blob
756750a4a08c871ccdf32ad7848913827b53d609. Its used Sections 1.4--1.6
are unchanged in the subsequently fetched blob
5c18556f387894280e2954ca37c2f370c124f6fd. The pinned product and suffix
baseline is therefore valid; later append-only developments do not silently
replace it.

I also read TOPAZ1/01 at blob
f24abdb42fca7d802a8db19aff9706c5b8713e52. T1's unimodular lower-neighbor
proof gives 2^j<3^(s_j) at proper prefixes. T2 plus its fixed mechanical
sum gives the covering range 87<=m<=867 and the 130 native residue-class
starts. This target-covering subset is distinct from the original 192-start
calibration panel. In particular 1055 is not in the improved carrier.

## 4. Finite comparison — ACCEPT as a scoped nonfiring result

| Panel | Improvement over generic hull | Improvement over ONYX guarded baseline | Improvement over TOPAZ-enriched baseline |
|---|---|---|---|
| Original 192 starts | 703 and 1055, for each of the three incoming tests | None | None |
| Current 130-start carrier | 703, for each test | None | None |

For 703, the incoming tests reject at boundary 48, compared with generic
hull failure at 53 and occupied-product failure at 27.
For 1055, the corresponding boundaries are 45, 52 and 7.
Both new-generic separators have already failed the stronger product
baseline. The mod-nine and exact-e union refinements give no further earlier
rejections than the mod-three mandatory-zero test on this saved panel.

This establishes finite nonfiring relative to the declared strongest baseline.
It does not prove universal redundancy or rule out an incoming-boundary
separator on another legal prefix family.

## 5. Proposed exact small-weight appendix — ACCEPT

### One remaining odd input

For v=1, U is all zeros and each band collapses to the singleton
rho(V)=2^q=2^(L-e). Membership reconstructs the exact suffix word.

### Two remaining odd inputs

For v=2, the band is

```math
[3+2^q,\;5\cdot2^{q-1}],\qquad q\ge1.
```

All allowed exponents e have one parity, forced by the mod-three condition;
therefore all allowed q=L-e have one parity. For successive possible q
differing by at least two, the next lower endpoint is at least
3+2^(q+2)>5*2^(q-1). Hence the allowed bands are disjoint.

The earlier one-position is some 0<=a<q, and the exact numerator is
3*2^a+2^q. Thus after the unique band is identified, exact attainment is
equivalent to (R-2^q)/3 being a power 2^a with 0<=a<q.
This reconstructs the two-one suffix, rather than imposing a further
independent arithmetic obstruction on the same exact data.

### Native suffix sufficiency

Suppose x,m are positive integers, V is an actual binary word of length L
and weight v, and 2^L m=3^v x+rho(V). Reduce modulo two.
Since rho(V) mod two equals the first bit b, one gets x=b mod two.
Thus x_1=(3^b x+b)/2 is a positive integer with the native branch.
Writing rho(V)=3^(v-b)b+2 rho(tail) and dividing the affine identity
by two gives the same equation for the tail. Induction proves that the
entire suffix is the native positive integer trajectory from x to m.

For v=0 this reduces directly to x=2^L m.
This suffix statement by itself asserts no preceding prefix, least period,
or cycle-minimum property. Joined to an already actual prefix, exact
spectrum membership supplies the missing actual return; in the v=1/v=2
construction it also recovers the suffix explicitly.

## 6. Three-odd native-tail example — ACCEPT at the stated scope

Take L=10, v=3 and target m=91, with e=4 or e=2 both allowed by the
incoming congruences. Their q values are 6 and 8 and their bands are
respectively [79,304] and [271,1216], which overlap.

The supplied native integer tail is

```math
3440,1720,860,430,215,323,485,728,364,182,91.
```

Its word is 0000111000, with one-positions 4,5,6. The exact numerator is
9*16+3*32+64=304, also equal to 1024*91-27*3440.
Every displayed state is at least 91 and is a three-unit.
The last odd state is 485, and 3*485+1=16*91, so its actual incoming
exponent is four.

The e=2 hull also contains 304, but its putative preceding two-one numerator
would be (304-256)/3=16. Any such numerator is
3*2^a+2^b=2^a(3+2^(b-a)), with a<b. The parenthesized odd factor is at
least five, so the numerator cannot be the pure power of two 16.
The competing hull therefore has no exact witness at 304.

This proves loss of terminal-exponent identifiability for the interval
relaxation already at three remaining odds, on a native positive integer
tail. It does not contradict deterministic suffix reconstruction from exact
arithmetic. It also does not attach this tail to the actual first 55 steps
from 91: the required prefix equality T^55(91)=3440 with 38 odd inputs is
explicitly unclaimed and was not tested.

## Final scope

All reviewed mathematical implications are sound with the stated domains.
The finite lack of improvement is independently reproduced and the native
tail makes the interval-versus-exact-spectrum distinction concrete.
No global exclusion, proof-complexity bound, external novelty, formal
verification or new expanded search follows from this delta.
