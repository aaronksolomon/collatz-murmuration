# Independent review of the C77 connector control

Date: 2026-10-12 (America/Los_Angeles). Internal analytic review for MAPLE04. No numerical research, Lean execution, or shared-repository edits were used.

## Reviewed object and verdict

Primary draft: `/workspace/scratch/a451f31a3501/connector_alternative.md`, the **C77 / four-edge / total-exponent-seven** revision with corrected root-prefix clocks and added S129/OAC provenance. Observed SHA-256 at this review checkpoint: `e7fbea76e743aecb7d53affb1bf98fa1e2f862353f15ea6c890fb9bed9eae776`. Later C149/C181 revisions are different mathematical objects and are not covered by this acceptance.

**Accept the central scoped claim:** the specified nonempty family has integer flanking words, correct fixed-row indexed local heights and floors, one scalar root with an actual legal initial prefix, ordered clocks at the retained packet states, and a demanded four-edge numerator 77 strictly inside the sharp first-exponent-one/last-exponent-at-least-two formal hull `[65,125]`. No positive four-edge word attains 77.

**Restrict the claim in three places.**

1. A forward `(1,2)` word ending at reset parity certifies its terminal reset and its internal maximal positive run. To call its initial source an already entered reset, the incoming positive edge must also be supplied. MR54 supplies this at the left source when included; the right source needs an explicit incoming edge, or the language must be narrowed. An explicit repair is verified below.
2. The realized formal object is a nonempty endpoint-height word class and hull membership. There is **no single legal middle height word whose actual price is 77**. Do not list such a middle height/clock bridge as realized.
3. The actual first reset prefix already consumes the entire proposed surplus, leaving none for the required last positive exponent. Thus the construction fails an **actual-prefix plus terminal-marker surplus** test before the stronger residual-numerator test. It does not strengthen OAK J2's whole observation class.

The original error `0<P_i<i/3` at every root-prefix index has been corrected in the reviewed revision: `P_0=0`, `P_1=1/3`, and strictness starts at `i=2`. No remaining error was found in the central phase-placement, progression, nonemptiness, floor, numerical-root, S129 class, or MR54-application calculations, at the scoped meanings below.

## 1. Mechanical placement and the sharp hull

Put `beta=z/u`. The fixed row has `7/12<beta<13/22<3/5`. A length-12 mechanical factor has at least `floor(12 beta)>=7` ones. A binary word of length 12 without adjacent ones has at most six ones. Thus the first `11` at or after `2^36` begins at an index `a` with

```math
2^{36}\le a\le2^{36}+10.
```

Every index used is strictly between zero and `u`, including a complete incoming54 before `s=a-2`.

For `theta=[az]_u/u`, the `11` condition is `2-2 beta<=theta<1`. Rotating backward and forward gives the exact factor

```math
(\alpha_{a-2},\ldots,\alpha_{a+5})=(1,0,1,1,0,1,0,1).
```

For example the phases at `a-2`, `a+2`, `a+3`, `a+4`, `a+5` lie respectively in intervals forcing letters `1,0,1,0,1`; the bounds `1/2<beta<3/5` exclude the possible competing wraps. This argument does not assume generic or randomly chosen mechanical phases.

With all four packet-boundary heights equal to one, the two outer `(1,2)` words have profiles `(1,2,1)` and `(1,1,1)`. For the four-edge middle, the mechanical factor is `1101`, the total exponent is seven, and the surplus is three.

Every word with the endpoint markers is `(1,j,k,l)`, with `j,k>=1`, `l>=2`, and `j+k+l=6`. Its height profile is

```math
(1,2,4-j,5-j-k,1).
```

All six possible triples have nonnegative heights and give exactly

```math
\{65,73,85,89,101,125\}
```

as their affine numerators. Therefore `[65,125]` is the exact formal numerator hull on the stated mechanical/floor/marker class; no hidden illegal extremizer enlarged it. Dividing by `81 A_a` gives the exact price hull.

The integer 77 is not attained. More strongly, write the first-letter recurrence as `C_4=27+2^{e_0} C_3`. Then `77-27=50` forces `e_0=1`, `C_3=25`. Next `25-9=16` forces the next exponent to be four and the remaining two-letter numerator to be one. Every positive two-letter word has numerator `3+2^e>=5`. This rules out **every** positive four-letter word with numerator 77, not only the six marker words.

## 2. Integer family and exact clocks

For the draft's parameter `q>=0`, the six constants and slopes check directly:

```math
\begin{aligned}
X&=49211+98304q,& M&=73817+147456q,& Z&=55363+110592q,\\
V&=35035+69984q,& N&=52553+104976q,& T&=39415+78732q.
\end{aligned}
```

They are positive odd and prime to three. The identities

```math
3X+1=2M,\quad3M+1=4Z,\quad
3V+1=2N,\quad3N+1=4T
```

hold, with odd quotients establishing exact valuations. The four boundary states are `3 mod 4`, and

