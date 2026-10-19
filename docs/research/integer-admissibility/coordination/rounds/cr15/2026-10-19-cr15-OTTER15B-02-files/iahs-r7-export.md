# Proposed IAHS result: controlled actual loss and linear product-repair support

**Draft destination:** docs/research/integer-admissibility/results/IA-height-two-sparse-seam-results.md, after IAHS-R7, assigning a new ID during Codex integration. This is NOT canonical adoption.

**Source:** OTTER15B/01 §§6.1–6.6, Git blob d7e0ae38be793ef1b55f3c6096dabc7ad3d0dde6. Complete proof r7-support.txt, blob c02dea9d4b8de7d2734c012b89c7625684d51c20. Independent scoped support ACCEPT r7-review.txt, blob 56f181170fbf0a2b6dceacc77d821b18c6e3b671; assembled ACCEPT assembly-review.txt, blob 393225c02e6d0751eeca790525108be3dc421f8b. Accepted *old* proof does not replace independent review of this changed export. Dependencies: adopted IAHS-R2/R3/R7 (blob d145e31d753c730af493dec72ab7d0a69198e6a2) and AOP-R53/R55/R60 (blob 7726e50008a7e30f054a41757f4dc0953fee2a10).

## Theorem (conditional on the adopted nonempty R3/R2 word source)

