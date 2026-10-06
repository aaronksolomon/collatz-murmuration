# SZA Tower--Window Localization Correction Proof Audit

Date: 2026-08-09

Status: complete; corrected localization verified and promoted as `SZA-R12`

## 1. Audit Target

This audit checks the correction preserved as
[`tower-window-localization-correction-theory-return-2026-08-09.txt`](./snapshots/tower-window-localization-correction-theory-return-2026-08-09.txt).
The correction proposes that the one-bit loss proved in `SZA-R10.6` is
exactly matched by a one-bit reduction in the OAC state cap, so the intended
height-independent tower--window localization survives.

The audit checks:

1. the coordinate relating the terminal repayment to a CTF entrance;
2. the dyadic suffix modulus at that coordinate;
3. the OAC-R8 entrance-state cap;
4. the maximal proper backward-block CRT class;
5. the exceptional-arc rank and uniqueness consequences; and
6. the physical-length inequality on the exceptional arc.

## 2. Provenance

The snapshot is byte-identical to the received attachment and has SHA-256

```text
bf480908ef1f9ae1652a538b7bfec1ab0646e6a6c87679f7b7e1a50ce80c522c
```

## 3. Claim Disposition

| Received claim | Disposition | Audited conclusion |
|---|---|---|
| Top-phase connector $y_{t_i}=2x_i+1$ | **Rejected at the CTF entrance index** | A CTF top entrance has $L_{t_i}=H-1$ and satisfies $y_{t_i}=2x_i$. The displayed $2x_i+1$ identity belongs to a top coordinate, not the contracted entrance. |
| Entrance modulus $x_i\bmod 2^{H-1}$ | **Proved with corrected connector** | `SZA-R10.6` gives $x_i\equiv-S_{H,t_i}^{\mathrm{tow}}/2\pmod{2^{H-1}}$. |
| Peeled entrance cap $x_i\le2^{H-1}C_{n,u}$ | **Proved with corrected derivation** | Apply OAC-R8.1 directly to the odd state at $L_{t_i}=H-1$; do not halve a top-phase state. |
| Height-independent uniqueness threshold | **Proved** | The matching powers $2^{H-1}$ cancel from the CRT modulus and state range. |
| Exceptional temporal arc and rank bounds | **Proved** | Failure of the sufficient pin forces $d_i^{\mathrm{omit}}>u-T_3$ and $m_{\mathrm{top}}\le T_3$; if $u>2T_3$, at most one minimum index can fail. |
| Polynomial $T_3=O(\log n)$ bound | **Proved** | Follows directly from OAC-R8.3. |
| Corrected physical-length bound | **Proved** | The entrance cap yields the received $H-1$ inequality. |

Thus the received coordinate explanation needs repair, but its principal
factor-cancellation and localization conclusion survives.

## 4. Coordinate And Modulus Audit

Let the terminal tower state be

```math
\mathbf y:=\mathbf m^{[H]}
=\mathsf A^{-1}\mathbf v(L)\in\mathbb Z_{>0}^u.
```

By `SZA-R6`, the top peel is

```math
\boldsymbol\eta'
=\frac{\mathbf y-\mathbf e^{\mathrm{top}}}{2}.
```

The source CTF entrance convention is explicit in CTF-R2, CTF-R15, and the
TID-2 promotion audit:

```math
L_{t_i}=H-1,
\qquad
e^{\mathrm{top}}_{t_i}=0,
\qquad
x_i=\eta'_{t_i}=\frac{y_{t_i}}2
=X_{t_i}^{\mathrm{odd}}.
\tag{A.1}
```

The received relation $y_{t_i}=2x_i+1$ instead holds when the same peel is
sampled at a top coordinate with $L_t=H$. That coordinate is not the CTF-R3
entrance used by the proper-window circuit.

`SZA-R10.2` gives

```math
y_{t_i}\equiv-S_{H,t_i}^{\mathrm{tow}}\pmod{2^H}.
```

