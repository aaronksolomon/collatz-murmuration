# NFI1 ordinary-product attempt — the same-current divisor and square boundary

Author: internal support `/root/product_geometry` to ORCA15.
Date: 2026-10-19 UTC.
Status: analytic author note; independent review pending. This is an exact same-pair specialization of the adopted AOP-R56 completion resource, applied to the new NFI1 carrier. It is not a new proof that a pair repair exists or that its variable-outside union is empty.

The source is `support03/product_geometry_r55_successor.md`, 17,611 bytes, SHA-256 `6ed6b1e8074cadb6df410214b78e0c2d286e58fff0f3c2c99561bb40f2531e2c`. NFI1 itself remains pending its independent review at this note's creation. All previous BFS files stay unchanged.

## 1. Preserve the actual assignment while isolating the product equation

Take an NFI1 assignment $x$ and select any two mutable phases $i,j\in I=J^c$ with the same original current exponent $e\in\{1,2\}$. The guaranteed transverse pair is one available choice. Freeze every other assigned source and its attached history. Write

```math
S=x_i+x_j,\qquad P_0=x_ix_j,
\qquad C_{\mathrm{out}}
=\prod_{t\ne i,j}\frac{3x_t+1}{2^{e_t}x_t}
=\frac{A_o}{B_o},
```

where $A_o,B_o$ are positive coprime integers. They are odd three-units because the outside ratio is the product of ordinary odd three-unit terminals divided by ordinary odd three-unit starts.

Let the candidate repaired sources be $r$ and $S-r$. Keeping $S$ fixed preserves both exponent-group totals and hence the exact original first moment. Their full common native/history period is

```math
d=2^{e+1}Q,
\qquad r=x_i+dt,
\qquad S-r=x_j-dt,
\quad t\in\mathbb Z.
\tag{PAIR1.1}
```

There is no reason to multiply this period by $3^m$ when seeking exact product: exact equality itself supplies the global product digits. Requiring an extra coordinate-wise residue modulo $d3^m$ would unnecessarily restrict the repair class. The original outgoing valuations, incoming PINs and future cylinder are retained by the period $d$.

The pair is outside the frozen root window. Thus neither declared history contains a phase-zero occurrence, and every previously paid occurrence-root bound remains attached to an unchanged center. The root itself and its inherited actual first-loss property are unchanged.

## 2. The ordinary product becomes one exact divisor condition and one square

For any positive pair of sum $S$ and product $P$,

```math
\frac{(3r+1)(3(S-r)+1)}{2^{2e}r(S-r)}
=\frac{9P+3S+1}{2^{2e}P}.
```

Define the integer

```math
D_o=2^{2e}B_o-9A_o.
\tag{PAIR1.2}
```

The exact ordinary product equation is equivalent to

```math
D_oP=A_o(3S+1).
\tag{PAIR1.3}
```

Necessarily $D_o>0$ for positive sources. Furthermore $D_o$ is odd and a three-unit, and

```math
\gcd(D_o,A_o)=\gcd(2^{2e}B_o,A_o)=1,
```

because $A_o$ is odd and coprime to $B_o$. Consequently an ordinary integer pair requires

```math
\boxed{D_o>0,\qquad D_o\mid(3S+1).}
\tag{PAIR1.4}
```

When PAIR1.4 holds, put

```math
P_* = A_o\frac{3S+1}{D_o},\qquad
\Delta=S^2-4P_*.
```

An ordinary pair exists algebraically exactly when $\Delta\ge0$ is an integer square and the resulting roots

```math
r_\pm=\frac{S\pm\sqrt\Delta}{2}
\tag{PAIR1.5}
```

are integers. Since $S$ is even and $P_*$ is integer, a square $\Delta$ is divisible by four and its square root is even, so the root-integrality parity condition is automatic here. Oddness, the full native residues, physical bounds and chosen labeling are still tested below. The case $\Delta=0$ is permitted algebraically; it need not satisfy the two labeled native classes.

