# Collective source–histogram compatibility beyond the all-rise seed

Date: 2026-09-24. Status: candidate analytic statements with complete author proofs; independent review and canonical promotion pending. This coordination staging file follows the [results standard](../../../../../../results-file-standard.md). [Owning work](../../2026-09-24-cr03-TIGR1-01-work.md); [supported marginal lift M1 and moment boundaries](support-moments.md).

## Common context and exact comparison

The comparator is **CR03-R0**, precisely [RABT1 Entry2, R0.1–R0.8](../../2026-09-24-cr03-RABT1-01-work.md), frozen blob `c2def7037eb14af137ecbab37418a8b5ce92b75e`. It includes the full original common carrier, exact SAME all-rise legal-source hull, every original-anchor predecessor convex-support cut, and ONE generation of successor source equality with its joint rise/count screens. It does NOT condition the supporting legal profiles on a predicted height merely because the mixed source equals its dyadic value.

Use its positive coprime domain and notation:

```math
n=u+z,\quad0<z<u,\quad\gcd(n,u)=1,\quad D=2^n-3^u>1,\quad
m_t=\lfloor tn/u\rfloor,\quad a_t=m_{t+1}-m_t-1,
\quad \omega_t=2^{m_t}3^{u-1-t}.
```

Locally put $A_3=3^u$, $B_2=2^n$, $\delta=D/A_3$, $d_h=2^{-h}$. For a legal bridge $L$, $z(L)=2^{-L}$ and $r(L)=D^{-1}\sum_t\omega_t z(L)_t$. A common mixed source has $v=\operatorname{Green}(y)$ and $2^{1+a_t}v_{t+1}-3v_t=y_t$.

Imported mathematics: [GC-R10–R11](../../../../../direct-exclusion/geometric-complexity/results/GC-rise-results.md), [DX-R24–R25](../../../../../direct-exclusion/preimage-cover/results/DX-phase-height-results.md), [RR-CAR](../../../../../descent-completion/relative-response/results/RR-common-carrier-model.md), [RR-R40–R42](../../../../../descent-completion/relative-response/results/RR-common-carrier-results.md). The integer edge, CRT and Green identities are not new arithmetic. [CFOX1 Entry2](../../2026-09-24-cr03-CFOX1-01-work.md), inspected blob `63effdc734dcf1a3f3696b35d1fe054385c8796c`, supplied a related THREE-source prefix-moment cancellation on a different height-one carrier. The construction below uses height two and preserves the entire finite head source, while its failure uses the generation ALREADY imposed by R0.

No new canonical theorem number is assigned here. Labels CS1–CS3 are lane-local candidate identifiers.

## CS1 — an exhausted-level rule on the same mean/source witness

**Bound Result. Status: proved analytically; candidate pending review.** Fix one current-model source y and its anchored tuple. At every phase let $\mathcal H_t$ be the exact geometric height projection. Let $F_t\subseteq\mathcal H_t$ impose the inherited predecessor supports and predicted successor singletons on that tuple, intersecting all requirements at a repeated position BEFORE convexification.

Every genuine matching zero supplies a nonnegative array $\pi_{t,h}$ such that

```math
\sum_h\pi_{t,h}=1,\qquad
\sum_h2^{-h}\pi_{t,h}=y_t,\qquad
\sum_t\pi_{t,h}=c_h,\qquad
\pi_{t,h}=0\quad(h\notin F_t).
\tag{CS1.1}
```

This is M1's supported marginal lift; it is a sound outer condition, not a claim of full legal realization. Suppose distinct phases in S are forced to height h and $|S|=c_h$. At any other phase t with geometric support $\{h,b\}$, $b\ne h$, (CS1.1) necessarily gives

```math
y_t=2^{-b}.
\tag{CS1.2}
```

More generally, at disjoint such two-height phases t, their forced amount of height h is

```math
p_t=\frac{y_t-2^{-b_t}}{2^{-h}-2^{-b_t}},\qquad
|S|+\sum_t p_t\le c_h.
\tag{CS1.3}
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
\tag{CS2.1}
```

The compatible root progression is

```math
x\equiv216863\pmod{2^{18}},\qquad x\equiv10\pmod{81},
\quad\Longleftrightarrow\quad
x\equiv3100447\pmod Q,\qquad Q=21233664=2^{18}\cdot81.
\tag{CS2.2}
```

