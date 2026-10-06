# EIS Follow-Up Theory-Return Audit

Date: 2026-08-21

Status: completed provenance, overlap, proof, scope, and notation audit;
verified mathematics promoted; strategy reconciliation deferred

## Intake And Placement

The two byte-exact received returns are:

1. [`EIS-list-return-20260821.txt`](./snapshots/EIS-list-return-20260821.txt),
   SHA-256
   `c203c5ad3876b0cf57f2b4a39fbc598ca82a22d7ec0236f985134e5cb04268be`;
2. [`EIS-tree-return-20260821.txt`](./snapshots/EIS-tree-return-20260821.txt),
   SHA-256
   `1ee585d7dc2db212e2af79a3b9457b52097cc566a990ed10b9b2a22136f30067`.

Distinctive-text and hash checks found no prior repository copy. No new
workspace is warranted. Both returns concern the existing full-$D$ endpoint
code, its positive-mass refinement quotient, and its target fiber, so their
canonical home is Endpoint Image Tractability. The proposed three-replica
and long-horizon list-decoding programs are recorded below and in the work
ledger, but no direction, priority, debt, TODO, state-packet, or high-level
navigation file is changed in this intake round. The local immutable-snapshot
catalog is updated solely for provenance.

## Disposition Summary

| Received package | Disposition | Canonical home |
|---|---|---|
| Endpoint polynomial and positive carry factorization | Verified, renamed to avoid the physical branch-map namespace, and promoted | `EIS-R17` |
| Ambient Pascal kernel, terminating normal form, and wrap factorization | Verified on the stated extended lattice and promoted; no legal-domain confluence inferred | `EIS-R18` |
| Reverse-run polynomial, suffix-jet injectivity, and ending-zero target identity | Verified and promoted with a reciprocal-variable rename | `EIS-R19` |
| Rooted numerator injectivity | Already proved in `RWZ-R20`; imported rather than duplicated | `EIS-R20` proof import |
| Common-prefix cylinder capacity | Verified; strengthened with the existing sharp fixed-signature endpoint bound and promoted | `EIS-R20` |
| Quotient-to-prefix pinning and deterministic suffix decoder | Verified for fixed prefix length and weight and promoted | `EIS-R20` |
| Global “unique-decoding transition” | Narrowed: uniqueness is inside one fixed prefix cylinder; quotient pinning also fixes $(k,A)$ | `EIS-R20` scope note |
| Distinct $q$-fold collision criterion and $q=20/21$ entropy arithmetic | Verified and promoted; the random-code scale remains a benchmark, not a distribution theorem | `EIS-R21` |
| Alias/gauge/nonalias energy decomposition | Not yet a mathematical identity because the three summands are undefined and need not be disjoint | EIS work Entry 16 |
| Three-replica freshness alternative `FCT_3` | Conjectural program statement; “critical constraint,” “rectify,” and the alias quotient require definitions | EIS work Entry 17 |
| Survivor-pressure hierarchy and Tests A--E | Retained as possible falsification designs; no computation authorized or run | EIS work Entry 17 |
| Reorganization of IA Direction 12 and route demotions | Strategy proposal only | Deferred second-round reconciliation |

## Proof And Scope Verification

### Positive carry certificate

For a length-$n$, weight-$u$ word, the endpoint and determinant polynomials
evaluate to $\rho(w)$ and $D$ at $X=2$. If $x=\rho(w)/D>0$, the received
remainder has nonnegative coefficients below degree $n$ and leading
coefficient $-x$. Division by the monic polynomial $X-2$ gives an integral
quotient. The coefficient recurrence then makes every carry coefficient
strictly positive, including the constant coefficient. The derivative
identity is also exact:

```math
R^{(k)}(2)=-k\operatorname{Car}_{w,x}^{(k-1)}(2)<0,
\qquad 1\le k\le n.
```

The converse follows by evaluation at $X=2$. This certificate is a new
positive polynomial presentation, but no additional exclusion follows from
its sign pattern alone. Direct exact enumeration checked the positive carry
recurrence for every closure word through length $12$.

### Ambient Pascal presentation

Every local Pascal relation remains inside the extended coordinate domain
$b\ge0$, $u+a-b\ge0$. Downward expansion terminates because $b$ decreases.
The boundary images are distinct monomials $X^{u+a}$, so the boundary
remainder is unique and the local relations generate the full kernel. This
proves confluence only in the free abelian extended lattice. It does not
show that two legal cell configurations with the same normal form are
connected through legal intermediate supports, or that positive set-valued
rewrites stay legal.

The resulting normal form is a necessary invariant for `EIS-R7` legal
connectivity. Different normal forms rule out connectivity by those moves;
equal normal forms do not prove it.

