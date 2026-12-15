# CY01 — The carry as the object of study

**Write the integer map as the carry-free map plus a finite-state carry, and find one statement about the carry that reproves a known integer theorem.** The first target is to re-derive the conclusion of [LRNA-R2](../../../direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md) (paths with boundedly many odd runs are short), or Steiner's one-valley theorem, by counting or bounding carries. If the carry language cannot reprove a known theorem, it is notation only, and the round says so. This is a discovery objective.

This direction is **draft until launch**. The maintainer may edit it before the first claim. Launch freezes it; record the Git blob you read in owned work. A change of mission is a new direction.

## Why this round

Over the integers a rooted word $W$ has a rational root $\xi_W=\rho_W/D_W$, and its native entrance is the $n$-digit binary truncation of the 2-adic expansion of that root, produced by long division. The miss between root and entrance is the $n$-th remainder of that division: $e=-r_n$ and $|1-R|=2^n|r_n|/(D_WA_W)$ ([CLDC1/02 §1](../lr03/2026-12-12-lr03-CLDC1-02-rev.md)). Remainders are where carries are stored. Deleting carries gives a carry-free map on $\mathbb F_2[x]$ whose degree is an exact potential, and where CF01 proved in an afternoon what the integer problem cannot. What is missing over the integers is a deterministic theory of carries for one structured sum.

The Stérin–Woods picture is the only bridge between the model and the integers the steward can see: Collatz recast as a tiling in which the binary and ternary expansions are two readings of one picture with local rules. It has not been opened in this program.

The guiding intuition, to be challenged: *the carry is finite-state and local, so on words of low complexity its total is controlled, and that control is what the known integer theorems secretly use.* The alternative is that the known theorems use Baker-type transcendence input that no carry count reproduces.

## The maintainer's flagged points (carry them through the round)

These are directions and information from the maintainer, recorded by the steward. They are not imports and carry no proof status beyond what is stated.

**F1. Keep the operator whose unit-circle eigenvectors are exactly the cycles.** In LS01 two seats found independently that the transfer operator $Pe_x=e_{T(x)}$ on $\ell^2(\mathbb N,x^s)$, $s>1$, has unimodular point spectrum exactly equal to the cycle spectrum, with no hypothesis about divergent orbits ([ZEPHYR1/01](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md) Lemma 5; [BOREAS1/01](../ls01/2026-12-13-ls01-BOREAS1-01-work.md) BOREAS1-A(i); cross-family reviewed in [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md)). It is the nearest thing the program has to an object whose spectrum is the question. LS01 discarded one way of estimating it, a positive-commutator estimate, because long odd runs put the essential spectral radius at or above $(3/2)^{s/2}$ (ZEPHYR1/01 Lemma 6). The object was not discarded.

*Use in this round.* The same operator exists for the carry-free map, where its spectral questions may be decidable (OO01, secondary target S3). If the integer map is the carry-free map plus a carry, the integer operator is the carry-free operator plus a carry correction. Where in that decomposition do the cycles live, and is the correction small in any useful sense? A seat that finds a precise statement here records it; a seat that finds the correction is the whole operator records that.

**F2. The parallel to the Riemann work, and the contrast.** The flagged parallel is F1: the operator plays for the cycle question the role zeta plays for RH. The contrast: RH had a proved function-field analogue to imitate, and Collatz does not, since its carry-free model is trivially true with one multiplier and has many cycles and apparently divergent orbits with the next ([CRH1/01](../lr03/2026-12-01-lr03-CRH1-01-rev.md) §§1–2 for the RH side). This round is the bridge question: if there is no proved sibling to lift from, how much of the gap between sibling and integers is the carry?

**F3. Two filters for any idea.** A proof must (i) use the specific arithmetic of $2$ and $3$, since Conway showed the general problem undecidable, and (ii) be pointwise, since Tao's theorem is for almost all starting points. Apply both to each candidate method in one line before developing it. Carries are where $2$ and $3$ meet, which is why this round passes filter (i) in principle; whether a given carry argument is pointwise must be checked each time.

**F4. What to stop.** No more screens of borrowed theories. No more easy model rows. Integer cycle exclusion is not a near-term target of this round.

## Objects

