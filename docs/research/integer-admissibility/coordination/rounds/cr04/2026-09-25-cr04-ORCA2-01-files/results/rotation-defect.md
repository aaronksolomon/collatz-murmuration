# ORCA2/01 — cyclic disagreement and repeated-block admission

Created: 2026-09-25 07:42 -07:00 (America/Los_Angeles).  
Owner: ORCA2; parent [ORCA2/01](../../2026-09-25-cr04-ORCA2-01-work.md).  
Status: analytic author proofs; independent mathematical review pending. Bounded author checks are separately recorded in [run.md](../run.md). No canonical result numbers or model revision are allocated.

## Delta and scope

The mechanical branch was already excluded; see CRF-F7.1 and the prior comparison below. The useful extension is a same-word rotation test which removes a long repeated background before testing divisibility. For $W_k=A^kB$, every integer realization forces its full row denominator to divide one integer $C(A,B)$ independent of $k$. Under a specified coprimality condition this is an exact cofactor identity, not merely a necessary congruence. It yields all-root exclusion of explicit growing-length word families and a quantitative restriction on the length of any localized disagreement between rotations.

These are deterministic-word statements. They do **not** assert that the unchanged CR03-R1 convex-source admission operator rejects every distribution supported on such words. A mixture of nonintegral deterministic profiles may have integer anchored means. The zero-facing transfer uses R1-C6's point mass only; no support gate is silently added.

## Sources and claim-to-prior comparison

Repository paths below are relative to this results directory.

- [IA-R1.0 / IA-R1.7](../../../../../results/ia-canonical-results.md), blob `1cbb64e3ca5d722dd928e020cdb8662942b6c101`: affine concatenation, cyclic transfer, numerator and integer-cycle criterion.
- [EIS-R1 / EIS-R12b–c](../../../../../certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md), blob `e1a5c59574be58ec8a1d261ba1de956274583805`: exact rotation multiplier, gcd invariance, primitive signed-mass factorization and capacity.
- [CRF-F2 / CRF-F7.1](../../../../../direct-exclusion/constrained-rho-families/results/constrained-rho-families-results.md), blob `a8370aa361380557c3aa66ec1e34658171b4946f`: integer parity realization and all-row mechanical exclusion.
- [DX-C.2 / DX-R1–R3](../../../../../direct-exclusion/preimage-cover/results/DX-factor-results.md), blob `0b6655c828c743d249e37d68ea21bd07f81dd68f`: factor-collision exclusion with state/height bounds.
- [R1 receipt](../../../cr03/2026-09-24-cr03-RABT1-03-work.md#entry-1--exact-shared-revision-cr03-r1), blob `414c4dbf738dc0a59852ddca13b0f50b03c6eaaf`: unchanged support-conditioned comparator and zero soundness.

| Local claim | Strongest prior | Relationship and actual delta |
|---|---|---|
| OR0 numerator injectivity / concatenation / rotation | IA-R1.0/1.7; EIS-R1; parity-cylinder dictionary | Imported algebra with explicit proof; not a new obstruction. |
| OR1 localized rotation defect | EIS-R1 and EIS-R12b–c; DX-R3 | Corollary/application of divisibility and primitive-mass capacity to one word versus its own rotation. The explicit disagreement-window criterion and sharp same-grade range are the deliverable, not the generic nonzero-multiple argument. |
| OR2 exact cut cofactor and determinant-one cut coverage | EIS-R1 multiplier and elementary Bezout arithmetic | Arithmetic corollary; exact reduction and universal existence of the declared cut. A universal re-encoding alone does not exclude a zero. |
| OR3 repeated-block exact cofactor | IA cyclic transfer; OR1–OR2 | Family specialization with $k$-independent commutator, exact gcd condition and effective finite residual. This changes the deterministic admission decision on the stated family. Broader repository overlap beyond the targeted comparison remains review debt. |
| OR4 growing-row disagreement floor | EIS-R12c capacity; OR1 exact window range | Geometric corollary on cyclic disagreement span, independent of bridge height. The row-scale conclusion retains its determinant-growth premise. |
| Mechanical R1 singleton | CRF-F7.1; RR foundations importing SDP-R18j | Existing exclusion, immediate model corollary; no new theorem credit. |
| Full R1 emptiness / universal all-cycle cover | R1-C6 | Not established. General words, fractional sources, and the stated residual strata remain. |

Targeted comparison read the authoritative sources above and searched the theory index for commutator, primitive mass and rotation. The indexed GitHub search returned no results even for `mechanical`; it is not evidence of absence. No external historical novelty claim is made.

## OR0 — notation and elementary identities

Let $W$ be a binary word of length $n\ge2$ and weight $0<u<n$, with

```math
D=2^n-3^u>0,\qquad
\rho(W)=\sum_{j=0}^{n-1}W_j2^j3^{\sum_{i>j}W_i}.
```

The cyclic left rotation by $s$ is $\sigma^sW$. Positive integer realization is equivalent to $D\mid\rho(W)$, and $\gcd(D,6)=1$. For a word $V$ write $|V|_1$ for its weight; the empty word has numerator zero.

For arbitrary words $U,V$,

```math
\rho(UV)=3^{|V|_1}\rho(U)+2^{|U|}\rho(V).
\tag{OR0.1}
```

This is the inherited concatenation law. If $U$ is a prefix of $W$ of length $s$ and weight $a$, it gives the exact identity

```math
2^s\rho(\sigma^sW)=3^a\rho(W)+D\rho(U).
\tag{OR0.2}
```

Consequently rotation preserves $\gcd(D,\rho)$, as already proved in EIS-R1.

**Same-grade injectivity.** Distinct words of the same length $\ell$ and weight $v$ have distinct numerators even modulo $2^\ell$. Indeed $\rho(V)\bmod2$ determines the first bit $b$. The recursion

```math
\rho(V)=b3^{v-b}+2\rho(V_1\cdots V_{\ell-1})
```

then determines the suffix numerator modulo $2^{\ell-1}$ and its weight. Induction reconstructs the entire word. Thus an exact equality of same-grade numerators cannot hide a nontrivial word difference.

For any length-$\ell$, weight-$v$ word,

```math
3^v-2^v\ \le\ \rho(V)\ \le\ 2^{\ell-v}(3^v-2^v).
\tag{OR0.3}
```

An adjacent replacement $10\to01$ increases the numerator by a positive monomial $2^j3^b$, where $j$ is its physical location and $b$ counts later one-bits. Moving all ones left or right gives the two extremizers, proving (OR0.3).

For a nonzero integer $c$ define its $6$-free part by

```math
\operatorname{core}_6(c)=\frac{|c|}{2^{\nu_2(|c|)}3^{\nu_3(|c|)}}.
```

This is not defined at zero. Since $D$ is coprime to six, $D\mid c$ iff $D\mid\operatorname{core}_6(c)$. Removing powers of two and three is the same elementary primitive-mass mechanism as EIS-R12, not an independent arithmetic law.

## OR1 — localized cyclic disagreement rejects a whole necklace

**Claim; proved below.** Suppose some nonidentity rotation admits factorizations

```math
W=PVS,\qquad \sigma^sW=PV'S,\qquad V\ne V'.
```

Then $V,V'$ have the same length $\ell$ and weight $v$. Put $\Delta=\rho(V)-\rho(V')$. It is nonzero, and

