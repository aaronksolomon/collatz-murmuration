# TRA — Finite Atlas And Certificate Outcomes

Status: exact finite supporting evidence; not promoted empirical results.

## Domain And Definitions

```math
\mathcal R:=\{(n,u,z):5\le n\le28,\ n=u+z,\ 0<z<u,
\ \gcd(u,z)=1,\ D:=2^n-3^u>1\},\qquad |\mathcal R|=31.
```

For each row let $\mathcal J=J(P_{u,z})$, $S_+$ be its positive ideal mass,
$W=S_+(P_{u,z})$, $E_D(I)=[1+\kappa_D S_+(I)]_D$, and
$t_0=[-\kappa_D^{-1}]_D$. A phase is occupied if it equals $[S_+(I)]_D$
for some $I$, root-excluded if $W<t<D$, and a residual hole otherwise.
Let

```math
C_t(I)=2\left\lfloor\frac{S_+(I)-t}{D}\right\rfloor
+\mathbf1_{\{S_+(I)\notin t+D\mathbb Z\}}.
```

## Complete Static Census

```math
\begin{aligned}
\sum_{\mathcal R}|\mathcal J|&=4{,}646{,}114,&
\sum_{\mathcal R}D&=773{,}054{,}977,\\
\sum\#\mathrm{occupied}&=4{,}640{,}995,&
\sum\#\mathrm{root\ excluded}&=400{,}634{,}958,\\
\sum\#\mathrm{residual\ holes}&=367{,}779{,}024.&
\end{aligned}
```

Zero is missing on every row: 22 root-excluded cases and 9 residual cases.
There are 5,094 repeated fibers, 5,119 excess preimages, 5,144 unordered
collision pairs, and maximum fiber multiplicity 3. There are 4,573,152
maximal linear missing runs, of which 88,732 have one phase.

The residual-zero rows, ordered by $(n,u)$, are

```math
(8,5),(13,8),(18,11),(21,13),(22,13),(23,14),(27,16),(27,17),(28,17).
```

Their numbers of nonzero phases with the identical full function
$I\mapsto C_{t_0}(I)$ are respectively

```math
(2,25,108,35,4990,94,65246,20,353).
```

## Exact Small Wrapped Games

A query asks cell membership in a hidden legal ideal. A rejecting leaf is
an ideal interval with constant odd cut label. Let $R_t$ be the maximum,
over complete rejecting trees, of the minimum leaf population; set $R_t=0$
if no such tree exists. Let $d_{t,q}$ be the least depth of a rejecting tree
whose every leaf contains at least $q$ ideals, with infeasibility $+\infty$.

| $(n,u,z)$ | $D$ | $|\mathcal J|$ | Missing phases | $R_t=1$ | $R_t=2$ | $R_t=4$ | $(R_{t_0},d_{t_0,1},d_{t_0,2})$ |
|---|---:|---:|---:|---:|---:|---:|---|
| $(8,5,3)$ | 13 | 7 | 6 | 6 | 0 | 0 | $(1,2,+\infty)$ |
| $(13,8,5)$ | 1631 | 99 | 1532 | 1144 | 377 | 11 | $(1,5,+\infty)$ |

All attained targets have $R_t=0$. On $(13,8,5)$ the 1,144 missing phases
with $R_t=1$ split as follows: 236 have an ideal without any rejecting
incident Hasse edge; 908 have full incident-edge coverage but no floor-2
tree. Zero belongs to the latter class.

Material cases:

- On $(13,8,5)$, $761\le t\le786$ is zero's complete-cut class.
  An exactly checked five-ideal interval has lower ideal
  $\{3,4\}$, free cells $\{1,6,9\}$ with $1<6,1<9$, and ordered ideal
  masses $(472,760,952,904,1096)$ with cut labels $(-1,-1,1,1,1)$.
- On the same row, $1598\le t\le1608$ has
  $(R_t,d_{t,1},d_{t,2})=(4,4,5)$.

These are finite game statements. A cut-class alias can share a valid
exclusion certificate; it does not imply either fiber is occupied. A
restricted five-ideal obstruction alone does not establish the enclosing
game's value. No infinite-row or three-root synchronization conclusion is
inferred.

## Root Partition And Adversary Hierarchy

For each odd cut label $c$, let $\delta_c^-$ and $\delta_c^+$ be the
maximum matching deficiencies from its minimal ideals to same-cut upper
neighbors and from its maximal ideals to same-cut lower neighbors.
Define the conservative singleton lower bound

