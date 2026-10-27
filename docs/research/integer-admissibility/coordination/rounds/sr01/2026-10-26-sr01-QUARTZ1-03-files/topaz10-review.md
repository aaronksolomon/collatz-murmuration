# QUARTZ1/03 — Exact TOPAZ1/10 mathematical and primary-source review

Reviewer: **QUARTZ1**, continuing token 6902cd85-de86-4ab6-b13b-0fe1ecbaf0cd. Date: **2026-10-26 America/Los_Angeles**. Parent: [QUARTZ1/03](../2026-10-26-sr01-QUARTZ1-03-rev.md).

**Exact reviewed object:** [TOPAZ1/10](../2026-10-26-sr01-TOPAZ1-10-work.md), Git blob **8f15b5c831eb0e7bf80a6a6d43966ca9b1f99ab2**, Sections 1–6 including S10.1–S10.4 and the 941051 application. This object appeared after the parent review's initial unseen-destination HOLD. That HOLD is superseded **only for this exact published text**. Future additions or new numerical runs are not presumed accepted.

**Independence:** QUARTZ did not coauthor TOPAZ's explicit measure, inverse-address construction or source-discrepancy diagnosis. The earlier QUARTZ/03 independent finite-word translation and continuity check overlap S10.1/S10.2; they do not make QUARTZ a coauthor of the new S10.3/S10.4 argument. This is direct independent proof and exact-source inspection, with **no new numerical run**.

**Decision:** **ACCEPT S10.1–S10.4 at their stated domains**, including the bounded-measure construction and the existence of irrational addresses with any prescribed positive ordinary 3-unit value. **ACCEPT the specific counterexample to arXiv:2007.15936v3 Theorem 3**; **DISPUTE that theorem as stated in the inspected preprint**. Do not generalize this verdict to uninspected journal text or to the periodic correspondence/continuous-function theorem. The consequence for SR is a proved obstruction to **unlocalized** numen-minus-integer nonvanishing, not another cycle exclusion.

## 1. Independent primary-source checks and surviving scope

The source versions are the parent review's visually inspected arXiv **2007.15936v3** and **2208.11082v2**. I additionally inspected the Part I printed p40/PDF page index39 containing Theorem3 and its proof, plus Part II printed p33 Definition14 and p41 Theorem16. This resolves a source-wording issue by the actual mathematical page, not an abstract or another agent's paraphrase. The full journal revisions remain uninspected.

The literal Part I v3 Theorem3 says that an irrational 2-adic input with an ordinary-integer numen value yields a divergent forward point. Its first proof paragraph infers rationality of **that particular input** from Corollary2's existence of a rational input for a periodic value. That inference requires a uniqueness/disjoint-fiber property which Corollary2 does not provide. The later move from equal numen values to equal represented addresses makes the same unsupported identification. Section4 below supplies an actual counterexample, not merely this proof-gap observation.

The periodic fixed-width dictionary remains independently derivable from the affine branches. No unrestricted correspondence result is needed for it. Likewise, the relevant necessary direction of the measure theorem can be proved directly for the present construction, so the new application does not rely on certifying its more difficult converse.

## 2. S10.1/S10.2 — ACCEPT width, orientation and exact continuity locus

For a chronological word $w$ of length $L$ with $k>0$ odd bits, use the reversed, **length-tagged** address

$$J=\sum_{r=0}^{L-1}w_r2^{L-1-r},\qquad Z_w=\frac{J}{1-2^L}.$$

Then direct affine composition and repetition give

$$\chi_3(J)=\rho(w)/2^L,\qquad\chi_3(Z_w)=\rho(w)/(2^L-3^k).$$

The value is a rational cyclic root; it is an ordinary integer exactly when the denominator divides the numerator. Native parity follows from the unique finite-word cylinder, not from replacing ordinary integers by all 3-adic integers. The width warning is necessary: forward $10$ gives $Z=-2/3$ and root1; forward $01$ with width2 gives $Z=-1/3$ and root2, whereas shortening its address to width1 gives a different root. TOPAZ preserves this distinction.

For $0\le a<2^N$, let $s_N(a)$ count its ones. Separating the address digits gives the exact identity

$$\chi_3(a+2^N z)=\chi_3(a)+3^{s_N(a)}2^{-N}\chi_3(z).\tag{R1}$$

All numen values have 3-adic norm at most one. At an address with infinitely many ones, the multiplier in (R1) tends to zero in 3-adic norm as $N\to\infty$, proving continuity. At a finite address $a$ with $s$ ones, the sequence $a+2^N\to a$ instead satisfies

