# CTF Sparse-Defect Theory Return Proof Audit

Date: 2026-07-31

Status: proof, dependency, overlap, and symbol audit complete; CTF-R17c and
CTF-R18--CTF-R19a promoted after repair

Byte-exact theory return:
[`ctf-sparse-defect-theory-return-2026-07-31.txt`](./snapshots/ctf-sparse-defect-theory-return-2026-07-31.txt)

Source SHA-256:
`0a6d28c3a31fa741d97501aada74615e4af7784c63947d400ecdc06f643cc9c1`

Active work ledger:
[`cap-tower-first-return-work-05.md`](./cap-tower-first-return-work-05.md)

Promoted theorem layer:
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)

## 1. Audit Boundary

The return was checked against CTF-R3b, CTF-R15--CTF-R17b, CC-R11,
IA-R9.0, the imported verified basin below $2^{71}$, NDC-R10, and the
canonical symbol glossaries. Two independent proof passes and one
independent overlap/symbol pass were reconciled.

No row search or empirical probe was needed. Small exact-integer and rational
checks were used only to certify displayed constants.

## 2. Claim Disposition

| Received claim | Audited disposition | Repository action |
|---|---|---|
| No lower-mechanical $(10)^4$ factor | Proved after replacing the incomplete phase-wrap argument | CTF-R18 |
| $m\le4e\le4\sigma$ and $H+5\sigma\ge z+1$ | Proved from CTF-R18 and CTF-R15a | CTF-R18 |
| Minimum-to-first-maximum ascent with gap mass at most $\sigma$ | Proved after making level multiplicities explicit | CTF-R18a |
| Zero-gap divisibility and slack amplification | Proved using the state-dependent CTF-R3b amplitude bound | CTF-R18b |
| $\Gamma_{\mathrm{run}}<15.3\log_2u+26$ | Proved from CC-R11 with an exact constant bound | CTF-R18b |
| $\sigma\ge40$ on a hypothetical nontrivial positive cycle | Proved after exact slope, endpoint, and derivative certification | CTF-R18c |
| Logarithmic asymptotic slack floor | Proved after adding the missing case split | CTF-R18c |
| Fewer than $35\sigma/4$ positive-gap defects | Proved; this is the new coarea-to-descent coupling | CTF-R19 |
| Contracted defect recurrence | Correct but already contained in sign-general NDC-R10 | Imported into CTF-R19, not claimed as new algebra |
| At most $\sigma$ ascent tokens | Proved as a collision-free unit-coefficient token-set identity | CTF-R19 |
| One-defect exclusion | Proved only on the hypothetical-cycle branch | CTF-R19a |
| Two-defect formula | Correct NDC-R10 specialization; no rank-two exclusion follows | Recorded in CTF-R19a as an exact open boundary |
| Large-row exclusion of the two relaxed $\mathsf S^s\mathsf E^r$ families | Proved for every declared eligible row with $n\ge232$ | CTF-R17c |
| Terminal-case interpretation and proposed defect trichotomy | Interpretive or strategic; the proposed trichotomy is not exhaustive as written | Work ledger only |

No empirical-result entry is warranted.

## 3. Symbol Reconciliation

The received bare $\alpha=z/u$ conflicts with CTF-R3b's established local
$\alpha=2^{1/u}$. The promoted results use

```math
\zeta:=\frac zu.
```

The received $K$ conflicts with bridge-complexity notation and is not the
exceptional-skeleton rank. The promoted defect count is

```math
r_{\mathrm{def}}(L):=\#\{t:g_t>0\}.
```

At successive positive-gap sites $\tau_i$, the promoted defect data are

```math
h_i^{\mathrm{def}}:=g_{\tau_i},
\qquad
d_i^{\mathrm{def}}
\in\{1,\ldots,u\},
\qquad
d_i^{\mathrm{def}}
\equiv\tau_{i+1}-\tau_i\pmod u,
\qquad
\ell_i^{(0)}:=d_i^{\mathrm{def}}-1,
```

so $d_i^{\mathrm{def}}$ is the least-positive cyclic representative and is
$u$, not zero, in defect rank one.

and the shifted state is

```math
W_i^{\mathrm{def}}
:=\frac{X_{\tau_i}^{\mathrm{odd}}+1}{2}.
```

The received $\Theta_i$ is not retained because $\Theta_I$ already denotes
interval contraction. The full-lap quantity is written descriptively as
$q_{\mathrm{lap},i}^{\mathrm{def}}=DW_i^{\mathrm{def}}$. The token expansion
uses a finite set $\mathcal T_I^{\mathrm{def}}$ and the phrase “positive
$\{2,3\}$-unit token sum”; “$S$-unit” would collide with the standard tile
$\mathsf S$.

## 4. Proof Repairs And Exact Certificates

### 4.1 Four-standard prohibition

Put $\zeta=z/u$. Positive determinant and $3^7>2^{11}$ give

```math
1+\zeta>\log_2 3>\frac{11}{7},
\qquad
\zeta>\frac47.
```

If $(10)^4$ occurred, its final length-seven factor would be $0101010$ and
would contain three ones. Every length-seven factor of the lower-mechanical
word contains

```math
\left\lfloor x+7\zeta\right\rfloor\ge4
```

ones for some $0\le x<1$, a contradiction. This avoids the received proof's
unstated no-wrap step.

### 4.2 Slack-localized ascent

For $\Delta_j=L_{j+1}-L_j$, legality gives the pointwise identity

```math
g_j
=
\left(a_j-\mathbf1_{\{\Delta_j=1\}}\right)
+(-\Delta_j)_+.
```

The first term is the unused mechanical-one indicator. Downward jumps are
counted with level multiplicity:

```math
(-\Delta_j)_+
=
\sum_{h=1}^{H-1}
\mathbf1_{\{L_{j+1}<h\le L_j\}}
```

on a minimum-to-first-maximum interval. Its complementary path supplies at
least one downward exit at every lower level, leaving at most $c_h-1$ inside
the selected ascent. CTF-R15a's exact coarea identity then gives the claimed
gap-mass bound.

### 4.3 Zero gaps and amplification

On a zero-gap run,

```math
2^\ell(X_{s+\ell}^{\mathrm{odd}}+1)
=
3^\ell(X_s^{\mathrm{odd}}+1),
```

so $2^\ell\mid X_s^{\mathrm{odd}}+1$. CTF-R3b and CTF-R16 give

```math
X_s^{\mathrm{odd}}
\le\frac{2^{L_s}}{c_{\mathrm{amp}}},
\qquad
0<c_{\mathrm{amp}}<\frac12,
```

which proves the zero-run bound. Mechanical interval balance and the fact
that positive-gap edges cannot raise $L$ then give the geometric affine
iteration in CTF-R18b.

CC-R11 gives

```math
c_{\mathrm{amp}}
>
0.003(\log2)2^{-13.3}u^{-15.3}.
```

The additive constant is certified by

```math
\frac{7\,2^{13.3}}{0.003\log2}
<3500\,2^{13.3}<2^{25.3}<2^{26},
```

using $\log2>2/3$.

### 4.4 Exact cycle-domain slack floor

For $x=(3\cdot2^{71})^{-1}$,

```math
(1+x)^{17}<\frac{33}{32},
```

because $17x<1/33$ and the binomial coefficients are bounded by $17^k$.
The exact integer comparison

```math
33\cdot3^{17}
=4{,}261{,}625{,}379
<4{,}294{,}967{,}296
=32\cdot2^{27}
```

then proves $n/u<27/17$ on the imported verified-basin branch.

Put $u_*=137{,}500{,}000{,}001$. The further exact checks are

```math
27^{40}<111{,}000{,}000\cdot17^{40},
\qquad
u_*<2^{38},
```

and

```math
\left(15.3\cdot38+\frac{111}{4}\right)
111{,}000{,}000
=67{,}615{,}650{,}000
<78{,}571{,}428{,}378
=\frac{4u_*}{7}+1-195.
```

For the all-$u$ step,

```math
\frac{15.3}{u_*\log2}
\left[
\left(\frac{27}{17}\right)^{40}-1
\right]
<
\frac{2{,}547{,}450{,}000}{137{,}500{,}000{,}001}
<\frac1{50}<\frac47.
```

Thus the lower-minus-upper envelope is already positive at $u_*$ and is
strictly increasing. The received decimal endpoint and “linear versus
logarithmic” sentence are not used.

### 4.5 Descent overlap and defect-root cosets

The exact NDC-R10 crosswalk is

| CTF defect coordinate | NDC-R10 coordinate |
|---|---|
| $r_{\mathrm{def}}$ | positive-gap count $\delta$ |
| $h_i^{\mathrm{def}}$ | $h_i$ |
| $d_i^{\mathrm{def}}=\ell_i^{(0)}+1$ | $d_i$ |
| $2W_i^{\mathrm{def}}=X_{\tau_i}^{\mathrm{odd}}+1$ | shifted magnitude $s_i$ |
| determinant sign | $+1$ |

Dividing NDC-R10's positive-sign contracted identity by two gives the
received recurrence exactly. The new theorem is therefore the coarea-sparse
specialization, not a second derivation of descent-compressed closure.

The return proposed $2D/4D$ cosets without proving defect-root parity. The
missing proof is short. Reducing CTF-R15.2 modulo eight at a positive-gap
site gives

```math
W_i^{\mathrm{def}}
\equiv
\begin{cases}
1\pmod4,&h_i^{\mathrm{def}}=1,\\
3\pmod4,&h_i^{\mathrm{def}}\ge2.
\end{cases}
```

Thus $W_i^{\mathrm{def}}$ is odd and the full-lap source is $D$ or $3D$
modulo $4D$. This is a necessary root condition, not an exhaustive closure
trichotomy.

### 4.6 Relaxed clumped-tile families

For $n\ge232$, define

```math
f(n)
:=
\frac{47n}{95}-13.3\log_2n-\log_2 1000.
```

The exact power comparisons

```math
232^{500}<2^{3929},
\qquad
1000^{500}<2^{4983}
```

give

```math
f(232)>\frac{28{,}647}{95{,}000}>0.
```

Also $f'(n)>0$ for $n\ge232$, using $\log2>2/3$. This repairs the threshold
step in the received proof and applies equally to $\mathsf E_7$ and
$\mathsf E_{23}$.

## 5. Scope Boundaries Retained

The defect coordinates are a necessary one-way reblocking of an actual
legal positive-integral CTF-R15 circuit. Arbitrary defect data satisfying
the contracted equations need not reconstruct the mechanical clock, a
legal nonnegative bridge, cap-primitivity, or one actual bridge.

The token identity is collision-free: the ternary exponent identifies the
source edge and the binary exponent identifies the token on that edge. The
coarea labels identify unused mechanical ones and lower-level exits, but
they do not yet define a legal cap deletion.

CTF-R18c and CTF-R19a apply only to a hypothetical nontrivial positive cycle
under their imported cycle bounds. CTF-R17c remains a free-concatenation
null-model exclusion, not a legal same-bridge theorem.

The return's proposed defect-radius program, rank-two closure target, and
token-to-cap interpretation are preserved in the active work ledger. No
directions file, debt matrix, state packet, TODO, or broader strategy
document changes in this ordinary integration pass.