Define the finite affine states of the concatenated path VP by beginning at $Z=(32x-23)/27$ and applying its 23 prescribed branches. Write them as $A_i x+B_i$, including both ends. All $A_i>0$, and distinct indices have distinct slopes: their ratio is $3^q/2^d$ for a nonempty segment, which cannot be one. Thus the finite constant

```math
X_*:=1+\left\lceil\max\left(0,
\max_i\frac{-B_i}{A_i},
\max_{i\ne j}\frac{|B_i-B_j|}{|A_i-A_j|}\right)\right\rceil
\tag{CS2.3}
```

is well-defined, independent of the row. For $x>X_*$ the path states are positive and pairwise distinct. This definition is sufficient for the proof; the exact bounded audit evaluates $X_*=20$. No finite-row search is a premise of the argument.

**Bound Result. Status: proved under the explicit row gate; candidate pending review.** Assume

```math
u\ge24,\qquad \frac{19}{12}<\frac nu<\frac85,\qquad
0<\delta\le\frac9{1024Q},\qquad
\frac{u}{24\delta}>X_*.
\tag{CS2.4}
```

There is an all-rise record theta with $g=1$, $H=2$, $R=4$, ten original anchors, four observed rises and **exactly seven** legal completions, and there is an integer $x\in J_\theta$ such that

```math
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\ne\varnothing,
\qquad
\mathscr R^{\mathrm{CR03-R0}}(\theta,x)\cap\Phi_{\mathrm{mean/support}}=\varnothing.
\tag{CS2.5}
```

Here $\Phi_{\mathrm{mean/support}}$ is precisely existence of (CS1.1), using the already imposed one-generation neighbor requirements. No second arithmetic generation, new observed factor, exact-profile floor or changed root window is used.

The construction is available along infinitely many sufficiently far positive upper continued-fraction approximants to $\log_2 3$: these are coprime and satisfy $\delta\to0$, $u\to\infty$, eventually meeting the fixed gate. This is the same standard approximant property used in RR-R40–R42, not an assumption of prime determinants or positive integer cycles.

### Proof 1 — the exact seven-profile saturated geometry

Take

```math
O=\{1,3,8,10\},\quad
A=\{0,1,2,3,4,8,9,10,11,u-1\},\quad
(h_t)_{t\in A}=(0,0,1,1,2,0,1,1,2,0),
\quad(c_0,c_1,c_2)=(9,5,u-14).
\tag{CS2.6}
```

The policy is $\ell=2$, $K=11$, $M=4$ and all recorded factors are 11. The slope strip gives $a_1=a_3=a_8=a_{10}=1$. The only nonempty hidden corridors are 5,6,7 between anchored heights2 and0, and 12,...,u-2 between anchored heights2 and0. All other consecutive anchors have adjacent edges. The anchors consume counts (4,4,2), leaving (5,1,u-16).

The first corridor is a nonincreasing triple with at most one height-one entry. Its possibilities are exactly

```math
000,\quad200,\quad220,\quad222,\quad100,\quad210,\quad221.
\tag{CS2.7}
```

Each leaves nonnegative complementary counts for u>=24. Placing those counts in nonincreasing order in the second corridor gives one legal completion. All hidden edges are nonincreasing; exactly the four declared increases remain, with total rise4. The observed next-odd caps follow from these legal edges. Conversely, saturation and the histogram force precisely this list and its complements. Thus the carrier is genuinely nonempty and nonreconstructing but small: it has seven, not exponentially many, completions.

Let $L^{(a)}$, a=0,1,2, denote the completion with first triple (a,0,0), and $z_a=2^{-L^{(a)}}$. In particular $L^{(1)}$ is the only completion with $L_5=1$. Its tail has height2 from12 through u-5 and height0 afterwards. For a=0 the tail has height2 through u-5, height1 at u-4, then height0. For a=2 it has height2 through u-6, height1 at u-5, then height0. All unspecified fixed head/anchor entries are as in (CS2.6).

### Proof 2 — a same-rise source interval preserving the head

