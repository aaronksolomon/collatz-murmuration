# MAPLE04 helper — marker-hull-compatible physical false join

> Historical C77 scratch, superseded by `connector_five_edge.md` on 2026-10-12.
> Independent review identified an earlier failure than the residual-numerator
> contradiction: the forced prefix (1,4) consumes all three surplus units,
> leaving none for the required terminal reset edge. It therefore does not
> pass the separate two-ended budget that OAK's C229 control passes. A literal
> exponent-four predecessor into the right reset is possible, but retaining
> that exact exponent also shrinks the formal hull to the sole value 65.
> The original draft below is preserved for the revision history; its broad
> marker hull forgets that exact incoming exponent and retains only e>=2.
> “Formal legal middle heights” means membership in the feasible formal
> endpoint-height class and its hull, not a word attaining price 77.

Date: 2026-10-12. Analytic helper for MAPLE04; no reserved identity claimed,
no shared record edited, no numerical research or Lean execution. **Author
candidate; independent review pending.** Source cutoff is
`c0c5b6fda5b76676836cdbc50b3c3875e5bfe8e7`. This is a scoped nonattainment
control, not an original ARR occupied-mass theorem or a genuine cycle.

## Outcome

A nonempty family can simultaneously retain a positive odd numerical root,
an actual legal initial root prefix crossing exponent 34, two disjoint actual
complete reset packets, a real incoming54 history at the earlier packet,
the FR04 indexed phases/heights and high floor, one ordered normalized clock,
and the **sharp first-reset/last-reset formal gap-price hull**, while its
specified four-edge integer gap is impossible. Thus those predicates do not
imply the attained FR03-R6.3 gap. The existing stronger OAK-J2 fixed-prefix
test rejects the family; the construction does not defeat it.

The numerical root below is in a surviving S129 **first-support class**, as
checked against the actual source in Section 4.1; this is not a certificate
of all licensed-root filters. The actual initial prefix is not an attained
head-to-late-packet connector. No original ARR
membership, compulsory mass, simultaneous alternative genealogy, full
incoming54 at the later packet, or cyclic seam is supplied.

## 1. Fixed-row mechanical placement

Write $\beta=z/u$, $\alpha_j=U_{j+1}-U_j$, with the adopted FR04 values and
$7/12<\beta<13/22<3/5$. Let $a$ be the first index at or after $2^{36}$
with $\alpha_a\alpha_{a+1}=11$. Every length-12 factor has at least seven
ones, since $12\beta>7$, so at least one adjacent 11 occurs; consequently
$2^{36}\le a\le2^{36}+10$. All indices used below are strictly inside
$[0,u]$. Set $s=a-2$, $b=a+4$.

If $\theta=[az]_u/u$, the condition 11 says
$2-2\beta\le\theta<1$. Direct rotation gives the eight-edge factor

```math
\alpha_s\cdots\alpha_{b+1}=10\;1101\;01.
\tag{HJ.1}
```

For example, the previous two letters are 10 because the phase at $a-2$
is $\theta+1-2\beta$, the next two after $a+4$ are 01 because the phase
there is $\theta+4\beta-3$, and the inequalities above with
$1/2<\beta<3/5$ determine each floor. The 11 pair is followed by 01.

Prescribe height one at $s,a,b,b+2$. The two outer two-edge words $(1,2)$
then have legal height profiles $(1,2,1)$ and $(1,1,1)$, respectively.
The proposed four-edge middle has $G=3$, $E=7$, endpoint heights one,
first exponent one and last exponent at least two.

## 2. The nonattained numerator lies strictly inside the sharp marker hull

In this exact four-edge class, write the word $(1,j,k,l)$ with
$j,k\ge1$, $l\ge2$, $j+k+l=6$. Its affine numerator is

```math
C_4=45+3\,2^{1+j}+2^{1+j+k}.
\tag{HJ.2}
```

The six possible triples and numerators are

| $(j,k,l)$ | $C_4$ |
|---|---:|
| $(1,1,4)$ | 65 |
| $(1,2,3)$ | 73 |
| $(1,3,2)$ | 89 |
| $(2,1,3)$ | 85 |
| $(2,2,2)$ | 101 |
| $(3,1,2)$ | 125 |

Each word is legal on HJ.1 at endpoint heights one. These are every
positive word with the stated endpoint exponent markers and budget.
The exact ASPEN first/last-marker formal hull is therefore

