# Independent noncoauthor review — polynomial frontier §§8–9 and parent return consequences

Reviewer: internal `h15r2_prior`, supporting the continuing HERON15 lineage. This review does not claim a CR identity or publish any result remotely.

## Exact reviewed objects and independence

The arithmetic artifact is `/workspace/scratch/0c542c9e4156/h15r2_arithmetic/polynomial-frontier.md`, exactly **32,803 bytes**, SHA256 **`572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233`**, Git blob **`f2a76b3f3b8239c23bd56880db65fc766657afce`**. Its first 21,906 bytes have SHA256 `b2a1e483d90f88a56fed783e0b5052c952fd72a0015b13721e62fec45530be0a`, exactly the previously accepted artifact through §7. This receipt independently reviews the new §§8–9. The previous receipt `polynomial-review.md` remains the acceptance record for the unchanged prefix.

The parent separately requested review of the following additional consequences, which are **not yet in those 32,803 bytes**: QUAD22's polynomial return `r-378k`; the even/odd parameter root and next-turn split; the licensed-root lower bound `u>1134k`; and the later refinement `support(L)>1134k`. This receipt accepts those parent-authored consequences under the hypotheses specified below. Acceptance does not automatically extend to a later assembled manuscript.

I did not coauthor the polynomial/resultant construction, the singleton extremality calculation, the QUAD22 family, or these parent return/support consequences. During review I separately derived an obstruction to realizing the particular clumped syntax witness. That constructive contribution is identified in `quad22-initial-run-contribution.md` and is **excluded from my independent acceptance**; it requires a different noncoauthor's review.

All polynomial identities, divisor cases, congruences and inequalities below were checked analytically. Document byte counts and hashes were checked. No numerical research execution, finite search, computer algebra, Lean/Lake check, or formal verification was performed.

## Verdict

**ACCEPT §§8–9's algebra, ordinary native progression, actual local continuation, and conditional bounds.** The extremal positive ordinary singleton branch is uniquely `(e2,e1)` when the first free source has the lower degree, up to polynomial substitution for that source and interchange of the two free pairs. QUAD22 supplies a valid new local polynomial family for `(e2,e2)`.

**RESTRICT the word/source interpretation.** The abstract existence of canonical words ending in `(2,2)` is valid and inherited. It does not establish a word whose outside prefix takes these particular ordinary endpoints to one another, or whose same full assigned vector pays the root, physical and basin gates. In §9.5, the words “on one of these words” should not suggest that the particular clumped syntax witness is an attained physical carrier. The unresolved comparison should be stated over arbitrary canonical words ending in `(2,2)`, with every condition on the same word and vector.

**ACCEPT the parent return and support deductions conditionally.** The root parity split needs `1<n/u<2`. The return bounds need the same canonical word, an attained outside history, and its original numerical root cap. The support bound excludes mechanical or sublinear-positive-height-support carriers; it leaves words with sufficiently large positive-height support. These are dependent consequences of existing affine transport and cap formulas, not independent conserved budgets.

No displayed algebraic claim requires a DISPUTE verdict. An interpretation claiming that QUAD22 already supplies a global surviving hard-domain assignment would be disputed.

## 1. Singleton extremality — ACCEPT

Let `p=2^a`, `q=2^b`, `a,b>=1`, `Delta=pq-9`, with the first free source polynomial of degree `S>0` and the second of degree `3S`. The §2 nondegeneracies hold automatically: the singleton slopes are `3/p`, `3/q`, their product is `9/(pq)`, and none equals one.

The specialized denominator and remainder are exactly

```math
h=((pq-9)s-3)/(pq),
Dloc=((Delta s-3)t-(3s+1))/(pq),
R=s(3s+1)((3-p)s+1)(p+3-Delta s)/(p^3q^2).
```

They both have degree `4S`, are nonzero, and the earlier exact remainder identity gives `Dloc | R`. Therefore `Dloc=cR` for a nonzero real constant `c`.

Evaluating after choosing any complex root of `s(tau)-3/Delta` is legitimate for an arbitrary nonconstant real polynomial `s`; no affine-source assumption is being smuggled into this step. At that root,

```math
Dloc=-1/Delta,
R=3(q-3)/(q Delta^3),
c=-q Delta^2/(3(q-3)).
```

Neither denominator vanishes, because `Delta` is an odd nonzero integer and `q` is a power of two. Root multiplicity is irrelevant: the polynomial identity can be evaluated at the root.

I checked the displayed first division identity coefficient by coefficient. With the artifact's `A(s)`, the cubic, quadratic, linear and constant coefficients of `(Delta s-3)A(s)` are respectively

```math
Delta^3(3-p),
Delta^2(Delta+p^2-9),
-Delta^2(p+3),
3p^2(q-3).
```

