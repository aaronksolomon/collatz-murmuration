# OO01 — The carry-free laboratory: one orbit, and the operator

**Explore two things in the carry-free model, where exact answers are cheap: why one orbit never returns, and what the operator whose unit-circle eigenvectors are the cycles looks like when everything about it can be computed.** The specimen orbit is that of $b=x^6+x^5+x^4+x^2+1$ under $T_{x^2+x+1}$ over $\mathbb F_2[x]$. The operator is the maintainer's flag F1. This is a discovery objective. The round is exploring for structure; it is not trying to exclude integer cycles, and a proof in the model is welcome but is not the measure of the round.

This direction is **draft until launch**. The maintainer may edit it before the first claim. Launch freezes it; record the Git blob you read in owned work. A change of mission is a new direction.

## Why this round

The program's word analysis has reached its ceiling: one divisibility, $D_W\mid\rho_W$, for which no tool acts on a single word. LS01 tested three borrowed theories and each stopped at the same place. The maintainer's working view is that the needed mathematics does not exist yet and that Collatz may be far harder than the Riemann hypothesis, or undecidable. So the task is to find where structure can accumulate.

The carry-free model is the one place where the program proves theorems quickly. CF01 showed that its easy rows are easy for a reason the integers share, and that its hard residue is one orbit. That residue is the same kind of difficulty as the integer problem: a statement about one path.

Two lines, one seat each to open:

- **L1. One orbit.** Why does the orbit of $b$ escape? The wanted output is the mechanism, stated so exactly that one can say which of its ingredients exist over $\mathbb Z$.
- **L2. The operator (F1).** Build its dictionary in the model: its cycle zeta function from CF01's census, its symmetries, and what CF01's theorems say about its spectrum. Read what is already published about the integer operator.

The guiding intuitions, to be challenged. For L1: *the orbit escapes for a finite-state reason, the renormalisation RHONE1 observed.* The alternative is that its non-return is as hard as divergence over the integers. For L2: *the operator becomes useful only in a representation that sees the multiplier.* The alternative is that every representation is a restatement of $D_W\mid\rho_W$.

## The maintainer's flagged points

Directions and information from the maintainer, worded by the steward and revised on 2026-12-14 after a check of the mathematics and the literature. They are not imports.

### F1. The operator whose unit-circle eigenvectors are exactly the cycles. Keep it central.

