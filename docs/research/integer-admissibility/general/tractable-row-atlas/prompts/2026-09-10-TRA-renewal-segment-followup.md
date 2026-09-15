# Beyond Renewal: General Structure And Absorption

Date: 2026-09-10. Theory-only follow-on; replaces the held, unsubmitted
draft. This is the compact integration/compute delta to your renewal return.

**Request.** Push outward toward generalization and abstraction in the
hardest remaining corner, toward exclusion or precise method limits.
What structure have we not recognized? You need not retain the
renewal/segment representation or finite policy paradigm. Prefer reusable
theorems, counterfamilies or revealing reformulations to sharper constants.
“Near-worst-case” is a falsifiable guide, not a required conclusion.

**Role of the earlier abstractions.** Which retained abstraction can supply
a constraint or theorem that the present word-level analysis is missing?
In particular, assess legal bridges (height profiles relative to the
mechanical word), their order-ideal presentation (containment and removable
upper filters), and, where useful, Green responses, Knight boundary/phase
coordinates or algebraic carry presentations. Is the current difficulty
using their geometric or global content, or can its useful conclusions be
obtained just as directly from parity words, valuations and scalar dynamics?

Seek a concrete implication toward physical realization, a condition
necessary for zero, legal target-preserving descent, or coverage of all
hypothetical zeros. An equivalent encoding may make a new theorem accessible
without adding independent information; identify that gain precisely. If a
proposed use is absorbed by direct arithmetic, delimit that conclusion and
the missing connector. Define any earlier object and state the exact imported
hypotheses needed for your argument. There is no requirement to revive an
older framework or to retain the current one.

## Symbols And Corrected Imports

Temporal words have length $N$, weight $U$, zero-based one positions $p_i$:

```math
\rho(H)=\sum_{i=0}^{U-1}3^{U-1-i}2^{p_i(H)},\qquad
T_H(x)=\frac{3^Ux+\rho(H)}{2^N},\qquad \lambda_3=\log_2 3.
```

The signed shortcut $T$ has branches $x/2,(3x+1)/2$ for even/odd
$x$. Actual negative magnitudes use $\operatorname{MagStep}(y)=-T(-y)$,
whose odd branch is $(3y-1)/2$. Affine evaluation need not be an actual
itinerary. Magnitude one is fixed; positive one lies on $1\leftrightarrow2$.
The target remains $D\mid\rho(w)$, where

```math
n=u+z,\quad 0<z<u,\quad \gcd(n,u)=1,\quad D=2^n-3^u>1,\quad
|w|=n,\quad |w|_1=u,\quad n|w_{[0,t)}|_1-ut\ge0.
```

The prefix condition holds for $0\le t\le n$. Prime $D$ remains allowed.

Integration of the renewal return (TRA-S89–S94) required these distinctions:

- Affine length/count errors are uniform over histories and ranks.
  Fixed limiting density $\delta>1/\lambda_3$ and uniformly
  $\log y_N=o(k)$ at rank $k$ force repetition **by** the endpoint,
  which is itself periodic. Growing terminals alone imply neither finitely
  many terminal cycle types nor bounded transients.
- With finite terminals, terminal-cycle density below/equal/above $\delta$
  gives bounded rank/bounded transient/possible compensation. The last is
  not existence for every denser cycle. Actual magnitude paths
  $2^k\xrightarrow{0^k1^{2k}}1$ realize unbounded transient $k$.
- If all periodic terminals have density at most $\delta$, finite-renewal
  **containment** follows. Exact semilinearity additionally requires the
  complete history class with fixed finite integer affine grading offsets
  and no arbitrary rank filters. For integer rates $a,b>0$, $b/a=\delta$,
  offsets $(e_N,e_U)$, transient/phase composition $(N_i,U_i)$ and
  primitive cycle word $W_i$, solve
  $ak+e_N=N_i+\ell|W_i|$, $bk+e_U=U_i+\ell|W_i|_1$, $\ell\in\mathbb Z_{\ge0}$.
  Offset compatibility and soluble congruences are necessary; rank step
  is $|W_i|/\gcd(|W_i|,a)$, not automatically one.
  Counterexample to unrestricted semilinearity: from magnitude seven use
  $(101)^k1$ at powers-of-two ranks and $(101)^k$ otherwise.
  Admission filters require their own preservation theorem.
- Uncorrected drift tending to infinity is not the proved recurrence
  gate: odd-factor loss and terminal growth matter. Full positive-$D$
  rows have $u\lambda_3-n<0$. No zero-necessary negative representation
  or target-preserving repair was proved.

## New Local Theory: TRA-S95–S96

```math
S(N,U):=\operatorname{DistinctScore}(N,U)
=2^{-N}\prod_{j=1}^{U}\left(3-\frac1{2j+1}\right)
=\frac{3^U}{2^N}L(U),\qquad
0<L(U)\le\left(\frac3{2U+3}\right)^{1/6}.
```

Here $S,L$ are note-local scalar functions; $L(U)$ is the normalized
product defined by this equality. Empty products equal one. For an actual magnitude path with all
$y_0,\ldots,y_N$ distinct, $y_N\ge y_0S(N,U)$: its sorted odd departures
are at least $3,5,\ldots,2U+1$. This dominates the cutoff estimates,
but is not asserted optimal over actual paths.