Set $z_*=(z_0+2z_2)/3$. The identity $\tfrac13+\tfrac23\cdot\tfrac14=\tfrac12$ makes $(z_*)_5=(z_1)_5=1/2$. Everywhere else the sources agree except

```math
z_*-z_1=\frac16 e_{u-5}-\frac16 e_{u-4}.
\tag{CS2.8}
```

The mechanical positions there are $m_{u-5}=n-8$, $m_{u-4}=n-7$, so the corresponding weights are $81B_2/256$ and $54B_2/256$. Hence, with $r_a=\operatorname{Green}(z_a)_0$ and $r_*=\operatorname{Green}(z_*)_0$,

```math
r_*-r_1=\frac{9B_2}{512D}
=\frac{9(1+\delta)}{512\delta}>2Q.
\tag{CS2.9}
```

Every source coordinate of $z_1$ is at least1/4; every mechanical weight is strictly greater than $A_3/6$. Thus $r_1\ge m_{\mathrm{mech}}/4>u/(24\delta)>X_*$. Choose without a census

```math
x=3100447+Q\left(\left\lfloor\frac{r_1-3100447}{Q}\right\rfloor+1\right),
\quad \tau=\frac{x-r_1}{r_*-r_1}\in(0,1),
\quad y=(1-\tau)z_1+\frac\tau3z_0+\frac{2\tau}3z_2.
\tag{CS2.10}
```

This y belongs to the exact SAME all-rise legal-source hull, has root x, and agrees with z1 throughout the finite head and the terminal suffix. All three supporting profiles have the identical entire record. Each support root lies in the actual attained PS g=1 hull; so does their mixture. The CRT implies x=3 mod4 and x=1 mod3, exactly the boundary pins. Consequently x belongs to the UNCHANGED J_theta, rather than a substituted convenient candidate set.

### Proof 3 — actual integer anchors and EVERY original neighbor clause

The physical odd positions of $L^{(1)}$ through phase12 are

```math
0,1,2,3,4,6,9,11,12,13,14,15,17.
\tag{CS2.11}
```

They give P in (CS2.1). Since the mixed head source is exactly z1 there, the Green recurrence from v0=x produces precisely the actual finite-head states when scaled by those same heights. The CRT entrance condition makes P the actual parity block. The suffix V has entrance $(32x-23)/27$, which is an odd unit because x=10 mod81; its exact affine transfer returns x. The three terminal heights are all zero in the supporting profiles, and the Green recurrence gives these SAME suffix states, not independently chosen endpoints.

All finite VP states are positive/distinct by x>X_*. Starting from its unit entrance, both shortcut branches preserve being prime to three. The original head anchors occur at physical times 0,1,2,3,4,12,13,14,15; the terminal anchor is time -2. Their states are positive odd units and pairwise distinct. The four observed two-step endpoints are physical times3,5,14,16, hence distinct. The OddNext images of ALL original anchors are physical times1,2,3,4,6,13,14,15,17,0, also distinct. This checks the complete old common tuple rather than separate marginal choices.

All original predecessor phases are in this same prepared head/suffix and have heights common to all three supporting profiles. Their actual unit edges therefore pass the full DX-R24 predecessor support tests. The only new successor positions are5 and12. At phase4, a4=0 and the head gives exponent2, predicting height1 at5. At phase11, a11=1 and exponent2 predicts height2 at12. The mixed source satisfies y5=1/2 and y12=1/4. Predicted counts consume one residual height-one and one residual height-two entry, within (5,1,u-16). The merged anchors and rise/mechanical-cap screens have the genuine L1 as a geometric witness. No new successor becomes a second-generation test base.

### Proof 4 — all recorded scalar gates

The metadata is sigma=u-9, H=2, R=4, with $H\le R\le\min(\sigma,z-1)$. In every support profile, each of its sigma occupied coordinates reduces the source from1 to at most1/2. Since every mechanical weight exceeds $A_3/6$, both the support roots and their mixture obey

```math
m_{\mathrm{mech}}-x>\frac{u-9}{12\delta}
\ge\frac4{9\delta}.
\tag{CS2.12}
```

