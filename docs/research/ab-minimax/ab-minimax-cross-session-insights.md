# AB Minimax Proof - Cross-Session Insights

This note preserves cross-session observations from bounding-side analysis that
may be transferable to the AB proof. It was promoted from
`tmp/ab-minimax-insights.md` during repository cleanup.

---

## 1. Nearly Constant Weights

In the crest-test converse you need:

```math
\sum_\ell w_\ell
\left[
\left(\tfrac{3}{4}\right)^{d_\ell} - \tfrac{3}{4}
\right] < 0
```

where $w_\ell = (9/8)^\ell (3/4)^{A_{\max,\ell}}$.

Key observation: $(9/8) \cdot (3/4)^{a/b} = 1$ exactly when
$a/b = \log_{4/3}(9/8) \approx 0.4094$, which is precisely the block density
at the continued-fraction convergent milestones where the AB word lives. Along
any AB word at a convergent milestone, the per-cycle weight
$(9/8) \cdot (3/4)^{a_\ell/b_\ell} \approx 1$, so the $w_\ell$ are
approximately constant.

The weighted sum then has the same sign as the unweighted
$\sum [(3/4)^{d_\ell} - 3/4]$. This means the ballot condition $P_m \leq 0$
for all $m$ (observed experimentally in the residual cases) is the actual
sufficient condition to prove, not a proxy for a harder weighted statement.

---

## 2. Integer Handle On The Fixed Point

From the block algebra:

```math
\left(\tfrac{3}{4}\right)^a
\cdot
\left(\tfrac{9}{8}\right)^b
=
\frac{3^u}{2^n}
\equiv R
\quad \text{(exactly)}
```

Then $B = \frac{2/3}{1-R} = \frac{2}{3} \cdot \frac{2^n}{D}$. At
continued-fraction convergent milestones $D \approx 2^n/n$, so
$B \approx \frac{2}{3}n$, an integer-valued quantity.

The crest condition $\rho_{r^*} \geq B$ translates directly to a gap
inequality involving $D$ and $3^u$ with no floating-point approximation. This
identity connects the block-word algebra to the denominator $D$ in a way that
may allow phrasing the minimax bound as a pure integer statement about
continued-fraction best approximations. This identity is established in the
bounding-side work but not yet integrated into the AB doc.

---

## 3. Residual Cases And BA-To-AB Transfer

The residual cases all have $d_\ell = 0$ somewhere (equal arcs) but no
strictly negative $d_\ell$. The key structural move:

> If an equal arc ($d_\ell = 0$) appears before a large-discrepancy arc
> ($d_{\ell'} \geq 2$), swapping a BA block at the equal-arc position to AB
> transfers one unit of discrepancy forward. By the $\Delta\rho$ formula, this
> increases $\rho_{\min}$, contradicting the original word being a local
> optimum.

So any locally optimal non-winner cannot have a "zero" followed by a "big
positive", which is exactly the ballot condition. This would close the residual
cases via the same BA-to-AB swap argument already used elsewhere, without new
machinery.

Most actionable near-term target: the BA-to-AB transfer at an equal-arc
position is already the core tool. Showing it also forbids the "zero before
big-positive" ballot pattern would collapse the residual cases into the same
framework.

---

## 4. Recursive Two-Height Gap Structure

In the two-height (Beatty / mechanical-word) regime, the gap vector $(g_i)$
takes only two values
$\{\lfloor n\alpha \rfloor, \lceil n\alpha \rceil\}$. The indicator sequence
of "tall" gaps is itself a mechanical word on a shorter alphabet: the next
level in the Euclidean / Stern-Brocot descent.

The crest-test argument is therefore self-similar: proving it for a length-$n$
AB word reduces to proving the ballot condition for the length-$q_{k-1}$
sub-word. A clean induction on the continued-fraction depth of $n/u$ should
close the two-height case entirely, with the AB structure at each level
providing the base case.

---

## Summary / Priority

| Insight | Leverage | Effort |
|---------|----------|--------|
| Insight | Leverage | Effort |
|---------|----------|--------|
| Weights nearly constant | Simplifies converse proof statement | Low: already observed |
| BA-to-AB at equal arc | May close residual cases with existing tool | Medium: needs $\Delta\rho$ sign check |
| $R = 3^u/2^n$ identity | Integer-level reformulation of crest condition | Low: identity already proved |
| Recursive Euclidean structure | Potential clean induction proof | Higher: needs two-height induction setup |