```math
B_t:=\sum_{c\in2\mathbb Z+1}\max(\delta_c^-,\delta_c^+).
```

A proper interval partition has at least two ideals in every part and a
constant odd cut label on each part. A fractional partition assigns
nonnegative rational weights to **all** such intervals so that their
total weight at every ideal is one. The complete missing-phase partition
on $(13,8,5)$ is

| First obstruction or feasible class | Cut classes | Phases |
|---|---:|---:|
| $B_t>0$ | 29 | 658 |
| $B_t=0$, no fractional partition | 4 | 79 |
| fractional partition but no integral partition | 0 | 0 |
| proper partition but no proper tree | 30 | 407 |
| proper tree | 36 | 388 |

All 6 missing phases on $(8,5,3)$ have $B_t>0$. The four higher signed
obstruction classes on $(13,8,5)$ are

```math
[662,692],\quad[841,863],\quad[865,876],\quad[1166,1178].
```

Checked integer signed certificates have respective support sizes
$(14,24,23,21)$, positive totals $(1,2,1,1)$, and maximum coefficients
$(2,2,2,1)$. Each forces at least one singleton. These support sizes are
not asserted minimal. Zero's class $[761,786]$ already has a root Hall
witness with 9 maximal ideals and only 8 same-cut lower neighbors.

For the other four residual-zero rows through $n\le23$, only the Hall
test was computed, on zero's class and the immediately preceding and
following missing classes in linear phase order:

| $(n,u,z)$ | $D$ type | $B_{t_0}$ | $B_t$ on both neighboring classes |
|---|---|---:|---:|
| $(18,11,7)$ | composite | 0 | 0 |
| $(21,13,8)$ | prime | 4 | 4 |
| $(22,13,9)$ | prime | 4 | 4 |
| $(23,14,9)$ | composite | 0 | 0 |

Thus the two prime rows require singleton leaves under the declared game,
as do their tested nonzero controls. A zero bound is non-firing; no larger-row
partition or tree feasibility is inferred. These certificates constrain
the representation of rejection, not target occupancy or arbitrary analytic
exclusion methods.

## Relative-Response Boxes

Use the legal bridges and response map of `RR-R2`, `RR-R9`--`R10`.
Explicitly, $L_0=L_u=0$, $L_t\ge0$ and
$L_{t+1}\le L_t+\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$.
Write $g_t(L)=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor+L_t-L_{t+1}$.
The response $f=\operatorname{Resp}_L(L-K)$ is the unique rational cyclic
vector satisfying

```math
2^{g_t(L)+1}f_{t+1}-3f_t=2^{L_t-K_t}-1,
\qquad t\bmod u.
```

On $(13,8,5)$ and $(21,13,8)$ fix the greatest bridge
$L_t=\lfloor tz/u\rfloor$ for $t<u$, $L_u=0$. On $(27,17,10)$ fix

```math
L=(0,0,1,0,1,1,1,2,2,2,2,1,2,2,3,2,3,0).
```

The exact child domains $\{K\in\mathcal L_{u,z}:K\le L\}$ have
populations $(99,9690,25272)$ and proper relative-neutral populations
$(0,0,1)$, respectively. Include the parent $K=L$ in every domain.
For $b=0,1,2$, partition children by $\min(L-K,b)$ and test the exact
coordinate integer boxes

```math
[\operatorname{Resp}_{L,s}(L-K^+),
  \operatorname{Resp}_{L,s}(L-K^-)]
\cap(f_s^{[b]}+2^b\mathbb Z),
\qquad 0\le s<u,
```

where $K^-,K^+$ are the attained class extrema and $f_s^{[b]}$ its common
response residue modulo $2^b$ (modulo one at $b=0$). A class is rejected
if a coordinate box is empty, a hit if its unique possible integral vector
gives a legal child, and unresolved otherwise. No unique-candidate failure
occurred.

| $(n,u)$ | $b$ | Classes | Rejected (nonsingleton) | Unresolved | Hits |
|---|---:|---:|---:|---:|---:|
| $(13,8)$ | 0 | 1 | 0 (0) | 1 | 0 |
| | 1 | 7 | 1 (1) | 5 | 1 |
| | 2 | 25 | 20 (14) | 4 | 1 |
| $(21,13)$ | 0 | 1 | 0 (0) | 1 | 0 |
| | 1 | 12 | 2 (2) | 9 | 1 |
| | 2 | 75 | 43 (32) | 31 | 1 |
| $(27,17)$ | 0 | 1 | 0 (0) | 1 | 0 |
| | 1 | 1080 | 119 (0) | 960 | 1 |
| | 2 | 13338 | 6565 (951) | 6771 | 2 |

