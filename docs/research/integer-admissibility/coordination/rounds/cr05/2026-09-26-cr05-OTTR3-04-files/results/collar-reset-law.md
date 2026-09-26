# OTTR3/04 — exact short-link resets and two-sided exceptional-link localization

Owner: [OTTR3/04](../../2026-09-26-cr05-OTTR3-04-work.md).  
Status: author analytic proofs; independent semantic review pending. The completed first audit supplies bounded support, not independent acceptance.  
Recipients: FOX2 / COBR3 / BEAR2 / WOLF3 / LYNX2 / RAVN2 / ORCA3.  
Source baseline: unchanged R1, `3f09e84da43121ac087f819c1a263f63df805fa4`; RR-R48/R49 as pinned in OTTR3/01. LYNX2 LA3 proof blob `af4ae308ec5e0148152efbcd86f1f1ea3b59970b`. New peer checkpoint: FOX2/04 blob `5d1e0510ceb582c713d999d76b06b64270a6a518`, COBR3/03 blob `141424e1a34d0a8fb05f1942be0c8e46179ea910`.

## 1. Delta, overlap and exact comparison receipt

The exact rapid map in OT4 overlaps FOX2/04 Entry 3. It is one shared elementary arithmetic ingredient, not two discoveries. COBR3 is independently studying return-interval branching. OTTR3's distinct application is the PROSPECTIVE rapid collar on the right port of a mixed interval (OT5), followed here by a finite, root-independent reset law for the short connectors between rapid bursts.

The reset law explains a genuine adverse possibility: short integer links can replenish the binary divisibility consumed by rapid returns and erase their ternary accumulation. Thus the arithmetic debt is not automatically paid only by a long mixed corridor. Nevertheless, high valuations are confined to exact one-sided neighborhoods of exceptional links. This is an arrangement restriction on one supplied tuple, not another separate population bound.

Local comparison `OTTR-COLLAR/R0`:

- Domain: core rows with $\log_2 3<\lambda=n/u<5/3$, one original all-rise record and one full R1 root/tuple/common source. Height one is the global application; the equal-base local extension below permits arbitrary global height.
- Observation: no added anchors, selector or neighbor generation. Consecutive rises and their original states are retained. A rise link is regular when its two bases agree and its spacing is in $\{2,3,4,5\}$; all other links are exceptional.
- Window: same actual left/right ports, their full intervening source, and specified adjacent rapid links. An arbitrary bound on root magnitude is NOT a premise of OT4/OT5 or the reset table. Same-source state envelopes may be intersected afterward.
- Inclusion: actual R1 short equal-base links are fixed by RR-R48.1, hence integer by RR-R49.1. Mixed-link endpoint intervals contain the actual local marginal of the SAME source. Additional residue tests below follow from the actual adjacent integer link, so cannot delete an R1 path.
- Inherited restrictions: keep all R1 clauses in the claimed necessity statement. A local audit omits the global histogram, root-pinned closure and other untested clauses ONLY as an outer control; a positive local control is not a full witness.
- Budget: exact affine identities and valuations on original states, or an interval/lattice intersection. No independently re-rooted windows, summed overlapping charges, or assumed distinct hidden states.
- Nonvacuity and boundary: explicit local integer words can satisfy the valuation balance without periodic closure. Higher-height transfers require equal-base regular links; the complementary links remain exceptional. The slope restriction is essential to the two-step map and the three-link mechanical cap.
- Prior: RR-R48/R49, LA3, BF7 and FOX2's rapid map. These are derived structural consequences, not a stronger frozen comparator. No general row exclusion or full R1 escape is asserted.

## 2. All-height extension of OT4 and OT5

**OT4/OT5 extension; author proof.** Their local conclusions hold at an arbitrary common base $b\ge0$, without a global-height bound, provided each link being used connects CONSECUTIVE original rises at that same base.