```math
\frac{65}{81A_a}\le\Delta\le\frac{125}{81A_a}.
\tag{HJ.3}
```

Take $C_*=77$. It is strictly between 65 and 125 but absent from the
attained list. A still stronger arithmetic check does not even need the
marker list: decoding a putative $C_4=77$ forces the first two exponents
to be 1 and 4, since $77-27=50$ and $(50/2)-9=16$. The remaining
two-letter numerator would be 1, whereas every positive two-letter
numerator is $3+2^e\ge5$. Thus no positive word of length four and
total exponent seven attains 77.

## 3. One affine integer family with actual flanking reset packets

For integers $q\ge0$, define

```math
\begin{aligned}
X&=49211+98304q,& M&=73817+147456q,& Z&=55363+110592q,\\
V&=35035+69984q,& N&=52553+104976q,& T&=39415+78732q.
\end{aligned}
\tag{HJ.4}
```

All six are positive odd integers prime to three. Direct identities give

```math
X\xrightarrow{1}M\xrightarrow{2}Z,
\qquad V\xrightarrow{1}N\xrightarrow{2}T,
\qquad X,Z,V,T\equiv3\pmod4,
\qquad 128V-81Z=77.
\tag{HJ.5}
```

The displayed valuations are exact because all terminal quotients are odd.
Since the two terminal integers are $3\pmod4$, these are complete
next-reset blocks with $(r,\ell,Q)=(1,1,0)$, not merely formal map values.
Place $(X,M,Z)$ at $(s,s+1,a)$ and $(V,N,T)$ at $(b,b+1,b+2)$ with the
heights above. The two pieces are separated by the four-edge gap.

The exact scaling factors at their boundaries obey

```math
A_a=\frac98A_s,\qquad A_b=\frac{81}{128}A_a,
\qquad A_{b+2}=\frac98A_b.
\tag{HJ.6}
```

Hence the same numerical endpoint clocks satisfy

```math
P_a-P_s=\frac5{9A_s},\qquad
P_b-P_a=\frac{77}{81A_a},\qquad
P_{b+2}-P_b=\frac5{9A_b}.
\tag{HJ.7}
```

They are strictly ordered. The middle difference passes HJ.3, but HJ.2
and its decoder prove that no actual gap connects those fixed integers
in four edges with the required budget. The endpoint difference is exact,
not a separately chosen convex price or unrelated scalar witness.

## 4. Nonempty high-floor realization on one numerical root and its real head prefix

Fix

```math
x=2^{74}-5.
\tag{HJ.8}
```

It is odd, prime to three (indeed $x\equiv11\pmod{12}$), and in the
adopted numerical root interval. OAC-R22.1 directly proves the fixed-row
numerical inequality $\delta(2^{71}+3)>B_*=21218888209/10$ without
assuming a genuine cycle. Since $x>2^{71}+3$, this gives
$\delta x>B_*>2\cdot10^9$. This is also the numeric-scalar domain used
explicitly in adopted FR03-R9, not an inference from a hypothetical-cycle
premise. Also $\delta x<2^{34}$. Choose $q$ in HJ.4 so that

```math
\frac{\delta x}{4}<\frac{X}{A_s}-x<\frac{\delta x}{3}.
\tag{HJ.9}
```

This is a **nonempty** arithmetic progression intersection. The corresponding
$X$-interval has width $A_s\delta x/12>B_*/6>98304$, since $A_s>2$.
The progression in HJ.4 has spacing 98304; its lower end is positive and
enormously above 49211, so some $q\ge0$ lies in the open interval. The
least such $q$ is a deterministic candidate-selection rule; every admissible
$q$ gives a member. No numerical search is used in this proof.

At every actual state of the two packets, the heights are nonnegative and
$A_j>1$, and HJ.7 adds less than three to the source clock. Thus
$0<P_j<\delta x$ throughout both pieces. The correct indexed fine-phase
tubes follow directly from $X_j=A_j(x+P_j)$. Every such integer exceeds
$x>2^{71}$. The root-age upper also passes: all these indices are at least
$2^{36}-2$, whereas their clocks are below $2^{34}/3+3$, which is less
than their index divided by three.

This numerical root additionally has an explicit **actual legal root prefix**.
For $0\le j\le24$, its even-index states are

```math
X_{2j}^{\mathrm{head}}=3^{2j}2^{74-3j}-5.
\tag{HJ.10}
```