At $b=2$, rejected child populations are $(70,986,7516)$ and unresolved
populations $(28,8703,17754)$. Largest rejected classes have populations
$(7,103,2)$; largest unresolved classes have populations $(7,476,4)$.
All hits are singleton hidden classes. No neutral child is rejected.
On this entire first panel, coordinate zero attains the minimum coordinate
candidate count. Every vector rejection already rejects at coordinate zero.

These are exact nonsingleton **relative-fiber** rejections with many
survivors, not absolute-zero exclusions. Parent height and parent selection
differ across rows; the table does not estimate a size trend. Arithmetic
box widths add valid interval restrictions, not independent modular
obstructions or a guarantee of proper neutral descent.

A separate exact counterexample to coarse root-box dominance is

```math
\begin{gathered}
L=(0,0,0,0,0,1,1,2,0),\quad b=1,\quad
K\in\{(0,0,0,0,0,0,0,0,0),(0,0,0,0,0,0,0,1,0)\},\\
\operatorname{BoxInt}_0
=[2432/1631,3456/1631]\cap2\mathbb Z=\{2\},\\
\operatorname{BoxInt}_1
=[3648/1631,5184/1631]\cap2\mathbb Z=\varnothing.
\end{gathered}
```

The two children share their full precision-one transcript; neither is
relative-neutral. Thus coarse root-box dominance fails. This does not
establish dominance over all scalar tests: the stronger root-mass lattice
$[2432,3456]\cap(2432+1024\mathbb Z)$ consists of two endpoints, neither
divisible by $1631$, and already rejects this same class.

## Consecutive Three-Root Carriers

The exact domain is every canonical necklace and all its roots on
$(21,13,8)$ and $(22,13,9)$, testing only triples $(r,r+1,r+2)$.
Require a common first-critical prefix length $k$ and weight $A$, and
three distinct prefixes. First critical means the first prefix whose length
plus weight is at least $n+u-\log_2D$. Put $U=u-A$,
$Q=w_{[0,k+2)}$ and $H=w_{[k+2,n)}$.
The observation is the row, $k,A$, both one-bit arcs, and the six residues

```math
[-3^{-A}\rho(p_i)]_{2^k},\qquad
[2^{k-n}\rho(s_i)]_{3^U},\qquad i=0,1,2,
```

where $w^{(i)}=p_i s_i$ and $|p_i|=k$. Its exact carriers have key
$(k,A,Q,[\rho(H)]_{3^U})$ by `TRA-S1`. A carrier is proper when it
contains at least two necklaces and at least two canonical endpoint phases.
Use the universal zero-state window

```math
1\le x_i\le V:=\left\lfloor\frac{2^z(3^u-2^u)}D\right\rfloor.
```

`G2` tests independent root CRT windows; `G3` adds the two observed arc
equations; the decoded-prefix gate adds this same window at every known
position of $Q$, including its exit state (`TRA-S2`, `TRA-S5`).

| Exact count | $(21,13,8)$ | $(22,13,9)$ |
|---|---:|---:|
| Canonical necklaces | 9690 | 22610 |
| Rooted triples tested | 203490 | 497420 |
| Common-type, distinct-prefix records | 40441 | 92162 |
| Diameter-decoded carriers | 7927 | 9542 |
| Other singleton carriers | 29821 | 68103 |
| Proper carriers | 1318 | 6739 |
| Maximum carrier population | 4 | 5 |
| Necklaces covered by proper carriers | 2069 | 9175 |
| Proper carriers rejected at G2 | 1318 | 6738 |
| Newly rejected at G3 | 0 | 0 |
| G3 survivors | 0 | 1 |
| Survivors after decoded-prefix windows | 0 | 0 |
| $V$ | 807 | 312 |

There are no remaining multiword nonproper carriers in this panel. The sole
G3 survivor has

```math
\begin{gathered}
Q=11010110111,\quad k=9,\ A=6,\ U=7,\quad |H|=11,\ |H|_1=5,\\
\rho(H)\equiv679\pmod{2187},\qquad
H\in\{00010010111,10100000111\},\\
\{\mathcal E(QH)\}=\{1421885,1401573\},\qquad
x\equiv107\pmod{4478976},\quad 1\le x\le138,\\
(x_0,x_1,x_2)=(107,161,242),\qquad
Y_{11}(107)=350>V=312,\qquad
\widehat T=(107+4478976\mathbb Z)\cap[1,95]=\varnothing.
\end{gathered}
```