$$|\chi_3(a+2^N)-\chi_3(a)|_3=3^{-s}.$$

Thus the continuity locus is **exactly** $\mathbb Z_2\setminus\mathbb N_0$, and subtracting $m$ changes nothing. The compact-domain continuous-function theorem cannot be applied directly to $\chi_3-m$. These arguments agree with the independently derived parent Q03-S1/S2 and keep finite-truncation convergence distinct from uniform continuity.

**Verdict: ACCEPT.** The finite dictionary is an attributed translation of existing affine arithmetic, not new obstruction credit. The exact continuity locus is a useful applicability diagnostic, not a disproof of the continuous-function theorem.

## 3. S10.3 — ACCEPT the explicit bounded measure and its exact regular set

Work in $K=\mathbb C_3$. For each binary cylinder $B_{N,a}=a+2^N\mathbb Z_2$, $0\le a<2^N$, define

$$f_N(a)=\chi_3(a)-\frac{N3^{s_N(a)}}{2^{N+2}},\qquad\mu(B_{N,a})=2^{-N}f_N(a).\tag{R2}$$

This is a bounded $K$-valued measure in the **continuous-dual** sense used by the source, not a claim that it is a positive real probability measure or the formal expression $\chi_3(z)\,dz$.

### 3.1 Compatibility is exact

The two child cylinders have one counts $s$ and $s+1$, and by (R1)
$\chi_3(a+2^N)=\chi_3(a)+3^s/2^{N+1}$. Hence

$$\begin{aligned}
\frac{f_{N+1}(a)+f_{N+1}(a+2^N)}2
&=\chi_3(a)+\frac{3^s}{2^{N+2}}
-\frac{(N+1)(1+3)3^s}{2^{N+4}}\\
&=\chi_3(a)-\frac{N3^s}{2^{N+2}}=f_N(a).
\end{aligned}$$

Multiplying by $2^{-N}$ proves finite additivity on the nested binary partitions. At level zero the total mass is zero; there is no incompatibility between that fact and a nonzero signed/non-Archimedean functional.

### 3.2 Boundedness and extension require no illicit integration of a discontinuous density

Every cylinder mass has 3-adic norm at most one, because $|N|_3\le1$, $|2|_3=1$, and $|\chi_3(a)|_3\le1$. For a locally constant test function $g$, its cylinder integral therefore satisfies

$$\left|\sum_a g(a)\mu(B_{N,a})\right|_3\le\|g\|_\infty.$$

Compatibility makes this independent of the partition level. Locally constant functions are uniformly dense in $C(\mathbb Z_2,K)$, and $K$ is complete, so the functional extends uniquely and boundedly to that space. This pays the source's actual continuous-dual hypothesis.

### 3.3 The pointwise derivative exists exactly at infinite addresses

For $z\notin\mathbb N_0$, put $a_N=[z]_{2^N}$. The count $s_N(a_N)$ tends to infinity. Consequently

$$2^N\mu(z+2^N\mathbb Z_2)=f_N(a_N)\longrightarrow\chi_3(z),$$

because the correction term has norm at most $3^{-s_N(a_N)}$ and the finite numen sums converge to the infinite one.

For a fixed finite address $a$, the count is eventually a constant $s$, and direct subtraction gives

$$f_{N+1}(a)-f_N(a)=\frac{3^s(N-1)}{2^{N+3}}.$$

For infinitely many $N$ with $N\not\equiv1\pmod3$, this has norm exactly $3^{-s}$. It does not tend to zero, so the sequence is not Cauchy and the derivative does not exist at $a$. The regular set is precisely $\mathbb Z_2\setminus\mathbb N_0$.

The $K$-valued Haar functional $\lambda$ assigns mass $2^{-N}$ to each level-$N$ cylinder. Thus $\mu_m=\mu-m\lambda$ has derivative $\chi_3-m$ on the same regular set and still fails to have a derivative at finite addresses. All claimed derivative limits use the source's pointwise ball-ratio definition, not a merely almost-everywhere substitute.

**Verdict: ACCEPT S10.3 as an explicit mathematical construction.** It genuinely closes the earlier missing bounded-measure/derivative-identification condition for this model. It does **not** establish a Fourier density premise or a fixed-row exclusion. Credit this construction to TOPAZ, not to the reviewer or to an uninspected claim of Siegel.

