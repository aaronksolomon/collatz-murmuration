# CCA Near-Critical Return Audit

Date: 2026-08-15

Status: verified and integrated; `CCA-R9`--`CCA-R14` promoted; strategy
reconciliation deferred

## Source And Scope

The audited source is the verbatim theory return
[CCA-lift-return-20260815.txt](./snapshots/CCA-lift-return-20260815.txt),
SHA-256
`5a48d282b99e18305e15f90cd1791a77ceb47cfcac9a22ac227aef5c4446b022`,
received in response to
[2026-08-15-CCA-near-critical-lift.md](./prompts/2026-08-15-CCA-near-critical-lift.md).

The audit checks the legal-bridge position convention, canonical IA symbols,
exact algebra, imported hypotheses, numerical specialization, overlap with
existing results, and the scope of the proposed completion problem. The
promoted statements are in
[catalan-cofactor-avoidance-results.md](./catalan-cofactor-avoidance-results.md)
and their numbered derivation is in
[catalan-cofactor-avoidance-proof.md](./catalan-cofactor-avoidance-proof.md).

## Claim Disposition

| Received claim | Audit disposition | Destination |
|---|---|---|
| Strict-record floor identity and positive height lift | **Proved.** The floor step follows from $t\varepsilon_{n,u}/u<\eta_+(t)$ and the lift is the standard numerator formula in bridge heights. The loss identity overlaps `AOP-R21.7` and `AOP-R32.5`; it is not a second endpoint obstruction. | `CCA-R9` |
| Canonical root is the unique least cycle state | **Proved.** The positive affine prefix source and $3^t/2^{j_t}=2^{L_t+\{t\lambda_3\}}>1$ give strict inequality at every later odd phase. | `CCA-R9` |
| Two-sided coprime mechanical envelope | **Proved.** Coprimality permutes $[tz]_u$, and $1\le2^{t\bar\varepsilon_{n,u}}<\Lambda_{n,u}$. This sharpens the coarser `IA-R2.28` and `IA-R7.1` envelopes. | `CCA-R10` |
| Basin-forced row restriction | **Proved conditional on the imported verified basin and `CRF-F7.1`.** The zero bridge must be excluded before using the strict loss from the mechanical floor. | `CCA-R10` |
| Displayed-row $2^{71}\le x_{\min}<2^{75}$ window | **Proved conditional on the imported basin.** The displayed row is the upper convergent immediately following the stated lower convergent. | `CCA-R11` |
| Support-loss and low-height mass bounds | **Proved.** The refined state ceiling additionally imports the coprime cycle-support floor `SDP-R18l`. | `CCA-R11` |
| Positive prefix-cut lift obstruction | **Proved for the displayed canonical wrap-lift family.** The received wording “every positive single-cut monomial lift” was too broad; no classification of all conceivable positive lifts was supplied. | `CCA-R12` |
| Legality-preserving cap, Archimedean tail bound, and dyadic divisibility | **Proved.** Truncation preserves the bridge inequalities, and every changed term begins no earlier than $t_{\mathrm{cap}}(B)$. | `CCA-R13` |
| Height-$80$ thin target on the displayed row | **Proved.** The exact cardinality bound is retained. The received $2^{-144.04}$ density description is only a main-term approximation and is not promoted as an exact inequality. | `CCA-R13` |
| Seventy-six-phase decoder | **Proved.** Terms from phase $76$ onward vanish modulo $2^{76}$, and the Archimedean ceiling below $2^{75}$ turns the congruence into equality. | `CCA-R14` |
| Cap-residue/tail completion alternative | **Exact necessary interface after one repair.** An extension must satisfy $L^{[B]}=K$, not merely $L\ge K$. | open boundary and work ledger |
| Proposed SMT, adversarial cap, and basin-extension probes | **Unpromoted research proposals.** No computation was run as part of this theory audit. | work ledger only |

## Symbol Reconciliation

