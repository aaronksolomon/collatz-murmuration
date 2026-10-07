# OTTER12/02 — independent selected-capacity boundary receipt

Private analytic audit by identity_check for the existing OTTER12 lineage. No remote mutation, researcher claim, experiment, enumeration, or scan.

## 1. Frozen text and verdict

I read the complete saved source:

/workspace/scratch/1d32c8145f54/otter12-02-selected-capacity-boundary.md

Checked SHA256: 8703acfa5b0c73b64a86e7a354596f025ec8d37bd27a869b4092b33671f4a35b.

Checked Git blob: 5f9f487dca4fdf7ffc9c3f4b0471ed995b8dda37.

CB1–CB10 and the final projection boundary are accepted as stated. No literal mathematical repair is needed. The proof establishes divergence of a candidate capacity with fixed local labels; it does not realize those candidates in one cycle or one common canonical field.

## 2. Exact finite integer genealogy

With $M=4\,3^kG$ and $x+1=Mh$, the displayed predecessors satisfy
~~~math
X_{-r}+1=2^{r+2}3^{k-r}Gh,\qquad 0\le r\le k.
~~~
The outgoing state satisfies $X_1+1=2\,3^{k+1}Gh$. Every displayed state is odd, positive, and congruent to -1 modulo 2G. Each edge obeys $2X_{j+1}=3X_j+1$; because its successor is odd, its accelerated exponent is exactly one.

The lower bound $x\ge(3/2)^k(K+1)-1$ gives $X_{-k}\ge K$. The states strictly increase along these one-edges, so the floor holds throughout the displayed block.

This establishes at least k incoming ones and the outgoing one. It establishes neither maximal incoming run length k nor a prescribed boundary exponent before the oldest state. G is a common divisor of the local shifted states; no claim about the exact gcd of a completed orbit is made. These are precisely the source's guards.

## 3. Third-shell band and endpoints

For $A_j=2^{j+1/4}$, $B_j=2^{j+3/10}$, and $x\in[A_j,B_j]$, write
~~~math
3\log_2x=3j+y,\qquad 3/4\le y\le9/10.
~~~
For $x\ge33$,
~~~math
7/4<3\log_2((3x+1)/(2x))<9/5.
~~~
The lower inequality follows from $3^{12}>2^{19}$. The upper follows from $(3x+1)/(2x)\le50/33$ and $50^5<8\,33^5$. Both are strict with the exact affine +1 retained.

Thus the outgoing fractional-plus-increment quantity lies strictly between 5/2 and 27/10. Its floor is 2, while the initial fractional floor is 0. This proves the exact selected-bit equation on the entire closed band, including both endpoints. It does not rely on an asymptotic replacement of T1.

The intervals indexed by distinct integers j are disjoint. The source credits IBEX I8 for the preexisting geometric-interval mechanism and I13 for the third-shell bounds; the proof here is independently complete for the selected bands.

## 4. Integer count and harmonic mass

A residue class modulo M has at least $(B-A)/M-1$ points in a closed interval [A,B]. Each point in the j-th band contributes at least $1/B_j$. Therefore
~~~math
\sum_{\substack{x\in[A_j,B_j]\\x\equiv-1\ (M)}}\frac1x
\ge\frac{1-2^{-1/20}}M-\frac1{B_j}.
~~~
For $\eta=1-2^{-1/20}>0$, every band with $B_j\ge2M/\eta$ contributes at least $\eta/(2M)$.

With $c_0=\min(c,3/4)$, R>=4 gives
~~~math
c_0R\le3R/4\le(4R-1)/5.
~~~
Choose fixed j0 so that all subsequent bands clear the floor and counting threshold. The exact number of complete admissible bands is bounded below by
~~~math
\max\left(0,\left\lfloor\log_2(c_0R)-3/10\right\rfloor-j_0+1\right).
~~~
This is CB8, and it proves
~~~math
\mathcal H_{G,k,K,c}(R)\ge
\frac{\eta}{2M}\log_2 R-O_{G,k,K,c}(1)\longrightarrow\infty
~~~
for fixed G,k,K,c. The use of a subset of the selected progression is sufficient; neither equidistribution nor a density integral is assumed.

The comparisons to $1/(x+1)$ and $\log(1+1/(3x))$ are valid at the stated fixed floor. The source does not add their capacities as independent resources.

## 5. Row controls and bounded demands

I also read the relevant KITE12/17 HSO24A–B, its G=1 declaration, and its final scope. The pinned source blob is 187eefb336da639ad792a2b699290708b519cfb5; the cached file is otter02-peer-kite1217.md.

For fixed odd a>=9, that source chooses infinitely many u divisible by the order of $3/2$ modulo $Q=2^a-1$, with $z=ak$ and total drift $\tau=z-u\log_2(3/2)$ in a fixed positive compact subinterval of (0,1). The irrational-rotation selection and congruence directly yield Q|D. Its row scale is
~~~math
R=\frac1{3(2^{\tau/u}-1)}=\Theta(u).
~~~
It expressly declares G=1 only in a modular/resource relaxation. The capacity source preserves that restriction.

Consequently a demand $\delta_k u/R$ stays bounded, whereas each fixed-depth candidate capacity diverges. The same is true of a fixed fraction of retained global harmonic or closure mass: $W=\tau\log2$ stays bounded and the floor gives $3W<H\le(3+1/K)W$.

A finite family of fixed depths has a common eventual threshold. This is a collection of separate necessary scalar inequalities, not a disjoint assignment of selected states and not simultaneous periodic realization.

The optional positive linear cardinality cap also passes: cutting at $\min(c_0R,M\theta u/2)$ leaves a cutoff of order u, but at most $\theta u/2+1\le\theta u$ progression points for sufficiently large u. The same logarithmic number of bands remains.

## 6. Scope boundary

The proof retains distinct integer candidate values, the exact arithmetic progression, the finite one-edge genealogy, the selected outgoing third-shell bit, the local state floor, and the finite strong-low window.

It does not retain a completed least-period orbit, global exact shifted gcd, one canonical height field, exact phase positions, a boundary exponent before the finite past, endpoint-zero membership, or simultaneous disjoint packet realization. The oldest finite predecessor is not asserted to possess another admissible predecessor; that is outside the prescribed k-edge past.

It also does not retain OAK's common-root fixed-height corridor. That corridor has bounded multiplicative width, whereas the candidate window here grows from a fixed floor to order R. Its harmonic integral may therefore grow logarithmically without contradicting OAK's bounded-corridor estimate.

The KITE resource rows have total drift bounded away from zero. They do not satisfy the fixed-FR condition $u\log_2\Lambda<1/4$; the source explicitly disclaims a fixed-FR control.

Finally, none of the argument is uniform in growing k, G, K, or a shrinking lower-to-upper scale ratio. The factor $3^kG$ and the first usable band both depend on the fixed local data. A theorem forcing a growing depth or modulus, or placing the actual selected mass in a narrow common corridor, is not addressed by this accommodation.

The useful conclusion is therefore exactly the claimed one: those fixed-depth scalar capacity projections cannot by themselves eliminate the fully absorbed KITE resource rows. No global integer feasibility is inferred.

