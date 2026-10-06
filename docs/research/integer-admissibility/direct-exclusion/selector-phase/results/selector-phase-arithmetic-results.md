# Selector Phase — Arithmetic and Contact Results

Date: 2026-07-18  
Status: canonical results extracted from the frozen selector-phase program

This file continues the canonical SP sequence begun in
[`selector-phase-results.md`](selector-phase-results.md).  It records the
AB-specific selector reductions, terminal-carry certificate, and local
cap/contact algebra.  Every result is scoped exactly; in particular,
computer-assisted finite certificates are not promoted to uniform theorems.

Throughout this file, $\mathcal M_p$ is the canonical selector harmful-middle
set (historically $H_p$), $Y_b$ is the entrance value, and
$I_p=[\alpha_p,\beta_p]\cap\mathbb Z$ is the centered active cell.

## Selector alignment

### SP-R13 — Selector-Alignment Equivalence

Let

```math
\Pi_p=3^{o_p},
\qquad
r_Q\equiv 2^{-\ell_p}c_p\pmod{\Pi_p},
\qquad
W_p=\beta_p-\alpha_p+1,
```

and

```math
\tau_p=[\beta_p-r_Q]_{\Pi_p}.
```

In the one-residue active-window regime,

```math
\mathcal M_p
=I_p\cap(r_Q+\Pi_p\mathbb Z),
\qquad
\mathcal M_p=\varnothing
\iff
\tau_p\ge W_p.
```

*By parametrizing the active cell backward from $\beta_p$ and asking whether
one of the offsets $0,\ldots,W_p-1$ is congruent to $\tau_p$.*

**Status:** Proved equivalence.  Historical aliases: Selector Alignment,
D2 empty-$H_p$, and L5 selector-separation equivalence.

This equivalence does not prove that $\mathcal M_p$ is empty. It reduces that
question, under the stated one-residue active-window hypotheses, to the exact
inequality $\tau_p\ge W_p$; supplying those hypotheses and proving the
inequality remain separate obligations in every application.

## Floor-phase reductions

At the AB floor-minimum phase $p^*$, put

```math
N=m_AD=\rho_A^{\min},
\qquad
N=hD+r,
\quad
h=\lfloor m_A\rfloor,
\quad
0\le r<D,
```

and

```math
M=2^{n-p^*},
\qquad
X=[N3^{-u}]_M,
\qquad
T=[X+h]_M,
\qquad
L=\left\lceil\frac{11h}{100n}\right\rceil.
```

### SP-R14 — Floor-Phase Normal Form

```math
\mathcal M_{p^*}=\varnothing
\iff
T\ge L.
```

Equivalently, selector failure is

```math
[r3^{-u}]_M<L.
```

*By reducing the entrance congruence and active-cell endpoints at the exact
AB floor-minimum phase.*

**Status:** Proved.

### SP-R15 — Top-Interval and Defect-Residue Forms

When $h<M$,

```math
T<L
\iff
X\in[M-h,M-h+L-1].
```

Without changing the failure event,

```math
T<L
\iff
\exists\,0\le s<L:
r\equiv3^us\pmod M
\iff
\exists\,0\le s<L:
r+sD\equiv0\pmod M.
```

*By expanding the modular wrap in $T=[X+h]_M$ and using
$3^u\equiv-D\pmod M$.*

**Status:** Proved.  Historical alias: top-interval reformulation / exact
failure criterion.

### SP-R16 — No-Wrap Lemma

```math
X+h<M
\Longrightarrow
T=X+h\ge h\ge L.
```

Thus failure requires a wrap.

*By $L=\lceil11h/(100n)\rceil\le h$ for $h\ge1$, with the $h=0$ case
immediate.*

**Status:** Proved.

### SP-R17 — Corrected Beatty Formula

Let $q_j=\lfloor jn/u\rfloor$, so $q_0=0$, and let
$\ell=n-p^*$.  Then

```math
X\equiv
\sum_{q_j<\ell}
2^{q_j}[3^{-1-j}]_{2^{\ell-q_j}}
\pmod{2^\ell}.
```

In particular, $X$ is odd.

*By expanding the mechanical numerator in Beatty support positions and
reducing each term modulo $2^\ell$; the $j=0$ term is odd and all later terms
are even.*