```math
\rho(W)-\rho(\sigma^sW)
=2^{|P|}3^{|S|_1}\Delta.
\tag{OR1.1}
```

Every integer realization of this necklace therefore requires

```math
D\mid\operatorname{core}_6(\Delta),\qquad
D\le\operatorname{core}_6(\Delta)
\le|\Delta|
\le (2^{\ell-v}-1)(3^v-2^v).
\tag{OR1.2}
```

In particular either failure of the exact divisibility test, or the strict inequality

```math
(2^{\ell-v}-1)(3^v-2^v)<D,
\tag{OR1.3}
```

excludes the entire necklace at every root. No bound on the bridge height, mechanical root, rise count or individual orbit states is used.

**Proof.** Equal outside words and equal total weight give the same grade for $V,V'$. Twice apply (OR0.1); all outside contributions cancel, giving (OR1.1). Same-grade injectivity gives $\Delta\ne0$. Both full-word numerators are divisible by $D$ under integer realization, and their prefactor is a unit modulo $D$, so $D\mid\Delta$. The primitive-part step and (OR0.3) give (OR1.2). $\square$

**Coverage.** A disagreement may straddle the displayed origin. Simultaneously reroot both words before choosing $P,V,S$; rotation invariance preserves the conclusion. Thus the criterion applies to any cyclic interval containing all positions where a word differs from a selected nonidentity shift. Identity rotations are excluded from this claim; in the coprime core they cannot occur for $1\le s<n$.

**Scope distinction.** This compares full equal-grade words whose differences are localized. DX-R3 instead compares equal local factors and uses a ceiling on two integer starting states. Neither assumption is silently inferred from the other, and no strictness claim against the full DX system is supplied.

