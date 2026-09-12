# IA 16 Open Theory Return Audit

Date: 2026-09-05

Status: completed claim-level audit; five theorem groups promoted after
notation and scope repair; no computation or IA strategy reconciliation

Source snapshot:
[`IA16-open-return-20260905.txt`](./snapshots/IA16-open-return-20260905.txt),
SHA-256
`c375507e1aaf6bfb883b9654a494c6eb4b3fc09f69c6cf9fdbbe0dc5fd4123f7`.

The return answers the
[`IA 16 open survey`](./prompts/2026-09-04-IA16-open-survey.md). The exact
submitted context consisted of the four files named by that prompt plus the
maintained structural-heuristics register. This audit checks every received
claim against the submitted theorem packet, cumulative delta, exact finite
report, canonical symbol glossary, and source results. The snapshot remains
unchanged; the normalized repository statements below govern later use.

## 1. Submitted Baseline And Identity

| Artifact | Submitted SHA-256 | Role |
|---|---|---|
| `2026-09-04-IA16-open-survey.md` | `1d3f8f0007d047224b4a590d8f3330b418b3102e678d03e9e0cad4ef55561ca8` | request |
| `ia-state-packet-14.md` | `5c6e1ce15f79d1d754df620bb82a39552ec46955ce2e3e32bd09c568b89735d5` | theorem baseline |
| `ia-state-delta-14-02.md` | `20946799ce85076ea143f47b74a66788acd9fb023a8a807c0530f49f7b8565bc` | cumulative post-packet theorem delta |
| `ia-directions-16.md` | `4b35bb20a800375d17a366985a1adef6cd33d17a6f4f56b46a9cccd88edcbe77` | open interfaces and program perspective |
| `IA16-finite-report.md` | `dab7e847c288001f79482311119d908aa1aa364901638dd4d05d76fbec5c3108` | exact finite constraints |
| `ia-structural-heuristics.md` | `1e444ca8de2dc6016550d95a7a162a1cda3628f9afbbb8bd13fb00dc531a894b` | non-governing heuristic register added at submission |

Packet 14 and Delta 02 are therefore frozen at their displayed submitted
identities. Later theorem compression belongs in a successor delta, not by
rewriting the submitted bytes.

## 2. Claim Disposition

| Received claim group | Audit disposition | Repository action |
|---|---|---|
| Complement quotient--filter identity and cycle quotient sieve | Proved; cycle part inherits `AOP-R8`, the verified basin, and canonical primitivity | `OAC-R19a` |
| Rung normal form and comparable-rung direction | Correct but already `OAC-R2` and `OAC-R18` | Cross-reference only |
| Minimal-gap spectrum and Archimedean cell formula | Proved; exact bottom minimizer already `OAC-R7`, new analytic lower bound retained | `OAC-R19b` |
| Exposure formula | Correct but exactly `OAC-R4.1` | Deduplicated |
| 934-bottom exposure and generator-window exclusions | Proved under the complete `SDP-R18l` cycle-facing imports; received “only basin” status too narrow | `OAC-R19c` |
| Bottom-only descendant criterion | Correct specialization of `OAC-R2.3` | Cross-reference only |
| Universal `BMC` assertion | Conjectural | Work ledger only |
| Abstract exposure/unit-atom counterexample | Proved | `OAC-R20` |
| Sparse resultant--Parseval inequality | Proved after canonical polynomial and norm notation | `TB-R8` |
| Coarse $C$-run corollary as a general connector | Formally correct but nonvacuous only for $C=1$ | Scope repair in `TB-R8` |
| Static quotient-state odometer | Proved elementary refinement of the quotient-pinning boundary | `XRS-R44a` |
| Explicit quotient decoder | Correct but reconstruction-equivalent to `XRS-R32` | Deduplicated |
| Adaptive homomorphic phase on prime $D$ | Proved extension of the prime kernel dichotomy | `XRS-R44b` |
| Root-zero flag as ambient-rung nonexistence | Proved under $W_{u,z}<D$ | `TFT-R14` |
| Finite-data interpretations | Consistent with `TFT-E1`--`TFT-E2`; no new empirical finding | Audit only |
| Proposed computations and revised front map | Mathematically typed proposals, not authorization or accepted strategy | No run and no Direction-16 edit |

