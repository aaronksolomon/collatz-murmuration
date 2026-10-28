# SR01 Native Integer Placement

Date: 2026-10-28.
Status: **Canonical; adopted 2026-10-28 after independent destination review
and reproduction of the promotion-critical certificates.**
Integration and reproduction are recorded in [CPR1/05](../../../coordination/rounds/sr01/2026-10-28-sr01-CPR1-05-int.md).
This file follows the [results standard](../../../../results-file-standard.md).
It assembles the corrected AGATE1/09 core A–D, including §10.2 and the
closing-delta §10.6. Result IDs **SRNP-R1–R8** are new canonical identifiers;
P09-A–D and the original researcher labels remain provenance locators only.
No basin assumption, external period bound or local-minimum-count bound is used.
No full-row exclusion is asserted.

## Common Result Context

Let $T(x)=x/2$ for even ordinary integers and $T(x)=(3x+1)/2$ for odd
ordinary integers. The integer target is a nontrivial positive cycle of least
shortcut period $n=10456$ with $u=6597$ odd **source** inputs. Put

```math
D=2^{10456}-3^{6597}>0,\qquad \lambda=\log_2 3,\qquad
\varepsilon=n-u\lambda,\qquad Q=2^{485}/3^{306}.
\tag{SRNP-CTX.1}
```

The numerical minimum of the actual cycle is $m$. Its canonical state $c$ is
obtained by cutting the SAME cyclic word at a maximum of the centered walk
$uj-na_j$, where $a_j$ counts odd source inputs before boundary $j$. This is
not a definition of the numerical minimum. All histories, positions and
numerators rotate together. On this coprime row the canonical cut is unique.

A binary word $W$ of length $h$ and weight $a(W)$ has affine numerator

```math
\rho(W)=\sum_{t=0}^{a(W)-1}3^{a(W)-1-t}2^{p_t},\qquad
2^h T_W(x)=3^{a(W)}x+\rho(W),
```

where $p_t$ are its zero-based odd-input positions. For an actual integer
source word its entrance cylinder is the single class

```math
x\equiv r_h(W):=[-3^{-a(W)}\rho(W)]_{2^h}\pmod{2^h}.
```

Here $[\cdot]_b$ is the least nonnegative residue. This equivalence follows
also in reverse by lifting one source-parity bit at a time: the two possible
next parities split an admitted class into its two lifts modulo the next
power of two. An affine branch profile means a prescribed cyclic word with
positive real states satisfying its branch equations. Where a result explicitly
allows such profiles, it does not thereby assert ordinary integer admission.

A **first hit** is the first positive coefficient separation
$j-a_j\lambda>0$, equivalently $2^j>3^{a_j}$. It need not be numerical descent.
Every nonempty proper prefix of a first-hit block has expanding coefficient
$3^{a_j}/2^j>1$. Powers of two and three cannot be equal at a nonempty prefix.
Use the theorem-local reference arrays

```math
f_t=\lfloor t\lambda\rfloor,\qquad b_t=\lfloor nt/u\rfloor,\qquad
F_K=\sum_{t=0}^{K-1}3^{K-1-t}2^{f_t},\qquad
C=\sum_{t=0}^{u-1}3^{u-1-t}2^{b_t}.
```

All floors in this file admit exact integer evaluation:
$f_t=\operatorname{bitlength}(3^t)-1$; no floating logarithm is a proof input.

## Exact arithmetic and certificate interfaces

The following fixed arithmetic is part of the accepted source package and is
reproducible by the linked exact checkers below:

```math
1054/665<\lambda,\quad 665n-1054u=2,\quad \gcd(n,u)=1,\quad 0<\varepsilon<1,
```

```math
(N_i,A_i)=(485+1054i,306+665i),\quad 0\le i\le9,\qquad
2^{N_i}>3^{A_i},\qquad Q<501/500.
```

The ten pairs are the complete solutions of $665N-1054A=1$ in the proper
target rectangle: the general integer solution is the displayed progression;
nonnegativity excludes $i<0$, and the target upper bounds exclude $i>9$.
Their positive separations decrease with $i$ because $1054-665\lambda<0$.
Checks involving $\lambda$ reduce to comparisons of positive integer powers.
These parameter facts are **Imported proved** fixed-row arithmetic, not
imported basin or global period theorems.

