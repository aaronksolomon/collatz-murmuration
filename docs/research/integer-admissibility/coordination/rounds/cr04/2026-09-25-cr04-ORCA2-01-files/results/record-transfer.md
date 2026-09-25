# ORCA2/01 — record transfer and an all-k nonmechanical family

Created: 2026-09-25 07:48 -07:00 (America/Los_Angeles).  
Owner: ORCA2; parent [ORCA2/01](../../2026-09-25-cr04-ORCA2-01-work.md).  
Status: analytic author deductions, independent review pending. No new computation or model revision. The [rotation-defect proof](rotation-defect.md) supplies OR1–OR4.

## OR5 — the exact determinization-to-rejection transfer

Let $\theta$ be a fixed original all-rise record of unchanged CR03-R1. Suppose:

1. Every admitted R1 source at every candidate integer root is deterministic, $y=2^{-L}$ for a legal profile selecting $\theta$.
2. Every such deterministic profile has a cyclic word presentation meeting one of OR1 or OR3's rejection conditions.

Then

```math
\mathscr R^{\mathrm{CR03-R1}}(\theta,x)=\varnothing
\qquad\text{for every }x\in J_\theta.
\tag{OR5.1}
```

**Proof.** A putative admitted $y=2^{-L}$ has root $x=\rho(w(L))/D$. The declared root is an integer, hence $L$ is a genuine zero by the inherited integer-cycle criterion. This contradicts the profile-uniform OR1/OR3 rejection. $\square$

