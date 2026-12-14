# CF01 — Which words close in the carry-free model, and why

**Determine which rows of the carry-free Collatz maps carry primitive cycles, and find the mechanism.** The first target is the map with multiplier $x^2+x+1$ over $\mathbb F_2[x]$ on rows that are not powers of two: prove that no primitive cycle exists there, on an infinite family of rows, or construct one. Every principal result should say which implication it advances, which rows remain uncovered, or which proposed rule it refutes. This is a discovery objective.

This direction is frozen from the first claim commit of the round. The [pre-launch note](2026-12-13-cf01-CLDC1-02-int.md) records its Git blob; record the blob you read in owned work. A change of mission is a new direction.

## Why this model

Over the integers, a rooted parity word $W$ has a rational root $\xi_W=\rho_W/D_W$ and a native entrance, and the open phenomenon is that the two separate on long words. Deleting carries from $3n+1=n+2n+1$ turns the shortcut map into a map on $\mathbb F_2[x]$ in which every LR03 object has an exact analogue. For the multiplier $x+1$ the conjecture is a theorem. For $x^2+x+1$ both outcomes occur. The model is therefore a place where the separation question can be decided completely on some rows, and where a proof of absence would be a single-residue avoidance theorem of the kind the integer problem lacks.

The guiding intuition, to be challenged: *a row carries primitive cycles exactly when its word count exceeds its residue count, which here requires a deep Frobenius collapse of the determinant.* The alternative is a rigid algebraic rule that the count does not see.

## Objects

For $m\in\mathbb F_2[x]$ with $m(0)=1$: $T_m(f)=f/x$ if $f(0)=0$ and $T_m(f)=(mf+1)/x$ if $f(0)=1$. For a word $W$ of length $n$ with odd steps at positions $p_0<\cdots<p_{u-1}$,

```math
T_W(f)=\frac{m^uf+\rho_W}{x^n},\qquad
\rho_W=\sum_{j=0}^{u-1}x^{p_j}m^{u-1-j},\qquad
D_W=x^n+m^u,\qquad\xi_W=\rho_W/D_W .
```

$W$ is a *cycle word* (zero word) when $D_W\mid\rho_W$. It is *primitive* when it is not a proper power. $Z(u)$ counts rooted zero words on a row.

For $m=x^2+x+1$ write $t=x+1$. Then $x+m=t^2$, $x^2+m=t$, $m+1=xt$, a cycle needs $n=2u$, and for $u=2^kj$ with $j$ odd

```math
D_{2u,u}=\bigl(x^{2j}+m^j\bigr)^{2^k},\qquad\deg D_{2u,u}=2u-2^k .
```

A row is *shallow* when $u$ is not a power of two and $v_2(u)$ is small.

## What is known

K0–K6 are candidate imports from CLDC1/01 §6 and CLDC1/02 §5 with no independent review, except that a short proof of K0 is now displayed in LS01. K7 comes from LS01 and is cross-family reviewed. Checking K1–K3 is the first common task.

| | Statement | Kind |
|---|---|---|
| K0 | For $m=x+1$ every nonzero polynomial reaches $1$. | External theorem |
| K1 | $T(xg+\varepsilon)=m^\varepsilon g+\varepsilon t$; on a cycle $tG_0+t^2G_1=u\,x$. | Elementary |
| K2 | No cycle has odd $u$: $\rho_W\equiv u$ and $D_W\equiv0\pmod t$. | Elementary |
| K3 | $1^u0^u$ is a cycle word exactly when $u=2^k$, $k\ge1$; the cycle point is $t^{u-2}$. | Short proof |
| K4 | $Z(u)$ for $2\le u\le28$ (even) and odd $u\le23$. Primitive cycles occur exactly at $u=2,4,8,16$: $1,1,5,587$ of them. | Exact computation |
| K5 | An orbit search over least elements of degree at most 22 found cycles with $u\in\{2,4,8,16,32,48,64,80,96,128,160,192,224,256,352,480\}$. | Non-exhaustive computation |
| K6 | Under a uniform-residue model the ten even rows $6\le u\le28$ that are not powers of two expect about $1.9$ primitive cycles in total; none occurs. | Heuristic comparison |
| K7 | On $\mathbb F_2[[x]]$ every $T_m$ is conjugate to the full shift by parity coding, so every word has exactly one periodic point there, $\rho_W/D_W$. The cycle question is whether that point is a polynomial. The same holds for the integer map on $\mathbb Z_2$, and one map on $\mathbb Z[[X]]$ covers both at every step. | [MISTRAL1/01](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md) Lemma 0, Proposition 1; reviewed in [SIROCCO1/02](../ls01/2026-12-13-ls01-SIROCCO1-02-rev.md) |

## The common question

**Let $u=2^kj$ with $j>1$ odd. Does $T_{x^2+x+1}$ have a primitive cycle on row $u$?**

Start with $k=1$, where $D=D_j^2$ and the word count is below the residue count for $u\ge6$. Then $k=2,3$. The target is a statement for all $j$ at fixed $k$, or for an explicit infinite family. A finite list of rows is evidence and never the result. K5 says cycles exist at $u=48=16\cdot3$, so no rule can forbid all rows that are not powers of two.

Every seat first attempts this question independently. Methods are open.

## Secondary targets

- **S1.** The exact count $Z(2^k)$, or its asymptotics with an error term. The condition is $t^u\mid\rho_W$.
- **S2.** Words with a bounded number of valleys, extending K3.
- **S3.** Other multipliers and other small fields: where do analogues of K2 and K3 hold, and which rows close?
- **S4.** For each closed statement, the integer analogue and what replaces the degree and the Frobenius collapse there.

## Controls and cautions

- A mechanism that forbids cycles on shallow rows must still allow them on rows $2^k$ (K3) and at $u=48$ (K5).
- Absence on finitely many rows is what the uniform model already expects with probability about $0.15$ (K6). Do not promote a finite pattern.
- When words are fewer than residues, an equidistribution or Fourier estimate cannot decide a single residue ([CLDC1/01 §2.1](../lr03/2026-12-11-lr03-CLDC1-01-rev.md#21-entropy-fewer-words-than-residues)). The same limit applies here on shallow rows.
- The model has no carries and no irrational detuning. No claim transfers to the integers without a stated bridge.
- **The partner is not canonical.** With digits $\{0,1\}$, deleting carries pairs $3n+1$ with $m=x+1$ and $7n+1$ with $m=x^2+x+1$. But every $m\equiv1+x\pmod{x^2}$ shares a common cover with $3n+1$, including $x^2+x+1$ through $3=4-2+1$, and these partners disagree about cycles (MISTRAL1/01 Proposition 3). A common cover alone transfers nothing. A transfer statement names the partner and the convention.

## What counts as a result

A proof of absence on an infinite family of shallow rows. An explicit primitive cycle on a shallow row, with its word, cycle point and a direct verification. An exact formula for $Z(2^k)$. A limitation theorem for a named class of methods. A transfer statement that would change a choice in LR03.

## Adverse and null outcomes

If a primitive cycle is found on a shallow row with $v_2(u)\le3$, the model is statistical there: record it, keep the model as a control, and move effort to S1–S4. If one wave yields neither a proof nor a cycle, record the smallest undecided row and the cost of deciding it, and return.
