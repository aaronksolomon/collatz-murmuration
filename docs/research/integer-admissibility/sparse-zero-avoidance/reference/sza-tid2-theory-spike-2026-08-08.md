# SZA TID-2 Tower-To-Proper-Window Theory Spike

Date: 2026-08-08

Status: verified and promoted as `SZA-R6`; universal proper-window connector
remains open on the exceptional branches stated below

## 1. Question And Outcome

`TID-2` asked whether every height-minimal terminal tower hit canonically
produces a proper first-return window satisfying the hypotheses of `CTF-R3`
and `CTF-R3b`.

The answer splits:

| Claim | Status |
|---|---|
| A terminal tower hit canonically produces the positive integral `CTF-R3` first-return circuit. | Proved by exact identification of the tower shadow with the dense repayment. |
| Every hit with at least three top components has a proper radius-one two-sided CRT window at its minimum entrance. | Proved below. |
| Every hit with $m>2r_\star$ has a uniquely determining proper radius-$r_\star$ window. | Proved import from `CTF-R3b`. |
| Every hit, including $m=1,2$, has a non-tautological proper two-sided window. | Not proved and false as a formal consequence of the present circuit decomposition: one or two arcs exhaust the contracted lap. |
| Current minimality or height--rank results exclude $m=1,2$ or force $m>2r_\star$. | Not available. |

Thus `TID-2` succeeds as a large-/moderate-top-rank connector and reduces its
universal debt to a low-top-rank exceptional branch.

## 2. Common Hypotheses

Let $u,z>0$, put $n=u+z$, and assume

```math
\gcd(u,z)=1,
\qquad
0<z<u,
\qquad
D=2^n-3^u>1.
```

Then $\gcd(n,u)=1$ and the lower mechanical increments satisfy
$a_t\in\{0,1\}$. Let $L$ be a nontrivial height-minimal legal bridge on its
fixed row, with height $H>0$, and assume the terminal tower hit

```math
\mathbf q^{[H]}=0.
```

The height-zero branch is excluded by the established nontrivial-cycle
result.

## 3. TID2-P1 — Terminal Tower Hit Gives The CTF Circuit

**Status: proved from `APS-R17`, positive Green geometry, valuation rigidity,
and `CTF-R2`--`CTF-R3`.**

At height $H$, `APS-R17.2` gives

```math
\mathbf q^{[H]}
=\mathsf A\mathbf m^{[H]}-\mathbf v^{[H]}.
```

Hence the terminal-hit hypothesis gives

```math
\mathsf A\mathbf m^{[H]}=\mathbf v^{[H]}
=2^{H-L}.
```

Put

```math
\boldsymbol\eta:=\mathbf m^{[H]}.
```

The positive Green kernel gives $\eta_t>0$, and the imported valuation
rigidity gives

```math
\nu_2(\eta_t)=H-L_t.
```

Thus this is exactly the dense integral repayment in the `CTF-R1`--`CTF-R3`
setting. Define

```math
e_t^{\mathrm{top}}:=\mathbf1_{\{L_t=H\}},
\qquad
\eta':=\frac{\eta-e^{\mathrm{top}}}{2}.
```

The valuation identity makes $\eta'$ integral and nonnegative. At every top
entrance $t_i$, $L_{t_i}=H-1$, so

```math
x_i:=\eta'_{t_i}=\frac{\eta_{t_i}}2
\in2\mathbb Z_{>0}+1.
```

The source

```math
q^{\mathrm{peel}}
=\frac{2^{H-L}-\mathsf A e^{\mathrm{top}}}{2}
```

and the cyclic top-to-top intervals $I_i$ depend only on the canonical bridge
and top mask. `CTF-R2` gives one positive first repayment on every interval,
and `CTF-R3` gives

```math
A_i x_{i+1}-B_i x_i=q_i^{\mathrm{FR}}>0,
\qquad
A_i=2^{p_i},
\qquad
B_i=3^{d_i}.
```

Therefore every height-minimal terminal tower hit lies in the exact positive
integral `CTF-R3` circuit domain. No additional integrality, positivity, or
first-return hypothesis is required. $\square$

## 4. TID2-P2 — Proper Radius-One Window For $m\ge3$

**Status: proved under TID2-P1.**

Let $m$ be the number of cyclic top components, equivalently the number of
first-return vertices. Choose $i_\star$ with

```math
x_{i_\star}=\min_i x_i.
```

Write the incoming and outgoing edges as

```math
A_-x_{i_\star}-B_-x_-=q_->0,
```

```math
A_+x_+-B_+x_{i_\star}=q_+>0.
```

Since $x_-\ge x_{i_\star}$,

```math
0<q_-
\le(A_--B_-)x_{i_\star},
```

so $A_->B_-$ and

```math
x_{i_\star}
\ge
\left\lceil\frac{q_-}{A_--B_-}\right\rceil,
\qquad
x_{i_\star}
\equiv A_-^{-1}q_-\pmod{B_-}.
```

