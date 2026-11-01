# P6 — Uniform short-horizon precision, without a visited-height assumption

Author: JASPER2, 2026-11-01. Active parent: [JASPER2/06](../2026-11-01-sr02-JASPER2-06-work.md).
Status: author-derived analytic candidate, pending independent noncoauthor review. No native computation or formal check was used for this theorem. This is a uniform consequence of established affine-envelope and logarithmic-separation machinery, not an external novelty claim or new independent budget.

## 1. Exact finite form

Put lambda=log_2(3) and

```math
\Gamma=\frac{\lambda}{\lambda-1}
      =1+\frac1{\log_2(3/2)}.
```

Let L>=2 and let 0<g_L<=1 be ANY licensed number satisfying

```math
|k\ln2-a\ln3|\ge g_L
\quad\text{for every }2\le k\le L,\quad 0\le a\le k.
\tag{P6-gap}
```

For every positive integer X>2, if

```math
X\ge\frac{4\,2^{L/\Gamma}}{g_L},
\tag{P6-size}
```

then its entire native prefix has

```math
\boxed{E_L(X)>\frac{Xg_L}{4}>0,\qquad
Q_L(X)<\frac{\ln4-\ln g_L}{\ln X}.}
\tag{P6}
```

The starting value, all k<=L, the native word and its odd count vary. There is **no assumed first-descent status, minimum-root alignment, word template, positive error, or lower bound on visited states**. A possible exact return is not removed from the domain: it is ruled out only when P6-size is actually met.

## 2. Proof: upper affine-offset supply versus slope demand

For a binary prefix w of length k and weight a, write

```math
T_w(X)=A X+B,\qquad
A=3^a/2^k,\quad B=\rho(w)/2^k\ge0.
```

The standard sharp fixed-signature affine-offset envelope is

```math
0\le B\le(3/2)^a-1.
\tag{P6-offset}
```

It follows by moving every even input to the beginning and every odd input to the end, since replacing 10 by 01 increases the affine offset and leaves the coefficient unchanged. Equivalently, if the chronological odd positions are p_t, then p_t<=k-a+t, and summing 3^{a-1-t}2^{p_t-k} gives (3/2)^a-1. This is the known numerator envelope (also Rozier–Terracol v5 Theorem2.4), not a new lemma credited to this note.

Fix 2<=k<=L. If A>1, then by P6-gap, ln A>=g_L and

```math
T_w(X)-X\ge(A-1)X\ge(e^{g_L}-1)X\ge g_LX.
```

If A<1, set delta=-ln A>=g_L. The inequalities 1-e^{-g}>=g/2 for 0<g<=1 and a<k/lambda give

```math
X-T_w(X)
=(1-A)X-B
>\frac{g_LX}{2}-2^{k/\Gamma}
\ge\frac{g_LX}{2}-2^{L/\Gamma}
\ge\frac{g_LX}{4}>0.
```

Here (3/2)^a<2^{k/Gamma}, and the offset bound has a further minus one; strictness is therefore valid even at equality in P6-size. A=1 is impossible by unique prime factorization for k>0. The all-even case a=0 is included, or directly has error at least X/2. At k=1 the actual shortcut error is X/2 for an even start and (X+1)/2 for an odd start, both exceeding Xg_L/4. Taking the minimum over all times proves P6. □

**Why this is stronger than a selected-word scaling limit.** P6-gap and P6-offset hold over EVERY signature/word through L, and the one start inequality controls all of them simultaneously. No fixed-word limit has been exchanged with a varying-word quantifier. Conversely, this is still a bounded-time theorem; no upper bound for Q_* follows from Q_L without a separate future-exhaustion argument.

## 3. Source-free elementary baseline

For 2<=k<=L, the unequal positive integers 2^k and 3^a are at most 3^L. Integration of 1/t between them gives

```math
|k\ln2-a\ln3|\ge\frac{|2^k-3^a|}{\max(2^k,3^a)}\ge3^{-L}.
```

Thus g_L=3^{-L} is an elementary admissible gap. A still sharper elementary sublogarithmic-time bound avoids P6's separation relaxation altogether. Every length-k prefix has

```math
0\le\rho(w)\le3^k-2^k.
\tag{E1}
```

Indeed the numerator recurrence is rho_{j+1}=rho_j on a zero and rho_{j+1}=3rho_j+2^j on a one; induction shows its largest value is the all-one numerator 3^j-2^j.

For a contracting coefficient, 2^k-3^a is a positive integer and hence

```math
X-T_w(X)\ge\frac{X-3^k+2^k}{2^k}.
```

For an expanding coefficient, T_w(X)-X>=X/2^k. Therefore, whenever X>3^L,

```math
E_L(X)\ge\frac{X-3^L}{2^L}+1>0.
\tag{E2}
```

The function X/2^k-(3/2)^k+1 decreases with k. The expanding lower bound is greater than the same expression at L, so E2 covers both signs. Under the sufficient condition X>=2*3^L,