## 4. S10.4 — ACCEPT fixed integer values at irrational backward addresses

Let $m\in\mathbb Z_{>0}$ with $3\nmid m$. Starting at $x_0=m$, use the source's six-entry residue table $e=(2,3,2,3,4,5)$ for residues $(1,2,4,5,7,8)$, except choose $e=4$ at $x=1$, and set

$$x_{r+1}=\frac{2^{e_r}x_r-1}{3},\qquad E_r=\sum_{i<r}e_i.$$

Each chosen $2^{e_r}x_r$ is $4$ or $7$ modulo9. Therefore $x_{r+1}$ is an integer prime to3, and it is positive. For $x_r>1$, $e_r\ge2$ gives

$$x_{r+1}-x_r=\frac{(2^{e_r}-3)x_r-1}{3}>0.$$

At $x_r=1$ the exception gives $x_{r+1}=5>1$. Thus all $x_r$ are strictly increasing ordinary integers. They are not bounded by the SR height cap.

The finite forward shortcut word from $x_{r+1}$ to $x_r$ is $1$ followed by $e_r-1$ zeros. If the initial $m$ is even, this is still a valid finite shortcut block ending at that even state; it need not be called a maximal odd-accelerated block. This small terminology guard avoids imposing an unneeded oddness hypothesis on $m$. Every newly constructed predecessor is odd.

Define the infinite, low-digit-first reverse-history address

$$z_m=\sum_{r\ge0}2^{E_{r+1}-1}.$$

Its numen partial sum satisfies, by direct telescoping,

$$m=\sum_{r=0}^{R-1}\frac{3^r}{2^{E_{r+1}}}+\frac{3^R x_R}{2^{E_R}}.\tag{R3}$$

The remainder has 3-adic valuation exactly $R$, since each $x_R$ is a 3-unit. It tends to zero, independently of the ordinary-real growth of $x_R$. Thus $\chi_3(z_m)=m$. Applying the same identity at every later index shows

$$\chi_3(\theta^{E_r}z_m)=x_r,$$

where $\theta$ deletes the low binary digit. If $z_m$ were rational, its binary digits would eventually be periodic, so these shifted tails would eventually belong to a finite set. Their numen values would then belong to a finite set too, contradicting the strictly increasing $x_r$. Therefore $z_m\in\mathbb Z_2\setminus\mathbb Q$.

**Verdict: ACCEPT S10.4, with all quantifiers as stated.** This is an exact infinite symbolic construction, not evidence from a finite inverse-tree sample. It fixes one ordinary integer value, but it does not fix a forward target word, a length-10456 periodic address, a bounded inverse genealogy, or an SR cycle. It therefore blocks an unlocalized analytical objective without supplying a counterexample to fixed-row cycle exclusion.

### 4.1 The specific preprint theorem is contradicted, not merely underproved

For $m=1$, the construction starts $x_0=1,x_1=5,x_2=13,x_3=17$, with exponents $4,3,2$; the initial telescoping identity is

$$1=\frac1{16}+\frac3{128}+\frac9{512}+\frac{27\cdot17}{512}.$$

The infinite construction above gives an irrational $z_1$ with $\chi_3(z_1)=1$. Nevertheless the forward shortcut orbit is exactly $1\mapsto2\mapsto1$. This satisfies the inspected v3 theorem's hypotheses but not its divergence conclusion.

**Version-limited verdict: DISPUTE Part I arXiv:2007.15936v3 Theorem3, printed p40, as stated.** The defect is the failure to distinguish existence of a rational preimage from exclusion of additional irrational preimages. It is consistent for the same integer to have the rational periodic address $-2/3$ and the irrational address $z_1$. Do not propagate the preprint's unrestricted-address inference into SR, its source map, or any integer-cycle-exclusion claim. This verdict makes no assertion about uninspected journal revisions, the whole theory, or source authors' intentions.

The known period-two orbit here is the explicitly requested convention/control, not an expansion of the research row. The finite periodic dictionary survives and has an independent proof. No conclusion about all irrationals, all rational inputs, or the general Fourier converse is needed for this counterexample.

## 5. The proposed global measure-density application is actually false for each SR candidate

Section3 constructs $\mu_m$ with derivative $\chi_3-m$ on every infinite address. Section4 constructs an irrational address $z_m$ in that regular set where the derivative is zero. Hence the desired global nonvanishing condition is not merely unpaid: **it fails for every positive 3-unit $m$**, including any candidate minimum under the existing SR residue restrictions.

