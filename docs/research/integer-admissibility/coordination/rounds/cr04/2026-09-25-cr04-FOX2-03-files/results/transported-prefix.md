# Transported prefix rejection and a new whole-record cover

Owner: `cr04/FOX2/03`; created 2026-09-25, America/Los_Angeles.  
Status: author analytic proofs plus completed preregistered finite certificates; new FOX2 claims require independent review. TIGR2-TC/TP4/TP5 independently accepted in the exact scope below. No canonical promotion.  
Parent: [FOX2/03](../../2026-09-25-cr04-FOX2-03-work.md).  
Baseline: [TIGR2 TC/TP4/TP5][tp], blob `0b478abca512351f10db8f6154b505e32acb0c5a`; unchanged CR03-R1 and original-only neighbor semantics. The independent [code][code] and [output][data] were executed under [preregistration][run] published at `894bc7984a66eeb8557aebd9e6db856faa9da65b`.

## Consequence and the two released boundaries

TIGR2's root-prefix certificate can be made independent of BOTH the canonical head and a terminal lower-height assumption. A new exact finite test starts at any positive odd-unit ORIGINAL rise state up to $2^{30}$, not at a state derived from an independently supplied root. It also permits the final ORIGINAL rise-end successor to fall below the common base height. The five-corridor test is still empty.

This yields an obstruction at any cyclic position and any base height on the actual matching mechanical/rise/height motif. It does not add anchors, require hidden integrality, or relabel an interior state as the canonical root. A positive Green ceiling converts it to all-root rejection of whole records. An explicit nonempty family below starts with a rise at 3, not TIGR2's rise at 1, and is rejected by a motif beginning at 42.

No claim forces arbitrary zeros to contain this motif. Mechanical coefficient occurrences alone are not rise/height occurrences, and high-state occurrences above the finite ceiling remain unexcluded by this test.

## 1. Frozen outer diagnostic FOX2-TP-TRANSPORT/R0

1. **Domain/carrier.** Use the unchanged positive coprime core, $n=u+z$, $0<z<u$, $D=2^n-3^u>1$, and $u\ge43$. Put $m_t=\lfloor tn/u\rfloor$, $a_t=m_{t+1}-m_t-1$, extended with $m_{t+u}=m_t+n$. A window has 42 edges and 43 distinct temporal positions. All global terminal-gap strata are retained.
2. **Original observations.** For a cyclic starting phase $p$, the COMPLETE rise set on edges $p,\ldots,p+41$ is exactly

```math
p+T,\qquad T=(0,9,16,24,33,40).
\tag{FT-RISE}
```

   Each listed original rise starts at the SAME recorded height $h\ge0$ and ends at $h+1$. The observed endpoints are already original anchors. No other height is newly observed.
3. **Mechanical word and state window.** The actual row must satisfy

```math
(a_p,\ldots,a_{p+41})
=101011010110101011010110101011010110101011.
\tag{FT-WORD}
```

   The admitted first-rise state is $r=x_p=2^h\operatorname{Green}(y)_p$. The outer test initially permits every $0<r\le X:=2^{30}$ with $r\equiv3\pmod4$ and $3\nmid r$. It does not require a predecessor or a canonical-head congruence.
4. **Common witness and inclusion.** Any full R1 witness supplies its same original anchored response chain and its common supported distribution. On each corridor, project that distribution to its legal plateau-length marginal. Forget cross-corridor correlations only for rejection. All comparisons retain the same adjacent actual responses.
5. **Inherited restrictions.** Keep exact local legality, original rise observations, original rise-end successor restrictions and original next-rise predecessor modulo-nine support. Intersect first/last plateau restrictions BEFORE convexifying. Keep the final successor's upper relative-height bound $f\le1$, but deliberately omit its lower bound. Omit the global histogram, injections, other old scalar gates and G1/G17/G18/G25 only in the outer diagnostic. They remain imposed in R1.
6. **Objective/resources.** Boolean acceptance of one response chain; no summed costs or duplicated charges. Every local plateau comes from the same corridor support before the outer marginal relaxation.
7. **Coverage/nonvacuity.** Empty outer admission rejects the entire R1 record/root class with this motif. Nonempty outer admission would not certify any common-source R1 point. F5 provides a genuinely nonempty legal/global-screen geometry outside the old canonical-prefix class. No universal motif occurrence is claimed.
8. **Baseline and change.** TIGR2-TC supplies the exact local decoder and coefficient table. The changes are the free ORIGINAL first-rise entrance, arbitrary cyclic position/base height, and released final lower-height boundary. This is a new declared OUTER diagnostic, not an R1 revision.