```math
128V-81Z=77.
```

The indexed heights give

```math
A_a=\frac98A_s,\quad A_b=\frac{81}{128}A_a,\quad
A_{b+2}=\frac98A_b.
```

Consequently the exact retained-state clock differences are

```math
P_a-P_s=\frac5{9A_s},\quad
P_b-P_a=\frac{77}{81A_a},\quad
P_{b+2}-P_b=\frac5{9A_b}.
```

All are positive. Since every boundary has height one at a nonroot phase, `A>2`, so their total is certainly below three. The intermediate states inside each actual two-edge word have positive increments and therefore also lie between the respective boundary clocks.

### Entered-right-reset repair

The existing draft does not explicitly supply an incoming positive edge at `V`. The author's proposed addition

```math
Q=\frac{16V-1}{3}=186853+373248q
```

is positive odd, prime to three, and gives `3Q+1=16V`, an exact exponent-four edge. Place it at `b-1`; because the last mechanical letter is one, its height is three. Its clock obeys

```math
P_b-P_{b-1}=\frac1{16A_b}=\frac8{81A_a},\qquad
P_{b-1}-P_a=\frac{69}{81A_a}>0.
```

Thus it preserves the ordered clocks, correct local phase and floor, and explicitly certifies an entering positive edge at the right reset. It remains disjoint in index from the left packet.

**Scope cost:** the `[65,125]` hull then deliberately retains only the terminal predicate `e>=2`, not the supplied exact terminal exponent four. If the sharp hull retained that exact last exponent, the only allowed four-edge word would be `(1,1,1,4)`, with numerator 65. This distinction must be stated if the extra incoming edge is included. The construction is not a control surviving every observation derivable from its local data.

## 3. Nonempty scalar-root placement and high floor

The root `x=2^74-5` is odd, prime to three, and lies above `2^71+3` and below `2^75`. OAC-R22.1 gives the purely numerical fixed-row bound

```math
\delta(2^{71}+3)>B_*=21218888209/10.
```

Hence `delta*x>B_*` without any genuine-cycle assumption. This is also the scalar domain explicitly used by adopted FR03-R9. The upper `delta*x<2^34` follows from `delta<2^-40` and `x<2^74`.

The selected interval

```math
\delta x/4<X/A_s-x<\delta x/3
```

has width `A_s delta*x/12>B_*/6>98304` in the `X` coordinate because `A_s>2`. Any open interval longer than the progression spacing contains a progression point; its lower endpoint is far above the progression's initial value, so the parameter is nonnegative. Taking the least admissible parameter is a deterministic nonempty selection rule. This establishes a finite nonempty embedded subfamily on the fixed scalar root, not an infinite number of representatives in that fixed interval.

All supplied packet clocks remain positive and below `delta*x`: the extra clock cost is less than three, whereas the starting clock is below `delta*x/3` and `delta*x>2*10^9`. Every stated actual local state has nonnegative indexed height, so `A_j>1` at its nonroot phase. Therefore `X_j=A_j(x+P_j)>x>2^71`, and the exact local fine-phase tube follows. The late indices are at least `2^36-2`, while their clocks are below `2^34/3+3`, comfortably below the index divided by three. The optional incoming54 has even smaller clocks and indices at least `2^36-56`, so it also passes this coarse age bound.

## 4. The real initial prefix, S129 class, and mechanical ceiling

For `0<=j<=24`,

```math
X^{head}_{2j}=3^{2j}2^{74-3j}-5
```

does generate the first 48 odd exponents `(1,2)^24`. At the last applied pair, `j=23`, the remaining power is `74-3j=5`, still sufficient for both valuations to be exact. The formula at `j=24` is only an endpoint formula; no extra 49th or 50th exponent is claimed.

The heights

```math
L_{2j}=\lfloor2j\beta\rfloor-j,\qquad
L_{2j+1}=\lfloor(2j+1)\beta\rfloor-j
```

are nonnegative because `beta>1/2`. Root-prefix clocks satisfy `P_0=0`, `P_1=1/3`, and `0<P_i<i/3<=16` for `2<=i<=48`. The first cumulative exponent at least 34 occurs after eleven pairs and one further exponent-one edge, at odd-step index 23. Thus the exact threshold-34 head has `k=23`.

For the first-support statement, `L_0=...=L_6=0` and `L_7=1`. Therefore `r=7` and `m_7-1=10`. The mismatch identity is exact:

```math
7153x+1568693=7153\,2^{74}+1497\,2^{10},
```

so its dyadic valuation is ten. TRA-S113 gives the matching first-difference interpretation. TRA-S129 excludes the complete 45-bit mechanical-head downset and leaves sixteen first-support classes; this example lies in the unexcluded `r=7` class. **Acceptance is of that class label, not of all possible surviving-root predicates or an attained path from the head to the late packets.**

