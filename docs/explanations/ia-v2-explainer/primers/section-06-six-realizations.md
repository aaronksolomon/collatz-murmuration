## §6. Six equivalent realizations

> **Status: Proved.** This is RE-R6. It is a theorem about the six objects
> listed below where their legal, canonical, coprime positive-$D$ domains
> overlap, at a canonical odd-step root.

The preceding sections have described the same obstruction in several
coordinate systems. RE-R6 identifies those descriptions exactly. This is not
just a list of tests that happen to give the same answer: there are natural
maps between the relevant quotient groups, and under those maps each object
has the same coordinate in the cyclic group $\mathbb Z/D\mathbb Z$, up to a
unit factor.

There are two qualifications in that statement. First, the objects are not
literally equal before the coordinate systems are identified. A vector class
in one cokernel is not the same kind of object as a polynomial value modulo
$D$. Second, some formulas differ by a *unit*: a number invertible modulo
$D$. Multiplying by a unit changes the label of a residue but cannot change
whether that residue is zero. Since $D=2^n-3^u$ is odd and is coprime to $3$,
the powers of $2$ and $3$ that occur below are units modulo $D$.

A natural identification here is an isomorphism determined by the
construction, rather than an arbitrary relabeling of the $D$ classes. For
example, eliminating the physical zero steps sends a physical vector to its
odd-step coordinates, and the inverse map restores the eliminated entries by
the same recurrence. This gives a specified isomorphism between the physical
and odd-phase cokernels. The diagonal bridge gauge supplies the next specified
isomorphism. Finally, evaluation at the Knight unit identifies the resulting
cyclic quotient with $\mathbb Z/D\mathbb Z$. Each comparison can therefore be
followed in both directions.

This also explains why classes and representatives must be kept distinct. A
class is an equivalence class modulo the image of an operator; a
representative is a particular vector or polynomial chosen from that class.
The class determines the obstruction. The representative may additionally
have small coefficients, nonnegative entries, sparse support, or a useful
order. Those properties generally do not survive an arbitrary change of
representative, so RE-R6 records them rather than treating the final residue
as the whole structure.

### The six coordinates

At the chosen root, the six realizations are:

| Coordinate system | Obstruction representative | Information retained by the representative |
|---|---|---|
| Physical cyclic operator | $[\mathbf w]\in\operatorname{coker}A_w$ | the complete binary word and its physical cyclic order |
| Physical carry | $-2^n[\kappa]\in\operatorname{coker}A_w$ | the bounded local carry produced by a binary lift |
| Odd-phase operator | $[\mathbf1]\in\operatorname{coker}\mathcal B_{\boldsymbol\gamma}$ | the zero-gap word between successive odd steps |
| Weighted bridge gauge | $[2^{-L}]\in\Lambda_L/\mathcal G_a\Lambda_L$ | bridge heights and the positivity constraints imposed by legality |
| Laurent section | $3^{u-1}\mathcal P_L(\gamma)\pmod D$ | the sparse set of rooted lifted heights |
| Monodromy extension | $\rho(w)\pmod D$ | the off-diagonal term in the triangular monodromy |

Here $\operatorname{coker}A_w$ means
$\mathbb Z^n/A_w\mathbb Z^n$, as in §2. The odd-phase cokernel and the
weighted bridge quotient are analogous: in each case, vectors that differ by
the image of the displayed operator are treated as equivalent. The Laurent
section is

```math
\mathcal P_L(Y)=\sum_{t=0}^{u-1}Y^{-\mathfrak h_t},
\qquad
\mathfrak h_t=r_t+uL_t,
```

and $\gamma$ is the Knight unit, the common solution of
$\gamma^u=2$ and $\gamma^n=3$ modulo $D$. Negative powers cause no
difficulty here: $\gamma$ is a unit modulo $D$, so
$\gamma^{-m}$ means the inverse of $\gamma^m$.

The exact scalar identity joining the last two scalar realizations is

```math
\rho(w)=F(L)
\equiv 3^{u-1}\mathcal P_L(\gamma)\pmod D.
```

The factor $3^{u-1}$ is part of the comparison. Omitting it would still give
an equivalent *vanishing test*, because it is a unit, but not the correctly
normalized residue.

The canonical odd-step root is part of the normalization as well. Rotating a
cyclic word changes several displayed representatives and may multiply a
scalar coordinate by a unit. Selecting one root fixes those choices so that
the identities above compare exact coordinates, not merely unrooted
vanishing statements.

### Why the carry entry includes $-2^n$

Choose an integral lift $R$ of a solution modulo $2^n$. The carry vector is
defined by

```math
A_wR=\mathbf w+2^n\kappa.
```

Passing to the cokernel kills the left side, and therefore gives

```math
[\mathbf w]=-2^n[\kappa].
```

Thus the carry realization is $-2^n[\kappa]$, not $[\kappa]$ itself. The
latter differs by a unit, so its vanishing is equivalent, but writing the
factor preserves the exact class identity. The reduction to odd-phase
coordinates is then obtained by unimodular elimination of the zero steps,
and the bridge gauge is a diagonal rescaling of that reduced system. These
operations change coordinates without changing the underlying integral
quotient.

### One obstruction, not six independent chances

All six entries vanish simultaneously:

```math
\boxed{
[\mathbf w]=0
\quad\Longleftrightarrow\quad
-2^n[\kappa]=0
\quad\Longleftrightarrow\quad
[\mathbf1]=0
\quad\Longleftrightarrow\quad
[2^{-L}]=0
\quad\Longleftrightarrow\quad
\mathcal P_L(\gamma)=0
\quad\Longleftrightarrow\quad
\rho(w)\equiv0\pmod D.}
```

Equivalently, every entry vanishes exactly when $D\mid\rho(w)$. They must
therefore not be counted as six statistically independent barriers to
admissibility. They are six descriptions of one barrier.

The distinction among the descriptions remains useful. The residue
$\rho(w)\bmod D$ forgets how it was produced. The carry vector retains small
local entries; the bridge representative retains nonnegative heights; the
Laurent section retains sparse support; and the monodromy matrix retains the
triangular extension in which the residue appears. A proof may therefore be
easy in one coordinate and opaque in another even though the final
obstruction class is the same.

![The obstruction class linked to its six exact realizations.](../figures/fig06_five_faces.png)

*Figure 6. The arrows denote the specified identifications and unit
rescalings. The annotations outside the central class record
representative-level information that is retained before scalar reduction.*

The comparison source $\mathbf1-2^{-L}$ is not a seventh obstruction. It is
the affine difference between the mechanical representative $\mathbf1$ and
the candidate representative $2^{-L}$. Its scalar coordinate is the rooted
loss

```math
\Delta_{\mathrm{AB}}^{\mathrm{root}}(L)=M_{u,z}-F(L).
```

Likewise, the modulo-$2D$ rooted refinement and resultants at other roots
contain additional information about particular representatives, but they
are not additional entries in RE-R6.

For the row $(n,u)=(8,5)$ and bridge
$L=(0,0,1,0,1,0)$, §5 found

```math
F(L)=251\equiv4\pmod{13},
\qquad
\mathcal P_L(6)\equiv10\pmod{13}.
```

Since $3^{u-1}=3^4\equiv3\pmod{13}$, the normalized Laurent coordinate is
$3\cdot10\equiv4$, exactly the monodromy residue. The corresponding
cokernel classes are nonzero. The six descriptions agree on
non-admissibility while exposing different reasons one might use in a later
argument.

RE-R6 organizes the framework; it does not by itself exclude cycles. The next
part chooses the bridge and polynomial coordinates because they retain the
ordered height data needed for the boundary and packing arguments.
