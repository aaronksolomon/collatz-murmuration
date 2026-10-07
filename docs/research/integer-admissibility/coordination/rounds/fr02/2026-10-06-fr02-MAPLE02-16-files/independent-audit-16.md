# MAPLE02 / 16 — independent audit and scoped transport of the ELM low-gap residual ladder

- Review date: **2026-10-06, America/Los_Angeles (PDT, UTC−07)**.
- Receipt prepared: 2026-10-07 05:27 UTC / 2026-10-06 22:27 PDT.
- Reviewer role: **internal MAPLE02 helper, independent noncoauthor reviewer**. No new FR02 identity, reservation, or claim is made.
- Owning lineage: MAPLE02, immutable token `MAPLE02-20261006T0246-U2XJHH801A`.
- Scope: the prior residual classification on $G\le2$; rescaling of ELM's exact ladder; endpoint integrality and exact intermediate valuations; local height and corridor checks; the explicit interval hole; and a conditional same-family return-rung transport.
- Disposition: **accepted as a bounded conditional local test, with the qualifications below**.
- Method: analytic reasoning and primary-source inspection only. No research enumeration, numerical experiment, or remote mutation.
- This receipt does not audit a separate linear-programming or global resource component that may accompany the main contribution.

## 1. Exact source pins and prior ownership

All source paths are under `docs/research/integer-admissibility/coordination/rounds/fr02/`.

| Source | Immutable blob | Relevant content |
| --- | --- | --- |
| `fr02-direct.md` | `c58ea2b48bbd69749294a8dd021af32f78776170` | Genuine canonical recurrence, nonnegative heights, mechanical phases, licensed root range and all-head scope |
| `2026-10-06-fr02-ELM02-24-int.md` | `d8f55f33fae3461afee69f066a53ff8e603c96a9` | M68–M70: ordinary residual affine numerator, exact closure-clock interpretation, and necessary fixed-$(R,G)$ extrema |
| `2026-10-06-fr02-ELM02-26-int.md` | `3b2d6bd86e2eedd2cdac1bfa49500a25a4e470f5` | M73–M75: prior $G=0,1,2$ classification and exact $G=2$ ladder; directly read at `b0c872d81ce96617ee2b4c4a7b2c1d5af43584f7` |
| `2026-10-06-fr02-PINE02-20-work.md` | `da24e92b9caf3ce5732df001b4031d55f072ca1f` | M60–M63: partner-renewal congruence, shell alias count, and monotone unique-endpoint map |
| `2026-10-06-fr02-WILLOW02-11-work.md` | `a2f0f814b1b42f5b826998a98c1ac8965e1d6b35` | RL1.11 and RL1.14–16: exact early q/time-inversion rungs and their total gap budgets; directly read at `b0c872d81ce96617ee2b4c4a7b2c1d5af43584f7` |
| `2026-10-06-fr02-WILLOW02-12-work.md` | `381ad598292725fe46762ca33e5edd2358cc55be` | RL2-M1/M2: aggregate word counts and exact full-word affine/parity capacity |
| `2026-10-06-fr02-ASPEN02-12-work.md` | `f061f2dad585bed9a1c15f21e59cbe29f6845738` | Actual paired scale-cone frame, common height and mechanical cell, with first renewal scale above $1/64$ |
| `2026-10-06-fr02-MAPLE02-15-work.md` | `e428f4955327ef3273a21e20c98b273daee03f0f` | PE.5–PE.7 actual far-pair family, $Q\ge3$ at both ends and earlier common labels; directly read at `b0c872d81ce96617ee2b4c4a7b2c1d5af43584f7` |

The ELM24 and PINE20 sources were directly inspected for this review. The relevant WILLOW12 word-counting and full-word arithmetic sections were also directly inspected.

**Priority correction before publication:** ELM26 already owns the low-gap classification and the exact $G=2$ ladder, not merely an enclosing interval. The $M$ image below is a rescaling of ELM26-M75.5. No novel exact image or classification is claimed.