The mechanical root ceiling calculation is also sound. On the zero-height mechanical bridge, `A_t<2` for `0<=t<u`. Hence `W(0)>u/(2 Lambda)` and

```math
m_{mech}=\frac{\Lambda W(0)}{3\delta}>\frac{u}{6\delta}>2^{74}>x,
```

using `u>6*2^34` and `delta<2^-40`. This is a sufficient ceiling check, not a complete licensed-root certificate.

## 5. Optional incoming54 and source-status boundary

SPRUCE MR54-r2's actual local hypotheses hold at the left source: `s>900`, height one, source `3 mod4` and prime to three, `30<P_s<delta*x`, and an already attained complete outgoing `(1,2)` word with the correct local phases and floor.

Its `p=26` generator therefore supplies `2^28` alternative incoming54 words. Each chosen word consists of true positive odd integer edges and 26 complete earlier reset blocks; the two additional ordinary incoming edges certify the entry into the oldest claimed reset. The loss is less than `1/A_s<1`. All indices are before `s`, the heights stay nonnegative and below their mechanical bounds, and every state remains above the scalar root. A supplied initial root prefix has clocks below 16 while the incoming histories have clocks above 29, so they are scalar-ordered without being integer-connected.

Exactly **one** such history may be selected as the construction's witness. The alternative count is not simultaneous path multiplicity, original ARR membership, or a head-attachment theorem. A full incoming54 at the later source is not supplied and cannot be attached independently across the known impossible gap.

## 6. First failure and strongest-prior disposition

Write `Z=67+512t`, `t=108+216q`. The actual first reset prefix is `(1,4)`, ending at

```math
Z'=19+144t.
```

It consumes all three units of the proposed gap surplus. Since two edges remain and the final edge is required to have exponent at least two, the **actual-prefix plus terminal-marker surplus test already fails**. Independently,

```math
4V-9Z'=1
```

cannot be the numerator of a positive two-letter word, whose minimum is five. OAK J2 with no retained later suffix therefore rejects the candidate as well.

| Prior | Review disposition |
|---|---|
| Adopted FR03-R6 attained numerator | Already rejects the candidate exactly. The construction establishes a strict weakness of the formal hull relaxation, not a new obstruction. |
| ASPEN sharp endpoint/marker hull | The C77 example passes `[65,125]` and adds actual fixed-row/scalar/high-floor placement to a hull hole. This is its useful concrete delta. |
| OAK J2 C229 control | The old C229 example fails the stronger first/last-marker hull, whose maximum at its `E=8` budget is 205. C77 passes its own stronger marker hull, but fails the separate actual-prefix/terminal budget that OAK's example passed. The observation classes are not ordered by a blanket strengthening claim. |
| PINE MC1 | MC1 has large local reference mass but reversed global clocks; its full dense phase class also fails formal height gluing. C77 has ordered retained clocks and a feasible endpoint-height class but no mass theorem. These are incomparable controls. |
| SPRUCE MR54 / JP1+26 and FIR MR-HS26 | The genealogy is reused, not newly proved. Their simultaneous mass or formal-head-surplus advantages are not replaced by this one missing-gap example. No full FR04 method-limit escape is obtained. |

## 7. Discarded trial variants and independence

The proposed C69 variant at total exponent seven is impossible as a right-reset control: `128V-81Z=69` forces `3|V`, so no positive odd integer predecessor can enter `V`.

For a later proposed C149 variant at total exponent nine, retaining actual prefix endpoint `W` and an actual exponent-two predecessor `Q` gives `16Q-3W=-1`. It reverses their indexed clocks and therefore cannot claim ordered clocks on both supplied pieces.

I suggested a concrete C181/exponent-five-suffix repair to that later construction. This makes me a material contributor to **that different revision**. I can provide technical checks, but this report is **not** its independent semantic acceptance; C181 requires an uninvolved reviewer.

## Primary source pins

Additional exact sources were retrieved at repository commit `c0c5b6fda5b76676836cdbc50b3c3875e5bfe8e7`:

- Adopted FR03 results: `d8d37cefd34418db592c8c6b9101618cac0e3e46`.
- TRA head-closure results, S113/S129: `918fb722c083ff3e4a97d4611a336587408fc020`.
- OAC results, R22.1: `2505a435d34b795ee9d2544b58984310c9e73e14`.
- SPRUCE04/01 MR54 and exact review receipt: `5b9b90953a46526c14692059d0c4f7db6782b690`.
- OAK04/04 J2: `f1a1df9779a8d11a06f172f70a20bb43aa90184d`.
- PINE04/05 MC1: `90838b5b7f512ecce2bc1755a4ddcbfd6bd01ab2`.
- FIR04/07 MR-HS26: `ab5561e36c54ee2cc656f3df6eb35d9b35840474`.

The ASPEN HULL1/d=1-correction source equations were inspected in the local primary snapshots; their separate source review remains the lead's responsibility. No scalar saving or local construction here is an occupied canonical-weight upper.