The two finite proof units below have different domains. The E64 certificate
uses a complete prefix-free cover of an ambient integer interval; the H1
certificate covers all prefixes of a particular full-word repair language.
Neither survivor list supplies the whole row's remaining target population.

<a id="srnp-r1"></a>
## SRNP-R1 — Minimum-rooted determinant budget and complete first-hit alternatives

**Status:** Proved.

**Result Statement.**

**Bound Result.** For any positive cyclic affine branch profile rooted at
its actual global numerical minimum, let $p,q>0$ be integers with
$p/q<\lambda$ and $\Delta=qn-pu>0$. Greedily cut the SAME word at successive
first positive coefficient crossings. This gives at most $\Delta$ blocks;
each has a positive integer determinant $qr-ps$, and their sum is $\Delta$.
For the common row, either there is one full-period first-hit block, or exactly
two complementary first-hit blocks with counts

```math
(N_i,A_i),\ (N_{9-i},A_{9-i}),\qquad 0\le i\le9.
\tag{SRNP-R1.1}
```

For an integer target in the second case, the actual intermediate state
$y=T^{N_i}(m)>m$ and its actual returning suffix are on the same word. The
returning suffix is itself first-hit, not an arbitrarily selected completion.
The five early cuts $i\le4$ occur at $c=y$; the five late cuts have $c=m$ but
$y\ne m$. The full-period case has no distinct second entrance from this rule.

**Proof.** At a reached proper boundary the remaining original suffix sends
its actual state $x\ge m>0$ to $m$. Its affine offset is nonnegative, hence
its coefficient is strictly below one. A coefficient at least one could not
send $x\ge m$ to $m$; equality of the two powers is impossible. Thus the
remaining suffix contains a first crossing and the greedy decomposition
continues to the original endpoint. Each stopped block satisfies

```math
qr-ps=q(r-s\lambda)+(q\lambda-p)s>0.
```

This is a positive integer, hence at least one. Summing over the original
partition gives $qn-pu$. With $(p,q)=(1054,665)$ the budget is two. If a proper
first block occurs, its determinant and that of the actual return are both
positive and therefore both one. A proper contracting prefix within that
return would consume a positive integer determinant and leave another
contracting suffix to the global minimum, consuming a second one. This is
impossible. The count list above now proves the asserted two-block alternatives.

For clarity, the classification relative to $c$ can be proved without a
minimum/canonical identification. At every proper minimum-rooted boundary,
contractivity of the remaining suffix gives determinant at most one. A positive
centered walk $uj-na_j>0$ implies a coefficient crossing and therefore has
counts $(N_i,A_i)$. At these counts the centered heights are $9-2i$.
Consequently positive centered heights occur only for $i=0,\ldots,4$ and
strictly decrease in temporal order. If the first crossing is early, its
height is the unique maximum. If it is late, no earlier positive centered
height occurred and none can occur later, so the maximum is the original
cut. Coprimality excludes a second zero centered height. This proves the
claimed canonical locations.

Every first-hit block here has positive odd count and length at least 485.
Its first two inputs must be odd: an even first input contracts immediately,
and the word $10$ contracts by boundary two. Thus both actual entrances are
$3\bmod4$. Every positive integer cycle state is prime to three: an odd
step leaves the multiples of three, while an even step cannot recreate
three-divisibility; a positive cycle cannot consist entirely of even steps.
At a proper cut, $y>m$ follows also from expansion of the first block's
proper prefixes and least period at its endpoint. For a first-hit block with
$K$ odds, its odd positions satisfy $p_t\le f_t$. Hence its numerator lies in
$[3^K-2^K,F_K]$, since $p_t\ge t$ and
$\sum_t3^{K-1-t}2^t=3^K-2^K$. This applies to both actual blocks. ∎

**Compute Support.** None required for the general determinant-budget proof. The fixed-row count list uses exact integer-power comparisons in the [independent E64 checker](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py); its domain is only the stated row and count rectangle.

<a id="srnp-r2"></a>
## SRNP-R2 — Basin-free native root caps

**Status:** Computer-assisted proved (analytic reduction and fixed arithmetic).

**Result Statement.**

**Bound Result.** An integer target in the common context satisfies