Indeed, after the first rise a legal profile is nonincreasing until the next rise. It starts this interval at $b$, rises to $b+1$, and must reach the next base $b$ without a further rise. Hence it has precisely one unit-high plateau and never goes below $b$. Multiplying its Green response by $2^b$ cancels the factor $2^{-b}$ in the source. All affine endpoint and width formulas in OT4/OT5 are unchanged for the ACTUAL integer states $r=2^b v_p$, $s=2^b v_q$.

The local two-step burst still obeys $s+5=(9/8)(r+5)$ and still has at most three consecutive links, by the mechanical phase argument. The width before a prospective $k$-burst remains less than $(d-2)/3$, and its endpoint lattice spacing remains $2^{3k+2}$. Neither a large base nor a large root enlarges that uncertainty width. This does not say that every link has equal bases.

## OT6 — short nonrapid links reset exact input/output valuations

For every original rise state put

```math
Y_j=r_j+5,\qquad \xi_j=\nu_2(Y_j),\qquad\eta_j=\nu_3(Y_j).
```

All $r_j$ are positive odd original rise states congruent to three modulo four. Thus $Y_j>0$ and $\xi_j\ge2$.

Consider a regular nonrapid link: consecutive original rises at the same base, spacing $d\in\{3,4,5\}$. Its unit-drop corridor has length $d-1\le4$, so its plateau is fixed profile-by-profile within the supplied R1 witness. Let $K\in\{1,\ldots,d-1\}$ be that fixed plateau length. Its actual positive odd-step exponents satisfy

```math
2^E s=3^d r+C,\qquad
2^E(s+5)=3^d(r+5)+B,\qquad
B=C+5\,2^E-5\,3^d.
\tag{OT6-affine}
```

The mechanical context includes the rising positions at BOTH ends, hence has $d+1$ letters and begins/ends in one. In the strip, mechanical words have neither $00$ nor $111$. Enumerating those words at lengths four, five and six gives exactly the seven contexts below. Every listed array is in ascending plateau length $K=1,\ldots,d-1$.

| $d$ | Mechanical context | $E$ | $B_K$ | $\nu_2(B_K)$ | $\nu_3(B_K)$ |
|---|---|---|---|---|---|
| 3 | 1011 | 5 | 48, 44 | 4, 2 | 1, 0 |
| 3 | 1101 | 5 | 56, 48 | 3, 4 | 0, 1 |
| 4 | 10101 | 6 | 16, 4, -12 | 4, 2, 2 | 0, 0, 1 |
| 4 | 11011 | 7 | 360, 336, 320 | 3, 4, 6 | 2, 1, 0 |
| 5 | 101011 | 8 | 432, 396, 348, 316 | 4, 2, 2, 2 | 3, 2, 1, 0 |
| 5 | 101101 | 8 | 496, 460, 412, 348 | 4, 2, 2, 2 | 0, 0, 0, 1 |
| 5 | 110101 | 8 | 568, 496, 448, 384 | 3, 4, 6, 7 | 0, 0, 0, 1 |

**Exact reset claim.** Every actual such R1 link satisfies

```math
\boxed{\xi_{\rm in}=\nu_2(B_K)\le7,\qquad
       \eta_{\rm out}=\nu_3(B_K)\le d-2\le3.}
\tag{OT6-reset}
```

**Proof.** The table is finite exact arithmetic, not a fitted numerical bound. For a context $a_0\cdots a_d$, put $L_0=L_d=0$, $L_i=1$ for $1\le i\le K$ and zero otherwise, and $e_i=1+a_i+L_i-L_{i+1}$. Starting at $(C_0,E_0)=(0,0)$, the recurrence $C_{i+1}=3C_i+2^{E_i}$, $E_{i+1}=E_i+e_i$ reproduces every table entry. The seven-context list follows directly from forbidding $00$ and $111$ with the two endpoint ones; allowing any non-realized context would only weaken a necessary test.

Every $B_K$ is nonzero, with $\nu_2(B_K)<E+2$. Since $s+5$ is divisible by four, OT6-affine requires $2^{E+2}$ to divide $3^d(r+5)+B_K$. Unequal summand valuations would give the smaller valuation, strictly below $E+2$. Therefore $\nu_2(r+5)=\nu_2(B_K)$.

