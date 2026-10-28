# IA temporal information and distinguished integer attainment
2026-10-28 supplement: [IAIJ-R1–R4](IA-integer-joining-results.md) integrate RP03 ordered integer pieces, restricted genuine joining and selected-word nonjoining; [adoption](../coordination/rounds/rp03/2026-10-28-rp03-CPR1-01-int.md). Earlier statements remain unchanged.
2026-10-14 closure supplement: IATI-R7; [adoption and exact review boundaries](../coordination/rounds/cr14/2026-10-14-cr14-CPR1-17-int.md). Earlier result identities and domains remain.
2026-10-19 supplement: [reviewed CR15/FR05/RP02 adoption](../coordination/rounds/cr15/2026-10-19-cr15-CPR1-11-int.md). Earlier statements and source domains are preserved.


Date:2026-10-12. Status: adopted, independently reviewed analytic result groups IATI-R1–R6.

This file follows [results-file-standard.md](../../results-file-standard.md).
The result groups consolidate the independently source-reviewed RP01 mathematics
selected in DENALI01/31 and independently assembled-join reviewed by HERON14/21.
Source-native lemma labels below are legacy aliases within the named group.
All full-D, primitive, coprime and row-family qualifications are retained.


The2026-10-12 extension is adopted in [CPR1/13](../coordination/rounds/cr14/2026-10-12-cr14-CPR1-13-int.md), including independent changed-export review and exact source identities.

## Common Result Context

Fix integers $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$,
and one original maximum-root legal bridge $L_0=L_u=0$, $L_t\ge0$,
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$,
$g_t=a_t+L_t-L_{t+1}\ge0$. Its physical parity word is
$w(L)=\prod_t1\,0^{g_t}$; all Hamming comparisons use its original alignment.
Write $M=\max L_t$ and $\Lambda=2^n/3^u$.

