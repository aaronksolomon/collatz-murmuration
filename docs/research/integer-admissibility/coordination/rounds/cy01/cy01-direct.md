# CY01 — The carry as the object of study

**Describe exactly what the carry does: where it sits in an orbit, what it conserves, and what it does to the two facts that make the carry-free model easy.** The integer map is a carry-free map plus a finite-state carry. This round writes that sentence as mathematics and measures it. This is a discovery objective. The round is exploring for structure; it is not trying to exclude integer cycles.

This direction is **draft until launch**. The maintainer may edit it before the first claim. Launch freezes it; record the Git blob you read in owned work. A change of mission is a new direction.

## Why this round

CF01 proved in half an hour, in a carry-free model, statements whose integer analogues are out of reach. Its digest names the two reasons the model is easy: **the detuning is known exactly**, and **the sum of $u$ terms is ultrametric**. Both are statements about the absence of carries. So the gap between the model and the integers is the carry, and nobody in this program has looked at it directly.

Three maps bracket the question. Per odd step of the shortcut map the length of the state changes by:

| Map | Change per odd step | Cycles |
|---|---|---|
| $T_{x+1}$ on $\mathbb F_2[x]$, the partner of $3n+1$ with digits $\{0,1\}$ and carries deleted | $0$ | Only the fixed point $1$; every orbit reaches it |
| $T_3$ on $\mathbb N$ | $0$ or $1$, on average $\mu=\log_23-1\approx0.585$ | The question |
| $T_{x^2+x+1}$ on $\mathbb F_2[x]$, a partner of $3n+1$ through $3=4-2+1$ | $1$ | Many; CF01 |

**Every bit of growth of $3n+1$ beyond its carry-free partner $T_{x+1}$ is a carry out of the top.** The integers sit strictly between two models whose theories are easy for opposite reasons.

The guiding intuition, to be challenged: *the carry has a rigid part and a free part. The carries out of the top form a rotation word that barely depends on the parities; the parities are free; the interior carry chain is where the two are forced to agree, and that is where the difficulty is.* The alternative is that the interior carry has no usable structure beyond the lap identity.

## The maintainer's flagged points

Directions and information from the maintainer, worded by the steward and revised on 2026-12-14. They are not imports.

**F1. The operator whose unit-circle eigenvectors are exactly the cycles.** For $Pe_x=e_{T(x)}$ on $\ell^2(\mathbb N,x^s)$, $s>1$, the unit-circle eigenvectors are exactly the vectors supported on cycles ([ZEPHYR1/01](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md) Lemma 5; [BOREAS1/01](../ls01/2026-12-13-ls01-BOREAS1-01-work.md) part A(i); cross-family reviewed in [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md)). The maintainer flags it as the program's nearest analogue of zeta for RH: an object whose spectrum is the question. It is central to [OO01](../oo01/oo01-direct.md), whose direction records three things a seat here should know: the fact is generic (it holds for any self-map of a countable set, Lemma G1 there); the same operator on generating functions is $z^n\mapsto z^{T(n)}$ and has a literature; and the open question is which further structure it has.

*Use in this round.* Secondary target S3: the integer operator in terms of the carry-free operator and the carry. LS01 found that the $+1$ is not a small perturbation at the level of operators. Expect the same of the carry, and say precisely in what sense.

**F2. The contrast with RH.** RH had a proved function-field analogue to imitate. Collatz does not: its carry-free models are easy with one multiplier and full of cycles with the next. This round is the bridge question that the contrast raises: how much of the distance between sibling and integers is the carry, and is the carry a structured object?

**F3. Two filters for any idea.** A proof must (i) use the specific arithmetic of $2$ and $3$, since Conway showed the general problem undecidable, and (ii) be pointwise, since Tao's theorem is for almost all starting points. Apply both to each candidate method in one line before developing it. Carries are where $2$ and $3$ meet, so (i) is usually met here; (ii) must be checked each time, because the natural statements about carries are statistical.

**F4. What to stop, and what this round is not.** No more screens of borrowed theories. No attempt to exclude integer cycles. A null result that says exactly what is missing is a full result.

## Objects

The first three are the steward's. They are elementary, were checked numerically as stated, and are **unreviewed**: verify them first.

**O1. The decomposition.** Write $n=\sum b_i2^i$ and $f_n=\sum b_ix^i\in\mathbb F_2[x]$. For odd $n$, add $n$ and $2n+1$ in binary: with $b_{-1}=1$, $c_0=0$ and $c_{i+1}=\mathrm{maj}(b_i,b_{i-1},c_i)$,