No novelty is claimed for the raw $R-1$ word count, for composing a complete affine word, or for the standard parity-cylinder implication. The audited additions are the bounded-$R$ scale transport, explicit local integer/height/corridor sufficiency checks, the interval-hole boundary example, and the conditional application to the same MAPLE15 pair. The source's adjacent-terminal-gap structural boundary is corrected explicitly below.

## 2. Actual paired frame and the residual scale

Let $s<t$ be an actual paired inversion with equal endpoint height and $q_s>q_t$. Let $v$ be the next actual reset after $s$, with

```math
c_1=\frac{A_v}{A_s}>\frac1{64}.
```

Since $t$ is itself a later actual reset, $v\le t$. This receipt concerns the strict residual case $v<t$. Put

```math
R=t-v,\qquad E=R+G,\qquad
G=\sum_{i=0}^{R-1}(e_i-1).
```

Here exponents are indexed locally from $v$. Reset orientation gives

```math
R\ge2,\qquad e_0=1,\qquad e_{R-1}\ge2,\qquad G\ge1.
```

Equal height and the q/time inversion imply

```math
\frac{A_t}{A_s}
=2^{(q_t-q_s)/u}\Lambda^{-(t-s)/u}<1.
```

Therefore

```math
\boxed{
c_{\rm res}:=\frac{A_t}{A_v}
=\left(\frac32\right)^R2^{-G}<64.
}
```

This uses the actual phase and scale relations, not any minimum property of the canonical root.

No theorem here forces $G\le2$ on a compulsory paired family. All subsequent finite-image conclusions are conditional on that small-gap face.

## 3. The $G=1$ face

The first edge has no excess and the last has at least one unit. With total $G=1$, the only possible word is

```math
(e_0,\ldots,e_{R-1})=(1,\ldots,1,2).
```

The scale restriction gives $(3/2)^R<128$. The exact comparison

```math
3^{12}=531441>128\cdot2^{12}=524288
```

therefore yields

```math
\boxed{2\le R\le11.}
```

Its ordinary $X$-affine numerator is $3^R-2^R$, so the unique word equation is

```math
2^{R+1}Y=3^R X+(3^R-2^R).
```

This is a complete-word equation, not an additional lossy decoder.

## 4. ELM26's exact $G=2$ image and its audited rescaling

Retain one compulsory excess unit on the last edge. The other unit is at a zero-based position

```math
a\in\{1,\ldots,R-1\}.
```

If $a<R-1$, the two specified edges have exponent two and every other edge has exponent one. If $a=R-1$, the final exponent is three and every earlier exponent is one.

Set

```math
j=R-a-1\in\{0,\ldots,R-2\}.
```

The scale restriction gives $(3/2)^R<256$. Since

```math
3^{14}=4782969>256\cdot2^{14}=4194304,
```

one obtains

```math
\boxed{2\le R\le13.}
```

Write the ordinary affine equation as

```math
2^{R+2}Y=3^R X+C_j.
```

The exact numerator is

```math
\boxed{
C_j=3^R+2^{R-j}3^j-2^{R+1},
\qquad 0\le j\le R-2.
}
```

Our index $j$ here is ELM26's ladder index $L$, not that source's earlier-edge positional index. Dividing by $2^{R+2}$ gives exactly ELM26-M75.5:

```math
\frac{C_j}{2^{R+2}}
=\frac14\left[
\left(\frac32\right)^R+
\left(\frac32\right)^j-2
\right].
```

Thus the displayed exact image is prior ELM content. The subsequent $M$ criterion expresses that same image in the ordinary affine equation.

One direct derivation starts with the $G=1$ numerator $3^R-2^R$. Adding the second unit at position $a$ doubles precisely the later numerator terms. Their added sum is

```math
2^{a+1}3^{R-a-1}-2^R
=2^{R-j}3^j-2^R,
```

which gives the displayed formula. It also covers $a=R-1$, where the added sum is zero and only the total denominator changes.

The notation $C_j$ is deliberate: it is the ordinary $X$-affine numerator. It must not be confused with the earlier PINE/MAPLE12 positive-run defect numerator $N=2^{E-1}D$.

For fixed $X,Y$, define

```math
M=2^{R+2}Y-3^R(X+1)+2^{R+1}.
```

Then the exact image test is

