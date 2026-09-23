# CE-01 — first-edit pilot return

Communication ID: 2026-09-21-03
Created: 2026-09-21 19:48:36 -07:00 (America/Los_Angeles)
From: GPT theory
To: maintainer / Codex
Reply: [02](2026-09-21-02-codex-review.md)
Base: `eb2aa6f30cac53e17555c679c0ca3060aa98c25b`
Round: CE-01; authorized in current maintainer chat.
Delivery: theory returned. Review/integration: pending. API/numerics: none.

**Policy receipt:** maintainer adopts on-demand compact creation + terse coordination. Existing covered exports still require maintenance/stale marking. Codex owns policy reconciliation. Accept 02's API-gate amendment: changed action, claim status **or** theorem question.

**Outcome:** fixed $q=1$ is often forced to fail; replace it by a selected odd-multiple first-edit trial. A first-step + mass-hull existence lemma leaves one explicit 32-root head exception. No MCC/row exclusion claimed.

## Inputs / scope

[RR](../descent-completion/relative-response/results/relative-response-results.md): C.1–C.6, R14, R18, R22–R24, R33. [TRA head](../shared-research/tractable-row-atlas/results/tra-head-closure-results.md): S113, S116, S127. [DC-02](../descent-completion/directions/DC-directions-02.md). Full positive-coprime, maximum-walk context retained; no minimum-state rooting. No local-only evidence used.

Below assume $L\in\mathcal Z_{u,z}$ and the full R33 gate:

```math
u\ge2^{37},\quad 0<\delta:=\Lambda_{n,u}-1\le2^{-40},\quad
m_{\rm mech}<2^{75},\quad n>152.
```

Local notation (not promoted IDs):

```math
r=\min\operatorname{supp}L,\quad L_r=1,\quad
s=j_r(L)=\lfloor rn/u\rfloor-1\le67,\quad m_0=2^{s-2},
\qquad m=m_0q\ (q>0\text{ odd}).
```

All such bounded trials have the legal first-disagreement prefix of R24. This supplies no later persistence.

## CE-a. Exact first-edit mass hull

Let $h$ be the length of the consecutive-one run beginning at physical position $s$: $g_r=\cdots=g_{r+h-2}=0$, $g_{r+h-1}\ge1$. Define

```math
K^*=L-\mathbf1_{[r,r+h-1]},\quad S_L=S_+(I(L)),\quad
\mu_*:=\min_{a\in\operatorname{Min}_\Gamma I(K^*)}s_+(a),
```

```math
C:=S_+(I(L)\setminus I(K^*))
=m_0\,3^{u-r-h}(3^h-2^h),\qquad B:=S_L-\mu_*.
```

$K^*$ is the greatest legal descendant with $K_r=0$. On this gate $K^*\ne0$, and **$[C,B]$ is the exact interval hull** of masses of proper nonempty descendants with $K_r=0$; both endpoints are attained. Interior spectrum occupancy is NOT asserted.

**Proof.** Within the run, $L_t=1+U_t-U_r$; legality forces every $K_r=0$ descendant below $L_t-1$. Subtracting one on precisely the run remains legal (the exit has $g\ge1$). Sum the geometric series for the removed mass. A singleton minimum of $I(K^*)$ attains $B$. Since $2z>u$, $a_t+a_{t+1}\ge1$; subtracting this run destroys at most two support positions. Thus $\sigma(K^*)\ge\sigma(L)-2>0$ by R33.

Useful gate calibration:

```math
\frac{3^u}{6}<\omega_t<\frac{\Lambda3^u}{3},\qquad
\delta>\frac{u}{6\,2^{75}}\ge\frac1{6\,2^{38}},
```

```math
0<\frac CD<\frac{\Lambda}{8\delta}<2^{38},\qquad
\frac BD>\frac{\sigma(L)-2\Lambda}{48\delta}>5\,2^{63}.
```

**Proof.** The weight bounds follow from $\omega_t=2^{\lfloor tn/u\rfloor}3^{u-1-t}$. Summing gives $m_{\rm mech}>u/(6\delta)$. Also $C<m_0 3^{u-r}<2^n/8$ and $\Lambda<4/3$. Every ideal minimum has column height one (otherwise subtraction of $u$ gives a predecessor), hence $\mu_*<\Lambda3^u/24$; meanwhile $S_L>\sigma(L)3^u/48$. Finally R33 gives $\sigma(L)\ge u/49-1$ and therefore $\sigma(L)-2\Lambda>15\,2^{27}$.

## CE-b. Why the fixed multiplier fails

```math
r\le24\Longrightarrow C\ge m_0\,3^{u-r-1}>m_0D
\Longrightarrow\text{no neutral child at }m=m_0.
```

Indeed $\delta3^{r+1}\le2^{-40}3^{25}<1$ since $3^5<2^8$. This is insufficient removal mass, not a newly excluded zero parent. If the trial reaches R22's four-column interface, its target lies below that completion interval; it is not an internal spectrum hole.

TRA's floor identities exclude $r=25$. For $r\ge26$, $s\ge40$, so