In particular, $D_o>3S+1$ rejects this pair immediately. The additional real condition $4P_*\le S^2$ and the ordinary square condition remain necessary even if $D_o\mid3S+1$.

## 3. Exact same-carrier admission of the roots

Every declared past or future state of center $i$ is a prescribed affine function with positive slope of its new source $r$; the corresponding states of center $j$ are affine functions with positive slope of $S-r$. All original basin and phase-cap inequalities therefore define an explicit intersection of open intervals for $r$. Intersect it also with

```math
q_i-B<r<q_i+B,\qquad
q_j-B<S-r<q_j+B
```

if the repair is required to stay in NFI1's same paid source-error carrier. Endpoints can instead be taken closed only where the carrier itself used a non-strict error bound; original physical caps and basin remain strict. Write the resulting interval as $\mathcal I$; the original NFI1 pair proves it nonempty before the product condition is imposed.

Thus an exact same-pair completion in that carrier exists if and only if:

1. PAIR1.4 holds.
2. $\Delta\ge0$ is an integer square.
3. At least one labeled root $r_\pm$ belongs to $\mathcal I$ and satisfies $r_\pm\equiv x_i\pmod d$.

The other source then equals $S-r_\pm\equiv x_j\pmod d$. The native period pays both sets of ordinary histories; there is no independent inference from real interval membership to integrality or valuations. At most two labeled values need consideration, but no numerical enumeration or source search has been performed.

R53 is retained automatically for any such pair repair. The total signed displacement is unchanged. At least $u-f-7$ endpoint coordinates survived in NFI1; changing two further coordinates leaves at least $u-f-9\ge5f-3\ge12$ of them, each with displacement at least $3QR$. They still give absolute displacement above $240Q$ while the signed total remains at most $6Q$. Hence the same $39/41$ compensation bound persists. All other sources and attached histories remain the actual old assignment.

If the exact repair is admitted within $B$, the convex identity itself supplies all necessary first-variation inequalities for its actual remainder. This observation is conditional on exact completion; it does not establish one.

## 4. Why the newly paid first-variation band does not complete the arithmetic

For the existing NFI1 pair, the same product residual is exactly

```math
\Pi(x)-1
=\frac{A_o(3S+1)-D_oP_0}{2^{2e}B_oP_0}.
\tag{PAIR1.6}
```

The denominator is a three-unit. Its already paid finite product precision gives only

```math
D_oP_0\equiv A_o(3S+1)\pmod{3^{K+m}}.
\tag{PAIR1.7}
```

Because $D_o$ is a three-unit, this is a congruence for $P_0$ with no ordinary divisibility at the primes of $D_o$. For the guaranteed transverse pair, the normalized product derivative is a unit and the previously proved local lift gives the corresponding three-adic parameter root. Neither its existence nor the finite representative implies PAIR1.4 or an ordinary square in PAIR1.5.

The new inequalities on $H$ and the convex remainder constrain the real size of PAIR1.6. They do not, in the present proof, bound the reduced integer $D_o$ strongly enough to force $D_o\mid3S+1$, nor prove the square or labeled interval condition. Conversely, no lower bound $D_o>3S+1$ has been proved over every admitted outside product produced by NFI1. That would require control of ordinary cancellation in the same outside histories, precisely where the coarse reduced-height route stops.

This is the smallest remaining failure of this two-source route: a ternary local root and an admitted necessary first-variation band have not been converted into the ordinary divisor, square and native-interval conjunction. Adding more finite product digits without a separately paid ordinary height bound does not repair that implication.

The complete criterion is already a specialization of AOP-R56's two-free-block product/moment resource. Its present role is to make the exact remaining arithmetic on the newly constructed assignment explicit. It supplies no new invariant, no pair-attainment theorem and no rejection of the union obtained by varying the outside assignment or freeing more coordinates. Failure for the guaranteed transverse pair, if later certified, would still have only that stated fixed-outside pair scope.