The canonical periodic ceiling word
$w_j=\lceil(j+1)u/n\rceil-\lceil ju/n\rceil$ on every positive-$D$ row
has $S(N,U)<8/3$ for **every** finite segment, including multiple laps.
More generally, $U\le\alpha N+C$, $0\le\alpha<1/\lambda_3$, $C\ge0$ gives

```math
S(N,U)\le
3^C2^{-(1-\alpha\lambda_3)N}
\left(\frac3{2U+3}\right)^{1/6}.
```

This is a product, not a sum. These legal words are not established
members of a surviving observation class or the zero fiber. No actual
negative model or terminal/start bound is supplied.

## Exact Finite Supporting Outcomes

**Seed completion.** Exhaust $1\le c\le441$ at length 334, weight 219,
$\rho(P)=(c+7)3^{219}-7180\,8^{108}$,
$p_i(P)\ge p_i((101)^{108}1001100)$. Exactly these gaps pass:

```math
\{231,259,291,316,317,327,328,355,364,365,367,
369,375,392,399,401,409,420,421,425,441\}.
```

Imposing $3^s\mid c$, $s=0,\ldots,6$, gives $(21,8,2,0,0,0,0)$.
This completes the formerly unrun obligation, not a general carry theorem.

**Segments.** Let $M(w)=\max S(N,U)$ over all cyclic segments of lengths
$1,\ldots,n$. Complete necklace censuses give:

| $(n,u)$ | Necklaces | $\min_w M(w)$ | Counts with $M>2,3,5,17$ |
|---|---:|---:|---|
| $(21,13)$ | 9690 | $52/27$ | $(9689,9530,7656,1300)$ |
| $(22,13)$ | 22610 | $28/15$ | $(22584,21442,15280,1988)$ |

Both minima have one minimizer, the mechanical word.
Threshold one is automatic since $S(1,1)=4/3$.

**Policies and scalar absorption.** On $(22,13)$, $D=2599981$ and
the universal positive state window is $[1,312]$. For a rooted word set
$a_t=|w_{[0,t)}|_1$, $k=\min\{t:t+a_t\ge14\}$ and
$O_{b,c}(w)=(k,a_k,[\rho(w)/D]_{2^b},[\rho(w)/D]_{3^c})$;
rational residues use $D^{-1}$. G1 retains integers $x\in[1,312]$
matching these residues, the actual first-critical type, and all prefix
windows. Properness requires at least two necklaces and two canonical
phases $[\rho(w_{\mathrm{can}})]_D$ in every attained transcript,
including rejecting answers; $w_{\mathrm{can}}$ is the canonical rotation.

The all-proper $O_{1,4}$ query partitions 497420 rooted words into 604
answers. G1 retains 70 answers/71940 words: 68 singleton pin lists and
two pairs. At forward horizon $h\ge k$, extra queries disclose only
$w_j$, $j<h$, retaining pins predicting that bit. The scalar baseline
checks windows, remaining weight, premature repetition and, at every
$t\le h$, with $v_t=T^t(x)$, $L_t=22-t$,
$U_t=13-|\operatorname{Word}_t(x)|_1$,

```math
0\le U_t\le L_t,\qquad
3^{U_t}-2^{U_t}\le2^{L_t}x-3^{U_t}v_t
\le2^{L_t-U_t}(3^{U_t}-2^{U_t}).
```

$\operatorname{Word}_t(x)$ is the actual first $t$ parity bits.
The complete pre-rejection game comparison is:

| Scalar baseline | Answers alive beyond $k$ | Answers with a strictly earlier proper policy |
|---|---:|---:|
| As above | 10 | 7 |
| Also entry into $\{1,2\}$ | 9 | 2 |
| Also entry into $\{2^r:r\ge0\}$ | 4 | 0 |

All strengthened deadlines are at most 12. For example, pin 19 has a
proper two-bit policy at horizon 12 before its old scalar deadline 15,
but $T^{11}(19)=8$ already rejects it. This is forward depth, not total
work or an all-method lower bound.

For the preceding connected query, add $O_{1,5+w_0}$ one root later;
retain parents with every child proper and pins satisfying both G1
tests with successor $T(x)$. Its 40 surviving children contain 6024
rooted words/3892 necklaces. With all 22 bit positions available,
37 children close in one added query, three in two, none fail.
On their necklace union $\min M=8/3$, with 35 minimizers; counts above
$2,3,5,17$ are $(3892,3812,2804,262)$. This is a G1-survivor population,
not a population surviving the stronger scalar tests or certified
zero-compatible.

## Open Interpretation

The unsolved interfaces include actual negative-model construction,
terminal/start control, physical-family necessity and absolute-target
transfer. For $w=QH$ and a proposed positive cycle value $x_*$:

```math
\rho(QH)-Dx_*
=2^{|Q|}3^{|H|_1}\left(
T_Q(x_*)-\frac{2^{|H|}x_*-\rho(H)}{3^{|H|_1}}
\right).
```

An entrance-changing repair does not preserve zero. Conversely, these
finite absorptions do not close broader exclusion or method-limit routes.
What general structure is suggested by the combination, including outside
our present abstractions? Distinguish proved, conditional and falsified
claims; retain a counterfamily or precise missing hypothesis when a route
fails. If useful, specify one small adversarial compute discriminator and
the meaning of either outcome, but do not run computations.
