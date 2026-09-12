# SZA TID-2 Promotion Proof Audit

Date: 2026-08-08

Status: complete; TID2-P1--TID2-P3 verified and promoted as `SZA-R6`

## 1. Audit Target

This audit checks the tower-to-first-return connector derived in
[`sza-tid2-theory-spike-2026-08-08.md`](./sza-tid2-theory-spike-2026-08-08.md)
for promotion into
[`sparse-zero-avoidance-results.md`](./sparse-zero-avoidance-results.md).
The proposed result has three parts:

1. a terminal APS-R17 tower hit gives the positive integral CTF-R2--CTF-R3
   circuit;
2. at least three top components give a proper adjacent CRT window at a
   minimum entrance; and
3. the CTF-R3b amplitude cap bounds the number of lifts and uniquely pins the
   large-top-rank branch.

The audit checks only theorem validity and scope. It does not reconcile IA
directions, debts, state packets, or other strategy documents.

## 2. Domain And Import Audit

| Interface | Required hypothesis | Verification |
|---|---|---|
| SZA common context to CTF row | $D>0$, $\gcd(n,u)=1$, canonical rooted legal bridge | $D>1$ is stronger; $n=u+z$ and $\gcd(u,z)=1$ give $\gcd(n,u)=1$; the SZA legal language is canonical and rooted. |
| CTF-R2 binary strip | $a_t\in\{0,1\}$ | The lower mechanical increments on $0<z<u$ are binary. |
| APS-R17 terminal identity | $\mathbf q^{[H]}=0$ | APS-R17.2 gives $\mathsf A\mathbf m^{[H]}=\mathbf v^{[H]}$. |
| Positive integral repayment | $\mathsf A\eta=2^{H-L}$ with $D>0$ and $\eta$ integral | Take $\eta=\mathbf m^{[H]}$; positive Green geometry gives positivity and repayment valuation rigidity gives $\nu_2(\eta_t)=H-L_t$. |
| CTF-R2 top peel | positive integral repayment with exact valuations | The preceding row supplies exactly these hypotheses. |
| CTF-R3 contraction | CTF-R2 top-peel domain | Every top entrance has a unique first positive repayment, producing positive contracted sources. |
| CTF-R3b cap | CTF-R3 positive integral circuit | Supplied by the terminal-hit connector. |

No conjectural import is used. Height minimality is retained in the promoted
scope because it is the intended cycle-facing terminal-hit branch, although
none of the connector's algebraic steps uses it.

## 3. Algebraic Verification

### 3.1 Terminal Hit And Top Peel

From APS-R17.2,

```math
\mathbf q^{[H]}=0
\Longrightarrow
\mathsf A\mathbf m^{[H]}
=\mathbf v^{[H]}=2^{H-L}.
```

Thus $\boldsymbol\eta=\mathbf m^{[H]}$ is the CTF dense repayment. Exact
valuations imply:

- if $L_t=H$, then $\eta_t$ is odd and
  $(\eta_t-1)/2\in\mathbb Z_{\ge0}$;
- if $L_t<H$, then $\eta_t$ is even and
  $\eta_t/2\in\mathbb Z_{>0}$; and
- at a top entrance, CTF-R2 legality gives $L_t=H-1$, hence
  $x_i=\eta_t/2\in2\mathbb Z_{>0}+1$.

Therefore $\eta'=(\eta-e^{\mathrm{top}})/2$ is integral and nonnegative,
and all CTF-R2--CTF-R3 conclusions apply without an added integrality or
positivity assumption.

### 3.2 Minimum-Entrance Inequality

For the incoming contracted edge at a minimum entrance,

```math
A_-x_\star-B_-x_-=q_->0,
\qquad
x_-\ge x_\star.
```

Consequently

```math
0<q_-\le(A_--B_-)x_\star.
```

This proves both $A_->B_-$ and the stated lower bound. No sign reversal or
strictness loss occurs.

### 3.3 CRT Orientation And Modulus

The incoming and outgoing equations reduce to

```math
x_\star\equiv A_-^{-1}q_-\pmod{B_-},
\qquad
x_\star\equiv-B_+^{-1}q_+\pmod{A_+}.
```

The signs and endpoint coefficients agree with CTF-R3a. Since
$A_+=2^{p_+}$ and $B_-=3^{d_-}$, their gcd is one and the combined modulus
is exactly $A_+B_-$. When $m_{\mathrm{top}}\ge3$, the two adjacent arcs are
distinct and omit at least one contracted arc, so the radius-one window is
proper.

### 3.4 Lift Count And Large-Rank Branch

CTF-R3b gives $1\le x_\star\le Y_{n,u,H}$. A single residue class modulo
$M=A_+B_-$ has at most

```math
1+\left\lfloor\frac{Y_{n,u,H}}M\right\rfloor
```

representatives in the narrower admissible interval. This intentionally
loose bound remains valid after imposing oddness. CTF-R3b also proves that
$m_{\mathrm{top}}>2r_\star$ makes every radius-$r_\star$ two-sided window
proper and uniquely determining. The promoted statement does not strengthen
that import.

## 4. Exceptional-Branch Audit

| Top rank | Exact status |
|---|---|
| $m_{\mathrm{top}}=1$ | The sole contracted edge is the full-lap identity $Dx_1=q_1^{\mathrm{FR}}$; no proper top-to-top window exists. |
| $m_{\mathrm{top}}=2$ | The adjacent two-sided pair exhausts the contracted circuit. |
| $3\le m_{\mathrm{top}}\le2r_\star$ | The proper radius-one CRT gate is proved, but multiple amplitude lifts may remain. |
| $m_{\mathrm{top}}>2r_\star$ | CTF-R3b gives unique proper-window reconstruction. |

The result therefore does not assert universal proper-window exclusion and
does not imply positive-cycle exclusion.

## 5. Promotion Decision

TID2-P1--TID2-P3 survive the domain, sign, integrality, properness, modulus,
and amplitude audits. They are promoted together as `SZA-R6`, with
quantitative lift count `SZA-R6.6` explicitly labeled **Bound Result.** The
remaining low- and moderate-top-rank languages stay open and form the exact
boundary for the next CRT/amplitude computation.