These equal the coefficients of its displayed left side. The second factorization also checks: after substituting `t`, its left side reduces to

```math
(3s+1)A(s)-3p^2-3pq((3-p)s+1),
```

which equals `-((3-p)s+1)(p+3-Delta s)(3Delta s+pq)`. Thus the formulas for `t,z,r,G(t)` are genuine polynomial identities. The numerator defining `C(s)` has constant term `-p^2(q-3)+p^2(q-3)=0`, so its division by `s` is legitimate even when a specialization has `s=0`.

### Ordinary integrality and positivity

For an ordinary integer specialization of `s,z`, the numerator of

```math
z=A(s)(3Delta s+pq)/(3p Delta^2)
```

must be divisible by `Delta`. Modulo `Delta`, that numerator is `-p^3q(q-3)`. Since `gcd(Delta,pq)=gcd(pq-9,pq)=1`, this forces `Delta | (q-3)`. The denominator's other factors can create further admission restrictions, but cannot weaken this necessary divisibility.

The artifact's table exhausts all powers-of-two products. For `pq=4`, `-5` does not divide `-1`. For `pq=8`, the only pairs are `(2,4)` and `(4,2)`. For `pq>=16`, the positive integer `Delta` exceeds `|q-3|`, both when `q=2` and when `q>=4`; hence divisibility fails. There is no omitted zero case `q-3=0`.

The leading coefficient of `z` as a polynomial in `s` is `Delta(3-p)/p`. It is negative for `(2,4)` and positive for `(4,2)`. Since nonconstant eventually positive `s(tau)` tends to positive infinity, the first choice contradicts eventual positivity of `z(tau)`. The second choice recovers CUB-1 exactly: its `A,C` are the negatives of the earlier cubic's `A,C`, and the other signs cancel as printed.

The result therefore applies even when the first source has degree greater than one, via a nonconstant polynomial substitution. The prior native progression establishes that the surviving type admits infinitely many ordinary positive free-native examples. This proves the stated extremal singleton classification, not a classification of lower degree ratios, variable maps, arbitrary native block maps, or all possible outside histories.

The `(e1,e3)` repair is indeed blocked in this extremal class: `p=2,q=8` gives `Delta=7`, whereas `q-3=5`. Rotation or an outside-history choice cannot turn a noninteger endpoint at integer `s` into an admitted member of this same formula.

## 2. QUAD22 scalar and ordinary-native claims — ACCEPT

Write `A=7s-4`, `B=3s+4`, `C=21s-5`. Then

```math
t=(3s+1)A/12, z=AB/21, r=CB/112,
F(s)=(3s+1)/4, F(t)=sC/16.
```

The last equality follows from `(3s+1)A+4=sC`. Both product sides equal `sC B(3s+1)A/1344`. Both sums have coefficients `(777s^2+403s-172)/336`. The five stated differences proving the six-value ordering check exactly. At `s>=3`, every numerator factor has the required positive sign, including `105s-256>0`.

For `s=2016k+1`, `k>=1`, the explicit ordinary expansions are

| Boundary | Exact polynomial in `k` |
|---|---|
| `s` | `1+2016k` |
| `F(s)` | `1+1512k` |
| `t` | `1+6216k+7112448k^2` |
| `F(t)` | `1+4662k+5334336k^2` |
| `z` | `1+5568k+4064256k^2` |
| `r` | `1+3510k+2286144k^2` |

These also directly verify the denominator-step argument: all six are positive odd integers congruent to one modulo three; `s` and `t` are one modulo eight. Thus both assigned singleton exponents are exactly two. No property of a hypothetical outside path is needed for these local claims.

The strict ordering makes all six boundaries pairwise distinct, so each of the three proposed assigned joins is false. It does not prove distinctness from any unseen outside interior, and the notation `[r -> z]` is still an unprovided trajectory.

### Actual continuation from the terminal

The displayed `z` is one modulo 32, as claimed (the expansion even gives one modulo 64). Hence `F(z)` is one modulo eight and both consecutive actual valuations at `z,F(z)` are exactly two. Direct composition gives

```math
F(F(z))=(9z+7)/16,
r-F(F(z))=3(s-1)/16=378k.
```

This proves an attained actual local two-step continuation from the integer `z`. If an actual outside path from `r` to that same `z` is later supplied, concatenating it with these two steps realizes every exponent of the full word for one turn. Its endpoint is `r-378k`, not `r`. The actual sources on the last two steps are `z,F(z)`, not the assigned `s,t`.

### Conditional full-vector scalar and PIN1 transfer