Here $\mathcal E$ is the canonical flat endpoint and $Y_j$ is the state
after the first $j$ bits of the already-observed $Q$; $\widehat T$ is the
strengthened initial-state progression. The rejection does
not use either hidden $H$ or the omitted closing equation. The physical
carrier remains two-necklace and two-phase despite the unique hypothetical
zero-state candidate.

These are proper conditional zero-family exclusions on the stated finite
panel, not row closure. The covered-necklace counts are unions over proper
observations, not all necklaces. Consecutive common-type triples are not
asserted to be forced in every hypothetical cycle. This consecutive-spacing
panel alone does not test arbitrary spacings, larger rows or stronger
actual-cycle windows; the spacing extension follows below.

## Complete Potentially Proper Spacings

On the same two rows, test all roots and all positive arc lengths
$\ell_1+\ell_2<z$, placing the omitted arc last. TRA-S1 makes this
inventory complete for potentially proper two-edge observations. Separately
classify unrestricted common-type distinct-prefix triple eligibility.

| Exact count | $(21,13,8)$ | $(22,13,9)$ |
|---|---:|---:|
| Rooted queries | 4,273,290 | 13,927,760 |
| Undecoded carriers | 51,201 | 226,199 |
| Proper carriers | 1,580 | 9,877 |
| Proper carriers rejected at G2 | 1,580 | 9,876 |
| Proper carriers first rejected by decoded-prefix windows | 0 | 1 |
| Proper state survivors | 0 | 0 |
| Necklaces covered by proper rejection | 2,223 | 10,229 |
| Eligible necklaces with no proper observation | 7,467 | 12,381 |
| Necklaces without any eligible triple | 0 | 0 |

No proper carrier first rejects at G3. Maximum physical carrier populations
remain four and five. Eligibility and properness are different: every
necklace has an eligible triple, but proper rejecting coverage is incomplete.

## Single-Root Projection

At every root write $w=ps$ at the first-critical prefix, with
$|p|=k$, $|p|_1=A$, $N=n-k$, $U=u-A$. Observe only

```math
(k,A,r_2,r_3),\qquad
r_2=[-3^{-A}\rho(p)]_{2^k},\qquad
r_3=[2^{-N}\rho(s)]_{3^U}.
```

The exact physical carrier is
$\mathcal C^{\mathrm{root}}=\{ps:|s|=N,\ |s|_1=U,
\rho(s)\equiv2^Nr_3\pmod{3^U}\}$, with $p$ recovered from the observation.
Properness retains the multiple-necklace/multiple-canonical-phase definition.
Let $\widehat T_{\mathrm{root}}$ be the CRT integer candidates satisfying
$1\le x\le V$ and this same window at every position of the decoded $p$,
including its exit, as in TRA-S6. No hidden suffix equation is imposed.

| Exact count | $(21,13,8)$ | $(22,13,9)$ |
|---|---:|---:|
| Rooted words | 203,490 | 497,420 |
| Single-root carriers | 116,684 | 247,301 |
| Proper carriers | 48,732 | 115,865 |
| Proper CRT-window rejections | 48,683 | 115,836 |
| Additional proper prefix-window rejections | 32 | 23 |
| Proper state survivors | 17 | 6 |
| Maximum physical carrier population | 18 | 25 |
| Necklaces covered by proper rejection | 9,690 | 22,610 |
| Necklaces belonging to a proper surviving carrier | 33 | 19 |
| Nonproper state-surviving carriers | 12 | 7 |

Every surviving state set has exactly one integer. Nevertheless each
necklace has a proper rejecting observation at some root. Thus the finite
panel admits a complete existential cover by proper conditional zero-family
certificates. This is a certificate representation of the already checked
finite zero absence, not a new cycle-length bound, uniform row theorem or
transcript-measurable root-selection policy.

## Conditional Pinned-Prefix Policies

The exact initial domain is all 23 proper single-root state survivors.
Fix each initial root as physical position zero. A query at offset
$j\in\{0,\ldots,n-1\}$ reveals its entire single-root observation;
its critical type need not match the first. Intersect physical carriers
after every answer. All attainable root answers in this panel have at
most one integer candidate.