Since $y_{t_i}=2x_i$, exact division by two gives

```math
x_i
\equiv
-\frac{S_{H,t_i}^{\mathrm{tow}}}{2}
\pmod{2^{H-1}},
```

which is exactly `SZA-R10.6`.

## 5. State-Cap Audit

Put

```math
\varepsilon_{n,u}:=n-u\log_2 3,
\qquad
C_{n,u}:=
\frac{2}{3(2^{\varepsilon_{n,u}/u}-1)}.
```

CTF-R15 identifies the entrance amplitude $x_i$ with the actual positive odd
state $X_{t_i}^{\mathrm{odd}}$. OAC-R8.1 applies directly at the entrance
height $L_{t_i}=H-1$:

```math
x_i
\le
\frac{2^{L_{t_i}+1}}
{3(2^{\varepsilon_{n,u}/u}-1)}
=2^{H-1}C_{n,u}.
\tag{A.2}
```

This is the required matching state cap. It does not require the incorrect
top-phase connector, and it retains the non-strict inequality proved in
OAC-R8.1.

## 6. CRT And Exceptional-Arc Audit

Let $i\in\arg\min_jx_j$. For $m_{\mathrm{top}}\ge2$, take the maximal proper
backward block ending at $i$; it contains every contracted arc except arc
$i$. If that omitted arc has ternary exponent $d_i^{\mathrm{omit}}$, then
CTF-R3a gives one class

```math
x_i\pmod{3^{u-d_i^{\mathrm{omit}}}}.
```

Combining it with the tower class gives one CRT class modulo

```math
2^{H-1}3^{u-d_i^{\mathrm{omit}}}.
```

If $3^{u-d_i^{\mathrm{omit}}}>C_{n,u}$, that modulus is strictly larger
than the entire OAC amplitude range in (A.2), so at most one positive
candidate remains. For $m_{\mathrm{top}}=1$, no nonempty proper backward
block exists and the sole index is placed automatically in the exceptional
branch.

With

```math
T_3(n,u):=1+\lfloor\log_3C_{n,u}\rfloor,
```

failure of this sufficient localization criterion implies
$u-d_i^{\mathrm{omit}}<T_3$, hence
$d_i^{\mathrm{omit}}>u-T_3$. Every other arc has positive temporal length,
so $m_{\mathrm{top}}-1\le u-d_i^{\mathrm{omit}}<T_3$ and
$m_{\mathrm{top}}\le T_3$. If $u>2T_3$, two distinct arcs cannot both be
larger than $u-T_3$, proving uniqueness of the exceptional index.

OAC-R8.3 gives $C_{n,u}<(2000/3)n^{14.3}$ and therefore the received
logarithmic bound on $T_3$.

## 7. Physical-Length Audit

For an exceptional omitted arc,

```math
2^{p_i}x_{i+1}-3^{d_i}x_i=q_i^{\mathrm{FR}}>0.
```

Both endpoints are CTF entrance odd states, so $x_i\ge1$ and (A.2) applies
to $x_{i+1}$. Hence

```math
2^{p_i+H-1}C_{n,u}>3^{d_i}.
```

Using $n=u\log_2 3+\varepsilon_{n,u}$ and rearranging proves

```math
n-p_i
<H-1+\log_2C_{n,u}
+\varepsilon_{n,u}
+(\log_2 3)(u-d_i).
```

The received one-bit improvement is therefore correct after the entrance
coordinate is fixed.

## 8. Promotion Decision

The corrected theorem is promoted as `SZA-R12`. It closes the exact
tower--window localization debt: every nonexceptional minimum is pinned to at
most one amplitude, and the failure branch is a logarithmic-rank giant-arc
normal form, with at most one exceptional minimum when $u>2T_3$.

The theorem does not exclude the uniquely pinned amplitude, prove nonzero
holonomy, or close the giant-arc branch. Those obligations remain under the
proper-window gluing/holonomy and primal--dual transversality debts.
