# AS01 — One orbit at all places

**Status: DRAFT, prepared 2026-12-17 by CLDC1, steward and mathematical lead. Not launched.** Direction D3 of the [program map](../../../../structure-program/program-map.md), adopted by the maintainer on 2026-12-15. The text is frozen at the first claim; until then the steward may revise it. **Revised 2026-12-17 after the digests of OO01 wave 3 and CY01 wave 2, and narrowed on 2026-12-18 to one object, the affine walk modulo $D_W$.** Source baseline `162ac97c`. The frame below is one author's and unreviewed; its first draft is [CLDC1/01](2026-12-15-as01-CLDC1-01-prop.md), which this text corrects.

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
| $p\mid D_W$ | A translation modulo $p$ | The cycle condition | **None formulated.** See the common question |
| other $p$ | An isometry with a fixed point | Nothing | — |

**The coupling, exactly.** $\lfloor x_t/3^a\rfloor=\lfloor x_i/2^k\rfloor$ for $k=t-i$ steps of which $a$ are odd (RIGEL1/01 (4)). Once an orbit has used the digits it started with, its state is a ternary numeral with one place per past odd step, and its leading ternary digits repeat, after a delay of one state-length, the growth bits shown by its leading binary digits (RIGEL1/01 (9), (11)).

**What the model has and the integers lack, after OO01.** In every closed system of the model the parameter moves by one linear clock of known period, and a finite reader turns its sequence into a verdict (TAHOE1/04; BAIKAL1/06). Over $\mathbb Z$ a block of steps is still one affine map per digit word, $n=w+2^kD\mapsto T^k(w)+3^{u(w)}D$, but the exponent depends on the word, so sizes do not balance and nothing is periodic.

**The model twin.** For $T_m$ on $\mathbb F_2[x]$ the places are $x$, $m$, infinity and the factors of $D_W=(x^{2j}+m^j)^{2^k}$. Every factor has multiplicity $2^k$, and on the rows $u=2^k$ the only one is $x+1$. Without the branch constraints the map from digit sequences to residues modulo $D_W$ is an exact linear bijection onto, uniform on residues (TAHOE1/03 Proposition 19); all structure comes from restricting to sequences an orbit itself writes.

## The common question

*Narrowed on 2026-12-18. The first draft asked for any constraint living across the places. That risked a renaming of what is known. The round now has one concrete object.*

On $\mathbb Z/D_W$ both branch maps, $x/2$ and $(3x+1)/2$, are bijections, and a word of the row acts as the translation by $\rho_W/2^n$. **A cycle is a word whose product of branch maps is the identity of the affine group of $\mathbb Z/D_W$.** The row is a walk in that group with a prescribed number of each generator, looked at after $n\approx\log_2D_W$ steps, when it has visited about $D_W^{0.95}$ of the $D_W$ residues: before any such walk can mix. The set $\{\rho_W\bmod D_W\}$ is thin, and the cycle question is whether it contains $0$.

**What is the shape of this thin set, and is anything about it visible one prime at a time?** In the model two exact statements bear on it and neither is the distribution of the constrained row: TAHOE1/03 Proposition 19 is a bijection from **unrestricted** digit pairs to whole numerators, onto modulo the determinant with equal fibres; BAIKAL1/03 Theorems 16 and 17 describe trapped odd parameters and the empty degrees. **Match the input population before comparing the two worlds** ([GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §4). Over $\mathbb Z$ nothing is known beyond the count.

## Opening questions

1. **The walk, stated and read.** State the walk exactly in both worlds: the group, the generators, the constraint on the number of odd steps, the time at which it is observed. Read the literature on walks $x\mapsto ax+b$ modulo $q$ in full text (Chung–Diaconis–Graham; Eberhard–Varjú; Breuillard–Varjú). Which of its statements concern a walk before its mixing time, or return to a point? Which survive when the multiplier is itself random in $\{1/2,3/2\}$ and the number of each is fixed?
2. **The thin set, measured.** For every row with $n\le26$ over $\mathbb Z$, and for the control $5x+1$: is $W\mapsto\rho_W\bmod D_W$ injective on near-critical rows, and if not, how many collisions against a baseline? **Do not use a uniform null.** Because $\rho_W\equiv3^u(B_W-A_W)$, exact baselines exist and are given in [GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §4: free endpoints in the full box; the actual marginals with the pairing broken, whose expected occupancy and expected collisions are closed formulas; and then the same word. Report per row the number of occupied residues and the ratio of words to $\lvert D_W\rvert$, with the window of rows declared in advance. Separate what is forced (a block whose span is below $\lvert D_W\rvert$ cannot collide) from what is measured. How is $\rho_W$ distributed modulo each prime of $D_W$, and are the primes independent? Compare each statistic with the model row of the same size, where the answer is exact.
3. **Uniform before restriction.** Over $\mathbb Z$, is there a population of words or digit sequences, larger than the words of a row, on which the residue modulo $D_W$ is exactly uniform, as in the model? A first answer of this shape exists for carry parities (RIGEL1/02 Propositions 2, 4, 5).
4. **Few and deep against many and shallow.** In the model the primes of $D_W$ are few and of high multiplicity; over $\mathbb Z$, $2^n-3^u$ is expected to have many prime factors to the first power. Make this exact for small rows, and say whether it accounts for any difference in the thin set between the two worlds.
5. **The dictionary, as far as needed.** Complete the tables of the frame only where questions 1 to 4 use them.

Set aside for a later wave, unless the first four have content: the Poisson boundary of walks on rational affine maps (Brofferio) and what survives steering; and whether there is an inequality of information read against information written.

## Controls and cautions

- **Which controls can show a difference** ([GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §4). Changing $+1$ to $-1$ reflects the whole multiset of residues on a row, and any unit constant relabels it: zero hits, collision counts and the independence of the prime-power projections are unchanged. So $3x-1$ is an exact check of the implementation and is not a control; the sign of $D_W$ selects which map has the positive cycles. A change of multiplier, $5x+1$, is a control. A constant that is not a unit modulo $D_W$ is a quotient experiment. No statistic that is invariant under relabelling can be asked to differ for every map.
- **Populations.** Use rooted words with $u>0$ and primitive necklaces for a census of cycles. Rotations are coupled, $c(\mathrm{rot}\,W)=q^{w_0}c(W)/2$ modulo $\lvert D_W\rvert$, and repetitions of a shorter word are not new events.
- The model has no archimedean place and no carries. A statement that is true there for a reason at infinity, or by additivity, does not transfer.
- Convergence at one place implies nothing at another (RIGEL1/01 §2, on the cyclic automaton).
- A count over words is not a statement about one orbit.

## What counts as a result

An exact statement of the walk and of what the mixing literature says about it. A measured description of the thin set on small rows, against its controls and against the model. A population on which uniformity is exact, or the obstruction to one. A conjecture about the thin set that a larger row could refute.

## Adverse and null outcomes, named in advance

- **The frame is a renaming.** Every row of the dictionary restates a word formula, and questions 1 to 4 have no content beyond them. Say so, with the rows. The program then keeps the vocabulary and closes the direction.
- **The thin set looks random at every prime and jointly, and the literature says nothing before mixing.** Then the walk is the right name for the difficulty and offers no handle. Record it and close the direction.