**The fact.** For the transfer operator $Pe_x=e_{T(x)}$ on $\ell^2(\mathbb N,x^s)$ with $s>1$, the eigenvectors with eigenvalue on the unit circle are exactly the vectors supported on cycles, with no hypothesis about divergent orbits. Two LS01 seats found this independently ([ZEPHYR1/01 Lemma 5](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md#42-for-weights-xs-with-s1-the-circle-carries-exactly-the-cycle-spectrum); [BOREAS1/01 BOREAS1-A(i)](../ls01/2026-12-13-ls01-BOREAS1-01-work.md#21-candidate-theorem-and-boundedness)); it is cross-family reviewed in [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md).

**Why the maintainer flags it.** It is the program's nearest analogue of the zeta function for RH: an object whose spectrum is the question. LS01 discarded one way of estimating it, a positive-commutator estimate. The object was kept.

**What the steward adds, so that the round starts from the right place.**

1. *The fact is generic.* Its proof uses only that the weight makes every vector absolutely summable. Lemma G1 below states it for any self-map of a countable set. It therefore holds equally for $5x+1$, $3x-1$ and every carry-free map, and by itself it fails the first filter of F3: it uses no arithmetic of $2$ and $3$. The zeta function is powerful because of what it has beyond "its zeros are the question": an Euler product, a functional equation and an explicit formula. **The work is to find which of these the operator has.**
2. *The object is in the literature in another form.* On generating functions the same operator is $z^n\mapsto z^{T(n)}$, and the weights $x^s$ become the scale of Dirichlet-type spaces on the unit disc. Berg and Meinardus (1994, 1995) showed that the Collatz conjecture is equivalent to a two-dimensional solution space for a functional equation there. Neklyudov (arXiv:2106.11859) studies $z^n\mapsto z^{T(n)}$ on Bergman and Hardy spaces and, per its abstract, bounds the number of cycles by the index of $\mathrm{Id}-\mathcal T$ on $H^2$. Siegel's "non-archimedean spectral theory" (arXiv:2007.15936 and sequels) builds a function $\chi_3:\mathbb Z_2\to\mathbb Z_3$ whose integer values are the periodic points. **The steward read abstracts only, on 2026-12-14. No one in this program has opened these.** In this representation the multiplier is visible: the operator is built from $z\mapsto z^{1/2}$ and $z\mapsto z^{3/2}$.
3. *Candidates for the missing structure,* each a question and none a claim. An Euler product: the cycle zeta $\zeta(w)=\prod_{c}(1-w^{u_c})^{-1}$ over primitive cycles, which in the model can be written down from CF01's census. A symmetry: Frobenius doubling carries row $u$ to row $2u$ in the model. A duality: one word read forward in $\mathbb Z_2$ and backward in $\mathbb Z_3$.

**Lemma G1 (steward; elementary; unreviewed; check it first).** Let $T$ be any self-map of a countable set $X$ and $P\varphi(y)=\sum_{T(x)=y}\varphi(x)$. If $\varphi\in\ell^1(X)$ and $P\varphi=\lambda\varphi$ with $|\lambda|=1$, then $\varphi$ vanishes off the periodic points and $|\varphi|$ is constant on each cycle. *Proof.* $|\varphi(y)|\le\sum_{T(x)=y}|\varphi(x)|$, and summing over $y$ gives equality of the two totals, so equality holds for each $y$, and by iteration $|\varphi(y)|=\sum_{T^k(x)=y}|\varphi(x)|$ for every $k$. If $y$ is not periodic the sets $T^{-k}(y)$ are pairwise disjoint, so $\sum_k|\varphi(y)|\le\|\varphi\|_1$ and $\varphi(y)=0$. On a cycle the only preimage carrying mass is the cyclic one. $\square$ A weighted $\ell^2(X,w)$ lies in $\ell^1$ exactly when $\sum_x1/w(x)<\infty$: for $\mathbb N$ with $w=x^s$ and for $\mathbb F_2[x]$ with $w=2^{s\deg f}$ this is $s>1$ in both cases.

### F2. The contrast with RH

RH had a function-field analogue that was true and proved (Weil), so there was a template to imitate; and the recent RH proof, by its author's account, was steered from a finite-field toy setting ([CRH1/01 §§1–2](../lr03/2026-12-01-lr03-CRH1-01-rev.md)). Collatz's function-field analogue is not a template. With the multiplier $x+1$ it is a theorem and an easy one. With $x^2+x+1$ it has many cycles and orbits that appear to diverge. There is no proved sibling to lift from.

The sibling has been visited before: Matthews and Leigh (1987), Hicks, Mullen, Yucas and Zavislak (2008), Nichols (arXiv:1610.02545), and in 2025 Monks (arXiv:2508.10153) and Gallardo and Rahavandrainy (arXiv:2510.07530). None is known here to contain CF01's least-element theorem, but no seat has read them in full. This round does not look for the template. It builds the sibling's theory and records, result by result, what would have to replace Frobenius, the exact detuning and the ultrametric sum over $\mathbb Z$.

*Steward's remark.* CF01's least-element theorem is an instance of what CRH1/01 §2.1 calls the stripped-down function-field principle: a divisibility forced against a degree budget at the place at infinity.

### F3. Two filters for any idea

A proof of the conjecture must (i) use the specific arithmetic of $2$ and $3$, since Conway showed that the general problem is undecidable, and (ii) be pointwise, since Tao's theorem covers almost all starting points and that gap is the whole problem. Apply both to each candidate method in one line before developing it. In the model, (i) reads: the argument must use the specific multiplier and must fail, for a reason that can be named, on a multiplier where it should fail. Lemma G1 is the worked example of a true statement that fails (i).

### F4. What to stop, and what this round is not

No more screens of borrowed theories. No more rows of the model that the least-element theorem and a finite check already decide. No attempt to exclude integer cycles. The round explores; a null result that says exactly what is missing is a full result.

## Objects

For $m\in\mathbb F_2[x]$ with $m(0)=1$: $T_m(f)=f/x$ if $f(0)=0$ and $T_m(f)=(mf+1)/x$ if $f(0)=1$. For a word $W$ of length $n$ with odd steps at $p_0<\cdots<p_{u-1}$,

```math
T_W(f)=\frac{m^uf+\rho_W}{x^n},\qquad
\rho_W=\sum_{j=0}^{u-1}x^{p_j}m^{u-1-j},\qquad
D_W=x^n+m^u .
```

For $m=x^2+x+1$ write $t=x+1$. A cycle needs $n=2u$; with $u=2^kj$, $j$ odd, $\deg D=2u-2^k$. RHONE1 uses the coordinate $h=t^2f+1$ and the doubling $\Phi(f)=t^2f^2$, with $T^2\circ\Phi=\Phi\circ T$.

The operator of the model: $Pe_f=e_{T(f)}$ on finitely supported functions on $\mathbb F_2[x]$, in the weight $2^{s\deg f}$. A cycle with $u$ odd steps has length $2u$ and contributes the eigenvalues $\lambda$ with $\lambda^{2u}=1$. A second grading by parity, $P_we_f=w^{f(0)}e_{T(f)}$, separates $u$ from the length.

## What is known

Imports from CF01, with their review state on 2026-12-14. Sources are in the [prior map](oo01-prior-map.md).

| | Statement | Review |
|---|---|---|
| C1 | Least-element theorem: a nonzero cycle with $u=2^kj$ odd steps contains a polynomial of degree at most $2^k-2$, with equality exactly when the least degree is visited an odd number of times. | Proved by four seats; cross-family reviewed |
| C2 | No primitive cycle on rows $2j$, $4j$, $j>1$ odd. | Cross-family reviewed |
| C3 | A primitive cycle on a row $8j$, $j>1$ odd, exists exactly if $b$ is periodic on a cycle that avoids $a=x^6+x^2+x+1$; there is at most one. If $b$ is periodic at all, $u>10^7$. | VOLGA1/01 §7 reviewed; the horizon is TIBER1's single-seat computation |
| C4 | Frobenius doubling $\Phi$ carries cycles on row $u$ to cycles on row $2u$. | RHONE1/01 Lemma 6; **not reviewed**; steward spot check to degree 12 |
| C5 | In $h=t^2f+1$, every fourth step of the orbit of $b$ lies in a few families $\alpha(x)A(x^4)+\beta(x)$. | RHONE1/01 §6; **observed, unproved, not reviewed** |
| C6 | The orbit of $b$: degree grows about $1/5$ per step; even runs have length at most 5; odd fraction about $0.60$. | Computation by three programs; candidate evidence |
| C7 | Rows $16j$: primitive cycles exactly at $u=16,48,80$ (587, 7, 2) for $u\le82109$. On row 16 the uniform-residue count is right to 2%; on rows $16j$, $j\ge7$, it expects dozens of cycles and there are none. | TIBER1/01 §§6–7; **single seat, not reviewed** |
| C8 | Literature. Nichols (arXiv:1610.02545) studies these maps over $\mathbb F_2$ and proves an analogue of Terras's theorem on stopping times; Matthews and Leigh (1987), Example 2, prove that a trajectory for $m=x^2+1$ is unbounded. | Abstracts and an OEIS note, read by the steward; TIBER1 read both by extraction. **Not opened in full by anyone** |

## L1. One orbit

**Why does the orbit of $b$ not return, and what is the mechanism made of?**

The route the CF01 seats named is RHONE1's renormalisation: find the families $\alpha(x)A(x^4)+\beta(x)$ the orbit visits, decide whether finitely many are closed under four steps, and whether every closed walk among them gains degree. The fourth power is Frobenius twice, and $m(x)^4=m(x^4)$; the seat should say exactly where that is used. Other routes are open: the Matthews–Leigh argument for $x^2+1$ if it adapts, a potential that increases along the orbit, an automaton that recognises the orbit.

Wanted, in order of value for the program: (1) the mechanism, proved or not, with each ingredient marked "exists over $\mathbb Z$", "has a named replacement" or "no analogue"; (2) whether the same mechanism explains the six other long classes of TIBER1/01 §6 and the drift $1/5$; (3) a proof of non-return. A longer computation is evidence and never the result.

## L2. The operator

1. **Check G1** and state it for the model.
2. **Open the literature of F1** in full text and report numbered results with hypotheses: Berg–Meinardus (1994, 1995); Neklyudov (arXiv:2106.11859), in particular the index bound on the number of cycles and what it assumes; Siegel (arXiv:2007.15936), the numen and the Correspondence Principle; Lagarias, *The set of rational cycles for the $3x+1$ problem* (Acta Arith. 56, 1990); and the paper of Leventides and Poulios that ZEPHYR1/01 §10.2 cites. For each: is the result generic, like G1, or does it use the multiplier?
3. **Write the cycle zeta of the model.** From CF01's census, $\zeta(w)=(1-w^2)^{-1}(1-w^4)^{-1}(1-w^8)^{-5}(1-w^{16})^{-587}(1-w^{48})^{-7}(1-w^{80})^{-2}\cdots$, with rows 32 and 64 known only from below. What is its shape? On rows $u=2^k$ the uniform count predicts about $2^{u}/(\sqrt\pi\,u^{3/2})$ primitive cycles and is right at $u=16$; on other rows cycles are rare. Is the zeta lacunary, and what does $\Phi$ say about it?
4. **Read CF01's theorems spectrally.** Example to test, not a claim: C1 says that a unit-circle eigenvector supported on a cycle of length $2u$ has a support point of degree at most $2^{v_2(u)}-2$. For an eigenvalue of exact order $2u$ this reads: the 2-adic size of the eigenvalue's order bounds how low the eigenvector reaches. Over $\mathbb Z$ the same statement is the classical $n_{\min}<u/(3\Lambda)$, in which the order enters through a Diophantine quantity. Is C4 an intertwining $P^2\Phi_*=\Phi_*P$?
5. **Which structure, if any?** Of an Euler product, a symmetry and a duality, say which the model's operator has in a form that proves something, and which are renamings.

A dictionary that proves one new statement is a result. A statement that something known "becomes an eigenvalue condition" and nothing more is a renaming, and the file says so.

## Secondary targets

- **S1. Near-critical rows.** The rows that resemble long integer rows have $2^k$ of order $\log u$. Can a polynomial of degree $d$ lie on a cycle of length exponential in $d$?
- **S2. The selection of $j$.** Why $j\in\{1,3,5\}$ on rows $16j$?
- **S3. Transfer lines.** For every closed statement, the integer analogue and what replaces Frobenius, the exact detuning and the ultrametric sum.

## Controls and cautions

- A mechanism for non-return must not prove too much: it must allow the cycles on rows $2^k$ and at $u=48$ and $80$, and say why it does not apply to them.
- The partner is not canonical. $T_{x^2+x+1}$ and $T_{x+1}$ are both carry-free partners of $3x+1$ under different digit conventions, and they disagree about cycles ([MISTRAL1/01 Proposition 3](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md), reviewed). A transfer line names the partner and the convention.
- Without a summable weight the unit circle is full of non-cyclic eigenvectors ([ZEPHYR1/01 Lemma 4](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md#41-on-ell2mathbb-n-the-unit-circle-is-point-spectrum-of-infinite-multiplicity), reviewed; compare the eigenvalues of infinite multiplicity in Neklyudov's abstract). The space is part of any spectral statement.
- In positive weights there is no spectral gap at $1$: long odd runs push the essential spectral radius above one, and excursions inside the known basin give approximate eigenvectors (ZEPHYR1/01 Lemma 6; BOREAS1/01 part B, the latter unreviewed).
- An orbit that has not returned in $10^7$ steps has not been shown divergent.

## What counts as a result

The mechanism of escape for the orbit of $b$, with its ingredients sorted by whether they exist over $\mathbb Z$. A proof of non-return or of divergence, or an explicit return. A report of what the published operator literature proves, sorted into generic and multiplier-specific. The model's cycle zeta with one structural statement proved about it. A spectral reading of a CF01 theorem that proves something new. A limitation theorem for a named class of methods.

## Adverse and null outcomes

If the renormalisation is infinite-state, say what grows. If every published operator result is generic, say so and name the representation that would have to be different. If the zeta has no structure beyond its definition, record the evidence. In each case state what the failure says about the integer problem, and return.