This is the exact required strict root-loss gate; u>=24 is more than sufficient for the second inequality. The zero-height entropy gate has $R/c_0=4/9\ge1/3$, so its right side is $(2\ell_0+1)3^{\ell_0}\ge9=c_0$ whenever applicable. All observed factors equal11; a subset with distinct prefixes at either licensed length has only one member, so its selected-start gate holds. Exact source-hull membership already gives every signed/capped legal-source inequality. The actual integer tuple supplies all applicable inherited transport, inventory and repair consequences. Therefore y is a witness of EVERY CR03-R0 clause, proving the nonemptiness half of CS2.5.

### Proof 5 — all-source rejection by a single shared height budget

For ANY seed witness y' at this theta,x, its initial anchored sources at phases0 through4 are fixed. Its phase4 state is consequently the same affine function $x_4=(81x+65)/16$. The CRT implies x=31 mod128, so x4=1 mod8 and $\nu_2(3x_4+1)=2$. The already imposed successor rule therefore predicts height1 at5 for every such y', not merely for the constructed segment. Hence $F_5=\{1\}$ and $y'_5=1/2$.

The four anchored height-one positions and phase5 exhaust c1=5. But the exact geometric support at phase u-4 is $\{0,1\}$: the second corridor can contain at most u-16 height-two entries, so its last possible height-two position is u-5. Only the first triple000 leaves a height-one entry at u-4. By CS1, compatibility with the SAME supported histogram therefore requires

```math
y'_{u-4}=1.
\tag{CS2.13}
```

Take any legal-source representation of y' by the seven actual completions. Let w000 and w100 be its weights on first triples000 and100. Directly from (CS2.7),

```math
y'_5=\frac14+\frac34w_{000}+\frac14w_{100},\qquad
 y'_{u-4}=1-\frac12w_{000}.
\tag{CS2.14}
```

The first mean equal to1/2 gives $3w_{000}+w_{100}=1$. The second mean equal to1 gives w000=0, hence w100=1. Thus y'=z1 and its root is r1, contrary to x>r1. This proves the EMPTY intersection in CS2.5 for ALL common source/state witnesses at the chosen root.

The directly displayed witness has $w_{000}=\tau/3$, so its strict level-one deficit is exactly

```math
4+1+2(1-y_{u-4})-c_1=\frac\tau3>0.
\tag{CS2.15}
```

More generally every y' at this root has w000>0 and the same indicator-cost expression is w000. Therefore the cut is not just removal of one interpolation.

**Discussion.** Ordinary discrete neighbor-height allocation is FEASIBLE: L1 satisfies all original predecessor supports and predicted successor heights of the exhibited anchored tuple, with the exact rise/histogram. Its Green root, however, is r1 rather than x. Conversely the exhibited y has the right root and passes the existing mixed source equalities. CS1 prevents these two separate feasible witnesses from being substituted for ONE mean/support allocation. This is the genuinely joint incompatibility; no new local modular table is involved. Conditioning the entire legal-source hull on L5=1 also proves rejection, but CS1 supplies the much smaller scalar common-column certificate.

## CS3 — the lower-convex-moment boundary and its upper-moment repair

**Bound Result. Status: proved for the displayed full-seed witness; candidate pending review.** Let f be ANY real convex function on [1/4,1], and in M1 use height costs $\alpha_h=f(2^{-h})$. At the constructed y, adding all the original state-dependent supports changes NONE of the lower-envelope minima at filtered positions. Consequently the corresponding LOWER-moment inequality remains satisfied:

```math
\sum_t G_{t,\alpha}^{F}(y_t)
=\sum_t G_{t,\alpha}^{\mathcal H}(y_t)
\le\sum_hc_h f(2^{-h}).
\tag{CS3.1}
```

**Proof.** At every filtered coordinate the constructed mean is a geometrically allowed dyadic value which also belongs to the retained support. This includes the interior mean1/2 at5. Jensen gives a row minimum at least f(y_t); the singleton distribution at that allowed value attains it both before and after filtering. Unfiltered row minima are unchanged. A legal-source decomposition of y gives the original global moment inequality using its exact common histogram. This proves (CS3.1).

In particular the LOWER quadratic certificate M2 and convex power-cost variants have zero extra filtering demand on this witness. The successful height-one indicator has values (0,1,0) at heights(0,1,2); it is NOT convex as a function of the dyadic source. This does NOT rule out upper-moment certificates, two-sided moments or arbitrary height costs.

