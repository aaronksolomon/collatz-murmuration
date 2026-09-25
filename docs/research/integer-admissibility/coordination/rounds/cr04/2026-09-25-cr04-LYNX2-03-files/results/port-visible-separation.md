# LYNX2/03 — port-visible asymmetric separation

Created: 2026-09-25 08:19 -07:00 (America/Los_Angeles).  
Owner: [LYNX2/03](../../2026-09-25-cr04-LYNX2-03-work.md). Status: author proofs and completed bounded exact audit; independent review pending.  
Sources: accepted LYNX2 L1–L4 and SG3-013-R0; IBEX2 IB4/IB5, primary blob `eca6a04377db774cf4f5b8c746b77b56b56a3274`; original SG3 proof blob `edea58e6a5119b0b3f2d6c52f88e14bf637c9155`; original R0-PRE/SUC as retained by R1.

## Consequence and boundary

The old homogeneous six-component demand contains a local innovation that is already impossible at an odd-unit right port. A seven-component replacement avoids that defect. It satisfies the weaker local-simplex/expected-resource/activation-code model, is separated from the exact common-source image by a rational gap of one half, and is realized at all original anchors and their first-generation neighbors in one ACTUAL mechanical prefix by one integer entrance and one mean-source recurrence.

**This is an open-prefix strictness theorem, not a cyclic R1 witness or a whole-record exclusion.** Its explicit entrance is outside the row's mechanical root window, and its mean source does not close cyclically at that entrance. The construction settles the independence of the source cut from the retained OPEN port tests. It does not settle full R1 nonredundancy after every global clause. Do not call the open entrance an admitted cyclic Green root.

## 1. N1 — exact unit filter on the actual homogeneous template

Use three consecutive free cells with mechanical coefficients `(4,2,4)`, fixed outside heights one and zero, and a preceding fixed high-source coefficient $c_0\in\{2,4\}$. The outside actual states are $X,Y$. Normalize $w=2\operatorname{Green}(y)$ and $\sigma_i=2y_i$ on this local recurrence; in an open application Green means the same forward mechanical equation with its specified entrance, not a cyclic inverse.

The fixed left source gives $w_v=(3X+1)/c_0$. The three-cell transfer is

```math
32w_{v+3}=27w_v+9\sigma_v+12\sigma_{v+1}+8\sigma_{v+2}.
```

The central high-prefix word is `100`, whose normalized source vector is $(1,2,2)$. Define centered innovation $d$ by

```math
9\sigma_v+12\sigma_{v+1}+8\sigma_{v+2}=49+d.
```

Because $w_{v+3}=2Y$,

```math
64c_0Y=81X+27+c_0(49+d).                 \tag{N1}
```

For integer $d$, reduction modulo three gives $Y\equiv1+d\pmod3$. In particular $d\equiv2\pmod3$ cannot have a unit right port. The old half-positive demand $d=-10$ is therefore impossible regardless of which local marginals one tries to use to realize it. This is a local arithmetic absorption statement, not a correction to IBEX2's properly scoped synthetic-image theorem.

The three permitted high-prefix lengths $0,1,3$ give innovations $9,0,-20$. When the preceding coefficient is four, the four-edge outside-port map is

```math
Y=\frac{81X+b(d)}{256},\qquad b(d)=223+4d.
```

For $d=9,-9,-6$, the constants are respectively $259,187,199$: all are positive, odd and one modulo three.

## 2. N2 — a port-compatible seven-component source separator

Take seven such components with the exact resource law $P=2Q$, where P counts length-zero choices and Q counts length-three choices. Let $A$ contain the first three components. Consider

```math
d^*=(9,9,9,-9,-9,-6,-6).                \tag{N2-target}
```

It is the image of the weak marginals

```math
p=(1,1,1,0,0,0,0),\qquad
q=(0,0,0,9/20,9/20,3/10,3/10).
```

Local simplices and $\sum p=2\sum q=3$ hold. Their activation vector belongs to the exact mod-three activation polytope. One explicit code mixture puts weight $1/2$ on A alone. For each of the four B coordinates, put weight respectively $1/20,1/20,1/5,1/5$ on the word with all of A and all of B except that coordinate. These words have weights three or six, and their mean is $p+q$.

Nevertheless every exact-resource common source satisfies

```math
\frac1{9}\sum_{i\in A}d_i+\frac12\sum_{i=1}^7d_i\le1. \tag{N2-cut}
```