The permitted rejection rules are individual root/prefix windows, conflicting
pinned prefix-state values at the same physical position, and equal values
at distinct positions. No unobserved edge is evaluated. A successful policy
must reject every answer path while retaining multiple necklaces and
canonical phases at every terminal transcript (TRA-S7).

| Exact count | $(21,13,8)$ | $(22,13,9)$ |
|---|---:|---:|
| Initial proper state survivors | 17 | 6 |
| Proper rejecting policies | 1 | 1 |
| Initial carriers with no proper rejecting policy | 16 | 5 |
| Negative cases certified by constant-answer cores | 15 | 4 |
| Additional negative cases certified through one proper split | 1 | 1 |

All successful policies need only one additional root query. The complete
second-root audit contains 1,729 answer fibers; no proper rejection first
appears at the joined overlap or distinctness tests. The policy calculation
uses 35 distinct states; all negative decisions also have the constant-core
certificates of TRA-S8, directly or after one split.

Two positive cases, specifying the first prefix and unique initial integer:

```math
\begin{array}{c|c|c|c|c}
(n,u,z)&p&x_0&|\mathcal C^{\mathrm{root}}|&
\text{additional rejecting query}\hline
(21,13,8)&1001110110&445&3&j=20\\
(22,13,9)&101011011&161&8&j=1\text{ or }2
\end{array}
```

In the second case, $j=1$ partitions the carrier into populations $5+3$,
rejected by a CRT miss and a prefix-window miss; $j=2$ gives $3+2+3$.
Every child remains multiple-necklace and multiple-phase. These are
conditional policies after the stated first observation, not policies from
the full row prior.

## Candidate-Evolution Scope Control

Take all 42 state-surviving single-root carriers, including the 23 proper
ones. Let $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$.
Starting from the unique necessary integer, generate at most $n$ steps
without inspecting a hidden member word. At each step test the row window,
exhaustion of the odd/even counts, repetition before $n$, then closure at
$n$, in that order. Record the first failing step; “pre-lap” means strictly
before $n$ generated parity bits.

| First failure | $(21,13,8)$ proper | $(21,13,8)$ nonproper | $(22,13,9)$ proper | $(22,13,9)$ nonproper |
|---|---:|---:|---:|---:|
| Pre-lap state window | 14 | 6 | 6 | 7 |
| Pre-lap parity-count exhaustion | 0 | 2 | 0 | 0 |
| Full-lap parity-count failure | 1 | 2 | 0 | 0 |
| Full-lap closure failure only | 2 | 2 | 0 | 0 |

No candidate survives a full lap. The three proper cases requiring all
$21$ steps have initial integers $674,337,506$. For the last two,

```math
T^{21}(337)=263\ne337,\qquad T^{21}(506)=395\ne506;
```

each generated word has the required 13 odd steps and stays inside
$[1,807]$. The candidate 674 instead produces 12 odd steps and also fails
closure. These are full-itinerary controls, not new proper-query policies.

Allowing candidate evolution rejects 20 of the 23 proper carriers before
a full lap, despite preserving their physical observation ambiguity.
It reconstructs a hypothetical zero trajectory from a pinned state, rather
than querying more of the hidden word. Accordingly, the preceding policy
limitations do not extend to this stronger primitive. Requiring a full lap
under these particular checks is not a lower bound for other analytic tests.

## Hidden-Window And Conditioned-Envelope Audit

For a retained initial critical prefix $Q$ with singleton integer entrance
$x_*$, put $y_*=T_Q(x_*)$, $N=n-|Q|$, $U=u-|Q|_1$ and
$V=\lfloor2^{n-u}(3^u-2^u)/D\rfloor$. Let $\operatorname{InSet}^+$ be
its complete positive hidden-entrance family and $\operatorname{InSet}^V$
the subfamily whose entire hidden trajectory lies in $[1,V]$. The physical
prior is all rooted row words. The formula envelope admits $y_*$ exactly when

```math
1\le y_*\le V,\qquad
3^U-2^U\le2^Nx_*-3^Uy_*\le2^{N-U}(3^U-2^U).
```

Here HardCount counts nonempty window families with admitted but unmatched
$y_*$; PruneCount counts strict inclusions
$\operatorname{InSet}^V\subsetneq\operatorname{InSet}^+$.