| Received notation | Canonical integrated notation | Reason |
|---|---|---|
| $\lambda$ | $\lambda_3$ | Maintained universal Collatz slope |
| $\varepsilon$, $\bar\varepsilon$ | $\varepsilon_{n,u}$, $\bar\varepsilon_{n,u}$ | Maintained row-indexed separations |
| $2^\varepsilon-1$ or bare $\delta$ | $\Lambda_{n,u}-1$ | Bare $\delta$ is retired for this object and collides with other live families |
| $X_{\mathrm{mech}}$ | $m_{\mathrm{mech}}(n,u)$ | Canonical mechanical cyclic floor; avoids collision with rational state coordinates $X_j$ |
| $X_{\mathrm{mech}}^+$ | theorem-local $m_{\mathrm{mech}}^+(n,u)$ | Descriptive upper envelope of the canonical floor |
| $\mathscr D_u(L)$ | $\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)/3^u$ | Exact canonical rooted mechanical loss |
| $r_t=[tz]_u$ | direct canonical residue $[tz]_u$ | Bare $r$ is reserved for Knight rank |
| $S_u$ and $W_u^+$ | $\operatorname{Geom}_u^{(-)}$ and its displayed multiple by $\Lambda_{n,u}$ | Avoids the sheet-coordinate base $S$ and an unnecessary second alias |
| $N_{\le h}(L)$ | theorem-local $\operatorname{low}_h(L)$ | Descriptive count; no new persistent base glyph |
| $K^{(B)}$ | canonical truncation $L^{[B]}$ | Reuses the established bridge truncation tower |
| $T_B$ | theorem-local $t_{\mathrm{cap}}(B)$ | Avoids collision with established affine branch maps |
| $R_B$ | $[\rho(L^{[B]})]_D$ | Uses the canonical scalar residue operator and avoids the physical-residue and mechanical-prefix $R$ families |
| $\eta_B$ | theorem-local $\theta_B^{\mathrm{cap}}$ | Avoids the retired per-step expansion alias and makes the cap role explicit |
| $\chi_{76}$ | theorem-local $\operatorname{dec}_{76}(L)$ | Avoids collision with the established Hensel carry quotient $\chi_B$ |
| $\rho_P$ | $\rho(w_{<N})$ | Uses the canonical translation-numerator family without introducing a prefix object named $P$ |
| $\mathscr L_{N,K}$ | $\operatorname{Lift}_{N,K}^{\mathrm{cut}}(w)$ | Descriptive theorem-local operator |

No new persistent symbol was required, so the canonical symbol glossary is
unchanged.

## Independent Algebra And Numerical Checks

The following identities were rederived directly from
$j_t=t+U_t-L_t$ and
$\rho(L)=\sum_t2^{j_t}3^{u-1-t}$:

1. strict-record reduction
   $j_t=\lfloor t\lambda_3\rfloor-L_t$;
2. exact height lift and rooted-loss identity;
3. mechanical residue permutation and geometric sum
   $\operatorname{Geom}_u^{(-)}=[2(1-2^{-1/u})]^{-1}$;
4. prefix-cut identity
   $2^N\operatorname{Lift}_{N,K}^{\mathrm{cut}}
   =3^K\rho(w)+D\rho(w_{<N})$;
5. cap correction, strict $D$-size condition, and
   $2^{t_{\mathrm{cap}}(B)}$ divisibility; and
6. the modular inverse formula defining $\operatorname{dec}_{76}$.

A 100-digit decimal evaluation of the displayed row reproduced:

```text
nu_- - un_- = 1
epsilon       = 1.296484925663019818599214158...e-12
epsilon/u     = 9.427058479030786579868918700...e-24
Lambda - 1   = 8.986548708621962606897755954...e-13
m_mech lower = 3.679778065872192568104788757...e22
m_mech upper = 3.679778065875499418587376675...e22
support loss = 1.731291270741814901125379349...e14
low_3 bound  = ceil(176343261.7417...) = 176343262
low_4 bound  = ceil(3370832655.8057...) = 3370832656
t_cap(43)    = 76
t_cap(80)    = 139
theta_80     = 0.030438410745900910326866872...
```

An independent exact-rational small-row check enumerated all seven legal
bridges on the strict-record row $(n,u)=(8,5)$. For every profile it verified
the strict-record position formula, the least-root inequalities, every
physical prefix-cut identity, and the cap bounds/divisibility for
$B\in\{0,1,2\}$. The mechanical identities were also checked on the larger
strict-record row $(65,41)$. These are audit checks, not promoted finite
results.

These checks support the displayed conservative decimal inequalities; the
theorems themselves are the exact symbolic formulas.

## Promotion Boundary

`CCA-R9`--`CCA-R14` are analytic results and are indexed as such. The return
does not exclude the first surviving row, prove a bounded non-prefix signed or
global lift, establish cap-residue avoidance, establish tail
nonrealizability, or show that compatible 76-phase prefixes are absent. Its
probe proposals and preference for the cap target remain in the append-only
work ledger. No directions file, debt matrix, state packet, root TODO, or
broader navigation document is changed in this integration pass.