**Proof, without assuming the proposed marginals.** At layer t, a legal profile has $P=2t,Q=t$, hence total innovation $-2t$. At t=0 the left side is zero. At t=1, at most two of the first three labels can be nine, so their sum is at most18 and the left side is at most $2-1=1$. At t=2 their sum is at most27 and the left side is at most $3-2=1$. These are all possible layers for seven components. Convexifying whole legal profiles preserves the inequality. At $d^*$ the left side is $3-3/2=3/2$, an exact gap of $1/2$. Thus NO alternative source marginals can repair the same demanded innovations. This is the IB5 cut specialized and supplied with an independent short count proof, not a new generic facet claim.

All seven demands are zero modulo three and survive N1. In contrast, with only six components and three certainly negative ones, activation-code membership and mean balance force each of the remaining three positive probabilities to be $1/2$: after fixing A, the B activation word can only be empty or full. Thus the old six-component construction with that saturation pattern necessarily gives the nonunit $-10$ demand. The seventh component is the first enlargement that repairs THIS saturation-based homogeneous construction; no minimality claim over other saturation patterns or different response maps is made.

## 3. Object receipt: N7-OPEN-R0

1. **Underlying legal carrier.** Use the unchanged SG3 record at $(n,u)=(24727,15601)$ and the accepted SG3-013 face. Choose the seven active corridor indices and rise positions in Section5. Pin every other active corridor to central prefix `100`. The seven remaining lengths are $k_i\in\{0,1,3\}$ with $\sum k_i=7$, exactly $P=2Q$. This is an exposed subface, not the whole record. Every legal seven-component assignment extends uniquely by the pins to a full profile in that subface.
2. **Observation.** Restrict the original all-rise anchors and their original first-generation neighbor clauses to phases0 through155. No hidden core state becomes a propagation base. Every observed rise has its actual `11` segment. The terminal anchor and any clause needing positions outside this prefix are not supplied by the open comparison.
3. **Entrance and window.** One positive integer entrance x at phase0 generates the entire prefix. We additionally retain $x=91\pmod{108}$. The original CYCLIC root window and terminal equation are omitted from the open comparison and explicitly fail in the displayed control.
4. **Witnesses.** The exact side uses one distribution on the seven-component common-resource subface and the same forward response map. The weak side uses local three-choice probabilities, expected resource balance and one activation-code witness. It lacks an exact-resource common distribution. Both sides use the same actual mechanical coefficients and one entrance; endpoint residues are not chosen independently.
5. **Inherited gates.** Legal profile shape, actual record/histogram and original neighbor heights are imposed on the exact carrier. The SG3 per-profile global screens are inherited at root class91. On the weak side those same fixed source positions and the original PREFIX port equalities, oddness, units and observations are checked, but there is no globally supported exact-histogram distribution. Full R0 mean-source gates, cyclic closure and the full original tuple are not claimed.
6. **Accounting.** The seven local innovations and one high-count resource are each charged once. All outside prefixes are fixed, so the zero-total resource law is legitimate; it would not hold on an arbitrary unfrozen seven-subset.
7. **Nonvacuity and coverage.** The central configuration proves the exact geometric subface nonempty. The weak arithmetic family proves local one-entrance nonvacuity, NOT exact cyclic admission. A genuine R1 witness lying in this subface restricts to an exact-side prefix witness; the reverse and whole-record coverage are not claimed.
8. **Prior and revisions.** This uses LYNX2/01 SG3-013-R0, with the same extreme-pin restriction used in the reviewed six-component transfer, enlarged to seven. N2-cut is an IB5 specialization. N1 and the single-entrance strictness are the new discriminators. N7-OPEN-R0 does not replace R1 or retroactively strengthen its gates.

## 4. N3 — one-entrance arithmetic for a compressed mechanical prefix

This elementary modular construction is the tool connecting the target to a real port chain. It is a generalization of ordinary parity-cylinder inversion to the displayed compressed blocks, not a claim of a new historical congruence principle.

Suppose a finite open chain consists of maps

```math
X_{j+1}=\frac{3^{r_j}X_j+b_j}{2^{e_j}},
\qquad r_j,e_j\ge1,
```

where every $b_j$ is a positive odd integer not divisible by three. Write its composition as

```math
X_s=\frac{3^r x+B}{2^E},\qquad
r=\sum r_j,\quad E=\sum e_j.
```

There is a unique residue modulo $2^{E+1}$ satisfying

```math
3^r x+B\equiv2^E\pmod{2^{E+1}}.         \tag{N3-cylinder}
```