Imported [IA-R1.7](ia-canonical-results.md#ia-r17--cyclic-obstruction-and-canonical-carry-class)
supplies a positive integer orbit only under the distinguished condition
$D\mid\rho(L)$. Coprimality gives a primitive word. Without that condition,
legal word/rational data supply no integer phase-cylinder injectivity.
Imported IA-R2.0/27/28/36 supply the original Green/lift bounds and the finite
mechanical cap $m_{\rm mech}<0.211n^{14.3}$; the eventual Wu–Wang refinement
below never replaces that finite bound with an unevaluated numerical onset.
Source definitions repeated inside proofs refine this common context.

<a id="iati-r1"></a>

## IATI-R1 — Temporal edits and local integer-cylinder capacity

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 1. Exact word-edit complexity bound on one canonical legal bridge

Fix $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$, and one legal maximum-root bridge $L$ with

```math
L_0=L_u=0,\quad L_t\ge0,\quad
g_t=a_t+L_t-L_{t+1}\ge0,\qquad
a_t=\left\lfloor\frac{(t+1)z}{u}\right\rfloor-\left\lfloor\frac{tz}{u}\right\rfloor.
```

Write $M=\max L_t$ and define its **total temporal height variation**

```math
V(L):=\sum_{t=0}^{u-1}|L_{t+1}-L_t|
=2\sum_t(L_{t+1}-L_t)_+.
\tag{IATI-R1.E05.1}
```

For a cyclic binary word $w$ of length $n$, let $p_w(b)$ count its *distinct* length-$b$ cyclic binary factors at all $n$ start positions.

The rooted mechanical word has odd physical positions

```math
j_t^{\rm mech}=t+\lfloor tz/u\rfloor=\lfloor tn/u\rfloor,
```

and hence is the upper mechanical coding

```math
w^{\rm mech}_j
=\left\lceil\frac{(j+1)u}{n}\right\rceil-
 \left\lceil\frac{ju}{n}\right\rceil,\quad j\pmod n.
\tag{IATI-R1.E05.2}
```

As an intercept on the circle varies, a length-$b$ coding changes only at the $b$ rotation-cut thresholds; therefore the classical elementary balanced-word bound holds:

```math
p_{w^{\rm mech}}(b)\le b+1.
\tag{IATI-R1.E05.3}
```

For clarity, this bound can be proved directly by identifying a length-$b$ word with the $b$ successive differences of the ceilings $\lceil\theta+i u/n\rceil$; the $b$ threshold points partition one intercept period into at most $b+1$ word classes. No infinite irrational Sturmian theorem or unproved prime assumption is needed.

**EIGER-W1 (edited-mechanical cyclic factor bound):**

```math
\boxed{\quad p_{w(L)}(b)\le (V(L)+1)b+1
\qquad (b\ge1).\quad}
\tag{IATI-R1.E05.4}
```


**Proof.** Both words are given by their original identical *odd-step order*:

```math
w^{\rm mech}=\prod_{t=0}^{u-1}1\,0^{a_t},
\qquad
w(L)=\prod_{t=0}^{u-1}1\,0^{g_t}.
\tag{IATI-R1.E05.5}
```

One obtains the second cyclic word from the first solely by inserting or deleting $|g_t-a_t|=|L_t-L_{t+1}|$ zero characters in the $t$th gap, with the same order of the $u$ one-characters. Total number of single-letter edits is $V(L)$. Under a single insertion or deletion, every new length-$b$ factor that is not a pre-existing factor must cross the edited character or the joined cut. There are at most $b$ start positions of such factors on the circle. Thus one edit increases factor complexity by at most $b$, and iteration with (IATI-R1.E05.3) proves (IATI-R1.E05.4). This is a one-word, same-root **combinatorial relaxation**; it assumes neither zero-target admission nor a particular signed Knight coefficient. QED.

The same argument continues to hold when the intermediate cyclic word length changes: the number of b-factor starts affected by a single edit is at most b (if an intermediate length is shorter than b, the number of starts itself is at most b).

### 2. Exact arithmetic-specific phase-address capacity

Write $\varepsilon=n-u\log_2 3>0$ and $\eta=2^{\varepsilon/u}-1>0$. EIGER-G1 in /04 proves uniformly for every positive **rational affine** odd phase

```math
0<x_t<\frac{2^{M+1}}{3\eta}.
```

Every full physical phase lies at an odd entrance or after an odd step and zero or more halvings; its value is bounded by $(3x_t+1)/2$. Therefore on this very same original word

```math
\boxed{\qquad
0<X_j<\frac{2^M}{\eta}+\frac12
\quad\text{at every physical phase }j.
\qquad}
\tag{IATI-R1.E05.6}
```

Choose the explicit nonnegative integer cylinder length

```math
B=B(n,u,L):=
\left\lceil
\log_2\!\left(2+\frac{2^M}{2^{\varepsilon/u}-1}\right)
\right\rceil.
\tag{IATI-R1.E05.7}
```

Then $2^B>\max_jX_j$ even before invoking integrality.

**EIGER-W2 (primitive integer phase-address capacity):** If the *original* $L$ has full-$D$ integer attainment $D\mid\rho(L)$, then

```math
\boxed{\quad
n\le p_{w(L)}(B)\le (V(L)+1)B+1.
\quad}
\tag{IATI-R1.E05.8}
```

Consequently, if $n>(V(L)+1)B+1$, **the original legal word is not full-D integer-admissible**.

**Proof.** By IA-R1.7 the rational profile is an actual positive integer cycle whose physical parity word is $w(L)$. Coprimality makes the length-$n$ word primitive, hence the cycle's $n$ integer phases are pairwise distinct. If two physical phases shared their next $B$ parity symbols, the standard binary-cylinder recurrence would force their starting integers congruent modulo $2^B$ (inductively, each identical next parity divides their difference by two while retaining an odd coefficient). Each integer is strictly between $0$ and $2^B$ by (IATI-R1.E05.6)–(IATI-R1.E05.7), so those two phases would in fact be **equal**, contradicting the least period. Thus all $n$ length-$B$ cyclic factors are distinct and $p_{w(L)}(B)=n$. Apply (IATI-R1.E05.4). QED.

This is **nonautomatic** on the rational legal relaxation: rational phases are not integer cylinder addresses, and near-mechanical words may have few short factors. The full-$D$ distinguished-target gate is essential. It is a same-bridge connector of **integer phase genealogy and bounded temporal height variation**, not a second copy of RBN-R7's endpoint criterion.

### 3. EIGER-W3: full arithmetic nonattainment of the entire dense/nonunit C3 family

Recall EIGER01-C3's original infinite parametric family: for **every odd prime $\ell\ge11$**, set

```math
\alpha=\log_2 3-1,\quad m=\lceil\alpha\ell\rceil,\quad
m r\equiv-2\pmod\ell,\quad 1\le r<\ell.
```

Select odd $u$ from $\{10\ell+r,11\ell+r\}$, put $z=(mu+2)/\ell$, and construct the legal $L$ with temporal plateaux of heights $0$, $1$, $2$ and two permitted rises near $u/3$ and $2u/3$, followed by terminal drop $2\to0$. Its previously established exact properties are:
- $u>10\ell\ge110$, $n>u$, coprime positive $D$, and original primitive legal word;
- $M=2$ and **$V(L)=1+1+2=4$**;
- full support of the *canonical* Knight endpoint polynomial $K=s=u$, with at least $u/6-2$ actual nonunit impulses, each nonzero coefficient of valuation at most one;
- $\varepsilon=(m-\alpha\ell)u/\ell+2/\ell>2/\ell$. No phase integrality was assumed in constructing it.

By (IATI-R1.E05.6), $M=2$, and $2^x-1>x\ln2$ for $x>0$,

```math
\max_jX_j
<\frac4{2^{\varepsilon/u}-1}+\frac12
<\frac{4u}{\varepsilon\ln2}+\frac12
<\frac{2u\ell}{\ln2}+\frac12
<\frac{u^2}{5\ln2}+\frac12
<u^2.
\tag{IATI-R1.E05.9}
```

(The last inequality holds for $u\ge111$, using $\ln2>2/3$.)

Let $b=\lceil2\log_2u\rceil$. Then $2^b\ge u^2>\max_jX_j$ and

```math
p_{w(L)}(b)\le(4+1)b+1=5b+1
\le10\log_2u+6<u<n,
\tag{IATI-R1.E05.10}
```

where the penultimate strict inequality is elementary for all $u\ge111$.

Were any of these C3 words full-$D$ integer-admissible, all $n$ distinct integer cycle phases would have distinct length-$b$ parity factors. But (IATI-R1.E05.10) permits fewer than $n$ such factors. Contradiction. Therefore:

```math
\boxed{\quad
\text{For every odd prime }\ell\ge11,\qquad
D\nmid\rho(L_{\rm C3}).
\quad}
\tag{IATI-R1.E05.11}
```

This is an **exact family-wide nonattainment statement** on the distinguished full modulus, with actual legal, dense/nonunit and positive rational data on one word. It **supersedes** EIGER-G4's weaker excluded sector $\{\alpha\ell\}\le4/5$; the formerly unresolved sector is also excluded by the new structural argument. It does **not** imply that every primitive legal dense/nonunit bridge is excluded, nor that the original Collatz conjecture is settled. Composite and prime $D$ are both permitted conditionally on the given rows; no infinite prime-$D$ supply is used.



### 1. Source-level improvement to EIGER-W2: logarithmic, not quadratic-logarithmic cylinder length

Fix the same original coprime positive row $n=u+z$, $0<z<u$, $D=2^n-3^u>1$, and a displayed maximum-root legal bridge $L_0=L_u=0$, $L_t\in\mathbb Z_{\ge0}$, $g_t=a_t+L_t-L_{t+1}\ge0$. Write

```math
\varepsilon=n-u\log_2 3>0,\quad
\eta=2^{\varepsilon/u}-1>0,\quad
V(L)=\sum_{t=0}^{u-1}|L_{t+1}-L_t|.
```

The $u$ odd-to-odd positive *rational affine* cyclic states, even before integrality, satisfy

```math
2^{g_t+1}x_{t+1}=3x_t+1.
\tag{IATI-R1.E06.1}
```

All indices, including mechanical phases, are the original word's single root and its actual rotations; no independent witness is combined.

For each odd phase $t$, EIGER-G1's exact cyclic Green computation can be kept **locally at the starting height**:

```math
\begin{aligned}
D x_t
&=3^{u-1}\sum_{i=0}^{u-1}
 2^{\varepsilon i/u+
 \{tz/u\}-\{(t+i)z/u\}+L_t-L_{t+i\bmod u}}\\
&< 2^{L_t+1}3^{u-1}
  \sum_{i=0}^{u-1}2^{\varepsilon i/u}.
\end{aligned}
\tag{IATI-R1.E06.2}
```

The key is $L_{t+i}\ge0$; a remote high spike **cannot increase this upper bound** at a low-height starting phase. Since $D=3^u(2^\varepsilon-1)$, the geometric-series identity yields

```math
\boxed{\quad 0<x_t<\frac{2^{L_t+1}}{3\eta}.\quad}
\tag{IATI-R1.E06.3}
```

This is stronger than EIGER-G1's global $M$-bound, for $L_t<M$.

The **strongest applicable existing row bound** is not RBN-R9's weaker $O((\log n)^2)$ Laurent presentation quoted in EIGER01/05. It is the already canonical **IA-R2.36** imported polynomial mechanical bound

```math
m_{\rm mech}(n,u)<0.211\,n^{14.3},
\tag{IATI-R1.E06.4}
```

together with **IA-R2.28**

```math
m_{\rm mech}(n,u)>\frac1{6\eta}.
\tag{IATI-R1.E06.5}
```

Together they give $1/\eta<6m_{\rm mech}<1.266 n^{14.3}$; hence for $L_t\le h$,

```math
0<x_t< 2^{h+2}m_{\rm mech}
<0.844\,2^h n^{14.3}
<2^{b_h},
\quad b_h:=h+\left\lceil14.3\log_2 n\right\rceil.
\tag{IATI-R1.E06.6}
```

Here $h$ is any integer $\ge0$; $b_h$ is a positive integer. This sharpens [the omitted historical EIGER01/05 estimate E05.12](../coordination/rounds/rp01/2026-10-10-rp01-EIGER01-05-work.md#4-optional-asymptotic-temporal-variation-implication-import-dependent), using an **already proved stronger prior**, to a uniform $M+O(\log n)$ cylinder size on *every* positive coprime row, without coefficientwise 3-unit assumptions or any new Diophantine import.

### 2. New selective necessary condition: local low-height parity addresses

For the original reconstructed cyclic parity word $w(L)$, let $p_w(b)$ be the number of distinct cyclic length-$b$ binary factors. EIGER-W1 (EIGER01/05) proves the legal edit/factor envelope

```math
p_w(b)\le (V(L)+1)b+1.
\tag{IATI-R1.E06.7}
```

For completeness, its mechanism is one-word and literal: the mechanical coprime Christoffel word has $p_{\rm mech}(b)\le b+1$, and $w(L)=\prod_t10^{g_t}$ is obtained from $\prod_t10^{a_t}$ by exactly $V=\sum_t|g_t-a_t|$ zero-letter insertions/deletions. A single edit creates at most $b$ new cyclic $b$-factors (and if the intermediate word has length $<b$, it has $<b$ starting positions). This restatement is the **author's internal check**, not an independent semantic review.

**EIGER-W4 (localized low-height integer-cylinder capacity; independently reviewed proof).** Put

```math
N_{\le h}(L):=\#\{0\le t<u:L_t\le h\},\qquad
N_{>h}=u-N_{\le h}.
```

If the **same original legal bridge** has $D\mid\rho(L)$, then

```math
\boxed{\quad
N_{\le h}(L)
\le p_{w(L)}(b_h)
\le(V(L)+1)\left(h+\lceil14.3\log_2 n\rceil\right)+1
\quad\text{for every }h\ge0.
\quad}
\tag{IATI-R1.E06.8}
```

Equivalently, the truly integer-admissible bridge must satisfy

```math
\boxed{\quad
N_{>h}(L)+(V(L)+1)\left(h+\lceil14.3\log_2 n\rceil\right)\ge u-1.
\quad}
\tag{IATI-R1.E06.9}
```


**Proof.** IA-R1.7 identifies $D\mid\rho(L)$ with a *positive integral parity-consistent cyclic orbit*. Coprimality makes the binary word primitive, hence its $u$ actual odd-phase integers $x_t$ are distinct. For $L_t\le h$, (IATI-R1.E06.6) puts $x_t$ strictly in $(0,2^{b_h})$. Two such odd phases with the same next $b_h$ parity symbols would have starting integers congruent modulo $2^{b_h}$ by the ordinary integer parity-cylinder rule; hence they would be **equal**, impossible. Therefore their next $b_h$ cyclic binary blocks are distinct. This gives the first inequality of (IATI-R1.E06.8), and (IATI-R1.E06.7) gives the second. Rearrangement proves (IATI-R1.E06.9). Unlike the legal/rational Green and factor envelopes separately, this assertion uses the genuine distinguished full-$D$ *integer* target and cannot be calibrated on pseudo-orbits as though they were zeros. $\square$

**Positive-cost consequence (source-delimited, not a closing theorem).** Under that same actual integer-target hypothesis, IA-R2.27 gives

```math
\frac{\Delta_{\rm mech}^{\rm root}(L)}
 {\rho_{\rm mech}(n,u)}
\ge
\frac{1-D/2^n}{2u}
\sum_t(1-2^{-L_t}).
```

Since $L_t>h$ contributes at least $1-2^{-(h+1)}$, (IATI-R1.E06.9) implies

```math
\boxed{\quad
\frac{\Delta_{\rm mech}^{\rm root}(L)}
 {\rho_{\rm mech}}
\ge
\frac{1-D/2^n}{2u}
(1-2^{-(h+1)})
\left[u-1-(V+1)b_h\right]_+ .
\quad}
\tag{IATI-R1.E06.10}
```

This is an exact **target-attached lower positive-cost ledger on the same bridge**: small temporal edit budget plus many low-height odd phases forces a contradiction, or forces higher-height occupied sources with a quantified minimum loss. The basin cap IA-R2.42 is separate and only cycle-facing under its imported verified-basin hypotheses; (IATI-R1.E06.10) does **not** uniformly exceed that cap near the critical line. No independent additive charge is made against existing IA-R2 coarea.

### 3. Two existing variable-density legal/rational families now fail the genuine full-D target

**EIGER-W5 (asymptotic, exact-domain nonattainment conditional on the established source constructions).** Along the coprime positive upper-convergent rows used by the source papers, the *variable-density* versions with $N=\lfloor u^{3/4}\rfloor$ of each of the following independently constructed legal bridges are **not full-$D$ integer-admissible for all sufficiently large rows**:

1. **DENALI01/05–07's slow dense/high-depth E2 bridge:** $M\to\infty$ with $M\le\sqrt{\log_2 u}$, spike length $T=O(M)$, plus $N$ protected height-two gadgets supported outside the spike. Therefore

```math
N_{>2}\le T=O(M),\qquad
   V(L)\le2M+4N.
   \tag{IATI-R1.E06.11}
```

2. **FUJI01/06's bounded-local-run BG1 bridge:** high bump maximum $H=2\cdot3^{\lfloor\frac12\log_3d\rfloor}=\Theta(\sqrt d)\le O(\sqrt u)$, bump length $U=O(H)$, plus $N$ protected height-two gadgets supported outside the bump. Therefore

```math
N_{>2}\le U=O(H),\qquad
   V(L)\le2H+4N.
   \tag{IATI-R1.E06.12}
```

   This conclusion applies **despite** the FUJI high-bump height potentially being $\Theta(\sqrt u)$: the **local** bound (IATI-R1.E06.8), unlike global EIGER-W2, is insensitive to remote high sources.

**Proof.** Both source constructions already prove actual original-root legality, source support disjointness and the specified protected nonunit boundary impulses; no redesign, second witness, or numerical extrapolation is used. On their variable-density branches, $N=\lfloor u^{3/4}\rfloor$, $n\sim(\log_2 3)u$, and the displayed $M$ or $H$ is at most $O(\sqrt u)$. In both cases $V(L)=O(u^{3/4})$ and $N_{>2}=O(\sqrt u)=o(u)$, while $b_2=2+\lceil14.3\log_2 n\rceil=O(\log u)$. Thus

```math
N_{>2}+(V+1)b_2
=O(\sqrt u)+O(u^{3/4}\log u)
=o(u),
```

contradicting the true-zero necessary inequality (IATI-R1.E06.9) for sufficiently large $u$. The row-specific finite first-failing-prefix certificates in DENALI01/08 and FUJI01/06 are distinct prior findings; **this is a uniform eventual exclusion** of the *declared variable-density analytic generators*, without claiming every possible gadget placement or every dense nonunit bridge is excluded. $\square$

The result removes an actual arithmetic-attainment possibility from two previously exhibited **legal/rational** method-class witnesses; their nonzero-phase sharpness remains valid. It does not refute their original claims, which explicitly omitted full-$D$ attainment, and it does not yield a contradiction for **fixed positive gadget density** $N=\lfloor\eta_0u\rfloor$: then $V=O(u)$, making the right side of (IATI-R1.E06.8) too large for a contradiction. Nor does it exclude every sublinear-density bridge without a simultaneous bound on high-height occupation and variation.



### EIGER-W6 — full-D requires LOCAL edit capacity at every low-height interval

Fix $n=u+z,\ 0<z<u,\ \gcd(n,u)=1,\ D=2^n-3^u>1$, a legal maximum-root bridge $L_0=L_u=0$ with nonnegative integer heights, and

```math
a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor,\qquad
g_t=a_t+L_t-L_{t+1}\ge0.
```

Everything below refers to this **one original bridge and word** with cyclically extended temporal indices. Define

```math
\varepsilon=n-u\log_2 3>0,\quad
\vartheta=2^{\varepsilon/u}-1>0,\quad
b_h=\left\lceil\log_2\left(2+\frac{2^h}{\vartheta}\right)\right\rceil.
\tag{IATI-R1.E08.1}
```

For any cyclic consecutive temporal interval $I=[s,s+\ell)$, $1\le\ell\le u$, set

```math
S_I=\sum_{t\in I}(1+g_t),\qquad
v_I=\sum_{t\in I}|g_t-a_t|
=\sum_{t\in I}|L_{t+1}-L_t|.
\tag{IATI-R1.E08.2}
```

Only assume $L_t\le h$ at the **starting** odd phase for each $t\in I$; there is no limit on heights elsewhere in the same bridge.

**Candidate theorem:** If the **actual original full-D target** $D\mid\rho(L)$ holds, then on every such interval

```math
\boxed{S_I\le(v_I+2)b_h.}
\tag{IATI-R1.E08.3}
```

Consequently

```math
v_I\ge \max\left(0,\left\lceil S_I/b_h\right\rceil-2\right)
\ge\max\left(0,\left\lceil |I|/b_h\right\rceil-2\right).
\tag{IATI-R1.E08.4}
```

A single strict inequality $S_I>(v_I+2)b_h$ is thus an exact nonattainment certificate *for that original word*, not a target-blind incompatibility of unrelated predicates.

### Proof

**Original odd Green upper bound:** EIGER01/06, derived by cyclically solving $2^{g_t+1}x_{t+1}=3x_t+1$, gives

```math
0<x_t<\frac{2^{L_t+1}}{3\vartheta}.
\tag{IATI-R1.E08.5}
```

For positive $x_t$, the largest physical state among its odd entrance and the states produced before the next odd entrance is at most its immediate odd image $(3x_t+1)/2$, since subsequent zero steps halve. Thus every original physical phase in the finite substring $10^{g_t}$, for $t\in I$, satisfies

```math
0<X_j<\frac{2^{L_t}}{\vartheta}+\frac12
\le\frac{2^h}{\vartheta}+\frac12<2^{b_h}.
\tag{IATI-R1.E08.6}
```

A remote high spike cannot raise this bound, because the underlying Green sum contains $2^{L_t-L_{t+i}}$ with every remote $L_{t+i}\ge0$.

**Full-D integer-cylinder injectivity:** By IA-R1.7, $D\mid\rho(L)$ means the prescribed positive rational cyclic orbit consists of actual positive integers with the displayed parity word. Coprimality makes the word primitive, so all its physical phase integers are distinct. Two positions inside the displayed interval with identical next $b_h$ parity bits are congruent modulo $2^{b_h}$ by the elementary integer parity-cylinder recurrence. They are both strictly between $0$ and $2^{b_h}$, so they would be equal, impossible. Hence every length-$b_h$ factor **entirely inside the interval** occurs only once among these starts.

**Edit only this finite interval, not the whole circle:** The two finite words

```math
W_I^{\mathrm{mech}}=\prod_{t\in I}10^{a_t},
\qquad
W_I=\prod_{t\in I}10^{g_t}
\tag{IATI-R1.E08.7}
```

retain the same ordered one-characters. $W_I^{\mathrm{mech}}$ is a genuine substring of the rational mechanical word, whose number of distinct length-$b_h$ factors is at most $b_h+1$ (EIGER-W1). Converting it to $W_I$ uses exactly $v_I$ zero-character insertions/deletions. Each insertion creates at most $b_h$ new finite length-$b_h$ factors crossing the inserted character; a deletion creates at most $b_h-1$ crossing its joined cut. Other finite factors already existed. Therefore

```math
p_{\rm finite}(W_I,b_h)\le(v_I+1)b_h+1.
\tag{IATI-R1.E08.8}
```

If $S_I=|W_I|\ge b_h$, there are $S_I-b_h+1$ wholly internal length-$b_h$ windows, all distinct by integer-cylinder injectivity. Hence

```math
S_I-b_h+1\le(v_I+1)b_h+1,
```

which is (IATI-R1.E08.3). If $S_I<b_h$, the assertion is automatic. An interval crossing the cyclic seam is treated by unwrapping the single indexed periodic word; edited intermediate finite words need not themselves represent legal or integral cycles. QED.

**Why this is nonautomatic:** The original positive rational pseudo-orbit meets the Green inequalities but lacks the integer parity-cylinder injectivity. Full distinguished-D integrality is the indispensable added predicate, and its exact witness is preserved through all steps.

### Exact height-local short cylinder and consequences

The proved IA-R2.28 and IA-R2.36 bounds give

```math
\frac1{\vartheta}<6m_{\mathrm{mech}}<1.266n^{14.3}.
\tag{IATI-R1.E08.9}
```

Since $n\ge3$, $2+2^h/\vartheta<2^{h+1}n^{14.3}$, yielding

```math
\boxed{b_h\le h+1+\lceil14.3\log_2 n\rceil.}
\tag{IATI-R1.E08.10}
```

This is **uniform in the global bridge height $M$**. The polynomial mechanical bound is an imported proved prior, not new work.

**EIGER-W7, zero-height gap control:** Put $b_0=\lceil\log_2(2+1/\vartheta)\rceil$. For any **nonzero** integer-admissible bridge, a maximal cyclic run of $R$ consecutive sites with $L_t=0$ contains $R-1$ successive zero-variation gaps. Apply W6 with $h=0$, $v_I=0$ to obtain

```math
\boxed{R\le2b_0+1.}
\tag{IATI-R1.E08.11}
```

This constraint holds regardless of arbitrarily tall peaks elsewhere. For the **identically zero** bridge the whole circle instead gives the separate necessary $n\le2b_0$.

If $S_+=|\{t:L_t>0\}|$ for a nonzero bridge, there are at most $S_+$ zero-runs, whence

```math
S_+\ge \frac{u}{2b_0+2}.
\tag{IATI-R1.E08.12}
```

Its aggregate order $\Omega(u/\log n)$ was **already a corollary** of EIGER01/06 W4 with $V\le2S_+$; do not promote this count as independent novelty. The genuinely new content is the cap on **every individual low-height interval**, independent of edit activity outside that interval.

Existing IA-R2.27 weighted coarea gives a further *nonclosing* same-bridge positive loss floor

```math
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}{\rho_{\mathrm{mech}}}
\ge\frac{1-D/2^n}{2u}\sum_t(1-2^{-L_t})
\ge\frac{1-D/2^n}{8(b_0+1)}.
\tag{IATI-R1.E08.13}
```

This floor is **not** a new independent cost charge over IA-R2.27 or EIGER01/06. Near criticality it is only $O(1/\log n)$ in strength and does not exceed the verified-basin budget uniformly.



<a id="iati-r2"></a>

## IATI-R2 — Same-coordinate Hamming capacity and finite-effective displacement

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 1. BIT1 — exact *same-physical-coordinate* Hamming-factor capacity

Fix $n=u+z,\ 0<z<u,\ \gcd(n,u)=1,\ D=2^n-3^u>1$, and one legal canonical maximum-root bridge $L_0=L_u=0$. Let $w=w(L)$ and $m=w_{\rm mech}$ denote **two length-$n$ physical parity words on the same original physical index circle**, both beginning at the prescribed maximum-root odd phase; do **not** independently reroot either word. Put

```math
E_{\rm bit}(w,m):=\#\{j\in\mathbb Z/n\mathbb Z:w_j\ne m_j\},
\quad
\mathcal O_h:=\{j_t(L):0\le t<u,\ L_t\le h\},
\quad
N_h=|\mathcal O_h|.
\tag{IATI-R2.E12.1}
```

Here $j_t(L)=\lfloor tn/u\rfloor-L_t$ is the original actual physical odd-position map (modulo $n$); the $u$ positions are distinct for a legal word.

Let $h\ge0$ be a **fixed integer height cutoff** and choose the safe ordinary integer cylinder length

```math
b=b_h:=h+\left\lceil 14.3\log_2 n\right\rceil.
\tag{IATI-R2.E12.2}
```

Already canonical IA-R2.28/36 together with the exact original-root cyclic Green bound, source-reviewed in EIGER01/06 and DENALI01/13, show

```math
0<x_t<0.844\,2^{L_t}n^{14.3}<2^{b_h}
\qquad(L_t\le h).
\tag{IATI-R2.E12.3}
```

No bound on the remote global maximum $M=\max L$ is imposed.

**EIGER-BIT1 (necessary bound under genuine distinguished full-$D$ attainment).** If $D\mid\rho(L)$, then for **every** integer $k$ with $0\le k<b$,

```math
\boxed{\qquad
N_h\le
\frac{b\,E_{\rm bit}(w,m)}{k+1}
+(b+1)\sum_{j=0}^{k}\binom bj.
\qquad}
\tag{IATI-R2.E12.4}
```


**Proof.** Under full-$D$ admission, IA-R1.7 gives an actual positive **integer** parity cycle, primitive because $\gcd(n,u)=1$. Its $u$ odd-phase integers are pairwise distinct. For the $N_h$ selected odd phases their magnitudes are $<2^b$ by (IATI-R2.E12.3), so no two have the same forward $b$-bit parity factor: equality of that factor implies congruence of their integer entrances modulo $2^b$ by the standard binary-cylinder map, hence equality of the bounded integers.

For every physical start $i$, write $d_i$ for the Hamming distance between length-$b$ cyclic substrings $w[i:i+b]$ and **the same-index substring** $m[i:i+b]$. Each disagreeing physical bit of the aligned two words appears in exactly $b$ such windows, hence

```math
\sum_{i=0}^{n-1}d_i=b\,E_{\rm bit}(w,m).
\tag{IATI-R2.E12.5}
```

At most $bE_{\rm bit}/(k+1)$ of the selected $N_h$ odd starts can have $d_i>k$. Every remaining selected factor lies within $k$ bit-flips of a length-$b$ factor of the **mechanical** physical word. The canonical coprime mechanical coding has at most $b+1$ distinct length-$b$ cyclic factors (EIGER-W1 mechanical baseline), and a Hamming ball of radius $k$ in $\{0,1\}^b$ has exactly $\sum_{j=0}^{k}\binom bj$ words. Thus there are at most the second term in (IATI-R2.E12.4) distinct available low-error factors. Since **all selected genuine integer odd phases must have distinct factors**, (IATI-R2.E12.4) follows. QED.

This is a proper **target-attached** information inequality: rational affine pseudo-orbits do not imply integer cylinders. The quantity $E_{\rm bit}$ must be measured on the same globally aligned original words; it is **not** asserted equal to or controlled by $V(L)=\sum|L_{t+1}-L_t|$ for an arbitrary bridge. Long temporal displacements can cause many changed physical bits despite small $V$.

### 2. BIT2 — linear physical-bit displacement is necessary when almost all odd phases have low height

Let a sequence of genuine coprime positive integer cycles satisfy $u\to\infty$, $n/u\in(1,2)$, and $N_h=u-o(u)$ for some fixed $h\ge0$. Put $b=h+\lceil14.3\log_2n\rceil$ and $k=\lfloor b/128\rfloor$, so

```math
\frac b{k+1}<128,\quad
\sum_{j=0}^{k}\binom bj\le2^{\,b H_2(1/128)},
\quad
H_2(x)=-x\log_2x-(1-x)\log_2(1-x).
\tag{IATI-R2.E12.6}
```

The elementary entropy estimate

```math
H_2(1/128)\le\frac{\log_2(128e)}{128}
<\frac{8.5}{128},
\qquad
14.3\cdot\frac{8.5}{128}<1
\tag{IATI-R2.E12.7}
```

shows

```math
(b+1)\sum_{j=0}^{k}\binom bj
=O\!\left((\log n)\,n^\beta\right)=o(u)
\quad\text{for some }\beta<1,
\tag{IATI-R2.E12.8}
```

since $n/u$ remains bounded above and below. Thus (IATI-R2.E12.4) forces

```math
u-o(u)<128E_{\rm bit}(w,m)+o(u),
```

and so

```math
\boxed{\qquad
\liminf_{u\to\infty}\frac{E_{\rm bit}(w,m)}u
\ge\frac1{128}.
\qquad}
\tag{IATI-R2.E12.9}
```

This is an **asymptotic conditional** necessary linear Hamming separation for true integer cycles whose *fraction* of odd phases above any fixed cutoff tends to zero. It is not a theorem that every legal bridge has such an extensive low-height set, or that $E_{\rm bit}$ is universally small. It requires the **imported** polynomial mechanical floor bound IA-R2.36, not the coefficientwise-unit RBN-R8 theorem.



<a id="iati-r3"></a>

## IATI-R3 — Eventual Wu–Wang row bound and scoped entropy exclusion

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 1. Precise imported logarithmic-form transfer (EIGER-WW1)

On any positive row $n=u+z$, $0<z<u$, $D=2^n-3^u>1$, define

```math
\mathcal L:=n\ln2-u\ln3>0,\qquad
\varepsilon:=n-u\log_2 3=\mathcal L/\ln2>0,\qquad
\vartheta:=2^{\varepsilon/u}-1=e^{\mathcal L/u}-1.
\tag{IATI-R3.WW.1}
```

Fix $\sigma>0$. Apply Wu–Wang's Theorem 1 to exactly

```math
p=0,\qquad q_1=n,\qquad q_2=-u,\qquad
H=\max(n,u)=n .
```

The theorem is **not merely** a bound for rational approximations to $\ln3$ with $q_1=0$: its *three-integer* linear-independence form explicitly licenses both logarithm coefficients. For all sufficiently large $n$ (depending on $\sigma$),

```math
\boxed{\quad
\mathcal L\ge n^{-4.1163051-\sigma},
\qquad
\vartheta>\frac{\mathcal L}{u}
>n^{-(5.1163051+\sigma)}.
\quad}
\tag{IATI-R3.WW.2}
```

The last strict inequality uses $u<n$ and $e^x-1>x$ for $x>0$. This has no coefficientwise $3$-unit hypothesis, factorization assumption, prime-$D$ supply, or Collatz cycle assumption: it is a **row-level** Diophantine transfer.

Canonical IA-R2.28 already proves $m_{\mathrm{mech}}\le1/(3\vartheta)$, so

```math
\boxed{\quad
m_{\mathrm{mech}}(n,u)<\frac13\,n^{5.1163051+\sigma}
\quad\text{for all sufficiently large positive strip rows}.
\quad}
\tag{IATI-R3.WW.3}
```

This **improves the asymptotic exponent** in canonical IA-R2.36's imported $m_{\rm mech}<0.211n^{14.3}$, but supplies **no explicit finite onset** unless the externally effective $H_0(\sigma)$ is instantiated. The source 14.3 bound remains authoritative with its existing small-row thresholds. This is a new transfer of a known published theorem, not a claim of discovering the irrationality result itself.

The independently verified exact same-word odd-phase Green inequality (EIGER01/06) is

```math
x_t<\frac{2^{L_t+1}}{3\vartheta}.
```

Using (IATI-R3.WW.2), for any fixed height $h$ and $L_t\le h$,

```math
x_t<\frac{2^{h+1}}3\,n^{5.1163051+\sigma}
<2^{b_h(\sigma)},\qquad
b_h(\sigma):=h+\left\lceil(5.1163051+\sigma)\log_2n\right\rceil .
\tag{IATI-R3.WW.4}
```

The factor $2/3<1$ makes the integer exponent safe. This sharpens the bounded-low-height *integer cylinder* from $h+14.3\log_2n+O(1)$ to $h+(5.1163+\sigma)\log_2n+O(1)$ **asymptotically**.

### 2. Stronger physical Hamming separation (EIGER-WW2)

Use exactly the original-root aligned physical parity-bit Hamming distance from EIGER-BIT1:

```math
E_{\rm bit}(L):=\#\{j\in\mathbb Z/n\mathbb Z:w(L)_j\ne w_{\rm mech,j}\}.
```

The already proved elementary BIT1 argument, under **genuine primitive integer attainment** $D\mid\rho(L)$, gives for $N_h=\#\{t:L_t\le h\}$, any safe integer odd-cylinder length $b$, and $0\le k<b$,

```math
\boxed{
N_h\le \frac{b\,E_{\rm bit}(L)}{k+1}
+(b+1)\sum_{j=0}^{k}\binom bj.
}
\tag{IATI-R3.WW.5}
```

Briefly: selected bounded distinct integer odd-phase starts need distinct length-$b$ parity cylinders; every differing physical bit appears in exactly $b$ aligned physical windows, and the rational mechanical word supplies at most $b+1$ base factors. A Hamming radius-$k$ ball in $b$ binary symbols contains exactly the binomial sum. This is **not** a generic inequality with the exact modulus target omitted.

Choose the harmless fixed $\sigma=1/4$ and set

```math
C:=5.3663051,\quad b=h+\lceil C\log_2n\rceil,\quad
k:=\lfloor b/40\rfloor.
```

Then $b/(k+1)<40$. The binary entropy bound is

```math
\sum_{j=0}^{k}\binom bj
\le2^{bH_2(1/40)},\qquad
H_2(1/40)\le \frac{\log_2(40e)}{40}
<\frac7{40},
```

so $CH_2(1/40)<5.37\cdot7/40<1$. For fixed $h$, $b=O(\log n)$, and hence

```math
(b+1)\sum_{j=0}^{k}\binom bj=o(u)
\quad (u\to\infty,\ u<n<2u).
```

Therefore any sequence of original primitive, positive integer cycles with a **fixed** height cutoff $h$ and $N_h=u-o(u)$ must have

```math
u-o(u)<40E_{\rm bit}(L)+o(u),
\quad\text{hence}\quad
\boxed{\liminf_{u\to\infty}\frac{E_{\rm bit}(L)}u\ge\frac1{40}.}
\tag{IATI-R3.WW.6}
```

This is a **necessary linear physical parity-bit divergence** on true integer zero candidates with almost all odd phase heights $\le h$. It does not assert that all genuine cycles satisfy the low-height-majority premise or that Hamming distance equals temporal variation for arbitrary bridges. It improves BIT2's previous $1/128$ threshold using the stronger external theorem.

### 3. Uniformly reject *every fixed density* allowed in FUJI01/08 PFXC1 (EIGER-WW3)

Retain **exactly the same original primitive canonical bridge/root and legal generator** of FUJI01/08 on the infinite upper-convergent rows:

```math
\alpha=\log_2(3/2)\in(1/2,2/3),\qquad
0<\eta<\frac{2\alpha-1}{30},\qquad N=\lfloor\eta u\rfloor .
\tag{IATI-R3.WW.7}
```

The published analytic source proves: (i) a genuinely matching high positive integer *initial* $B+\nu$ parity prefix; (ii) an endpoint-zero early head of $O(\log u)$ temporal width; (iii) a protected late high bump of $O(H)$ temporal width with $H=O(\sqrt u)$; (iv) an arbitrary $N$-element subset of a linearly large compatible set of disjoint two-site height-one/two gadgets, with center offsets $\pm1,\pm2$ forbidden. Every such word is primitively **legal and rational-positive**, has $N=\Theta(u)$ real internal nonunit 3-valuation-one signed Knight coefficients and an additional unbounded-depth high coefficient; no full-$D$ target is presumed.

The exact **physical alignment** proof is in EIGER01/12, E12.11–E12.12. Endpoint-zero head/bump components occupy only $O(\log u+\sqrt u)=o(u)$ actual aligned physical bits. Each isolated gadget replaces an equal-length mechanical substring

```math
10101\,0^{a_t}\longmapsto11100\,0^{a_t},
```

flipping **exactly two physical bits**. Their source conflict graph prevents overlap. Thus, **regardless of which compatible gadget locations are selected**,

```math
E_{\rm bit}(L_S)\le 2N+o(u)=(2\eta+o(1))u,
\qquad
N_2(L_S)=u-o(u).
\tag{IATI-R3.WW.8}
```


If any such sequence were full-$D$ integer-admissible, (IATI-R3.WW.6) at $h=2$ would require $\liminf E_{\rm bit}/u\ge1/40$. But source $\alpha<2/3$ gives

```math
0<\eta<\frac{2\alpha-1}{30}<\frac1{90},
\qquad
2\eta<\frac1{45}<\frac1{40}.
```

Consequently **every permitted fixed positive-density source parameter** satisfies

```math
\boxed{
D\nmid\rho(L_S)
\quad\text{for all sufficiently large source rows,
 uniformly over every allowed }N\text{-element gadget subset }S.
}
\tag{IATI-R3.WW.9}
```

For a completely finite-inequality derivation with no limit-inf shorthand, insert $k=\lfloor b/40\rfloor$ into (IATI-R3.WW.5): its right side is at most $(80\eta+o(1))u+o(u)$. Since $80\eta<80/90<1$ while the left side is $u-o(u)$, all source words are excluded for large $u$.

This is a **nonempty, exponentially large fixed-density legal/rational family** eliminated at its *original distinguished full modulus* even when gadgets are distributed arbitrarily and the first genuine integer root-size cylinder is satisfied. There is **no** claim about rows below the unknown Wu–Wang onset, other legal families, noncoprime layers or arbitrary prime $D$, and no positive integer countercycle.



### 1. A true larger legal high-root completion class beyond the FUJI/08 conservative density choice

Write

```math
\alpha=\log_2(3/2)\in(1/2,2/3),\quad
\lambda=\log_2 3,\quad c_\star:=\frac{2\alpha-1}{11}.
\tag{IATI-R3.E15.1}
```

On the upper-convergent rows of FUJI-PFXC1, keep the **identical** genuine integer-compatible first $B+\nu$ original-root bits, the endpoint-zero early head, and the same disjoint late smooth high bump of height $H=O(\sqrt u)$ and genuine internal growing-$v_3$ impulse. Its candidate height-two gadget centers are the mechanical adjacent-$11$ clock positions; their count before removing $O(B+H)$ protected centers is $2z-u=(2\alpha-1+o(1))u$.

The FUJI source actually proves a **degree-at-most-ten** undirected conflict graph on the surviving centers (offsets $\pm1,\pm2,\pm s,\pm(s\pm1)$). A greedy independent set therefore has at least

```math
|\mathcal I|\ge\frac{2z-u-O(B+H)}{11}
=(c_\star-o(1))u
\tag{IATI-R3.E15.2}
```

compatible centers. The earlier source's fixed choice $\eta<(2\alpha-1)/30$ is **conservative**, not a bound imposed by legality or that graph. For every newly permitted fixed

```math
\boxed{\quad0<\eta<c_\star,\qquad N=\lfloor\eta u\rfloor,\quad}
\tag{IATI-R3.E15.3}
```

one can therefore choose **arbitrarily** any $N$-element subset of such an independent set for all sufficiently large rows; the source's disjoint legal $0\to1\to2\to0$ widgets and protected Knight predecessor/peak geometry remain valid unchanged. Distinct selections give distinct legal primitive maximum-root words with the same high actual-integer *finite parity prefix*, linearly many true $v_3=1$ internal canonical nonunit impulses, and an additional growing-depth protected internal impulse. Their number is $\binom{|\mathcal I|}{N}=\exp(\Omega_\eta(u))$.

The exact inherited positive mechanical loss satisfies

```math
0<\Delta(L_S)/\rho_{\rm mech}
<2\Lambda\,(O(B+H)/u+2N/u)
=4\eta+o(1)<4c_\star+o(1)<1,
```

so the formal positive rational entrance remains $\Omega(u^2)$, and all formal phases remain large via FUJI-A1. The original integer root prefix remains $r=2^{B-1}-1>2^{71}$ eventually. **Full-$D$ and the exact pinned root cost are still omitted**, not achieved merely by increasing the number of gadgets.

All such selections retain **same-index physical Hamming alignment**:

```math
E_{\rm bit}(w(L_S),w_{\rm mech})
=2N+O(B+H)=(2\eta+o(1))u,
\quad
N_2(L_S)=u-o(u).
\tag{IATI-R3.E15.4}
```

The equality up to $O(B+H)$ follows from the isolated equal-length replacement $10101\,0^{a_t}\to11100\,0^{a_t}$ (exactly two bit changes per gadget) and disjoint endpoint-zero head/bump components; see EIGER01/12. It is valid for *all* compatible subsets, without periodic/two-sheet placement assumptions.

### 2. Entropy–row-approximation tradeoff for hypothetical integral attainment

Define binary entropy $H_2(x):=-x\log_2x-(1-x)\log_2(1-x)$ for $0<x<1$, and let

```math
\varepsilon:=n-u\log_2 3\in(0,1/u),\qquad
\vartheta:=2^{\varepsilon/u}-1>0,\qquad
b^*:=\left\lceil\log_2\left(2+\frac4{\vartheta}\right)\right\rceil .
\tag{IATI-R3.E15.5}
```

By the EIGER06/08 local Green bound, $b^*$ is a safe **same-original-odd-phase integer cylinder** length at every height $L_t\le2$, even when a remote source has height $H\to\infty$. The Wu–Wang imported lower bound, if independently confirmed with its printed quantifiers, gives $b^*=O(\log u)$ and

```math
\limsup_{u\to\infty}\frac{b^*}{\log_2 u}\le C_0:=5.1163051
\tag{IATI-R3.E15.6}
```

along any upper-convergent sequence, since for every $\sigma>0$ eventually $b^*\le(5.1163051+\sigma)\log_2n+O(1)$, and $n/u\to\lambda$.

**EIGER-ENT1 (necessary exceptional approximation depth).** Suppose one fixed $\eta\in(0,c_\star)$ admits an infinite sequence of **genuinely full-$D$ integral** words among these same-root legal completions. Then for every fixed $2\eta<\tau<1/2$, the exact BIT1 inequality with $k=\lfloor\tau b^*\rfloor$, and the source counts (IATI-R3.E15.4), imply

```math
\begin{aligned}
u-o(u)
&\le \frac{b^*E_{\rm bit}}{\lfloor\tau b^*\rfloor+1}
 +(b^*+1)\sum_{j\le\lfloor\tau b^*\rfloor}\binom{b^*}{j}\\
&\le(2\eta/\tau+o(1))u
 +(b^*+1)2^{b^*H_2(\tau)}.
\end{aligned}
\tag{IATI-R3.E15.7}
```

As $2\eta/\tau<1$, the last term must be $\Omega_\eta(u)$. Since $b^*=O(\log u)$, this forces

```math
\liminf_{u\to\infty}\frac{b^*}{\log_2u}
\ge \frac1{H_2(\tau)}.
```

Let $\tau\downarrow2\eta$ through fixed values. Therefore

```math
\boxed{\quad
\liminf\frac{b^*}{\log_2u}\ge\frac1{H_2(2\eta)},\qquad
\liminf\frac{\log_2(u/\varepsilon)}{\log_2u}
\ge\frac1{H_2(2\eta)}.
\quad}
\tag{IATI-R3.E15.8}
```

For the second inequality, $\vartheta=(\ln2)\varepsilon/u\,[1+o(1)]$ along the declared upper-convergent rows, so $b^*=\log_2(u/\varepsilon)+O(1)$. Thus any hypothetical integral source sequence requires the **extreme row approximation**

```math
\varepsilon\le u^{\,1-1/H_2(2\eta)+o(1)}.
\tag{IATI-R3.E15.9}
```

This is not a sufficiency theorem: extremely accurate rows may still lack every required integer bridge.

Combine (IATI-R3.E15.6) and (IATI-R3.E15.8). An eventual **uniform full-$D$ exclusion** follows whenever

```math
\boxed{\quad
C_0 H_2(2\eta)<1.
\quad}
\tag{IATI-R3.E15.10}
```

This strengthens the conservative explicit all-original-FUJI range proof in EIGER01/14 and applies to the **broadened** legal class (IATI-R3.E15.3). Crucially, the $\sigma\downarrow0$ argument is asymptotic; there is no claimed finite $H_0$ or prime-$D$ supply.

### 3. The small surviving *method nonactivation* corridor is nonempty

The legal graph capacity is $c_\star=(2\alpha-1)/11$, approximately $0.0154477$. Let $\eta_{\rm ent}\in(0,1/4)$ be the unique solution to

```math
H_2(2\eta_{\rm ent})=1/C_0.
\tag{IATI-R3.E15.11}
```

Continuity and monotonicity of $H_2$ on $(0,1/2)$ establish uniqueness. Elementary numerical interval checks give

```math
0.0151<\eta_{\rm ent}<0.0152<c_\star.
\tag{IATI-R3.E15.12}
```

For example, $\eta=0.0153$ lies in the feasible fixed-density range while $C_0H_2(2\eta)>1$. Thus for each $\eta$ in the **nonempty strict interval**

```math
\boxed{\qquad\eta_{\rm ent}<\eta<c_\star\qquad}
\tag{IATI-R3.E15.13}
```

the source supplies exponentially many genuine **legal, original high-prefix compatible, dense/nonunit rational** completions, and *the existing Wu–Wang worst-case polynomial approximation bound together with the coarse BIT1 union-count no longer implies their eventual exclusion merely from the universal exponents*. Their Hamming density $2\eta$ also exceeds EIGER-WW2's necessary $1/40$, so that simple scalar floor is non-firing.

This does **not** assert these words have sufficient *actual* short-factor diversity on any particular row, meet the pinned required loss, satisfy local EIGER-W6 on all intervals, or solve $Q_L^{\rm K}(\gamma)\equiv0\bmod D$. A stronger row-specific $\varepsilon$ bound, an exact bit-factor census on the **same** selected word, or another analytic source restriction can still reject them. The corridor is a **method-selection boundary** for this particular density/entropy/Diophantine argument, not a theorem that a positive integer Collatz zero survives.



<a id="iati-r4"></a>

## IATI-R4 — Universal support footprint under distinguished integer attainment

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 4. FUJI-SUP1 — universal zero-height overlap ⇒ conditional linear bridge-support floor (new corollary)

Let $S_+=|\{t: L_t>0\}|$. The physical position of the $t$th odd bit in the original canonical legal word is

```math
j_t(L)=\left\lfloor\frac{tn}{u}\right\rfloor-L_t
\quad (0\le t<u),
```

and in the original **same-root** mechanical word it is
$j_t^{\mathrm{mech}}=\lfloor tn/u\rfloor$. If $L_t=0$, the two length-$n$ binary words have a common one-bit at physical position $j_t$. These positions are distinct because legal odd positions increase strictly. Both words have exactly $u$ ones. Therefore, *for every legal bridge, without integer admission*,

```math
\boxed{E_{\mathrm{bit}}(w(L),w_{\mathrm{mech}})
=2(u-\#\{\text{common physical one positions}\})
\le2S_+.}
\tag{IATI-R4.FUJI-SUP.1}
```

This is an **exact same-physical-alignment lemma**. It does *not* identify the Hamming distance with $2S_+$ in general, since shifted odd bits can fortuitously match other mechanical positions.

Suppose additionally $D\mid\rho(L)$ on a **primitive coprime positive integer-cycle candidate**, and take $h=0$ in the independently audited (IATI-R2.E12.4). Then $N_0=u-S_+$, and for any safe odd-root cylinder length $b$ and $0\le k<b$,

```math
u-S_+\le\frac{2bS_+}{k+1}
+(b+1)\sum_{i=0}^k\binom bi.
```

Hence the following **finite, exact necessary support gate** holds:

```math
\boxed{\quad S_+\ge
\frac{u-(b+1)\sum_{i=0}^k\binom bi}
{1+2b/(k+1)}.\quad}
\tag{IATI-R4.FUJI-SUP.2}
```

A nonpositive right side is merely nonselective; no artificial positivity is asserted. Under the explicit canonical polynomial $14.3$ bound, this already gives a conditional asymptotic $S_+/u\ge1/257-o(1)$ using $k=\lfloor b/128\rfloor$; this weaker support corollary is **absorbed by the Wu–Wang refinement** in the asymptotic domain.

For a stronger *still explicit* choice, fix $\sigma=1/100$ in the externally proved Wu–Wang theorem, choose

```math
C=5.1263051,\quad
b=\lceil C\log_2n\rceil,\quad
k=\lfloor 0.03b\rfloor.
```

The elementary entropy value satisfies

```math
H_2(0.03)=0.1943918578\ldots,\qquad
C H_2(0.03)=0.9965119722\ldots<1.
```

As $u<n<2u$, the binomial term in (SUP.2) is $O(\log n\,n^{0.996512})=o(u)$, while $b/(k+1)<1/0.03$. Consequently **every hypothetical sequence** of primitive coprime positive integer cycles with $u\to\infty$, if any exists, satisfies

```math
\boxed{\quad
\liminf_{u\to\infty}\frac{S_+}{u}\ge
\frac{0.03}{2+0.03}=\frac3{203}\approx0.0147783251.\quad}
\tag{IATI-R4.FUJI-SUP.3}
```

There is **no assumption** that most heights are bounded: if many sites exceed zero they are themselves counted by $S_+$; otherwise BIT1 enforces factor diversity/Hamming support from the zero-height sites. This is a nonautomatic necessary footprint, but not all-row cycle exclusion.

Finally CRF-R3/IA-R2.11's positive weights yield, on the *same* nonzero bridge,

```math
\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}
{\rho_{\mathrm{mech}}}
>\frac{S_+}{4u\Lambda},
\qquad\Lambda=2^n/3^u.
\tag{IATI-R4.FUJI-SUP.4}
```

Thus on any such hypothetical sequence additionally satisfying $\Lambda\to1^+$ (e.g. upper-convergent rows),

```math
\boxed{\liminf\frac{\Delta_{\mathrm{mech}}^{\mathrm{root}}(L)}
{\rho_{\mathrm{mech}}}\ge\frac3{812}\approx0.0036945813.}
\tag{IATI-R4.FUJI-SUP.5}
```

For bounded but nonunit $\Lambda$, divide the lower constant by $\limsup\Lambda$. These are **positive cost consequences** of the source weighted loss and BIT factor occupancy, not a contradiction with the nearcritical verified-basin *upper* allowance, which tends toward one. FUJI-SUP1 is independently accepted in DENALI01/30 and the HERON14/21 assembled review; its stated full-D and eventual qualifications remain required.



<a id="iati-r5"></a>

## IATI-R5 — Distinct temporal-sheet and rank-parity-sheet method limits

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 1. General finite-sheet legal family and observation budget

Fix a coprime positive row

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad
D=2^n-3^u>1.
```

Write $r_t=[tz]_u$, $\sigma_t=t\bmod s$, with integer $s\ge1$ **dividing $u$** so that the sheet label is cyclic. Let $R(x)=x+z/u\pmod1$ on the unit circle. For each $\sigma\in\mathbb Z/s\mathbb Z$, let $H_\sigma:\mathbb R/\mathbb Z\to\mathbb Z_{\ge0}$ be a **right-continuous, half-open step function** with at most $J$ distinct circle jump points, and values at most $M$. Assume the actual original height bridge is

```math
L_t=H_{\sigma_t}(r_t/u),\quad 0\le t<u,\quad
L_u=L_0=0,
\tag{IATI-R5.DNI-FS.1}
```

and is **legal maximum-rooted**:
$L_0=0,\ L_t\ge0,\ g_t=a_t+L_t-L_{t+1}\ge0$, with
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$.
No arbitrary polynomial is substituted for this original primitive binary word. The sheet count $s$, breakpoints per sheet $J$, and maximum height $M$ are source-defined and may depend on $u$.

**Terminological guard:** The step-function representation is a **method class**, not a theorem saying every legal bridge has bounded $s,J$. Any legal word can be trivially encoded with sufficiently many intervals; a gain requires independently small $s,J$, not a post hoc reconstruction.

### 2. DNI-FS1 — odd-root factor complexity within the declared class

Define the clock indicator

```math
a(x)=\mathbf1_{[(u-z)/u,\,1)}(x).
```

For each sheet put

```math
G_\sigma(x)=a(x)+H_\sigma(x)-H_{\sigma+1}(R x).
\tag{IATI-R5.DNI-FS.2}
```

At the actual original phase $t$, $G_{\sigma_t}(r_t/u)=g_t$, by exact residue rotation and the cyclic sheet condition $s\mid u$.

The function $a$ has at most **two** circular jump points, and each $H_\sigma$ and $H_{\sigma+1}\circ R$ at most $J$. Therefore $G_\sigma$ has at most

```math
Q:=2+2J
\tag{IATI-R5.DNI-FS.3}
```

circular jump points. For fixed starting sheet $\sigma$, the vector

```math
\big(G_\sigma(x),G_{\sigma+1}(Rx),\ldots,
G_{\sigma+b-1}(R^{b-1}x)\big)
```

has at most $Qb$ breakpoints as $x$ varies. Right-continuity/half-open endpoint convention prevents isolated extra values at a breakpoint, so the vector realizes at most $Qb+1$ distinct patterns per sheet.

Every physical parity factor of length $b$ beginning at an **odd-root phase** is determined by its first $b$ odd-to-odd gap values: each block $1\,0^{g_t}$ has physical length at least one. Summing over the $s$ possible starting sheets yields

```math
\boxed{\quad
p_{w(L)}^{\rm odd}(b)\le s\big[(2+2J)b+1\big]
\quad\text{for all integers }b\ge1 .
\quad}
\tag{IATI-R5.DNI-FS.4}
```

This holds on the legal/rational word before integer admission. It is **strictly more selective on bounded-breakpoint sheets** than EIGER-W1's $p_w(b)\le(V+1)b+1$ if $V$ is macroscopic but $s,J$ small.

### 3. DNI-FS2 — same-original-root full-D integer occupancy

Assume the true distinguished target $D\mid\rho(L)$. The original word then gives a positive **integer** periodic orbit, by canonical IA-R1.7. Since $\gcd(n,u)=1$, its parity word is primitive; all its $u$ odd states $x_t$ are distinct.

The stronger already-canonical mechanical bound $m_{\rm mech}<0.211n^{14.3}$ (IA-R2.36), combined with IA-R2.28 and EIGER01/06's original-odd-phase positive Green estimate, gives

```math
0<x_t<0.844\,2^{L_t}n^{14.3}
\le0.844\,2^{M}n^{14.3}
<2^{b_M},\qquad
b_M:=M+\lceil14.3\log_2 n\rceil.
\tag{IATI-R5.DNI-FS.5}
```

For any two genuine positive integer odd states sharing the next $b_M$ parity bits, the binary cylinder forces congruence modulo $2^{b_M}$; their common positive strict range forces equality, contrary to primitivity. Thus the $u$ odd-phase $b_M$-factors must be distinct. Combining this target-sensitive injectivity with (IATI-R5.DNI-FS.4) gives the exact necessary tradeoff

```math
\boxed{
u\ \le\
s\big[(2+2J)(M+\lceil14.3\log_2 n\rceil)+1\big].
}
\tag{IATI-R5.DNI-FS.6}
```

Equivalently, a genuine integer cycle **in this representational class** must have

```math
\boxed{
M\ge
\frac{u/s-1}{2+2J}
-\lceil14.3\log_2 n\rceil.
}
\tag{IATI-R5.DNI-FS.7}
```


**Consequence:** For any hypothetical sequence with $u\to\infty$,

```math
s(1+J)(M+\log n)=o(u)
\ \Longrightarrow\
\text{eventual full-D integer nonattainment of that sequence}.
\tag{IATI-R5.DNI-FS.8}
```

In particular a *fixed* number of sheets and circular discontinuities forces $M=\Omega(u)$ for full-D integer admission. If additionally $M$ stays fixed or $o(u)$, those families are excluded eventually. This is a **typed theorem about low symbolic complexity**; it is not a universal reconstruction or proof-length lower bound.

### 4. Physical-cost interface: macroscopic height is not free

On the *same* legal bridge, ordinary ascent legality forces a backward staircase beneath any maximum-height $M$ peak, and positivity of the exact rooted Green weights gives (the already derived DNI-L1 single-peak/IA-R2 coarea specialization)

```math
\frac{\Delta_{\rm mech}^{\rm root}(L)}
{\rho_{\rm mech}(n,u)}
>
\frac{M-1+2^{-M}}{2u\Lambda},
\qquad
\Lambda=2^n/3^u,\quad M\ge1.
\tag{IATI-R5.DNI-FS.9}
```

Combining with (IATI-R5.DNI-FS.7) yields a **genuine same-word information/positive-cost resource tradeoff**: low sheet/breakpoint complexity at actual full-D target forces linear height and an explicit nonzero fractional rooted cost when $s,J$ are bounded and $\Lambda$ is bounded.

Neither the height bound nor this positive cost is known to exceed the verified-basin physical upper allowance uniformly. The implication is a **nonclosing necessary constraint**, not a Collatz cycle proof. It does not assume the Knight boundary is coefficientwise a 3-adic unit; dense/nonunit impulses may be present or absent depending on the actual $H_\sigma$.

### 5. Strict specialization to the two-sheet nonunit family

For [DENALI01/14](../coordination/rounds/rp01/2026-10-12-rp01-DENALI01-14-work.md), $s=2$, each of the two nonnegative height functions has exactly two interval boundaries ($J=2$), $M=2$, $\Lambda<4$, and a positive density $2z/u-1$ of *genuine* internal canonical nonunit coefficients. The general bound becomes

```math
u\le2[6(2+\lceil14.3\log_2n\rceil)+1]
=12(2+\lceil14.3\log_2n\rceil)+2,
```

exactly DNI-TS.15. The explicit $u\ge4096$ proof in /14 establishes nonattainment on every such large prime-indexed row, while all eight preregistered smaller samples also had nonzero full-D residues.

Unlike EIGER01-C3, $V(L)=\Theta(u)$, so old total-edit factor capacity is ineffective. Unlike EIGER01/06 W5, the number of nonunit coefficients is **fixed-positive-density**, not sublinear. The improvement is not additional arbitrary coefficients; it is a reusable bound on **symbolic diversity of the actual integer phase addresses**.



### 1. EIGER-RS1 — two-state *rank parity* skew rotation and factor capacity

Fix a coprime row $n=u+z,\ 0<z<u$, and arbitrary actual rank-height data $H(r)=L_{\pi(r)}$ for $0\le r<u$. Put

```math
\alpha=z/u,\quad r_t=[tz]_u,\quad x_t=r_t/u\in[0,1),\quad
\sigma_t=r_t\bmod2.
```

Suppose **there exist two right-continuous half-open step functions**
$\mathcal H_0,\mathcal H_1:[0,1)\to\mathbb Z_{\ge0}$, with a union of at most $J$ distinct step endpoints on the circle, such that on every actual lattice residue

```math
\boxed{H(r)=\mathcal H_{r\bmod2}(r/u).}
\tag{IATI-R5.ERS.1}
```

Crucially the sheet is **rank parity, not necessarily temporal parity**. Let $p_w^{\rm odd}(b)$ denote the number of distinct cyclic length-$b$ *physical parity* factors starting at odd-root phases of the original word $w=\prod_t10^{g_t}$.

**EIGER-RS1:** The original binary word has the exact necessary *symbolic observation* bound

```math
\boxed{
p_w^{\rm odd}(b)\le
2\big[(b+1)(J+2)+1\big]\qquad(b\ge1).
}
\tag{IATI-R5.ERS.2}
```

No integer/full-D admission is assumed here; the bound is on the legal/rational symbolic language of this *one original word*.

**Proof.** Fix an arbitrary starting rank residue $r$, let $x=r/u$, $\sigma=r\bmod2$, and iterate $j$ steps in the mechanical odd-phase rank order. For the real-variable extension $x\in[0,1)$, put

```math
q_j(x)=\lfloor x+j\alpha\rfloor,\qquad
x_j(x)=\{x+j\alpha\},\qquad
\sigma_j(x)=\sigma+jz-uq_j(x)\pmod2.
\tag{IATI-R5.ERS.3}
```

On actual lattice values these are *exactly*

```math
r_{t+j}=[r+jz]_u,\quad
x_j=r_{t+j}/u,\quad
\sigma_j=r_{t+j}\bmod2
```

because $r+jz-u\lfloor(r+jz)/u\rfloor$ is the canonical rank. The source mechanical increment is

```math
a_j(x)=q_{j+1}(x)-q_j(x)
=\mathbf1_{\{x_j(x)\ge1-\alpha\}},
```

and its **actual reconstructed gap** is

```math
g_j(x)=a_j(x)+
\mathcal H_{\sigma_j(x)}(x_j(x))-
\mathcal H_{\sigma_{j+1}(x)}(x_{j+1}(x)).
\tag{IATI-R5.ERS.4}
```

For fixed starting sheet $\sigma$, as $x\in[0,1)$ varies, the finite vector $(g_0(x),\ldots,g_{b-1}(x))$ can change only where (i) some $q_j(x)$, $0\le j\le b$, changes its integer value (at most one cut per $j$), or (ii) some $x_j(x)$, $0\le j\le b$, crosses one of the $J$ step endpoints of $\mathcal H_0$ or $\mathcal H_1$ (at most one preimage per endpoint per $j$). There are therefore at most $(b+1)(J+1)$ possible cut points; the coarser count $(b+1)(J+2)$ safely includes circle seams and coincident event conventions. Every component uses right-continuous half-open intervals, so an event point takes an adjacent interval value and creates no isolated third symbol vector. Hence at most $(b+1)(J+2)+1$ gap vectors occur per starting sheet; both starting sheets together yield twice that many.

Every length-$b$ **physical parity** factor beginning at an odd one-symbol is determined by its next $b$ odd-to-odd gap symbols: each $10^{g}$ contributes at least one physical bit, and the first $b$ such blocks cover at least $b$ bits. Thus the odd-root physical factor count is bounded by twice the gap-vector count, proving (IATI-R5.ERS.2). The formula is valid **also for odd $u$**: the parity cocycle $\sigma_j=\sigma+jz-uq_j\bmod2$ accounts for wrap; the unguarded replacement $\sigma_j=\sigma+j\bmod2$ would be false on those rows. $\square$

**Full-D integer corollary (IATI-R5.ERS.5).** Suppose additionally the original legal bridge is positive and truly integral $D=2^n-3^u>1,\ D\mid\rho(L)$, with $\gcd(n,u)=1$ so its $u$ odd phase integers are pairwise distinct. Its maximum height is $M$. IA-R2.28/36 plus the locally weighted Green bound give $0<x_t<2^{b_M}$ for all odd phases with

```math
b_M=M+\lceil14.3\log_2 n\rceil.
```

Identical length-$b_M$ parity factors would force congruence, then equality, of two distinct positive odd integers below $2^{b_M}$. Thus $u\le p_w^{\rm odd}(b_M)$. Combining with (IATI-R5.ERS.2),

```math
\boxed{\quad
u\le 2\big[(b_M+1)(J+2)+1\big].
\quad}
\tag{IATI-R5.ERS.5}
```

In particular every typed sequence of legal coprime positive bridges with $M=O(\log u)$, $J=O(\log u)$, $n/u\in(1,2)$, and $u\to\infty$ is **eventually NOT full-D admissible**, since the right side is $O((\log u)^2)=o(u)$.

This is not a universal all-bridge reconstruction; for arbitrary heights the step functions might need $J=\Theta(u)$. The imported polynomial mechanical estimate, **not** the external Wu–Wang improvement, is already sufficient.

### 2. EIGER-RS2 — source-specific low symbolic complexity of the entire DENALI22 greedy token path

Use precisely DENALI22's upper-convergent row and rank parameters $C=2z-u,\ m_0=u-z$ and its actual original high-prefix head + disjoint high-depth bump. Let $T_0$ be the **total number of positive temporal sites belonging to those non-gadget components**, with $T_0=O(\log u)$ as in its explicit proposed choice $K=O(\log u),H\le\log u/20$. Let

```math
A=[1,C-1]\cap\mathbb Z\setminus F,\qquad
|F|=f=O(T_0)=O(\log u)
\tag{IATI-R5.ERS.6}
```

be DENALI22's genuinely eligible Knight top ranks after deleting all head/bump collisions and protected Knight neighbors.

The source constructs its **leftmost** and **rightmost** size-$k$ greedy selections of nonconsecutive ranks from $A$, and subsequently a **specific rightmost-token-first sliding path** through further size-$k$ nonconsecutive subsets of $A$. Every intermediate subset $S$ on that *declared path* has the following description:

```math
\boxed{
S=(\text{an initial prefix of left-greedy ranks})
\ \cup\ \{\text{at most one moving rank}\}
\ \cup\ (\text{a terminal suffix of right-greedy ranks}).
}
\tag{IATI-R5.ERS.7}
```

The permitted rank set $A$ has at most $f+1$ contiguous integer components, because removing $f$ ranks splits an interval into at most $f+1$ runs. On each component, leftmost or rightmost greedy nonconsecutive selection occupies **every second rank** of one fixed parity, possibly truncated at one end. Therefore either greedy prefix/suffix has at most $f+2$ rank-parity blocks, and *every* intermediate $S$ has at most $2(f+2)+1=2f+5$ rank-parity blocks (a singleton moving token counts as one).

For selected $r\in S$, the legal gadget contributes height $H_r=2$ on **its top rank** $r$, and height $H_{r+m_0}=1$ on **its predecessor temporal site** (the disjoint middle Knight band), since $1\le r\le C-1$ implies $m_0+1\le r+m_0\le z-1<u$. Thus the gadget-only rank height vector is

```math
H^{\rm gad}(r)
=2\,\mathbf1_{r\in S}
+\mathbf1_{r\in m_0+S}.
\tag{IATI-R5.ERS.8}
```

The union $S\cup(m_0+S)$ occupies at most $2(2f+5)$ **alternating-parity rank blocks**. Each block is represented by a single interval of the corresponding sheet $\mathcal H_{\sigma}$; its two endpoints introduce at most two total discontinuities. The separately disjoint head+bump modifies at most $T_0$ exceptional rank sites, each representable by a single one-cell interval $[r/u,(r+1)/u)$ on its rank-parity sheet, adding at most two endpoints. Accordingly there is an explicit legitimate representation as in (IATI-R5.ERS.1) with

```math
\boxed{J\le 8f+2T_0+24=O(\log u),}
\quad
M=O(\log u).
\tag{IATI-R5.ERS.9}
```

The additive constant safely covers circle seams, initial and terminal truncated greedy components and any singleton. All ranks refer to the **one same actual canonical bridge**, not an arbitrary independent polynomial representative.

Insert (IATI-R5.ERS.9) into full-D necessity (IATI-R5.ERS.5). Any truly integral primitive positive bridge **on this entire path** would obey

```math
u\le 2\big[(M+\lceil14.3\log_2n\rceil+1)
(8f+2T_0+26)+1\big]
=O((\log u)^2),
\tag{IATI-R5.ERS.10}
```

impossible for all sufficiently large rows. Hence:

**EIGER-RS2 (precise uniform family nonattainment):**

```math
\boxed{
\begin{gathered}
\text{For every sufficiently large declared DENALI22 source row}\\
\text{and **every** original legal bridge on its specific greedy}\\
\text{left-to-right same-$k$ rank-token slide path,}\\
D\nmid\rho(L).
\end{gathered}}
\tag{IATI-R5.ERS.11}
```

This is a genuine eventual distinguished full-modulus **nonattainment of the entire cost-mesh witness path**, not a claim that no other $k$-rank set in $A$ attains full D. The source's continuous real cost crossing, strict rank price order, high true-integer *finite* original prefix, actual dense nonunit signed coefficients and protected unbounded-depth impulses all remain as legal/rational properties. None can supply true full-D by themselves; the *additional* integer parity-cylinder factor requirement excludes this **regularly selected** path before a costly modulus check.

For even $u$, this outcome can be obtained more directly from DENALI01/15 DNI-FS's source $s=2\mid u$ with $J=O(\log u)$, so it is an **application/strengthening of scope rather than an entirely new finite-sheet principle**. The explicit skew-sheet proof supplies the missing **odd-$u$** transfer, where DENALI01/15's time-periodic $t\bmod s$ guard is not satisfied for a parity sheet of rank.



<a id="iati-r6"></a>

## IATI-R6 — Legal isolated Knight-rank geometry and ordered positive costs

**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.

**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.


### 1. DNI-RG1: the actual legal gadget graph is a Knight-rank path

Fix $\gcd(u,z)=1$ and $1/2<z/u<2/3$, put $C=2z-u$, $m_0=u-z$, $0<C<m_0$, and $r_t=[tz]_u$. The mechanical clock satisfies

```math
a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor
=\mathbf1_{\{r_t\ge m_0\}}.
```

For every rank $r\in[1,C-1]$ its temporal inverse $t=t(r)=[rz^{-1}]_u$ obeys

```math
r_{t-1}=r+m_0\in[m_0,z-1],\qquad
r_{t-2}=r+u-C\ge m_0 .
\tag{IATI-R6.DRG.1}
```

Hence $a_{t-2}=a_{t-1}=1$, allowing the genuine legal two-site heights $L_{t-1}=1,L_t=2$, zero outside. Conversely every **positive temporal** consecutive-11 center $2\le t<u$ gives such a rank $r_t\in[1,C-1]$. Rank zero is the canonical root, not an eligible gadget top.

Since $3z/u<2$, no three cyclic mechanical increments can all be one. Thus distinct 11 centers differ by at least three cyclic temporal steps: their two-site height supports are **automatically disjoint**. All gadget height-one Knight ranks lie in the disjoint middle band $[m_0,z-1]$, while height-two top ranks lie in $[1,C-1]$. The canonical internal coefficient of a selected top at rank $r$ is

```math
q_r=2^{M-H_r}-2^{M-H_{r-1}}=-3\,2^{M-2},
\quad v_3(q_r)=1
\tag{IATI-R6.DRG.2}
```

provided its Knight predecessor $r-1$ is unoccupied. Another gadget can occupy that predecessor **only** by selecting top rank $r-1$, since all its height-one sites are in the middle band. Protecting both Knight neighbors amounts to forbidding *consecutive selected top ranks*. Therefore:

**DNI-RG1:** Any subset $S\subseteq[1,C-1]$ with no consecutive ranks gives pairwise temporally disjoint, genuine legal height-two gadgets, each with a distinct nonzero internal $v_3=1$ coefficient. Their simultaneous price/cost contributions are exactly additive. The maximum possible unconstrained population is $\lfloor C/2\rfloor+O(1)=(c/2+o(1))u$, where $c=2\log_2(3/2)-1\approx0.169925$, rather than the conservative $c/9$ or $c/11$ greedy graph lower bounds. This simplification applies only to this specific 11-gadget language, not arbitrary legal bridges.

If a separate head or bump has a total of $T_0$ occupied temporal sites, delete every candidate rank whose temporal two-site support, Knight top neighbor or protected high-peak neighbor intersects that source. At most $f=O(T_0)$ ranks are deleted. All remaining no-adjacent-rank subsets retain legality and the displayed canonical nonunit coefficients.

### 2. DNI-RG2: exact cost order and adjacent fine mesh

Put $W=3^{u-1}$, $\varepsilon=n-u\log_2 3$, $\Lambda=2^\varepsilon$. The exact positive mechanical weights have

```math
\omega_t=W\Lambda^{t/u}2^{-r_t/u}.
```

At an eligible center $a_{t-1}=1$, so $\omega_t=(4/3)\omega_{t-1}$. Its **exact rooted positive-loss increment** is

```math
d(r)=\tfrac12\omega_{t(r)-1}+\tfrac34\omega_{t(r)}
=\tfrac98\omega_{t(r)}
=\tfrac98 W\Lambda^{t(r)/u}2^{-r/u}.
\tag{IATI-R6.DRG.3}
```

These are integers because the original bridge and its legal parity numerator are integral polynomial data, although the displayed formula uses fractions.

For **upper convergents** $0<\varepsilon<1/u$ and adjacent eligible ranks $r,r+1$, one has $|t(r+1)-t(r)|<u$, hence

```math
\log_2\frac{d(r+1)}{d(r)}
=\frac{\varepsilon(t(r+1)-t(r))-1}{u}\in(-2/u,0).
```

Consequently

```math
\boxed{
2^{-2/u}<\frac{d(r+1)}{d(r)}<1,\qquad
0<d(r)-d(r+1)<(2\ln2/u)d(r).
}
\tag{IATI-R6.DRG.4}
```

For an increasing rank jump $j$, telescoping gives

```math
d(r)-d(r+j)<\frac{2j\ln2}{u}\,\frac98\Lambda W.
\tag{IATI-R6.DRG.5}
```

This **strict Knight-rank price ordering** is independent of temporal-position gaps, which can be macroscopic under the modular inverse map.




<a id="iati-r7"></a>

## IATI-R7 — Local source-template information and original positive cost

**Status: Proved conditional.** **Bound Result.** Modules A–F retain their separate source grammars; G is a dependent geometry lemma, not an additional integer-selective resource.

**Domain.** one coprime positive determinant row $n=u+z,\ 0<z<u,\gcd(n,u)=1,\ D=2^n-3^u>1$, one original maximum-root endpoint-zero **legal** height bridge $L$ with $a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$, $g_t=a_t+L_t-L_{t+1}\ge0$, original parity word $w(L)=\prod_t 10^{g_t}$, and its *same-root physical* mechanical word $m$. $\rho_{\rm mech}=\sum_t\omega_t,\ \Delta=\rho_{\rm mech}-\rho(L)=\sum_t\omega_t(1-2^{-L_t}),\ \omega_t=3^{u-1}\Lambda^{t/u}2^{-[tz]_u/u},\ \Lambda=2^n/3^u>1$. Original full distinguished $D\mid\rho(L)$ is **required** for an ordinary positive primitive **integer** cycle and parity-cylinder injectivity (IA-R1.7); a legal word, positive rational affine orbit, finite genuine integer parity prefix, near-real cost or nonunit signed coefficient by itself does **not** attain D. RBN-R7 and IA-R3.35–37 remain stronger proved repayment/all-gap inputs, not new R7 discoveries.
**Eventual domain.** the sharper Wu–Wang $\log2,\log3$ three-term theorem imported in adopted IATI-R3 yields an eventually safe cylinder exponent $C_\sigma=5.1163051+\sigma$ for every fixed $\sigma>0$; a convenient $C_0=5.3663051$ is used below. **Its explicit numerical onset $H_0(\sigma)$ is NOT established**, so IATI-R7 asymptotic exclusions are NOT claims about finite calibration rows. The already adopted finite-effective $14.3$ exponent remains available separately.
**Scope.** R7 does **not** assert every hypothetical Collatz cycle has any of these low-height disjoint equal-length physical rewrite grammars. Source opportunity lists must be grounded in actual mechanical clock patterns on the *same* original root; source height, source temporal time, Knight rank and physical start are different coordinates. FR04 incoming54 has **no** demonstrated clock/gap/normalization transfer and contributes zero premise here.


### R7.0 — Shared original-source/cylinder prerequisites (ADOPTED imports, not new promotion)

Adopted IATI-R1 mechanical $p_m(b)\le b+1$, original local odd and physical Green $0<X_j<2^b$ for low starting height $L_t\le h$, actual integer-cylinder injectivity only under full distinguished D and primitivity, IATI-R3 Wu–Wang eventual row bound, and IA-R2 Green loss all enter subsequent proofs. On positive coprime nearcritical upper convergents $0<\varepsilon=n-u\log_2 3<1/u$, $\beta=z/u\to\alpha:=\log_2(3/2)$, $\Lambda\to1$, $W=3^{u-1}$, $\rho_{\rm mech}/(uW)\to A_0=(2\ln2)^{-1}$.

**Exceptional blocks:** Each is an endpoint-zero temporal component, with zero bridge height at both endpoints, positive temporal interior and no selected ordinary rewrite physically crossing its padded interval. If $q$ components contain $S_{\rm exc}$ positive interior sites, telescoping $g_t-a_t=L_t-L_{t+1}$ shows their *same physical endpoints* as the mechanical word. A physical length-$b$ window meeting padded exceptions starts in at most $(1+\beta)S_{\rm exc}+q(b+2w_f+1+\beta)$ positions for rewrite footprint width $w_f$, or the sharper unpadded single-five-source count where proven. For $S_{\rm exc}=o(u),q\log u=o(u),b=O(\log u)$, this is $o(n)$. **Low-height parity injectivity counts only the other actual normal physical/odd starts.**

### IATI-R7.A — Literal single eligible-11 binary five-bit source: original source information and cost

**Bound Result.** **Primary:** [DENALI01/32-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-32-work.md) (DLT.1–12), independent [EIGER01/20-rev](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-20-rev.md) and [FUJI01/16-rev](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-16-rev.md) both **ACCEPT**. At $\tfrac12<\beta=z/u\le\tfrac35$, every ordinary chosen mechanically eligible **11** two-site bridge rise/drop has aligned *five-bit* rewrite $10101\mapsto11100$. Its all-eligible starts in *any* physical $b$-window number at most $\lceil b/8\rceil+8$, even if selected Knight ranks are arbitrarily irregular. Consequently its actual normal factor repertoire is bounded by

```math
F_{11}(b)=(b+9)2^{\lceil b/8\rceil+8}.
\tag{IATI-R7.1}
```

A **true** primitive positive full-D integer orbit within this grammar needs

```math
u\le(1+\beta)S_{\rm exc}+q(b+1+\beta)+F_{11}(b),
\quad b=2+\lceil C_0\log_2n\rceil
\tag{IATI-R7.2}
```

**eventually**, and by already proved positive Green prices (for positive bracket only)

```math
\frac{\Delta}{\rho_{\rm mech}}>
\frac{[u-q(b+1+\beta)-F_{11}(b)]_+}
{4u\Lambda(1+\beta)}.
\tag{IATI-R7.3}
```

Along upper convergents, $q\log u=o(u)$ and $C_0/8<1$ imply the actual hypothetical full-D source $S_{\rm exc}/u\ge(1+\alpha)^{-1}-o(1)$, hence $\liminf\Delta/\rho_{\rm mech}\ge[4(1+\alpha)]^{-1}\approx0.15773$. Thus an exact *same-root* pinned required loss under $0.045$ excludes every such ordinary selected-gadget completion eventually. **Not** a general exclusion of other 10/010 pulses or arbitrary positive legal sources. No template-site count is inferred from rank-sheet parity.

**Derivation.** Mechanical increments have neither consecutive zeros nor three consecutive ones in the stated strip. Eligible 11 centers have disjoint five-bit footprints. Enclosing a physical window in complete mechanical gap blocks bounds its eligible centers by the displayed ceiling plus boundary allowance. A mechanical factor and the chosen binary images determine the normal actual factor, giving F_11. Under full-D attainment, two distinct bounded positive odd states cannot have the same b-bit factor: their common parity cylinder is a single residue modulo 2^b, while both states lie below 2^b. Exceptions remove only the displayed endpoint-zero component allowance. Every exceptional positive site costs more than 3^{u-1}/4, whereas rho_mech is at most u Lambda 3^{u-1}; combining the factor shortage and this same-source loss gives the stated bound. Since C_0/8<1, F_11=o(u), proving the eventual conclusion.

### IATI-R7.B — Full five-choice eligible-110 Shannon/Gibbs source: original source information and cost

**Bound Result.** **Primary:** [EIGER01/21-work](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-21-work.md), independent [DENALI01/38-rev](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-38-rev.md) **ACCEPT**; later [EIGER01/25-int](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-25-int.md) carries a dependent 4.93%-approx source price corollary, not a separate character. At each eligible $110$ clock center, choose **one of five** zero-ended height pairs $(0,0),(1,0),(0,1),(1,1),(1,2)$ giving five distinct 5-bit images and the *same original word's* weighted prices $k_j\omega_t$, $k=(0,3/8,1/2,7/8,9/8)$. Exceptional positive support must satisfy $S_{\rm exc}=o(u),q\log u=o(u)$.

For empirical selected five-symbol distribution $P$ at eligible centers, its **single deterministic cyclic word** has normal factor Shannon entropy $\le\log_2(b+9)+(b+4)p_e H(P)+o(b)$, $p_e\to p_*=(2\alpha-1)/(1+\alpha)<27/250$. Full-D integer phase diversity requires $1\le C_0p_*H(P)+o(1)$. The actual rooted source prices have $k$-weighted mean $\bar k$; normalized $\Delta/\rho_{\rm mech}\ge(\kappa_*+o(1))\bar k$, $\kappa_*=2\ln2(2\alpha-1)2^{-(2\alpha-1)}>1/5$. Gibbs at inverse parameter 4 bounds

```math
H(P)\le\log_2(1+2^{-3/2}+2^{-2}+2^{-7/2}+2^{-9/2})+4\bar k.
\tag{IATI-R7.4}
```

A cost allowance $\Delta/\rho_{\rm mech}\le9/200=0.045$ forces $H(P)<1.7$ and $C_0p_*H(P)<1$, impossible under **true full D** for all sufficiently large source rows. **This five-choice eligible-11 source is not the distinct mechanical 010 opportunity population**; no all10/110 reinterpretation.

**Derivation.** Condition a uniformly chosen normal physical start on its mechanical source factor. That factor fixes eligible source positions; selected five-choice labels determine the actual factor. The entropy chain rule and concavity bound their total by the source frequency times the single original word's empirical label entropy, plus the mechanical/boundary code. Actual integer factor injectivity supplies the opposite logarithmic phase-count bound. The five disjoint-support Green prices give the stated cost mean on this same word. Gibbs' inequality for probabilities proportional to 2^{-4k_j} gives the displayed entropy upper, and the strict constants contradict the required factor diversity at cost at most 9/200. Exception frequency is o(1); no finite onset follows.

### IATI-R7.C — Typed bounded local source and selected-window bound: repaired physical/recognition padding

**Bound Result.** **Primary:** [DENALI01/35-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-35-work.md) DTE1–3 and [DENALI01/37-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-37-work.md) DTE4–5. Independent [EIGER01/23-rev](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-23-rev.md) **ACCEPT CONDITIONAL**, materially **RESTRICTED/CORRECTED** by independent [EIGER01/24-rev](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-24-rev.md).

Each normal rewrite has fixed physical footprint length at most **$w_f$** and possible eligibility/image recognized using at most **$w_r$** *additional external mechanical symbols at each footprint end*. Selected physical footprints are pairwise disjoint and preserve original physical endpoint alignment and length; images per eligible type $j$ number at most $a_j$, including unchanged. Every physical $b$-window meets at most $E_j(b)=\lfloor\delta_jb+A_j\rfloor$ **all eligible** footprints, with uniform source constants. **SAFE amended exact mechanical codebook length $b+2(w_f+w_r)$,** never the old $b+2w_f$ for a source permitting external recognition. Its normal factor count satisfies

```math
F_\mathcal G(b)\le
[b+2(w_f+w_r)+1]\prod_j a_j^{E_j(b)}.
\tag{IATI-R7.5}
```

If the **ACTUAL SAME ORIGINAL WORD** additionally satisfies the independently verified *every-normal-$b$-window* selected-site cap $K_j(b)$ (not implied by global $N_j$), then

```math
F_{\rm sel}(b)\le
[b+2(w_f+w_r)+1]\prod_j
\sum_{\ell=0}^{\min(E_j(b),K_j(b))}
\binom{E_j(b)}{\ell}(a_j-1)^\ell.
\tag{IATI-R7.6}
```

The old exceptional physical-start ledger depends on selected **physical footprints $w_f$**, not $w_r$; safe overpadding by $w_f+w_r$ is allowed but weaker. Under true full D, normal-height $\le h$, and the same exceptional block hypotheses, put $b=h+\lceil C_\sigma\log_2n\rceil$ eventually; then

```math
u\le(1+\beta)S_{\rm exc}+q[b+2w_f+1+\beta]+F_\mathcal G(b)
\tag{IATI-R7.7}
```

or its $F_{\rm sel}$ improvement. Genuine integer information forces weighted exceptional Green mass; when $C_\sigma\sum_j\delta_j\log_2 a_j<1$ (or the verified selected-binomial entropy exponent is $<1/C_\sigma$), with $q\log u=o(u)$, nearcritical true integer sequences must have $S_{\rm exc}/u\ge(1+\alpha)^{-1}-o(1)$ and normalized rooted cost $\ge[4(1+\alpha)]^{-1}$. This is a *method-class sufficient exclusion test*, not universal low entropy of arbitrary legal words. The old literal single-five-bit families use $w_r=0$ or fixed mechanical padding, and their stronger exact A/B expressions are preferred where applicable.

**Derivation.** Extend a physical window by w_f at each end to include every intersecting footprint, then by w_r to decide all eligible images. The balanced mechanical word has at most its extended length plus one such factors. Independently enumerating all eligible choices overcounts the disjoint legal selections, so it is a valid upper. When a separate every-window selected cap is proved, enumeration by selected subsets yields the binomial sum; a global count alone cannot justify that replacement. Endpoint-zero components have the stated mechanical-aligned physical extent by telescoping g_t-a_t. Removing their padded windows, integer-cylinder injectivity bounds the remaining normal phases by the resulting factor repertoire. The positive Green price and the sublinear repertoire give the same exceptional-support and cost implication as A.

### IATI-R7.D — Selected-incidence and global empirical composition: two distinct information lemmas

**Bound Result.** **D1 primary:** [FUJI01/20-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-20-work.md) STI1/STI2; independent [DENALI01/47-rev](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-47-rev.md) and [EIGER01/26-rev](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-26-rev.md) **ACCEPT**. Selected equal-*one-count*, equal-length, physically disjoint, locally mechanically recognizable bounded local patches from original $m$, outside $S_{\rm exc}+qb=o(u)$ exception support. All eligible starts in any physical $b$-window number $\le\delta b+O(1)$, normal actual odd heights bounded $h$. Mechanical balance + preservation of each patch's ones shows any selected footprint occurs in at most $(u/n)b+O(1)$ forward factors rooted at **actual odd** positions. Under true integer full D, scarce-selected-factor $b$-words have at most $O(b)2^{b\delta H_2(\tau/\delta)+o(b)}=o(u)$ possible forms if $C_0\delta H_2(\tau/\delta)<1$. Distinct actual odd integer phases force

```math
\boxed{\liminf N/n\ge\tau.}
\tag{IATI-R7.8}
```

For all mechanical10+11 eligible sources $\delta=3/8,\tau=1/25=.04$; for genuinely disjoint isolated010+110 sources $\delta=.265,\tau=.05$, both strict entropy inequalities verified in original/peer review. The source-fixed selected populations of DENALI36/39 and FUJI17/18 are consequently **eventually full-D nonattaining** even though their legal/rational geometry is valid. No claim above-threshold $N/n$ suffices for D.

**D2 primary:** [DENALI01/40-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-40-work.md) DEC1/DEC2 and [DENALI01/44-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-44-work.md) MIX-DEC, independent [FUJI01/21-rev](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-21-rev.md), [EIGER01/27-rev](../coordination/rounds/rp01/2026-10-13-rp01-EIGER01-27-rev.md) **ACCEPT**. This is a different *all normal physical starts* entropy/Jensen bound that distinguishes actual **global selected counts by template type** without requiring any selected **every-window** cap. In a binary-choice grammar with mechanically recognizable eligible type slots $K_j(b)=\lceil\delta_jb+A_j\rceil$, physical starts $G$ with distinct bounded integer factors $g=|G|$, and actually selected counts $N_j$, full D forces

```math
\boxed{\log_2g\le
\log_2[b+2(w_f+w_r)+1]+
\sum_j K_j(b)\,H_2\!\left(
\min\{\tfrac12,(b+w_f)N_j/[gK_j(b)]\}\right).}
\tag{IATI-R7.9}
```

Do not confuse odd-only D1 sampling, all-physical D2 sampling, or F_R7.C's every-window cap. For selected isolated010/110 $N_{110}/u\le.002+o(1)$, even **unbounded other selected solo count**, exact entropy at $\mu=g/n=.25$ gives $C_0[\delta_{010}+\delta_{110}H_2(.002/[.25(2\alpha-1)])]=0.9874507208\ldots<1$, hence hypothetical full D forces $S_{\rm exc}/u\ge.75-o(1)$. For selected FUJI-MIX $N_{10}/u=.029,N_{11}/u=.018$, at $\mu=5/7$, entropy exponent $0.9976884363\ldots<1$ forces $S_{\rm exc}/u\ge2/7-o(1)$. The same-root rank-ordered positive-cost improvement belongs to **dependent geometry result G** below; do not invent a second charge or double-count overlapping named family exclusions.

**Derivation.** For D1, an equal-one-count selected patch is incident to at most (u/n)b+O(1) actual odd-root forward windows, by mechanical balance and the two cut footprints. Sum this incidence over all selected patches. For each fixed deficient selection threshold, binomial counting with the actual eligible list gives o(u) distinct words at the stated strict entropy exponent. Integer injectivity forces almost all normal odd starts above that threshold; summing their patch incidences yields N/n at least tau in the limit. For D2, use all normal physical starts instead: each selected footprint lies in at most b+w_f windows. Condition on the bounded extended mechanical factor and apply entropy subadditivity to the type bits, then Jensen to their actual mean incidences. This proves the displayed finite entropy inequality. At the stated good-start fractions, its strict exponent is below one, forcing the exceptional positive supports shown; G converts that support on the same bridge into cost.

### IATI-R7.E — Isolated010 plus 110 binary-choice, unrestricted composition Gibbs cost: source-dependent cost

**Bound Result.** **Primary:** [FUJI01/22-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-22-work.md), GEC1, independently [DENALI01/48-rev](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-48-rev.md) **ACCEPT**. Only mechanically **isolated010** pulse $101\mapsto110$ and **110** two-site height-two $10101\mapsto11100$, unchanged or selected at locally recognizable **zero increment** clock source. Eligible temporal populations are $2u-3z$ and $2z-u$, which partition zeros, and their physical frequencies tend to $\delta_0=(2-3\alpha)/(1+\alpha),\delta_1=(2\alpha-1)/(1+\alpha)$. Pairwise selected footprint disjointness and $S_{\rm exc}=o(u),q\log u=o(u)$; *no assumption* on selected fractions $P_0,P_1$.

Original full-D integer cylinder imposes $1\le C_0[\delta_0H_2(P_0)+\delta_1H_2(P_1)]+o(1)$. Actual original source rooted prices have *uniform lower* $d_{010}\ge3W/8+o(W)$, $d_{110}\ge W+o(W)$. Gibbs parameter 3 then gives

```math
\boxed{
\liminf\Delta/\rho_{\rm mech}\ge
\frac{2\ln3}{3}\left[
C_0^{-1}-
\delta_0\log_2(1+2^{-9/8})-
\delta_1\log_2(1+2^{-3})
\right]
=0.061467994827\ldots .
}
\tag{IATI-R7.10}
```

This implies eventual full-D **NONattainment** of any family in *this exact source* with same-word normalized actual loss $\le9/200=.045$. The corrected [DENALI01/39-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-39-work.md) fixed actual populations $(N_{010},N_{110})/u=(.06,.002)$ have the explicit source cost $\limsup\Delta/\rho_{\rm mech}\le(.06+(9/4)(.002))\ln2=0.0645\ln2=0.044707993146\ldots<.045$. This establishes source-uniform family nonattainment **without borrowing another high-seed annulus**. The legal high actual integer *finite prefix* and protected 3-nonunit sources remain source-valid but not integral cycles.

**Derivation.** Mechanical balance fixes the two eligible-source physical frequencies delta_0 and delta_1. Conditional factor entropy is bounded by the sum of their binary entropies; full-D integer injectivity gives the lower information demand. The displayed minimum loss per selected source is 3W/8 and W. Here eligible densities are per n physical starts, so N_selected/u tends to (1+alpha) delta_j P_j. Dividing by rho_mech/(uW) tending to 1/(2 ln 2) gives 2 ln 2 (1+alpha)=2 ln 3 as the coefficient of the weighted selection mean. Applying binary Gibbs with parameter 3 proves the displayed cost floor. The independent fixed-count source upper uses counts per u instead and therefore has coefficient 2 ln 2. These are conversions of one source measure, not two loss budgets.

### IATI-R7.F — Rank-banded Gibbs, broader all mechanical10+11 binary source: rank price and corrected fixed-source application

**Bound Result.** **Primary:** [DENALI01/46-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-46-work.md), DGB1/DGB2, independent [FUJI01/22-rev](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-22-rev.md) **ACCEPT THE CORE**, with one source-family **RESTRICT** corrected in [FUJI01/24-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-24-work.md) and the author’s [DENALI01/51-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-51-work.md). **The fixed-source correction in FUJI01/24 was independently checked and accepted in HERON14/45 and /46; the calculation below is a dependent same-source consequence.** The other parts of the original review remain applicable.

Allow any physically compatible selections at **all** mechanical10 sources (including 110 contexts) and eligible11 height-two sources, normal source heights $\le2$, bounded physical/context recognition, disjoint equal-length selected footprints, $S_{\rm exc}=o(u),q\log u=o(u)$, coprime upper convergents. No selected counts assumed. Mechanical physical odd one position $j_t=\lfloor tn/u\rfloor$ has rotation intercept $\{j_tu/n\}=1-r_t/n$ for $r_t=[tz]_u>0$, root seam $r=0$ separate. A fixed **eight** band partition of actual eligible Knight ranks, and $O(b)$ mechanical physical rotation intercept cuts for all relative positions in a $b$-factor, encode *source type AND rank-price band* with only $O(b)$ cell codewords. Gibbs over the selected/unselected source bits charges original **rank-dependent** rooted prices once. At genuine full D,

```math
1\le\frac{C_0}{1+\alpha}
\big[I_8(4)+4\liminf\Delta/\rho_{\rm mech}\big],
\tag{IATI-R7.11}
```


```math
I_8(4)=\sum_{\ell=1}^8\sum_{j=10,11}
\frac{c_j}8\log_2\big(1+2^{-4k_j(\ell c_j/8)}\big),
\quad c_{10}=1-\alpha,\ c_{11}=2\alpha-1,\quad
k_{10}(x)=\ln2\,2^{-x},\
k_{11}(x)=\frac94\ln2\,2^{-x}.
\tag{IATI-R7.12}
```

Its explicit fixed elementary certificate (8 bands, Gibbs parameter 4) is

```math
I_8(4)=0.111152281581\ldots,\qquad
\boxed{\liminf\Delta/\rho_{\rm mech}\ge
\delta_*:=\tfrac14[(1+\alpha)/C_0-I_8(4)]
=0.046050561176\ldots>0.045.}
\tag{IATI-R7.13}
```

**Broader source, weaker numeric bound than R7.E**; never infer the 6.147% E figure for all mechanical10+11 words.

**FUJI01/24 correction — original DTX39 same-root fixed-source cost:** The earlier [FUJI01/22-rev](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-22-rev.md) wrongly concluded DGB *alone* cannot exclude DENALI39 because it compared $\delta_*$ only to a weak upper $0.128$. FUJI01/24 points out the existing **actual original selected counts** are $N_{010}/u\to.06,N_{110}/u\to.002$, with exact same-source individual prices $d_{010}(t)=\omega_t/2,\ d_{110}(t)=9\omega_t/8$, and same-source exceptional loss $O(\log u/u)$, while $\omega_t\le\Lambda W,\ \rho_{\rm mech}/(uW)\to(2\ln2)^{-1}$. Thus **on that same word, uniformly over all legal compatible placements**

```math
\begin{aligned}
\frac{\Delta}{\rho_{\rm mech}}
&\le
\frac{\Lambda W}{\rho_{\rm mech}}
\left(\frac{N_{010}}2+\frac{9N_{110}}8\right)
+\frac{\Delta_{\rm exc}}{\rho_{\rm mech}},\\
\limsup\frac{\Delta}{\rho_{\rm mech}}
&\le\ln2(.06+\tfrac94 .002)
=0.0645\ln2
=0.044707993146\ldots
<\underbrace{0.046050561176\ldots}_{\delta_*}.
\end{aligned}
\tag{IATI-R7.14}
```

Therefore **DGB plus DENALI39's actual published source count/cost data DOES eventually exclude that entire fixed source**, without adding a separately assumed 4.4% seed annulus. This reverses **only** the earlier restrictive *application* in the original independent FUJI22 review and the cautious overcorrection [DENALI01/51-work](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-51-work.md); R7.F's reviewed core theorem remains unchanged. The fixed-source correction and its placement-independent price bounds,
$O(\log u)$ exceptional normalization and strict numerical gap were independently
accepted in HERON14/45 and the final HERON14/46 assembly review. The narrower
DEC1/STI/GEC family exclusions remain dependent alternatives, not additional loss
charges.


**Named sources without independent generic promotion:** FUJI17/FUJI18 [FUJI01/17-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-17-work.md), [FUJI01/18-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-18-work.md) had actual high integer *finite* original prefix and real pinned $<0.04430$ cost. Their legal/rational geometry is independently audited [DENALI01/45-rev](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-45-rev.md), but under true integer full D the original root would equal their chosen actual seed $r$ and require this loss, contradicting R7.F $\ge0.04605$. The whole fixed-source family is **eventually full-D NONattaining**. Its exponentially many rational/legal shapes do not witness any actual full D. For DENALI39 the *rooted source price upper* above, **not** a detached FUJI high-seed annulus, is sufficient.

**Derivation.** The mechanical rotation intercept determines both source positions and rank-price bands after only O(b) shifted partition cuts. Conditional on this cell, encode each actual selected bit with the Gibbs distribution at its source's lower band price. Entropy subadditivity bounds the normal factor information by the sum of log_2(1+2^{-4k}) terms and four times the single original normalized loss. Mechanical balance gives the stated asymptotic band frequencies; the cell cost is O(log b)=o(b). Integer factor injectivity requires the displayed lower information rate. Summing the fixed eight bands gives I_8(4); rearrangement gives delta_*. For DTX39 use its actual selected counts and exact disjoint-support prices to obtain the uniform upper shown. The strict upper/lower separation excludes only that same source family.

### IATI-R7.G — Universal rank-ordered Green footprint: Supporting dependent Green geometry

**Bound Result.** **Primary:** [FUJI01/23-work](../coordination/rounds/rp01/2026-10-13-rp01-FUJI01-23-work.md) WORD1/2, independent [DENALI01/52-rev](../coordination/rounds/rp01/2026-10-13-rp01-DENALI01-52-rev.md) **ACCEPT**. For **every nonzero coprime original legal bridge** even without integer admission, let $S=|\{t:L_t>0\}|$; Knight ranks $r_t=[tz]_u$ permute $0,\ldots,u-1$, and original Green weights satisfy $\omega_t=W\Lambda^{t/u}2^{-r_t/u}$. Since every positive site costs at least half its weight, ordering rank masses by the **S largest ranks** gives exact strict

```math
\boxed{\frac{\Delta}{\rho_{\rm mech}}>\frac{2^{S/u}-1}{2\Lambda}.}
\tag{IATI-R7.15}
```

This is a **corollary** of existing IA-R2.31/32 positive Green/permutation (rearrangement) and is strictly stronger than their usual uniform $S/(4u\Lambda)$ floor. It is retained here as a supporting proof-note corollary of that geometry,
with no separate integer-repayment theorem identity. No noncoprime multiplicity transfer.

**Dependent stronger physical-cost readings (do not add):** Under R7.D2’s type 010+110 true integer low-$N_{110}/u\le .002$ sector, stricter $\mu=.25$ entropy budget $0.9874507208<1$ forces $S_{\rm exc}/u\ge3/4-o(1)$; then G yields $\liminf\Delta/\rho_{\rm mech}\ge(2^{3/4}-1)/2\approx0.3408964153$ instead of the older 20.8%. Under FUJI-MIX selected $(N_{10},N_{11})=(.029,.018)u$, $\mu=5/7$ empirical exponent $0.9976884363<1$ forces $S_{\rm exc}/u\ge2/7-o(1)$; then G yields $\liminf\Delta/\rho_{\rm mech}\ge(2^{2/7}-1)/2\approx0.1095068271$, instead of 8.66%. Both are **same bridge**, source-conditional and already excluded by additional methods; these are *quantitative improvements*, not new excluded family populations. General adopted IATI-R4 support $S/u\ge3/203-o(1)$ on hypothetical primitive full-D nearcritical sequences gives $\liminf\Delta/\rho_{\rm mech}\ge(2^{3/203}-1)/2\approx0.00514810$, still nonclosing.

**Derivation.** Since L_t is a positive integer on its S support sites, each contributes at least omega_t/2 to Delta. The coprime rank map permutes 0,...,u-1 and Lambda^{t/u} is at least one. The minimum sum of S terms 2^{-r/u} uses the S largest ranks; summing that geometric tail and dividing by the upper bound rho_mech<=Lambda 3^{u-1} sum_r 2^{-r/u} yields (2^{S/u}-1)/(2 Lambda), with strictness from Lambda>1 and a nonzero bridge. The displayed support consequences use this same inequality once.


Independent final assembly and correction acceptance: [HERON14/46](../coordination/rounds/cr14/2026-10-14-cr14-HERON14-46-rev.md).

## IATI-R8 — Integer Information And Original Bridge Cost

<a id="iati-r8-a"></a>

### IATI-R8.A — Nearcritical Low-Cost Defect And High-Site Alternatives

**Status: Proved conditional.** **Bound Result.**
Source: RP02 DENALI2/02 Entries 6 (ZI1), 9 (ZI2) and
13 (CLIP1), independently reviewed at their
stated scopes; adopts IATI-R1's physical cylinder
and IATI-R3's eventual Wu–Wang row bound.

Let $\alpha=\log_2(3/2)$.
For every sufficiently large coprime original
maximum-walk-rooted legal row

```math
n=u+z,\quad 0<z<u,\quad D=2^n-3^u>1,\quad
1<\Lambda=2^n/3^u\le1001/1000,
\tag{IATI-R8.1}
```

put

```math
b_n=2+\left\lceil\frac{128}{25}\log_2n\right\rceil.
```

Let $\delta_L$ be the one original normalized rooted
Green loss, $g_t=a_t+L_t-L_{t+1}$ its physical zero-run
length, and

```math
N_{00}=\sum_t(g_t-1)_+,\qquad
S_2=\#\{t:L_t\ge2\}.
```

Then the following **target-covering necessary conditions**
hold, always with the displayed additional cost scope:

1. **Height at most one (ZI2).** If
   $L_t\in\{0,1\}$ and $\delta_L\le9/200$,
   then original full-$D$ integer admission implies

```math
\boxed{N_{00}>u/50000.}
   \tag{IATI-R8.2}
```

   There is no binary-gap assumption.
2. **Arbitrary height (CLIP1).** With no maximum-height
   restriction, if $\delta_L\le9/200$, then
   original full-$D$ integer admission implies

```math
\boxed{
   N_{00}>u/100000
   \quad\text{or}\quad
   S_2>19u/4800000.}
   \tag{IATI-R8.3}
```

   The disjunction is rowwise; its branch need not be
   fixed along a sequence.
3. **Binary-gap height-one quantitative floor (ZI1).**
   If additionally $L_t\in\{0,1\}$ and
   every $g_t\in\{0,1\}$, any unbounded sequence with
   all $n$ length-$b_n$ physical factors distinct obeys

```math
\liminf\delta_L\ge445000/9865856>9/200.
   \tag{IATI-R8.4}
```

   If $\Lambda\to1$, the stronger lower
   floor is $445/9856$.
   This limiting statement is retained although its
   fixed-$9/200$ exclusion is covered by (IATI-R8.2).

**Proof (pressure and one physical budget).**
At height $\le1$ with binary gaps, the exact legal
height automaton includes persistent excursions.
Using rank activity

```math
x(y)=(19/20)^{36\,2^{-y}},\qquad
\lambda=\frac{36\log(20/19)}{(\log2)^2},
```

its complete zero-to-zero transition matrix admits
the common positive comparison vector $(1,27/25)^T$.
The resulting limiting partition exponent satisfies

```math
I<(1-\alpha)\log_2(5/4),\qquad
\lambda<77/20.
\tag{IATI-R8.5}
```

The fixed rational power/trapezoid/Jensen certificates
are stated in source Entry 6, §§6.4–6.6.
Uniform rotation averaging plus finite phase-cell
encoding bounds the **minimum whole-occurrence**
factor partition by $I/(1+\alpha)$; it includes all
legal persistent paths, not only isolated pulses.

For each physical length-$b$ window, charge its
actual height sites once through
$c_t=(\log2)\,2^{-[tz]_u/u}$.
Every actual odd origin occurs in exactly $b$
cyclic windows. With
$\kappa_u=u3^{u-1}/(2\rho_{\rm mech}\log2)$ and
$\kappa_u^{-1}\le(1001/1000)(1+o(1))$, exact
cyclic incidence and the single $\delta_L$ give

```math
\log_2n
\le \log_2Z_b(\lambda)+
\lambda\,\frac{bu}{n\kappa_u}\delta_L.
\tag{IATI-R8.6}
```

Using $b=b_n$, $\delta_L\le9/200$,
$\alpha>7/12$ and (IATI-R8.5), its limiting
right-hand rate is less than

```math
\Gamma=\frac{3706079}{19000000}
<\frac{25}{128}
=\lim\frac{\log_2n}{b_n}.
\tag{IATI-R8.7}
```

This is the ZI1 contradiction.

For general height-one legal gaps, mark each
$g_t=2$ transition with activity $\zeta=2^{-16}$.
It contributes one actual $00$ pair, so its
exact incidence count is $N_{00}$.
The full transition matrices perturb the
binary-gap comparison by at most $1+4\zeta$
per mechanical zero-to-zero block. Their
pressure-rate increase is $<1/32768$,
and the same-word mark incidence adds
$16N_{00}/n$. If $N_{00}\le u/50000$, the
mark term is at most $192/950000$.
The strict elementary certificate

```math
\Gamma+\frac1{32768}+\frac{192}{950000}
<\frac{25}{128}
\tag{IATI-R8.8}
```

proves (IATI-R8.2).

At arbitrary original height, clip
$\bar L_t=\min(L_t,1)$.
This preserves legality, root, odd count
and physical length.
The actual and clipped words differ at
at most $2S_2$ physical bit sites.
Enclosing maximal $L_t\ge2$ intervals between
their unchanged outer odd origins gives a
bad physical region $B$ with
$|B|\le4S_2$.
Outside $B$, the original IATI low-height
state cap holds even if the later word
crosses arbitrarily high regions, so
under full-$D$ the actual length-$b_n$
factors at the good starts are distinct.

Pair each such actual factor with the
clipped factor and its xor error mask.
Write $d=|B|/n$ and
$q=|w\oplus\bar w|/(n-|B|)$.
The exact marked-partition argument gives

```math
\frac{\log_2(n-|B|)}{b_n}
\le
\frac{\log_2Z_{\zeta,b_n}}{b_n}
+
\frac{\lambda u\delta_L/(n\kappa_u)+
16N_{00}/n}{1-d}
+
H_2(q).
\tag{IATI-R8.9}
```

This inequality uses the actual original loss once,
the clipped defect count $\le N_{00}$,
and exact cyclic incidence of changed bits.

If simultaneously $N_{00}\le u/100000$
and $S_2\le19u/4800000$, then
$d<1/100000$ and $q<1/199998$.
The entropy correction is below $101/10^6$
and the population inflation below
$2/10^6$, with the inherited finite-row
errors vanishing uniformly. The exact
rational margin from source Entry 13 is

```math
\frac{25}{128}-\Gamma-
\frac{192}{1900000}-\frac{103}{10^6}
=
\frac{1963}{38000000}
>\frac1{32768}.
\tag{IATI-R8.10}
```

This contradicts (IATI-R8.9) and proves
(IATI-R8.3).

Finally, original full-$D$ and coprimality
supply the needed distinct factors:
IATI's Wu–Wang bound gives
$\Lambda^{1/u}-1>n^{-128/25}$ eventually.
At every state covered by the specified
height-one cap (or every good start after
clipping), the positive integer state is
strictly below $2^{b_n}$. Equal parity
factors would force equal integer states,
contradicting primitivity. The nonadmitted
legal/rational words are never assumed to
possess those integer states. $\square$

**Coverage and limits.** All thresholds are
eventual and none has an asserted finite onset.
The cost ceiling $9/200$ is a **hypothesis**,
not a theorem for all positive cycles.
ZI2 is stronger at height one; CLIP1 adds
arbitrary-height coverage using the actual
high-site count $S_2$, not merely whole
components containing a high site.
The complementary dense-defect/high-site
class survives these exclusions.

<a id="iati-r8-b"></a>

### IATI-R8.B — Exact Two-Sided Physical Integer Cylinders And Overlap Gluing

**Status: Proved conditional.** **Bound Result.**
Source: RP02 DENALI2/02 Entries 16 and 18,
independently reviewed as assembled.

For a finite binary word $v=v_0\cdots v_{\ell-1}$, set

```math
s(v)=\sum_i v_i,\quad
C(v)=\sum_{i=0}^{\ell-1}
v_i2^i3^{\sum_{r=i+1}^{\ell-1}v_r}.
```

Every physical finite itinerary satisfies
$2^\ell Y=3^{s(v)}X+C(v)$.
For one original cyclic word, fix an unwrapped proper interval with
$a\ge0$, $b\ge1$ and $\ell=a+b<n$. Let $P$ be its length-$a$ past,
$F$ its length-$b$ future, $m=s(P)$, $k=s(F)$, and define
the least positive central CRT representative
$r^{[a,b]}\in\{1,\ldots,M\}$ by

```math
M=2^b3^m,\qquad
r\equiv2^{-a}C(P)\pmod{3^m},\qquad
r\equiv-3^{-k}C(F)\pmod{2^b}.
\tag{IATI-R8.11}
```

The first congruence is void for $m=0$.
Exactly the positive central states
$r+qM$, $q\ge0$, realize the **entire**
finite two-sided parity itinerary as positive
integers, including every prescribed past step.
Thus $r\le H$ is equivalent to finite positive
integer feasibility with a central state
bounded by $H$.

If at every physical phase $j$, for a fixed
split, $r_j\le H$ and $M_j>3H+1$, the finite
trajectories glue into a single positive
integer cyclic orbit with that word.
Indeed the first successor of $r_j$ is
at most $(3H+1)/2$, and it agrees with
$r_{j+1}$ modulo the next shared modulus
$M_{j+1}/2>(3H+1)/2$.
Their equality glues every edge.
More generally, let a nonempty cyclic set of centers have successive forward gaps $1\le d\le g\le b$, all with the same fixed proper split $a,b$. If at each anchor $r_j\le H$ and $M_j>3^g(H+1)$, their finite trajectories also glue into one positive integer cycle. Indeed advancing a capped representative through $d$ prescribed steps gives a positive state at most $(3/2)^d(H+1)-1$. At the next anchor it is congruent to the next positive representative modulo $2^{b-d}3^{m_{j+d}}=M_{j+d}/2^d$, which exceeds both positive states under the displayed condition. Thus the next values are equal; repeating over all cyclic anchor gaps closes the actual orbit. This condition concerns **maximum gap**, not mere anchor density.

For the entire forward factor $V=PF$
of total length $\ell=a+b$, let
$A(V)\in\{1,\ldots,2^\ell\}$ be its least
positive ordinary forward address and
let $X_s,X_j$ be the original rational
cyclic states at the left and central phases.
The exact transport identities are

```math
r_j^{[a,b]}
=\frac{3^mA(V)+C(P)}{2^a},\qquad
\boxed{
\frac{r_j^{[a,b]}-X_j}{M_j}
=\frac{A(V)-X_s}{2^\ell}.}
\tag{IATI-R8.12}
```

For a fixed total length, the normalized
signed-discrepancy multiset is therefore
just a reindexing of the forward-address
multiset, independent of the split.
This is a **coordinate identity**, not
an additional arithmetic obstruction or
physical loss allowance.

A mixed representative label need not
determine its factor; an exact finite
counterexample is source Entry 16.5.
At fixed original height $M_{\rm ht}$,
a typed label has at most

```math
\left\lfloor
3^{M_{\rm ht}}\sum_{i=0}^{a-1}
(2/3^{u/n})^i\right\rfloor+1
```

factor preimages. The corresponding
whole-occurrence minimum-energy factor
and label partitions differ by at most
this multiplicative fiber count.
For fixed height and logarithmic windows
on nearcritical rows, this contributes
$o(1)$ to the leading entropy rate.
No numerical cap follows from raw-label
injectivity or this entropy comparison.

<a id="iati-r8-c"></a>

### IATI-R8.C — One Legal Word Attains Every Proper Mixed-Label Test But Fails The Numerical Cap

**Status: Proved conditional.** **Bound Result.**
Source: RP02 DENALI2/02 Entries 7, 14, 17–19,
with independent assembled review; earlier
fixed-logarithmic-range statements are
absorbed by Entry 19.

Take the sufficiently late coprime **upper-convergent**
rows satisfying

```math
0<\tau=z/u-\log_2(3/2)\le u^{-2},\qquad
n=u+z,\quad D=2^n-3^u>1.
```

Put $K=8\lfloor\sqrt{\log_2n}\rfloor$,
$b_5=\lceil5\log_2n\rceil$,
$H_2=2+4/(2^\tau-1)$,
$B_{54}=\lceil\log_2(54H_2)\rceil$
and $L_{\rm cap}=B_{54}+b_5$.

For **every sufficiently late supplied row**, there
exists **one** original legal primitive
maximum-rooted height-two word with

```math
\frac1{24}-\frac5K<\delta_L<\frac1{24},\qquad
N_{00}\ge u/200,\qquad
S_2=1,\ S_{\rm hi}=2,
\tag{IATI-R8.13}
```

the original G1 source guards, a genuine
canonical coefficient $-3$ and bounded
canonical temporal source spans, such that

```math
\boxed{
r_j^{[a,b]}\ne r_k^{[a,b]}
\quad(j\ne k),\quad
b_5\le a+b<n,\ a\ge0,\ b\ge1,}
\tag{IATI-R8.14}
```

simultaneously for **all** proper total
lengths, splits and distinct phase pairs.
On that **same word**,

```math
\boxed{
r_j^{[a,b]}>H_2\quad\text{for every }j,\
L_{\rm cap}\le a+b<n.}
\tag{IATI-R8.15}
```

It also retains the separately proved
IA-R4.18 proper pinned-integer forest
conclusion with the precise
$\forall\mathcal F\,\exists y^{\mathcal F}$
quantifier. Thus this **selected word** is
certified non-full-$D$ by the numerical
cap failure, despite satisfying the stated
strong local information and cost tests.
No admitted word or exceptional-row
supply is constructed.

**Proof of the simultaneous witness.**
The G1 legal height-two patch, fixed
rank-guard transversal and bounded source
spans leave independent blocks of
$K$ candidate dimers with a fixed
selected count. The per-block entropy
and all-site balancing give forcing rate

```math
h_->\frac{791}{3952}-\frac{68}{2^{22}}
>1/5,\qquad
5h_->1+1/2000=:\gamma.
```

At a fixed physical interval, all full
blocks inside it force their orientations;
partial, seam and patch blocks cost
$2^{o(\log n)}$ at logarithmic lengths.
For colliding mixed labels, the exact
overlap congruence

```math
(3^s-2^d)r+C(S)\equiv0\pmod{M_d}
```

makes a fixed intervening seed admit
only $O(\ell)$ complete factor
completions; a bounded-height
past-address fiber bound supplies the
remaining polynomial factor. This
handles overlapping centers, including
zero seeds, and gives probability
$\le n^{-\gamma}$ for every short
collision event.

For every proper total length $\ell$, let the two centers have shorter forward separation $1\le d\le n/2$. If $d<\ell$, the windows overlap on the unwrapped circle. Fix the intervening seed $S$ of length $d$; equality of raw mixed representatives implies

```math
(3^{s(S)}-2^d)r+C(S)\equiv0\pmod{M_d}.
```

For a seed containing a one, the coefficient is a unit modulo the dyadic and ternary parts of $M_d$. The only all-zero G1 seeds have $d\le2$, and are handled by the bounded exceptional solution count. The accepted uniform raw-label fiber bound is $7(18a+1)$, so each fixed seed has at most $147(18a+1)=O(\ell)$ colliding completions. The seed plus a completion determines the entire lifted union of the two factors. If $\ell+d>n$, repeated physical sites are consistency conditions, **not independent new samples**; the probability estimate counts only $L=\min(n,\ell+d)$ *distinct* physical sites. Thus, with the accepted prescribed-pattern lower and upper entropy rates $h_-,h_+$,

```math
\Pr(E)\le O(\ell)\,
2^{\,h_+d-h_-\min(n,\ell+d)+o(\ell)}.
```

For $\ell+d\le n$, its negative exponent is at least $(2h_--h_+)\ell$; for $\ell+d>n$, using $d\le n/2$ it is at least $(2h_--h_+)\ell/2$. For disjoint windows $d\ge\ell$, necessarily $\ell\le n/2$, and conditioning on the first window leaves fresh full blocks in the second after its $O(K)$ boundary allowance. Its probability is $O(\ell)2^{-h_-\ell+o(\ell)}$. Since $2h_--h_+>1/5$, all these cases imply the uniform bound $\Pr(E)\le2^{-\ell/16}$ for sufficiently long proper events. This uses the **actual one-word, wrapped distinct-site** accounting of accepted Entry 19.4, not two independent witnesses.
For numerical cap failure, expose
the first $B_{54}$ bits at a physical
phase. If their address exceeds $54H_2$,
the longer small-address event is
already impossible. Otherwise the
positive integer address at that
prefix is fixed, so the next $b_5$
bits must match its deterministic
integer continuation. Fresh full
blocks make the conditional probability
at most $n^{-\gamma}$ for the event
$A_{L_{\rm cap}}(j)\le54H_2$.
Thus the mixed-collision and cap events
have the same short event ceiling,
while their long-event tail is
exponentially small.

The asymmetric local lemma controls
all $O(n^2\log^2n)$ short collisions,
all long proper collisions and the
$n$ cap events simultaneously:
the short dependency degrees are
$O(n\,\mathrm{polylog}\,n)$, their
neighbor-weight sum tends to zero,
and the global long-event weights
are summable. Its positive
avoidance probability dominates
the exponentially smaller
G1 loss and dense-defect failure
probabilities, so one sample satisfies
(IATI-R8.13)–(IATI-R8.15).
The fixed guards, nonunit patch and
proper forest statements hold
uniformly over the sampling family.
Finally the bounded-height transport
$3^m/2^a>1/54$ for logarithmic
windows carries the all-phase
forward cap failure to every
mixed split at each longer proper
length; monotonicity of the
least positive forward address
propagates it to larger lengths.

**Boundary.** This is an eventual
non-full-$D$ **legal/rational adversary**
to the specified collection of
coarse/local observations, not a
countercycle or an all-G1 exclusion.
Its all-proper injectivity does not
supply numerical representatives
below $H_2$. The exact-row supply
problem remains: no unbounded
sequence with the additional required
approximation $B_2\ge b_5$ has
been proved. The entire earlier
fixed-$C$ construction and the
$36\log n$ cap-failure cutoff are
absorbed by this stronger statement.

<a id="iati-r8-d"></a>

### IATI-R8.D — Near-complete positive integer pieces without full-D admission

**Status: Proved conditional.** **Bound Result.** Source: FUJI2/15 CAP6, FUJI2/16 CAP-IRP, and
EIGER2/05 independent ACCEPT with the two-arc likelihood restriction.
Use the original G1 coprime positive-$D$ upper-convergent rows
$0<\tau=z/u-\log_2(3/2)\le u^{-2}$.
Put $H_2=2+4/(2^\tau-1)$,
$B_2=\lceil\log_2H_2\rceil$,
$b_5=\lceil5\log_2n\rceil$,
$L_{\rm cap}=\lceil\log_2(54H_2)\rceil+b_5$,
$\ell=B_2-5$, and
$K=8\lfloor\sqrt{\log_2n}\rfloor$.

For every sufficiently late row there is **one** original
legal primitive maximum-rooted height-two word with

```math
1/24-5/K<\delta_L<1/24,\quad
N_{00}\ge u/200,\quad S_2=1,\ S_{\rm hi}=2,
\tag{IATI-R8.D1}
```

its original G1 nonunit and bounded source guards,
and every proper raw mixed-label injectivity test
$r_j^{[a,b]}\ne r_k^{[a,b]}$ for $j\ne k$ and
$b_5\le a+b<n$. On this same word

```math
A_{L_{\rm cap}}(j)>54H_2
\quad\text{for all physical }j,
\tag{IATI-R8.D2}
```

so the selected word is **certified non-full-$D$**.
It retains the separately accepted proper pinned
integer forests under their *for every forest,
there exists its vector* quantifier.

The word carries pairwise disjoint physical
segments of length $\ell$, each with a **genuine
positive integer parity itinerary**, whose union
covers $u-o(u)$ actual odd phases and $u-o(u)$
internal odd-to-odd edges. On each local integer
path, with its original legal heights $L_t$,

```math
\boxed{
\eta_t=2^{2-L_t}x_t\in\mathbb Z_{>0},\quad
v_2(\eta_t)=2-L_t,\quad
2^{1+a_t}\eta_{t+1}-3\eta_t=2^{2-L_t}.
}
\tag{IATI-R8.D3}
```

These are **physical dense-repayment coordinates**
on finite paths, not the contracted forest
coordinates of IA-R4.18.

**Proof.** Every G1 zero gap is at most two.
In a length-$\ell$ factor choose its first odd bit
among its first three positions as center,
at offset $a\in\{0,1,2\}$.
The past is all zeros and the future length
$b=\ell-a\ge B_2-7$.
Toggling only the final future bit gives the two
lifts of one class modulo $2^{b-1}$; the smaller
positive representative is
$\le2^{b-1}\le2^{B_2-6}<H_2/32$.
A free G1 dimer at that last factor bit and
a later free dimer outside the factor exchange
one constant-weight selected orientation.
For a block with $M$ free positions and selected
count $k$, its cap-conditioned likelihood ratio is
exactly bounded by
$\binom Mk/\binom{M-2}{k-1}
=M(M-1)/[k(M-k)]<12$.

Partition the physical circle into cells of length
$R_n=\ell+32K$ and place one such switch in a
full free G1 type block inside each nonexceptional
cell, with its chosen factor and compensator both
inside that cell. As $K=o(B_2)$, the number of
retained cells is
$m=n/R_n+O(1)$; their factors are disjoint and
$m\ell=n-o(n)$.
Group each cell's affected original independent
G1 block variables into one supervariable;
the groups are disjoint and independent.

The **correct likelihood lemma** is restricted to
events depending on the union of at most **two
contiguous cyclic physical arcs** of total length
$L$. Such a union meets at most $L/R_n+O(1)$
cap cells, so the event law is inflated by
at most

```math
12^{L/R_n+O(1)}
=2^{o(L)+O(1)}
\tag{IATI-R8.D4}
```

relative to the unchanged G1 law.
No such bound is asserted for arbitrary
scattered $L$ sites. Entry-19 mixed-label
collisions use one or two physical windows,
and the all-phase long-cap events use one
window, so these are exactly the needed
event classes. The short-window strict
probability exponent
$\gamma=1+1/2000$ absorbs the bounded
inflation; the fixed long-window exponent
absorbs the $o(L)$ loss. With adjusted
weights, the asymmetric local lemma
still avoids **all** proper collisions
and every all-phase cap event.

Each cap cell changes the expected original
normalized loss by $O(1/u)$; the total shift
$O(1/B_2)=o(1/K)$ preserves G1's strict
cost margin. The dense-$00$ expected count
changes by $o(u)$. Independent-cell
bounded differences give failure
probabilities $\exp[-\Omega(u/\log^2n)]$
and $\exp[-\Omega(u/\log n)]$, both smaller
than the local-lemma avoidance probability.
Thus all properties hold on **one** word.

The least positive mixed representative
realizes the entire finite two-sided
parity word in positive integers.
Height-two discrepancy gives at least
$(u/n)\ell-3$ odd phases per chosen factor;
hence the union covers $u-o(u)$.
Removing at most one terminal edge per
segment leaves $u-o(u)$ internal edges.
The actual odd recurrence
$2^{1+g_t}x_{t+1}-3x_t=1$,
with $g_t=a_t+L_t-L_{t+1}$,
yields (IATI-R8.D3) by exact scaling.
The retained all-phase cap failure
rules out cyclic full-$D$ admission of
this selected legal/rational word. $\square$

**Boundary:** local admission on $1-o(1)$
odd phases and edges is insufficient for
global cyclic integer admission. The
omitted joins may remain false; no
positive integer countercycle is claimed.

<a id="iati-r8-e"></a>

### IATI-R8.E — A separate signed root integer path below the rational orbit

**Status: Proved conditional.** **Bound Result.** Source: FUJI2/15
PR1, FUJI2/16 PR, EIGER2/05.
There exists, on every sufficiently
late original G1 row, a **possibly
different G1 word** satisfying the same
low-loss/nonunit/source and all-proper
mixed-label predicates and the all-phase
long-cap nonadmission certificate, with
one genuine integer root path of length
$B_2-O(K)$ strictly below **its own**
positive rational cyclic orbit at every
state. The scaled dense physical integer
path is strictly below the **same word's**
rational dense repayment profile at all
its odd phases.

**Proof.** The adopted mechanical
root floor, $X_{0,\mathrm{mech}}>
1/[6(2^\tau-1)]$, and
$\delta_L<1/24$ give

```math
X_0>(23/144)/(2^\tau-1)>H_2/32
```

eventually. The G1 free-block density
supplies a two-free-site dimer block
with first site $p$ in
$[B_2-20K,B_2-6]$.
A constant-weight exchange controls
the last bit of the root prefix of
length $\ell=p+1=B_2-O(K)$.
Choose the smaller dyadic lift:
$y_0=A_\ell(0)\le2^{B_2-6}
<H_2/32<X_0$.
The single-block $<12$ likelihood
bound and existing Entry-19 event
class yield one sample retaining
the other stated predicates.

Both integer and rational trajectories
follow exactly these first $\ell$
parities, hence for $0\le j\le\ell$

```math
X_j-Y_j=(3^{o_j}/2^j)(X_0-y_0)>0.
```

At odd phases scale by $2^{2-L_t}$;
this preserves strict inequality
and gives the dense physical
repayment recurrence. $\square$

**Boundary:** no same-sample
conjunction with IATI-R8.D's packed
local paths is claimed. Signed
local positivity does not establish
the missing cyclic genealogy.

<a id="iati-r8-f"></a>

### IATI-R8.F — Sparse integer seam defects on the packed word

**Status: Proved conditional.** **Bound Result.**
Source: FUJI2/15 SEAM, FUJI2/16 SEAM C1–C3,
EIGER2/05 and DENALI2/03 local algebra check.

Order IATI-R8.D's **same** finite paths
around the physical circle. For path $i$
let $y_i$ be its positive integer
odd center; $P_i$ its true future
word of length $b_i$ with terminal
integer $z_i$; and $S_i$ the intervening
physical seam of length $d_i$ to
center $y_{i+1}$. Put
$v_i=s(P_i)$, $s_i=s(S_i)$ and define

```math
J_i=2^{d_i}y_{i+1}
-3^{s_i}z_i-C(S_i).
\tag{IATI-R8.F1}
```

Then exact affine composition, with
$C(P_iS_i)=3^{s_i}C(P_i)
+2^{b_i}C(S_i)$, gives

```math
\begin{aligned}
2^{b_i+d_i}y_{i+1}
&=3^{v_i+s_i}y_i+C(P_iS_i)+2^{b_i}J_i,\\
D y_c&=\rho_c(w)+\sum_iW_iJ_i,
\end{aligned}
\tag{IATI-R8.F2}
```

where $W_i>0$ are dyadic/ternary
products and units modulo $D$.
Hence
$\rho_c(w)+\sum_iW_iJ_i\equiv0\pmod D$.
This is the original one-lap
obstruction in assigned-local-path
coordinates, **not** a second
independent cost or full-D criterion.

The center integers satisfy
$y_i<H_2/32$, and every local
future has $b_i\ge B_2-7$.
Eventually $4(B_2-7)>L_{\rm cap}$.
If four consecutive $J_i$ were zero,
those local paths would glue into
one actual positive integer itinerary
of length greater than $L_{\rm cap}$,
contradicting the all-phase cap failure.
Thus no four consecutive seams vanish,
and

```math
\#\{i:J_i\ne0\}\ge m/4
=\Omega(n/B_2).
\tag{IATI-R8.F3}
```


Let $A(S_i)$ denote the forward
parity-cylinder address of its seam
modulo $2^{d_i}$, and $B_3(S_i)$
the terminal backward ternary residue
modulo $3^{s_i}$. Reducing the same
defect $J_i$ modulo those powers gives

```math
\begin{aligned}
\min(d_i,v_2(J_i))
&=\min(d_i,v_2(z_i-A(S_i))),\\
\min(s_i,v_3(J_i))
&=\min(s_i,v_3(y_{i+1}-B_3(S_i))).
\end{aligned}
\tag{IATI-R8.F4}
```

The first short dyadic valuation is
the first wrong seam parity index.
Full dyadic depth means that the
left integer follows every seam
parity bit. Full ternary depth means
the right integer admits an integral
backward lift. If both depths hold
but $J_i\ne0$, the failed join
is a **numerical value mismatch**
between valid one-sided lifts,
not necessarily a wrong bit.

**Proof.** The first equation of
(IATI-R8.F2) follows from the
definition of $J_i$ and the exact
future path relation
$2^{b_i}z_i=3^{v_i}y_i+C(P_i)$.
Iterate around one circle for the
second. All vanishing $J_i$ would
make a single cyclic integer orbit.
Four consecutive vanishings are
already excluded by the length
estimate above. For (IATI-R8.F4),
use $3^{s_i}A(S_i)+C(S_i)
\equiv0\pmod{2^{d_i}}$ and
$2^{d_i}B_3(S_i)-C(S_i)
\equiv0\pmod{3^{s_i}}$,
then cancel the appropriate
prime-power units. $\square$

**Boundary:** these are exact
local integer genealogy failures
on a certified non-full-$D$ word.
The congruence supplies no proved
cross-seam sign, occupancy or
same-budget contradiction. The
free ambient box count is not
included; neither residue surjectivity
nor a universal method ceiling follows.


## Open boundary

No generic positive-cycle exclusion or distinguished full-D integer witness is
established. WW onset is unknown numerically. ENT's higher-density corridor is
nonactivation of a necessary test, not an integer survivor. RS2 excludes its
specific regular greedy rank-token path, not arbitrary irregular subsets.
Rank/cost geometry is legal/rational geometry, not repayment equality. All
finite-prefix controls, unselected refinements and isolated finite checks remain
supporting evidence in their source records.

## Source map and independent review

The exact primary statements, strongest-prior comparisons and receipts are in
[DENALI01/31](../coordination/rounds/rp01/2026-10-12-rp01-DENALI01-31-prop.md).
Its unchanged joined scope is independently accepted/restricted in
[HERON14/21](../coordination/rounds/cr14/2026-10-12-cr14-HERON14-21-rev.md).
The printed imported theorem is [Wu and Wang, JNT142 (2014), Theorem1](https://doi.org/10.1016/j.jnt.2014.03.007).
The frozen nine-family canonical baseline retains its own theorem identities;
these new temporal-information groups are distinct source-qualified extensions.