**Status:** Proved.  The older indexing with
$\lfloor(j+1)n/u\rfloor$ and the resulting positive valuation claim are
false; see SP-N1 below.

### SP-R18 — Christoffel Concatenation Recurrence

Under Christoffel concatenation
$(n,u)=(n_1+n_2,u_1+u_2)$,

```math
X(n,u;\ell)
\equiv
X(n_1,u_1;\ell)
+2^{n_1}3^{-u_1}X(n_2,u_2;\ell)
\pmod{2^\ell}.
```

*By splitting the Beatty-supported numerator into the first factor and its
shifted second factor.*

**Status:** Proved for $X$; no closed recurrence for $T$ follows without a
transformation law for $p^*$ and $h$.

### SP-R19 — $D<M$ Criterion

For $\varepsilon=n-u\log_2 3$,

```math
D<M
\iff
p^*<-log_2(1-2^{-\varepsilon}).
```

*By dividing $2^n-3^u<2^{n-p^*}$ by $2^n$ and taking base-two logarithms.*

**Status:** Proved equivalence; the required uniform bound on $p^*$ was not
proved.

### SP-R20 — Hensel One-Candidate Reduction

Let $m\ge1$, $1\le H<2^m$, and define a depth-$m$ top-deficit hit of
height $H$ to mean

```math
\exists e\in\{1,\ldots,H\}:
N+e3^u\equiv0\pmod{2^m}.
\tag{SP-R20.1}
```

In the floor-phase application, $m=n-p^*$ and the relevant deficit height
$H$ must be supplied by the preceding exact interval shift; this lemma alone
does not identify (SP-R20.1) with selector failure.  Put

```math
h_0=\lceil\log_2(H+1)\rceil,
\qquad
e_h=[-N3^{-u}]_{2^{h_0}}.
```

The hit (SP-R20.1) is equivalent to

```math
1\le e_h\le H
\quad\text{and}\quad
v_2(N+e_h3^u)\ge m.
```

Here $v_2(0)=+\infty$.

Thus after $h_0$ low bits there is at most one deficit candidate.

**Proof.** Since $2^{h_0}>H$, at most one integer in $[1,H]$ is congruent to
$-N3^{-u}$ modulo $2^{h_0}$, namely $e_h$ when it lies in that interval.
Because $H<2^m$, one has $h_0\le m$.  The candidate lifts to the required
depth precisely when
$N+e_h3^u\equiv0\pmod{2^m}$, equivalently when the displayed valuation is at
least $m$. $\square$

**Status:** Proved as an intrinsic congruence reduction.  Any selector-facing
use must separately state the exact change of variables that supplies its
deficit interval and $H$.

### SP-R21 — Backward Deficit Ray

Let $E_u=[-N3^{-u}]_{2^m}$.  If $E_u=e\le H$ and $3^re<2^m$, then

```math
E_{u-r}=3^re.
```

*By multiplying the defining congruence by $3^r$ and using the no-wrap size
hypothesis.*

**Status:** Proved.

### SP-R22 — Forbidden Discrete-Log Set

Assume $m\ge3$ and let
$\langle3\rangle_m\subseteq(\mathbb Z/2^m\mathbb Z)^\times$ be the cyclic
subgroup generated by $3$, which has order $2^{m-2}$.  For odd $N$ and odd
$e$, the fixed-deficit congruence

```math
N+e3^u\equiv0\pmod{2^m}
\tag{SP-R22.1}
```

has no solution in $u$ unless

```math
-Ne^{-1}\in\langle3\rangle_m.
\tag{SP-R22.2}
```

When (SP-R22.2) holds, define $\log_3$ as the inverse of
$v\mapsto3^v$ from $\mathbb Z/2^{m-2}\mathbb Z$ to
$\langle3\rangle_m$.  Then (SP-R22.1) is equivalent to

```math
u\equiv\log_3(-Ne^{-1})\pmod{2^{m-2}}.
```

Hence the forbidden classes are

```math
\mathcal L_{N,H}
=
\left\{
\log_3(-Ne^{-1})\bmod2^{m-2}:
1\le e\le H,
\ e\equiv N\pmod2,
\ -Ne^{-1}\in\langle3\rangle_m
\right\}.
```

