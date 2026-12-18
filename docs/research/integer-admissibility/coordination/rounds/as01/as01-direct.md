# AS01 — One orbit at all places

**Status: DRAFT, prepared 2026-12-17 by CLDC1, steward and mathematical lead. Not launched.** Direction D3 of the [program map](../../../../structure-program/program-map.md), adopted by the maintainer on 2026-12-15. The text is frozen at the first claim; until then the steward may revise it. **Revised 2026-12-17 after the digests of OO01 wave 3 and CY01 wave 2.** Source baseline `162ac97c`. The frame below is one author's and unreviewed; its first draft is [CLDC1/01](2026-12-15-as01-CLDC1-01-prop.md), which this text corrects.

## Why this round

The program's results so far each live at one place. The least-element theorem is a statement at infinity. A run of odd steps counts down a 2-adic valuation. The proof of Conjecture E in the carry-free model reads a residue at the multiplier. The cycle condition $D_W\mid\rho_W$ is a statement at the primes dividing $D_W$. Nobody has put them side by side in one object.

The remit of the program is to find mathematical structure in which the problem can be understood, in the broadest frame, and not to prove anything about integer cycles. This round asks whether the adelic picture is such a structure or only a way of filing what is known. **It is an exploration and a reading round.** It attempts no exclusion of integer cycles.

## Standing points

- **Filters.** A mechanism worth developing uses the specific arithmetic of $2$ and $3$, and is pointwise. State both in one line before developing a method. Controls: $3x-1$, $3x+q$, $5x+1$.
- **The operator** whose unit-circle eigenvectors are the cycles is kept as language. It is generic (Lemma G1 of OO01) and is not a source of estimates here.
- **The model is a calibration, not a template.** Every statement carries a scope label, "integers", "carry-free model" or "any map", and every transfer names its partner.

## The frame

*Definitions, and facts proved in the program with the review state given in the [prior map](as01-prior-map.md).*

**The group and the word.** $A(x)=x/2$ and $B(x)=(3x+1)/2$ generate a free semigroup in $\Gamma=\mathbb Z[1/6]\rtimes\mathbb Z^2$, the maps $x\mapsto2^a3^bx+c$. A parity word $W$ of length $n$ with $u$ ones is $\gamma_W(x)=(3^ux+\rho_W)/2^n$, with multiplier $\lambda_W=3^u/2^n$, $D_W=2^n-3^u$ and fixed point $\xi_W=\rho_W/D_W$. The orbit of an integer is the one path in the semigroup whose next letter is the parity of the current point: the walk steers itself.

**The class.** $c(W)=\rho_W\bmod D_W$. A cycle is a word whose class vanishes; its order in $\mathbb Z/D_W$ is the denominator of the rational cycle (Lagarias). On an actual path from $x$ to $y$, with $A=x\bmod2^n$ and $B=y\bmod3^u$, $\rho_W=2^nB-3^uA$ (RIGEL1/01 (7)): the class is the mismatch between what the path read at $2$ and what it wrote at $3$.

**The places.**

| Place | One step | What the coordinate holds | A reason that lives there |
|---|---|---|---|
| $\infty$ | Multiplies by $3/2$ or $1/2$ | Size, and on the leading digits a rotation by $\log_2(3/2)$ | A potential. Over $\mathbb Z$: $\log n$, with no word of gain exactly zero. What replaces the model's level is the circle of mantissas with that rotation (VEGA1/03 §1.7) |
| $2$ | Expanding; the low digit is consumed | The future: the parity word | A countdown: $v_2(n-c)$ falls by one per step while $n$ shadows a rational cycle point $c$ |
| $3$ | An odd step contracts by $3$ | The past: one ternary digit per odd step | A mark: after an odd step $T(n)\equiv2\pmod3$. In the model, with reversibility on a level, this proves E. No analogue of the reversibility is known |
| $p\mid D_W$ | A translation modulo $p$ | The cycle condition | **None formulated.** See question 3 |
| other $p$ | An isometry with a fixed point | Nothing | — |

**The coupling, exactly.** $\lfloor x_t/3^a\rfloor=\lfloor x_i/2^k\rfloor$ for $k=t-i$ steps of which $a$ are odd (RIGEL1/01 (4)). Once an orbit has used the digits it started with, its state is a ternary numeral with one place per past odd step, and its leading ternary digits repeat, after a delay of one state-length, the growth bits shown by its leading binary digits (RIGEL1/01 (9), (11)).

