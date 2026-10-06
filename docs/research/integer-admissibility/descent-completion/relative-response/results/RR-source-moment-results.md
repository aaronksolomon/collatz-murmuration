# RR-R44 — complementary whole-fiber source-moment separation

Date: 2026-09-24. Status: Proved analytic results after independent REX1 mathematical review; placement under the maintainer-authorized CR03 integration. No worldwide novelty certification.

This file follows the [results standard](../../../../results-file-standard.md). [Independent verification and attribution](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md).

## Result and attribution

**Bound Result. Status: Proved.** Against [the same frozen CR03-R0](RR-saturated-carrier-model.md), the common supported-mean/histogram law of [GC-R13](../../../direct-exclusion/geometric-complexity/results/GC-supported-moment-results.md) rejects every source at selected old-feasible record/root pairs. Two independently developed constructions are retained as ONE collective mechanism: TIGR1's height-two upper-moment/exhausted-level family and RABT1's height-three lower-moment singleton-fiber family. CFOX1's earlier three-source cancellation is credited as the constructive precedent. No second arithmetic generation is required by either separator.

## RR-R44 — complementary whole-fiber source-moment separation

**Status: Proved.** The domains and comparison restrictions below are part of the conclusion.

## Common context and exact comparison

The comparator is **CR03-R0**, precisely [RABT1 Entry2, R0.1–R0.8](../../../coordination/rounds/cr03/2026-09-24-cr03-RABT1-01-work.md), frozen blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. It includes the full original common carrier, exact SAME all-rise legal-source hull, every original-anchor predecessor convex-support cut, and ONE generation of successor source equality with its joint rise/count screens. It does NOT condition the supporting legal profiles on a predicted height merely because the mixed source equals its dyadic value.

Use its positive coprime domain and notation:

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,\quad
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad \omega_t=2^{m_t}3^{u-1-t}.
\tag{RR-R44.aux1}
```

Locally put $A_3=3^u$, $B_2=2^n$, $\delta=D/A_3$, $d_h=2^{-h}$. For a legal bridge $L$, $z(L)=2^{-L}$ and $r(L)=D^{-1}\sum_t\omega_t z(L)_t$. A common mixed source has $v=\operatorname{Green}(y)$ and $2^{1+a_t}v_{t+1}-3v_t=y_t$.

Imported mathematics: [GC-R10–R11](../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md), [DX-R24–R25](../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md), [RR-CAR](RR-common-carrier-model.md), [RR-R40–R42](RR-common-carrier-results.md). The integer edge, CRT and Green identities are not new arithmetic. [CFOX1 Entry2](../../../coordination/rounds/cr03/2026-09-24-cr03-CFOX1-01-work.md), inspected blob `63effdc734dcf1a3f3696b35d1fe054385c8796c`, supplied a related THREE-source prefix-moment cancellation on a different height-one carrier. The construction below uses height two and preserves the entire finite head source, while its failure uses the generation ALREADY imposed by R0.

The CS tags below are exported into the RR-R44 namespace. The two certificate coordinates are not independent obstruction counts.

## CS1 — an exhausted-level rule on the same mean/source witness

**Bound Result.** **Status: proved analytically; REX1-reviewed.** Fix one current-model source y and its anchored tuple. At every phase let $\mathcal H_t$ be the exact geometric height projection. Let $F_t\subseteq\mathcal H_t$ impose the inherited predecessor supports and predicted successor singletons on that tuple, intersecting all requirements at a repeated position BEFORE convexification.

Every genuine matching zero supplies a nonnegative array $\pi_{t,h}$ such that

```math
\sum_h\pi_{t,h}=1,\qquad
\sum_h2^{-h}\pi_{t,h}=y_t,\qquad
\sum_t\pi_{t,h}=c_h,\qquad
\pi_{t,h}=0\quad(h\notin F_t).
\tag{RR-R44.L.1}
```

This is M1's supported marginal lift; it is a sound outer condition, not a claim of full legal realization. Suppose distinct phases in S are forced to height h and $|S|=c_h$. At any other phase t with geometric support $\{h,b\}$, $b\ne h$, (RR-R44.L.1) necessarily gives

```math
y_t=2^{-b}.
\tag{RR-R44.L.2}
```

More generally, at disjoint such two-height phases t, their forced amount of height h is

```math
p_t=\frac{y_t-2^{-b_t}}{2^{-h}-2^{-b_t}},\qquad
|S|+\sum_t p_t\le c_h.
\tag{RR-R44.L.3}
```

**Proof.** A singleton support gives $\pi_{s,h}=1$. The height-h column sum therefore leaves exactly $c_h-|S|$ for every other phase together. The row-mean and row-sum equations determine the displayed $p_t$ on a two-height support. Sum those nonnegative demands over distinct phases. If S exhausts the column, every p_t vanishes. No state or position is charged twice; every support and mean refers to the SAME y and tuple.

**Discussion.** This is a level-indicator-cost instance of M1's finite convex dual. Standard column conservation is not a new theorem in isolation. The nonredundancy is proved in CS2 against a fully feasible common all-rise seed. Ordinary support/count feasibility, even using genuine legal allocations, omits the source-mean equations and does not imply this conclusion.

## CS2 — a parameterized full-seed witness rejected by collective support

### Fixed finite head, suffix and separation constant

Set

```math
P=111110100101111101,\quad |P|=18,\quad |P|_1=13,\quad
\rho(P)=3325043,\quad \operatorname{ent}(P)=216863,
\qquad V=11010,\quad |V|=5,\quad |V|_1=3,\quad\rho(V)=23.
\tag{RR-R44.A.1}
```

The compatible root progression is

```math
x\equiv216863\pmod{2^{18}},\qquad x\equiv10\pmod{81},
\quad\Longleftrightarrow\quad
x\equiv3100447\pmod Q,\qquad Q=21233664=2^{18}\cdot81.
\tag{RR-R44.A.2}
```

Define the finite affine states of the concatenated path VP by beginning at $Z=(32x-23)/27$ and applying its 23 prescribed branches. Write them as $A_i x+B_i$, including both ends. All $A_i>0$, and distinct indices have distinct slopes: their ratio is $3^q/2^d$ for a nonempty segment, which cannot be one. Thus the finite constant

```math
X_*:=1+\left\lceil\max\left(0,
\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right)\right\rceil
\tag{RR-R44.A.3}
```

is well-defined, independent of the row. For $x>X_*$ the path states are positive and pairwise distinct. This definition is sufficient for the proof; the exact bounded audit evaluates $X_*=20$. No finite-row search is a premise of the argument.

**Bound Result.** **Status: proved under the explicit row gate; REX1-reviewed.** Assume

```math
u\ge24,\qquad \frac{19}{12}<\frac nu<\frac85,\qquad
0<\delta\le\frac9{1024Q},\qquad
\frac{u}{24\delta}>X_*.
\tag{RR-R44.A.4}
```

There is an all-rise record theta with $g=1$, $H=2$, $R=4$, ten original anchors, four observed rises and **exactly seven** legal completions, and there is an integer $x\in J_\theta$ such that

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\ne\varnothing,
\qquad
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\cap\Phi_{\mathrm{mean/support}}=\varnothing.
\tag{RR-R44.A.5}
```