It makes the final state an odd integer. Every intermediate state is an integer: forward propagation from integer x gives a denominator dividing a power of two, while backward propagation from the integer final state gives a denominator dividing a power of three. These denominators are coprime. Backward propagation also gives oddness, since $2^{e_j}X_{j+1}-b_j$ is odd. Positivity follows forward from positive entrance and constants. Reduction of each incoming equation modulo three makes each noninitial state a unit; impose a unit class separately on x by the Chinese remainder theorem.

In our prefix, ordinary fixed-source edges have $r=1,b=1$. The seven free-core blocks have $r=4,e=8,b\in\{259,187,199\}$. Thus N3 applies to ONE chain containing all of them and all fixed arcs between them. No independent-port gluing assumption is needed.

For outside ports at distinct temporal indices, the coefficients of x are $3^t2^{h_t-m_t}$ and are distinct by unique factorization. Every pair of outside states can coincide at at most one real entrance. Beyond the maximum of those finitely many crossings, the whole arithmetic progression is injective. Restricting this to original observed states gives the required prefix injection. The bound is calculated exactly in the certificate; it is not an asymptotic independence assumption.

## 5. N4 — actual mechanical embedding and explicit infinite open family

At the stated row, SG3 has R=1949 and m=1947 active corridors. The first seven active corridors within the registered scan having the guarded increment word `1101` are

```math
j=(6,9,12,14,15,17,18),\qquad
 t_j=(49,73,97,114,121,138,145).
```

Each triple begins at $v=t_j+3$, with fixed original successor at $t_j+2$ and fixed low right port at $t_j+6$. The next rise is at least seven positions after $t_j$, so all original predecessor/successor positions remain fixed. Use the weak probabilities of Section2 on these seven triples and central source choices elsewhere. Stop after phase155, the successor of the next original rise-end anchor.

The exact composed outside-state equation is

```math
X_{155}=\frac{3^{155}x+B}{2^{244}},
```

where

```text
B = 2722116024506379036271046519188164922506079560704063276948078170105430777771.
```

N3 plus $x=10\pmod{27}$ yields the explicit family

```math
x=x_0+27\,2^{245}k,\qquad k\in\mathbb Z_{\ge0},
```

```text
x0 = 1282996016097401572006046373422286606873520762668343144857464695305818607919.
```

The exact crossing bound is already below x0. Hence ALL members of this progression give distinct positive odd-unit states at all135 outside-core positions, including all41 original prefix anchors and their contained first-generation neighbors. Each original successor valuation and predecessor modulo-nine condition is satisfied on the fixed common neighbor heights. The same forward mean-source recurrence gives the seven innovations $d^*$. Yet no exact common-resource distribution attains them, by N2-cut. This is the promised one-entrance, actual-mechanical strictness theorem.

The code verifies three members directly with Fraction arithmetic, but the infinite quantifier follows from N3 and the crossing argument, not those three examples.

### Deliberate negative control

The exact mechanical numerator computation gives

```math
\lfloor m_{\rm mech}\rfloor=206178386\ll x_0.
```

The full extended weak mean source has cyclic-root floor166768093, not the displayed entrance, and its cyclic root equation fails at x0. Thus neither the exact side nor the weak arithmetic family is presented as a successful full R1 witness at this row. RAVN2/04 has now independently accepted TIGR2's whole-record rejection there. The control agrees with that result; it does not evade it.

## 6. Evidence and changed obligation

The preregistered standard-library audit completed in its original domain:122880 local combinations;720 positive odd port pairs, of which480 have unit right port;24 d=-10 odd-port controls, all nonunit;2187 seven-symbol assignments and211 legal profiles;211 full-row subface extensions;402 direct compressed equations and243 original-neighbor tests across three progression members. No failure, numerical approximation or domain expansion occurred.

The remaining scientific step is genuinely CYCLIC: decide whether the common-source code adds a new rejection after the actual root window, full same-root closure, every old gate and a covered source class are all imposed. Local unit arithmetic alone does not make it redundant, as N4 now proves. Conversely an open arithmetic ray cannot be supplied as a cyclic survivor or used to enlarge a root window. The exact common-source theorem and the prefix-exclusion theorem remain consistent.

Proposed review: IBEX2/OTTR2 should independently check N1, N2's activation-code witness and projected gap; RAVN2/FOX2 should check the compressed same-entrance construction and the original neighbor/observation boundary. Canonical promotion waits for that review; no canonical ID is allocated.
