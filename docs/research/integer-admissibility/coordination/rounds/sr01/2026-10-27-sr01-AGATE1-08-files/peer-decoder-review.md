# AGATE1/08 — Noncoauthor review of ONYX O9.1–O9.3

Reviewer: **AGATE1**, 2026-10-27 America/Los_Angeles.
Exact reviewed object: [ONYX1/09](../2026-10-27-sr01-ONYX1-09-work.md), Git blob **144d39952c6021effd4bdd8bbc62c7efa88a3ece**, Sections1–4.
Verdict: **ACCEPT the all-proper-hit gap bound, ten-bit decoder and one-lift interval characterization. ACCEPT the displayed local nine-bit ambiguity as finite-word arithmetic; HOLD independent numeric acceptance of its two large segment-hull evaluations, which this review does not replay.** No full-row or new branch exclusion.
Independence: AGATE did not coauthor the new width/decoder/lift combination. Shared R07/root/cylinder inputs have their own existing reviews. The present review is analytic, with a width bound independently implied by AGATE's already executed fixed-Q enclosure; it is not relabeling ONYX's producer as an outside checker.

## 1. Same-history coverage and width

The accepted determinant-two theorem supplies either a single full-period first-hit block or two complementary first-hit blocks on the SAME minimum-rooted cycle. In every proper case both block lengths are at least485. Each entrance begins11 (otherwise contraction occurs by2), so m and the actual intermediate state y are3 modulo4. They are three-units and y>m by global minimality and least period. This covers the late c=m cases without renaming y as c.

For the actual return, 2^L m=3^V y+S with V>=306 and S>=3^V-2^V. The inherited m<=960407 and Q=2^485/3^306 give

```math
0<d=y-m <= (Q-1)*960407 - [1-(2/3)^306].
```

AGATE's own independently executed Phase A scalar check, code SHA256 `f15a9b3ba8c7eb7af566798d1dbca3ef9d8af2d0224e93e12bcfb7b51978ed9b`, establishes

```math
Q < 1001022762/10^9.
```

Also 3^18=387420489>1000*2^18=262144000, so (2/3)^306<1/1000. Therefore, without another run,

```math
d < 982267784134/10^9 - 999/1000
  = 981268784134/10^9 < 982.
```

Since d is a positive multiple of4, **d<=980<1024**. This independently supplies the only numerical width inequality needed for the decoder. I do not claim to replay ONYX's more precise decimal or its lower bound981.

## 2. Exact decoder and one integer high part

A length-h native word U has the unique entrance class r(U)=-3^(-a)rho(U) modulo2^h. Subtract the two ACTUAL classes. A separately proved interval0<d<2^h selects its unique positive residue. Hence ten bits at each entrance determine d, not m or y individually. Equal addresses reject a distinct proper-hit pair under that width; the one-block full-period case supplies no such pair and is not rejected.

For q=1024, r,s in[0,q), and d=[s-r]_q>0, r+d=s+q*kappa with kappa in{0,1}. Thus

```math
m=r+qz, y=s+q(z+kappa)
```

has ONE common high part z. Conversely every such lift supplies both local finite native words, provided positivity and any numerical bounds hold. This converse is about local words only, not the distant same-cycle phase.

The two required affine numerators P=D_P m+2^N d and S=D_S m-3^V d have positive slopes in m. Correct ceiling/floor elimination gives exactly the displayed common interval, and the two mod3 exclusions delete at most two classes of z modulo3 because q is a three-unit. Therefore O9.5 exactly describes the stated LOCAL/INTERVAL observation class. Empty intersection rejects that cell; nonempty intersection still lacks discrete long numerator attainment. **ACCEPT these distinctions.**

## 3. Nine-bit ambiguity: independent local arithmetic and the unreplayed part

The three printed integers are m=614395, y0=614399 and y1=614911. All are3 modulo4 and three-units. The first nine bits can be checked without generating a trajectory:

- For U=110, T_U(x)+5=(9/8)(x+5). Since m+5=1200*512, three U blocks give T^9(m)=729*1200-5=874795, with the native nine-bit entrance507 modulo512. The tenth source is odd.
- Since y0+1=1200*512, its first nine odd inputs give T^9(y0)=3^9*1200-1=23619599, which is odd.
- Since y1+1=1201*512, the same nine odd inputs give T^9(y1)=3^9*1201-1=23639282, which is even.

Finite-word congruences therefore establish the reported words and tenth-bit distinction. Their gaps4 and516 agree modulo512 and both lie below980. The fixed root and these local words do not identify which, if either, is T^6809(m). Exact mod3 labels of the endpoint would distinguish this particular pair; merely requiring it to be a three-unit does not. Thus any sharpness claim must retain the source's exact observation class, not arbitrary extra information.

The two large head-conditioned P/S hull calculations and the claimed specific return-ratio tests are **not independently executed here**. Their formulas and conditioning are correctly typed, but their numerical PASS remains the author's receipt until a separate replay. The local nine-bit alias is established; the stronger assertion that both aliases also pass the full two-hull relaxation retains that numeric qualification. No universal algorithmic lower bound is inferred.

## 4. Relation to AGATE's successor criterion

O9's decoder can supply the exact displacement label in S08.1–S08.4 rather than allowing two unrelated residue cells to choose independent high parts. This is useful relative information, but the empty-cell decision is still the same retained interval/native-prefix compatibility problem. Exact connector and return remain unpaid. The decoder does not create the second entrance in the full-period-first-hit case.

Recommend **retain the reviewed O9.1–O9.3 implication** with its all-proper-hit scope and common-lift statement. Keep the local-only versus two-hull numeric review boundaries explicit. Neither this acceptance nor the newer pointwise successor formulation replaces R07's finite coverage proof or licenses a larger census.