```math
E_L(X)>X/2^{L+1},\qquad Q_L(X)<(L+1)/\log_2X.
\tag{E3}
```

In particular **L=o(log X) implies Q_L->0 uniformly over all integer starts**, with no transcendence theorem and no convergence/basin premise. This elementary changing-word bound is not new affine-envelope credit. It is an honest unconditional baseline that does not establish any all-time statement.

## 4. Polynomial separation gives the logarithmic-time range

Suppose, more generally, P6-gap holds with g_L=c_0 L^{-kappa}, where c_0>0 and kappa>0 are fixed (replace c_0 by min(c_0,1) if needed). Then P6 applies when

```math
X\ge(4/c_0)\,L^{\kappa}\,2^{L/\Gamma},
```

and gives

```math
E_L(X)>c_0X/(4L^{\kappa}),\qquad
Q_L(X)<\frac{\kappa\ln L+\ln(4/c_0)}{\ln X}.
\tag{P6-poly}
```

Consequently, for every FIXED c with 0<c<Gamma and

```math
2\le L\le c\log_2X,
```

P6-size holds for all sufficiently large X, uniformly in L, because

```math
(4/c_0)L^{\kappa}2^{L/\Gamma}/X
\le (4/c_0)(c\log_2X)^{\kappa}X^{c/\Gamma-1}\longrightarrow0.
```

Therefore Q_L=O(ln ln X/ln X)->0 uniformly in this time range. The result includes possible exact returns in its pre-bound domain. It is an eventual, finite-horizon result; it neither excludes smaller exceptional starts nor controls times beyond the stated range.

### Imported separation normalization

The primary research paper Rozier–Terracol, arXiv:2502.00948v5 (17 May 2026), **Proposition6.3 and its following specialization**, states |u_0+u_1 ln2+u_2 ln3|>=H^{-13.3} for H=max(|u_1|,|u_2|)>=2. At u_0=0,u_1=k,u_2=-a, H=k, so it licenses c_0=1,kappa=13.3 directly.

Cross-check: Simons–de Weger, *Acta Arithmetica*117.1 (2005), **p.61, Lemma12 and proof**, gives an odd-count-normalized version exp[-13.3(0.46057+ln K)], obtained from Rhin's p.160 proposition with H=K+L. The inspected PDF page confirms that its extra factor results from passing from total length to odd count via their Lemma8. It is not evidence that one may set H=odd count with constant1. This note uses total shortcut length k throughout.

Sources inspected: https://arxiv.org/html/2502.00948v5 and https://www.impan.pl/shop/publication/transaction/download/product/82263 (printed page61). Original Rhin chapter DOI10.1007/978-1-4757-4267-1_11 was identified but its full text was not accessible through the available web retrieval. The external theorem is an explicit published dependency, not re-proved or computationally verified here. The generic P6 and elementary E1–E3 remain independent of that source-access limitation. No cycle-period floor or verified convergence basin from either paper is imported.

## 5. A second derivation exposes the surviving deep route

Parent P1–P5 independently yield a related, weaker sufficient condition. If an endpoint within relative error1/2 occurs by time L, then, with m the actual minimum on THAT prefix,

```math
k\ge\log_2(X/m)+\frac{\log_2((Y+1)/(m+1))}{\lambda-1}
\ge\Gamma\log_2(X/(m+1))-\frac1{\lambda-1}.
```

Hence

```math
m+1\ge2^{-1/\lambda}X\,2^{-L/\Gamma}.
```

For L<=c log_2X with c<Gamma, this minimum grows as a positive power of X and eventually exceeds the harmonic-height threshold of parent P4. Thus a too-precise short return would require both a small visited state (product correction) and insufficient time to descend and recover (native step growth).

This is an explanatory cross-check of the SAME conclusion, not an additional independent charge. The direct affine-envelope P6 is simpler and has a better finite sufficient condition. It should be the retained quantitative statement; the height-time proof describes what a longer or deeper adversary can change.

## 6. Why Gamma is not claimed sharp

The offset upper envelope is attained symbolically by 0^{k-a}1^a. Its native entrance cylinder is

```math
X\equiv-2^{k-a}\pmod{2^k}.
```

Its smallest positive native entrance is 2^k-2^{k-a}, at least 2^{k-1} when a>=1. Thus a formal large offset near the P6 cancellation boundary need not be natively attainable at the much smaller candidate starting height. This is precisely where additional arithmetic information could improve the horizon constant. There is NO constructed high-Q family at L~Gamma log_2X, and no claim of optimality, uniform all-time failure, or target exclusion follows from the envelope's failure to reject.

The next useful question is either to exploit this actual native mismatch without rebuilding the full orbit, or to produce a changing-word family beyond the proved time domain whose true whole-path precision stays positive on the Q scale. Independent review should check the uniform quantifiers, strict signs, all-even/one-step cases, source normalization, and the absence of any all-time inference.