Here $\Phi_{\mathrm{mean/support}}$ is precisely existence of (RR-R44.L.1), using the already imposed one-generation neighbor requirements. No second arithmetic generation, new observed factor, exact-profile floor or changed root window is used.

The construction is available along infinitely many sufficiently far positive upper continued-fraction approximants to $\log_2 3$: these are coprime and satisfy $\delta\to0$, $u\to\infty$, eventually meeting the fixed gate. This is the same standard approximant property used in RR-R40–R42, not an assumption of prime determinants or positive integer cycles.

### Proof 1 — the exact seven-profile saturated geometry

Take

```math
O=\{1,3,8,10\},\quad
A=\{0,1,2,3,4,8,9,10,11,u-1\},\quad
(h_t)_{t\in A}=(0,0,1,1,2,0,1,1,2,0),
\quad(c_0,c_1,c_2)=(9,5,u-14).
\tag{RR-R44.A.6}
```

The policy is $\ell=2$, $K=11$, $M=4$ and all recorded factors are 11. The slope strip gives $a_1=a_3=a_8=a_{10}=1$. The only nonempty hidden corridors are 5,6,7 between anchored heights2 and0, and 12,...,u-2 between anchored heights2 and0. All other consecutive anchors have adjacent edges. The anchors consume counts (4,4,2), leaving (5,1,u-16).

The first corridor is a nonincreasing triple with at most one height-one entry. Its possibilities are exactly

```math
000,\quad200,\quad220,\quad222,\quad100,\quad210,\quad221.
\tag{RR-R44.A.7}
```

Each leaves nonnegative complementary counts for u>=24. Placing those counts in nonincreasing order in the second corridor gives one legal completion. All hidden edges are nonincreasing; exactly the four declared increases remain, with total rise4. The observed next-odd caps follow from these legal edges. Conversely, saturation and the histogram force precisely this list and its complements. Thus the carrier is genuinely nonempty and nonreconstructing but small: it has seven, not exponentially many, completions.

Let $L^{(a)}$, a=0,1,2, denote the completion with first triple (a,0,0), and $z_a=2^{-L^{(a)}}$. In particular $L^{(1)}$ is the only completion with $L_5=1$. Its tail has height2 from12 through u-5 and height0 afterwards. For a=0 the tail has height2 through u-5, height1 at u-4, then height0. For a=2 it has height2 through u-6, height1 at u-5, then height0. All unspecified fixed head/anchor entries are as in (RR-R44.A.6).

### Proof 2 — a same-rise source interval preserving the head

Set $z_*=(z_0+2z_2)/3$. The identity $\tfrac13+\tfrac23\cdot\tfrac14=\tfrac12$ makes $(z_*)_5=(z_1)_5=1/2$. Everywhere else the sources agree except

```math
z_*-z_1=\frac16 e_{u-5}-\frac16 e_{u-4}.
\tag{RR-R44.A.8}
```

The mechanical positions there are $m_{u-5}=n-8$, $m_{u-4}=n-7$, so the corresponding weights are $81B_2/256$ and $54B_2/256$. Hence, with $r_a=\operatorname{Green}(z_a)_0$ and $r_*=\operatorname{Green}(z_*)_0$,

```math
r_*-r_1=\frac{9B_2}{512D}
=\frac{9(1+\delta)}{512\delta}>2Q.
\tag{RR-R44.A.9}
```