```math
605\le m\le c\le960407,\qquad m,c\equiv7\text{ or }11\pmod{12}.
\tag{SRNP-R2.1}
```

If its first hit is $(485,306)$, then $c=y$ and

```math
m\le68028,\qquad c=m+d\le68052,\qquad d\in\{4,8,12,16,20,24\}.
\tag{SRNP-R2.2}
```

**Proof.** A global minimum is odd; otherwise its next state is smaller.
For its full word, $p_t\ge t$ gives
$m\ge(3^u-2^u)/D$, whose exact ceiling is 605. At a canonical cut,
$p_t\le b_t$, so $Dc=\rho\le C$ and $m\le c$. This cap belongs to $c$'s own
rotated word, not to $m$'s prefix unless $m=c$ is separately known.

The exact mechanical cap satisfies $C/D<960484$. Its first 21 source bits are
$110110110101101101011$, of weight 14 and numerator 16739677. Its entrance
class is 1989627 modulo $2^{21}=2097152$, hence empty under $C/D$ for positive
ordinary integers. At the first difference from that head an actual canonical
word cannot replace a one by zero: it would miss its next odd-position cap.
The difference is zero-to-one at one of $j=2,5,8,10,13,16,18$. The corresponding
normalized losses are, respectively,

```math
4/27,\ 32/243,\ 256/2187,\ 1024/6561,\ 8192/59049,
\ 65536/531441,\ 262144/1594323.
```

All other canonical positional losses are nonnegative. Their least possible
first loss is $\alpha=256/2187$, so
$c\le(C-256\,3^{6590})/D$. Exact integer division has floor 960412.
The canonical word begins $11$ because $b_1=1$; R1 gives the same two initial
bits at $m$. Combining $3\bmod4$ with three-freeness gives residues 7 or 11
modulo 12; the largest such integer at most 960412 is 960407.

For the earliest split put $(N,A)=(485,306)$, $(L,V)=(9971,6291)$,
$D_P=2^N-3^A$ and $D_S=2^L-3^V$. Its required numerators obey

```math
2^N d=P-D_Pm,\qquad Dm=3^VP+2^NS,\qquad
Dd=D_SP-D_PS.
```

The minimum-rooted 21-bit reference head has the same first-loss disjunction:
no coefficient contraction before 485 permits a first difference only by
advancing a zero to one. Thus $P\le F_A-\alpha3^A$, while
$S\ge3^V-2^V$. Exact comparison gives

```math
\frac{D_SF_A-D_P(3^V-2^V)}D<28,
```

so the positive four-unit gap is at most 24. Finally

```math
m\le\left\lfloor\frac{F_A-\alpha3^A-4\,2^N}{D_P}\right\rfloor=68028.
```

These scalar predicates are explicitly checked by the independently authored
E64 verifier linked below, along with all short floor comparisons needed for
the canonical history. No trajectory census is used to derive these caps. ∎

**Compute Support.** Fixed-row numerator, head-address and root/gap scalars are checked by the [independent E64 checker](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py) and [R6 scalar review](../../../coordination/rounds/sr01/2026-10-24-sr01-TOPAZ1-05-rev.md), §7. These are arithmetic predicates, not an ambient-root trajectory census.

<a id="srnp-r3"></a>
## SRNP-R3 — Complete finite native-separation certificate E64

**Status:** Computer-assisted proved.

**Result Statement.**

**Bound Result.** Define

```math
E=\{x\in\mathbb Z:605\le x\le68052,\ x\equiv3\pmod4,\ 3\nmid x,
\quad 2^k<3^{a_k(x)}\ (1\le k\le64)\}.
```

The count $a_k(x)$ is taken on $x$'s unique actual integer continuation.
Then

```math
|E|=70,\quad \max E=67583,\quad
\min_{x<y\in E}(y-x)=48,\quad
\min_{x<y\in E}y/x=40703/40655=:R>Q,
\qquad Q\,67583<68052.
\tag{SRNP-R3.1}
```