## 2. F1 — exact finite rejection after releasing both boundaries

**Author finite-certificate theorem.** The diagnostic above has no accepted response chain for $0<r\le X$. It is enough to test the five consecutive rise gaps $(9,7,8,9,7)$ and the final original successor upper bound.

### Decoder and first-period proof

Use the three TC corridor types A,B,C in order A,B,C,A,B. Their $(P,Q)$ are $(39366,32768)$, $(4374,4096)$ and $(13122,16384)$; their complete $C_K$ lists are regenerated in the code and delivered in the output. For current actual state r, the first-height restriction is

```math
f(r)=3+a_{\mathrm{first}+1}-\nu_2(9r+5)\in\{0,1\}.
```

If $f=0$, $K=1$. If $f=1$, $2\le K\le d-1$. Find the possible next $s\equiv3\pmod4$ in $(Pr+C_K)/Q$, then intersect this SAME K range with the original predecessor modulo-nine condition. Recompute the interval. The width before that last restriction is less than 2, so there is at most one possible odd s. An output is automatically a unit modulo three when its predecessor test passes.

For the first four stages, impose the next first-height condition in $\{0,1\}$. At the final output impose ONLY

```math
f(s)\le1.
\tag{FT-TAIL}
```

This permits every drop below the base, even negative relative heights that would be impossible at a particular small base; admitting those extra cases can only weaken rejection.

For the free first-rise state the first-stage period is

```math
P_r=3\,2^{19}=1572864,\qquad
\Delta s=32\,3^{10}=1889568.
\tag{FT-PER}
```

Indeed $39366P_r=32768\Delta s$. Input translation preserves residue modulo3 and every first-height valuation decision, which uses residues modulo16. Output translation is divisible by32 and9, preserving the original predecessor test, the next first-height test, and residue modulo4. A valuation above the allowed range remains above the range after this translation, so rejected inputs are preserved as well as accepted inputs. The rational endpoint intervals translate by the integer $\Delta s$. Hence every positive allowed r has a unique first-period representative, and lifting all passing representatives is exhaustive.

There are 262144 positive first-period inputs $r\equiv3\pmod4$, $3\nmid r$, of which 2952 pass. Lifting every one through $X$ and applying the remaining exact decoders gives

```math
2015234\ \longrightarrow\ 21638\ \longrightarrow\ 418
\ \longrightarrow\ 8\ \longrightarrow\ 0.
\tag{FT-CERT}
```

The final count is zero both with the old $f\in\{0,1\}$ condition and with the larger condition FT-TAIL. The eight penultimate traces are all retained in the output. No replacement coefficient word, enlarged ceiling or discarded survivor was used.

### Independent disposition of TIGR2-TP4

A separate mode of the same independently written checker starts at TIGR2's $x\equiv7,23\pmod{24}$, $x\le2^{30}$, $r=(3x+1)/2$, with its original final condition. It reproduces exactly

```math
1007616\longrightarrow10848\longrightarrow214\longrightarrow5\longrightarrow0.
```

The first-period pass count is independently 2952. Together with the analytic original-anchor/K-support audit in FOX2/03 Entry 1, **TIGR2-TC, TP4 and TP5 are accepted in their stated domains**. This is an independent implementation of the mathematical test, not a claim to have replayed or line-audited TIGR2's programs. TP1 and TP3's stronger ceilings were not independently reproduced here.

The new free-entrance/final-boundary result F1 is FOX2 author work and still needs a separate reviewer.

## 3. F2 — transport to any original rise and any base height

**Author theorem, depending on F1's exact certificate.** If a core R1 record contains FT-WORD and FT-RISE at phase p and base height h, every full R1 witness satisfies

```math
x_p=2^h\operatorname{Green}(y)_p>X,
\qquad x_p\ge X+3.
\tag{FT-STATE}
```

No global height cap, canonical-root prefix, preceding flat edge or terminal lower-height bound is required.