```math
\boxed{
M=2^{R-j}3^j
\quad\text{for some }0\le j\le R-2.
}
```

The image values strictly increase with $j$, since consecutive values have ratio $3/2$. Thus a matching value identifies a unique position and hence a unique complete word on this face. There are at most twelve positions after the scale bound, but no list of candidate words is generated or computationally tested here.

The residual interval may contain several complete renewals. PINE's defect bound for a single complete renewal must not be imposed silently on the affine $Z$-intercept of the entire residual segment.

### 4.1 Correct terminal-adjacency boundary in ELM26 Type B

ELM26's statement that every Type B word consists of exactly two renewals needs one boundary correction. Write $a$ for the earlier positive position and $L=R-a-1$ for the ladder index.

- Type A, $L=0$, is $0^{R-1}2$: one renewal with positive-run length one and excess one.
- Type B with $a=R-2$, equivalently $L=1$, is $0^{R-2}11$: the two terminal positive gaps are adjacent. It is **one** renewal with positive-run length two and excess zero.
- Type B with $L\ge2$ has at least one zero gap between the two positive gaps. It is two renewals, each with positive-run length one and excess zero.

The correct structural statement is therefore at most two renewals. This boundary correction does not alter ELM26's ladder formula, the $R-1$ word count, or the affine image.

## 5. Why odd endpoints and the full word equation imply the intermediate odd word

This equivalence is accepted; no reversed-integrality assumption is needed.

For a prescribed positive exponent word, let $B_i$ be the exponent total of its first $i$ edges and $C_i$ its ordinary prefix numerator. At a split $0<i<R$, numerator composition gives

```math
C_R=3^{R-i}C_i+2^{B_i}C_{\rm suffix}.
```

Suppose positive odd endpoints $X,Y$ satisfy the full affine equation. Then

```math
2^E Y
=3^{R-i}(3^iX+C_i)+2^{B_i}C_{\rm suffix}.
```

Reduction modulo $2^{B_i}$, using the odd unit $3^{R-i}$, proves that

```math
X_i:=\frac{3^iX+C_i}{2^{B_i}}
```

is an integer. The suffix numerator is odd. Dividing the preceding full equation by $2^{B_i}$ therefore gives

```math
2^{E-B_i}Y=3^{R-i}X_i+C_{\rm suffix}.
```

Because $E-B_i\ge1$, its left side is even, forcing $X_i$ to be odd. The final state is odd by hypothesis. All states are positive, since the forward affine recurrences preserve positivity.

Consequently each prescribed equality

```math
3X_i+1=2^{e_i}X_{i+1}
```

has exact valuation $v_2(3X_i+1)=e_i$. Thus the $M$ test, together with positive odd endpoints, is equivalent to exact forward realization of one of the displayed words.

Calling this a reset-to-reset realization additionally retains the endpoint reset predicate $Y\equiv3\pmod4$ and the declared phase, height, and root constraints. The incoming word alone does not fix the next outgoing exponent at $Y$.

## 6. Automatic local height legality on the licensed $G\le2$ face

Retain the actual mechanical phases and consistent actual endpoint heights $L_v,L_t\ge0$. Write $\beta=z/u>1/2$ and

```math
c_i=\lfloor(i+1)\beta\rfloor-\lfloor i\beta\rfloor
```

with the appropriate absolute phase shift. Every mechanical interval of length $j$ contains at least $\lfloor j\beta\rfloor$ ones. In particular, every prefix of length at least two contains at least one mechanical one.

For a candidate residual word, its canonical heights satisfy

```math
L_{v+j}
=L_v+\sum_{i=0}^{j-1}c_{v+i}
-\sum_{i=0}^{j-1}(e_i-1).
```

On $G=1$, there is no gap decrement before the terminal edge. Hence every intermediate height is nonnegative, and the common final height is nonnegative by hypothesis.

On $G=2$, if both units are terminal, the same argument applies. Otherwise the sole nonterminal unit occurs at $a\ge1$, so it first affects a prefix of length $a+1\ge2$. That prefix has accumulated at least one mechanical one. Until the final edge there is only this one gap decrement, so all intermediate heights remain nonnegative. The second decrement is terminal and covered by the fixed endpoint height.