**Proof.** For odd $e$, (SP-R22.1) is equivalent to
$3^u\equiv-Ne^{-1}\pmod{2^m}$.  The left side lies in
$\langle3\rangle_m$, proving the necessary membership condition.  On that
subgroup, exponentiation by $3$ is a cyclic isomorphism with exponent period
$2^{m-2}$, which gives the stated class and its converse. $\square$

**Status:** Proved for $m\ge3$ in the displayed subgroup domain.  Depths
$m<3$ require separate direct treatment and are not represented by the
modulus $2^{m-2}$.

### SP-R23 — LD/$M$ Sufficient Exclusion

If

```math
D<M,
\qquad
LD\le M,
\qquad
r\ne0,
```

then

```math
\mathcal M_{p^*}=\varnothing.
```

*By SP-R15: $s=0$ would force $r=0$, while for $1\le s<L$ one has
$[-sD]_M=M-sD\ge D>r$.*

**Status:** Proved sufficient lemma. It closed none of the tested
theorem-scope rows and is not a primary route.

## Terminal-carry finite certificate

The following chain is exact through SP-R27.  SP-R28--SP-R29 are
computer-assisted only over the explicitly certified finite language and row
envelope.

### SP-R24 — Signed-Window Equivalence

Retain the positive-$D$ floor-phase setup and put $M=2^m$.  Since $D$ is odd,
define

```math
\eta_m=[rD^{-1}]_M\in\{0,1,\ldots,M-1\},
```

and let $\eta_m^{\pm}\in(-M/2,M/2]$ be its signed representative.  Assume

```math
1\le L,
\qquad
L-1<\frac M2=2^{m-1}.
\tag{SP-R24.1}
```

Then floor-selector failure is equivalent first to

```math
\eta_m\in\{0\}\cup[M-L+1,M-1],
\tag{SP-R24.2}
```

and hence to the signed terminal residue lying in

```math
\boxed{\eta_m^{\pm}\in[-L+1,0].}
\tag{SP-R24.3}
```

**Proof.** By SP-R15, failure is equivalent to some $0\le s<L$ satisfying
$r+sD\equiv0\pmod M$.  Multiplication by $D^{-1}$ gives
$\eta_m\equiv-s\pmod M$, which is $0$ for $s=0$ and $M-s$ for
$1\le s<L$.  This proves (SP-R24.2) in both directions.  Under (SP-R24.1),
each $M-s$ in that interval has the unique signed representative $-s$, so
(SP-R24.2) is equivalent to (SP-R24.3). $\square$

**Status:** Proved under the explicit positive-$D$ setup and small-window
hypothesis (SP-R24.1).  SP-R27--SP-R29 inherit this hypothesis whenever they
invoke the signed-window reduction.  Historical alias: Terminal-Carry Lemma
A.

### SP-R25 — Terminal Beatty Decomposition

At the terminal active support index $J$, the residue decomposes as

```math
\eta_m=a_J+2^{q_J}\kappa_J,
```

where $a_J$ is the lower residue and $\kappa_J$ is the high shifted carry;
the old support enters through a single carry state.

*By splitting the corrected Beatty sum at the terminal support depth.*

**Status:** Proved exact decomposition.  Historical alias: Terminal-Carry
Lemma B.

### SP-R26 — Exact Prefix-Carry Transition

Let $B_i=m-q_i$, let
$\beta_i=[3^{-1-i}]_{2^{B_i}}$, and write the terminal prefix-defect residue
as

```math
\mathcal A_i^{\mathrm{term}}
=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i}.
```

If $g=q_{i+1}-q_i\in\{1,2\}$, then

```math
\begin{aligned}
B_{i+1}&=B_i-g,\\
\beta_{i+1}&=[3^{-1}\beta_i]_{2^{B_{i+1}}},\\
\kappa_{i+1}
&=\left[
\left\lfloor\frac{\kappa_i}{2^g}\right\rfloor
-\beta_{i+1}
\right]_{2^{B_{i+1}}}.
\end{aligned}
```

*By separating the newly appended Beatty block from the old prefix and
performing Euclidean division by the new power of two.*

**Status:** Proved exact recurrence.  Historical alias: Terminal-Carry Lemma
C.

### SP-R27 — Boundary-Pair Localization and Suffix Forcing

