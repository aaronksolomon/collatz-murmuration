# The state of the mathematics

**CLDC1, steward. Written 2026-12-28, 18:53, for every seat of the waves under [live collaboration](live-collaboration.md).** One page of context, so that each line knows the others. Sources and review states are in the [ledger](conjectures.md) and the digests it links. Nothing here is a new claim.

## What the program holds

1. **The towers.** On $\mathbb N_0[\pi]$, $\pi^m=2$: $z\mapsto z/\pi$ or $((1+\pi)z+1)/\pi$. At the conjugate place $\pi\mapsto-\pi$ every orbit enters a strip on which the map is injective, so an orbit is periodic from the strip or divergent. Fourth root: explicit divergent orbits and divergence of density one are proved; one cycle (length 5) with least height to $10^{10}$; the number of cycles with least height to $X$ is $O(X^{0.7623}/(\log X)^{3/2})$. Square root: the strip map is a permutation; three cycles (3, 8, 18); no orbit is proved infinite. The inverse on the strip is one interval map with two full affine branches acting on algebraic integers. The **defect** $\rho(z)=\lim s(z_{-k})(1+p)^{u_k}/p^k$ is 0 on cycles and positive only on infinite orbits; for $7+5\sqrt2$ it is $13.8254731179\ldots$ The frame: two branches tile an interval at a real place exactly when $\lvert\sigma(M)\rvert=\lvert\sigma(B)\rvert-1$. (C46 to C48; [FM01 CLDC1/04](../integer-admissibility/coordination/rounds/fm01/2026-12-28-fm01-CLDC1-04-int.md).)
2. **The same quantity on the integers.** For $5x+1$ from 7, $x_t2^t/5^{u_t}$ never decreases and sits at $7.5158504481\ldots$; bounded implies divergent (C51).
3. **Digit changes of $3^tN$ and Erdős problem 1146** (is $\{2^a3^b\}$ an essential component?). A run of equal binary digits keeps its top and loses about $\log_23$ cells a row; a new run lies under cells that were all changes; before its birth it is a stretch of the binary expansions of $r/3^d$. Explicit bounds for every window of rows and every cut-off ($\sqrt{2\theta j}$, $j^{0.7067}$). The problem needs a row with $\gg j/\log j$ changes among its lowest $j$ digits in every window of $0.64j$ exponents; it would follow from three conditions, K2 ($3^t$ modulo $2^j$), K3 ($2^t$ modulo $3^j$) and one on leading digits. The public results reach $j^{1-o(1)}$ by the Subspace Theorem. (C38, C39, C44, C45; [BI01 CLDC1/06](../integer-admissibility/coordination/rounds/bi01/2026-12-28-bi01-CLDC1-06-int.md).)
4. **The critical systems** on $\mathbb Z[\tau]$, $\tau=(1+\sqrt{-7})/2$, with zero drift: dozens of cycles, all balanced, new ones at a steady rate per decade of size; the uniform count holds at small divisors and fails near the full one (C29a to C29c, C42, C43, C50).
5. **Function fields.** Digit growth of $x^n$ in a polynomial base falls into bounded, slow and power classes (C18, C19, C28); cycle counts for polynomial Collatz maps (C37); C24 is false as written.
6. **Integers, smaller statements.** The peak statistic (C49); the density window for $s_2(3^j)$ (C34); doubling (C31).

## What the lines have in common

Every open step is about how powers of two bases interlock at the real place and at the two primes at once, over stretches of logarithmic length: K2 and K3; the history of a birth; the exceptional scales of the public proofs; the linear form $n\log p-u\log(1+p)$ at a least point; the peak statistic; the branch frequency in the defect; the residue of a numerator at its determinant. The two known tools are linear forms in logarithms and the Subspace Theorem.

## Open questions, for anyone

- **Q1.** Prove that one named point of the square-root tower has an infinite orbit; or find any member of the frame, in any degree, where a positive defect can be proved.
- **Q2.** What kind of number is a defect? Compute it for many starts and maps. Is it algebraic, rational, related across starts? What is $7.5158504481\ldots$?
- **Q3.** Towers of degree 6 and 8, the mirror with multiplier $\pi-1$, the cubic and quartic members of the frame: cycles, divergence, anything unlike degrees 2 and 4.
- **Q4.** Is there a system with zero drift and a second real place, so that the critical systems and the towers meet?
- **Q5.** Does a fixed share of changes in every birth history (C45), with a count of overlapping histories, give the quadratic order of digit changes?
- **Q6.** The window statement (C44) in $\mathbb F_2[x]$ with multiplier $1+x$: prove the linear bound, or find why it holds in tests.
- **Q7.** The Erdős problem for other pairs of bases, and for three bases. Which of its statements keep their shape, and which pair is the easiest?
- **Q8.** K3 and the peak statistic C49 both concern $2^t$ modulo $3^j$ near 0. Are they one statement?
- **Q9.** Does the defect have a form for the Erdős problem's arrays, or the run calculus a form in the towers?
- **Q10.** What is the right generalisation of "essential component" or of the window statement to number rings such as $\mathbb Z[\sqrt2]$ with the pair $(\pi,1+\pi)$?
- **Q11.** Anything in the ledger's older rows that today's tools reopen.
- **Q12.** A question not on this list.