| $(n,u)$ / carrier class | Carriers | Positive entrances | Window entrances | HardCount | PruneCount |
|---|---:|---:|---:|---:|---:|
| $(21,13)$ proper | 17 | 60 | 42 | 1 | 8 |
| $(22,13)$ proper | 6 | 30 | 0 | 0 | 6 |
| $(21,13)$ nonproper | 12 | 12 | 10 | 1 | 2 |
| $(22,13)$ nonproper | 7 | 7 | 0 | 0 | 7 |

No exact window-family hull contains its forward exit. The sole proper
formula-envelope survivor has

```math
(x_*,y_*,N,U,V)=(47,206,12,6,807),\qquad
\operatorname{InSet}^+=\operatorname{InSet}^V=\{257,258,259\}.
```

Condition the bound on $r$ actual forward bits from $y_*$, with weight $b_r$
and terminal $v_r$. The residual length/weight are $h=N-r$, $a=U-b_r$;
test $0\le a\le h$ and
$3^a-2^a\le2^h x_*-3^a v_r\le2^{h-a}(3^a-2^a)$.
The first failing depths among proper cases are $0$ (22 cases) and $2$
(one case); among nonproper cases, $0$ (18 cases) and $3$ (one case).
These are hypothetical-state tests, not proper physical query refinements.

## Canonical Candidate Availability Preflight

For each $n$ in each band $[29,50],[51,100],[101,200],[201,500],[501,1000]$,
take the largest eligible $u$ with $0<n-u<u$, $\gcd(n,u)=1$, $D>1$.
Select the three smallest exact $D/2^n$ in each band. Define

```math
C_{n,u}:=\left\lfloor\frac1D
\sum_{t=0}^{u-1}2^{t+\lfloor t(n-u)/u\rfloor}3^{u-1-t}\right\rfloor.
```

Test $1\le x\le\min(C_{n,u},2500)$, stopping at the first residual-envelope,
row-count, window or repeat failure, or at the first critical prefix. The
residual envelope uses terminal target $x$ and the remaining row counts.
Critical status is credited only if all necessary checks there pass.

| $(n,u)$ | $C_{n,u}$ | Tested | Critical survivors |
|---|---:|---:|---:|
| $(46,29)$ | 281 | 281 | 18 |
| $(35,22)$ | 59 | 59 | 6 |
| $(43,27)$ | 45 | 45 | 3 |
| $(65,41)$ | 867 | 867 | 11 |
| $(73,46)$ | 175 | 175 | 31 |
| $(100,63)$ | 148 | 148 | 32 |
| $(149,94)$ | 2419 | 2419 | 18 |
| $(111,70)$ | 463 | 463 | 8 |
| $(176,111)$ | 558 | 558 | 0 |
| $(485,306)$ | 72058 | 2500 | 0 |
| $(401,253)$ | 19584 | 2500 | 0 |
| $(317,200)$ | 9266 | 2500 | 0 |
| $(886,559)$ | 32544 | 2500 | 0 |
| $(718,453)$ | 13119 | 2500 | 0 |
| $(550,347)$ | 6689 | 2500 | 0 |

Totals: 20,015 tested integers, 127 critical survivors. All other candidates
first fail the residual envelope. Nine candidate pools are complete; six
are truncated. Determinant primality and actual-cycle-window membership are
unassessed; these are arithmetic discovery rows.

For all 127 putative observations, the canonical prior requires
$n b_j-u j\ge0$ at every binary prefix of length $j$ and weight $b_j$.
After bounded inverse generation and its exact early canonical-prior filter,
the final classification is

```math
127=94\ \text{noncanonical prefixes}
+22\ \text{unrealized observations}
+2\ \text{singleton canonical realizations}
+9\ \text{unresolved inverse searches}.
```

The two realized canonical words occur at $(n,u,x)=(46,29,167)$ and
$(65,41,703)$; their hidden entrances are respectively $2331$ and $9225$,
both window-valid. They are nonproper. No proper carrier was certified;
properness in the nine unfinished searches is unknown.

Those nine cases are $(100,63,x)$ for $x\in\{31,47,71,91,103\}$ and
$(149,94,x)$ for $x\in\{703,1055,1583,2111\}$. Their direct forward
residual-envelope rejection depths are respectively

```math
(56,59,58,53,50),\qquad(85,84,83,85).
```

The bounded inverse searches reach depths 28--32 without completion.
This compares specified algorithms, not intrinsic decision complexity.
Candidate-selected and capped families do not supply a proper-carrier
scaling law or an asymptotic exclusion.