```math
f_{(3n+1)/2}\;=\;T_{x+1}(f_n)\;+\;\sum_{i\ge0}c_{i+1}x^i .
```

The carry word is the output of a two-state transducer reading the digits upward. For even $n$ both maps divide by $x$. Checked for all odd $n<2\cdot10^5$.

**O2. The top-carry word is a rotation word.** Let $\kappa_j\in\{0,1\}$ be the change in bit length at the $j$-th odd step. After $r$ odd steps of the orbit of $x_0$,

```math
\sum_{j<r}\kappa_j=\bigl\lfloor\theta_0+r\mu+\Omega_r\bigr\rfloor-\lfloor\theta_0\rfloor,
\qquad\theta_0=\log_2x_0,\quad\Omega_r=\sum_{j<r}\log_2\Bigl(1+\frac1{3x_j}\Bigr),
```

the sum in $\Omega_r$ running over the odd states. So $\kappa$ is the mechanical word of slope $\mu$ and phase $\theta_0$, perturbed only through $\Omega$, and it depends on the parity word through nothing else. On a cycle $\sum_{j<u}\kappa_j=n-u$, which is $\Lambda=\Omega$ again. Checked on 3000 random orbits of 200 steps. Compare [LRNA-R7](../../../direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md): a retained parity word must stay at distance of order $\sqrt n$ from every mechanical word, while the top-carry word of the same path stays within $\Omega$ of one.

**O3. The detuning is a leading run of digits.** $|2^n-3^u|<2^{n-r}$ says that the binary expansion of $3^u$ begins with a run of about $r$ equal digits after its leading digit. In the model, $m^u+x^{2u}$ has degree $2u-2^k$ for $u=2^kj$: the expansion of $m^u$ begins with a run of exactly $2^k-1$ zeros. So the model's exact detuning is the statement that the leading run of $m^u$ is known and is governed by $v_2(u)$, and Baker's theorem is the statement that the leading run of $3^u$ is at most $C\log u$, governed by how well $u\log_23$ approximates an integer. Checked for $u\le64$ in the model.

**O4. The common lift.** On $\mathbb Z[[X]]$, $\Theta_M(F)=F/X$ if $F(0)=0$ and $(MF+1)/X$ if $F(0)=-1$; evaluation at $X=2$ and reduction modulo $2$ carry it to the integer map and to the carry-free map at every step ([MISTRAL1/01](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md) Proposition 1; reviewed). It transfers nothing by itself.

**O5. The diagram.** Stérin and Woods (arXiv:2007.06979) define a grid automaton in which successive rows are the iterates in base 2 and, per their abstract, the columns iterate the map in base 3. Their paper notes that in base 6 the process is a local cellular automaton with no carry propagation, citing Kari. Not opened in full in this program.

**LR03 quantities.** $R$, $e$, $\Lambda$, $\Omega$, the root $\xi_W$ and the entrance $A_W$, as in GTRA2 §1 and CLDC1/02 §1.

## What is known

| | Statement | Source and review |
|---|---|---|
| K1 | Root versus entrance is one rational compared with its own $n$-digit truncation; the miss is the $n$-th long-division remainder. | CLDC1/02 §1; elementary, unreviewed |
| K2 | Common lift at every step, odd class at $-1$. | MISTRAL1/01 Proposition 1, SIROCCO1/01 §2; reviewed in SIROCCO1/02 |
| K3 | For a word $W$, the integer and carry-free closure residues are independent coordinates of $\mathbb Z[X]/(D_W)$ modulo $2(X-2)$. | MISTRAL1/01 Proposition 2; reviewed, **restricted**: arbitrary residues, not the numerators $\rho_W$ of actual words |
| K4 | The carry-free partner of $3x+1$ is not canonical; partners disagree about cycles. | MISTRAL1/01 Proposition 3; reviewed |
| K5 | Over $\mathbb Z[2^{1/m}]$ carries are delayed, and the window of agreement with the carry-free map is exactly $m$ steps. | MISTRAL1/01 Proposition 5, SIROCCO1/01 §5; reviewed |
| K6 | Carrying is a group 2-cocycle; the Witt addition law gives carries exactly but yields no estimate. | Isaksen 2002 (secondary descriptions only); CLDC1/02 §4.1; LS01 Idea 2 |
| K7 | The model's theorems: least-element bound, rows $2j$, $4j$, Frobenius doubling; and why they are easy. | [CF01 digest](../cf01/2026-12-13-cf01-CLDC1-03-int.md) §1; review state in its §4 |
| K8 | Pointwise two-base theorems exist (Stewart 1980; Bugeaud–Kaneko 2018; others). No transfer from the entropy deficit to digits. | [SIROCCO1/03](../ls01/2026-12-13-ls01-SIROCCO1-03-work.md); **unreviewed; its 2026 preprints unvetted** |