Every source coordinate of $z_1$ is at least1/4; every mechanical weight is strictly greater than $A_3/6$. Thus $r_1\ge m_{\mathrm{mech}}/4>u/(24\delta)>X_*$. Choose without a census

```math
x=3100447+Q\left(\left\lfloor\frac{r_1-3100447}{Q}\right\rfloor+1\right),
\quad \tau=\frac{x-r_1}{r_*-r_1}\in(0,1),
\quad y=(1-\tau)z_1+\frac\tau3z_0+\frac{2\tau}3z_2.
\tag{RR-R44.A.10}
```

This y belongs to the exact SAME all-rise legal-source hull, has root x, and agrees with z1 throughout the finite head and the terminal suffix. All three supporting profiles have the identical entire record. Each support root lies in the actual attained PS g=1 hull; so does their mixture. The CRT implies x=3 mod4 and x=1 mod3, exactly the boundary pins. Consequently x belongs to the UNCHANGED J_theta, rather than a substituted convenient candidate set.

### Proof 3 — actual integer anchors and EVERY original neighbor clause

The physical odd positions of $L^{(1)}$ through phase12 are

```math
0,1,2,3,4,6,9,11,12,13,14,15,17.
\tag{RR-R44.A.11}
```

They give P in (RR-R44.A.1). Since the mixed head source is exactly z1 there, the Green recurrence from v0=x produces precisely the actual finite-head states when scaled by those same heights. The CRT entrance condition makes P the actual parity block. The suffix V has entrance $(32x-23)/27$, which is an odd unit because x=10 mod81; its exact affine transfer returns x. The three terminal heights are all zero in the supporting profiles, and the Green recurrence gives these SAME suffix states, not independently chosen endpoints.

All finite VP states are positive/distinct by x>X_*. Starting from its unit entrance, both shortcut branches preserve being prime to three. The original head anchors occur at physical times 0,1,2,3,4,12,13,14,15; the terminal anchor is time -2. Their states are positive odd units and pairwise distinct. The four observed two-step endpoints are physical times3,5,14,16, hence distinct. The OddNext images of ALL original anchors are physical times1,2,3,4,6,13,14,15,17,0, also distinct. This checks the complete old common tuple rather than separate marginal choices.

All original predecessor phases are in this same prepared head/suffix and have heights common to all three supporting profiles. Their actual unit edges therefore pass the full DX-R24 predecessor support tests. The only new successor positions are5 and12. At phase4, a4=0 and the head gives exponent2, predicting height1 at5. At phase11, a11=1 and exponent2 predicts height2 at12. The mixed source satisfies y5=1/2 and y12=1/4. Predicted counts consume one residual height-one and one residual height-two entry, within (5,1,u-16). The merged anchors and rise/mechanical-cap screens have the genuine L1 as a geometric witness. No new successor becomes a second-generation test base.

### Proof 4 — all recorded scalar gates

The metadata is sigma=u-9, H=2, R=4, with $H\le R\le\min(\sigma,z-1)$. In every support profile, each of its sigma occupied coordinates reduces the source from1 to at most1/2. Since every mechanical weight exceeds $A_3/6$, both the support roots and their mixture obey

```math
m_{\mathrm{mech}}-x>\frac{u-9}{12\delta}
\ge\frac4{9\delta}.
\tag{RR-R44.A.12}
```

This is the exact required strict root-loss gate; u>=24 is more than sufficient for the second inequality. The zero-height entropy gate has $R/c_0=4/9\ge1/3$, so its right side is $(2\ell_0+1)3^{\ell_0}\ge9=c_0$ whenever applicable. All observed factors equal11; a subset with distinct prefixes at either licensed length has only one member, so its selected-start gate holds. Exact source-hull membership already gives every signed/capped legal-source inequality. The actual integer tuple supplies all applicable inherited transport, inventory and repair consequences. Therefore y is a witness of EVERY CR03-R0 clause, proving the nonemptiness half of RR-R44.A.5.

### Proof 5 — all-source rejection by a single shared height budget

For ANY seed witness y' at this theta,x, its initial anchored sources at phases0 through4 are fixed. Its phase4 state is consequently the same affine function $x_4=(81x+65)/16$. The CRT implies x=31 mod128, so x4=1 mod8 and $\nu_2(3x_4+1)=2$. The already imposed successor rule therefore predicts height1 at5 for every such y', not merely for the constructed segment. Hence $F_5=\{1\}$ and $y'_5=1/2$.

The four anchored height-one positions and phase5 exhaust c1=5. But the exact geometric support at phase u-4 is $\{0,1\}$: the second corridor can contain at most u-16 height-two entries, so its last possible height-two position is u-5. Only the first triple000 leaves a height-one entry at u-4. By CS1, compatibility with the SAME supported histogram therefore requires

```math
y'_{u-4}=1.
\tag{RR-R44.A.13}
```

Take any legal-source representation of y' by the seven actual completions. Let w000 and w100 be its weights on first triples000 and100. Directly from (RR-R44.A.7),

```math
y'_5=\frac14+\frac34w_{000}+\frac14w_{100},\qquad
 y'_{u-4}=1-\frac12w_{000}.
\tag{RR-R44.A.14}
```

The first mean equal to1/2 gives $3w_{000}+w_{100}=1$. The second mean equal to1 gives w000=0, hence w100=1. Thus y'=z1 and its root is r1, contrary to x>r1. This proves the EMPTY intersection in RR-R44.A.5 for ALL common source/state witnesses at the chosen root.

