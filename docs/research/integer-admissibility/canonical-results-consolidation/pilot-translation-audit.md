# IA Canonical Results Consolidation — Pilot Translation Audit

Date: 2026-07-22

Status: active Gate B audit; no proposed `IA-R*` statement is canonical

This note fixes the pilot's order conventions and records only translations
that can be checked from the canonical source proofs. Existing RE, RT, CRF,
RBN, and CBR results remain authoritative.

## 1. Domain Hierarchy

The consolidation uses the following strict refinement hierarchy:

```math
\begin{aligned}
&1\le u<n,\quad D=2^n-3^u>0\\
&\quad\Longrightarrow\quad
\text{positive-$D$ row}\\
&\quad\Longrightarrow\quad
\text{legal canonical bridge }L\\
&\quad\Longrightarrow\quad
D\mid F(L)\quad\text{(integer admissible)}\\
&\quad\Longrightarrow\quad
\text{least-period integer orbit},
\end{aligned}
```

where each lower line adds a hypothesis rather than restating the preceding
one. Coprimality `\gcd(n,u)=1`, noncoprimality `d=\gcd(n,u)>1`, bridge height,
and closest-row assumptions are side refinements and never properties of the
abstract transfer circuit.

## 2. Canonical Order And Symbol Map

| Coordinate system | Index and size | Canonical object | Map to the next view | Scope caveat |
|---|---|---|---|---|
| Physical phase | $j\pmod n$ | word bit $w_j$, operator $A_w$ | retain odd positions $j_t$ and integrally eliminate intervening zero phases | A cyclic root must be fixed; rotation gives an isomorphic but not identical coordinate list. |
| Odd physical phase | $t\pmod u$ | zero-gap word $\boldsymbol\gamma=(\gamma_t)_t$, operator $\mathcal B_{\boldsymbol\gamma}$ | RE-R5 gap elimination $E_{\boldsymbol\gamma}$ | The vector $\boldsymbol\gamma$ is not the scalar Knight unit $\gamma$. |
| Temporal bridge order | $t\pmod u$ | legal height $L_t$, mechanical increment $a_t$ | bridge gauge $D_L$ and RT-R2 transform $\Psi_d$ | The gauge is integral on $\Lambda_L$, generally not unimodular on $\mathbb Z^u$. |
| Coprime Knight order | $r_t=tz\bmod u$ | $H_{r_t}^{\mathrm K}=L_t$ | permutation $t\mapsto r_t$ when $\gcd(z,u)=1$ | This order is unavailable as one global permutation when $d>1$. |
| Reduced-block order | $t=ju_0+s$ | block $j\pmod d$, reduced temporal phase $s\pmod{u_0}$ | RT-R2 basis monomial $e_t$ | CRF-R48 additionally requires concatenated endpoint-zero legal reduced bridges. |
| Sheet order | $(\sigma,r)$ with $0\le\sigma<d$, $0\le r<u_0$ | basis $S^\sigma Y^r$ of $\mathscr K_d$ | unimodular permutation $e_t=S^{s_t}Y^{u_0-1-\bar r_t}$ | Coefficient signs and support depend on the selected representative and boundary component. |

For a coprime row, $d=1$, $u_0=u$, $z_0=z$, and the sheet coordinate
disappears. The RT temporal basis then reduces to the Knight-reversal basis

```math
e_t=Y^{u-1-r_t}.
```

## 3. Translation Lemma T1 — Physical To Odd-Phase Transfer

**Status: Proved by RE-R5.**

For a physical source $b\in\mathbb Z^n$, integral elimination across the
zero gap following odd phase $t$ gives

```math
\mathcal B_{\boldsymbol\gamma}x=E_{\boldsymbol\gamma}b,
\qquad
(E_{\boldsymbol\gamma}b)_t
=\sum_{s=0}^{\gamma_t}2^sb_{j_t+s}.
```

The elimination is unimodular:

```math
PA_wQ=I_z\oplus\mathcal B_{\boldsymbol\gamma}
```

up to signs on the identity block. Hence the physical obstruction class and
the odd-phase class are integrally equivalent. This lemma transfers the
class and an explicitly eliminated source; it does not preserve the small
alphabet or support of the physical carry representative.

## 4. Translation Lemma T2 — Bridge Gauge To Mechanical Green Form

**Status: Proved by RE-R5; this is the explicit RE-R5/CRF-R35 overlap.**

For a legal bridge,

```math
\gamma_t=a_t+L_t-L_{t+1},
\qquad
D_L=\operatorname{diag}(2^{L_t}),
```

and

```math
\mathcal B_{\boldsymbol\gamma}D_L=D_L\mathcal G_a.
```

Thus the odd rational profile $x=D_Ly$ satisfies

```math
\mathcal G_ay=2^{-L}.
```

Subtracting from the mechanical profile
$\mathcal G_a\alpha=\mathbf1$ gives

```math
\mathcal G_a(\alpha-y)=\mathbf1-2^{-L},
```

which is exactly CRF-R35's fixed mechanical Green equation. The level-set
superposition in CRF-R35 remains a legal-representative corollary because it
uses $L_t\in\mathbb Z_{\ge0}$ and the laminar bridge intervals.

## 5. Translation Lemma T3 — Lifted Height To CRF Laurent Character

**Status: Proved by RE-R3 and CRF-R47.**

At odd temporal phase $t$,

