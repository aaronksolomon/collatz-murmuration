# OO01 — Does one orbit return? The carry-free theory for its own sake

**Prove a pointwise theorem about a single orbit of a carry-free Collatz map: that it never returns, or that it does.** The first target is the orbit of $b=x^6+x^5+x^4+x^2+1$ under $T_{x^2+x+1}$ over $\mathbb F_2[x]$. If $b$ is not periodic, rows $u=8j$, $j>1$ odd, carry no primitive cycle and CF01's $k=3$ case closes. Every principal result should say which implication it advances, what it leaves uncovered, and what replaces its key step over the integers. This is a discovery objective.

This direction is **draft until launch**. The maintainer may edit it before the first claim. Launch freezes it; record the Git blob you read in owned work. A change of mission is a new direction.

## Why this round

Two reasons, from the steward's advice of 2026-12-14 that the maintainer adopted.

1. **The model is worth a theory of its own.** Theorems come quickly there, and the single-orbit question is open in it. That is the same kind of difficulty as the integer problem: a statement about one path, not about almost all of them. A proof that one orbit never returns would be a real pointwise theorem.
2. **The discipline is the transfer.** Of every proof, ask what replaces the squaring trick over the integers. In characteristic two, Frobenius $f\mapsto f^2$ is additive, the degree is an exact potential, and the detuning $|D/m^u|_\infty$ is known exactly. None of these is available over $\mathbb Z$. A proof whose key step has no named integer replacement is still a model theorem, and it is still welcome, but the file says so.

The guiding intuition, to be challenged: *the orbit of $b$ escapes for a reason that is finite-state, the renormalisation RHONE1 observed, and a finite-state reason can be proved.* The alternative is that its non-return is as hard as divergence over the integers, and the model shows why.

## The maintainer's flagged points (carry them through the round)

These are directions and information from the maintainer, recorded by the steward. They are not imports and carry no proof status beyond what is stated.