**Proof and exact finite obligation.** The ambient residue domain has 11242
integers. Enumerate native binary cylinders starting with $11$, splitting at
one further source bit until either the first coefficient contraction occurs
or length 64 is reached. Discard a cylinder only when its exact entrance
class has no representative in the stated interval and residues. For every
terminal word $W$, derive its entrance class by its affine inverse address;
count its representatives in the interval, excluding multiples of three.
Check every earlier nonempty prefix is expanding and that a contraction leaf
contracts at its endpoint. The resulting 2077 terminal words are prefix-free,
so their cylinders are disjoint. Their counts sum to 11242, proving coverage
of the entire ambient domain, not just correctness of a survivor list.
11172 entrances lie in contraction leaves; 70 distinct length-64 representatives
remain. Each such long cylinder has at most one representative under the cap.

The canonical sorted leaf stream has SHA-256
`5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8`.
The independently authored verifier reconstructs the exact stream and checks
every required leaf-prefix coefficient. It verifies the counts, minimum spacing 48
(attained by 40655 and 40703), maximum 67583, and the basin-free scalar premises
of R2. The independent R07 ratio check compares the 2415 unordered pairs by
integer cross-products; its minimum is attained by 40655 and 40703. The two
strict guards are exactly

```math
2^{485}\,40655<3^{306}\,40703,\qquad
2^{485}\,67583<3^{306}\,68052.
```

These finite predicates and coverage checks, with the linked complete
algorithms/evidence, are the computer-assisted part of the proof. They are
not replaced by model agreement or by an unverified list of 70 roots. ∎

**Compute Support.** Complete interval/residue domain [605,68052], horizon 64: [independent verifier](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py), [receipt](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json). Complete 70-set static ratio comparison: [independent ratio checker](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-04-files/verify_ratio.py), [receipt](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-04-files/ratio-receipt.json).

<a id="srnp-r4"></a>
## SRNP-R4 — Earliest branch exclusion and the low-minimum proper-hit exclusion

**Status:** Computer-assisted proved (uses R3).

**Result Statement.**

**Bound Result.** The canonical cut cannot occur at offset 485 from $m$.
More generally, every proper-first-hit target satisfies $m\ge68059$.
Equivalently,

```math
\text{proper first hit}\Longrightarrow m\ge68059.
\tag{SRNP-R4.1}
```

A target with $m\le68052$ has its first coefficient crossing only at the full
period. This does not exclude full-period first hits.

**Proof.** At the earliest branch, R2 puts $m,c$ in $[605,68052]$ with their
required residues and $0<c-m\le24$. The actual minimum expands through 64
before its first hit at 485. At the actual canonical cut the centered walk
implies $uk-na_k<0$ for $0<k<n$. The exact short floor agreements
$\lfloor nt/u\rfloor=\lfloor t\lambda\rfloor$ for $0\le t\le64$ give, at
$1\le k\le64$,
$k\le\lfloor na_k/u\rfloor=\lfloor a_k\lambda\rfloor<a_k\lambda$.
Thus $c$ also expands through 64 on its OWN actual word. Both lie in $E$,
contradicting R3's spacing 48.

For any proper first hit, R1 supplies the actual intermediate $y>m$ and an
actual first-hit returning block with reciprocal coefficient at most $Q$.
Its positive numerator gives $m<y<Qm$. Suppose $m\le68052$. Its interval,
residues and expanding history first give $m\in E$ and then $m\le67583$.
Only NOW does the separate top guard $Q\,67583<68052$ place $y$ in the
same interval. Its actual returning history and residues give $y\in E$.
But $R\le y/m<Q<R$, a contradiction. The next native residue 7 or 11
modulo 12 above 68052 is 68059. This argument includes the late $c=m$ cases:
the compared state is $y$, not a relabeled $c$. Both applications reuse one
E64 certificate; they are not independent searches. ∎

**Compute Support.** Uses only the R3 complete E64 certificate, R2 fixed scalars and the [independent static R07 ratio review](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-04-rev.md); no additional row, height or trajectory domain.

<a id="srnp-r5"></a>
## SRNP-R5 — Exclusion of the complete full-first-hit height-one language

**Status:** Computer-assisted proved (separate H1 certificate).

**Result Statement.**

**Bound Result.** No integer target whose first hit is the full period
can have its entire odd-position list in

```math
p_0=0,\qquad \max(0,f_t-1)\le p_t\le f_t,\qquad
p_0<p_1<\cdots<p_{u-1}.
\tag{SRNP-R5.1}
```

This language, denoted H1 here, includes all legal simultaneous choices, not
only independent swaps. Its exclusion does not exclude deeper repairs.

