# AOP Direction-04 Fail-First Theory Handoff

Date: 2026-08-13

This is a follow up to last round following the correction restricting
the $\delta_{x_\star}$ restoration criterion to $b_1^{\mathrm{tail}}=z$.
The following compact update supersedes that scope restriction and adds the
new window theorem.  Do not run large scale computations. Calculations are fine. You may recommend computes for Codex to run.

Let

```math
\lambda_3=\log_2 3,
\quad
\varepsilon=n-u\lambda_3>0,
\quad
z=n-u,
\quad
\beta_3=\lambda_3-1,
```

and

```math
f_X(k)=\log\left(1+\frac{1-(2/3)^k}{X}\right),
\qquad
\delta_X=2f_X(2)-f_X(1)-f_X(3).
```

## New proved imports

1. **AOP-R34 (global scope widening).** Over every admissible run-tail
   profile with $0<z<u$ and $u-z\ge2$, the unique raw optimizer is
   $B^\star=(z,u-z,0,\ldots)$ and the global runner-up is
   $(2,2)\mapsto(1,3)$, with exact gap $\delta_X$. The sufficient independent-
   matching restoration criterion is

   ```math
   \delta_{x_\star}>\frac{144z^2}{x_\star^2}.
   ```

2. **AOP-R35 (exact growing root window).** For an optimizer word
   $w=(k_0,\ldots,k_{R-1})\in\{1,2\}^R$ with preceding run $h\in\{1,2\}$,
   the exact root cylinder has modulus

   ```math
   M_{h,w}=3^h2^{1+\sum_j(k_j+1)}\le18\cdot8^R.
   ```

   On an optimizer full coefficient first return, the predecessor is
   $\mathsf A=(1,1)$, the first excursion is $\mathsf B=(2,1)$, and
   $x_{\min}\equiv43\pmod{48}$. If every proper-prefix cylinder misses

   ```math
   \left[2^{71},U_{n,u}^{\mathrm{ret}}\right],
   \qquad
   U_{n,u}^{\mathrm{ret}}
   =\frac{319u+344}{1215(2^\varepsilon-1)},
   ```

   that optimizer full-return branch is excluded without using full
   recurrence. Any excluding independent-window gate below the pair threshold
   needs

   ```math
   R\ge\log_8(1/\varepsilon)-O(1);
   ```

   actual optimizer survivors independently satisfy
   $\tau_{\mathrm{tr}}=\Omega(\log u)$.

3. Exact enumeration excluded the first six tested basin-relevant positive
   record rows at radii $34,36,38,38,38,38$; it replay-verified $5{,}212{,}387$
   states. This is conditional on the optimizer profile and full return.

## Primary fail-first target

Audit the apparent optimizer-bootstrap gap. With $t=(27X)^{-1}$,

```math
\delta_X
=\log\frac{(1+15t)^2}{(1+9t)(1+19t)}
<\frac{2}{27X}+\frac{2}{27X^2}.
```

Thus AOP-R34 restoration requires

```math
X>1944z^2-1.
```

Combining this with $x_{\min}\le U_{n,u}^{\mathrm{ret}}$ appears to require,
asymptotically,

```math
u\varepsilon
<\frac{319}{1215\cdot1944\,\beta_3^2\log2}+o(1)
=0.0005694251\ldots+o(1).
```

The six computed rows have $u\varepsilon\approx
0.573,0.178,1.002,1.567,1.873,1.921$, so their optimizer conditioning is not
supplied by AOP-R34.

## Requested return

1. Prove or refute the exact bootstrap calculation and decide whether it is a
   genuine no-go for the raw-gap plus independent-matching architecture on a
   broad closest-row family. Check whether any proved hypothesis forces the
   ultra-close regime above.
2. At the necessary radius $8^R\asymp1/\varepsilon$, the AOP-R26 matching
   loss becomes first order. Derive the sharp constant comparison, or prove
   that matching restoration and window exclusion cannot be made compatible.
3. If possible, prove a prefix-entropy/residue-persistence theorem showing
   that the AOP-R35 interval must retain survivors at
   $R=\Theta(\log(1/\varepsilon))$; that would kill the row-uniform window
   route. If the route survives, identify the shortest theorem that either
   gives order-sensitive profile stability at the actual return scale or
   extends the root incompatibility beyond $B^\star$.
4. Then consider the proper-first-hit lattice: AOP-R28--R29
   give an exact lift/budget and $K\ge72{,}057{,}431{,}991$, but no delay-
   magnitude exclusion. Treat the terminal-even branch only if a short exact
   lemma closes it. Deprioritize signed-excursion and trace targets unless you
   can exhibit a direct proved interface to AOP.

5. If the above routes are nonviable or found irrelevant, pursue the most natural lines available in the adversarial sense and occam's razor sense.

The goal is to push hard on the viability of the AOP program.