Direct coefficient comparison also checked the normal-form identity on all
extended coordinates with $1\le u\le7$ and $0\le b\le7$ in the tested
finite box.

### Reverse-run jet and target identity

The reciprocal identity and run expansion follow term by term by partitioning
one-bits according to the number of zeros after them. Triangular recovery of
the coefficient of $T^q$ proves suffix-jet injectivity. For an ending-zero
word, telescoping at $T=1/2$ gives the stated target identity. Direct exact
enumeration independently checked this identity for every ending-zero binary
word through length $10$.

The depth-$z$ jet is an exact serialization. It does not by itself imply an
entropy collapse at an earlier linear depth.

### Prefix-cylinder capacity and pinning

The integer numerator decoder is already present in the proof of `RWZ-R20`.
After a common prefix of length $k$ and weight $A$, cancellation leaves two
length-$N=n-k$, weight-$U=u-A$ suffixes with difference divisible by $D$.
The existing fixed-signature endpoint interval gives the stronger estimate

```math
D\le |\rho(s)-\rho(t)|
\le(2^{N-U}-1)(3^U-2^U)<2^{N+U}.
```

Thus the received weighted-depth inequality is valid. Exact enumeration
checked it for all colliding fixed-weight word pairs through length $12$.

For fixed $(k,A)$, successive parity decoding proves that
$p\mapsto\rho(p)\bmod 2^k$ is injective. Hence a quotient $0<x<2^k$ pins
the prefix only after $(k,A)$ are supplied, and the resulting exact suffix
numerator can then be decoded without branching. The return's stronger prose
about a whole endpoint fiber becoming uniquely decodable was not retained:
different prefix cylinders or prefix weights are not excluded. Exact
enumeration independently checked the prefix-residue injection for all
$k\le12$.

### Distinct collision order

If $N_r$ is a rooted endpoint-fiber size, the falling-factorial sum counts
ordered distinct replicas exactly. A positive coprime cycle supplies $n$
distinct rotations in the zero fiber, so a total distinct $q$-collision
count below $(n)_q$ excludes it. Along the stated near-critical families,

```math
\frac{\binom nu^q}{D^{q-1}}
=2^{(1-qc_*)n+o(n)}.
```

The arithmetic is correct: $q=20$ is the first integer with negative
exponent, but its margin is only $0.000889456\ldots n$; $q=21$ gives
$0.050933929\ldots n$. This is a random-code benchmark only. By `EIS-R3`,
raw collision moments remain target-blind, and exact aliases may dominate
them.

## Symbol Reconciliation

| Received notation | Canonical notation or disposition |
|---|---|
| $P_w(X)$ | $\operatorname{Num}_w(X)$; avoids the persistent gap-poset base $P_{u,z}$ |
| $F_{n,u}(X)$ | $\operatorname{Det}_{n,u}(X)$; avoids the upper-filter base $F$ |
| $C_{w,x}(X)$ | $\operatorname{Car}_{w,x}(X)$; avoids the physical branch maps $C_b$ and $C_w$ |
| $\mathscr F_u$ | $\mathscr G_u^{\mathrm{Pas}}$; typed as an ambient free abelian group |
| $\Pi_u$ | $\operatorname{Pas}_u$; avoids the canonical parity projection $\Pi_{\mathbf e}$ |
| $\mathsf N$ | $\operatorname{NF}_u^{\mathrm{Pas}}$ |
| $B_w(Y)$ | $\operatorname{Rev}_w(T)$; $Y$ remains the reserved reduced Knight coordinate, while $T$ is explicitly local |
| $A_q$ for cumulative suffix weight | $U_q^{\mathrm{suf}}$; avoids anchored and Apéry $A$ families |
| $\omega(p)$ | $\operatorname{pdepth}(p)$; avoids the endpoint increment $\omega_M(g)$ |
| $\mathcal E_q^{\ne}$ | $\operatorname{Col}^{\ne}_q(\rho;D)$; extends the canonical collision notation and avoids existing energy symbols |
| Bare `alias/gauge/nonalias` summands | Not admitted until their domains and disjointness are defined |

The shared polynomial-code symbols are added to the canonical glossary. The
run lengths $\nu_q$, quotient $x$, suffix parameters $(N,U)$, and difference
polynomial $H$ remain theorem-local.

## Exact Boundary After Intake

The new theorem layer provides a positive carry representation, a complete
ambient formal refinement quotient, exact reverse-run reconstruction, and a
linear weighted-depth uniqueness bound inside fixed prefix cylinders. It
does not exclude the unique completion in any cylinder, classify legal
Pascal connectivity, prove freshness among three replicas, or control a
distinct $21$-fold collision count. Those are strategy candidates for the
separate reconciliation round, not established direction in this intake.