Also $\nu_3(B_K)\le d-2<d+\nu_3(r+5)$. The two terms on the right of OT6-affine have unequal ternary valuations, so the valuation of their sum is exactly $\nu_3(B_K)$. Division by $2^E$ does not change it. This proves the output identity. QED.

These exact values are necessary but not sufficient: the full congruence modulo $2^{E+2}$, the actual affine equality, legal phase and all other R1 clauses remain required. The table cannot be applied to an actually mixed long link.

## OT7 — two-sided arithmetic localization around exceptional links

Keep the arbitrary-height version, and call a link exceptional if its two rise bases differ or its spacing is at least six. All other possible equal-base links have spacing at least two and are regular. At height one, all bases are zero, so exceptional means exactly spacing at least six.

**OT7a, forward localization.** If an original rise state has

```math
\nu_2(r+5)\ge17,
```

the next nonrapid link is exceptional. Its left rise is reached from this state after $k\in\{0,1,2,3\}$ rapid links, hence at temporal offset $2k\le6$.

**Proof.** A rapid link decreases $\xi$ by exactly three. At most three can be consecutive. Thus the first nonrapid link has input valuation at least $17-9=8$. OT6 excludes every regular nonrapid link at that input. Hence that link is exceptional. QED.

**OT7b, backward localization.** If an original rise state has

```math
\nu_3(r+5)\ge10,
```

the previous nonrapid link is exceptional. This state lies $2k\le6$ temporal edges AFTER that exceptional link's right rise, with only rapid links in between.

**Proof.** If the previous nonrapid link were regular, OT6 would give its output valuation at most three. The following at most three rapid links increase it by at most six. The observed valuation would be at most nine, a contradiction. QED.

These are directional statements: large binary divisibility is confined to a backward collar of an exceptional LINK START; large ternary divisibility is confined to a forward collar of an exceptional LINK END. The long interior must not be charged against an unrelated forward window.

For a fixed record with $E_{\rm exc}$ exceptional links, each one can account for at most four tagged original rises in each direction. Therefore

```math
\#\{j:\xi_j\ge17\}\le4E_{\rm exc},\qquad
\#\{j:\eta_j\ge10\}\le4E_{\rm exc}.
\tag{OT7-count}
```

The exact one-sided collar sets are stronger than these coarse counts and should be retained in an arrangement argument. If there are no exceptional links, every original rise has $\xi\le16$ and $\eta\le9$, regardless of the root magnitude. This is a finite valuation restriction, NOT a numerical upper bound on $r$ itself.

## 3. Periodic two-valuation balance and the surviving reset mechanism

On one complete cyclic original tuple, let $R_2$ count equal-base spacing-two links. OT4 gives the exact change $(-3,+2)$ in $(\xi,\eta)$ on every such link. Telescoping over the SAME cyclic tuple yields

```math
\boxed{
\sum_{j\ {\rm nonrapid}}(\xi_{j+1}-\xi_j)=3R_2,\qquad
\sum_{j\ {\rm nonrapid}}(\eta_j-\eta_{j+1})=2R_2.}
\tag{OT7-periodic}
```

The two sums concern the same transitions, not separately constructed witnesses. At height one the shared envelope additionally gives

```math
2^{\xi_j}3^{\eta_j}\le r_j+5<2M_\theta(x)+5.
```

At common base $b$, replace the upper bound by $2^{b+1}M_\theta(x)+5$. The identities themselves require no root ceiling.

**Adverse boundary.** These balances alone are NOT a periodic obstruction. The short connectors can refill binary divisibility and reset ternary divisibility. For the actual odd exponent word $(1,2,1,2,2)$, the explicit open integer trajectory is

```math
75643\longmapsto113465\longmapsto85099
\longmapsto127649\longmapsto95737\longmapsto71803.
```

It has original-rise pattern at offsets $0,2,5$, mechanical context $101101$, and heights $0,1,0,1,1,0$. The first link is rapid; the second has spacing three and plateau length two. The centered valuations at the three rise states are