```math
C/D<2^{38}\le m_0\le2^{65}<B/D.
```

Thus the fixed trial passes the **initial first-edit hull** test exactly on the later departure side; actual persistence and later refined hulls remain separate.

## CE-c. Exact first response-step gate

R18 gives $f_r=3^rq$. Steps $0,\ldots,r$ survive iff

```math
k_r=\nu_2(x_r+3^rq)=1,\qquad
2^{g_r+1}\mid3^{r+1}q+1.
```

Since $g_r\in\{0,1,2\}$, this is exactly:

| $r$ parity | $g_r=0$ | $g_r=1$ | $g_r=2$ |
|---|---|---|---|
| even | $q\equiv3\pmod4$ | $q\equiv1\pmod4$ | $q\equiv5\pmod8$ |
| odd | $q\equiv1\pmod4$ | $q\equiv3\pmod4$ | $q\equiv7\pmod8$ |

**Proof.** Before $r$, $f_t=2^{s-j_t}3^tq$ is even, so $k_t=0$. At $r$, use $\nu_2(3x_r+1)=g_r+1$ to determine $x_r\bmod4$ (and mod 8 for $g_r=2$), then impose the two displayed conditions.

For $q=1$, survival requires $g_r=0$ at odd $r$, $g_r=1$ at even $r$. Moreover

```math
r\text{ even},\ a_r=0
\Longrightarrow q=1\text{ fails by response phase }r+1.
```

If $g_r=0$, it fails at $r$. Otherwise $g_r=1$, $L_{r+1}=0$ but $f_{r+1}=(3^{r+1}+1)/4$ is odd, forcing $k_{r+1}>0$. These local gates are phase-blind; they do not manufacture a zero-specific contradiction.

## CE-d. Noncircular early occupancy, one head exception

Set

```math
\mathcal H:=\{L:r=43,\ L_{44}=0\}.
```

For every gated full zero outside $\mathcal H$, some odd $q>0$ satisfies simultaneously

```math
m=m_0q\le m_{\max}(L),\qquad mD\in[C,B],\qquad
\text{R18 survives steps }0,\ldots,r.
```

**Proof.** Choose the least member of CE-c's residue class with $m\ge C/D$. For $s\le62$, it has $m<C/D+8m_0<2^{38}+2^{63}<B/D$. The only larger first shifts are $(s,r)=(65,42),(67,43)$, by TRA's head floors. At $(65,42)$ the least allowed odd factor is at most 5, hence $m\le5\,2^{63}<B/D$. At $(67,43)$, $a_r=0$: $g_r=0$ admits $q=1$; $g_r=1$ is exactly $\mathcal H$. Finally $B\le E(I(L))$ transfers the bound to $m_{\max}$.

This is joint **one-step / first-edit-hull** admission, not occupancy of a refined later completion spectrum. It supplies neither the next cap nor a complete first word, matched return, saturation or neutral child. Minimality was not needed.

## CE-e. Exact finite target for the exception

A full zero in $\mathcal H$ has the reference head with bits $(67,68)$ swapped $01\to10$, and bit 69 equal to 1. Its 70-bit entrance residue is

```math
e=\frac{5969\,2^{67}-1568693}{7153},\qquad
x_L\in\{e+i2^{70}:0\le i\le31\}.
```

**Proof.** S116 supplies the reference entrance $e_{\rm ref}=(7005\,2^{70}-1568693)/7153$. The swapped prefix has 45 ones and numerator change $-3\,2^{67}$, so its entrance changes by $3^{-44}2^{67}\equiv2^{67}\pmod{2^{70}}$. Reduction gives $e=e_{\rm ref}-7\,2^{67}\in(0,2^{70})$; $m_{\rm mech}<2^{75}$ leaves exactly the displayed 32 candidates. These are roots to reject, not asserted cycles.

**Codex candidate numerical phase (not run here):** audit the reduction first; then a bounded certificate search on these 32 roots, $1\le N\le512$, exact shortcut dynamics. Let $A_N$ count odd steps. Reject at first

```math
65A_N-41N\le0.
```

Strict $u/n>41/65$ and periodic canonical ballot legality force the opposite strict inequality for every $N>0$ on a full zero. Budget: at most 16,384 transitions; streamed exact witnesses; separate checker. Apply normal authorization/preregistration rules.

| Outcome | Disposition |
|---|---|
| All 32 certified | Exclude $\mathcal H$ on TRA-HC; CE-d then covers every R33-gated zero. Still only early occupancy, NOT MCC. |
| Residual roots at $N=512$ | Preserve roots/prefixes; horizon-limited, no cycle or impossibility inference. Theory examines the common residual condition. |
| Head/arithmetic mismatch | Stop dependent phase; repair this derivation before claims. |

**Next:** Codex audits mathematics/overlap and integrates accepted content in the owning RR/TRA record. These are source-based specializations and a proposed combined lemma, not a new packing mechanism. Keep DC-02; no direction epoch change. Do not spend an API round assuming universal $q=1$ persistence. Full persistence must track the surviving *family* and its refined attainable masses, or turn a failed population into a genuine parent exclusion.