The directly displayed witness has $w_{000}=\tau/3$, so its strict level-one deficit is exactly

```math
4+1+2(1-y_{u-4})-c_1=\frac\tau3>0.
\tag{RR-R44.A.15}
```

More generally every y' at this root has w000>0 and the same indicator-cost expression is w000. Therefore the cut is not just removal of one interpolation.

**Discussion.** Ordinary discrete neighbor-height allocation is FEASIBLE: L1 satisfies all original predecessor supports and predicted successor heights of the exhibited anchored tuple, with the exact rise/histogram. Its Green root, however, is r1 rather than x. Conversely the exhibited y has the right root and passes the existing mixed source equalities. CS1 prevents these two separate feasible witnesses from being substituted for ONE mean/support allocation. This is the genuinely joint incompatibility; no new local modular table is involved. Conditioning the entire legal-source hull on L5=1 also proves rejection, but CS1 supplies the much smaller scalar common-column certificate.

## CS3 — the lower-convex-moment boundary and its upper-moment repair

**Bound Result.** **Status: proved for the displayed full-seed witness; REX1-reviewed.** Let f be ANY real convex function on [1/4,1], and in M1 use height costs $\alpha_h=f(2^{-h})$. At the constructed y, adding all the original state-dependent supports changes NONE of the lower-envelope minima at filtered positions. Consequently the corresponding LOWER-moment inequality remains satisfied:

```math
\sum_t G_{t,\alpha}^{F}(y_t)
=\sum_t G_{t,\alpha}^{\mathcal H}(y_t)
\le\sum_hc_h f(2^{-h}).
\tag{RR-R44.C.1}
```

**Proof.** At every filtered coordinate the constructed mean is a geometrically allowed dyadic value which also belongs to the retained support. This includes the interior mean1/2 at5. Jensen gives a row minimum at least f(y_t); the singleton distribution at that allowed value attains it both before and after filtering. Unfiltered row minima are unchanged. A legal-source decomposition of y gives the original global moment inequality using its exact common histogram. This proves (RR-R44.C.1).

In particular the LOWER quadratic certificate M2 and convex power-cost variants have zero extra filtering demand on this witness. The successful height-one indicator has values (0,1,0) at heights(0,1,2); it is NOT convex as a function of the dyadic source. This does NOT rule out upper-moment certificates, two-sided moments or arbitrary height costs.

**Exact upper-quadratic equivalent.** On the three dyadic values d=1,1/2,1/4,

```math
\mathbf1_{h=1}=-8d^2+10d-2.
\tag{RR-R44.C.2}
```

Let $U_t(y_t)$ be the MAXIMUM expected squared source over supported probability rows with mean y_t. The indicator lower envelope is therefore $G_{t,\mathbf1_{h=1}}(y_t)=-8U_t(y_t)+10y_t-2$. Exact original-histogram hull membership fixes $\sum_t y_t=\sum_hc_h2^{-h}$. Consequently the same successful count cut is equivalent to

```math
\sum_t U_t(y_t)\ge\sum_hc_h4^{-h}.
\tag{RR-R44.C.3}
```

For the constructed witness, the only nonzero height-one lower costs are the four anchored entries, phase5 and the forced probability tau/3 at u-4. Thus its left side in (RR-R44.C.3) is BELOW the right side by exactly tau/24. A fully supported histogram needs the fixed second moment, but forcing the interior source at5 leaves insufficient MAXIMUM second moment elsewhere. The lower quadratic test misses this; the upper quadratic test detects it. Equation (RR-R44.C.2) is a change of certificate coordinates, not a second independent obstruction or a new result count.

**Discussion.** This is a scoped boundary of the one-sided convex-cost formulation, not a claim that every moment or analytic certificate fails. M1 permits arbitrary height costs and DOES reject. RABT1's parallel narrow-corridor absorption theorem and M3 concern an even stronger absorption on adjacent-level corridors; our family has a two-level drop and lies outside that domain. The two independent narrow-domain deductions should be integrated once, with attribution, not counted as separate discoveries.

## Coverage, information, and inherited global exclusion

The construction fixes g=1,H=2,R=4, |A|=10, |O|=4, neighbor depth one and a seven-completion legal carrier. Its two hidden lengths are3 and u-13. The current model's observation policy is unchanged; the prepared finite head/suffix are used to CERTIFY the witness, not inserted as extra record observations. Three source coordinates vary among the three selected support vertices; the mixed source interval itself differs from z1 at exactly two late positions. A complete supporting count table still determines a complete bridge.

This proves nonredundancy against the literal frozen comparator. It does NOT give a survivor of every repository theorem or a new asymptotic exclusion of low-rise cycles. Indeed, for H=2,R=4, the inherited DX-R1.2 with $2^b\ge12m_{\mathrm{mech}}+1/2$ already forces $n\le9b-3$ on a zero. DX-R18.7 gives b=O(log n), so sufficiently large rows in this low-complexity family were already excluded by that OMITTED whole-word test. Credit that old rejection explicitly. The current result identifies a new common-model incompatibility, not additional excluded cycle lengths.

