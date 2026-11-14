# T3REV1 — Independent review of TOPAZ3/02 Entry 3

Reviewer: **T3REV1**, continuing independent nonauthor lineage.
Date: **2026-11-13 16:09 -0800 (America/Los_Angeles)**.
Scope: exact Entry 3, candidate T3-M, equations (T3.63)–(T3.72),
in TOPAZ3/02. This is a separate review of the physical-time projection,
the local accounting identity and the common native family.

## Pin and disposition

Reviewed whole work-file SHA-256:

```text
ef66ec15e14d1dace76b7d9e9da8e9cdd9ef6eb540087dd3ddce6c0cab83be57
```

Publication identifiers supplied by TOPAZ3:

```text
Git blob: 21fad92dae67c0b292278f4f166ba5e05f2622f8
Commit:   8a9c73146168b61ea9b8daf6e613902da695f7e1
```

**ACCEPT Entry 3 as written.** The full physical-time simplex, its native
attainment, the exact leading-profile identities, and all displayed
limits of the three-run family are valid. No mathematical proof repair
is requested.

Entry 2 retains its separate earlier receipt. The new verdict here does
not extend to the prospective growing-run-count construction mentioned
in §3.4, nor to an unwritten canonical assembly.

The inherited arithmetic input is TOPAZ3/01 (T3.45), at frozen blob
7ffaa28c6a1efb75acb968b04e9813517868f557, with its fixed-run duration
review. The native full-word congruence is /01 (T3.52), with the existing
frontier/attainment review. The padded representative is /02 (T3.59),
separately reviewed at the Entry 2 pin. None of those unchanged verdicts
is being used to bypass review of the new scope or assembly.

## 1. Domain and necessity of the physical-time simplex

The run count is fixed. The selected starts, odd cofactors and all run
and separator lengths belong to one ordinary positive integer shortcut
trajectory, and each selected odd run is maximal forwards. The initial
height tends to infinity.

If the coordinate limits exist, nonnegativity is immediate and the
accepted duration theorem gives

```math
\sum_i u_i+\sum_i v_i
=\lim\frac{N}{H_0}\le1.
```

For the one-run case, which is included in /02's $r\ge1$ convention,
the same necessity is simply $a_0\le H_0$. No extra arithmetic theorem
is needed for that edge case.

The simplex is asserted as the set of possible limiting coordinate
vectors. It does not assert coordinate convergence for every native
sequence. The necessity does not require intermediate heights to grow;
the attainment result happens to produce that stronger property.

## 2. Native attainment for every point, including the boundary

For a fixed target $(u,v)$ with total $S\le1$, the prescribed lengths give

```math
N=Sm+r\lfloor\sqrt m\rfloor+O_r(1).
```

Here the errors from flooring the target coordinates and adding one to
each separator are bounded because $r$ is fixed. Every odd-run length
is eventually positive and tends to infinity. Every separator is
positive.

The existing congruence argument did not depend on bounded separators.
Its modulus $M=2^{N-a_0+1}$ and its leading odd coefficient remain valid
for these prescribed lengths. The full congruence includes the final
even source. Its reduction through the successive connector identities
forces integral, positive, odd intermediate cofactors, hence the exact
forward-maximal runs and complete separators.

For $S=1$, the one-lift representative satisfies
$M<q_0<2M$, and therefore

```math
N+1<H_0<N+2.
```

It follows that $H_0/m\to1$, even though the added square-root terms make
$N$ slightly larger than $m$.

For $S<1$,

```math
m-N=(1-S)m-r\lfloor\sqrt m\rfloor+O_r(1)\longrightarrow\infty.
```

Thus the exponent in the padded lift is eventually a nonnegative
integer. The identity

```math
q_0=q_*+M2^{m-N}
=q_*+2^{m-a_0+1}
```

gives the same full native residue and

```math
H_0=m+1+
\log_2\!\left(1+\frac{q_*}{2^{m-a_0+1}}\right)
=m+1+o(1),
```

because the positive ratio is smaller than $2^{N-m}$.

Consequently the prescribed normalized run and separator lengths converge
to their targets in both cases. This includes $S=0$ and every simplex
corner. Since the actual cofactors are positive integers,

```math
H_i=a_i+\log_2q_i\ge a_i\longrightarrow\infty.
```

This proves the stated native realization even when an intermediate
normalized height is zero. The representative has no least-residue or
incoming-history property beyond what the source explicitly states.

## 3. Heights, cofactors and the zero-height boundary

For a complete connector the exact recurrence is

```math
H_{i+1}=H_i+\beta a_i-c_i+\delta_i,\qquad 0<\delta_i<1.
```

There are only finitely many connectors. Dividing the telescoped
recurrence by $H_0$ therefore proves the first formula in (T3.66).
The last peak satisfies
$\log_2(y+1)=H_{r-1}+\beta a_{r-1}$, proving the second.

The cofactor formula follows from the exact identity
$\log_2q_i=H_i-a_i$. Direct expansion verifies

```math
h_i-u_i
=1-S+\lambda\sum_{k<i}u_k
+\sum_{k>i}u_k+\sum_{k\ge i}v_k.
```

The last sum ends at $r-2$ as stated. Every term on the right is
nonnegative, so the complete simplex respects the individual gates
$0\le u_i\le h_i$.

