# MCC full-zero proof sequence — 02

Date: 2026-09-19. Status: intermediate proof sequence with unresolved
existence and exclusion obligations; not a formal proof, new theorem, or
research-direction revision. It assembles the verified additions to
[sequence 01](MCC-proof-sequence-01.md)
without retiring its exact-prefix and four-column completion questions.

## 1. Common domain and two distinct closure targets

Import
[SP15-SH-02](../../shared-research/state-packets/drafts/SP15-SH-02.md),
[SP15-DC-04](../state-packets/drafts/SP15-DC-04.md),
[TRA-S120](../../shared-research/tractable-row-atlas/results/tra-mcc-results.md#tra-s120--mcc-and-minimal-zero-reduction),
and the canonical
[RR-R17–R28](../relative-response/results/relative-response-results.md).
All local hypotheses of these imports remain in force. In particular,

```math
0<z<u,\quad\gcd(u,z)=1,\quad n=u+z,\quad D=2^n-3^u>1,\qquad
\mathcal Z_{u,z}=\{L\in\mathcal L_{u,z}:D\mid\rho(w(L))\},
```

with canonical maximum-walk rooting, not minimum orbit state. For a supplied
$L\in\mathcal Z_{u,z}$, put

```math
x_t=X_t^{\mathrm{odd}}(L),\qquad
m_{\max}(L)=\lfloor E(I(L))/D\rfloor,\qquad
\operatorname{RemMass}_L(K)=S_+(I(L)\setminus I(K)).
```

**Imported zero and descent dictionary: SH-A/B/C/G, DC-OAC.** The parent
has positive integral states and a finite legal ideal. The mechanical
profile is not a full zero. For legal $K\le L$, exact neutral descent is

```math
0<K<L,\quad K\in\mathcal Z_{u,z}
\iff
0<K<L,\quad\operatorname{RemMass}_L(K)=mD
\quad\text{for some }1\le m\le m_{\max}(L).
```

It equivalently requires an attained nonzero legal dyadic source in the
integer transfer image (SH.G3–G5). An arbitrary integral source or an admitted
integer multiplier does not supply that attained source. Proper ideal descent
increases the canonical root: $x_K=x_L+4m$.

**MCC target.** Prove that every exposed full zero has such a child.
By TRA-S120.1, a counterexample is exactly an exposed inclusion-minimal zero:

```math
L\in\mathcal Z_{u,z},\quad E(I(L))\ge D,\qquad
\{J\in\mathcal Z_{u,z}:J\le L\}=\{L\}.
```

Assuming this counterexample does not require ER. Conversely, choosing a
minimal zero below an arbitrary exposed zero does not by itself preserve
exposure: that minimum could be no-wrap.

**Full-row exclusion target.** A nonempty zero set has a minimal member.
Independent exclusion of every no-wrap zero, together with MCC, makes this
impossible (DC-OAC's OAC-R6; TRA-S120.2). ER is available only on its proved
row classes. For example, DC-OAC-FULL's OAC-R19.12 licenses it when

```math
\widetilde{\mathcal E}^{\mathrm S}_{933}(n,u)\ge D,
\quad\text{in particular when}\quad
n-u\log_2 3\le\log_2(1+933/36),
```

with that result's cycle-facing support and verified-basin imports. No
all-row ER conclusion is used below.

## 2. Exact candidate sequence and its unresolved existence step

Fix an exposed full zero, so $m_{\max}(L)\ge1$. For a candidate
$1\le m\le m_{\max}(L)$, use the actual forced response

```math
f_0=4m,\qquad k_t=\nu_2(x_t+f_t),\qquad
f_{t+1}=\frac{3f_t+2^{k_t}-1}{2^{g_t(L)+1}}.
```

The following are imported proof steps, not existence assertions.

| Step | Established implication | Remaining hypothesis |
|---|---|---|
| RR-R18: local survival | Integral responses and $0\le k_t\le L_t$ through all $u$ steps produce legal $K_t=L_t-k_t$, $K_u=0$, with $\operatorname{RemMass}_L(K)-mD=2^{n-2}(f_u-f_0)$. | A bounded candidate surviving those steps. The terminal anchor is separate. |
| RR-R19: translated completion interval | For a fixed reachable prefix, the legal completion extrema give exact mass bounds; the final four-column width is $<(119/128)2^{n-2}$. Full survival and target admission into this interval force closing. | A reachable prefix, admitted target, and continued actual survival. Interval admission alone does not imply the last premise. |
| RR-R22: exact four-column decoder | After $u-4$ surviving steps, global reachability identities determine the tail target. Four valuation/subtraction steps decide membership in its legal spectrum of coefficients $27,9,3,1$. Successful extraction gives a proper neutral child. | Some bounded candidate reaches a target with all four legal extractions. A local residual example without the global prefix identities is insufficient. |
| RR-R20: anchored survivor spectrum | $\operatorname{Surv}_b(L)$ is the disjoint union of bounded residue classes of legal children, with modulus $2^{n-2+b}$. | Occupancy of those classes in the bounded interval is not supplied. |
| RR-R21: terminal matching | $\operatorname{Surv}_{\operatorname{CloseBits}(u)}(L)=\operatorname{NeuMult}(L)$, where $\operatorname{CloseBits}(u)=\max\{1,\lceil\log_2(u/3)\rceil\}$. | A survivor persisting through that matching length. |

**Exact logical boundary.** Initial anchored occupancy plus persistence through
all remaining dyadic matching levels is equivalent to neutral-child existence
(RR-R21.7). The combined obligation is MCC on exposed zero parents; it has
not been weakened by this factorization. Under minimality its final survivor
set is empty. No earlier survivor set is thereby proved nonempty.

**Retained exclusions of shortcuts.** RR-R17 rules out global sufficient
mass corridors on the cycle-facing support range. Its exact origin-interval
isolation test fails for $[0,E]$ and $[0,S_+]$ at spacing $2^{n-2}$ once
$\sigma\ge33$, and at spacing $2^{n-1}$ once $\sigma\ge97$.
This does not rule out a translated completion interval or spacing $2^n$.
RR-R20 excludes repairing a failed lift by changing the multiplier while
retaining the same child when $m_{\max}<2^{n-1}$.
The DC support floor gives $\sigma\ge1867$ for the hypothetical nontrivial
positive cycle; hence $u>1024$, and RR-R21.6, including its CC-R11 import,
gives $m_{\max}<2^{n-2}/3$. Exposure remains a separate premise.

The remaining individual-candidate questions from sequence 01 are preserved:
whether globally reachable admitted targets avoid the first failed
four-column extraction, and whether at least one bounded candidate reaches
a successful target. Eliminating only the last residual obstruction would
not settle the earlier failures or candidate existence.

## 3. What complete candidate failure says about the canonical head

For the same exposed parent use the RR-R23/R24 operators
$\operatorname{DescPref}_L(b)$, $\operatorname{PrefCnt}_L(b)$,
$\operatorname{EarlyBot}_L(b)$, $\operatorname{FirstShift}(L)$,
$\operatorname{HeadDepth}(L)=2+\lfloor\log_2m_{\max}(L)\rfloor$ and
$\operatorname{QueryFloor}(L)=\operatorname{HeadDepth}(L)-1$.

**Imported RR-R23.** Descendant prefixes satisfy the exact corridor

```math
\left\lceil\frac{Nu}{n}\right\rceil
\le |P[0:N]|_1\le |w(L)[0:N]|_1\quad(0\le N\le b).
```

For $2\le b\le n$, every such prefix is occupied by an ordinary bounded
trial whenever $2^{b-2}\le m_{\max}(L)$, and
$\operatorname{PrefCnt}_L(b)\ge2^{\operatorname{EarlyBot}_L(b)}$.
This is initial parity-prefix occupancy, not membership in
$\operatorname{Surv}_b(L)$, which additionally requires a surviving full
period and terminal agreement.

**Imported RR-R24.** On an exposed minimal zero, a complete rejection tree
exists in the specified next-bit model. Its costs count occupied unary
nodes as well as branching nodes; paths cannot be contracted or merged.
Every such tree obeys

```math
\operatorname{QueryCost}\ge
\sum_{b=2}^{\operatorname{HeadDepth}(L)}\operatorname{PrefCnt}_L(b)
\ge\operatorname{QueryFloor}(L),
```

and the minimum equals $\operatorname{QueryFloor}(L)$ exactly when
$\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L)$.

| Exact branch | Imported payload | Remaining exclusion obligation |
|---|---|---|
| First shift is after $\operatorname{HeadDepth}(L)$; the RR-R24 root fiber is empty. | All first disagreements are fatal; the forced mechanical entrance residue and strict root margin exclude a full zero. | This parent class is conditionally excluded by RR-R24.7. No universal firing claim. |
| First shift is after $\operatorname{HeadDepth}(L)$; that arithmetic fiber is nonempty. | Optimal valuation-class prefix cover; a positive integer root must lie in $\operatorname{RootFib}(L)$. | Exclude full-zero legal realization inside that fiber, or retain this class as unresolved. A nonempty fiber does not realize a zero. |
| First shift is at or before $\operatorname{HeadDepth}(L)$. | Minimum query cost is strictly larger than $\operatorname{QueryFloor}(L)$; exact short-prefix counts and legal off-spine prefixes survive. | Prove persistence or a zero-specific contradiction. A larger failure tree is not itself a contradiction. |

The root-fiber test uses $h=\operatorname{HeadDepth}(L)+1$,
$e=\operatorname{ent}(w(0)[0:h])$ and

```math
\operatorname{RootFib}(L)
=\{e+k2^h:k\in\mathbb Z_{\ge0},\ e+k2^h+4m_{\max}(L)<m_{\mathrm{mech}}\}.
```

It is empty exactly when $e+4m_{\max}(L)\ge m_{\mathrm{mech}}$.
The scalar first-shift condition as a no-neutral-child certificate is already
RR-R14.3. The new cost characterization does not show that every minimal zero
has that condition.

**Imported RR-R25 scope limit.** Actual positive rational cap parents on
the upper-convergent rows have optimal logarithmic prefix covers,
$m_{\max}=\Omega(u^2)$, support $u-O(\log u)$, and height, rise and
bottom count $z-O(\log u)$. Their phase is nonzero. The polynomial bound
used in their construction retains TRA-S100's logarithmic-form import.
Thus inexpensive compatible failures do not imply small global geometry
in that rational relaxation. No MCC counterexample or limitation on
zero-specific analytic arguments follows.

## 4. Conditional joint inventory after an anchored population is supplied

Now assume the exposed minimal-zero hypothesis from section 1. To invoke
RR-R26/R27, one must additionally supply $2\le b<n$, a length-$b$ prefix
$P$, and a nonempty population

```math
\mathscr M\subseteq\{m\in\operatorname{Surv}_b(L):
x_0+4m\equiv\operatorname{ent}(P)\pmod{2^b}\}.
```

Retain their definitions: $\mathscr C_P$ is the full integer cylinder
in $x_0<x<m_{\mathrm{mech}}$; $\mathscr O_P$ is its parent-orbit subset;
$C_P=|\mathscr C_P|$, $N_P=|\mathscr O_P|$;
$\operatorname{Starts}(\mathscr M)=\{y_m=x_0+4m:m\in\mathscr M\}$;
$y_m^+=T^n(y_m)$; and
$\operatorname{MassSpan}_L(\mathscr M)$ is the range of attained
$\operatorname{RemMass}_L(K_m)$ over this population.

**Imported RR-R26.3–R26.5.** Starts are disjoint from the whole parent
orbit, both starts and endpoints lie in $\mathscr C_P$, and
$N_P+|\mathscr M|\le C_P$. If

```math
\operatorname{MassSpan}_L(\mathscr M)
<2^{n-2+b}(1+\Lambda_{n,u}^{-1}),
```

then some endpoint lands on the parent, occupies a slot outside both
recorded populations, or closes to its own start and supplies a neutral
child. Minimality excludes only the last alternative.

| Exact branch under minimality | Preserved mathematical payload | Remaining obligation or terminal conditional conclusion |
|---|---|---|
| No nonempty $\mathscr M$ is supplied. | The exact empty or unproved anchored-survivor set; initial corridor occupancy remains a different statement. | The inventory theorem has no input. Establish an appropriate anchored population or complete an individual-candidate argument from section 2. |
| Some endpoint lands on the parent. | For a parent state $X_j=x_0+4r$ in the cylinder, $\operatorname{RemMass}_L(K_m)=2^nr-3^um$ and $r\equiv m\pmod{2^{b-2}}$. | Exclude attainment of these exact legal mass targets on the intended zero class, or retain the landing class. Start disjointness does not settle endpoint landing. |
| No landing, and the strict source-span bound holds. | RR-R26.6 forces an endpoint outside both populations and $N_P+|\mathscr M|\le C_P-1$. | This is a strict inventory bound. An independently proved saturation condition would contradict it; saturation is not supplied by exposure or survivor occupancy. |
| No landing, source-span bound fails, and $N_P+|\mathscr M|=C_P$. | RR-R27 supplies an actual periodic chain of distinct starts and a least-period multiplied-row integer cycle, detailed below. | Retain the cross-row compatibility condition. It is not a neutral child or a contradiction under current imports. |
| No landing, source-span bound fails, and $N_P+|\mathscr M|<C_P$. | Capacity slack, actual endpoint locations and the large source span remain. An observed endpoint outside both populations is an additional exact vacancy witness. | Neither saturation nor forward invariance follows. A closure argument must control these incidence alternatives or derive a contradiction without them. |

**Imported landing refinement: RR-R28.** If a supplied survivor has
$K_m\ne0$ and lands at parent physical phase $j$, its endpoint identifies
another bounded multiplier

```math
\widehat m=\frac{y_m^+-x_0}{4}
=\frac{3^um+\operatorname{RemMass}_L(K_m)}{2^n}
\in[1,m_{\max}(L)]_{\mathbb Z},\qquad
\widehat m\equiv m\pmod{2^{b-2}}.
```

That candidate is different from $m$ and first fails the descendant corridor
at a length $b<N\le n-j<n$. Thus a nonempty-child landing must use a
bounded failed candidate in the same matching class. No injection from
landing trials to failed candidates is established, and this consequence
also has a rational version with explicit trajectory hypotheses. It does
not exclude landings. The empty-child case is separate: the same argument
does not place its landing multiplier in the exposure-bounded interval.

The row-only sufficient span condition
$2^b(1+\Lambda_{n,u}^{-1})\ge u/3$ follows from RR-R21's total-mass
ceiling (RR-R26.8). It gains at most one matching bit over the individual
uniform closing threshold and retains the population and incidence debts.
It does not guarantee a qualifying integer $b$ before individual closing.

**Imported multiplied-row payload: RR-R27.** Saturation plus no landing
makes $T^n$ a self-map of the actual finite start set. This is the precise
place where forward invariance is justified. Minimality removes its fixed
points, so it has a cycle of some $2\le d\le|\mathscr M|$. Its
concatenated legal words give

```math
(n',u',z')=(dn,du,dz),\qquad
D'=2^{dn}-3^{du},\qquad D'\mid\rho(W),
```

with least word and state period $dn$. The reduced minimum
$J_t=\min_sK_{m_s,t}$ is legal, $J<L$, and $D\nmid\rho(w(J))$.
Necessarily

```math
\operatorname{MassSpan}_L(\mathscr M)
\ge2^{n-2+b}(1+\Lambda_{n,u}^{-1}),\qquad
2^b(1+\Lambda_{n,u}^{-1})<u/3.
```

The multiplied row is noncoprime, with gcd $d$; the original parent row is
unchanged. Minimality was only within the original legal ideal order.
Neither a smaller cycle nor a proper zero child has been constructed.
The nonzero reduced minimum does not contradict full-$D'$ integrality.

## 5. Distinct remaining proof debts

The assembly establishes conditional closing, conditional class exclusions
and scoped method limits. It leaves the following separate obligations:

1. **No-wrap exclusion for full-row closure.** Extend ER only through an
   independent theorem on the remaining rows. This is unnecessary when the
   immediate target is MCC for an already exposed parent.
2. **Existence and persistence.** Produce an attained legal neutral source,
   a successful globally reachable four-column target, or a survivor through
   $\operatorname{CloseBits}(u)$. Initial anchored occupancy and all
   subsequent persistence together are an equivalent formulation of MCC,
   not an independently weaker sufficient claim.
3. **The cheap-prefix zero class.** Exclude full-zero realizations with
   $\operatorname{FirstShift}(L)>\operatorname{HeadDepth}(L)$ in the
   remaining nonempty root fibers. Excluding that class alone leaves all
   more expensive failure covers.
4. **Inventory incidence.** For a supplied earlier anchored population,
   control the exact parent-landing targets and capacity/vacancy alternative.
   A useful sufficient closing package is saturation, no landing and strict
   source span; none of those incidence hypotheses is implied by exposure.
5. **The multiplied-row compatibility class.** If the saturated nonlanding
   population survives at large span, decide compatibility of the complete
   original-parent and trial-cycle data, including the nonzero reduced
   minimum. The necessary bit and mass inequalities do not realize that
   class and do not exclude it.

Only a proof covering every exposed minimal-zero branch settles MCC in the
stated domain. Combined with independently licensed ER, it would exclude
all full zeros on those rows. No promoted statement in this sequence supplies
that coverage, and no numerical evidence is used as a proof premise.

The source returns, local landing refinement and finite supporting probes
are recorded in the [DC work ledger](../work/DC-work-01.md), Entries 10–14.