**Proof.** In a full-first-hit word, $p_t\le f_t$ follows from expansion of
all proper prefixes. Any such word has a positive rational fixed root; every
proper prefix sends that root to a larger state, because its coefficient
exceeds one and its affine offset is nonnegative. Thus that root is its
actual numerical minimum; the corresponding integer inequality needs no G1
minimum-lock hypothesis. In H1 each numerator term lies between half the
reference term and the reference term. Consequently
$F_u/(2D)\le m\le F_u/D$, whose exact integer interval is
$[479990,959978]$. Native residues are 7 or 11 modulo 12.

Only the first 14 odd slots can affect its first 20 source bits:
$f_{13}=20$ and $f_{14}-1=21$. Enumerate the $2^{13}=8192$ choices for slots
1 through 13, fixing slot zero at zero; retain strictly increasing positions,
then form the length-20 words. Exactly 972 distinct words result. Their inverse
affine classes modulo $2^{20}>959978$ admit at most one root each in this
interval/residue domain. Exactly 298 roots are admitted.

Along each admitted root's unique native continuation, stop at the first
missing odd input at a first-hit deadline, or the first odd input at least
two positions earlier than its reference slot. The exact certificate shows
all 298 roots leave H1 by boundary 39: 218 miss a necessary deadline and
80 make deeper repairs. The last failure is the root 730343: its state at
boundary 38 is 750412 and its state at 39 is 375206; it misses the odd input
at deadline $f_{24}=38$. Complete coverage of the 972 head words and all 298
admitted roots, not this last example, proves the result.

The linked self-contained verifier re-enumerates those slots, checks inverse
addresses, replays the native histories and checks every first-failure
classification. TOPAZ's independent review accepted class coverage and
successfully replayed that unchanged AGATE-authored verifier. This is a
noncoauthor proof review and replay, not a third independently authored
implementation. The 80 deeper escapes are NOT target exclusions and are NOT
all remaining row candidates; only full H1 realization has been excluded. ∎

**Compute Support.** Full H1 first-20-bit grammar, its 298 admitted integer roots and first failure by boundary 39: [self-contained verifier](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-05-files/verify_h1.py), [receipt](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-05-files/h1-receipt.json), [noncoauthor coverage/replay review](../../../coordination/rounds/sr01/2026-10-24-sr01-TOPAZ1-07-rev.md), §3.

<a id="srnp-r6"></a>
## SRNP-R6 — Existing zero seams supply actual first-hit entrances

**Status:** Proved.

**Result Statement.**

**Bound Result.** For a full-period-first-hit target define
$\delta_j=665j-1054a_j$. Every proper boundary satisfies $\delta_j\le0$.
If a proper zero occurs, then $(j,a_j)=(1054k,665k)$ for $1\le k\le9$;
its actual state $y=T^j(m)>m$ has a first-hit returning suffix and

```math
m<y<Q_km\le Q^2m,\qquad Q_k=2^{10456-1054k}/3^{6597-665k}.
\tag{SRNP-R6.1}
```

Both actual entrances have 64 expanding native source bits and residues
$3\bmod4$, prime to three. Existence of any zero seam is NOT assumed.

**Proof.** The suffix from $x_j\ge m$ to $m$ is contractive, so its determinant
$2-\delta_j$ is a positive integer and $\delta_j\le1$. If $\delta_j=1$,
the complete ten-pair list makes that prefix coefficient-contracting,
contrary to full-period first hit. Hence $\delta_j\le0$. Conversely a
nonempty proper prefix with nonpositive determinant has
$j/a_j\le1054/665<\lambda$, so expands.

At a zero, coprimality of 1054 and 665 gives the stated counts. Expansion
and nonnegative affine offset imply $y>m$. Every proper relative determinant
in its suffix equals $\delta_{j+r}-\delta_j=\delta_{j+r}\le0$; the suffix is
therefore first-hit. Its length is at least 970 and its odd count at least
612. The actual return equation $2^Lm=3^Vy+S$, $S>0$, gives $y<Q_km$.
Since $2^{1054}<3^{665}$, $Q_k$ increases with $k$, and at $k=9$ it is
$2^{970}/3^{612}=Q^2$. The two expanding histories last longer than 64,
so R1's two-initial-odd-input and three-unit argument applies to both. ∎