Under the hypotheses of SP-R24--SP-R26, danger localizes to two terminal
boundary pairs:

```text
zero: kappa_J = 0 and a_J = 0;
top:  kappa_J is maximal and the terminal complement is at most L-1.
```

The zero pair forces every appended terminal block to be zero; the top pair
forces every active high-scale block to be maximal.

More precisely, for $g=q_{i+1}-q_i$,

```math
a_{i+1}=a_i+2^{q_i}(\kappa_i\bmod2^g),
```

and with $c_i=2^{q_i}-a_i$,

```math
c_{i+1}
=c_i+2^{q_i}\bigl(2^g-1-(\kappa_i\bmod2^g)\bigr).
```

*By the terminal decomposition and the exact lower-residue/complement
updates.*

**Status:** Proved exact.  Historical aliases: Lemma D.1 and Lemma E.

### SP-R28 — Symbolic Finite-State Descent Certificate

For

```text
4 <= n <= 10000,
terminal_language_mode = beatty-observed-factors,
state_bits = 12,
certificate_bound = 12,
```

on the `19` positive-$D$ canonical convergent rows returned by
`load_canonical_convergent_rows` in this range, with both terminal branches and
terminal radius `auto-active-plus-12`,

the full-bad symbolic subgraph on states

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12
```

has `26` bad nodes, `7` bad edges, no bad SCC or cycle, a strictly decreasing
rank on every bad edge, and maximum observed bad $q$-span `4`.

The extractor materializes `109` candidate edges: `107` enter the certified
observed-factor graph and `2` are recorded separately as rejected
`unobserved_gap_factor` edges.  Neither rejected edge is bad.

*By the extracted JSON certificate and deterministic rank checker.*

**Status:** Computer-assisted proved over the stated finite row envelope and
certified observed-factor language; not a uniform all-row theorem.  Historical
alias: Terminal-Carry Lemma F.

Primary artifacts:

- `working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json`
- `working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv`
- `working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv`
- `working_data/floor_phase_theorem_scope_audit_summary_n10000.csv`

Verifier:

```bash
uv run python tools/extract_lemma_f_symbolic_proof.py \
  --min-n 4 --max-n 10000 --state-bits 12 --certificate-bound 12 \
  --branch both --terminal-language beatty-observed-factors \
  --terminal-radius auto-active-plus-12
```

The generated JSON records the exact input rows and all scope parameters.  The
similarly named certificate under `working_data/floor_phase/` is from a later,
larger frontier run (it is byte-identical to the saved $n=24727$ checkpoint)
and is not the SP-R28 artifact.

### SP-R29 — Finite Terminal Boundary Exclusion

Each of the `19` positive-$D$ canonical convergent rows in the SP-R28
certificate scope $4\le n\le10000$ has

```math
\mathcal M_{p^*}=\varnothing.
```

*By SP-R24--SP-R27, a hit forces a terminal zero- or top-boundary pair. The
row-level verifier computes both exact boundary flags and finds both equal to
zero on every certified row. It also verifies the implemented row hypotheses
and SP-R28 certificate-bound applicability row by row; SP-R24--SP-R27 are
imported as proved results, not replaced by hard-coded flags.*

**Status:** Computer-assisted proved in the exact SP-R28 certified scope only.

Scope verifier:

```bash
uv run python tools/audit_theorem_scope.py \
  --positive-d-only --min-n 4 --max-n 10000 \
  --state-bits 12 --certificate-bound 12 \
  --terminal-radius auto-active-plus-12 --progress-every 1
