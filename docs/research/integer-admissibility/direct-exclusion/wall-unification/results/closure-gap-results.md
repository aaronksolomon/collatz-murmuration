# Parity-Cylinder And Closure-Gap Results

Status: canonical exact-results note for the elementary parity-cylinder and closure-gap identities used by the integer-admissibility explainer. These results are algebraic infrastructure; none is by itself a cycle-exclusion theorem.

## R1 — Finite Parity-Cylinder Theorem

Let $w=(w_0,\ldots,w_{n-1})\in\{0,1\}^n$ be a rooted parity word for the shortcut Collatz map

```math
C(x)=
\begin{cases}
x/2,&x\equiv0\pmod2,\\
(3x+1)/2,&x\equiv1\pmod2.
\end{cases}
```

There is a unique residue $R(w)\pmod{2^n}$ such that every integer $x\equiv R(w)\pmod{2^n}$ has first $n$ parities $w_0,\ldots,w_{n-1}$. Thus every finite parity word is realized by exactly one parity cylinder modulo $2^n$.

**Proof.** Induct on the prefix length $k$. Suppose the first $k$ requested parities determine one class $r\pmod{2^k}$. Its two lifts modulo $2^{k+1}$ are $r$ and $r+2^k$. After the first $k$ shortcut branches their images differ by $3^{s_k}$, where $s_k=\sum_{i<k}w_i$; this difference is odd, so the two images have opposite parities. Exactly one lift therefore has the requested next parity $w_k$. Starting at $k=0$ and repeating gives existence and uniqueness modulo $2^n$. $\square$

**Status:** Proved.

## R2 — One-Step Modulus-Loss Identity

For a cyclic word $w$, let $R_j\in[0,2^n)$ be the canonical residue of the rotation rooted at phase $j$, and put $H=2^{n-1}$. Then

```math
R_{j+1}\equiv C_{w_j}(R_j)\pmod H.
```

**Proof.** Every integer in the rooted cylinder has the form $R_j+m2^n$. Applying its first shortcut branch gives

```math
C_{w_j}(R_j+m2^n)=C_{w_j}(R_j)+m(1+2w_j)H.
```

Hence all images occupy one class modulo $H$ and realize the inherited next $n-1$ parity symbols. The rotation rooted at $j+1$ has the same first $n-1$ symbols, so R1 at length $n-1$ forces its canonical residue $R_{j+1}$ into that class. $\square$

**Status:** Proved.

## R3 — Carry Alphabet

Define $\kappa_j\in\mathbb Z$ by

```math
R_{j+1}=C_{w_j}(R_j)+\kappa_jH.
```

Then

```math
\kappa_j\in\{0,1\}\quad\text{if }w_j=0,
\qquad
\kappa_j\in\{-2,-1,0,1\}\quad\text{if }w_j=1.
```

**Proof.** Both sides are congruent modulo $H$ by R2, while $0\le R_{j+1}<2H$. On a zero branch, $0\le C_0(R_j)<H$, leaving only shifts $0$ and $H$. On a one branch, $0<C_1(R_j)<3H$, so the possible integral shifts into $[0,2H)$ are $-2H,-H,0,H$. $\square$

**Status:** Proved.

## R4 — Periodic Closure-Gap Recurrence

Let $X_j$ be the rational fixed-coordinate profile, let $a_{w_j}=(1+2w_j)/2$, and define

```math
g_j=\frac{R_j-X_j}{H}.
```

Then

```math
g_{j+1}=a_{w_j}g_j+\kappa_j,
\qquad
g_{j+n}=g_j.
```

**Proof.** The exact fixed-coordinate recurrence is $X_{j+1}=a_{w_j}X_j+w_j/2$, while R3 gives $R_{j+1}=a_{w_j}R_j+w_j/2+\kappa_jH$. Subtraction and division by $H$ give the forced recurrence. The boundary condition follows because both $R_j$ and $X_j$ are indexed by cyclic rotations and repeat after $n$ phases. $\square$

Repeated substitution gives the unique periodic solution because the one-period multiplier is

```math
A_{\mathrm{cyc}}=\prod_{j=0}^{n-1}a_{w_j}=\frac{3^u}{2^n}<1
```

on a positive-denominator row.

**Status:** Proved.

## Provenance

These identities were developed in the archived Step 3 closure notes,
especially
[`step3-closure-cocycle-proof-sequence.md`](../../../archive/step3-closure-cocycle-proof-sequence.md).
This note promotes only the elementary exact statements into the current
results layer and uses the terminology fixed by
`docs/research/symbol-glossary.md`.