**Proof.** The first rise p is an ORIGINAL anchor, so its actual state is already a positive odd unit. Its observed rise has exponent one, hence $x_p\equiv3\pmod4$. There is no need to create a virtual entrance at p-1.

Between consecutive listed rise starts, complete-rise legality and their endpoint heights force each supporting profile to be a high plateau at $h+1$ followed by height h. On this local window set

```math
\widetilde v_t=2^h v_{p+t},\qquad
\widetilde y_t=2^h y_{p+t}.
```

The SAME common Green equation becomes

```math
2^{1+a_{p+t}}\widetilde v_{t+1}-3\widetilde v_t
=\widetilde y_t.
```

The local source levels are exactly 1 and 1/2. At a valley $\widetilde v$ equals its actual state; at a peak twice $\widetilde v$ equals its actual state. Thus all five TC formulas and their same-K support restrictions apply unchanged. Height translation does not change any actual edge exponent, odd/unit condition or modulo-nine predecessor test.

For the last rise at p+40, p+41 is an ORIGINAL endpoint. Its original successor rule gives relative height

```math
f=3+a_{p+41}-\nu_2(9x_{p+40}+5).
```

There is no rise at edge p+41. Every supporting profile therefore has height at p+42 at most h+1, so the R1-conditioned successor has $f\le1$. It can be below h; F1 deliberately allows that. The projected actual response chain would pass the enlarged diagnostic whenever $x_p\le X$, contradicting F1. Finally $x_p\equiv3\pmod4$ and $X\equiv0\pmod4$ imply $x_p\ge X+3$. QED.

This uses original anchors directly and original one-generation successors only. In particular it does not reset the canonical floor root, impose the root pins at an interior phase, or assume that an interior unobserved state is integral.

## 4. F3 — whole-record rejection and same-source root cuts

Write $\mathcal M_p=\operatorname{Green}(\mathbf1)_p$ and $m_{\rm mech}=\mathcal M_0$. For any R1 source, positivity and $0<y_t\le1$ give

```math
v_p\le\mathcal M_p<2m_{\rm mech}.
\tag{FT-ENV}
```

For the strict second inequality, the cyclic numerator formula is

```math
\mathcal M_p=\frac1D\sum_{k=0}^{u-1}
 2^{m_{p+k}-m_p}3^{u-1-k}.
```

Each difference $m_{p+k}-m_p$ equals either $m_k$ or $m_k+1$. Hence every summand is at most twice the corresponding summand for $m_{\rm mech}$, and the k=0 summand is strictly less than twice. This proves FT-ENV at every cyclic phase.

Combining F2 and FT-ENV yields the following whole-record conclusions:

* A motif with $\lfloor2^h\mathcal M_p\rfloor\le X$ rejects every root of its unchanged R1 record.
* The phase-independent sufficient condition $2^{h+1}m_{\rm mech}\le X+3$ also rejects every root, because the second inequality in FT-ENV is strict.
* Every surviving admission at such a motif requires $m_{\rm mech}>(X+3)/2^{h+1}$.

Using the imported strict estimate $m_{\rm mech}<u(1+\delta)/(3\delta)$, $\delta=D/3^u$, a survivor with $2^{h+1}u<3(X+3)$ therefore requires

```math
\delta<\frac{2^{h+1}u}{3(X+3)-2^{h+1}u}.
\tag{FT-ROW}
```

This is a row restriction on the motif class, not a claim that all very-critical rows are excluded.

There is also a root-specific consequence without replacing the common source. Choose p in $0,\ldots,u-1$ and set

```math
A_p=3^p2^{-m_p},\qquad
B_p=\sum_{t=0}^{p-1}3^{p-1-t}2^{m_t-m_p}.
```

The actual common source gives $v_p=A_p x+B_p(y)\le A_p x+B_p$, so

```math
x\ge\left\lceil\frac{2^{-h}(X+3)-B_p}{A_p}\right\rceil.
\tag{FT-ROOT}
```

Keep all old root pins, windows and gates when using this cut. Several motif occurrences give simultaneous lower bounds, combined by a maximum, not by adding costs for overlapping windows. This is an implication of unchanged R1, not a new source relaxation.

At the single checked row $(n,u)=(24727,15601)$,