The outgoing equation always gives

```math
x_{i_\star}
\equiv-B_+^{-1}q_+\pmod{A_+}.
```

Because $A_+$ is dyadic and $B_-$ is ternary, the two congruences define one
CRT class

```math
x_{i_\star}\equiv c_{i_\star}pmod{M_{i_\star}},
\qquad
M_{i_\star}:=A_+B_-.
```

Together with `CTF-R3b`, every terminal hit therefore satisfies the finite
window gate

```math
\boxed{
\begin{aligned}
&x\in2\mathbb Z+1,\\
&\left\lceil\frac{q_-}{A_--B_-}\right\rceil
\le x\le\lfloor Y_{n,u,H}\rfloor,\\
&x\equiv c_{i_\star}\pmod{A_+B_-}.
\end{aligned}}
\tag{TID2-P2.1}
```

When $m\ge3$, the incoming and outgoing edges occupy two of at least three
contracted arcs. Their union is therefore a proper same-bridge window. All
coefficients and sources in TID2-P2.1 are functions of $L$ and its canonical
top peel. $\square$

**Bound Result.** The number of possible amplitudes in TID2-P2.1 is at most

```math
\boxed{
1+\left\lfloor
\frac{Y_{n,u,H}}{A_+B_-}
\right\rfloor.}
\tag{TID2-P2.2}
```

This bound is a counting interface, not exclusion.

## 5. TID2-P3 — Unique Proper Window On The Large-Rank Branch

**Status: proved import from `CTF-R3b`.**

Put

```math
r_\star
=\max\left\{1,
1+\left\lfloor\log_6Y_{n,u,H}\right\rfloor\right\}.
```

If

```math
m>2r_\star,
```

then every radius-$r_\star$ two-sided window is proper and its CRT modulus
exceeds $Y_{n,u,H}$. Hence it uniquely determines the corresponding positive
integral entrance amplitude. This supplies the originally requested
tower-to-proper-window connector on the large-top-rank branch. $\square$

## 6. Exact Exceptional Branch

For $m=1$, the only contracted edge is the full lap:

```math
(2^n-3^u)x_1=q_1^{\mathrm{FR}},
\qquad
Dx_1=q_1^{\mathrm{FR}}.
```

There is no proper top-to-top interval.

For $m=2$, the incoming and outgoing edges are individually proper temporal
arcs, but their two-sided union is the complete contracted circuit. Solving
their pair is the full determinant identity, not a proper-window
nonintersection.

For

```math
3\le m\le2r_\star,
```

TID2-P2 supplies a proper exact CRT gate, but its modulus need not exceed the
amplitude cap, so multiple lifts may remain.

## 7. Why Present Imports Do Not Remove The Exception

1. `CTF-R1a` proves nonvanishing of every proper cap obstruction. It does not
   lower-bound the number of components in the top mask.
2. `CTF-R3` proves
   ```math
   m+H\le z+1,
   ```
   which is an upper tradeoff and cannot force $m\ge3$ or
   $m>2r_\star$.
3. `CRF-R45` excludes a singleton bridge $L=e_p$. A bridge with one top
   component may have a long plateau and arbitrarily many lower layers, so
   $m=1$ is not the singleton-bridge domain.
4. `CTF-R3b` explicitly retains $m\le2r_\star$ as its alternative.
5. `CTF-R5`--`CTF-R5b` supply exact digit decompositions and ordered
   excursions, but no legality-preserving descent or exclusion of the
   low-top-rank circuit.

Thus a universal proper-window theorem is not derivable from the current
stack.

## 8. Revised TID-2 Debt And Compute Interface

The connector debt is now narrower:

```math
\boxed{
\text{exclude or classify }m=1,2,
\quad
\text{and control the lift count for }3\le m\le2r_\star.}
```

The proved derivation also supplies a well-typed computation that does not
assume arbitrary nonterminal profiles satisfy integral CTF conclusions. For
each legal $L$:

1. compute its rational positive repayment and canonical top arcs;
2. on $m\ge3$, form the source-only CRT class in TID2-P2.1;
3. retain $L$ only if that class has an odd representative in the exact
   lower-bound/amplitude interval;
4. separately classify $m=1,2$ by their exact one- or two-edge determinant
   equations; and
5. on $m>2r_\star$, record the unique proper-window reconstruction.

For a true terminal hit, TID2-P1 proves that this is an exact necessary gate.
For a nonterminal legal profile it is only a candidate test; no integral
repayment is inferred.

## 9. Conclusion

`TID-2` is viable but not universal in its original form. It successfully
connects the terminal tower to the existing ternary/dyadic first-return CRT
machinery and provides a proper local gate for every $m\ge3$. Analytic closure
must still survive the low-top-rank contracted circuits and the non-unique
moderate-rank lift band. Those are now the exact exceptional languages, rather
than an unspecified failure to connect the tower and CTF frameworks.