- **The decomposition.** $3n+1=n+2n+1$. With digits in $\{0,1\}$, the integer step is the carry-free step $f\mapsto((x+1)f+1)/x$ on the digit polynomial, followed by carry propagation. Make the carry explicit as a finite-state transducer acting on the digit string, and the word-level carry as the sum of its outputs along a word.
- **The common lift.** On $\mathbb Z[[X]]$, $\Theta_M(F)=F/X$ if $F(0)=0$ and $(MF+1)/X$ if $F(0)=-1$. On the invariant set of series whose iterates keep constant term $0$ or $-1$, evaluation at $X=2$ and reduction modulo $2$ carry $\Theta_M$ to the integer map on $\mathbb Z_2$ and to the carry-free map on $\mathbb F_2[[x]]$ at every step ([MISTRAL1/01](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md) Proposition 1; reviewed).
- **The diagram.** The Stérin–Woods grid with binary rows and ternary columns, and Kari's base-6 cellular automata for $\times3$ and $\times3/2$.
- **LR03 quantities.** $R$, $e$, $\Lambda$, $\Omega$, the root $\xi_W$ and the entrance $A_W$, as in GTRA2 §1 and CLDC1/02 §1.

## What is known

| | Statement | Source and review |
|---|---|---|
| K1 | Root versus entrance is one rational compared with its own $n$-digit truncation; the miss is the $n$-th long-division remainder. | CLDC1/02 §1; elementary, unreviewed |
| K2 | Common lift at every step, odd class at $-1$. | MISTRAL1/01 Proposition 1, SIROCCO1/01 §2; reviewed in SIROCCO1/02 |
| K3 | For a word $W$, the integer and carry-free closure residues are independent coordinates of $\mathbb Z[X]/(D_W)$ modulo $2(X-2)$. | MISTRAL1/01 Proposition 2; reviewed, **restricted**: it concerns arbitrary residues, not the structured numerators $\rho_W$ of actual words |
| K4 | The carry-free partner of $3x+1$ is not canonical; partners disagree about cycles. | MISTRAL1/01 Proposition 3; reviewed |
| K5 | Over $\mathbb Z[2^{1/m}]$ carries are delayed, and the window of agreement with the carry-free map is exactly $m$ steps. | MISTRAL1/01 Proposition 5, SIROCCO1/01 §5; reviewed |
| K6 | Carrying is a group 2-cocycle; the Witt addition law gives carries exactly but yields no estimate. | Isaksen 2002 (not inspected beyond secondary descriptions); CLDC1/02 §4.1; LS01 Idea 2 |
| K7 | The carry-free model's own theorems: least-element bound, rows $2j$, $4j$, Frobenius doubling. | [CF01 digest](../cf01/2026-12-13-cf01-CLDC1-03-int.md); review state there |

## The common question

**Re-derive a known integer theorem by bounding the carry.** The default target is the conclusion of LRNA-R2 for words with a bounded number of odd runs. Steiner's one-valley theorem and LRNA-R7 are acceptable alternatives. The test is strict: the argument must use the carry, it must prove the theorem for the integers, and it must say what in it fails for $5x+1$.

## Secondary targets

- **S1. The diagram functionals.** Write $R$, $e$, $\Lambda$, $\Omega$ as functionals of the Stérin–Woods diagram, and reprove one known statement in that language.
- **S2. Carry on the model's theorems.** Take CF01's least-element theorem. Put the carry back. Which step breaks, and by how much? The CF01 digest names the two reasons the model bound is decisive (exact detuning, ultrametric sum); measure each against the carry.
- **S3. The operator decomposition (F1).** As in F1's "use in this round".
- **S4. Which partner.** Given K4, which carry-free partner makes the carry smallest for a given class of words, and does the choice matter for S1–S3?

## Controls and cautions

- **The test from CLDC1/02 §2:** any candidate structure must prove the theorem for $T_{x+1}$, fail on the collapsing rows of $T_{x^2+x+1}$ for a reason that can be named, and say what replaces the degree and the two-logarithm gap over $\mathbb Z$.
- Controls: $3x-1$ and $3x+q$ have cycles; $5x+1$ has cycles and apparently divergent orbits. A carry bound that excludes their cycles proves too much.
- A common cover alone transfers nothing (K2–K4). A transfer statement names the partner and the digit convention.
- K3 is about arbitrary residues. Do not cite it as saying that carries of actual words are unconstrained.
- A cycle has zero entropy, so measure rigidity is silent; whatever is used on the diagram must be combinatorial.

## What counts as a result

A carry proof of LRNA-R2, Steiner or LRNA-R7. A precise statement of why the carry language cannot do this, naming the input it lacks. A diagram dictionary for $R$, $e$, $\Lambda$, $\Omega$ with one statement proved in it. A measurement under S2 of how the least-element bound degrades with the carry.

## Adverse and null outcomes

If one wave yields no reproof, record the smallest known theorem the carry language fails on and the missing input, and return. If the carry turns out not to be finite-state for the relevant decomposition, that is a result: say where the state grows.