The first 48 exact exponents are $(1,2)^{24}$: each first edge and the
following exponent-two edge follow by substitution, and the relevant
quotients are odd. The canonical heights are
$L_{2j}=\lfloor2j\beta\rfloor-j$ and
$L_{2j+1}=\lfloor(2j+1)\beta\rfloor-j$, all nonnegative because
$\beta>1/2$. Their clocks satisfy $P_0=0$ and
$0<P_i\le i/3\le16<\delta x$ for $1\le i\le48$ (equality at $i=1$,
strict inequality from $i=2$ onward), so all
prefix states meet the floor and their indexed tubes. The first exponent-34
crossing is at odd-step index 23, with total exponent 34. This is an actual
threshold head of this local root-prefix trajectory.

This is not a certificate of its actual path from this prefix to the late
packet or all licensed-root predicates. An earlier trial root $2^{73}-5$
was discarded before delivery
because it is divisible by three; HJ.8 is the prime-to-three replacement.

### 4.1. Exact S129 first-support check, with its proper meaning

The authoritative TRA head-closure source identifies S129's sixteen survivors
as **first-support classes**. It proves $r\le28$ and FirstShift at most 43;
it does not assert that every numerical root in these classes has a complete
legal trajectory. For HJ.10, $L_0=\cdots=L_6=0$, $L_7=1$. Hence

```math
r=7,\qquad \operatorname{FirstShift}=m_7-1=10,
\qquad
7153x+1568693=7153\,2^{74}+1497\,2^{10}.
\tag{HJ.12}
```

The last identity makes the exact TRA-S113 mismatch valuation 10. Thus the
example is in the retained first-support class $r=7$, not the excluded
mechanical-head downset. This is a **verified class label**, not an upgrade
to genuine ARR/root/path membership.

It also meets the mechanical root ceiling. On the zero-height mechanical
bridge, $A_t<2$ for all $0\le t<u$, so
$W(0)>u/(2\Lambda)$ and
$m_{\mathrm{mech}}=\Lambda W(0)/(3\delta)>u/(6\delta)$.
Since $\delta<2^{-40}$ and $u>6\cdot2^{34}$,
$m_{\mathrm{mech}}>2^{74}>x$. No exact giant numerator or computation is
needed for this elementary sufficient ceiling check. Other licensed-root
filters are not silently inferred from it.

## 5. Optional strongest inspected local genealogy

At $s>900$, the unchanged $X$ has height one, is $3\pmod4$ and prime to
three, and HJ.9 gives $P_s>30$. The full outgoing block $(1,2)$ is
already actually attained with its indexed floor. Thus independently
reviewed SPRUCE04 MR54-r2 applies. At $p=26$, it supplies $2^{28}$
distinct actual incoming54 histories, each containing 26 shared complete
earlier reset blocks and at least 22 height changes. Their entire clock
loss is less than $1/A_s<1$, preserving positivity, the same scalar, exact
phases and floor. Choose one history, e.g. the lexicographically least
generated word. It lies before $s$ and does not overlap the missing gap.

This is a reuse of MR54, not a new genealogy theorem and not $2^{28}$
simultaneous original trajectories. Plain adopted FR03-R9 could instead
supply an all-positive incoming54 if avoiding the stronger reviewed local
import is preferred. No incoming54 at $b$ is jointly supplied. Adding its
literal true suffix would expose the false four-edge gap, exactly as OAK-J2
predicts. Independently assigned overlapping pasts would not repair it.

## 6. Strongest-prior comparison and exact method boundary