```

## Endpoint and cap algebra

### SP-R30 — Transport-Collapse Identity

For transport parameters $a_t^{\mathrm{tr}}=2^{\ell_t}/\Pi_t$ and
$b_t^{\mathrm{tr}}=c_t/\Pi_t$, and AB entrance coordinate $\Omega$, one has

```math
\frac{X_A(t)+b_t^{\mathrm{tr}}}{a_t^{\mathrm{tr}}}=\Omega.
```

Consequently
$b_t^{\mathrm{tr}}=a_t^{\mathrm{tr}}\Omega-X_A(t)$, so endpoint residuals
reduce to slopes and centered heights.

*By the affine transport of the AB orbit from phase $t$ to the entrance.*

**Status:** Proved identity.

### SP-R31 — Primary-Floor D1 and Harmless Ties

At the exact AB floor-minimum primary phase $p$, $h_p=0$.  If
$m_p=\lfloor\widehat U_p\rfloor$ and
$\theta_p=\{\widehat U_p\}$, then every order competitor with
$a_i^{\mathrm{tr}}<a_p^{\mathrm{tr}}$ has residual

```math
h_i+(a_p^{\mathrm{tr}}-a_i^{\mathrm{tr}})\theta_p\ge0,
```

and every center competitor has residual

```math
\sigma m_A+(a_p^{\mathrm{tr}}-a_i^{\mathrm{tr}})\theta_p\ge0.
```

If another phase also has height zero, its rational cap ties the primary cap
and the integer floors agree.

*By SP-R30 and substitution of $h_p=0$ into the exact endpoint residuals.*

**Status:** Proved for the exact floor-minimum primary phase; the floor-gate
finite front is external.  Historical aliases: D1 primary case and harmless
tie lemma.

### SP-R32 — Cap Contact-Height Identity

For

```math
d=D2^{\ell_p},
\qquad
N=3^{o_p}\rho_A^{\min}+Dc_p,
\qquad
P_p^{\mathrm{cap}}=dY_b-N,
```

one has

```math
P_p^{\mathrm{cap}}=3^{o_p}D\bigl(q_p(Y_b)-m_A\bigr).
```

Thus $P_p^{\mathrm{cap}}>0$ is exactly the right-side cap branch
$q_p(Y_b)>m_A$.

*By substituting
$q_p(Y_b)=(2^{\ell_p}Y_b-c_p)/3^{o_p}$ and
$\rho_A^{\min}=Dm_A$.*

**Status:** Proved identity; historically conditional only when used inside a
positive-$D$ transport branch.

### SP-R33 — Singleton-Range Right-Side Exclusion

Assume one-window bounds

```math
0\le Y_b<M,
\qquad
0\le\alpha_p\le\beta_p<M,
\qquad
W_p=\beta_p-\alpha_p+1.
```

If $Y_b>\beta_p$, then

```math
1\le Y_b-\beta_p\le M-W_p,
```

so $Y_b\notin I_p$.

*By ordinary order in the fundamental interval $[0,M)$.*

**Status:** Proved under the one-window hypotheses.  Historical alias: Cap-3
singleton range.

### SP-R34 — P-Side Interval Equivalence

With $N=d\beta+s$, $0\le s<d$, and
$P^{\mathrm{cap}}=dY_b-N$, under the SP-R33
one-window hypotheses,

```math
Y_b\notin[\alpha,\beta]
\iff
1\le[Y_b-\beta]_M\le M-W
\iff
1\le[P^{\mathrm{cap}}]_{dM}\le(M-W)d.
```

*By multiplying the circular offset by $d$ and accounting for the remainder
$s=N-d\beta$.*

**Status:** Proved equivalence.

### SP-R35 — Two-Contact Elimination Identity

If two contacts have

```math
\Gamma_i
=3^{o_i}\rho_i^A-D(2^{\ell_i}Y_b-c_i),
\qquad
\Gamma_j
=3^{o_j}\rho_j^A-D(2^{\ell_j}Y_b-c_j),
```

then the common entrance cancels:

```math
\Xi_{i,j}
:=
2^{\ell_j}3^{o_i}\rho_i^A
-2^{\ell_i}3^{o_j}\rho_j^A
+D(2^{\ell_j}c_i-2^{\ell_i}c_j)
=2^{\ell_j}\Gamma_i-2^{\ell_i}\Gamma_j.
```

*By multiplying the two contact equations by the opposite powers of two and
subtracting.*

**Status:** Proved identity; the theorem forcing two useful contacts is open.

### SP-R36 — Negative-Reset Exit

Let $\sigma_i=X_A(i)-q_i$.  If the last mismatch before a small positive
contact $t$ is a negative reset $(w_i^{\mathrm{AB}},w_i)=(0,1)$ and the
intervening segment is same-branch, then

```math
\sigma_p=\frac23\sigma_{p+1}+\frac13(2X_A(p)+1).
```

Under the stated hard-branch floor-loss bound
$m_A-m(w)\le K_\Delta m_A/n$, this gives

```math
G_A^-(w)>\frac23-\frac{K_\Delta}{n}.
```

*By reversing the one-step signed-kernel recurrence at the last negative
reset and converting the resulting profile gap to centered damage.*

**Status:** Proved conditional on the displayed floor-loss hypothesis.

### SP-R37 — Positive-Reset Shield Identity

If the last mismatch is a positive reset
$(w_p^{\mathrm{AB}},w_p)=(1,0)$ and the intervening segment is same-branch,
put

```math
A(p+1,t)=\prod_{i=p+1}^{t-1}\frac{1+2w_i}{2}.
```

Then

```math
q_p-X_A(p)
=2X_A(p)+1-2\frac{\sigma_t}{A(p+1,t)}.
```

In particular, if $A(p+1,t)\ge4\kappa/n$ and
$0<\sigma_t\le\kappa m_A/n$, then

```math
q_p-X_A(p)
\ge
\left(\frac32+2\frac{h_A(p)}{m_A}\right)m_A+1.
```

*By transporting $\sigma$ homogeneously from $p+1$ to $t$ and reversing the
positive-reset recurrence.*

**Status:** Proved identity and conditional bound; routing the shield to an
exclusion remains open.

## Canonical negative result

### SP-N1 — Corrected Floor-Phase Valuation

The historical claim $v_2(X)=1$ (and the earlier positive Beatty-index
variant) is false.  With the correct indices $q_j=\lfloor jn/u\rfloor$,
SP-R17 shows $X$ is odd, so

```math
v_2(X)=0.
```

*By the odd $q_0=0$ contribution in SP-R17; row $(35,22)$ gives the exact
check $X\equiv5\pmod{64}$.*

**Status:** Falsified historical claim; corrected theorem proved.

## Withheld claims and open interfaces

The source review found the following claims named as proved in the older
theory-library table but not supported by a completed derivation at their
working-note source.  They receive no SP result code until reconciled.

| Claim | Canonical status | Reason |
|---|---|---|
| D3.5 adjacent-transition classification | Withheld | The source still labels its local proof as required and leaves transition matching among the immediate tasks. |
| Reduced-gap D3 criterion as a theorem | Withheld | Exact diagnostic form exists, but the harmful-middle hypotheses and endpoint margins are not closed. |
| L5B high-endpoint branch as a global theorem | Conditional only | Local endpoint algebra is available; theorem-scope suffix and D3 routing remain open. |
| General D1 endpoint dominance | Withheld outside $h_p=0$ | SP-R31 proves the exact floor-minimum primary case only. |
| Universal terminal boundary exclusion | Not claimed | SP-R29 is limited to the 19 certified positive-$D$ canonical convergent rows with $n\le10000$. |

## Provenance map

| Canonical results | Principal historical sources |
|---|---|
| SP-R13 | [`l5-selector-separation-equivalence.md`](../../abc/layer2/floor-phase-work/reference/l5-selector-separation-equivalence.md), [`d1-d3-pivot-and-selector-crux.md`](../../abc/layer2/d1-d3-work/reference/d1-d3-pivot-and-selector-crux.md) |
| SP-R14--SP-R23, SP-N1 | [`floor-phase-selector-work.md`](../../abc/layer2/floor-phase-work/work/floor-phase-selector-work.md) |
| SP-R24--SP-R29 | [`terminal-carry-rigidity-proof-work.md`](../../abc/layer2/floor-phase-work/work/terminal-carry-rigidity-proof-work.md), [`lemma-f-automaton-summary.md`](../../abc/layer2/floor-phase-work/reference/lemma-f-automaton-summary.md) |
| SP-R30--SP-R31 | [`d1-work.md`](../../abc/layer2/d1-d3-work/work/d1-work.md) |
| SP-R32--SP-R34 | [`lemma5-cap3-followon-spike.md`](../lemma5-work/reference/lemma5-cap3-followon-spike.md) |
| SP-R35 | [`lemma5-two-contact-phase-program.md`](../lemma5-work/reference/lemma5-two-contact-phase-program.md) |
| SP-R36--SP-R37 | [`lemma5-positive-reset-bridge.md`](../lemma5-work/reference/lemma5-positive-reset-bridge.md) |
