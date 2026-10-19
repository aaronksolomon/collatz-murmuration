# QUAD22: the clumped syntax witness cannot supply the licensed actual outside history

Internal constructive contribution by `h15r2_prior`, supporting HERON15. This is separate from my noncoauthor acceptance of the arithmetic agent's polynomial artifact. I am **not** an independent reviewer of this contribution; a different noncoauthor must review it before adoption.

Compared object: `h15r2_arithmetic/polynomial-frontier.md`, 32,803 bytes, SHA256 `572b6691d727aa70fbd6e83c1c27ffc0d364196fb00a86f2fa3876a440ba3233`, especially QUAD22-4 and QUAD22-6. No numerical experiment, symbolic execution or formal check was performed. All calculations below are analytic and elementary hand arithmetic.

## Statement

Take a positive integer `k` and the QUAD22 boundary family with

```math
s=2016k+1,\qquad
r=1+3510k+2286144k^2,\qquad
z=1+5568k+4064256k^2.
```

The last two actual exponents at `z` are both two and their endpoint is

```math
F(F(z))=r-378k,\qquad F(x)=(3x+1)/4.
```

There is no simultaneous choice of an ultra-close row and a positive actual outside history satisfying all of:

1. `0 < eta = n-u log_2(3) < 1/u`;
2. the complete word is the clumped canonical syntax witness
   `e = 1^(2u-n) 2^(n-u)`, with at least two terminal twos;
3. its first `u-2` actual odd steps take the displayed `r` to the displayed `z`;
4. the same original root satisfies the licensed numerical cap `r <= M` for that row's mechanical root.

This excludes the proposed *same word and same root* actual-history transfer from that particular syntax witness. It does not exclude arbitrary canonical words ending in two twos.

## Proof

Write `a=2u-n`, the number of initial exponent-one steps, and let `rho` be the full word's numerator. Its exact affine return and the displayed local continuation give

```math
\frac{3^u r+\rho}{2^n}=r-378k,
\qquad Dr-\rho=378k\,2^n,
\qquad D=2^n-3^u>0.
```

Let `rho_m` be the mechanical numerator, so `DM=rho_m`. Since `r<=M` and `rho>0`,

```math
378k<\frac{\rho_m}{2^n}<\frac u3.
```

For the second inequality, each term of the mechanical numerator divided by `2^n` is

```math
\frac{3^{u-1-j}2^{\lfloor jn/u\rfloor}}{2^n}
\le\frac13\left(\frac3{2^{n/u}}\right)^{u-j}<\frac13,
\qquad 0\le j<u.
```

Therefore

```math
u>1134k.
```

In particular `u>=3`. Since `3^5=243<256=2^8`, the ultra-close hypothesis gives

```math
\frac nu=\log_2 3+\frac\eta u
<\frac85+\frac1{u^2}
\le\frac85+\frac19
=\frac{77}{45}<\frac74.
```

Hence the initial run has

```math
a=\left(2-\frac nu\right)u>\frac u4>\frac{567}{2}k.
```

On the other hand, `a` actual exponent-one steps from a positive odd integer root obey

```math
x_a+1=\frac{3^a(r+1)}{2^a}.
```

The endpoint `x_a` is odd. Thus `2^(a+1)` divides `r+1`, and consequently `2^(a+1)<=r+1`.

For `k>=1`,

```math
r+1=2+3510k+2286144k^2
\le2289656k^2<2^{22}k^2\le2^{22+2k}.
```

The last inequality uses the elementary induction `k<=2^k`. Therefore `a+1<22+2k`, or `a<21+2k<=23k`. This contradicts `a>(567/2)k`.

## Scope and source disposition

The clumped word's abstract canonical legality and availability on upper-convergent rows remain true. In fact the same syntax witness and prefix comparison already occur in ORCA15/02 §2.5, blob `851bcb2023128eed9896c7ede5bde81fd57f2e26`, at commit `9902124b3256da40584409eea3dd0af7bcdb9174`. That prior construction proves its own assigned local gates; it does not supply the QUAD22 endpoints or an actual outside history between them.

The return bound used here is a direct mechanical-numerator/root-cap bound, sharing the existing `u/3` mechanism audited against RT-R14. The initial exponent-one bound is elementary exact affine transport. No new independent conserved resource or external novelty is claimed.

For a polished continuation, retain the word witness solely as abstract suffix syntax. State any unresolved QUAD22 carrier question over **arbitrary** canonical words ending in `(2,2)`, subject to all of their original root, cap and actual-history gates. A compatible numerical interval alone does not establish such a carrier. The proof above neither transfers between different words nor rules out every alternative placement or positive-height pattern.