Neither every zero's root/gap/height nor a growing-rise record is forced into this seven-profile construction. The all-rise selecting cover remains available, but its universal rejection implication is open. The general CS1/M1 support law applies to all strata, including wider/high-rise carriers; the present full-seed strictness proof only certifies its displayed slice. R=0 and noncoprime/signed transfer are not silently included in that slice. No neutral child, whole-row exclusion, infinite prime supply or universal complexity lower bound is claimed.


## Complementary height-three lower-moment construction

The local parameters, record, root class and mixture parameter are RESET for this second construction. None is transferred from the height-two family. The following WM construction is RABT1's complete source/tuple feasibility proof; the subsequent WF proof upgrades it to an entire singleton fractional fiber.

### 2.1 Row, record and three genuine legal profiles

Use core rows with

```math
u\ge28,\qquad \frac{19}{12}<\frac nu<\frac{27}{17},\qquad
\delta=\frac{D}{3^u}>0.
\tag{RR-R44B-DOM}
```

The later small-delta and finite-root thresholds are explicit below. Along sufficiently far upper continued-fraction approximants to log_2(3), these gates all hold. Delta here is a theorem-local ratio, not a new canonical parameter.

For k=0,1,2 define L^(k) as follows. Set L_0=L_1=L_(u-1)=0 and start with height one at every other phase. Replace heights at {4,5,12,13,19,20} by two and at {6,7,14,15,21,22} by three. In the ordered pair (16,17) give its first k positions height two; in (23,24) give its first 2-k positions height two. Leave all other heights at their base values.

Every profile has exactly

```math
O=\{1,3,5,11,13,18,20\},\quad R=7,\quad g=1,
\qquad(c_0,c_1,c_2,c_3)=(3,u-17,8,6),
\tag{RR-R44.aux2}
```
```math
A=\{0,1,2,3,4,5,6,11,12,13,14,18,19,20,21,u-1\},
\qquad (\ell,K,M)=(2,17,7),\qquad W_t=11\ (t\in O).
\tag{RR-R44B-REC}
```

**Proof of geometry.** The floor values through phase25 are constant throughout the slope strip. In particular a_t=1 at every listed rising edge. All other changes are nonpositive. Each profile is legal, the initial root and terminal height are canonical, and the listed histogram follows by counting: six fixed height-three phases, six fixed height-two phases plus two variable ones, and three zero phases. The observation-induced heights/caps follow from actual legal 11 factors. This is exactly the unaugmented R0 policy, not a separately chosen anchor set.

Let z_k=2^(-L^(k)), r_k=Green(z_k)_0 and omega_t=2^(m_t)3^(u-1-t). Put

```math
z_*=(2z_0+3z_2)/5,\qquad r_*=\operatorname{Green}(z_*)_0.
\tag{RR-R44B-MIX}
```

Relative to z_1, z_* differs only at phases16,17,23,24, by respectively

```math
(1/10,-3/20,3/20,-1/10).
\tag{RR-R44B-DIFF}
```

Here m_16=25, m_17=26, m_23=36, m_24=38. Therefore omega_17=(2/3)omega_16, omega_24=(4/3)omega_23, and

```math
\omega_{16}/10-3\omega_{17}/20=0,\qquad
r_*-r_1=\frac{\omega_{23}}{60D}
=\frac{2^{36}}{60\cdot3^{24}\delta}>0.
\tag{RR-R44B-WIDTH}
```

The FIRST pair cancels the complete prefix translation before anchor18. The second changes the root. This is CFOX1's moment-preserving construction principle on a different same-rise geometry, with the coefficients and resulting integer support gap derived here.

### 2.2 Prepare one compatible finite integer itinerary

Let P be the first32 physical bits of the reference profile L^(1). Its one positions are exactly

```math
0,1,2,3,4,5,6,8,11,13,14,16,17,18,19,20,23,25,27,28,29,30,31.
\tag{RR-R44B-P}
```

It ends with the odd bit at temporal phase22. Every original prefix anchor, every observed endpoint and every original-anchor odd successor except the terminal one lies in this prefix. The common terminal three-odd block is V=110010 (physical length6), because the last heights are one, one, zero and the last three odd exponents are one, three, two. Its numerator is31. Prepare the root class

```math
x\equiv\operatorname{ent}(P)\pmod{2^{32}},\qquad
x\equiv49\pmod{81},\qquad Q=2^{32}3^4.
\tag{RR-R44B-CRT}
```

These congruences have a unique class xi modulo Q. The suffix entrance B=(64x-31)/27 is integral, odd and prime to three: at x=49 mod81 it is115 mod192, hence one modulo three. Its exact endpoint equation forces the actual suffix parity word. The head congruence forces the actual prefix. Starting with this unit suffix entrance, all actual steps preserve being prime to three. Prefix11 and the suffix retain the original g=1 pins. In particular x=103 mod108, not the earlier deliberately rejected root31 or67 classes.

List the finitely many physical states along VP, counting the root seam once, as A_i x+B_i. They have positive slopes. Distinct physical times have unequal slopes because a nonempty intervening block has multiplier 3^q/2^d !=1. Thus the explicit finite threshold

```math
X_*=1+\max\left(0,\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right)
\tag{RR-R44B-THR}
```

makes all these states positive and distinct. No extra stochastic or cycle-existence premise is used.

Write c_*=2^36/(60*3^24). Impose delta<c_*/(2Q) and r_1>X_*. The latter eventually holds since every z_1 coordinate is at least1/8 and every mechanical weight is greater than3^u/6, giving r_1>u/(48delta). Define

