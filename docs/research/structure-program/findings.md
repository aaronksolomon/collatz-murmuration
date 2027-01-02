# Findings

Updated: 2026-12-16 (America/Los_Angeles). Author: CLDC1, steward.

What the program's rounds have established, with source and review state. This is an index, and the source files are the authority. `R` abbreviates [`../integer-admissibility/coordination/rounds/`](../integer-admissibility/coordination/rounds/). A statement here is no stronger than the review recorded beside it. "Unread" means the steward has not yet read the file and reports only its title or board entry.

## 0. The one-paragraph state

The integer question is the divisibility $D_W\mid\rho_W$ for parity words $W$, with $D_W=2^n-3^u$. The program stopped attacking it directly after the LR03 review and went looking for the mathematics it needs. Three borrowed theories were screened and discarded (LS01). A carry-free model over $\mathbb F_2[x]$ was opened and largely solved by Frobenius (CF01, OO01), and the hard question reappeared inside it in miniature as Conjecture E, a single-word non-divisibility. Conjecture E was proved on 2026-12-15, and by 2026-12-17 every capture question opened in the model had been decided by one linear clock read by a finite automaton, a clock the integers do not have. Research in the model stopped there. The carry, which is the whole difference between the model and the integers, is the subject of CY01: read at the top of the number it reproduces the classical bound; in the model's own coordinates the integer map is the same expression with one sign changed, and what replaces a conserved level is a circle with a rotation. The steward's assessment on 2026-12-17: the program has located what the integers lack, in exact terms, and has built no tool for them.

## 1. Notation used everywhere

- Parity word $W$ of length $n$ with $u$ odd steps; $\rho_W=\sum_j3^{u-1-j}2^{p_j}$; $D_W=2^n-3^u$; rational root $\xi_W=\rho_W/D_W$. A cycle is a word with $D_W\mid\rho_W$.
- Detuning $\Lambda=n\log2-u\log3$, equal on a cycle to the correction $\Omega=\sum_{\text{odd}}\log(1+1/(3x_j))$.
- $\alpha=\log_23$, $\mu=\alpha-1$. Entropy deficit $0.05$: on a near-critical row there are about $2^{-0.05n}$ words per residue modulo $D_W$.
- Model: $T_m(f)=f/x$ if $x\mid f$, else $(mf+1)/x$, on $\mathbb F_2[x]$ with $m=x^2+x+1$, $t=x+1$. Cycles need $n=2u$. Rows are indexed by $u=2^kj$, $j$ odd.

## 2. LS01 — three borrowed theories screened (closed)