## 3. Symbol Reconciliation

The received formulas are normalized as follows.

| Received notation | Repository notation | Disposition |
|---|---|---|
| $\lambda=\log_2(3/2)$ | write $\log_2(3/2)$ locally | Avoid collision with established slope and bound parameters |
| $\varepsilon$ | $\varepsilon_{n,u}:=n-u\log_2 3$ | Existing canonical row defect |
| $N=3^u-2^u$ | write $3^u-2^u$ | Avoid collision with word length and cylinder-length uses of $N$ |
| $W$ | $W_{u,z}:=S_+(P_{u,z})$ | Existing TFT full-ideal mass |
| $x_+$ | $X_\star(n,u)$ | Existing top phase-zero quotient below the mechanical floor |
| $j(I)$ | existing rung coordinate | No new symbol |
| $R_x$ | $\operatorname{FiltMass}_{u,z}(x)$ | Typed theorem-local upper-filter target |
| $\mu_k(u,z)$ | $\widetilde{\mathcal E}_k^{\mathrm S}(n,u)$ | Existing exact OAC bottom-spectrum minimum |
| $M(I)$ | $\operatorname{Min}_{\Gamma}(I)$ | Existing global bottom-gap set |
| $b=|M(I)|$ | $b_{\min}(I)$ | Existing bottom-gap count |
| $Q_X(Y)$ | $C_X(Y)$ | It is exactly the canonical flat-core polynomial of the ideal $X$ |
| $\mathcal B_u(X)$ | $\operatorname{SqAv}_u(X)$ | Theorem-local Parseval square average; avoids the basin symbol $B$ |
| $x_0$ | $X_{u,z}^{\mathrm{cyc,lo}}$ | Avoid collision with cycle-root and state-sequence notation |
| received valuation recursion | $\operatorname{NumDec}_{n,u,D}$ | Existing fixed-composition quotient decoder |

No new project-wide symbol is required, so the canonical glossary itself is
unchanged.

## 4. Quotient--Filter And Cycle-Sieve Verification

For $F_L=P\setminus I(L)$, `TFT-R6.2` and the packet endpoint identity give

```math
\rho_{\mathrm{mech}}
=3^u-2^u+4S_+(P),
\qquad
\rho_{\mathrm{mech}}-\rho(w(L))=4S_+(I(L)),
```

hence

```math
\boxed{
\rho(w(L))=3^u-2^u+4S_+(F_L).}
\tag{IA16-ORA.1}
```

This proves the received complement formula and

```math
\rho(w(L))=xD
\iff
S_+(F_L)=\frac{xD-(3^u-2^u)}4.
\tag{IA16-ORA.2}
```

The four-adic computation is correct:

```math
D\equiv-3^u\pmod4,
\qquad
3^u-2^u\equiv3^u\pmod4,
```

so (IA16-ORA.2) is integral exactly on $x\equiv3\pmod4$. For a
hypothetical nontrivial positive cycle, `AOP-R8` gives $3\nmid x$, the
verified basin gives $x\ge2^{71}$, and the positive mass identity gives the
mechanical ceiling. Therefore

```math
x\equiv7\text{ or }11\pmod{12},
\qquad
x\ge2^{71}+3.
\tag{IA16-ORA.3}
```

Conversely, an attained upper-filter target in the displayed window has a
legal ideal complement and positive numerator $xD$. Coprimality of $(n,u)$
makes every length-$n$, weight-$u$ word primitive. Integer-mass injectivity
gives at most one filter for each quotient. The received bijection is valid
with these exact imported hypotheses and is promoted in `OAC-R19`.

The rung formulas themselves are not new. With the canonical ground residue
$G$ and top quotient $X_\star$,

```math
S_+(I)=G+jD,
\qquad
x=X_\star-4j,
```

is `OAC-R2.1`/`SDP-R18g.10`; comparable-rung subtraction is already
`OAC-R18.1` and `OAC-R18.4`.

## 5. Minimal-Gap Mass And Exposure Verification