## OR2 — exact cofactor at a unit cut; a cut exists in every coprime word

For a prefix $U$ of length $s$ and weight $a$ set

```math
d_U=2^s-3^a.
```

**Claim.** If $\gcd(D,d_U)=1$, then for the factorization of OR1,

```math
\gcd(D,\rho(W))=\gcd(D,\Delta)
=\gcd(D,\operatorname{core}_6(\Delta)).
\tag{OR2.1}
```

Thus the localized divisor test is necessary **and sufficient** for deterministic integer realization at that cut. The rational-cycle denominator is exactly $D/\gcd(D,\Delta)$.

**Proof.** Rearranging (OR0.2) gives

```math
d_U\rho(W)=2^s\bigl(\rho(W)-\rho(\sigma^sW)\bigr)+D\rho(U).
```

Use (OR1.1) and the assumed unit coefficient modulo $D$. Every discarded factor is coprime to $D$. $\square$

**Determinant-one sufficient condition.** If

```math
|na-us|=1,
\tag{OR2.2}
```

then $\gcd(D,d_U)=1$. For any common divisor $q$, two and three are units modulo $q$, with $2^n=3^u$ and $2^s=3^a$. Raising to $a$ and $u$ and dividing gives $2^{na-us}=1\pmod q$. An exponent $\pm1$ forces $q=1$.

**Universal cut coverage; not an exclusion.** For any coprime $n,u$ and any binary cyclic word with that grade, some rotation has a prefix satisfying (OR2.2). Choose $1\le s<n$ with $us\equiv1\pmod n$, and put $a=(us-1)/n$. The average weight of the cyclic length-$s$ windows is $us/n=a+1/n$. Some window has weight at most $a$ and another has weight at least $a+1$. Consecutive window weights differ by at most one, so some window has weight exactly $a$. Root there. Its complementary block makes $|s(u-a)-a(n-s)|=1$.

This proves coverage of an exact cofactor representation, **not** coverage by a small-disagreement certificate. On a general word the remaining disagreement may occupy essentially the whole period and (OR1.3) need not hold. Uniform solvability of this re-encoded condition is not asserted.

## OR3 — a repeated background leaves a fixed commutator

Let $A,B$ be nonempty binary words. Put

```math
p=|A|,\quad a=|A|_1,\quad r=|B|,\quad v=|B|_1,
\qquad d_A=2^p-3^a,\quad d_B=2^r-3^v,
```

```math
C(A,B)=d_A\rho(B)-d_B\rho(A)=\rho(AB)-\rho(BA),
```

and, for $k\ge1$,

```math
W_k=A^kB,\qquad n_k=kp+r,\quad u_k=ka+v,\qquad
D_k=2^{kp+r}-3^{ka+v}>0.
```

Assume $0<u_k<n_k$. No condition on internal word order, canonical root, legal height, or an independently chosen source is imposed.

**Fixed-commutator identity.** For every $k$,

```math
\boxed{d_A\rho(W_k)=\rho(A)D_k+2^{kp}C(A,B).}
\tag{OR3.1}
```

**Necessary admission test.** An integer realization implies

```math
\boxed{D_k\mid C(A,B).}
\tag{OR3.2}
```

If $C\ne0$, it follows that $D_k\le\operatorname{core}_6(C)$.

**Exact cofactor.** If $\gcd(d_A,D_k)=1$, then

```math
\boxed{\gcd(D_k,\rho(W_k))=\gcd(D_k,C(A,B)),}
\tag{OR3.3}
```

and therefore integer realization is equivalent to $D_k\mid C(A,B)$.

For $a,v>0$ the gcd condition is independent of $k$:

```math
\gcd(d_A,D_k)=\gcd(d_A,d_B).
\tag{OR3.4}
```

In particular, when $|pv-ar|=1$ it is one, and every $(n_k,u_k)$ is coprime. These words need not be mechanically ordered.

**Proof.** Concatenation gives

```math
\rho(A^k)=\rho(A)\sum_{j=0}^{k-1}2^{jp}3^{(k-1-j)a},
\qquad d_A\rho(A^k)=\rho(A)(2^{kp}-3^{ka}).
```

Substitute into $\rho(A^kB)=3^v\rho(A^k)+2^{kp}\rho(B)$ to obtain (OR3.1). Reduction modulo $D_k$ proves (OR3.2), since $2^{kp}$ is a unit. Under the additional gcd condition it gives (OR3.3).