```math
j_t=\left\lfloor\frac{tn}{u}\right\rfloor-L_t,
\qquad
\mathfrak h_t=nt-uj_t=r_t+uL_t.
```

Therefore

```math
\mathcal P_L(Y)
=\sum_{t=0}^{u-1}Y^{-\mathfrak h_t}
=\sum_{t=0}^{u-1}Y^{-(r_t+uL_t)}.
```

On a coprime row, evaluation at the Knight unit gives

```math
F(L)\equiv3^{u-1}\mathcal P_L(\gamma)\pmod D.
```

The factor $3^{u-1}$ is a unit and may be removed for a vanishing criterion,
but not for equality of scalar representatives.

## 6. Translation Lemma T4 — The $d=1$ RT Basis And CBR Boundary

**Status: Proved from RT-R2 and CBR-R2.14.**

When $d=1$, the RT ring is

```math
\mathscr K_1=\mathbb Z[Y,Y^{-1}]/(Y^u-2),
\qquad
h=2Y^z-3,
```

and RT-R2 gives $e_t=Y^{u-1-r_t}$. For the CBR dyadic profile
$d_r=2^{M-H_r^{\mathrm K}}$, put $v_t=d_{r_t}$. Then

```math
\Psi_1(v)
=\sum_{t=0}^{u-1}d_{r_t}Y^{u-1-r_t}
=\sum_{r=0}^{u-1}d_rY^{u-1-r}
=\mathcal V_L(Y).
```

CBR-R2.14 gives the polynomial identity

```math
Q_L^\partial
=(Y-1)\mathcal V_L-d_0(Y^u-2).
```

Hence in $\mathscr K_1$,

```math
[Q_L^\partial]=[(Y-1)\Psi_1(v)].
```

Thus the nonzero RT boundary component at $d=1$ is exactly the quotient-ring
class of the CBR boundary. The correction term
$-d_0(Y^u-2)$ is essential for the collision-free degree-$<u$ polynomial
representative and its legality decoder. This proves boundary normalization,
not absorption of CBR-R2's valuation, content, or legality statements.

## 7. Translation Lemma T5 — Sheet Boundary To CRF Block-Loss Derivative

**Status: Proved by RT-R8 in the CRF-R48 concatenated reduced-block domain.**

For $t=ju_0+s$, multiplication by $S$ shifts the temporal coefficient from
block $j+1$ to block $j$. Therefore, for
$Q_S=(S-1)\mathcal V$,

```math
q_{j,s}=v_{j+1,s}-v_{j,s}.
```

Pairing with the reduced mechanical weights gives

```math
\sum_s\omega_s^{(0)}q_{j,s}
=-2^M(\Delta_{j+1}-\Delta_j).
```

The sheet boundary therefore retains the cyclic derivative of the CRF-R48
loss vector and forgets its constant background. This is an exact
normalization bridge, not legal sheet rigidity.

## 8. Direct Corollary Audit — RT-R7.7 To CBR Pins

**Status: Proved by RT-R7.7; the former normalization debt is closed.**

After identifying

```math
A_i=a_i,
\qquad
B_i=b_i,
\qquad
v_i=y_i,
```

the RT-R7 congruences and modulus $N_i=A_{i-1}B_i$ match the adjacent CBR
pins and $\mathcal N_i^{\mathrm{pin}}$. Let $\bar\mu_i$ be RT-R7's least
nonnegative representative and define

```math
\epsilon_i=\mathbf1_{\{\bar\mu_i=0\}},
\qquad
\mu_i^+=\bar\mu_i+\epsilon_iN_i.
```

RT-R7.7 proves that $\mu_i^+$ is the least positive representative and that
the positive digit $t_i$ and nonnegative digit $v_i'$ are related by
$v_i'=t_i+\epsilon_i$. The defects are exactly conjugate:

```math
d_i^+=d_i^0-A_{i-1}\epsilon_i+B_{i+1}\epsilon_{i+1}.
```

For coordinate weights $\Phi_i>0$ and digit weights $W_i=\Phi_iN_i$,
RT-R7.7 also proves

```math
G^+=G^0+\sum_iW_i\epsilon_i,
\qquad
0=G^0+\sum_iW_iv_i'=G^++\sum_iW_it_i.
```

Thus zero residue classes require no exceptional hypothesis: the two digit
systems are affinely identical. Under the displayed identification,
CBR-R16.1--CBR-R16.3 and CBR-R17.4 are direct RT-R7.7 corollaries;
RT-R7.8 supplies CBR-R16.4 and CBR-R17.1--CBR-R17.3 after importing the CBR
span weights, and RT-R7.9 supplies CBR-R17.5--CBR-R17.6 after importing the
CBR amplitude cap.

## 9. Remaining Gate B Debts

1. Identify the RT-R2 scalar quotient with RE-R1's explicit physical
   character, including the root convention.
2. Relate RE-R2 filtered monodromy splitting to the transfer circuit by an
   explicit functor rather than a shared scalar residue.
3. Prove the full $d=1$ comparison between RE-R4's two-relation Laurent
   quotient and the RT-R2 repayment quotient.
4. Record the exact reconstruction map from the signed RT-R4 boundary pair
   to the legal source and state which positive-cone claims fail to transfer.
5. Keep RBN-R12d's reduced $D_0$ blocks separate from the full
   augmentation/cofactor quotient of RT-R6.
Gate B remains open.