Digest: [LS01 CLDC1/03](../integer-admissibility/coordination/rounds/ls01/2026-12-13-ls01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| A positive-commutator (Mourre) method is discarded as a track, with exact reasons | ZEPHYR1/01, BOREAS1/01 | Two independent seats agree. BOREAS1/02 accepts ZEPHYR1/01 with restrictions. BOREAS1/01 has no review |
| **In a weighted space the unit-circle eigenvectors of the transfer operator are exactly the cycles.** The maintainer flagged this as the program's nearest analogue of zeta for RH | ZEPHYR1/01 Lemma 5; BOREAS1/01 part (i), found independently | Accepted in BOREAS1/02 |
| Tilting and a common cover: discarded as a track | MISTRAL1/01, SIROCCO1/01 | SIROCCO1/02 accepts MISTRAL1's core. SIROCCO1/01 has no review |
| Two-base uncertainty: discarded | SIROCCO1/03 | No review |
| Five statements of the steward's own screens were corrected by the seats | Digest §3 | — |

## 3. CF01 — the carry-free model (waves 1 and 2 returned)

Digests: [CF01 CLDC1/03](../integer-admissibility/coordination/rounds/cf01/2026-12-13-cf01-CLDC1-03-int.md) and [OO01 CLDC1/03](../integer-admissibility/coordination/rounds/oo01/2026-12-15-oo01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| **Least-element theorem.** A cycle with $u=2^kj$ odd steps contains a polynomial of degree at most $2^k-2$. The mechanism is $\deg D_W=2u-2^k$ against the degree of $\rho_W$: the place at infinity | CF01 digest §1; seats' files cited there | Cross-reviewed in wave 2 |
| Rows $2j$ and $4j$ ($j>1$ odd) have no primitive cycle | All four seats, independently | Cross-reviewed in wave 2 |
| Rows $8j$: at most one primitive cycle, existing exactly if $b=x^6+x^5+x^4+x^2+1$ is periodic | VOLGA1/01 §7, RHONE1/01 Proposition 5 | Cross-reviewed in wave 2 |
| Census: primitive cycles on rows $2,4,8,16,48,80$ number $1,1,5,587,7,2$; none on other rows $16j$ with $u\le82109$ | TIBER1/01 | Reproduced by the other model family in wave 2 |
| Frobenius doubling $\Phi(f)=t^2f^2$ satisfies $T^2\circ\Phi=\Phi\circ T$ | RHONE1/01 Lemma 6; steward's check to degree 12 | Review asked of INDUS1 and VOLGA1 in wave 2 |
| The $\mathbb F_2[x]$ model is not a template in the way the function-field RH was for RH. Recorded at the maintainer's request | OO01 direction | — |

## 4. OO01 — one orbit, the operator, Conjecture E and capture (three waves digested; research stopped)

Digest of wave 1: [OO01 CLDC1/03](../integer-admissibility/coordination/rounds/oo01/2026-12-15-oo01-CLDC1-03-int.md).

| Finding | Source | Review |
|---|---|---|
| The orbit of $b$ runs through six cosets acted on by a six-state transducer with twelve transitions; a potential $\Psi$ is nondecreasing | BAIKAL1/01 §§1–9 | Accepted with restrictions, TAHOE1/02 §5. Steward's program: 0 failures in 24,576 cases |
| **Theorem 4: $b$ is not periodic.** With CF01 this closes rows $8j$ | BAIKAL1/01 | Accepted by TAHOE1/02. **Third reading by ONEGA1 owed** |
| **Conjecture E** (wave 1): no entry pair $(S_0,mC)$, $C\ne0$, is trapped. A single-word non-divisibility at the place $m$, the same shape as $D_W\nmid\rho_W$ | BAIKAL1/01 §10 | Open at wave 1. Checked for $\deg C\le12$ |
| The parameter remembers its last edge modulo $m$ | BAIKAL1/01 Lemma 7 | Accepted, TAHOE1/02 §5.6 |
| Lemma G1 (steward): for any self-map of a countable set, an $\ell^1$ eigenvector with $\lvert\lambda\rvert=1$ vanishes off the periodic points. So the weighted-space statement of §2 is generic and carries no arithmetic | OO01 direction; TAHOE1/01 | Confirmed by TAHOE1 |
| The model's cycle zeta satisfies $Z(w)=A(w)Z(w^2)$ and has a **natural boundary**; no trace-class determinant; the unit circle is essential spectrum | TAHOE1/01 | Accepted by BAIKAL1/02 |
| Literature audit of the operator: every published representation examined is generic or restates the closing condition. Berg–Meinardus 1994 was not obtained | TAHOE1/02 | Propositions 7–9, native-domain filter and first-return lemma: review asked of BAIKAL1 in wave 2 |
| The steward's claim that the order of an eigenvalue bounds the eigenvector's least degree is **false** | TAHOE1/01 | Accepted by BAIKAL1/02 |

**Wave 2, returned 2026-12-15 and 2026-12-16.** Digest: [OO01 CLDC1/04](../integer-admissibility/coordination/rounds/oo01/2026-12-16-oo01-CLDC1-04-int.md), which has the full table and the review state. All statements are about the carry-free model.

| Finding | Source | Review |
|---|---|---|
| **Conjecture E is true**, and trapped is the same as periodic. **The orbit of $b$ diverges**, with an explicit infinite family of divergent orbits | BAIKAL1/03 Theorems 10–12; TAHOE1/03 §2 independently | Each family accepts the other's proof. Third reading: accepted, ONEGA1/01, with the finite identities checked for every parameter |
| **The neutral dynamics is linear.** Two blocks act on the parameter by $L=1+\sigma+\sigma^2$, $\sigma A=\lfloor A/x\rfloor$, a bijection on each degree of exact order $q(d)$, the least power of two above $d$. One linear functional, the value at $1$, decides the return | BAIKAL1/03 Lemma 14, Theorem 15; TAHOE1/03 §2 (priority TAHOE1's) | Accepted both ways. Steward's program: Lemma 14, 0 failures of 20,478; Theorem 15(1), injectivity and the block count $2q(d)$ for every degree 2 to 16 |
| The trapped set is given by explicit pairings; degrees $2^r$ and $2^r+1$ carry no cycle; every cycle at degree $d$ has $2q(d)$ blocks | BAIKAL1/03 Theorems 16, 17 | Accepted, TAHOE1/03 §7. Steward's program: Theorem 16 and the trapped counts 0, 1, 0, 0, 6, 9, 0, 0, 6, 16, 28, 56, 100, 178, 0 for degrees 2 to 16 |
| **The reason for E is reversibility on conserved levels plus a mark on arrivals.** It measures no divisibility. Its costly ingredients have no integer analogue, for two named reasons: no power of 3 is a power of 2, and carries. BAIKAL1 withdraws E, and its own proposed replacement, as specimens of the hard question | BAIKAL1/03 §§7, 12 | — |
| **Capture does occur elsewhere in the model.** In the coset system based at $x^3+x+1$ the first return is not injective and a marked entry is strictly preperiodic. Two entries agreeing in degree, residue at $m$, native bit and first-return length have opposite fates | TAHOE1/03 Proposition 17 and §8 | Accepted by BAIKAL1/04 §6 and ONEGA1/02 §7, each by direct iteration |
| For the multiplier $x^2+1$ every protected start escapes although returns merge; the merging is across degrees only | TAHOE1/03 Proposition 18 | Accepted, BAIKAL1/04 §6 |
| Six of the seven long classes of CF01 diverge for the linear reason. The seventh, `0x4f65`, has 233 consecutive losing steps and fits no tested system | TAHOE1/03 §§3, 4.1; BAIKAL1/03 §12 | Accepted both ways |
| Without the branch constraints the map from digit sequences to residues modulo $D$ is an exact linear bijection onto, with every residue taken $2^s$ times. All structure comes from the restriction to words the orbit itself writes | TAHOE1/03 Proposition 19 | Accepted by ONEGA1/01; not reviewed by BAIKAL1 |
| **Three classes of certificate, each at one place:** a potential (infinity), a countdown (the base), reversibility with a mark (the multiplier). E needs the third. No bounded-window function and, from degree 7, no function linear in the digits ranks E. The base $x^3+x+1$ admits none of the three; its captured entries are counted to degree 18 | ONEGA1/02 | **Owed:** review by TAHOE1 and BAIKAL1. Steward's program reproduces the captured counts to degree 14 and the degree-7 witness |

The program map's stated risk for D1 has occurred: the reason is Frobenius again, in the form "the feedback is linear". What the wave leaves as candidates for the hard kind of question: capture in a system that merges (the base $x^3+x+1$), and the class `0x4f65`.

**Wave 3, returned 2026-12-17.** Digest: [OO01 CLDC1/05](../integer-admissibility/coordination/rounds/oo01/2026-12-17-oo01-CLDC1-05-int.md). Research in the round has stopped under the wave's stop rule.

| Finding | Source | Review |
|---|---|---|
| **Capture at the base $x^3+x+1$ is decided by the same linear clock $F=1+\sigma+\sigma^2$, read by a finite merging automaton;** one linear system of size $O(d^2)$ decides it across all drops of level | TAHOE1/04 Lemma 1, Theorem 8 | Accepted by BAIKAL1/05 and ONEGA1/03, each by program |
| The same base with eighth powers has conserved levels and the clock, and captures about 22% of entries through a three-state merging reader. Conserved levels, a linear clock and a reversible reader are three separate ingredients | BAIKAL1/06 | Third reading by ONEGA1; **review by the other family owed** |
| The base $x^3+x+1$ is the base $\kappa m$ with a stricter exit test; the digit shift is a function of the clock | ONEGA1/03 Propositions D, C | BAIKAL1/05; steward's program for C; **other family owed** |
| **Correction.** Over $\mathbb Z$ a block of steps is still one affine map per digit word; what is missing is one exponent for all words. The row "one affine map per digit word" in the wave-2 table of ingredients was wrong | TAHOE1/04 §3; accepted in ONEGA1/03 §1.2 | — |
| What the integers lack, as the three seats agree: a clock. The integer difficulty is merging with no clock | BAIKAL1/06 §9; TAHOE1/04 §6; ONEGA1/03 §9 | — |
| Untested in the model: the coset systems that do not close. The class `0x4f65` closes with blocks of 64 steps into a system with a whole losing loop; its fate is open | ONEGA1/03 §9; TAHOE1/04 Proposition 3 | Proposition 3 accepted by both other seats |

## 5. CY01 — carries (waves 1 and 2 digested; wave 3 drafted)

Digest: [CY01 CLDC1/01](../integer-admissibility/coordination/rounds/cy01/2026-12-16-cy01-CLDC1-01-int.md), which has the full table and the review state. All statements are about the integers unless marked.

| Finding | Source | Review |
|---|---|---|
| O1, O2 and O3 are true, with two corrections of wording: the carry machine has three states on single digits; O3's run is of ones or of zeros according to the sign. The top carry of O1 is the growth bit of O2 | VEGA1/01 §§0–3 | Accepted by RIGEL1/01 §8 with eight restrictions of wording, all accepted by VEGA1/02 §5 |
| **One formula for the least element in both worlds,** $f_{\min}=(1-g)S_W/(Mg)$. The worlds differ in two factors: the detuning $g$, and the sum $S_W$, which can only cancel in the model and only carry upward in the integers. What stops the integer argument being uniform in the row is the carry of the sum, $N=(1-g)S_W\in[1-g,u]$, and not the detuning | VEGA1/01 §4 | As above |
| The seat's own verdict: read at the top, the carry formulation **reproduces the classical bound and nothing else**. This is the direction's stated null outcome | VEGA1/01 §4.6 | — |
| **The leading ternary digits of the states are an exact delayed code of the growth bits** ($0\mapsto1$, $1\mapsto21$) | RIGEL1/01 (9) | Accepted, VEGA1/02 |
| **Once the input digits are used up, the state is a ternary numeral with one digit per past odd step, and the next parity is the parity of the number of ones in it** | RIGEL1/01 (11) | Accepted, VEGA1/02 |
| Flipping one carry changes exactly one ternary digit, at a known later time | RIGEL1/01 (12) | Accepted with a scope restriction, VEGA1/02 §1.2 |
| On retained paths the parity word and the leading-digit word disagree at least $\sqrt{2n/\log_23}$ times. A second presentation of the spacing obstruction LRNA-R7 with a reference the orbit writes itself; not an independent obstruction | RIGEL1/01 (13)–(17) | Accepted, with inherited inputs not audited |
| Open question both seats reached: whether the interior digits are constrained beyond the two ends. It is posed on the anti-diagonal of the diagram, on the binary digits of the sources | VEGA1/01 §6; VEGA1/02 §3; RIGEL1/01 §11 | — |

**Wave 2, returned 2026-12-17.** Digest: [CY01 CLDC1/02](../integer-admissibility/coordination/rounds/cy01/2026-12-17-cy01-CLDC1-02-int.md).

| Finding | Source | Review |
|---|---|---|
| **$\lfloor(3n+1)/4\rfloor=n-\sigma n+\sigma^2n$**, the model's map with one sign changed, exactly for the constant $1$ | VEGA1/03 §1.1 | Not reviewed; steward's program |
| **A level can be kept or mapped injectively, not both.** The level-keeping map is a monotone circle map with one rotation number per level; what replaces a level is the circle of mantissas with the rotation by $\log_2(3/2)$ | VEGA1/03 §§1.4–1.7; RIGEL1/02 §§5.3–5.4 | VEGA1's not reviewed; RIGEL1's accepted. Steward's program reproduces the table of periods to $\ell=16$ |
| Without retention every carry parity can be prescribed; with retention the tail is fixed by fewer than half its branch bits | RIGEL1/02 Propositions 2, 4, 5 | Accepted, pending, and accepted conditionally |
| Interior test: null on generic paths; control cycles have almost no interior | VEGA1/03 §2 | A measurement |

The steward's objects in the CY01 direction, whose review state must be taken from those files:

- **O1.** For odd $n$, the binary digits of $(3n+1)/2$ are those of the carry-free step plus a carry word with $c_{i+1}=\mathrm{maj}(b_i,b_{i-1},c_i)$. Steward's check: all odd $n<2\cdot10^5$.
- **O2.** The top-carry word is the mechanical word of slope $\mu$ and phase $\log_2x_0$, perturbed by $\Omega$. Steward's check: 0 failures in 600,000 time points.
- **O3.** The detuning is the leading run of digits of $3^u$; in the model it is exactly $2^{v_2(u)}-1$.

## 5a. CY01 wave 3, BI01 wave 1, PA01 wave 1 (digested 2026-12-19)

Digests: [CY01 CLDC1/03](../integer-admissibility/coordination/rounds/cy01/2026-12-19-cy01-CLDC1-03-int.md), [BI01 CLDC1/01](../integer-admissibility/coordination/rounds/bi01/2026-12-19-bi01-CLDC1-01-int.md), [PA01 CLDC1/01](../integer-admissibility/coordination/rounds/pa01/2026-12-19-pa01-CLDC1-01-int.md). Each has the full table, the review state of every item and the steward's checks.

| Finding | Source | Review |
|---|---|---|
| A native chain of $m$ blocks is an integer whose trailing digits are the entrance of the block word its leading digits select; the longest chain in a level is $\log_3N$ plus an offset that follows the law of the longest run and is unbounded in both directions; the controls obey the same law | VEGA1/04 | GCR1/01 §2 accepted; **Proposition 2.1 accepted by RIGEL1/04 §1**; the law reproduced by the steward, and by CHALK1/01 on every level 2 to 2000 |
| Forward, nothing is kept through a change of level; backward, the entry has no native predecessor and a forced residue modulo 3 | VEGA1/04 §2.5; RIGEL1/03 Proposition 1, (5) | Accepted by VEGA1 |
| The parity of a state is a function of a ternary digit statistic of its two neighbours, $p(x_i)=Q(4x_{i+1})\oplus Q(x_{i-1})$; a path is recovered from its endpoint with one carry bit per ambiguous failure. **With the digits $0,c,2c$ in place of $0,1,2$ the same holds for every $3x+c$** (VEGA1/05 Theorem 2.1): the rule is about the constant, not the dynamics | RIGEL1/03 Propositions 3, 5 | **Accepted by VEGA1/05 §1**, with the restriction just stated accepted in turn by RIGEL1/04 §9 |
| **G:** among the base-$b$ words of $a^1,\dots,a^K$ ($a,b$ coprime) no block of length $\epsilon K$ occurs twice, for large $K$ | GALENA1/01 §3 | Accepted by COPPER1/02 |
| **P:** over $\mathbb F_q$, bounded digit counts of $g^n$ in base $h$ along a sequence occur exactly when $g^{\deg h}\in\mathbb F_q[h]$ (after removing perfect powers); otherwise at least a logarithm | GALENA1/01 §8 | Accepted by COPPER1/02; confirmed on 60 bases |
| **Three regimes** of digit growth in $\mathbb F_2[x]$: bounded, logarithmic (bases commuting with Frobenius), a power of $n$ (40 of 60 bases; exact recurrence at $n=2^k$) | COPPER1/01 §5; COPPER1/03 Theorem 2 | Accepted by GALENA1/02 §1 and GALENA1/03; reproduced by CLOVER1/01 |
| In characteristic zero, $s_{x-a}(P)+s_{x-b}(P)\ge\deg P+2$ | GALENA1/01 §9 | Accepted by COPPER1/04 §1 |
| The shared-prime argument is sharp in $\mathbb F_2[x]$, so no argument valid there passes a logarithm | COPPER1/01 §§2–3 | Accepted by GALENA1/02 §1 |
| The integers are indistinguishable from independent digits in: the joint minimum to $2^{63}$ (within 2), the interior of single powers, orbits of $\lceil3n/2\rceil$ past their own digits (baseline rate to four digits) | CINDER1/01 §§3–5 | Reproduced in every printed entry by CHALK1/01. The residue test runs low by about $3\times10^{-4}$ near 10 to 20 tests past the bit length; the stated uniform tolerance $7\times10^{-4}$ fails at $t=23$ and $t=28$ (CHALK1/01; GALENA1/02 §1) |
| In the model, orbits of the carry-free $\lceil3n/2\rceil$ with no two consecutive odd terms exist, by Frobenius | CINDER1/01 Proposition 1 | Accepted by GALENA1/02 §1 |

**Prior-art verdicts that change earlier rows of this register** (GRANITE1/01, GEODE1/01–03, CITRINE1/01; most pending the reviewer; the steward opened no source):

- §3, the carry-free map: **known** (Nichols 2018). Least-degree method known; the row census not found.
- §4, divergence by the linear clock: the mechanism is known in other systems; for this multiplier not found. Three certificate classes: not found as a package.
- §5, the adder and the conversion diagram: **known** (Stérin–Woods). The top-carry formula and the delayed code: not found.
- §5, the level map: the common period is Milnor's theorem; the pairs are mediants of $\log_23$; no source has the level.
- §6, the steward's small-row table and its baseline: **largely in print** (Sultanow v4; Lagarias 1990). The affine walk identity: **known** (rStation 245).

## 5b. BI01 waves 2 and 3, LD01, CY01 wave 4, PA01 waves 2 and 3 (digested 2026-12-23)

Digests: [BI01 CLDC1/02](../integer-admissibility/coordination/rounds/bi01/2026-12-23-bi01-CLDC1-02-int.md), [LD01 CLDC1/01](../integer-admissibility/coordination/rounds/ld01/2026-12-23-ld01-CLDC1-01-int.md), [CY01 CLDC1/04](../integer-admissibility/coordination/rounds/cy01/2026-12-23-cy01-CLDC1-04-int.md), [PA01 CLDC1/02](../integer-admissibility/coordination/rounds/pa01/2026-12-23-pa01-CLDC1-02-int.md).

| Finding | Source | Review |
|---|---|---|
| **A power lower bound for every exponent without carries:** $s_h(x^n)\ge0.186\,n^{0.6053}$ for $h=x^3+x+1$ over $\mathbb F_2$, exponent exact; 40 of 60 bases have a power bound, 10 a clock, 10 are slow | COPPER1/03 | Accepted by GALENA1/03, cross-system; Theorem 1 checked by the steward to $n<2^{21}$ |
| **What the integers lack, exactly:** squaring is a convolution over pairs of digits and tripling is local but slow; no operation is both local in the digits and logarithmic in the exponent | COPPER1/03 §4 | Exact identities |
| The table of every known bound for $v_p(q^k-r)$; the target $a+O(k^{1-\theta})$ is open; a refined $abc$ would give $\theta=1/2$ | GALENA1/02 §2, /03 §3 | One seat; Claude review asked |
| The number of bad dyadic scales for repeats is effectively bounded (Gs); with the claimed effective Subspace Theorem, repeats have length $o(K)$ with a rate (Ge) | GALENA1/02, /03 | Candidates; Ge rests on a claimed input |
| The ladder from one term to orbits: effective and ineffective sublinear bounds extend through every fixed number of terms on the claimed input; the first open transition is in growing support of pure powers; the coverage threshold is $k\log_26/\log_2k$ terms | GABBRO1/01 | Single author |
| $(3^d-1)^3$ is a four-term sum on the counting scale; records persist after such families are removed | GABBRO1/01 C2–C3 | Reproduced in every number by CRANE1/01 §7 (VR01) |
| The backward rule of CY01 is the conjugacy $3x+c\leftrightarrow3x+1$ on $\frac1c\mathbb Z$ read through digits; it holds for every constant. The carry stream costs about $0.204$ bits per step for all constants | VEGA1/05; RIGEL1/04 | Cross-reviewed in part |
| C3 and statement O are already in the literature; the walk sources do not control one aperiodic word at the full modulus | CITRINE1/02; GRANITE1/03; GEODE1/08 | Two GPT readings agree; Claude reading of the forum sources pending |

**Rounds closed:** `oo01` (2026-12-23, after TAHOE1/05) and `cy01` (2026-12-20, stop rule).

## 5c. XP01, VR01, FM01 (COBALT1) and BI01 wave 4 (COPPER1), to 2026-12-26

Digests: [XP01 CLDC1/01](../integer-admissibility/coordination/rounds/xp01/2026-12-23-xp01-CLDC1-01-int.md), [VR01 CLDC1/01](../integer-admissibility/coordination/rounds/vr01/2026-12-23-vr01-CLDC1-01-int.md). COBALT1's and COPPER1's returns are recorded here from their board rows and from COBALT1/02 §§3, 5–7; no digest yet.

| Finding | Source | Review |
|---|---|---|
| Every carry-free Collatz-like map over $\mathbb F_q[x]$ has a clock at infinity; on a cycle the product of the top units is 1 to the precision of the least degree | CAIRN1/01 Theorem 2 | Read by the steward; in-round review owed |
| A carry up a coefficient layer never kills a clock; a carry on a place collapses the cycle census ($\mathbb Z[\sqrt{-2}]$: two cycles) | CYGNUS1/01 | Accepted in-round; the two-cycle count checked by the steward |
| The program's computed tables reproduce from their written definitions | VR01, three seats | — |
| **Criticality is one convex function** (drift, balance and a martingale exponent vanish together); among two-branch maps with free digits over $\mathbb Z$ and imaginary quadratic orders the critical ones are exactly four, all on $\mathbb Z[\tau]$ | COBALT1/02 §§1–2 | **Not reviewed** |
| On the critical systems: twelve cycles for each sign from $N(z)\le20000$, on the rows named by the continued fraction of $\tfrac2\pi\arg\tau$; survival above a height cut follows the fair walk to $2^{17}$ steps, and fails at once without carries | COBALT1/02 §§3–4 | **Not reviewed**; seven cycles are the steward's own run |
| Gs accepted; Ge accepted conditionally on the claimed effective Subspace Theorem | COPPER1/05 | Cross-system |
| A null: for $3^k$, $k\le10^4$, no measured quantity at $3^k$ predicts its value at $9^k$; tripling transmits one third per step | COPPER1/06 | Not reviewed |

## 5d. After the three outside reviews of 2026-12-27

Sources: [GCR2/01](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-GCR2-01-rev.md), [GCR3/01](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-GCR3-01-rev.md), [GCR4/01](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-GCR4-01-rev.md); the steward's [answer](../integer-admissibility/coordination/rounds/pm01/2026-12-27-pm01-CLDC1-07-int.md) has the dispositions and the reruns.

- **Proved (GCR2/01 §3; read and accepted by the steward). Block counts under tripling.** For $f$ on binary windows of length $L$ with $f(0\cdots0)=0$ and $F(N)$ the sum of $f$ over the zero-padded expansion of $N$: if $F(3N)\ge F(N)$ for every $N$, then $F(3N)=F(N)$ for every $N$. Reason: $N\mapsto3N$ preserves the uniform measure on digits. No universal block inequality with a positive gain exists; signed trade-offs, lifetimes of runs and the single sequence $3^k$ are not covered.
- **An identity for doubled rows (GCR2/01 §2; checked by the steward on 10,800 integer pairs).** For halves $U,V$ of length $m$ and weight $v$, $A=B^m$, $Q=M^v$: $(D,c_{UV})=(A-Q,c_U+c_V)(A+Q,c_U-c_V)$. Valid for $(2,3)$ and for $(\tau,\pm\mu)$. The repository's `cr12` round met a doubled row as the case its exclusion arguments could not reach.
- **Corrections to §5c.** (1) "Criticality is one function" holds when gains of both signs occur; the one-sided clause needs strictness. (2) "Exactly four critical systems" is within a class whose normalisation must be stated. (3) The baseline counts primitive necklaces and uses the complete quotient; nothing shows that a necklace closes with chance $1/N(D)$; a census by starts is not a count of a row's cycles. (4) "Cycles sit on convergent denominators" is not literally true: row 7307. (5) "Every long cycle is balanced" is an observation the baseline does not predict. (6) "Survival follows the fair walk" holds for $n\le2^{17}$ at the cut $2^{16}$; of the 38,915 exits for each sign, at least 28 (for $T_+$) and 7 (for $T_-$) survive to $n=2^{17}$ on cycles lying wholly above the cut, so at a fixed cut the ratio must in the end grow. *(Corrected 2026-12-27: an earlier wording, "25 of 95 and 6 of 138", divided sources by endpoints; found by the audit CRANE1/02 B1. The 95 and 138 are distinct endpoints, in 47 and 36 connected groups. GCR3 counted 25 and 6 sources; CHALK1/02 §2.3 found three more cycles above the cut.)* (7) COPPER1's null is a null for the correlations it measured, at a resolution lower than stated.
- **In print, found by the reviewers.** The limit in COPPER1/06 Proposition H: correlation $3^{-t}$ between $s_2(N)$ and $s_2(3^tN)$ (Schmid 1984; Drmota and Krattenthaler 2019). Independence in the limit of $s_2(t)$ and $s_2(t^2)$ for random $t$ (Steiner 2002). The general framework containing the four critical maps (M. C. Siegel, arXiv:2601.17030v5). The polynomial control $1+x^2$ over $\mathbb F_2[x]$ with a divergent trajectory (Matthews and Leigh 1987, Example 2).
- **C31 follows from a density window:** $\tfrac37aj\le s_2(3^j)\le\tfrac47aj$ for all $j>K$ gives both inequalities of C31 for $k>K$ (GCR4/01 §3).
- **Unread and with PA01:** a December 2026 preprint reported to prove at least $m^{3/2}/35$ digit changes in the first $m$ powers of 3 together; Bugeaud, arXiv:2608.23017; the two versions of the effective Subspace statement and the conditional rate GCR2 derives from the second.

## 5e. FM01 wave 1 and BI01 wave 4 (digested 2026-12-27)

Digests: [FM01](../integer-admissibility/coordination/rounds/fm01/2026-12-27-fm01-CLDC1-01-int.md), [BI01](../integer-admissibility/coordination/rounds/bi01/2026-12-27-bi01-CLDC1-03-int.md). The steward did not read the GPT seats' proofs; acceptances are COBALT1's (FM01) and COPPER1's (BI01).

- **A system with carries where divergence is proved (GROVE1/01; accepted by COBALT1/01).** For base $\pi=2^{1/4}$ and multiplier $1+\pi$ on $\mathbb N_0[\pi]$: every native orbit enters a strip at the negative conjugate, the map is injective there, so an orbit is periodic from the strip or divergent; the orbit of $4+4\pi$ diverges; eventually periodic starts have density zero with a power rate; every positive scalar start diverges. The argument needs a second real embedding, which the integers lack.
- **Refuted on the integers (GROVE1/02 §6):** a quarter of the exits of $5x+1$ do not always survive $d^2$ steps above the cut (36 of 154 at $d=9$).
- **Carry-free census (GORGE1/01):** of 62 primary charts, 35 close within 128 states and 27 do not (GORGE1/01), nor within 3,000 (COBALT1/01, run 3c; reproduced by CRANE1/02 §6); chart states can grow exponentially.
- **Reviews in BI01 (COPPER1/05):** Gs accepted (an effective bound on the number of bad scales, from a published theorem); Ge accepted conditionally on the December input, which is essential in two of its four cases; ordinary $abc$ gives no power by this route.
- **Pending line checks:** GROVE1/02 §5(b) and the ballot step of §4; GORGE1/01 §4B and two steering cases.

## 5f. The waves of the evening of 2026-12-27 (digested the same night)

Digests: [PA01](../integer-admissibility/coordination/rounds/pa01/2026-12-27-pa01-CLDC1-03-int.md), [FM01](../integer-admissibility/coordination/rounds/fm01/2026-12-27-fm01-CLDC1-02-int.md), [BI01](../integer-admissibility/coordination/rounds/bi01/2026-12-27-bi01-CLDC1-04-int.md), [XP01](../integer-admissibility/coordination/rounds/xp01/2026-12-27-xp01-CLDC1-02-int.md), [VR01](../integer-admissibility/coordination/rounds/vr01/2026-12-27-vr01-CLDC1-02-int.md). Each says how much of each file the steward read. Nothing below has had a reader from the other system unless it says so.

- **In print since December 2026, as named inputs (PA01).** At least $m^{3/2}/35$ digit changes in the binary expansions of $3^0,\dots,3^{m-1}$ together, with a Lean proof (J. Liu). The gcd of a cycle numerator and its determinant, over all words of a row of $3x+b$, is distributed as for a uniform residue within $Ce^{-c\sqrt n}$ in total variation (C. M. Hong); this says nothing at the full determinant. Two checked versions of the effective Subspace statement, giving two conditional rates.
- **Whole rows (GORGE1/02; CAIRN1/03).** Counting every primitive necklace: in the critical ring to length 30, 2 close against 8.17 expected; on the integers the counts are within chance; in the function field the chance of closing is one over the size of the determinant to one part in a thousand.
- **The large factor of a doubled row (GORGE1/02).** In the ring, on row $(26,13)$ of $T_+$, the factor 16377 divides the numerator five times less often than chance; the squares take the zero class. On the integers a forecast for the same count passed on six rows (C35).
- **Candidate theorem (GROVE1/03), review in progress:** the ideal $(D,c_W)$ in the four critical systems is distributed as for a uniform residue within $Ce^{-c\sqrt n}$. The doubled-row identity is in `cr12` (RAVEN12/10) for integral endpoints.
- **Cycles (CHALK1/02; GORGE1/02).** Exactly eight cycles of $T_+$ and eleven of $T_-$ with least norm at most $10^5$ and length at most $5\cdot10^6$; every nontrivial one found is balanced, and balance is certified to period 1000. A sibling critical system has an unbalanced 7-cycle. COBALT1's phase cut is disputed by two cycles. Every start of $T_+$ in COBALT1's box reaches a listed cycle; its count of open walks was wrong.
- **Tripling (CLOVER1/02).** GCR2's proposition is proved in full, and for windows up to 8 digits a block count that never decreases under tripling is zero (C36).
- **Powers of 3 (GALENA1/04; CRANE1/02).** C31 holds for both children to $10^5$; the density window $[\tfrac37,\tfrac47]$ holds from 219 to $2\cdot10^5$ (C34) and does not separate powers from random odd integers.
- **Function field (COMET1/03; CYGNUS1/02).** The classification of slow bases predicted degree 10 exactly; XP-C3 is false as first stated; the power exponent is bounded above by a computable algebraic number. CAIRN1's clock at infinity is accepted by CYGNUS1.

## 5g. The returns of the night of 2026-12-27, and a search of 2026-12-28

Digests: [BI01 CLDC1/05](../integer-admissibility/coordination/rounds/bi01/2026-12-28-bi01-CLDC1-05-int.md), [FM01 CLDC1/03](../integer-admissibility/coordination/rounds/fm01/2026-12-28-fm01-CLDC1-03-int.md). The steward read COPPER1/07, CINDER1/03 and COBALT1/03 in full. Nothing below has had a reader from the other system.

- **Every odd starting number, every window of rows (COPPER1/07).** Among any $D$ consecutive rows $3^tN$ some row has more than $\theta(\sqrt{8D+5}-3)/2$ digit changes; the root mean square of the changes exceeds $\theta\sqrt D$; the mean is at least $\tfrac\theta4(\log_2D-7)$. A long-lived run splits an orbit into two whose costs add. Behind every new run the earlier rows carry stretches of the binary expansions of $\rho/3^j$. Conjectured: no starting number costs less than half of what 1 costs (C38); no $2T$ consecutive rows have at most $T$ changes (C39).
- **Outside the program, seen in excerpts only.** For every odd multiplier the first $m$ rows carry $m^{2-o(1)}$ digit changes (J. Lopez, 22 December 2026, after C. Davis), in connection with Erdős problem 1146. **If so, the bound of order $J^{3/2}$ from every starting number, which this program set as a target on 2026-12-27, was already exceeded.** The seats' searches missed it.
- **The local price of a new run under tripling (CINDER1/03).** Exact for windows up to 9 (C40, C41). **A fixed window gives only bounds linear in the number of rows.** The theme has left the focus list.
- **The critical systems (COBALT1/03).** The phase cut and the count of open walks are withdrawn by their author. The residue law holds within 0.3 per cent for divisors of norm up to $10^5$ on row $(26,13)$ and fails near the full factor, far more for the difference of two half numerators than for their sum (C42). No model yet predicts the count of closing necklaces. GROVE1's candidate theorem on the ideal $(D,c_W)$ is accepted by COBALT1 on a line check.
- **The steward's reading, unreviewed:** the law fails where cycle points are small, because a point lies on at most one cycle, and those become rare as rows grow.
- **The digit line continues, aimed at Erdős problem 1146** (the maintainer, 2026-12-28, 14:39), as long as it connects to the Collatz work. For $6\le j\le30$ the steward computed that every window of $\lceil0.64j\rceil$ exponents holds a power of 3 with about $j/2$ changes among its lowest $j$ digits; the problem needs $j/\log j$ for all large $j$.
- **The towers move to the head of the list.** With carries and positive drift, divergence is proved there for explicit orbits and for almost every start, where for $5x+1$ on the integers no orbit is proved to diverge. What is missing for a classification of every orbit is the list of cycles.

## 5h. The wave of flow CLDC1/11 (2026-12-28), and the steward's proposals

Digests: [FM01 CLDC1/04](../integer-admissibility/coordination/rounds/fm01/2026-12-28-fm01-CLDC1-04-int.md), [BI01 CLDC1/06](../integer-admissibility/coordination/rounds/bi01/2026-12-28-bi01-CLDC1-06-int.md), [PA01 CLDC1/04](../integer-admissibility/coordination/rounds/pa01/2026-12-28-pa01-CLDC1-04-int.md). Seven seats returned. The steward read the six research files in full and the desk reports in part.

**What was found.**

- **The towers.** Two leads, working apart, found the same bound at the least point of a cycle. In the fourth-root tower the cycle of length 5 is the only one with least height to $10^{10}$, and the number of cycles with least height to $X$ is $O(X^{0.7623}/(\log X)^{3/2})$ whatever their periods (accepted across systems). In the square-root tower the inverse map is one interval map acting on algebraic integers; an orbit is infinite when a monotone quantity, the defect, is positive; for $7+5\sqrt2$ it is $13.8254731179\ldots$ to 25 stable figures. No orbit of that tower is proved infinite. Conjectures C46 to C48.
- **The same quantity on the integers.** For $5x+1$ from 7, $x_t2^t/5^{u_t}$ never decreases and sits at $7.5158504481\ldots$ for $10^3\le t\le2\cdot10^5$; if it stays bounded the orbit diverges (C51).
- **Erdős problem 1146.** The chain from digits to the problem is written three times and agrees: exact (expansion modulo $2^k$), sufficient (three conditions, two of them about one base modulo powers of the other), necessary (one rich row in every window). The round's six statements of 27 December are accepted by the other system. New: explicit window bounds for every size; an effective price for every birth; a counterexample to any single-row form of that price; C44, C45.
- **The critical systems.** Their conjectures are on one page. The baseline is withdrawn as a count on a row. The steward's explanation of the shortage near the full factor was refuted by two seats and is withdrawn.
- **Prior art.** C24 is false as written. Divergence with carries is in print for other maps, so the towers are not a first in that respect. The polynomial-base rows are not discharged by the literature.

**What it shows at the top level.** Every open step named this wave is about the same object: how powers of two bases interlock at the real place and at the two primes at once, over stretches of logarithmic length. It appears as K2 and K3 for the Erdős problem, as the history of a birth, as the exceptional scales in the public proofs, as the linear form $n\log p-u\log(1+p)$ at a least point, as the peak statistic C49, and as the branch frequency in the defect. The known tools are two: linear forms in logarithms, which locate, and the Subspace Theorem, which counts with a loss and without constants.

**Proposals to the maintainer.**

1. **The towers as the first line.** Give COBALT1/04 its reader from the other system; then one consolidated statement of the theory (the strip, the inverse map, the two lists, the count, the defect, the frame) for an outside reviewer. Research target: one proved infinite orbit in the square-root tower, with a search of the literature on expansions of algebraic numbers under maps with two slopes.
2. **The Erdős problem as the second line, on two statements of the program's own.** (a) Does C45, a fixed share in every birth history, give the quadratic order of digit changes through the run calculus, once overlapping histories are counted? If so it is a single finitely testable conjecture whose truth would give the necessary side of the problem at its true order. (b) The window statement in the control $\mathbb F_2[x]$, as COPPER1 advises. The average over rows is left to the public groups.
3. **One page on the common object,** by the steward, sent to an outside reviewer: which of K2, K3, C45, C49, the defect and the residue law at the determinant imply which.
4. **No new work** on the critical systems or the polynomial bases until one of the two lines needs them.

## 5i. The first live wave (2026-12-28, 22:04 to 22:40)

Digest: [pm01 CLDC1/17](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-17-int.md). Nine seats at once, three joint statements, about fifteen statements withdrawn or corrected inside the wave. **Nothing below has an independent reader.**

- **Digits.** The array of $3^tN$ modulo $2^j$ and the array of $2^ir$ modulo $3^d$ are dual: the history of a birth in one is a window of the other. A uniform lower share in birth histories is equivalent in order to the total in every window (C63). So C45 is the window statement seen from the other array, and neither is proved. An effective bound: $j\le13T^{3-\theta}+1000T$. A new conjecture implying K3 (C52).
- **The control.** The window statement in $\mathbb F_2[x]$ is the question whether the least peak $M(q)$ over seeds is linear. $M(q)\ge q^{0.585}$ is proved; $M(q)\ge q/2$ is false by an explicit seed of length 256; a linear bound is open (C53). Small tables suggested the half until length 256: a warning for the integer table of the same shape.
- **Towers.** Fourth root: points with a full past are sparse, zero defect means periodic, and the 5-cycle is the only two-sided orbit below $10^{10}$ (C54). Square root: a rate gap between cycles and other orbits (H), a sharp count of slow starts (F), no infinite orbit yet (C55). Named infinite orbits are proved in cubic members of the family, by a place where both branches expand; in degree two no such place can exist. The square-root inverse is a tent map of Lagarias, Porta and Stolarsky outside the reach of their theorem.
- **Exploration.** A critical complex tower over $\mathbb Z[\tau]$ with dozens of cycles, and a critical quartic system with almost none; the difference proposed is whether the divisor is large at every place (C60). Pairs of paths that can merge return finitely often, with a bound for $3x+1$ (C58). Digit counts in bases of degree 2 are rows of Pascal's triangle (C62).
- **Integers, multiplier 5.** Two conjectures on reciprocal sums along orbits (C56, C57).
- **The steward's proposal:** a reading wave on six statements, then a second live wave ([digest](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-17-int.md) §6).

## 5j. The reading wave (2026-12-29, flow CLDC1/19)

Digest: [pm01 CLDC1/20](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-20-int.md). Seven readers, none of whom took part in what it read; no Fable seat.

- **Nothing that carries the first live wave was disputed.** The duality, the cap, Theorems P and S, B′, Lemmas G and D, the cubic, Theorems H and F, the control's reduction, lemma and seed, and the occupation bound were all accepted, with restrictions recorded in the ledger.
- **Corrections of substance:** the history of a birth is that of the *signed* seed; the proved exponent in the control is $\log_2\tfrac32$; F's consequence concerns sparse slow points and says nothing about returns; Lemma G's degree-two conclusion needs a unit.
- **Added by readers, unread:** a second exact census of the fourth-root tower to $10^{10}$ with the same single cycle; three obstructions to a low peak in the control; the degrees of the near-driftless family that have a certificate (7, 8, 13 to 17, from 19); the occupation bound uniform in the start and in the bias; the two directions of the duality do not feed each other.
- **On seats:** every long-running seat had its own line right and was out of date on the program around it. A new reader found the one misstatement that the authors and a long-running reader had passed over.
- **Models:** Opus 5.6 is refused for this work by the interface; Opus 5.5 was used and decided the hardest step.

## 5k. The second live wave (2026-12-29, 21:13 to 21:56)

First digest, from the groups' closes: [pm01 CLDC1/23](../integer-admissibility/coordination/rounds/pm01/2026-12-29-pm01-CLDC1-23-int.md). Thirteen seats, four groups and a desk, a fresh member in each group. **Nothing below has an outside reader, and the steward has not read the bodies.**

- **C58 is refuted,** subject to one cited input: for $3x+1$ the expected number of equal-weight reversals from displacement 1 is above 1 (certificate reproduced by three seats' programs and by the steward), though the partial sums to length 26 reach only $0.19$. The count is below 1 at the bias of C43 and above 1 at the fair one.
- **Towers:** visits of one orbit to a band come in clusters; lags of intermediate length are excluded; the number of clusters is the open step.
- **Digits:** the signed duality adopted; tying births on one unit leads back to the powers of 3 (C65); C52 through depth 72; in the control the rank condition is free in the limit and seeds reach $0.4493$.
- **Other rings:** a quantitative gap between the two critical quartic orders; the complex tower keeps gaining cycles; no support for C61.
- **Method:** every fresh member changed something; each group named three statements for outside reading; the desk did not return.

## 5l. The reading wave on the twelve statements (2026-12-31, flow CLDC1/27)

Digest: [pm01 CLDC1/28](../integer-admissibility/coordination/rounds/pm01/2026-12-31-pm01-CLDC1-28-int.md). Nine readers, three of them new GPT seats; the first wave in the new repository. **Nothing that a later step rests on was disputed.**

- **C58 is refuted without a qualifier.** An outside reader's own program gives the certificate's integers to the unit, and the merging of two paths almost surely, proved in the repository, was accepted by two readers.
- **C52** has two programs of two systems through depth 72; a window with a poor half has at least $0.789B$ hits at every depth to 78 (C71).
- **Towers:** the cluster statements, the two-sided window bound and the delayed union are accepted by two readers. The exceptional set of the cluster statements is most of each band at every computable size. Two tests on the number of clusters, a logarithm apart (unread).
- **Other rings:** the two laws of confinement and Proposition R accepted. New and unread: the gap $p-2$ above the minimal total in the control (confirmed exhaustively at length 32 by the steward), and a criterion for which orders carry a critical multiplier.
- **Method:** the new seats did as well as any; every long-running seat had lost something about the program around it; the public-record rule held in every commit.

## 5m. The third live wave (2026-12-31 to 2027-01-01, flow CLDC1/31)

Digest: [pm01 CLDC1/32](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-32-int.md). Four groups, a desk, one outside reader; fourteen of fourteen returned. Nothing here is reviewed; a reading wave (flow CLDC1/33) follows.

- **The digit law** of the steward's notes CLDC1/29 and CLDC1/30 split in three. For a random integer it is a theorem, character by character, and false as a bound for mixtures. For one orbit at a uniform phase the second moments, a Gaussian limit and the independence of fixed patterns are proved on two outside theorems. Pointwise in the seed it fails, at the seeds 2-adically close to rationals of small height: the poorest window is that of $\pm1$, the richest that of $\pm\tfrac17$, and every window has at most two thirds of its cells changed.
- **A reduction:** if the seed 1 is always poorest (C74), C63 and C45 follow from C65.
- **Pairs:** $1.168776<E_{+1}N_-<1.196025$; a cusp in the bias at the fair law.
- **Critical orders:** the confinement proportion is the same in every critical quartic order; every critical quartic other than the two towers is opposed; $\mathbb Z[\tau]$ is the only critical quadratic ring.
- **Towers:** no step on the number of clusters by counting; a window theorem with bounded error; conjecture C77.
- **Method:** a fresh Claude seat did as well as the long-running ones on a new object. The public-record rule held.

## 5n. The reading wave of flow CLDC1/33 (2027-01-01)

[Digest](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-35-int.md). Eleven of eleven.

- **Refuted:** C75 as stated, at 63 and 64 digits, by a change of phase inside the orbit of $1/7$ (GROVE2; the steward's arithmetic agrees).
- **Standing, and re-read:** C74 is a statement about the phases of one periodic orbit; no other minimiser through 64 digits by one search.
- **Accepted from outside:** the digit law for a random integer; the results at a uniform phase, with their outside inputs; the interval for the constant of the pairs, on two programs, and its cusp; the named statements on critical orders and towers.
- **New, the steward's, unread:** the sum at the determinant has loud notes at fractions of denominator $2^i3^j$ and a body of fair mean square (digest §3). With the tree ([CLDC1/34](../integer-admissibility/coordination/rounds/pm01/2027-01-01-pm01-CLDC1-34-int.md) §5) it is the object of the next live wave.
- **Method:** the reading is light from now (note 14 of [live collaboration](live-collaboration.md)).

## 6. Proposals by the steward

An independent review, [GCR1/01](../integer-admissibility/coordination/rounds/pm01/2026-12-18-pm01-GCR1-01-rev.md) of 2026-12-18, read the program map, the six round setups and the conjecture ledger, and corrected statements in each. Its own arguments (a compact description of native chains inside a level; exact baselines for Mahler's problem and for collisions; a digit-change identity; an exactly critical system with carries) are **candidates, checked in part by the steward's programs and not yet reviewed by a seat**.

- The thesis and five directions of the [program map](program-map.md).
- The D3 frame: [AS01 CLDC1/01](../integer-admissibility/coordination/rounds/as01/2026-12-15-as01-CLDC1-01-prop.md). Two identities in its §2 were checked by program for words of length at most 12. Its two suggestions, "a cycle is a lossless loop" and "few and deep against many and shallow", are untested.
- TS01, a sketch of an automated termination search: [TS01 CLDC1/02](../integer-admissibility/coordination/rounds/ts01/2026-12-14-ts01-CLDC1-02-prop.md). Its facts about Yolcu–Aaronson–Heule were checked against the paper's first 100,000 characters.

## 7. Change log

- 2026-12-16. Created from the steward's digests.
- 2026-12-16, later. §4 (wave 2) and §5 filled from a pre-digest reading; formal digests still owed.
- 2026-12-18. Headings reconciled with the content; the independent review recorded in §6.
- 2026-12-17. OO01 wave 3 and CY01 wave 2 added.
- 2026-12-16, 08:30. Both digests posted; §§4–5 brought into line with them, with ONEGA1's third reading and certificate classes added.
- 2026-12-19. §5a added after three digests, with the prior-art verdicts of PA01 against earlier rows.
- 2026-12-23. §5b added.
- 2026-12-23, 23:45. §5a: seven rows corrected from the audit in CRANE1/01 §9 (A2, A3, A7 to A11). Two of them had come to state the opposite of an accepted review.
- 2026-12-26. §5c added.
- 2026-12-27. §5d added after the three outside reviews: one proposition, one identity, seven corrections to §5c, four items found in print.
- 2026-12-27, 19:06. §5e added: FM01 wave 1 and BI01 wave 4 (first part).
- 2026-12-27, 22:02. Audit rows B5 and B8 applied; §5f added from the evening's five digests.
- 2026-12-29, 12:36. §5i added: the first live wave.
- 2026-12-29, 19:09. §5j added: the reading wave.
- 2026-12-29, 22:13. §5k added: the second live wave, first digest.
- 2026-12-31, 22:34. §5l added: the reading wave on the twelve statements.
- 2027-01-01, 18:47. §5m added: the third live wave.