Every $1\le g<z$ has no nonnegative gap predecessor differing by $u$ or
$z$. If $g\ge z$ is a gap, then $g-z$ is a nonnegative gap, so $g$ is not
minimal. Thus

```math
\operatorname{Min}_{\Gamma}(P)=\{1,\ldots,z-1\}.
\tag{IA16-ORA.4}
```

For the canonical coordinates
$g=uz-a_gu-b_gz$ with
$b_g=u-(a_gu+g)/z$, direct substitution gives

```math
\log_2(24s_+(g))
=u+a_g+b_g\log_2(3/2)
=u\log_2 3
+\frac{a_g\varepsilon_{n,u}-g\log_2(3/2)}z.
\tag{IA16-ORA.5}
```

The received exact mass formula follows. Since
$a_g\varepsilon_{n,u}>0$, $0<g<z$, and $a_g<z$,

```math
\frac{3^u}{36}<s_+(g)<\frac{2^n}{24}.
\tag{IA16-ORA.6}
```

After the positive $a_g\varepsilon_{n,u}$ term is dropped, the $k$ smallest
possible distinct lower bounds occur at $g=z-k,\ldots,z-1$. This proves the
new analytic estimate for the already established exact minimum
$\widetilde{\mathcal E}_k^{\mathrm S}$.

The received exposure identity is a rediscovery of `OAC-R4.1`: a proper
upper filter has nonempty ideal complement, every such complement contains a
bottom cell, and deleting a lightest bottom cell attains the maximum.

The cycle-facing conclusions use more than the basin premise alone.
`SDP-R18l` obtains $b_{\min}(I)\ge934$ from its support floor, which imports
the unit-free boundary inequality and the Hercher--Bařina cycle-length chain.
Under that complete source boundary,

```math
S_+(I)\ge\widetilde{\mathcal E}_{934}^{\mathrm S},
\qquad
E(I)\ge\widetilde{\mathcal E}_{933}^{\mathrm S}.
\tag{IA16-ORA.7}
```

Since $D=3^u(2^{\varepsilon_{n,u}}-1)$, the received threshold

```math
\varepsilon_{n,u}
\le\log_2\!\left(1+\frac{933}{36}\right)
=4.750427853972769\ldots
\Longrightarrow
\mathrm{ER}\text{ on row }(n,u).
\tag{IA16-ORA.8}
```

The exact and coarse generator-window exclusions follow by comparing
$4S_+(I)=\rho_{\mathrm{mech}}-xD$ with the least permitted cycle quotient.
They are promoted in `OAC-R19`; they prove no `MCC` statement.

## 6. Neutral-Descent Disposition

If $X\subseteq\operatorname{Min}_{\Gamma}(I)$, then $X$ is an ideal and
$I\setminus X$ is an upper filter. For a zero parent on rung $j$, `OAC-R2.3`
specializes to

```math
X\text{ is a proper zero child}
\iff
S_+(X)=G+kD
\quad(0\le k<j).
\tag{IA16-ORA.9}
```

This equivalence is correct but not independent theorem content. The
universal assertion that every exposed cycle-facing zero has such a
bottom-only child is the received `BMC`; it is strictly stronger than `MCC`
and remains conjectural.

The abstract counterexample is correct. On an antichain with weights
$2,4,\ldots,2^b$ and $D_b=2^{b+1}-5$, the full mass is $D_b+3$ and exposure
is $D_b+1$. Every proper filter mass is even and lies below $2D_b$, so it
cannot equal the only possible multiple $D_b$, which is odd. This proves the
scoped nonimplication promoted as `OAC-R20`; it does not refute legal `MCC`
or `BMC`.

## 7. Resultant--Parseval Verification And Scope Repair

For a minimal-layer ideal $X$ with $c$ ordinary runs, the received polynomial
is exactly its flat core:

```math
C_X(Y)
=1+(Y-1)\sum_{g\in X}Y^g
=1+\sum_{i=1}^c(Y^{r_i+1}-Y^{\ell_i}).
\tag{IA16-ORA.10}
```

The exponents are distinct, and
$d_X=1+\max X\le z<u$. If $C_X(\alpha_D)=0\pmod D$, then
$2\alpha_D^u-1=0\pmod D$, so the integral resultant Bezout identity gives