| K9 | Added 2026-12-15 from OO01. In the model an orbit is read at three places: forward itinerary from the digits at $x$, backward itinerary from the digits at the multiplier $m$, and the two coupled exactly by the degree. The model's hard residue is a single-word non-divisibility at the place $m$ (Conjecture E). Siegel's numen is the integer form of the two readings. | [OO01 digest](../oo01/2026-12-15-oo01-CLDC1-03-int.md) §§1–3; BAIKAL1/01 §10 and TAHOE1/02 §2.3, each reviewed by the other seat in part |

Over $\mathbb Z$ the coupling of K9 is not exact, and what it loses is the carry. The [program map](../pm01/2026-12-15-pm01-CLDC1-01-prop.md) §1 states the frame the steward proposes: an integer orbit reads at $2$, writes at $3$ and at infinity, and feeds back through base conversion. It is a proposal; test it.

## The common question

**What does the carry do to the model's two decisive facts?**

1. *Exact detuning.* Using O3, restate the least-element theorem's first ingredient for the integers as a statement about the leading digits of $3^u$. What is known pointwise about those digits, and how far is it from what a least-element argument would need?
2. *The ultrametric sum.* In the model the numerator $\rho_W$ has degree at most that of its largest term. Over $\mathbb Z$ the sum of $u$ terms carries. Using O1, say where those carries go and what they cost. Does the classical bound $n_{\min}<u/(3\Lambda)$ come out, with its factor $u$ identified as a carry count?
3. *What is left.* After 1 and 2 the integer statement is the classical one and the model statement is CF01's. State the difference as one sentence about carries, as exactly as possible.

This is a measurement. The answer may be that the carry formulation reproduces what is known and nothing more. That is a result if it is precise.

## Secondary targets

- **S1. The diagram dictionary.** Write $R$, $e$, $\Lambda$, $\Omega$, the top-carry word $\kappa$ and the parity word as features of the Stérin–Woods diagram. What does a cycle look like there? What is the base-3 reading of O2?
- **S2. The interior.** How far does information travel? A carry moves up; division moves everything down one place per step. After the start's own digits are used up, new parities are read from digits the orbit has written itself: by the 2-adic formula, the parity at time $i$ is the $i$-th digit of $3^{r}x_0+\rho$. Make this exact. It is the pointwise two-base question of K8 in the form the dynamics poses it.
- **S3. The operator (F1).** As in F1's "use in this round".
- **S4. Which partner.** $T_{x+1}$ undershoots and $T_{x^2+x+1}$ overshoots. Is there a description of the integer step as the second minus a borrow, parallel to O1, and does either make the interior simpler?
- **S5. A known-theorem control.** Translate one known integer theorem into carry language and see whether the carry proves it. Start with the parity-spacing estimate inside LRNA-R7, which is elementary. Then the one-valley theorem (Steiner), which needs Baker: say what statement about carries Baker's theorem is supplying. A reproof is not expected; the translation is the result.

## Controls and cautions

- **The test from CLDC1/02 §2:** any candidate structure must prove the theorem for $T_{x+1}$, fail on the collapsing rows of $T_{x^2+x+1}$ for a reason that can be named, and say what replaces the degree and the two-logarithm gap over $\mathbb Z$.
- Controls: $3x-1$ and $3x+q$ have cycles; $5x+1$ has cycles and apparently divergent orbits. O1–O3 hold for them with the obvious changes. A carry statement that would exclude their cycles proves too much.
- A common cover alone transfers nothing (K2–K4). A transfer statement names the partner and the digit convention.
- K3 is about arbitrary residues. Do not cite it as saying that the carries of actual words are unconstrained.
- A cycle has zero entropy, so measure rigidity is silent. Statements about typical carries do not pass filter (ii).

## What counts as a result

O1–O3 proved, corrected or refuted. The common question answered: the carry cost of each of the two facts, and the one-sentence difference. A diagram dictionary that makes one known statement visibly true. An exact statement of the information flow in S2. A translation of a known theorem into carry language that shows which input the carry lacks.

## Adverse and null outcomes

If the carry formulation reproduces the classical bound and nothing else, record exactly which step is the classical one in disguise, and return. If the carry is not finite-state for the decomposition that matters, say where the state grows. If the diagram adds no statement that the word formulas lack, say so.