Let $u$ run through the coprime R3 rows
~~~math
n=u+k,\quad \gcd(u,k)=1,\quad 4/7<k/u<3/5,\quad
1/u\le\eta=n-u\log_2 3<6/u,\quad D=2^n-3^u>0.
~~~
On each sufficiently large row fix ANY R2-good canonical height-two binary word with $e_j\in\{1,2\}$, the R2 population guards and distinct cyclic short factors; do not assume its endpoint is nonintegral. Write $q_j=\rho_j(e)/D$, $M=\rho_{\rm mech}/D$, $U_j=2^{H_j+1}M$. Imported R7/M12 bounds give
~~~math
u^2/36<M<u^2,\quad M/8\le q_j\le8M,\quad
U_j-q_j>u^2/7200,\quad M-q_0>u^2/7200. \tag{1}
~~~
For integer $\ell=\ell(u)\to\infty$, $p=p(u)\ge1$, fix $h_2=1$ and set
~~~math
B=3^p,\quad T=2B,\quad Q=T3^\ell,\quad
J=\lceil100u\ell\rceil,\qquad \ell Q\le10^{-15}u. \tag{2}
~~~
For every integer $0\le K\le\ell-3$ there is one original-indexed ordinary integer vector $x'$, with $y'_j=(3x'_j+1)/2^{e_j}$, satisfying simultaneously:

* All assigned sources and native terminals are positive odd three-units, eventually above $2^{71}$ and under their OWN original phase caps. The numerical root satisfies $x'_0<M$ and $x'_0\ne q_0$. Assigned sources are pairwise distinct; terminal or reconstructed-past global distinctness is not claimed.
* The original first moment $\sum_j(y'_j-x'_j)=0$ exactly; $b=u/\ell+O(1)$ assigned joins are false (including the FIRST join) and $u-b$ are true. Every center has its original $p$-digit ternary incoming PIN; unchanged block interiors retain depth $p+j$ at offset $j$, and every assigned center has an individually genuine capped odd three-unit chronological past of length $p-1$. Every licensed full physical PIN is avoided. These pasts are NOT identified across false joins.
* The actual deterministic odd orbit from $x'_0$ follows exponents $e_0,\ldots,e_K$, then first disagrees at zero-based phase $K+1$ with exact outgoing exponent $3-e_{K+1}$. Every actual source through the wrong-exponent source stays in its original cap and hard basin. Nothing is asserted after that wrong transition.
* For $P_+=\sum_j(x'_j-q_j)_+$ and $P_-=\sum_j(q_j-x'_j)_+$, $P_+/P_-=1+o(1)$, paying both AOP-R53 necessary compensation inequalities. Let $f(v)=\log(3+1/v)$, $w(v)=1/[v(3v+1)]$, $\mathcal L=\sum_j f(x'_j)-n\log2=\log\Pi(x')$, $\mathcal H=\sum_j w(q_j)(x'_j-q_j)$ and $V=\sum_j(x'_j-q_j)^2$. Then for absolute positive $c,C$,
~~~math
V\ge cuJ^2Q^2,\qquad |\mathcal H|\le C\ell JQ/M^2,\qquad
\mathcal L\ge cuJ^2Q^2/M^3>0. \tag{3}
~~~
The ordinary block product defect is a positive integer multiple of $T$.
* For ANY positive-real $z$ with $\Pi(z)=1$ agreeing with $x'$ off $r$ ORIGINAL coordinates and keeping this $u,n$ and word,
~~~math
r>\frac{3M}{16}\mathcal L\ge c\frac{uJ^2Q^2}{M^2}
\ge c\frac{\ell^2Q^2}{u}. \tag{4}
~~~
No cap, native, integer, moment or joining restriction on the replacements is needed; (4) remains necessary with those requirements.

For fixed $0<\epsilon\le10^{-15}$, $0<\theta<1$, choose
~~~math
\ell=\lfloor\theta\log_3u\rfloor,\quad
p=\left\lfloor\log_3(\epsilon u/(2\ell))-\ell\right\rfloor,\quad
K=\ell-3.
~~~
Eventually $p\ge1$, and $\epsilon u/(3\ell)<Q\le\epsilon u/\ell$. The first actual wrong phase is $\theta\log_3u+O(1)$, the true-join fraction is $1-O(1/\log u)$, and every positive-real exact-product repair has support at least $c_\epsilon u$, while replacing all $u$ coordinates by the capped rational reference $q$ proves $r_{\min}\le u$. Thus $r_{\min}=\Theta(u)$ for unrestricted AND strictly capped positive-real repair. This proves neither existence of an ordinary integer repair nor $r_{\min}/u\to1$. Repairs confined to original false-boundary endpoints or to radius $o(\ell)$ around those boundaries touch $o(u)$ coordinates, so none can restore exact product even over positive reals.

## Proof

For a cyclic segment of length $a\le u$, height-two and floor balance give $-3<N-a\log_2 3<4$, so $3^a/8<2^N<16\cdot3^a$ and each prefix multiplier $3^a/2^N$ is in $(1/16,8)$. Begin with a full true block at phase zero; reserve the final exponent-two singleton and a separated exponent-one singleton. For each other block choose both signed full-native starts $a_i^\pm=a_i^0\pm j_iQ_i$, where $Q_i=2^{N_i}T$, $|a_i^0-q_i|\le Q_i/2$, and $J\le j_i\le2J$. All candidate-state errors are $<257JQ$. Each collision, undesired seam closure or full-PIN equality excludes at most one value of $j_i$; fewer than $4u\ell+O(\ell^2)+2\ell+O(1)<J$ values are forbidden. Native classes and pairwise distinctness survive subsequent sign choices.

Using $a_{i,t}=3^t/2^{E_{i,t}}$, $S_i=\sum_t a_{i,t}$, $c_i=3^{b_i}/2^{N_i}$ and $W_i=\sum_ta_{i,t}w(q_{i,t})$, apply the ADOPTED R7 three-coordinate sign balancing to $j_iQ_i(c_i-1,S_i/\ell,M^2W_i/\ell)$. Its infinity norm is below $6000JQ$. Dependence elimination and rounding at most three fractional coordinates bounds the signed sum by $18000JQ$. After choosing that BALANCED sign vector, the ordinary first moment $\Delta_0\in T\mathbb Z$ has $|\Delta_0|\le18002JQ$. Moving the reserved exponent-one and exponent-two singleton sources by $2T(\max(-d,0)+s)$ and $4T(\max(d,0)+s)$ for $d=\Delta_0/T$ cancels the moment exactly. The permitted $1\le s\le4u+20$ contains a value avoiding residual collisions, seams and PINs. Corrected singleton source errors are bounded by $36005JQ$, $72010JQ$, and terminal errors by $54008JQ$. All baseline assigned errors are below $8\cdot10^6u\ell Q$.

Set $E_K^+=e_1+\cdots+e_K$ and edit only the two exponent-one starts by $\delta=4B2^{E_K^+}t$: $x'_0=x_0+\delta$ and $x'_r=x_r-\delta$. Because $\delta$ is a multiple of four and $T$, both native exponents and $T$ residues persist, and the first-moment changes $\pm\delta/2$ cancel. The first assigned join becomes false. The actual perturbed root differs from the old true root block by binary valuation $E_K^++2$, so the native-cylinder calculation gives exactly $K+1$ matching exponents. At the next actual source the difference from the old receiver is $2\cdot3^{K+1}Bt$. If $e_{K+1}=2$ the exponent becomes one; if $e_{K+1}=1$, select the unique odd $t$-class modulo four that makes the exponent exactly two. The condition $K\le\ell-3$ keeps this source within the old true receiver block. In $1\le t\le16u+100$ the chosen residue class has at least $4u+24$ values, against at most $2u-3$ moving-state collisions, three old seam closures, two full-PIN equalities and one reference-root equality. No product-root exclusion is necessary because the curvature estimate below is uniformly positive.

The native multiplier bound yields $2^{E_K^+}<24\cdot3^K$ and $|\delta|<6000uQ$; terminal and actual-matching-prefix shifts are respectively $<9000uQ$ and $<48000uQ$. All final errors are $<10^7u\ell Q$, and separately reversed past errors are $<16\cdot10^7u\ell Q$. By (2), the latter is $\le1.6\cdot10^{-7}u^2<u^2/7200$ and $<M/16$ by (1). Thus the original root, all phase caps, odd/native states, hard basin and common Taylor collar $[M/16,9M]$ are paid on the SAME vector. Reverse histories are ordinary odd integers since the incoming residue pays each division by three; taking length $p-1$ retains one final ternary unit digit.

Full blocks cover $u-O(\ell)$ coordinates, so the leading unsigned mass $A=\sum_i j_iQ_iS_i$ is at least $cJuQ$. Signed error $O(\ell JQ)$, centers $O(uQ)$ and both singleton/root corrections $O(JQ+uQ)$ are $o(A)$; hence each displacement sign has $(1/2+o(1))A$ mass. At least a linear number of untouched full-block coordinates have $|x'_j-q_j|\ge cJQ$, giving $V\ge cuJ^2Q^2$. The third signed coordinate gives $|\mathcal H|\le C\ell JQ/M^2$; the two-source surgery changes it exactly by $[w(q_0)-w(q_r)]\delta$, within the same allowance.

On the paid collar, adopted AOP-R55.1–2 yields $\mathcal L=-\mathcal H+\mathcal C$ and $\mathcal C\ge V/(3888M^3)$. The quadratic-to-linear ratio is at least $c\,uJQ/(\ell M)\ge c'Q\to\infty$, since the R7 domain provides **$M<u^2$**. This proves (3) and a strictly positive ORDINARY phase-product defect. All native residues agree modulo $T$; canceling positive true interior factors, which are units modulo $T$, gives a positive block defect in $T\mathbb Z$. For any positive-real repair changing $r$ old coordinates, $f(z_j)>\log3$ and $x'_j\ge M/16$ imply $0=\mathcal L(z)>\mathcal L(x')-16r/(3M)$, proving (4). The saturated floor bounds yield $r>c_\epsilon u$. The capped positive-real reference $q$ gives the upper bound. Original seam neighborhoods touch $o(u)$ coordinates, completing the stated nonrepair consequence. QED.

**Scope restriction:** The starting assignment is deliberately nonclosing, with a false first join and strictly positive product defect. A genuine cycle must have all joins true and its own integer reference root. It need not occupy this selected curvature class. The theorem is a strong attained local-repair limitation, NOT positive-cycle exclusion or a universal proof-method complexity lower bound. The R7 detuning and its $M<u^2$ bound must never be transferred to the disjoint R6 upper-convergent sector. The change fixes dyadic precision $h_2=1$, unlike the older R7 construction with diverging binary precision.