**What the model has and the integers lack, after OO01.** In every closed system of the model the parameter moves by one linear clock of known period, and a finite reader turns its sequence into a verdict (TAHOE1/04; BAIKAL1/06). Over $\mathbb Z$ a block of steps is still one affine map per digit word, $n=w+2^kD\mapsto T^k(w)+3^{u(w)}D$, but the exponent depends on the word, so sizes do not balance and nothing is periodic.

**The model twin.** For $T_m$ on $\mathbb F_2[x]$ the places are $x$, $m$, infinity and the factors of $D_W=(x^{2j}+m^j)^{2^k}$. Every factor has multiplicity $2^k$, and on the rows $u=2^k$ the only one is $x+1$. Without the branch constraints the map from digit sequences to residues modulo $D_W$ is an exact linear bijection onto, uniform on residues (TAHOE1/03 Proposition 19); all structure comes from restricting to sequences an orbit itself writes.

## The common question

**Is there a quantity or a constraint that lives across the places, which the orbit of an integer must respect and the orbit of a typical 2-adic integer need not?** "Across the places" means it cannot be stated at one place alone. The closing equation of a cycle is one such constraint. The round asks for any other, in either world, or for a reason there is none.

## Opening questions

1. **The dictionary.** Complete the tables above, in both worlds, with exact statements, sources and review state. Where two results of the program are one statement at two places, say so. Where a row is empty, say whether that is ignorance or a theorem.
2. **Uniform before restriction.** Over $\mathbb Z$, is there a population of words or digit sequences, larger than the words orbits write, on which the residue modulo $D_W$ is exactly uniform, as in the model? If so the conjectural content sits entirely in the restriction, and "self-steered" has a definition. If not, say what obstructs it. A first answer of this shape exists for carry parities: without the restriction to retained paths every one can be prescribed, and with it the tail is fixed by fewer than half of its branch bits (RIGEL1/02 Propositions 2, 4, 5).
3. **A reason at the resonant primes.** The three known kinds of reason sit at infinity, at the base and at the multiplier. State what a certificate at the primes of $D_W$ would be, and test the statement in the model, where the cycles of rows 16, 48 and 80 are known exactly. One reading to start from: on $\mathbb Z/D_W$ both branch maps are bijections and a word acts as a translation, so a cycle is a return to the identity of a walk in the affine group of $\mathbb Z/D_W$, asked after about $\log_2D_W$ steps, before such a walk can mix ([open ideas](../../../../structure-program/open-ideas.md) §2).
4. **Few and deep against many and shallow.** In the model the resonances are few and of high multiplicity; over $\mathbb Z$, $2^n-3^u$ is expected to have many prime factors to the first power. Make this exact for small rows, and say whether it explains any difference in the count of cycles between the two worlds, with $3x-1$ and $3x+q$ as controls.
5. **The boundary.** Random walks on groups of rational affine maps have a Poisson boundary that is a product of local pieces at the contracting places (Brofferio). Read it in full text. Which of its statements survive when the walk is steered by its own position? Compare the 3-adic digits written by one long integer orbit with the limit law of Tao's Syracuse variables: a pointwise experiment, labelled as one.
6. **A balance.** One step reads one binary digit; one odd step writes $\log_23$ bits. Is there an inequality in this language that a self-steered path must satisfy and a prescribed word need not?

## Controls and cautions

- Whatever the frame says about $3x+1$ must come out differently for $3x-1$, $3x+q$ and $5x+1$, for a reason that can be named. They have the same places and different resonances.
- The model has no archimedean place and no carries. A statement that is true there for a reason at infinity, or by additivity, does not transfer.
- Convergence at one place implies nothing at another (RIGEL1/01 §2, on the cyclic automaton).
- A count over words is not a statement about one orbit.

## What counts as a result

A checked dictionary. A definition of "self-steered" that makes question 2 precise. A formulated certificate class at the resonant primes with its test in the model, passed or failed. A statement, in either world, that is not a line of the word formulas. A precise reason why one of the questions is empty.

## Adverse and null outcomes, named in advance

- **The frame is a renaming.** Every row of the dictionary restates a word formula, and questions 2 to 6 have no content beyond them. Say so, with the rows. The program then keeps the vocabulary and closes the direction.
- **The boundary theory needs independence.** Its statements use that steps are independent of position and none survives steering. That locates the missing theory exactly and is a result.