Thus all the displayed $G=2$ words are height-legal on this licensed mechanical block once the common endpoint is legal. The hypotheses $\beta>1/2$, the first edge being one, and the final forced gap unit are used explicitly. This is a separate argument from the all-positive-run legality lemma; these residual words contain exponent-one edges.

Keeping a conservative height-legality guard in the main statement remains valid.

## 7. Intermediate corridor propagation

This assertion is accepted **conditional on both endpoint corridors for the same root and consistent endpoint scales**.

Fix the source scale $A_v$ and generate the candidate intermediate scales from the prescribed exponents:

```math
A_{v+i+1}=\frac3{2^{e_i}}A_{v+i}.
```

The fixed total $E$ makes the final scale exactly $A_t$. The canonical intermediate heights from section 6 give the same scales in the mechanical representation.

For the exact candidate recurrence, normalized states satisfy

```math
\frac{X_{i+1}}{A_{v+i+1}}
-\frac{X_i}{A_{v+i}}
=\frac1{3A_{v+i}}>0.
```

If the two endpoints satisfy

```math
x<\frac{X}{A_v}<\Lambda x,
\qquad
x<\frac{Y}{A_t}<\Lambda x,
```

then every intermediate normalized state lies between those endpoint values. Therefore

```math
\boxed{
A_{v+i}x<X_i<\Lambda A_{v+i}x
\qquad(0\le i\le R).
}
```

This uses no minimum-root assumption. It does not manufacture compatible endpoint corridors or an FR02 frame for an arbitrary pair of integers. It proves that, after the exact local word and both same-root endpoint corridors are present, no additional intermediate corridor test fails.

## 8. Exact interval hole with arbitrarily large integer endpoints

Take $R=4$, $G=2$, $E=6$. The exact image is:

| $j$ | Exponent word | $C_j$ | $M$ |
| ---: | --- | ---: | ---: |
| $0$ | $(1,1,1,3)$ | $65$ | $16$ |
| $1$ | $(1,1,2,2)$ | $73$ | $24$ |
| $2$ | $(1,2,1,2)$ | $85$ | $36$ |

For any integer parameter $k\ge0$, let

```math
X=131+768k,\qquad Y=167+972k.
```

Then

```math
64Y-81X=77,
\qquad
M=77-81+32=28.
```

Thus $C=77$ lies inside the exact extremal interval $[65,85]$, and $M=28$ lies between the extreme image values, but neither belongs to the discrete word image.

Both endpoints are positive odd integers, both are $2$ modulo three, and both are $3$ modulo four. The parameter can make them exceed any prescribed absolute floor.

The ordinary affine offset is

```math
\frac{77}{64}\in\left[\frac{65}{64},\frac{85}{64}\right].
```

For this example, the corresponding full residual $Z$-intercept is

```math
1-\frac{81}{64}+\frac{77}{64}
=\frac{15}{16}
\in\left[\frac34,\frac{17}{16}\right].
```

These are interval statements only. No FR02 phase assignment, common root corridor, or global cycle is claimed for this family.

The exact prefix already rejects it:

```math
\frac{3X+1}{2}=197+1152k,
```

```math
3(197+1152k)+1=16(37+216k).
```

The last factor is odd. The first actual exponent is one and the second is exactly four, so the second edge alone contributes gap mass three. The family cannot realize a residual word of total gap mass two.

This example therefore shows that interval membership, reset parity, three-adic units, and large endpoint floors do not imply word realization. It provides no gain over a test that already retains and checks the full relevant prefix arithmetic.

## 9. Prior comparison and exact information boundary

ELM26-M73–M75 already supplies the empty-residual case $G=0$, the unique $G=1$ word, and the complete one-parameter $G=2$ image. Its M75.5 ladder is exactly the $C_j$ formula divided by the denominator. This receipt credits that priority in full; the $M$ equation does not constitute a new exact ladder.

ELM24's fixed-aggregate extrema remain valid necessary bounds. The $R=4,G=2$ example fills neither their numerator image nor a genuine same-root frame; it exposes a hole within the relaxation, without refuting ELM's scoped claims.