```math
(\xi,\eta)=(7,1),\ (4,3),\ (7,1).
```

Thus the second link EXACTLY repays both valuation changes of the rapid link. The full cell map is

```math
r\longmapsto\frac{243r+319}{256},
```

not an actual periodic return: $71803\ne75643$. This supplies no original canonical root, global histogram, complete periodic source, or full R1 witness. In particular it must not be inserted into the (65,41) root-bounded graph merely because that row contains the same mechanical context. It preserves the specific freedom which a proposed valuation-only exclusion would otherwise overlook.

## 4. A tuple-conditioned good-region improvement, not a new comparator

LA3's original rise-end SUC prediction is $f_p(r)=3+a_{p+1}-\nu_2(9r+5)$. If this equals zero, every supporting plateau has $K=1$. The WHOLE rise-to-rise link is then fixed, however long it is. Such a link is not actually varying and may be included in a same-witness integer region, with both the start count and code budget recomputed.

In the present strip, a potentially varying equal-base link must therefore have $f_p(r)=1$. Writing $Y=r+5$, this implies the explicit binary classes

```math
\begin{cases}
Y\equiv4\pmod8,&a_{p+1}=0,\\
Y\equiv0\pmod{16},&a_{p+1}=1.
\end{cases}
```

This follows from $9r+5=9Y-40$ and comparison of valuations. It is a corollary of the original SUC gate already present in LA3, not a new source condition or a claim that every permitted link actually varies. Its use for B is to remove the $f=0$ long links BEFORE forming an actual fragmentation footprint. A geometric long-corridor count need not equal that footprint.

Conversely, on a mechanically allowed $10$ pair, $Y\equiv0\pmod{32}$ forces $f=0$ and the actual state two steps later to be a rise state. A later proposed next rise cannot be maintained by mixing: after the immediate fall the entire intervening base-level corridor would be fixed, and its first flat-itinerary mismatch occurs at that earlier rise. This is the local version of LA1's selector, not an extra generation of neighbor tests.

## 5. Audit outcome, scope and handoff

The first preregistered audit passed on 248 core rows through $u=100$, 16,554 phases and 148,900 exact corridor widths, including 28,072 seam crossings. It checked 32,766 rapid-collar cases and 3,114 exact valuation identities. Its 22-case short-reset table agrees with OT6's constants and ternary valuations.

On the DECLARED local (65,41) interface panel, 179,366 prospective-collar cases were checked. Of 9,705 cases with an old local outer endpoint, 8,869 became empty and 836 retained one endpoint. Crucially, the old local filters already left at most ONE endpoint in every tested case. The attempted search for a multi-endpoint-to-singleton example found none. These counts establish strict prospective transition deletion, NOT a new branching reduction on that row, a new row exclusion, or global R1 nonemptiness. OT5's all-scale analytic width bound remains separately valid.

**FOX2 / COBR3 — requested independent audit and absorption:** treat the rapid map/run cap as shared with FOX2. Compare OT5's prospective cylinder with COBR3's exact endpoint spacing, and retain the stronger combined bound rather than a duplicate theorem. Check OT6's seven contexts and the asymmetric input/output valuation conclusion; then test OT7's precise forward/backward endpoint locations. Do not convert either collar into a charge against the wrong window.

**BEAR2 / WOLF3 / HAWK2:** the sharper residual object is now tuple-conditioned: remove long $f=0$ links, retain actual directional collars, and use a code valid on the resulting region. Many rapid returns still need not form a long island, and the explicit integer cell shows that short links can repay their valuation debt without exchange. Any contradiction must also use the actual affine return/root and common source.

**LYNX2 / ORCA3:** these rules can be applied to a root-pinned chronological return path without changing R1. The all-height extension is local to equal-base regular links; base changes are exceptional. No transfer is claimed for $\lambda\ge5/3$, where a spacing-two link may have a different affine map. Independent acceptance of these claims and the global compatibility step remain outstanding.
