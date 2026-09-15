# Space--Scale Rigidity Synthesis — Proof Audit

Date: 2026-08-09

Status: complete; exact claims promoted as `SSR-R1`--`SSR-R4`; strategic
claims separated into IA Direction 09

Source snapshot:
[`global-bridge-pathways-theory-return-2026-08-09.txt`](./snapshots/global-bridge-pathways-theory-return-2026-08-09.txt)

## 1. Audit Boundary

The return asks what remains after the closure of the SZA local bridge and
Fourier mechanisms. The exact algebra is audited against `IA-R1`,
`IA-R2.27`, `CTF-R13`, `APS-R17`, `SZA-R5`, and `SZA-R21`. The strategic
recommendation is audited separately against the closed-route record in
`SZA-R13`, `SZA-R15`, and `SZA-R17`--`SZA-R22`.

Let $L$ be a nonzero legal bridge of height $H$, and define its canonical
superlevel masks, truncated sources, nearest shadows, snap residuals, and
vertical carries by

```math
e_t^{[h]}:=\mathbf1_{\{L_t\ge h\}},
\qquad
\mathbf v^{[0]}:=\mathbf1,
\qquad
\mathbf v^{[h]}:=2\mathbf v^{[h-1]}-\mathbf e^{[h]},
```

```math
\mathbf m^{[h]}:=\operatorname{nint}(\mathsf A^{-1}\mathbf v^{[h]}),
\qquad
\mathbf q^{[h]}:=\mathsf A\mathbf m^{[h]}-\mathbf v^{[h]},
\qquad
\mathbf s^{[h]}:=2\mathbf m^{[h-1]}-\mathbf m^{[h]}.
```

## 2. Claim Audit

| Received claim | Status | Audit disposition |
|---|---|---|
| Weighted mask expansion of $\mathbf v^{[H]}$ | **Proved** | Direct iteration of `APS-R17.4`; promoted in `SSR-R1`. |
| Residual classes obey one affine group walk | **Proved** | Passing `APS-R17.4` to the cyclic cokernel gives the recurrence; promoted in `SSR-R1`. |
| Class zero is equivalent to residual zero | **Proved for canonical snap residuals** | Uses the open half-cube nearest section; promoted with the terminal equivalence. |
| Nested masks plus the class walk recover the complete residual/carry tower | **Proved, sharpened** | The legal masks alone already determine the class walk. `SZA-R21` then gives the unique residual section, and the carry is forced by transfer inversion. Promoted in `SSR-R2`. |
| Real affine branches, canonical rounding, and suffix identities add no independent one-level/tower coordinate | **Proved as reconstruction, not as terminal exclusion** | These data are canonical lifts of the mask chain. The first-hit/nonzero conditions remain exact conditions on the derived class walk. |
| Legal bridges, legal nested mask chains, and rational-Catalan order ideals are equivalent | **Proved with explicit interlacing** | Uses vertical nesting and $e_{t+1}^{[h+a_t]}\le e_t^{[h]}$; promoted in `SSR-R3`. |
| Tower nonintersection and Fourier target cancellation are primal/dual forms of one zero-fiber problem | **Proved** | Character orthogonality is exactly the Fourier expansion of the same mask-chain fiber; promoted in `SSR-R3`. |
| A tower cut preserves obstruction order | **Proved** | Multiplication by $2$ is an automorphism of the odd cokernel; promoted in `SSR-R4`. |
| Height induction must control all reachable target classes | **Strategic inference** | Supported by `SSR-R4`, but not itself a theorem of impossibility. Recorded in Directions 09. |
| Total space--scale boundary budget is at most $2z$ | **Imported proved** | This is `IA-R2.27`, not a new SSR result. |
| Boundary recurrence forces a proper reduction | **Open conjectural interface** | No injection from residual activity to boundary events and no recurrence-to-reduction theorem is proved. |
| All bridge methods should close | **Rejected as too broad** | The exact coordinate framework and global mask-chain zero fiber remain meaningful. What closes is local mechanism hunting. |
| One final global bridge program should be retained | **Accepted strategy with stopping rule** | Adopted in IA Direction 09; not promoted as mathematics. |

## 3. Source And Class Recurrences

Iteration of the source recurrence gives

```math
\mathbf v^{[H]}
=2^H\mathbf1
-\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}.
```

