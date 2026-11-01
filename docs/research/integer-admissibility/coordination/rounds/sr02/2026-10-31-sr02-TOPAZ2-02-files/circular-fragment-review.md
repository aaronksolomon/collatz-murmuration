# Independent analytic review of TOPAZ2/02 Entry 7

## Verdict and review boundary

**ACCEPT the exact Entry 7 text identified below.** Its proof excludes every
circular representation of a target cycle by at most 30 periodic A/B
fragments. Consequently every displayed linear representation needs at
least 31 fragments, and the defined class of seven successive interval
exchanges of the original control has no positive integer fixed point at
any displayed root.

Reviewer: internal task `repair_certificate`. I did not coauthor this
circular extension. I reviewed its minimum-cut arguments, the adjusted
forward/backward envelopes, all displayed arithmetic and monotonicities,
and the circle/line and exchange-class implications. This review is
separate from my earlier coauthorship of the finite paired-repair control.

No trajectory, root, word, height, or exchange enumeration was run. The
only executed script during this review read and hashed the source text;
it performed no mathematical research calculation. No remote write or
SR02 identity claim was made.

## Exact reviewed text

Source: `2026-10-31-sr02-TOPAZ2-02-work.md` in this SR02 round.

- Entry 7, heading inclusive and next numbered Entry heading exclusive
  (EOF at this review), raw UTF-8 bytes: 6732 bytes.
- Entry 7 SHA-256:
  `8a127a94091314fa929a112036418f9abc0fda686658ca2806673d3641093226`.
- Dependency Entry 6, extracted with the same boundary convention: 9058
  bytes; SHA-256
  `4ea89d1718c5b0649613664f4a1f66bbdaf19a53455cd12ef6ebfb384836fa0d`.
- Full local source file at inspection: SHA-256
  `ab4f55ebcb7488d4dbfd10bcbb06be0beca78da7bb628a7c132ee0ba4fb78ca0`.

The section hashes identify local reviewed text, not an immutable Git blob
or canonical adoption. The reviewed source retains Entry 6's target
context and the SRNP source pin
`94c51247dee8be2cc1463d585cac57c8612497fb` for the actual minimum bound.

## 1. Minimum adjacency and the one split

The cut cases are exhaustive. If the actual minimum is an existing
fragment boundary, Entry 6 applies. Otherwise exactly one circular
fragment is split into two nonempty pieces, both retaining its original
A or B label and phase.

For a split A fragment, the final source bit must be 0: an odd step
strictly increases every positive input and therefore cannot arrive at a
global minimum from a source at least as large. An A fragment ending in 0
and having at least three bits ends in 110. Its map is
`T_110(x)=(9x+5)/8>x`, contradicting a final value m from x>=m. The final
A piece therefore has length at most 2.

For a split B fragment, the initial bit at the minimum must be 1, since
an even minimum would immediately halve below itself. A B piece beginning
in 1 and having at least two bits begins in 10. Its map
`T_10(m)=(3m+1)/4<m` for m>1 gives the contradiction. The initial B piece
therefore has length at most 1. The stated m>=605 more than suffices.

These arguments use the actual native cycle and its numerical minimum;
they are not arguments about a rational shadow or a selected tail.

## 2. Splitting A: both cases check

The original circular counts remain a,b. The rooted counts are a+1,b,
and the density bound is safely `d_A=3a+2b+3`. Removing the final short A
piece changes no preceding forward entrance. Hence the remaining A
length has the accepted envelope U_A(a,b).

For a<=18, the maximum under a+b<=30 is still U_A(18,12)<5382. Including
the final piece gives L_A<5384, whereas the density demand gives
L_A>=5476-81=5395.

In reverse traversal, the final short A piece is encountered first and
costs at most two inverse leftover bits. The other a A pieces cost at
most 3a such bits, while their complete periods contract the shifted
state as before. Thus the replacement of 3a by 3a+2, denoted by the
parameter a+2/3 in U_B, is justified. It is not a fractional fragment
count.

For a>=19, b<=11. U_B increases with its first parameter for b>=1. After
replacing a by 30-b, the extra 2/3 adds
`(240/25)((24/19)^b-1)` to the old envelope. Its successive difference is
`(240/25)(5/19)(24/19)^b`, which is positive. Therefore the maximum remains
at a=19,b=11.

The displayed exact comparison

`10*24^11 = 15216811431690240 < 15260223915666689 = 131*19^11`

and the subsequent simplification check:

`(10031/25)(121/10)-264/5 = 1200551/250 < 4887`.

The competing density demand is L_B>=4980-93=4887. This closes the second
split-A case.

## 3. Vulnerable step checked: the meaning of lambda