**Compute Support.** No new finite computation; analytic fixed-row consequence of R1 and the stated parameter inequalities. [Independent seam-source reviews](../../../coordination/rounds/sr01/2026-10-27-sr01-ONYX1-09-files/late-seam-review.md) preserve the existing-seam condition.

<a id="srnp-r7"></a>
## SRNP-R7 — Guarded multiplicative packing, at most one zero seam, eight locations

**Status:** Proved conditional in the generic formulation; computer-assisted
proved in the fixed-row application through R3.

**Result Statement.**

**Bound Result.** Let $E_0\subset[A,B]$ be finite and positive, covering
every integer in that interval with a specified native-history predicate AND
residue condition. Let the actual source $x_0\in[A,B]$ itself satisfy those
conditions, and let $r$ other distinct actual states on the SAME word satisfy
them and lie in $(x_0,Hx_0)$, $H>1$. For nonempty $E_0$ put
$M_0=\max E_0$; for at least two elements put
$R_0=\min_{x<y\in E_0}y/x$. If $HM_0<B$ and $R_0^r\ge H$, the stated
$r$-anchor class is impossible. Empty or singleton covering sets are handled
by direct membership/cardinality, not undefined extrema.

For an integer target on the common row with $m\le68052$, there is at most
one proper zero seam. At least eight of the nine SPECIFIED indices satisfy

```math
p_{665k}\le1054k-1,\qquad k\in\{1,\ldots,9\}.
\tag{SRNP-R7.1}
```

**Proof.** Interval AND predicate/residue membership imply $x_0\in E_0$ and
$x_0\le M_0$ before any use of the top guard. Every other anchor then lies
in $[A,B]$ and hence in $E_0$. Sorting the $r+1$ distinct states gives
largest/smallest at least $R_0^r$, while by hypothesis it is strictly less
than $H$. Empty $E_0$ contradicts source membership; a singleton cannot
contain a distinct additional anchor. This proof does not manufacture anchors
or source membership from a bare interval condition.

For the application, R4 puts a low-minimum target in the full-period class.
Its minimum expands through 64, lies in $E$ and is at most 67583. The exact
guards

```math
Q<501/500,\qquad (501/500)^2<201/200,\qquad
(201/200)\,67583<68052
```

place every R6 zero-seam state in the SAME covered interval; its predicate
and residues were proved in R6. Two zero seams would give three distinct
states (least period excludes repetitions) with largest/smallest less than
$Q^2$, whereas R3 forces a ratio at least $R^2>Q^2$. Thus there is at most
one proper zero seam.

Put $\beta=665\lambda-1054>0$. The determinant relation gives
$\beta u=2-665\varepsilon<2$. Thus for $1\le k\le9$,
$0<k\beta<18/6597<1$ and $f_{665k}=1054k$. At a zero boundary the next
input must be odd, since an even input would raise its determinant to 665
at another proper boundary. Conversely $p_{665k}=1054k$ is exactly such a
zero boundary. In the full-period first-hit class $p_t\le f_t$; at most
one of these nine equalities is possible, so at least eight are advanced.
These are named positions on one itinerary, not eight arbitrary independent
charges. Seam-free and single-seam cases, as well as higher minima, remain.
The detailed 28-triple inventory is not a premise and is not included here. ∎

**Compute Support.** The generic theorem is analytic. Its low-minimum application reuses R3 and exact coarse top guards, with [independent new-composition review](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/late-composition-review.md), §§2–3. No detailed seam table or additional trajectory is required.

<a id="srnp-r8"></a>
## SRNP-R8 — Proper-hit and conditional seam displacement decoding

**Status:** Proved, with computer-assisted fixed-width and observation-control
arithmetic.

**Result Statement.**

**Bound Result.** At every ACTUAL proper first hit on the common integer
target, the distinct endpoint $y$ satisfies

```math
0<d=y-m\le980,\qquad d\in4\mathbb Z.
\tag{SRNP-R8.1}
```

Its actual length-ten source word and that at $m$ determine
$d=[r_{10}(W_y)-r_{10}(W_m)]_{1024}$. For decoded residues $r,s$ all locally
compatible pairs have ONE high lift:

```math
m=r+1024z,\qquad y=s+1024(z+\kappa),\qquad
\kappa=(r+d-s)/1024\in\{0,1\}.
\tag{SRNP-R8.2}
```

If an actual proper zero seam exists in the full-period class, its gap instead
satisfies $0<d<2048$ and eleven actual bits recover it modulo 2048. Ten bits
plus both exact mod-three labels also recover that seam gap modulo 3072.
No zero seam is supplied in a seam-free word; no eleven-bit sharpness is claimed.

For proper hits nine bits plus BOOLEAN three-unit admission do not determine
the gap in the specified same-endpoint interval relaxation below; both exact
mod-three labels do determine it by CRT modulo 1536. Neither decoder asserts
a long connector or return merely from locally admitted words.

**Proof of width and recovery.** The actual returning first-hit block has
counts $(L,V)$, $V\ge306$, reciprocal coefficient at most $Q$, and numerator
$S\ge3^V-2^V$. Therefore

```math
d=(2^L/3^V-1)m-S/3^V
\le (Q-1)960407-[1-(2/3)^{306}]<982.
```

The independently verified exact upper expression lies strictly between 981
and 982. R1 gives the four-unit gap lattice, hence $d\le980$. The inverse
entrance congruences give $d$ modulo 1024; its actual width picks the unique
positive representative. Reject a zero or out-of-width representative before
assigning target meaning. Substituting the two residues yields the lift
formula; since $0\le r,s<1024$ and $0<d<1024$, the carry is zero or one.

At a prescribed proper split put $D_P=2^N-3^A>0$ and
$D_S=2^L-3^V>0$. The required exact numerators are

```math
P=D_Pm+2^Nd,\qquad S=D_Sm-3^Vd.
```

For sound fixed-head bounds $P_-\le P\le P_+$ and $S_-\le S\le S_+$,
the possible $m$ lie in the intersection of

```math
[(P_--2^Nd)/D_P,(P_+-2^Nd)/D_P],\qquad
[(S_-+3^Vd)/D_S,(S_++3^Vd)/D_S].
```

Intersect with the original height interval, the single decoded cylinder and
native residues. This is exactly interval/cylinder admission with one shared
lift; it is not discrete numerator attainment.

For a zero seam, R6 gives $d<(Q^2-1)960407$. From the independently accepted
proper-hit bound write $\gamma=1-(2/3)^{306}\in(0,1)$ and
$(Q-1)960407-\gamma<982$; hence $(Q-1)960407<983$. It follows that

```math
(Q^2-1)960407<1966+983^2/960407<1968<2048.
```

The same inverse-address proof now uses modulus 2048. Exact mod-three
information combines with the binary residue by CRT. Moduli 1536 and 3072
exceed their respective possible positive gaps, proving the stated variants.

**Scoped nine-bit counterexample and its finite proof.** Fix

```math
m=614395,\quad y_0=614399,\quad y_1=614911,\qquad
(N,A)/(L,V)=(6809,4296)/(3647,2301).
```

Both pairs satisfy the height interval, $3\bmod4$, Boolean three-unit
admission, and the specific reciprocal return-ratio bound. The actual nine-bit
words are $110110110$ at $m$ (weight 6, numerator 1085) and $111111111$ at
both $y_i$ (weight 9, numerator 19171). Their addresses are $(507,511)$
modulo 512, although their gaps are 4 and 516. At ten bits the words are
$1101101101$, $1111111111$, $1111111110$, with addresses 1019, 1023, 511.
Each listed native prefix is expanding; its actual states exceed its own
entrance.

For a length-$h$ head $W$ with $a$ odd inputs and a first-hit block with $K$
odd inputs, define the formal same-head hull

```math
H_-(W,K)=3^{K-a}\rho(W)+2^h(3^{K-a}-2^{K-a}),\qquad
H_+(W,K)=3^{K-a}\rho(W)+\sum_{t=a}^{K-1}3^{K-1-t}2^{f_t}.
```

For EACH $i=0,1$, substitute $d_i=y_i-m$ into the REQUIRED numerators above,
not independently optimized endpoints. Exact integer comparisons give

```math
H_-(110110110,4296)<P_i<H_+(110110110,4296),
H_-(111111111,2301)<S_i<H_+(111111111,2301),
\qquad y_i<(2^{3647}/3^{2301})m.
```