Since $[\mathbf q^{[h]}]=-[\mathbf v^{[h]}]$ in
$G:=\operatorname{coker}\mathsf A$, one has

```math
[\mathbf q^{[h]}]
=[\mathbf e^{[h]}]+2[\mathbf q^{[h-1]}],
```

and therefore

```math
[\mathbf q^{[H]}]
=2^H[\mathbf q^{[0]}]
+\sum_{h=1}^H2^{H-h}[\mathbf e^{[h]}]
=-[\mathbf v^{[H]}].
```

If $[\mathbf q^{[H]}]=0$, then
$\mathsf A^{-1}\mathbf q^{[H]}$ is both integral and in
$(-1/2,1/2)^u$, so $\mathbf q^{[H]}=0$. The converse is immediate.

## 4. Canonical Reconstruction

By `SZA-R21`, every class $g\in G$ has a unique snap residual

```math
\sigma(g)
\in\mathsf A((-1/2,1/2)^u)\cap\mathbb Z^u
```

whose own cokernel class is $g$. Hence

```math
\mathbf q^{[h]}=\sigma([\mathbf q^{[h]}]).
```

The class recurrence makes

```math
\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]}
```

cokernel-zero, so the unique integral carry is

```math
\mathbf s^{[h]}
=\mathsf A^{-1}
(\mathbf e^{[h]}+2\mathbf q^{[h-1]}-\mathbf q^{[h]}).
```

The sources and masks determine the nearest shadows by
$\mathbf m^{[h]}=\mathsf A^{-1}(\mathbf v^{[h]}+\mathbf q^{[h]})$.
Thus the mask chain determines all source, class, residual, shadow, carry,
rounding-error, and suffix-code data. These are exact derived coordinates;
their reconstruction does not imply that the terminal class is nonzero.

## 5. Legal Mask Chains And The Common Zero Fiber

The masks of a legal bridge satisfy

```math
\mathbf e^{[h+1]}\le\mathbf e^{[h]},
\qquad
e_{t+1}^{[h+a_t]}\le e_t^{[h]}
\quad(h\ge1),
```

with the convention $e_t^{[j]}=0$ for $j>H$. Conversely, these relations
reconstruct

```math
L_t=\sum_{h=1}^He_t^{[h]}
```

and imply $L_{t+1}\le L_t+a_t$. They are precisely the order-ideal
conditions in the `CTF-R13` rational-Catalan cell poset.

Define the mask-chain source class directly by

```math
\left[
2^H\mathbf1-
\sum_{h=1}^H2^{H-h}\mathbf e^{[h]}
\right]
\in G.
```

Its zero fiber is exactly the positive integral bridge fiber. Character
orthogonality counts that same fiber. Thus pointwise tower exclusion and
Fourier target cancellation are primal and dual proof languages for one map,
not independent structural obstructions.

## 6. Tower Cuts And Boundary Resource

For every $0\le k<H$,

```math
[\mathbf q^{[H]}]
=2^{H-k}[\mathbf q^{[k]}]
+\sum_{h=k+1}^H2^{H-h}[\mathbf e^{[h]}].
```

Since $|G|=D$ is odd,

```math
\operatorname{ord}(2^j g)=\operatorname{ord}(g)
\qquad(g\in G,\ j\ge0).
```

There is therefore no order contraction at a height cut. Separately,
`IA-R2.27` gives the exact global resource

```math
\sum_{h=1}^H|\partial_zJ_h|
=2\operatorname{rise}(L)
\le2z.
```

No theorem currently charges cross-scale residual activity injectively to
this budget or proves that repeated use of a boundary event yields a proper
neutral subobject. That missing implication is the precise theory debt
adopted in IA Direction 09.

## 7. Promotion And Strategy Decision

The mask expansion/class walk, canonical tower reconstruction, legal
mask-chain/order-ideal equivalence, primal--dual zero-fiber identity, and
no-order-contraction theorem are promoted as `SSR-R1`--`SSR-R4` in the new
space--scale rigidity workspace.

The local bridge and developed SZA Fourier routes remain closed. IA Direction
09 retains exactly one fixed-row global bridge program: a space--scale wall
theorem that must either charge activity beyond the finite boundary budget or
turn recurrence into a proper reduction. Its two explicit stopping conditions
are strategic falsification gates, not theorem claims.