I initially challenged whether `lambda<65/41` was being applied to an
effective growth exponent `log_2(3+1/m)`. That application would be invalid
uniformly at m>=605. The exact Entry 6 and Entry 7 text resolves the issue:
lambda is **log_2 3**, and the additive term is already handled by the
shift `Y=x+38/11`.

A complete rotated A period multiplies Y by at most 27/16, a complete
rotated B period does not increase Y on the target states, and a leftover
forward bit multiplies Y by at most 3/2. Thus the recurrence used in 7.3 is
indeed

`p_next < (3 lambda/4)p + 3(lambda-1)i + 27 + (lambda-1)b'`.

Substitution of lambda<65/41 is valid because p,i,b' are nonnegative. It
gives R=195/164, linear-i coefficient 72/41, and constant
`27+24b'/41`.

For an equality recurrence `F_(i+1)=R F_i+delta*i+c`, its solution from
zero has the form `C(R^a-1)-D*a`, with

`D=delta/(R-1)=288/31`,

`C=(c+D)/(R-1)=(184500+2976b')/961`.

This independently recovers the stated sharp envelope. The comparison
3^41<2^65 is the correct exact certificate for the bound on log_2 3.

## 4. Splitting B: both cases check

The rooted counts are a,b+1 and `d_B=3a+2b+2`. The initial B piece is the
last one encountered in the reverse traversal. Deleting it changes no
earlier reverse entrance, so `L_B-h<U_B(a,b)` with h<=1 is valid.

For a>=19, b<=11, Entry 6's bound gives
`L_B<1+48427/10=48437/10<4888`, whereas density gives L_B>=4980-92=4888.

For a<=18, forward traversal permits at most b+1 B leftovers, so b' can
be overcharged to 31-a. Direct subtraction of the sharp envelopes gives
the displayed difference

`[(7999116-92256a)R^a-976128]/157604`.

For 0<=a<=17, the positive coefficient is at least 6430764. With R^a>=1,
the numerator is therefore at least 5454636>0. The maximum is at
a=18,b'=13.

All bounds used at that endpoint are valid:

- R<119/100, and `(119/100)^4<201/100`.
- `(201/100)^4<(41/10)^2<17`.
- `R^2<10/7`, hence `R^18<170/7<49/2`.
- `223188/961<233` and `5184/31>167`.

They give

`U_Asharp(18,13)<233*(47/2)-167=10617/2<5396`.

The corresponding density demand is L_A>=5476-80=5396. Thus the second
split-B case also closes. Pure-A or pure-B representations are already
excluded by the positive density demands, as the text explicitly notes;
the strict envelopes are only needed at positive fragment counts.

## 5. Circular, linear, and exchange scope

A circular representation with at most 30 fragments would place the
actual minimum at a boundary or in one of the two split cases just
excluded. Thus every such circular representation is impossible.

A displayed linear representation induces a circular representation
with no more pieces. No requirement to merge the first and last pieces
is needed. It follows that every displayed linear representation also
requires at least 31 pieces.

For the defined exchange
`P X Q Z R -> P Z Q X R`, the four window endpoints introduce at most four
additional cuts in an existing fragment representation. The interiors
retain their order and periodic phase. Starting with the two displayed
fragments of the original control, seven exchanges therefore yield at
most 30 displayed fragments. Unequal exchanged lengths or weights do not
alter that count, and overlap of supports between different successive
operations does not alter the induction.

If the positive rational fixed point at any phase were an ordinary
integer, exact integer closure would force every branch to be native:
the first wrong branch would create an odd numerator over 2, whose
uncancellable power-of-two denominator would persist to the endpoint.
The coprime full-row counts force the stated least period. The actual
minimum then has the licensed SRNP bound, and its circular representation
contradicts the theorem. No cap on the displayed root or every trajectory
state is used.

This is an exclusion of the defined seven-exchange class and all
at-most-30-fragment circular representations. It is not an exclusion of
all substitutions, all many-fragment repairs, or all target cycles. It
does not establish that eight exchanges suffice or that a 31-fragment
cycle exists. The scalar 31-fragment allocation in Entry 6 remains only a
method-limit control for those aggregate inequalities.

## Status

The exact reviewed extension is mathematically accepted as scoped above.
The author preserved the distinction between the actual minimum and the
displayed root, the same labeling in both length demands, and the one
ordinary cycle in both forward and backward bounds. No independent
phase charge, edit-bit loss, E64 restriction, or selected-tail condition
has been introduced.

Independent internal review, repository publication, source verification
at an immutable commit, and canonical integration remain separate
statuses. Canonical promotion is not claimed by this receipt.