**F1. Keep the operator whose unit-circle eigenvectors are exactly the cycles.** In LS01 two seats found independently that the transfer operator $Pe_x=e_{T(x)}$ on the weighted space $\ell^2(\mathbb N,x^s)$, $s>1$, has unimodular point spectrum exactly equal to the cycle spectrum: every unit-circle eigenvector is supported on genuine cycles, with no hypothesis about divergent orbits ([ZEPHYR1/01 Lemma 5](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md#42-for-weights-xs-with-s1-the-circle-carries-exactly-the-cycle-spectrum); [BOREAS1/01 BOREAS1-A(i)](../ls01/2026-12-13-ls01-BOREAS1-01-work.md#21-candidate-theorem-and-boundedness); cross-family reviewed and accepted in [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md)). The steward's reading, which the maintainer flagged as important: this is the nearest thing the program has to an object whose spectrum is the question. LS01 discarded **one way of estimating it**, a positive-commutator (Mourre) estimate, because long odd runs put the essential spectral radius at or above $(3/2)^{s/2}$ ([ZEPHYR1/01 Lemma 6](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md#43-but-then-long-runs-put-the-essential-spectral-radius-above-one)). **The object was not discarded.** No seat has a handle on it. If structure accumulates anywhere, the guess is that it accumulates around an object like this.

*Use in this round.* The carry-free map has the same operator, on finitely supported functions of $\mathbb F_2[x]$ with a weight $2^{s\deg f}$. Its unit-circle eigenvectors are again the cycles, and here some of the spectral questions may be decidable. Secondary target S3 below asks for the spectral reading of CF01's results.

**F2. The parallel to the Riemann work, and the contrast that goes with it.** The parallel the maintainer flagged is F1: the operator plays, for the cycle question, the role the zeta function plays for RH, an object whose spectrum is the question. The contrast is part of why this round exists. RH had a function-field analogue that was true and proved (Weil), so there was a template to imitate, and the recent RH proof itself began from finite-field toy ideas ([CRH1/01 §§1–2](../lr03/2026-12-01-lr03-CRH1-01-rev.md)). Collatz's function-field analogue is not such a template: with the multiplier $x+1$ it is trivially true, and with $x^2+x+1$ it has many cycles and orbits that appear to diverge. So there is no proved sibling to lift from. This round builds the sibling's theory instead of looking for it.

*Steward's remark, not the maintainer's:* CF01's least-element theorem is an instance of the principle CRH1/01 §2.1 calls the stripped-down function-field principle, divisibility forced against a degree budget at the place at infinity ($D_W\mid\rho_W$ with $\deg\rho_W$ bounded). A seat that finds this useful should say what in it survives over $\mathbb Z$.

**F3. Two filters for any idea.** A proof of the conjecture must (i) use the specific arithmetic of $2$ and $3$, since Conway showed the general problem undecidable, and (ii) be pointwise, since Tao's theorem is for almost all starting points and that gap is the whole problem. Apply both to each candidate method in one line before developing it. In the model, (i) reads: the argument must use the specific multiplier and fail, for a nameable reason, on multipliers where it should fail.

**F4. What to stop.** No more screens of borrowed theories. No more easy rows in the model whose answer the uniform count already predicts. Integer cycle exclusion is not a near-term target of this round.

## Objects

For $m\in\mathbb F_2[x]$ with $m(0)=1$: $T_m(f)=f/x$ if $f(0)=0$ and $T_m(f)=(mf+1)/x$ if $f(0)=1$. For a word $W$ of length $n$ with odd steps at $p_0<\cdots<p_{u-1}$,

```math
T_W(f)=\frac{m^uf+\rho_W}{x^n},\qquad
\rho_W=\sum_{j=0}^{u-1}x^{p_j}m^{u-1-j},\qquad
D_W=x^n+m^u .
```

For $m=x^2+x+1$ write $t=x+1$; a cycle needs $n=2u$, and with $u=2^kj$, $j$ odd, $\deg D_{2u,u}=2u-2^k$. The orbit in question starts at $b=x^6+x^5+x^4+x^2+1$. RHONE1 uses the coordinate $h=t^2f+1$ and the Frobenius doubling $\Phi(f)=t^2f^2$, which satisfies $T^2\circ\Phi=\Phi\circ T$.

## What is known

Imports from CF01, with their review state on 2026-12-14. Details and sources are in the [prior map](oo01-prior-map.md).

| | Statement | Review |
|---|---|---|
| C1 | Least-element theorem: a nonzero cycle with $u=2^kj$ odd steps contains a polynomial of degree at most $2^k-2$, with equality exactly when the least degree is visited an odd number of times. | Proved by four seats; cross-family reviewed (VOLGA1/01, INDUS1/01) |
| C2 | No primitive cycle on rows $2j$, $4j$, $j>1$ odd; $Z(2j)=4$, $Z(4j)=12$. | Cross-family reviewed |
| C3 | On rows $8j$, $j>1$ odd, there is at most one primitive cycle in total. It exists exactly if $b$ is periodic, and then $u>10^7$. | VOLGA1/01 §7 reviewed; the bound $u>10^7$ is TIBER1's single-seat computation |
| C4 | Frobenius doubling $\Phi$ carries cycles on row $u$ to cycles on row $2u$. | RHONE1/01 Lemma 6; **not reviewed**; steward spot check to degree 12 |
| C5 | In $h=t^2f+1$, every fourth step of the orbit of $b$ lies in a few families $\alpha(x)A(x^4)+\beta(x)$. | RHONE1/01 §6; **observed, unproved, not reviewed** |
| C6 | The orbit of $b$: degree grows about $1/5$ per step; even runs have length at most 5; odd fraction about $0.60$. | Computation by three programs; candidate evidence |
| C7 | Rows $16j$: primitive cycles exactly at $u=16,48,80$ for $u\le82109$; the uniform-residue model fails there by an order of magnitude. | TIBER1/01 §§6–7; **single seat, not reviewed** |
| C8 | Literature: Nichols (2016) studies this map and reports no repetition of this trajectory in $2\cdot10^9$ steps; Matthews and Leigh (1987) prove divergence of a trajectory for $m=x^2+1$. | Read through an extraction tool only; **no seat has opened either paper** |

## The common question

**Is $b$ periodic under $T_{x^2+x+1}$?** Equivalently: is there a primitive cycle on some row $8j$ with $j>1$ odd?

A proof of non-return is the main target. The route the seats named is RHONE1's renormalisation: show that finitely many families $\alpha(x)A(x^4)+\beta(x)$ are closed under four steps and that every closed walk among them gains degree. Other routes are open: a divergence argument in the manner of Matthews and Leigh, a potential that increases along the orbit, an automaton that recognises the orbit. A finite computation that extends the non-return horizon is evidence and never the result.

Unlike CF01, this round does **not** begin with both seats attempting the same thing. Wave 1 of CF01 spent its first stage on four copies of one theorem. Here each seat has its own opening task (the [board](oo01-role-status.md)) and both meet on the common question.

## Secondary targets

- **S1. Divergence.** Does the orbit of $b$ have unbounded degree, provably? Is there any orbit of $T_{x^2+x+1}$ that provably diverges? What does the Matthews–Leigh proof for $x^2+1$ use, and does it transfer?
- **S2. Near-critical rows.** The rows that resemble long integer rows have $2^k$ of order $\log u$. Can a polynomial of degree $d$ lie on a cycle of length exponential in $d$? This is CF01's continuation (c).
- **S3. The spectral reading (F1).** Write the weighted transfer operator of $T_m$ on $\mathbb F_2[x]$. Which of C1–C4 are spectral statements about it? For example: is the least-element theorem a statement about where unit-circle eigenvectors can be supported, and is the Frobenius doubling an intertwining $P^2\Phi_*=\Phi_*P$? A clean dictionary between the model's results and that operator is a result. A statement that something known becomes "an eigenvalue condition" and nothing more is a renaming.
- **S4. Transfer lines.** For every closed statement, the integer analogue and what replaces Frobenius, the exact detuning and the ultrametric sum there.

## Controls and cautions

- A mechanism for non-return must not prove too much: it must allow the cycles on rows $2^k$ and at $u=48$, and it must say why it does not apply to them.
- The partner is not canonical. $T_{x^2+x+1}$ and $T_{x+1}$ are both carry-free partners of $3x+1$ under different digit conventions, and they disagree about cycles ([MISTRAL1/01 Proposition 3](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md), reviewed). A transfer line names the partner and the convention.
- Unweighted, the unit circle is full of non-cyclic eigenvectors ([ZEPHYR1/01 Lemma 4](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md#41-on-ell2mathbb-n-the-unit-circle-is-point-spectrum-of-infinite-multiplicity), reviewed). S3 needs a weight, and the choice of weight is part of the result.
- An orbit that has not returned in $10^7$ steps has not been shown divergent. Nichols's $2\cdot10^9$ is a report, not a proof.

## What counts as a result

A proof that $b$ is not periodic, or an explicit return. A proof that some orbit of $T_{x^2+x+1}$ diverges. A proof that the renormalisation families are finite and closed, even without the degree gain. A limitation theorem for a named class of methods on this orbit. A spectral dictionary under S3 that proves one new statement. Each with its transfer line.

## Adverse and null outcomes

If one wave yields neither a proof nor a return, record the strongest partial statement about the orbit (for example, closure of the families without the degree gain), the step that failed, and what that failure says about divergence over the integers, and return. If the renormalisation turns out to be infinite-state, that is a result: say what grows.