The independently authored fixed verifier checks all four strict hull
comparisons, all supplied native bits and width predicates. The observation
class is the two nine-bit words, fixed height/split, BOOLEAN nonzero-mod-three
admission and these same-endpoint hull tests. It admits two different gaps;
therefore no function of only those observations determines the gap in that
relaxation. The exact mod-three labels are $m=1$, $y_0=2$, $y_1=1$, so they
are additional information and distinguish the choices by CRT. Neither
$y_i=T^{6809}(m)$ nor any exact distant return is asserted. This is no lower
bound for unrestricted algorithms and no pair of integer cycles. ∎

**Compute Support.** Fixed common-row width and precisely three local integer controls at 614395, 614399, 614911: [independently authored checker](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/verify_o9.py), [receipt](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/peer-o9-receipt.json). Conditional seam-width arithmetic is reviewed in [late composition §5](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/late-composition-review.md). No long connector or return is checked by these local controls.

## Proof and evidence provenance

The mathematical derivations above are the corrected accepted A–D statements
of [AGATE1/09](../../../coordination/rounds/sr01/2026-10-27-sr01-AGATE1-09-prop.md)
(blob `ee1f114e747ae2dd49484c5fecf36e3803bd2a87`) and
[closing delta](../../../coordination/rounds/sr01/2026-10-27-sr01-AGATE1-09-files/closing-delta.md)
(blob `2c55edeb0ae388149befe7f3ad1dc10fdffd1664`). The exact final assembled
source verdict is [QUARTZ1/07](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-07-rev.md).
Their independent reviews are reused at their written domains; the separate
canonical integration check is recorded in CPR1/05.

| Unit | Derivation / independently reviewed proof and evidence |
|---|---|
| R1 | [ONYX O6.5/O6.6](../../../coordination/rounds/sr01/2026-10-24-sr01-ONYX1-06-files/analytic-addendum.md); [QUARTZ/03](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-03-rev.md). |
| R2 | [AGATE/04 §§6–7,11](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-04-work.md); [TOPAZ/05 §7](../../../coordination/rounds/sr01/2026-10-24-sr01-TOPAZ1-05-rev.md); fixed scalars also checked by the E64 independent verifier. |
| R3–R4 | [ONYX/06](../../../coordination/rounds/sr01/2026-10-24-sr01-ONYX1-06-work.md); [independent E64 proof/reconstruction](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-review.md), [independent checker](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py), [receipt](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-06-files/peer-gap-receipt.json); [R07 handoff](../../../coordination/rounds/sr01/2026-10-26-sr01-AGATE1-07-files/final-handoff.md); [independent full-ratio review](../../../coordination/rounds/sr01/2026-10-26-sr01-QUARTZ1-04-rev.md). |
| R5 | [AGATE/05 §§3–5](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-05-work.md), [self-contained certificate checker](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-05-files/verify_h1.py), [certificate receipt](../../../coordination/rounds/sr01/2026-10-24-sr01-AGATE1-05-files/h1-receipt.json); [TOPAZ/07 scoped coverage and replay](../../../coordination/rounds/sr01/2026-10-24-sr01-TOPAZ1-07-rev.md). |
| R6–R7 | [QUARTZ/05 §§2–3](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-work.md); independent [AGATE seam assembly](../../../coordination/rounds/sr01/2026-10-27-sr01-AGATE1-08-files/seam-packing-addendum.md), [ONYX seam review](../../../coordination/rounds/sr01/2026-10-27-sr01-ONYX1-09-files/late-seam-review.md), and [new-composition review](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/late-composition-review.md). |
| R8 | [ONYX/09 §§1–4](../../../coordination/rounds/sr01/2026-10-27-sr01-ONYX1-09-work.md); [independent width/four-hull review](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/peer-o9-review.md), [independent checker](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/verify_o9.py), [receipt](../../../coordination/rounds/sr01/2026-10-27-sr01-QUARTZ1-05-files/peer-o9-receipt.json); conditional seam-width review above. |

The E64 absolute-gap and ratio consequences reuse the same finite set. The
H1 exclusion is a distinct finite language certificate. The optional detailed
single-seam inventory, descriptive thinning diagnostics and unreplayed extrema
are not premises of this file. Original work and certificates remain unchanged.