```math
D\mid\operatorname{Res}(2Y^u-1,C_X(Y)).
\tag{IA16-ORA.11}
```

The resultant is nonzero because $2Y^u-1$ is reciprocal to the Eisenstein
polynomial $Y^u-2$ and $\deg C_X<u$. On the roots
$2^{-1/u}e^{2\pi ik/u}$, discrete Parseval has no exponent aliasing and its
square average is precisely $\operatorname{SqAv}_u(X)$. GM--QM proves

```math
D
\le2^{d_X}\operatorname{SqAv}_u(X)^{u/2}
<2^{d_X}(2c+1)^{u/2}.
\tag{IA16-ORA.12}
```

This proof is valid for composite as well as prime $D$ and uses the
distinguished full-$D$ root.

The received coarse implication

```math
D\ge2^z(2C+1)^{u/2}
\Longrightarrow c>C
\tag{IA16-ORA.13}
```

is a correct contrapositive, but its proposed multi-run use is vacuous. For
$C\ge2$,

```math
2^z(2C+1)^{u/2}
\ge2^z5^{u/2}
>2^{u+z}
>D.
\tag{IA16-ORA.14}
```

Only the $C=1$ coarse exclusion can fire. The exact
$\operatorname{SqAv}_u(X)$ inequality may still exclude particular ideals
with two or more runs; a usable closure connector would need that sharper
bound or different capacity control. `TB-R8` records this repaired boundary.

## 8. Decision, Reconstruction, And Root-Flag Verification

For $x_j=X_\star-4j$ and $M=2^b3^c$ with $b\ge2$,

```math
M\mid x_j-x_k
\iff
2^{b-2}3^c\mid j-k.
\tag{IA16-ORA.15}
```

This proves the static odometer. The received valuation decoder is also
correct: the least remaining binary exponent is uniquely $\nu_2(R_t)$ at
each step. Its output and legality test are an alternative implementation of
the fixed-composition decoder already promoted as `XRS-R32`, so no duplicate
decoder is added.

For prime $D$, every homomorphism from $\mathbb Z/D\mathbb Z$ is zero or
injective. Before the first nonzero adaptive query, every transcript is
constant in the hidden phase. A policy deciding a nonconstant predicate must
therefore issue a nonzero query, which reconstructs the phase immediately.
This promotes the adaptive extension as `XRS-R44b`; nonlinear or
legality-sensitive policies are not covered.

Finally, under $W_{u,z}<D$, the transformation

```math
x\longmapsto
t_x:=\frac{\rho_{\mathrm{mech}}-xD}{4}
\tag{IA16-ORA.16}
```

maps the ambient quotient class bijectively to representatives of the zero
mass phase inside $[0,W_{u,z}]$. Hence the root-zero flag is one exactly when
that ambient class is empty, and the class has at most one element because
its $x$-interval has width $4W_{u,z}/D<4$. This is `TFT-R14`.

The received finite counts agree with `TFT-E1`--`TFT-E2`. Their explanation
is theorem-level, but the counts themselves were already promoted empirical
results and receive no new codes.

## 9. Promotion And Governance Boundary

Promoted theorem content is recorded as `OAC-R19`--`OAC-R20`, `TB-R8`,
`XRS-R44`, and `TFT-R14`, and is indexed in the theory result index. It is not
folded into a successor state delta in this ordinary theory-return integration;
that broader document-stack reconciliation requires separate user direction.
The submitted Packet-14 and Delta-02 bytes remain unchanged.

The following remain open and unpromoted:

1. `BMC` or any weaker theorem forcing a bottom-only neutral descendant;
2. transport of every surviving zero ideal into the `TB-R8` minimal-layer
   family;
3. a nonvacuous coarse run-cap closure beyond one run;
4. nonlinear, legality-sensitive, target-specialized prime-$D$ policies;
5. uniform coverage of the complete Layer-0 survivor strip; and
6. prime-value infinitude.

The three proposed computations are mathematically typed but were not
authorized. No probe was run, no compute companion was activated, and the
received open/closed map was not substituted for IA Direction 16. The base
Packet 14, manuscript, structural-heuristics register, empirical report, and
IA Direction 16 remain unchanged by this audit.