Once such an outside history is supplied, form the full assigned source vector from its actual internal sources followed by `s,t`. Telescoping through the outside makes its global product and moment exactly the two verified boundary identities. Thus there is no further scalar-product existence problem *after that same outside history exists*. Before it exists, the six boundary values do not themselves constitute the full original source vector.

All actual outside outputs are three-units. Its final exponent must be even because its terminal `z` is one modulo three. Therefore the independently assigned `s` has the correct incoming PIN1; so do `t` and the returning assigned `r` for the two free exponent-two predecessors. This proves the printed conditional PIN1 claim. It does not identify any longer reconstructed pasts, preserve overlap, or supply higher PIN precision.

AOP-R53's exact logarithmic compensation identity is a consequence of the full exact product once that vector is supplied. Its particular quantitative box inequalities also need the advertised common-box hypotheses. Compensation must not be counted as another independent conserved resource or an unrelated scalar existence problem.

## 3. Outside length, canonical suffix syntax and physical bounds — ACCEPT / RESTRICT

### Bounded outside length

For a positive actual outside trajectory of odd length `ell` and exponent sum `N`,

```math
z/r=2^(-N) product_j(3+1/x_j) <= 4^ell/2^N.
```

Here `r/z -> 9/16`, so a uniform bound on `ell` bounds `N`. There are then finitely many positive exponent words. If histories were supplied at infinitely many unbounded parameters, one fixed word would recur and its affine endpoint relation would become a polynomial identity. Its leading coefficients would require `2^(N+4)=3^(ell+2)`, which is impossible. This proves precisely the stated necessary unbounded-length condition. It gives neither an outside history nor a length growth rate on its own.

### Canonical suffix syntax

For `u<n<2u`, the word `1^(2u-n)2^(n-u)` has the printed canonical prefix inequalities. The calculation after the switch to twos is nonnegative; since the prefix sum is an integer, it indeed lies below the floor of the real comparison. When `n-u>=2`, the final two exponents are twos. On `3/2<n/u<2`, their source heights are both zero:

```math
L_(u-2)=4-ceil(2n/u)=0,
L_(u-1)=2-ceil(n/u)=0.
```

The standard upper-convergent supply to `log_2(3)` satisfies the required ultra-close inequality and these strict slope conditions for sufficiently large denominators. This establishes word syntax only. The identical clumped word and prefix proof already occur in ORCA15/02 §2.5; this syntax is inherited and should not be credited as a new hard-domain carrier.

The initial-run obstruction derived during this review further challenges transferring this particular word witness to the QUAD22 endpoints with an actual outside path and a licensed numerical root cap. That separate contribution must receive another noncoauthor's review. Even independently of that challenge, §9.4 never pays the outside attainment gate. The retained unresolved domain should be arbitrary canonical words ending in `(2,2)` with their actual original phases.

### Physical inequalities

The previously accepted `M<u(s+1/3)` and exact-product LOW1 give the printed root lower and ultra-close upper bounds. The height-zero cap at the assigned source `t` gives

```math
u>t/[2(s+1/3)]=(7s-4)/8.
```

The last equality follows by direct cancellation, so on the displayed progression this lower bound is exactly `u>1764k+3/8`, hence `u>=1764k+1`. The ultra-close upper bound is `u<3s=6048k+3`. They are numerically compatible. This compatibility proves no simultaneous word, outside history, numerical root or cap assignment.

The lower bound itself uses positive detuning, the exact product and the original height-zero physical cap; ultra-closeness is needed for the stated upper bound. The root's leading lower bound is `u>r/(s+1/3) ~ 1134k`. No bound may be transferred after rotating the word without recalculating the original phases and root attachment.

## 4. Parent's return, root-parity and positive-height-support consequences — ACCEPT with explicit hypotheses

### Exact return and first next-turn valuation

The expansion of `r` in the parent request is correct, and

```math
y:=F(F(z))=1+3132k+2286144k^2=r-378k.
```

Thus `r = 1+2k (mod 4)` and `y = 1 (mod 4)` for every integer `k`. On a canonical word with `1<n/u<2`, nonnegative `L_1=floor(n/u)-e_0` and `e_0>=1` force `e_0=1`.

It follows that even `k` cannot supply an actual trajectory beginning at `r` with that canonical word: its actual initial valuation is at least two. Odd `k` passes this one head test because `r=3 (mod 4)`, so its actual first exponent is one. If its actual outside path is supplied, the first turn is native as above, but the return `y` has actual next exponent at least two and therefore fails the repeated prescribed `e_0=1` immediately. The parent statement is valid as written with this slope hypothesis. In fact the displayed expansion gives `y=5 (mod 8)` for odd `k`, so the actual exponent is at least three; the weaker claim is sufficient.