| Inspected prior | Relationship / actual delta |
|---|---|
| FR03-R6.3 attained numerator | The complete obstruction already rejects HJ.5. This control shows a concrete strict gap between the sharp formal price hull and that stronger condition. It supplies no new independent obstruction. |
| ASPEN04/02 HULL1 with /03 correction | HJ.3 is its exact first/last-reset-marker hull. The earlier toy $C=141$ fails the upper $125$; HJ.5 instead passes both bounds while being nonattained. All local physical tubes/floor here are certified. |
| OAK04/04 J2 false join | OAK's $g=4,G=4,C=229$ passes unrestricted $[65,635]$ and an actual-prefix lower. Once first $e=1$ and last $e\ge2$ are imposed, the sharp formal maximum is 205 (word $(1,4,1,2)$), so it fails that stronger marker hull. HJ.5 passes the marker hull and adds actual fixed-row phases, high floor, ordered one-scalar clocks, a real threshold head prefix and surviving first-support class $r=7$. OAK's joined integer test still rejects it. |
| PINE04/05 MC1 | MC1 carries above-$F$ local mass but intentionally reverses clock order and (per SPRUCE's independent review) its full dense class already fails height gluing. HJ has ordered clocks and exact formal height/price compatibility on one missing gap, but no mass claim and only short local words. It is not a stronger mass countermodel. |
| SPRUCE04/01 MR54 and JP1+26; FIR04/07 MR-HS26 | MR54 supplies the optional reset-rich past without new ancestry credit. JP1+26 is stronger in simultaneous reference mass and convexified global joining; HJ instead supplies a certified local endpoint pair passing a sharper marker hull with an exact nonattainment certificate. These scopes are incomparable, and no claim is made that JP1+26's gaps are rejected. |

The existing actual-prefix filter diagnoses this particular false join very
quickly. From $Z=67+512t$ with $t=9(12+24q)$, the first two actual exponents
are $(1,4)$ and the exact second state is $Z'=19+144t$. The proposed gap
has $G=3$; these two edges consume all three surplus units. The remaining
two-edge word must be $(1,1)$, requiring numerator 5, whereas

```math
4V-9Z'=1.
\tag{HJ.11}
```

Thus OAK-J2 with $m=0$ already rejects it. If the terminal reset marker is
also imposed directly, the remaining all-one word cannot end at that reset.
This is the *first failed tested attachment*: fixed endpoint integer
attainment after the true forced prefix. It does not defeat a method that
retains that prefix and the endpoint relation.

## 7. Deficit vector and consequence for FR04

Realized: fixed-row phase indices; positive odd/prime-to-three endpoint and
flanking integers; high floor on every stated actual local state; actual
complete left and right words and true reset images; one numerical scalar;
actual canonical root prefix and threshold-34 head; surviving S129
first-support class $r=7$ and mechanical root ceiling; ordered endpoint clocks;
formal legal middle heights; sharp reset-marker price hull; optional one
actual reset-rich incoming54 at the left source.

Failed: actual four-edge middle with the prescribed endpoint heights/exponent
budget. Unproved: all licensed-root filters and full canonical continuation;
actual root/head-to-oldest attachment;
joint original ARR selector; a later-source incoming54 jointly sharing the
left history; compulsory original canonical mass; remaining cyclic path and
least-period closure. No failed predicate is entered as zero merely because
its two marginal endpoints are valid.

This is an analytic nonempty control for a precisely delimited necessary
observation class. It does not fulfill FR04's strongest method-limit outcome
and does not supply a new original-selected occupied-weight upper. It is useful
as an independent adversarial check that replacing attained paths by even
sharp formal hulls, high floor and actual scalar/head prefixes leaves a real
logical gap. The next discriminator remains J2-conditioned original source
occupancy or a genuinely attained long middle preserving that test.

## Source identities

- FR03 adopted R5/R6/R8/R9: local source file; source blob reported by inspected
  SPRUCE intake `d8d37cefd34418db592c8c6b9101618cac0e3e46`.
- PINE04/05 MC1: `90838b5b7f512ecce2bc1755a4ddcbfd6bd01ab2`.
- FIR04/07 MR-HS26: `ab5561e36c54ee2cc656f3df6eb35d9b35840474`.
- ASPEN04/02: `63ca3ace33050322b5723d95193acd770bdb468f`;
  /03: `323a9fa4435121fbc7d07a70c360269a03246bc4`;
  /04: `c72b9ff5bcbdabd269ec38f7e483df590f4f4967`;
  /05: `02472d9e2b1dfb2d435636cb1569e2c0e87d2107`.
- OAK04/04 J2: `f1a1df9779a8d11a06f172f70a20bb43aa90184d`.
- SPRUCE04/01 MR54-r2 and review: `5b9b90953a46526c14692059d0c4f7db6782b690`;
  MR54 exact source-review receipt in Entries 2–3.
- TRA head-closure results, S113/S127/S129:
  `918fb722c083ff3e4a97d4611a336587408fc020`.
- OAC results, R22.1 fixed-row numerical lower:
  `2505a435d34b795ee9d2544b58984310c9e73e14`.

Only source inspection, analytic reasoning and document writing/checks were
used. No numerical research run or formal execution supplied evidence.