```math
x=\xi+Q\left(\left\lfloor\frac{r_1-\xi}{Q}\right\rfloor+1\right),
\qquad \tau=\frac{x-r_1}{r_*-r_1}\in(0,1),
\qquad y=(1-\tau)z_1+\tau z_*.
\tag{RR-R44B-WIT}
```

The width exceeds2Q, so r_1<x<r_* and Green(y)_0=x. Positive coefficients on genuine same-record profiles prove membership of y in the EXACT saturated legal-source hull. Both endpoint roots lie in the actual PS stratum hull, so the root interval and CRT give x in the unchanged J_theta. Upper approximants give u to infinity and delta to zero, hence infinitely many rows meeting the stated thresholds; no prime-D supply or fixed basin cap is invoked.

### 2.3 All anchored states come from that SAME source

The exact mechanical recurrence implies, for any source v=Green(y),

```math
2^{m_t}v_t=3^t x+\sum_{i<t}2^{m_i}3^{t-1-i}y_i.
\tag{RR-R44B-PREFIX}
```

Before phase16, y equals the reference source. The weighted changes at16 and17 cancel by RR-R44B-WIDTH. Consequently all original anchors through phase14, and anchor18 and the subsequent original anchors through21, have exactly the states of the ACTUAL reference prefix started at x. The sources on intervening anchored arcs agree, so this statement is not an equality between independently chosen anchor marginals. The terminal anchor state is (4x-1)/3 by the common Green equation, exactly the prepared suffix state.

The only new original-anchor successor positions are7,15,22. All have source1/8 and height three in every supporting profile, and their predicted states are the prepared actual odd successors. Joint successor height/histogram/rise screens hold because all three legal profiles realize the same augmented heights. Other successors are already anchored.

Every predecessor source tested at an original anchor is fixed at its reference height EXCEPT phase17, just before anchor18. Prepared actual prefix/suffix states certify the inverse unit condition at all fixed predecessor positions. At phase17 a separate exact support check is needed and is supplied next. Both observed T² endpoints and all original-anchor OddNext images are distinct states from the finite VP itinerary. Thus all positivity, parity, unit, distinctness and actual-segment clauses use the same y and x_A.

### 2.4 The deliberately surviving predecessor support gap

The exact geometric projection at phase17 is

```math
\mathcal H_{17}=\{1,2,3\}.
\tag{RR-R44B-H}
```

Zero is unavailable because all c_0=3 zero entries are already used by anchors0,1,u-1; H=3 is the global maximum. Heights one and two occur among the three displayed profiles. To realize height three in the ORIGINAL geometric carrier, put heights(3,3,3) at hidden phases15,16,17; put (2,2,1,1) at hidden phases7,8,9,10; put height one at every hidden phase22 through u-2. Keep the original anchors. This allocates the same residual counts (three threes and two twos), is nonincreasing in every corridor, and retains the same R/histogram/observations. It proves the missing member three really is in the projection. This alternate profile need not satisfy the successor cuts, which are applied AFTER that geometric projection in R0.

In the prepared reference prefix the last two odd exponents before phase18 are both two. Therefore its integer state Y=x_18 is (9X_16+7)/16 for an integer reference X_16, and Y=1 mod9. Here h_18=1 and a_17=1. The predecessor exponent is j=1+h, so the ACTUAL R0 filter from the common integer anchor permits exactly

```math
F_{17}=\{1,3\},\qquad
\operatorname{conv}\{2^{-h}:h\in F_{17}\}=[1/8,1/2].
\tag{RR-R44B-F}
```

But the constructed source has

```math
y_{17}=\frac12-\frac3{20}\tau\in(7/20,1/2),
\tag{RR-R44B-MEAN}
```

so the seed's scalar predecessor support PASSES. It is not silently replaced by the hull of supporting profiles satisfying that filter.

All metadata gates also pass: sigma=u-3, H=3, R=7; every nonzero source position loses more than3^u/12 from the mechanical numerator, so root loss exceeds sigma/(12delta) and hence also R/(9delta) for u>=28. The zero-height count is c_0=3, making the recorded DX-R18.4 entropy bound automatic. The observed factors all equal11; a selected set with distinct same-length prefixes has size at most one, so its gate is automatic. Remaining DX transport/inventory consequences follow from the actual feasible common tuple. No global factor statistic omitted by R0 is falsely claimed imposed or passed.

**Status: Proved; conclusion:** every row satisfying the explicit thresholds has a witness

```math
y\in\mathscr R^{\mathrm{CR03-R0}}(\theta,x).
\tag{RR-R44B-SEED}
```

### 2.5 A strictly positive source-moment defect on that seed witness

Import GC-R13.M1/M2 exactly. For each position let G_t^0 be the lower quadratic envelope on the geometric support and G_t its counterpart after all original neighbor filters are intersected. The exact histogram budget is M_2(c)=sum_h c_h 4^(-h).

Every varying coordinate of y (16,17,23,24) mixes ONLY adjacent source values1/4 and1/2. Every other coordinate is fixed at a dyadic value. Hence the original supporting distribution attains each unfiltered row's lower envelope, and

```math
\sum_tG_t^0(y_t)=M_2(c),\qquad\operatorname{Slack}_2(y)=0.
\tag{RR-R44B-SLACK}
```