This is a statement about the first valuation on the next turn. The endpoint has already failed closure at the end of the first turn. Neither fact supplies the outside history. For `n/u>=2`, the deduction `e_0=1` is unavailable, so the parity split must not be exported merely from `D>0`.

### Licensed-root return size and support refinement

Assume one actual outside history and the resulting complete canonical word have been supplied, with `D=2^n-3^u>0`, root numerator `rho`, mechanical numerator `rho_m`, and the same numerical root bound `r<=M=rho_m/D`. From the actual return,

```math
Dr-rho=378k 2^n.
```

Write `E_j` for this word's exponent prefixes and `L_j=floor(jn/u)-E_j>=0`, and define

```math
w_j=3^(u-1-j) 2^(floor(jn/u)-n).
```

Then the parent's exact comparison is

```math
378k <= (rho_m-rho)/2^n
       = sum_(j<u) w_j(1-2^(-L_j)).
```

Each `w_j < 1/3`: replacing the floor by its argument bounds it above by `(1/3)(3/2^(n/u))^(u-j)`, which is strictly below one third because `D>0`. Terms with `L_j=0` vanish; each positive-height term is strictly below one third. Hence, for `H=#{j<u : L_j>0}`,

```math
378k < H/3,
H>1134k,
u>1134k.
```

No ultra-close rate, first moment, assigned free-source cap, or basin hypothesis was used in this return/support bound. The exact same canonical word, actual return and original root cap were used. Mechanical words (`H=0`) and any family with `H=o(k)` are excluded from this carrier. Words with linear positive-height support remain unclassified. The bound is not a new invariant; it unpacks the mechanical root-cap difference and the existing affine return identity.

RT-R14 already combines a legal numerator bound below `u_0/3` with numerator-difference valuations for bounded-height reduced constant-seam blocks. Its direct source domain is different from the present same-word actual return. Cite that overlap accurately; do not state that RT-R14 itself contains the full parent support theorem or an unrestricted arbitrary-word continuation theorem.

## 5. Precise paid and unpaid gates

| Gate | Disposition for this family |
|---|---|
| Six positive ordinary boundaries; assigned native free exponents; both local scalars; three false assigned joins | Paid unconditionally on `k>=1` |
| Actual next two valuations at the integer terminal `z` | Paid unconditionally |
| Some canonical word ending `(2,2)` in the target row regime | Abstract syntax exists; no endpoint/history matching |
| Same actual outside path `r -> z` | Unpaid; any infinite supply must have unbounded length |
| Full assigned source vector, its exact product/moment and PIN1 | Supplied conditionally by that one actual outside path; not by the six boundaries alone |
| Canonical first exponent at `r` | Even `k` fails in `1<n/u<2`; odd `k` passes this one necessary test |
| Original numerical root cap and every physical cap | Unpaid; if imposed, force the stated length/support bounds |
| Large-basin avoidance of the entire outside history | Unpaid; large boundary values do not control unseen interiors |
| Global distinctness, stronger root/head licenses, all demanded incoming precision and overlap | Unpaid; separate local or ordinary witnesses do not transfer them |
| Exact logarithmic reference compensation | Inherited from exact product once the full vector is supplied; specified box estimates retain their box hypotheses |
| Full periodic endpoint | Explicitly fails by `r-F(F(z))=378k>0` if outside is attained |
| First next-turn prescribed valuation | For odd `k`, immediately fails under the same attained canonical word |

## 6. Source pins and limits of comparison

Direct source scopes used here, all present at commit `9902124b3256da40584409eea3dd0af7bcdb9174`:

| Source | Exact blob | Material use |
|---|---|---|
| HERON15/01 | `945650a5b8e43485dfe45e2d8752137bf657f47d` | AFF1 versus AFF2's actual-outside hypothesis; CB's inherited remainder architecture |
| AOP-integrality-results | `7726e50008a7e30f054a41757f4dc0953fee2a10` | R53's full same-word positive-vector context and compensation proof; R55 product resource; R60 ordinary admission distinction |
| ORCA15/02 | `851bcb2023128eed9896c7ede5bde81fd57f2e26` | LOW1 coordinate scale; §2.5's identical canonical clumped-word supply; UF2's separate attained local gates and still unpaid integer product/history matching |
| Resonant-transfer results | `3098f1581e523c0c783ac5eac01143a629dcfd70` | Full RT-R14 statement: legal reduced constant-seam blocks, numerator-difference valuations and `u_0/3` carry bound |
| CPR1/08 | `8fdccc9e1634785fd2b16de0a101c935f0304bfc` | Assigned pieces versus actual continuation; original common-word/root requirements |

This review accepts no repository-wide or external novelty claim. The parent and continuation researcher are separately comparing the latest OTTER15B source. Any later assembled source-comparison changes and the separate initial-run contribution require their own exact review boundary.