This is an explicit composition, not a new determinization theorem. One available sufficient hypothesis for item 1 is [FOX2-D1](../../2026-09-25-cr04-FOX2-01-rev.md#entry-2--exact-original-neighbor-transfer-and-determinization), blob `702babe9b84be82ca403a820ec33d14e9d3c23b4`: each consecutive-original-anchor segment is already fully fixed, a constant-height corridor, or a nonincreasing corridor of height drop at most one with at most three hidden positions. Original predecessor/successor clauses fix its outside hidden positions; the isolated adjacent-height cell uses RABT2-C1 with the actual right odd-unit port. No further propagation test is added. A singleton carrier is another sufficient hypothesis.

**Independent review disposition of FOX2-D1:** accepted at that stated revision and scope. The proof's only nontrivial residual case is C1. With the original successor source and original predecessor's unique allowed adjacent height, both outside ports are genuine odd units on the same common Green source. If the middle normalized source is $\sigma\in[1,2]$, elimination gives $c\sigma=2cdY-9X-3$, $c,d\in\{2,4\}$. The only nonintegral candidate $\sigma=3/2$ would require $2cdY=9(X+1)$, contradicting $3\nmid Y$. Endpoint values force support deterministically. Equal-height corridors and already fixed edges require no new arithmetic. This acceptance does not cover any later two-cell sharpness construction or imply zero exclusion from determinization alone.

Item 2 must hold for all relevant profiles, not just one source face. Without item 1, removing each individual zero does not reject an R1 convex mean. Without item 2, determinization merely identifies actual cycles rather than excluding them.

## OR6 — a complete growing-rise class with no residual k

For each integer $k\ge1$, consider the cyclic word

```math
W_k=(00111)^k011,
\qquad (n_k,u_k,z_k)=(5k+3,3k+2,2k+1).
\tag{OR6.1}
```

These are positive coprime core rows. The word is nonmechanical: it contains $00$, whereas the zero-bridge mechanical word in $n/u<2$ has no consecutive zeros.

**Claim.** Every necklace in (OR6.1) is nonintegral at every root. Moreover, its complete all-rise/histogram record $\theta_k$ has

```math
\mathscr R^{\mathrm{CR03-R1}}(\theta_k,x)=\varnothing
\quad\text{for every }x\in J_{\theta_k},\quad k\ge1.
\tag{OR6.2}
```

This is one explicit covered record per row, not whole-row exclusion and not a strictness witness against an earlier model. The carrier below is a singleton; the purpose is an exact nonvacuous transfer into unchanged R1, not a claim of nonreconstructive admission difficulty.

### Word arithmetic

Take $A=00111$, $B=011$. Then

```math
\rho(A)=76,\quad\rho(B)=10,\quad d_A=5,\quad d_B=-1,
\quad C(A,B)=126,\quad\operatorname{core}_6(C)=7.
```

The count determinant is $5\cdot2-3\cdot3=1$, so every row is coprime and OR3's exact cofactor condition holds. Also

```math
D_k=8\cdot32^k-9\cdot27^k,\qquad D_1=13,
\qquad D_{k+1}=32D_k+45\cdot27^k.
```

Thus $D_k\ge13>7$ for every $k\ge1$. OR3 rejects the entire family with no remaining finite cases. No experiment is a premise of this argument.

### Exact canonical bridge and all-rise coverage

Let $u=3k+2$, $z=2k+1$, and $U_t=\lfloor tz/u\rfloor$. Define $L_0=L_u=0$ and, for $0<t<u$,

```math
L_t=\begin{cases}
1,&t=2\ \text{or}\ t=3j+1\text{ for }1\le j\le k,\\
0,&\text{otherwise}.
\end{cases}
\tag{OR6.3}
```

For $0<t<u$, direct floor evaluation using $z/u=2/3-1/(3u)$ gives

```math
U_{3j}=2j-1\quad(j\ge1),\qquad
U_{3j+1}=2j,\qquad U_{3j+2}=2j+1,
```

at the indicated valid indices; $U_0=0$ and $U_u=z$. With $a_t=U_{t+1}-U_t$, the gap word is

```math
\mathbf g=(0,0,1,0,2)(0,0,2)^{k-1}.
\tag{OR6.4}
```

Every gap is nonnegative, so (OR6.3) is legal. Its parity word is

```math
w(L)=11101100(11100)^{k-1},
```

a cyclic rotation of (OR6.1), obtained by rooting at the first one of the last $00111$ block. Since the row is coprime, the displayed nonnegative bridge is its unique canonical maximum-walk representative.

The complete rise set and histogram are

```math
O=\{1\}\cup\{3j:1\le j\le k\},\qquad
R=k+1,\qquad c_1=k+1,\qquad c_0=2k+1,
```

with maximum height one and terminal gap two. Every positive-height position is already an original rise-successor anchor in $O+1$. Its known height is one. These $k+1$ anchors consume the entire recorded $c_1$ inventory; all remaining positions must have height zero. Therefore the original legal carrier of $\theta_k$ is exactly $\{L\}$, before any global or tuple-dependent screen. Screening can retain that singleton or remove it, never add a profile.

If an R1 admission existed, its source would be $2^{-L}$ and its original root would be $\rho(w(L))/D_k$. The word arithmetic proved this nonintegral at every phase. This proves (OR6.2). In particular no specialized $g=1$ terminal gate was used: this family has $g=2$ throughout.

## Prior and coverage accounting

OR5 is composition of a named determinization result and OR1/OR3, not another independent compatibility mechanism. OR6 is an explicit selected-family application, not a new primitive-mass theorem. Its rise count grows linearly with $u$, but height one and singleton source are acknowledged boundaries; it is not the difficult fractional SG4 class and is not offered as that class's resolution.

CRF-F7.1 applies to the mechanical singleton, not directly to the nonmechanical words in (OR6.1). Existing factor/root gates may also reject some or all of these records. No separation from every older gate has been proved, and this result should not be counted as such a separation. Its retained content is the exact all-k arithmetic and the fully explicit unchanged-R1 transfer.

**Next discriminator:** obtain profile-uniform short-disagreement coverage on a non-singleton record satisfying a reviewed determinization criterion, or exhibit why histogram/rise information cannot force that coverage. On a genuinely fractional record, a declared support revision rather than unchanged-R1 rejection is required. This is a specific remaining task, not a claim of automatic universal coverage.