For $h_i>0$, division gives the stated fraction limit $u_i/h_i$.
For $h_i=0$, one necessarily has $u_i=0$, and the cofactor limit remains
zero, but these leading coordinates do not determine $a_i/H_i$.
The explicit $0/0$ qualification is essential and correctly retained.
A vanishing normalized height is compatible with an unbounded actual
height, as the construction and the later $\tau=0$ example demonstrate.

The completeness sentence is valid in its declared projection:
no extra necessary condition depending only on these normalized
physical-time coordinates can delete an attainable simplex point.
It makes no assertion that this projection decides prime factors,
return errors, other predicates, or a growing-complexity uniform law.

## 4. Local duration accounting

For the consecutive window $i,\ldots,j$, its duration through peak $j$
has leading coordinate

```math
d_{ij}=\sum_{k=i}^j u_k+\sum_{k=i}^{j-1}v_k.
```

The suffix $R_{>j}$ includes the separator immediately after that peak
when it exists. Subtracting $d_{ij}$ from $h_i$ gives exactly

```math
h_i-d_{ij}
=1-S+\lambda\sum_{k<i}u_k+R_{>j}.
```

All index endpoints are correct, including singleton windows and the
whole window $0,\ldots,r-1$. In the latter case the identity reduces to
$1-S$.

If $h_i>0$, the actual local ratio tends to $d_{ij}/h_i$. Its limit is
one if and only if all three nonnegative terms on the right vanish.
Thus the three stated leading equality conditions are necessary and
sufficient. Earlier separator time need not vanish: its cost already
appears in $S$, and it correctly cancels from this expression.

If $h_i=0$, the same accounting identity remains true, but it cannot
determine a ratio on the smaller actual scale. The source explicitly
excludes that invalid inference.

Accordingly these leading local duration constraints are consequences
of the global duration and the exact height recurrence. They supply no
additional additive arithmetic charge. This absorption verdict is
limited to the displayed leading physical-time projection; it does
not discard possible finer-scale information.

## 5. The common three-run family

Let $b=\lfloor\sqrt m\rfloor$, $d=\lfloor m^{3/4}\rfloor$, and fix
$\tau\in[0,1]$. The prescribed family has

```math
N=m+d+2b+O(1),\qquad H_0=N+\kappa,\qquad 1<\kappa<2.
```

The one-lift bound gives the exact range for $\kappa$. Substitution in
the recurrence yields precisely (T3.71):

```math
H_1=\lambda a_0+a_1+c_1+a_2+\kappa+\delta_0,
\qquad
H_2=\lambda(a_0+a_1)+a_2+\kappa+\delta_0+\delta_1.
```

For every fixed $\tau$, including zero, $a_1/b\to\infty$. These expressions
then give

```math
\alpha_0\to0,\qquad \alpha_1\to1,\qquad \alpha_2\to0.
```

Both displayed adjacent products therefore tend to $\lambda$ on the
same native path. The two local duration deficits are exactly

```math
H_0-(a_0+c_0+a_1)=c_1+a_2+\kappa,
\qquad
H_1-(a_1+c_1+a_2)=\lambda a_0+\kappa+\delta_0.
```

The first is $o(H_0)$. The second is $o(H_1)$ because $H_1$ is at least
of order $m^{3/4}$, whereas $a_0$ is of order $\sqrt m$.
This verifies both local duration limits and global duration saturation.

The leading coordinates are
$(u_0,u_1,u_2)=(0,\tau,0)$ and
$(v_0,v_1)=(1-\tau,0)$.
Consequently the separator proportion, middle-run proportion and last
peak logarithmic height in (T3.72) follow exactly as stated.

At $\tau=0$, $H_1$ and $H_2$ grow on the $m^{3/4}$ scale while $H_0$
grows on the $m$ scale. Thus all selected heights still tend to infinity,
and the inherited product theorem is applicable. This endpoint neither
violates that guard nor obtains its local ratio from an undefined
leading-scale quotient.

At $\tau=1$, the first separator is bounded, and the same equations
remain valid. The statement that every run grows concerns the selected
odd runs; the separators are separately prescribed.

## 6. Logarithmic-height agreement does not become a precise return

At $\tau=1/\lambda$ the selected peak has leading logarithmic height
one relative to the entrance, but

```math
\lambda\sum_i a_i-N
=\beta m^{3/4}+O(\sqrt m)\longrightarrow\infty.
```

The floor errors are bounded. The positive $\beta m^{3/4}$ term dominates
the square-root-scale terms. The exact affine formula for this word is

```math
y=\frac{3^{\sum_i a_i}x_0+B}{2^N},
\qquad B>0.
```

It follows that
$y/x_0>3^{\sum_i a_i}/2^N\to\infty$.
Hence the explicit family supplies the claimed multiplicative overshoot
and cannot be presented as the missing precise-return witness. The proof
uses the same selected endpoint and original source throughout.

## Final scope and review boundary

The new constructive content is the full physical-time projection and
the common family with movable separator proportion. The inequalities
and leading local equality conditions reuse the inherited fixed-run
resource and exact recurrence.

Retain these restrictions when consolidating:

- fixed $r$ before the limit;
- the full native congruence and final even source;
- the $h_i>0$ guard for quotient conclusions from leading profiles;
- separate subleading analysis when $h_i=0$;
- the distinction between logarithmic-height agreement and return error;
- the distinction between this complete projection and additional
  arithmetic or growing-complexity predicates.

No repository, board, canonical surface or owned work file was edited.
No numerical or formal run was performed. No additional construction was
coauthored by this reviewer.