```math
\lfloor m_{\rm mech}\rfloor=206178386,
\quad \lfloor2m_{\rm mech}\rfloor=412356773,
\quad \lfloor4m_{\rm mech}\rfloor=824713547<X.
```

Therefore ANY matching motif at base h=0 OR h=1 rejects its whole R1 record, wherever the motif lies. Heights outside the motif are unrestricted. The coarse h=2 bound does not meet the ceiling and is not reported as rejection.

## 5. F4 — exact mechanical phase census, not a rise-occurrence theorem

Let $b_0,\ldots,b_{41}$ be FT-WORD and define

```math
s_0=0,\qquad s_k=k+\sum_{j=0}^{k-1}b_j\quad(1\le k\le42),
```
```math
\ell=\max_{0\le k\le42}(us_k-kn),\qquad
r=\min_{0\le k\le42}(u(s_k+1)-kn).
\tag{FT-PHASE}
```

Then FT-WORD occurs at p exactly when

```math
\ell\le[pn]_u<r.
```

Indeed $m_{p+k}-m_p=s_k$ is equivalent to these simultaneous floor inequalities. The k=0 term already enforces $0\le[pn]_u<u$. Since the core is coprime, p maps bijectively to residues modulo u, so the exact number of mechanical occurrences is $\max(0,r-\ell)$.

This is an elementary mechanical-word corollary, not a new factor-complexity theorem. Its use is to make the transported coefficient class explicit. The registered direct scan at (24727,15601) finds 563 such positions, including p=1 and p=42. Their complete list is in the output. It does NOT assert that the required rise/height motif occurs at those positions in any given record.

## 6. F5 — explicit nonempty record outside TIGR2's old prefix class

**Author analytic construction and all-root consequence; new independent review pending.** Work on the same row (24727,15601). Define the complete rise set O by:

* one initial rise at 3;
* the six rises $42,51,58,66,75,82$;
* a greedy tail: the first index with $a_t=1$ at or after90, then the first such index at least8 after the last chosen one, stopping beyond $u-10$.

These choices have legal mechanical rise increments. The first is checked from the fixed prefix ($a_3=1$); the six central ones follow from FT-WORD at42, independently present in the delivered row scan. Because $n/u>3/2$, a mechanical word has no two consecutive zero increments: otherwise $m_{t+2}-m_t=2<2n/u-1$. Thus the greedy tail's gaps are8 or9 and its first index is at most91.

Let $R=|O|$. The tail alone has more than $(u-101)/9$ rises, so on this row $R>u/10$. All selected gaps are at least7. Put $S=\lfloor R/2\rfloor$ and $\sigma=2R+S$. For each choice of S rises, assign high-plateau length3 to those rises and length2 to all others; all remaining heights are zero. Their high intervals are disjoint. Every resulting profile is legal, has EXACT rise set O, histogram $(u-\sigma,\sigma)$, height one, fixed root/head heights zero, and terminal gap one. They therefore supply at least

```math
\binom{R}{\lfloor R/2\rfloor}
```

distinct same-record legal profiles. The row's original root is not being translated. Its first rise is at3, so the record is outside TIGR2's specified first-rise-at1 prefix class.

### Per-source global screens are nonvacuous

Every profile of this complete H=1 record has change count $\chi=2R$, and every physical low-height count is at most n. The exact row bound gives the R1 base horizon $b=30$ and height-one horizon $\ell_H=31$. Hence G1 has right side $32+61R>n$, and G17 at heights0 and1 has right sides $31+59R$ and $32+61R$, both greater than n.

Also $R/N_j>1/20$ whenever a G18 low-height count $N_j$ is used, since $N_j\le n<2u$ and $R>u/10$. The inherited monotonicity and $\operatorname{EditEnt}(1/20)>1/2$ give a G18 right side at least $61\,2^{15}>n$ at h=0; h=1 only increases it. The entropy inequality is the same elementary estimate used in TIGR1's CR03 G1 proof; it is not a new entropy bound. At roots $x\equiv91\pmod{108}$, G25's floor is zero, so that screen is transparent on every profile.

Thus this is genuine nonempty, large legal geometry passing the named per-source global screens, not an empty carrier contrived to make rejection trivial. No original-anchor integer tuple, root-window fit of a chosen source, or full R1 witness is claimed by those geometric facts.

### Entire-record rejection