The ONLY filtered varying position is17. Its geometric support contains heights1,2,3 but its actual arithmetic support is {1,3}. On z in[1/4,1/2],

```math
G_{17}^0(z)=\tfrac34z-\tfrac18,\qquad
G_{17}(z)=\tfrac58z-\tfrac1{16},\qquad
G_{17}(z)-G_{17}^0(z)=\frac{1/2-z}{8}.
\tag{RR-R44.aux3}
```

All other filtered coordinates are fixed at an allowed dyadic value, so have zero extra charge. Substitute RR-R44B-MEAN:

```math
\boxed{\sum_tG_t(y_t)-M_2(c)=\frac{3\tau}{160}>0.}
\tag{RR-R44B-GAP}
```

Thus GC-R13.M2 rejects this full seed-feasible witness. The gap has no hidden separate source or independently optimized state. No extra neighbor generation is used; the improvement is the shared histogram/source-mean coupling missing from the separate scalar supports.

The reference profile L^(1) lies in the arithmetic-conditioned GEOMETRIC carrier at the same tuple x_A: its phase17 height is one, all other filtered heights match the prepared local integer edges, and its three newly predicted successor heights are three. Thus ordinary supported count allocation, including RABT1 C/D, is nonempty. It does NOT give the source mean y. In the common mean lift, original anchors and the three successor positions already exhaust ALL six height-three entries. The support {1,3} at17 cannot use any remaining height three, so it would have to assign height one surely, contradicting y_17<1/2. This gives a second direct proof of the incompatibility.

#### Whole-fiber strengthening: retained context

Retain ALL hypotheses and definitions RR-R44B-DOM–RR-R44B-WIT from the preceding construction: u>=28, 19/12<n/u<27/17, positive coprime row, delta=D/3^u, fixed R=7, g=1, histogram (3,u-17,8,6), exact original anchor/rise sets, the three legal profiles L^(0),L^(1),L^(2), their sources z_0,z_1,z_2, and z_*=(2z_0+3z_2)/5. The source root interval is (r_1,r_*), with r_i=Green(z_i)_0. Choose the SAME integer root x by RR-R44B-CRT/RR-R44B-WIT, and write tau=(x-r_1)/(r_*-r_1) in (0,1).

Let X_t^ref be the integer odd state at reference phase t in the finite actual prefix P from x. This is well defined through phase22 by the specified binary cylinder. At the terminal anchor use the actual suffix state (4x-1)/3. These are finite integer segments prepared by the common CRT, not an assumed whole reference cycle. The reference legal source itself has root r_1, generally not x; its affine PREFIX from x is used only to pin integer endpoints.

### 1. Every seed witness has the reference anchor tuple

**Bound Result.** **Status: proved .** For any source y in the COMPLETE CR03-R0 relation at this same theta,x, all its original anchored states equal the prepared reference states.

**Proof.** In any representation of y by same-record legal sources, the three zero-height entries are already at anchors0,1,u-1. Hence every hidden coordinate has height at least one and at most three, so

```math
1/8<=y_t<=1/2\qquad(t\notin A).
\tag{RR-R44D.1}
```

The anchor sources at phases0 through6 are fixed, so the exact mechanical Green recurrence starting at v_0=x pins their states to the reference prefix states. The only unfixed source entries between anchors6 and11 are7,8,9,10. Their contribution to the odd endpoint state is

```math
x_{11}=C_{6,11}(x_6)
 +\frac{2}{2^{17}}\bigl(27\,2^{11}y_7+9\,2^{12}y_8
 +3\,2^{14}y_9+2^{15}y_{10}\bigr),
\tag{RR-R44D.2}
```

where C is the fixed part from the pinned entrance and source at phase6. Its precise value cancels in endpoint comparisons. The entire interval allowed by (RR-R44D.1) has width

```math
\frac{2}{2^{17}}(27\,2^{11}+9\,2^{12}+3\,2^{14}+2^{15})\frac38
=\frac{255}{256}<1.
\tag{RR-R44D.3}
```

The reference prefix endpoint X_11^ref is an integer in this interval, because its reference source coordinates obey the same range. R0 requires x_11 to be an integer in that interval, so x_11=X_11^ref. This uses neither a full-word computation nor a uniqueness assumption about a legal completion.

The fixed sources at anchors11,12,13,14 then pin their states. Between anchors14 and18 the hidden coordinates are15,16,17, with floor values m_15=23,m_16=25,m_17=26,m_18=28 and endpoint height one. Their total endpoint interval width is

```math
\frac{2}{2^{28}}(9\,2^{23}+3\,2^{25}+2^{26})\frac38
=\frac{87}{128}<1.
\tag{RR-R44D.4}
```

Again the prepared reference endpoint is an integer in the interval, and R0's integer endpoint must equal it. Fixed sources at anchors18,19,20,21 then pin their states. The terminal anchor is independently pinned to (4x-1)/3 by the mechanical Green equation and its fixed source. This exhausts the original anchor set. The conclusion concerns EVERY seed source, not just the previously exhibited segment.

### 2. The complete seed source support reduces to the three published profiles

**Status: proved .** Every seed source at this theta,x is a convex combination of z_0,z_1,z_2.