For (OR3.4), reduce $D_k$ modulo $d_A$: it is $3^{ka}d_B$. When $a>0$, $d_A$ is prime to three, so this factor is a unit. The determinant-one conclusion follows as in OR2: common divisibility of $d_A,d_B$ forces $2^{pv-ar}=1$. Any divisor of $n_k,u_k$ divides $n_ka-u_kp=ra-vp=\pm1$.

There is also a direct rotation proof of the necessary test:

```math
W_k=A^{k-1}(AB),\qquad \sigma^pW_k=A^{k-1}(BA),
\qquad \rho(W_k)-\rho(\sigma^pW_k)=2^{(k-1)p}C(A,B).
```

The long repeated prefix cancels before applying OR1. $\square$

**Zero-commutator boundary.** $C=0$ iff $AB=BA$, by same-grade injectivity. This branch cannot be rejected by dividing by a nonzero primitive defect. In particular repetitions of the trivial positive cycle must not be discarded. No $\operatorname{core}_6(0)$ is used.

### Effective finite residual for fixed noncommuting blocks

Fix $A,B$ with $C\ne0$ and let $M=\operatorname{core}_6(C)$, $\alpha=2^p$, $\beta=3^a$, $\gamma=2^r$, $\delta=3^v$. Every positive integer realization lies in the finite set

```math
\{k\ge1:0<\gamma\alpha^k-\delta\beta^k\le M\}.
\tag{OR3.5}
```

This finiteness requires no unproved asymptotic assertion. If $\alpha>\beta$, choose an integer $K$ large enough that

```math
2\delta\beta^K\le\gamma\alpha^K,
\qquad \gamma\alpha^K>2M.
```

Both inequalities persist for $k\ge K$, and then $D_k\ge\gamma\alpha^k/2>M$. If $\alpha<\beta$, positivity requires $(\beta/\alpha)^k<\gamma/\delta$, which holds for only finitely many $k$. Equality $\alpha=\beta$ is impossible for nonempty $A$.

This is a finite residual characterization, not a claim that every residual $k$ passes the exact divisor test. With (OR3.3), test $D_k\mid C$ for the exact answer. Without its gcd premise, divisibility of $C$ remains necessary only.

## OR4 — macroscopic cyclic-disagreement requirement

In the OR1 setting a zero requires

```math
D\le(2^{\ell-v}-1)(3^v-2^v)<3^\ell.
\tag{OR4.1}
```

Thus every nonidentity shift of a core zero has disagreement span

```math
\ell>\log_3D,
\tag{OR4.2}
```

where span means the length of **any** cyclic interval containing all mismatches after simultaneous rerooting. The sharper grade-dependent bound (OR1.2) should be used when $v$ is known.

Along any explicitly supplied row family with $D=2^{n-o(n)}$, this implies

```math
\ell\ge(\log_3 2)n-o(n).
\tag{OR4.3}
```

More quantitatively, a proved lower bound $D\ge2^n/P(n,u)$ yields $\ell>(n-\log_2P(n,u))/\log_2 3$. No determinant lower bound beyond the stated premise is newly imported here.

For a word $A^kB$ with $AB\ne BA$, the shift by $|A|$ differs only inside a window of length $|A|+|B|$. Hence (OR4.2) gives a simple uniform family rejection whenever $3^{|A|+|B|}\le D_k$, while the exact commutator is usually sharper. This concerns growing blocks and repetitions as well as fixed blocks; no fixed-height or fixed-rise assumption occurs.

## Transfer and remaining obligations

For a canonical legal profile $L$ in the core, any cyclic presentation of $w(L)$ meeting OR1 or OR3's rejection condition proves $L\notin\mathcal Z_{u,z}$. This is root-independent. It rejects a whole selected record only after showing **every possible genuine profile** selecting that record meets the condition; rejecting one face or one supporting word is insufficient.

On unchanged R1, the proved statement is that no *genuine point-mass zero* in that word class supplies admission. Neither every R1 support profile's individual integrality nor its individual root is part of R1. A profile-level filter using this theorem would be a declared strengthening with the original same-tuple soundness inclusion; no such revision is frozen in this contribution.

Remaining strata: words without a certified short disagreement/repeated background; nonzero commutators with the finite residual divisor range; the commuting branch; fractional common-source admissions; and, for any full-cycle theorem, all missing noncoprime/coverage transfers. The universal unit-cut observation does not remove these obligations.

**Independent review request:** check OR1's grade-preserving cancellation, OR2's direction of the gcd implication, OR3's fixed-gcd hypotheses and zero-commutator exception, and the distinction between deterministic admission and unchanged R1 admission. No claim above is independently accepted merely by publication or an exact finite audit.