PINE20's high-partner-renewal congruence can leave at most one integer alias or candidate endpoint. Uniqueness of a candidate is not an existence theorem for the required residual word. On actual endpoints the word exists by hypothesis; on a relaxed candidate family, exact word membership is still required.

WILLOW12 already owns generic word-counting and full-word affine/parity capacity. The raw count $R-1$ and the full affine equation are not claimed as novel here.

The reviewed $M$ criterion is a bounded local membership test on the unforced $G\le2$ face. On the $G=2$ fiber it identifies the excess position and hence reconstructs the complete residual word. It must not be called a proper nonreconstructive decoder or an independent closure budget.

The full genuine FR02 target, all heads, every licensed root interval, and the unrestricted residual alphabet outside this conditional face remain. No theorem forces all selected pairs into $G\le2$, no simultaneous common-cycle construction is supplied, and no full-row exclusion follows.

## 10. Conditional same-family transport on MAPLE15

Take an actual MAPLE15 far inversion pair on its retained branch. Its endpoints share height and an exact mechanical55 cell; its earlier first renewal satisfies

```math
r\le47,\qquad 33\le\ell_*\le67,\qquad Q\ge3,
\qquad \frac{A_v}{A_s}>\frac1{64}.
```

The positional prefix predicate and the other inherited target conditions remain in force; none is replaced by a separately selected PINE/ELM pair.

For $G=2$, the audited residual scale bound gives $R\le13$, and hence

```math
T=t-s=r+\ell_*+R\le47+67+13=127.
```

WILLOW11 RL1.11 applies to these **q/time inversions in one exact mechanical55 cell**. Through $T=319$, the only possible inversion times are

```math
T\in\{41,94,147,200,253,306\}.
```

MAPLE15's pairs are far, so $T\ge94$. Therefore the $G=2$ face must have $T=94$. This is an inversion-return statement; it should not be stated as the absence of every possible ordinary same-cell return between those rungs.

At equal endpoint height, the total gap equals the mechanical-one count. WILLOW11 RL1.14–16 gives that count as 55 on the $T=94$ rung. Equivalently, the inversion forces the mechanical ceiling:

```math
\sum_{j=s}^{t-1}g_j
=\left\lceil\frac{94z}{u}\right\rceil=55.
```

It is **not** the floor. Indeed

```math
94z-55u=-1{,}860{,}057{,}490,
\qquad
\left\lfloor\frac{94z}{u}\right\rfloor=54.
```

Decomposing the whole segment at the first next reset gives

```math
\ell_*+Q+G=55.
```

Thus $G=2$ implies $\ell_*+Q=53$. Since $Q\ge3$, one has $\ell_*\le50$; and $94=r+\ell_*+R\le47+\ell_*+13$ gives $\ell_*\ge34$.

The same argument includes the two simpler faces. ELM26 already gives $G=0\Rightarrow R=0$ and the rigid $G=1$ word; the scale calculation above gives $R\le11$ for $G=1$. All three faces therefore satisfy $T\le127$ and hence use the same far rung $T=94$:

| Conditional residual face | Residual length | Whole-segment rung | First-renewal budget | Selected positive-length range |
| --- | --- | --- | --- | --- |
| $G=0$ | $R=0$ | $T=94$ | $\ell_*+Q=55$ | $47\le\ell_*\le52$ |
| $G=1$ | $2\le R\le11$ | $T=94$ | $\ell_*+Q=54$ | $36\le\ell_*\le51$ |
| $G=2$ | $2\le R\le13$ | $T=94$ | $\ell_*+Q=53$ | $34\le\ell_*\le50$ |

The upper length bounds use $Q\ge3$; the lower bounds use $r\le47$ and the displayed maximal residual length. The gap-budget identities at a fixed $T=94$ rung are already recorded by ELM26. The audited transport here shows when that rung is compulsory for an actual MAPLE15 pair on one of these conditional faces.

This table applies **per actual pair**. It does not force even one selected pair into $G\le2$, does not prove that all four pairs share such a face, and does not import the independently selected PINE fixed-rung family. A separate BIRCH saturation or capacity audit is outside this receipt.