**Proof.** Section1 fixes all original anchor states, so the one-generation successor rule forces y_7=y_15=y_22=1/8, exactly as in the reference prefix. Height three is the maximum height anywhere in the original carrier. These coordinate values are therefore GLOBAL coordinate minima. Every positive-weight legal source in ANY representation must have height three at those three positions.

The original anchors already have height three at6,14,21. The total histogram has exactly six height-three entries. Consequently no OTHER position in a supporting profile has height three. Likewise no hidden position is height zero, because the original anchors already consume all three zeros.

The endpoint x_11 was pinned to its reference value. In (RR-R44D.2), y_7=1/8 equals its reference value. Each of y_8,y_9,y_10 is at most1/2, which is its reference value; all coefficients are positive. Equality of the endpoint therefore forces

```math
y_8=y_9=y_{10}=1/2.
\tag{RR-R44D.5}
```

These are maxima within the available hidden source interval, so every supporting profile has height one at8,9,10. Thus the entire first hidden corridor is fixed.

All six anchored height-two positions are also fixed, leaving exactly TWO height-two entries in the residual histogram. Their only possible locations are phases16,17 or the final corridor starting after phase22. Both corridors are nonincreasing, and all remaining hidden heights are one or two. Let k be the number of twos at16,17. Then k is0,1 or2, they occupy its first k positions, and the final corridor has exactly2-k twos occupying its first2-k positions23,24. Every other height is fixed as above. These three possibilities are EXACTLY the original L^(k). No other support allocation remains. This is a support-level conclusion based on extrema and exhausted inventories, not an illicit inference from an interior dyadic mean.

### 3. Prefix cancellation and root pinning leave a singleton fractional fiber

**Status: proved .** The entire source fiber of the complete seed at this theta,x is

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)
=\{(1-\tau)z_1+\tau(2z_0+3z_2)/5\},
\qquad0<\tau<1,
\tag{RR-R44D.6}
```

when the relation is represented by its common source; all anchored states and derived variables are determined by it.

**Proof.** Write an arbitrary seed source as mu_0 z_0+mu_1 z_1+mu_2 z_2 by section2. The pinned anchor18, fixed source15 and known reference anchor14 require the weighted changes at16 and17 to cancel. Relative to z_1, z_0 increases source16 by1/4, while z_2 decreases source17 by1/4. Their coefficient ratio is omega_17/omega_16=2/3. Hence

```math
\mu_0=\frac23\mu_2.
\tag{RR-R44D.7}
```

Together with nonnegativity and sum one, this gives (mu_0,mu_1,mu_2)=(2eta/5,1-eta,3eta/5) for eta in[0,1]. The common root is then r_1+eta(r_*-r_1). Since r_*>r_1 and x is fixed, eta=tau. Conversely the displayed source satisfies every seed clause by RR-R44B-SEED. This proves equality, not just inclusion or uniqueness among the originally chosen mixtures.

No numerical enumeration of the original carrier, root candidates or full trajectories is used in this proof. The three-source reduction is derived from fixed endpoint widths and exact global counts. The seed's one-generation depth has not changed; no newly derived source position is used to launch another integer transition.

### 4. All-source rejection by TIGR1's existing source-moment inequality

**Bound Result.** **Status: proved strengthening.** Import GC-R13.M2 with every support F_t derived exactly from the SAME original-anchor tuple in CR03-R0, intersected at coincident positions before taking its lower quadratic envelope G_t. Then

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\ne\varnothing,
\qquad
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)
\cap\left\{y:\sum_tG_t(y_t)\le\sum_hc_h4^{-h}\right\}
=\varnothing.
\tag{RR-R44D.8}
```

Its exact excess on the unique seed source is

```math
\sum_tG_t(y_t)-\sum_hc_h4^{-h}=\frac{3\tau}{160}>0.
\tag{RR-R44D.9}
```

**Proof.** RR-R44B-GAP proves the exact excess on the source in (RR-R44D.6); section3 proves it is the ONLY seed source at the selected root. Thus no alternative anchored tuple or mixture can evade the inequality there. The source-moment inequality is zero-necessary by GC-R13.M1/M2, so this is a sound all-source record/root exclusion with a full old-model feasible witness.

The direct inventory proof is consistent: original anchors and predicted successors consume all height-three supply, so a supported marginal at17 with F_17={1,3} must have height one surely. But the unique source has y_17=1/2-3tau/20<1/2. This is a collective source-mean/count contradiction even though its local convex support and ordinary discrete support-count allocation each pass separately.


## Consolidated scope

The first family has H=2,R=4 and a seven-profile carrier; the second has H=3,R=7 and an entire seed fiber consisting of one fractional source. Both are all-SOURCE rejections at selected theta,x, not all-root or all-record coverage. Both pass the applicable DX-R25 terminal class requirement; neither is that old table renamed. Fixed H/R families are nevertheless eventually zero-free by older omitted DX-R1/DX-R18.7 whole-word factor bounds. Complementary lower/upper moment successes therefore establish nonredundancy of the common lift, not a new global cycle-length bound.

## Evidence and status boundary

**Compute Support.** The proofs are analytic. Independent bounded checks and their exact limitations are recorded in the [REX1 audit](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-rev.md) and its [run record](../../../coordination/rounds/cr03/2026-09-24-cr03-REX1-04-files/run.md). These checks are supporting evidence, not a separately promoted empirical result, formal verification, or a substitute for the proofs.