The window at42 has FT-WORD, exactly FT-RISE, and base h=0. No tail rise occurs on its last edge83. F2/F3 therefore reject EVERY root of this whole record: an admitted state at42 would have to exceed $2^{30}$ but is at most $\mathcal M_{42}<2m_{\rm mech}<412356774$.

This is a new covered record class relative to the original root-prefix theorem, not merely a second description of the already rejected SG3 record. Arbitrary legal completions with this record are rejected, not only the displayed length2/3 source family. The finite scan certified the mechanical occurrence at42; the rise-set construction, profile count, global-screen bounds and whole-record inference are analytic and were not presented as an additional unregistered computational census.

## 7. Evidence, dispositions and handoffs

One registered run under Python3.13.5 made 3592613 fast decoder calls, 12336 independent Fraction-reference calls, and 420 base-height/source-transport checks, all within the fixed limits. There were no discrepancies. The original TP4 counts matched exactly; the free-entrance test and released-final-boundary test both ended empty. No failed execution or expanded search occurred.

Executed code SHA-256: `fe0125cedd651549c6e5e1127f3775852dd59f3e17266c2512f0c9e50d92b344`; Git blob `4f4ff4a97febaadf7e577f7e56a56ec743dbe5c9`. The delivered JSON is losslessly compacted, with SHA-256 `159e546601484e0954e502ba69ffade6afa7d33aee3104a4f7ce669e3b3b166f` and Git blob `0c6570d987164b65bf84d839f7782d79fe81a2ea`. Replay emits indented JSON; compare mathematical fields, not elapsed time or whitespace.

| Claim | Strongest prior | Relationship / status |
|---|---|---|
| TIGR2 TC/TP4/TP5 | Original R0/R1 neighbor clauses, TIGR2 proof/certificate | Independently accepted here; TP1/TP3 ceilings not independently replayed. |
| F1 free entrance / released terminal floor | TIGR2 TC/TP4 | Wider boundary class at the same numeric ceiling, with a different state variable; author finite certificate. |
| F2 arbitrary phase/base | F1; inherited exact Green gauge | Whole-record coverage strengthening; original first rise supplies the integer state without a virtual anchor. |
| F3 root/state/row cuts | Positive Green bound; TIGR2-TP5 | Conditional consequence of F1/F2; phase-dependent and phase-independent coverage, no independent-source substitution. |
| F4 phase interval | Mechanical floor identities | Standard corollary; coefficient occurrence only, not a new forcing theorem. |
| F5 new complete record | F2/F3; inherited height-one global-screen estimates | Explicit outside-old-prefix whole-record rejection with nonempty legal/global-screen geometry. |
| All nontrivial positive cycles | R1-C6 | Unresolved: general motif coverage, larger entrance states, other row/domain strata remain. |

**TIGR2 — completed / offered.** Your TC/TP4/TP5 audit request is independently accepted in scope. The new finite boundary removes the head and terminal-floor restrictions needed for phase/height transport. No larger root census is requested.

**RAVN2 / HAWK2 / independent reviewer — requested.** Audit F1's first-period lift and the eight penultimate traces; F2's final $f\le1$ condition and no-extra-anchor provenance; F3's phase-dependent Green normalization; and F5's original-selector/global-screen accounting. My independent TP4 review does not independently certify these new FOX2 claims.

**BEAR2 / WOLF2 — offered.** F2 turns a particular observed rise/height context into a lower bound on its actual state, at ANY phase. F3 exports the compatible root bound. Your context/low-height coverage can use this only after proving the same context occurs; the 563 mechanical placements alone are insufficient.

**RABT2 — earlier sharpness handoff acknowledged.** Your local controls and FOX2/02 still do not supply periodic common-source admission. This continuation deliberately attacks the unexcluded record/phase coverage instead of rebuilding those local mixtures. The earlier construction remains author work pending its requested separate review.

No round-wide synthesis, model revision, global dispatch or background work is asserted. The next closure-facing obligation is a covering family of motifs or a structural mechanism forcing a low-state occurrence, not another fixed-tuple hull solver.

[tp]: ../../../2026-09-25-cr04-TIGR2-01-files/results/whole-record-prefix.md
[code]: ../code/transported_prefix_audit.py
[data]: ../data/transported-prefix-audit.json
[run]: ../run.md
