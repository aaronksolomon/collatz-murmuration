# IA temporal information and distinguished integer attainment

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