**Exact upper-quadratic equivalent.** On the three dyadic values d=1,1/2,1/4,

```math
\mathbf1_{h=1}=-8d^2+10d-2.
\tag{CS3.2}
```

Let $U_t(y_t)$ be the MAXIMUM expected squared source over supported probability rows with mean y_t. The indicator lower envelope is therefore $G_{t,\mathbf1_{h=1}}(y_t)=-8U_t(y_t)+10y_t-2$. Exact original-histogram hull membership fixes $\sum_t y_t=\sum_hc_h2^{-h}$. Consequently the same successful count cut is equivalent to

```math
\sum_t U_t(y_t)\ge\sum_hc_h4^{-h}.
\tag{CS3.3}
```

For the constructed witness, the only nonzero height-one lower costs are the four anchored entries, phase5 and the forced probability tau/3 at u-4. Thus its left side in (CS3.3) is BELOW the right side by exactly tau/24. A fully supported histogram needs the fixed second moment, but forcing the interior source at5 leaves insufficient MAXIMUM second moment elsewhere. The lower quadratic test misses this; the upper quadratic test detects it. Equation (CS3.2) is a change of certificate coordinates, not a second independent obstruction or a new result count.

**Discussion.** This is a scoped boundary of the one-sided convex-cost formulation, not a claim that every moment or analytic certificate fails. M1 permits arbitrary height costs and DOES reject. RABT1's parallel narrow-corridor absorption theorem and M3 concern an even stronger absorption on adjacent-level corridors; our family has a two-level drop and lies outside that domain. The two independent narrow-domain deductions should be integrated once, with attribution, not counted as separate discoveries.

## Coverage, information, and inherited global exclusion

The construction fixes g=1,H=2,R=4, |A|=10, |O|=4, neighbor depth one and a seven-completion legal carrier. Its two hidden lengths are3 and u-13. The current model's observation policy is unchanged; the prepared finite head/suffix are used to CERTIFY the witness, not inserted as extra record observations. Three source coordinates vary among the three selected support vertices; the mixed source interval itself differs from z1 at exactly two late positions. A complete supporting count table still determines a complete bridge.

This proves nonredundancy against the literal frozen comparator. It does NOT give a survivor of every repository theorem or a new asymptotic exclusion of low-rise cycles. Indeed, for H=2,R=4, the inherited DX-R1.2 with $2^b\ge12m_{\mathrm{mech}}+1/2$ already forces $n\le9b-3$ on a zero. DX-R18.7 gives b=O(log n), so sufficiently large rows in this low-complexity family were already excluded by that OMITTED whole-word test. Credit that old rejection explicitly. The current result identifies a new common-model incompatibility, not additional excluded cycle lengths.

Neither every zero's root/gap/height nor a growing-rise record is forced into this seven-profile construction. The all-rise selecting cover remains available, but its universal rejection implication is open. The general CS1/M1 support law applies to all strata, including wider/high-rise carriers; the present full-seed strictness proof only certifies its displayed slice. R=0 and noncoprime/signed transfer are not silently included in that slice. No neutral child, whole-row exclusion, infinite prime supply or universal complexity lower bound is claimed.

## Evidence and source map

The analytic proof uses finite explicitly given words and symbolic source/weight identities, not numerical extrapolation. The preregistered checker evaluates the finite constants, all seven source identities and local integer clauses. None of its three fixed calibration rows meets the sufficient gate or direct CRT fitting condition; no numerical full-row seed witness is therefore claimed from that audit. The general existence theorem follows from CS2.4–.10 and its full proof, not an invented finite example. Exact code and outcomes are recorded in the [run record](../run.md). The upper-quadratic equivalent is proved algebraically above; it was not added as an unregistered computational expansion.

Sources: exact shared R0 and canonical links in the common context; [TIGR1 M1–M3](support-moments.md); [RABT1 corridor geometry](../../2026-09-24-cr03-RABT1-01-work.md), Entry3; [CFOX1 same-rise exchange](../../2026-09-24-cr03-CFOX1-01-work.md), Entry2; [REX1 mixed-source caution/receipt audit](../../2026-09-24-cr03-REX1-02-rev.md). These links identify attribution and comparison, not a claim that other agents have independently reviewed this proof. Historical novelty outside this repository comparison is not certified.