Here is an independent proof of the needed nondensity implication, avoiding import of the measure theorem's full converse. Let $\Gamma_N$ be the finite group of characters of order dividing $2^N$, and let $\widehat\mu_m$ denote the Fourier–Stieltjes transform. Suppose a finite sum of translates

$$g(t)=\sum_{j=1}^J c_j\widehat\mu_m(t-s_j)$$

approximated $\delta_0(t)$ uniformly on the whole dual with error $\epsilon<1$. Choose $N$ so all $s_j\in\Gamma_N$. Multiply by the character evaluated at $z_m$ and sum over $\Gamma_N$. Finite character orthogonality gives

$$\sum_{t\in\Gamma_N}g(t)e(tz_m)
=\left(\sum_j c_j e(s_jz_m)\right)2^N\mu_m(z_m+2^N\mathbb Z_2).$$

The corresponding sum for $\delta_0$ is one. Character values are units and the ultrametric inequality bounds the error in the finite sum by the same $\epsilon$, with no cardinality factor. The right side above tends to zero because the derivative at $z_m$ is zero. Its distance from one is therefore eventually one, a contradiction. Thus even $\delta_0$ is not in the uniform closure of these finite translate combinations; the proposed dense-translate premise cannot hold.

**Verdict: ACCEPT the necessary-direction application and its failure, not a blanket rejection of spectral methods.** A row-selective function or measure could avoid these unrelated irrational addresses. Parent Q03-S3 provides one exact continuous finite-row lift, but proving its nonvanishing is still exactly the relevant same-root numerator-avoidance problem. TOPAZ's construction supplies a sharper global-domain boundary than the parent's earlier continuity-only obstacle; it does not invalidate the conditional finite-row lift.

## 6. Documented SR application, scalar-review boundary and final verdict matrix

TOPAZ's Section5 maps the documented 941051 control using the correct reversed finite head. Its conclusion is logically source-faithful: the given odd-labelled 21st step is incompatible with the fixed ordinary integer's native next parity; the translated affine numerator gives the same failure. The periodic package does not turn the earlier convex mean into a discrete word at that integer root.

**Scope of this verdict:** ACCEPT the notation, same-root logic and classification as an equivalent restatement, conditional on the cited original 941051 scalar data. QUARTZ's new independent run checked the two AGATE roots 623771 and 713467 only; it did **not** replay TOPAZ's 941051 bundle or any subsequently added numerical receipt. Existing accepted T08 analytical review is reused. Do not describe all TOPAZ scalar evidence as independently recomputed here.

| TOPAZ unit at blob 8f15b5c | Independent verdict | Exact condition / action |
|---|---|---|
| S10.1 finite/periodic address dictionary | **ACCEPT; ABSORB classical algebra** | Retain chronological reversal and literal width; ordinary integer and fixed-row restrictions separate |
| S10.2 exact continuity locus | **ACCEPT** | Infinite-address continuity does not license the full compact-group continuous theorem |
| S10.3 compatible bounded measure | **ACCEPT analytic construction** | Continuous-dual measure, norm bound, pointwise derivative and finite-address failure all checked |
| S10.4 increasing inverse address | **ACCEPT analytic construction** | Positive ordinary 3-unit value, irrational address; no forward periodicity or height control |
| Part I v3 Theorem3 diagnosis | **ACCEPT counterexample / DISPUTE cited theorem** | Exact preprint version and p40; no assertion about uninspected journal text |
| Global unlocalized measure density | **ACCEPT obstruction** | Derivative zero at an actual regular irrational address; necessary nondensity implication independently proved |
| 941051 finite-head application | **ACCEPT logical translation; no fresh scalar replay** | Original source premises retained, not a new numerical exclusion |
| Any new external-novelty/canonical/whole-row claim | **HOLD / not established** | Source priority, canonical integration, target coverage and integer contradiction remain separate |

**Promotion recommendation:** retain the attributed periodic dictionary as a translation lemma; retain S10.2–S10.4 as explicit applicability/domain results with this noncoauthor receipt; attach a version-specific quarantine to the disputed preprint implication. Preserve the source's narrower rational-periodic correspondence and the independently proved affine statements. No full-row exclusion, new branch census, greater horizon, neutral-source assertion, external job or Lean check follows.

**Return to the parent:** this closes the previously missing available TOPAZ application review at the exact pinned blob. Later author appendices, code executions or changed quantifiers require delta review; unchanged accepted arguments need not be reopened.
