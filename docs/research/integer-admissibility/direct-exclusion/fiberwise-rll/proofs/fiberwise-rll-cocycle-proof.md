# Fiberwise RLL — Prime Return Cocycle Classification

Date: 2026-09-05

Status: established exact finite symbolic classification; unpromoted

Compute certificate:
[`FRLL-c01-01`](../../../../../../working_data/fiberwise-rll/compute-returns/FRLL-c01-01.md).
Independent symbolic audit:
[`FRLL-c01-01r1-cocycle-audit.json`](../../../../../../working_data/fiberwise-rll/FRLL-c01-01r1-cocycle-audit.json).

## 1. Context

Fix

```math
(n,u,z,D)=(21,13,8,502829).
```

For a Frobenius cell $g=uz-au-bz$, write

```math
s_+(g)=s_+(a,b):=2^{u+a-b-3}3^{b-1},\qquad
S_+(A)=\sum_{g\in A}s_+(g).
```

By `EIS-R6`, every canonical legal ideal satisfies

```math
\rho_{\mathrm{mech}}-\rho(w(I))=4S_+(I).
\tag{FRLL-CYC.1}
```

The exhaustive graph certificate supplies the shortest return path

```math
(p_0,\ldots,p_{15})
=(902,426,373,297,198,99,98,94,85,69,46,45,42,37,30,5900).
\tag{FRLL-CYC.2}
```

## 2. Fourteen-Deletion Spine

Put $I_t:=I(L_{p_t})$. For $0\le t<14$,

```math
I_{t+1}=I_t\setminus\{d_t\},
```

where

```math
(d_0,\ldots,d_{13})
=(6,25,17,9,1,44,36,28,20,12,31,23,15,7).
\tag{FRLL-CYC.3}
```

Thus the first fourteen RLL edges are also proper legal-ideal deletions. If
$R:=\{d_0,\ldots,d_{13}\}$, direct cell evaluation gives

```math
S_+(R)=462120.
\tag{FRLL-CYC.4}
```

The corresponding canonical numerator increments are

```math
4\bigl(s_+(d_0),\ldots,s_+(d_{13})\bigr)
=
\begin{aligned}[t]
(&209952,82944,124416,186624,279936,32768,49152,\\
 &73728,110592,165888,65536,98304,147456,221184).
\end{aligned}
\tag{FRLL-CYC.5}
```

Each entry is positive, agreeing with the independently checked RLL
orientation.

## 3. Terminal Incomparable Flip

The penultimate and terminal ideals are

```math
K:=I_{14}=\{2,4,5,10,18\},\qquad
J:=I_{15}=\{3,5,6,11,19\}.
\tag{FRLL-CYC.6}
```

They are incomparable. With

```math
A:=K\setminus J=\{2,4,10,18\},\qquad
B:=J\setminus K=\{3,6,11,19\},
```

one has

```math
S_+(A)=217856,\qquad
S_+(B)=177147=3^{11},\qquad
S_+(A)-S_+(B)=40709.
\tag{FRLL-CYC.7}
```

Consequently the last RLL edge contributes

```math
\rho(w(J))-\rho(w(K))
=4\bigl(S_+(A)-S_+(B)\bigr)=162836>0.
\tag{FRLL-CYC.8}
```

Combining (FRLL-CYC.4) and (FRLL-CYC.7),

```math
S_+(R)+S_+(A)-S_+(B)
=462120+217856-177147
=502829
=D.
\tag{FRLL-CYC.9}
```

Equations (FRLL-CYC.1) and (FRLL-CYC.9) give the endpoint return

```math
\boxed{
\rho(w_{5900})-\rho(w_{902})=4D.}
\tag{FRLL-CYC.10}
```

Hence the observed $4D$ wrap is the path integral of fourteen singleton
ideal deletions followed by one incomparable four-cell-for-four-cell flip.

## 4. Complete Row-Circuit Classification

Identify each cell with its Frobenius coordinate $(a,b)$. Removing common
ideal cells, the reachable collision $(902,5900)$ has signed components

```math
\begin{aligned}
C_1^+
&=\{3\}\times\{5,6,7,8\}
 \cup\{4\}\times\{1,\ldots,6\}\\
&\quad\cup\{5\}\times\{1,\ldots,4\}
 \cup\{6\}\times\{1,2,3\},\\
C^-&=\{1\}\times\{9,10,11\}.
\end{aligned}
\tag{FRLL-CYC.11}
```

The unreachable collision $(1919,6376)$ has the same negative component and

```math
\begin{aligned}
C_2^+
&=\{2\}\times\{4,5,6,7\}
 \cup\{3\}\times\{4,5,6,7\}\\
&\quad\cup\{4\}\times\{1,\ldots,6\}
 \cup\{5\}\times\{1,\ldots,4\}
 \cup\{6\}\times\{1,2,3\}.
\end{aligned}
\tag{FRLL-CYC.12}
```

Both satisfy the same exact circuit equation

```math
S_+(C_1^+)=S_+(C_2^+)=627488,\qquad
S_+(C^-)=124659,\qquad
627488-124659=D.
\tag{FRLL-CYC.13}
```

Their positive components differ by the exact refinement

```math
C_2^+
=
\bigl(C_1^+\setminus\{(3,8)\}\bigr)
\cup
\{(2,4),(2,5),(2,6),(2,7),(3,4)\},
\tag{FRLL-CYC.14}
```

because

```math
s_+(3,8)
=69984
=\sum_{c\in\{(2,4),(2,5),(2,6),(2,7),(3,4)\}}s_+(c).
\tag{FRLL-CYC.15}
```

This is precisely `EIS-R7.1` with $(a,b,k)=(3,8,4)$.

## 5. Proof Audit

1. **Imported identity.** Equation (FRLL-CYC.1) is `EIS-R6.8`.
2. **Exact path.** The hashed DAG and independent replay verify the fifteen
   declared RLL transfers, strict $\rho_{\min}$ increase, and shortestness.
3. **Ideal relations.** Direct set differences give (FRLL-CYC.3) and
   (FRLL-CYC.6); no endpoint congruence is used to infer containment.
4. **Mass evaluation.** Substitution into the displayed definition of $s_+$
   gives (FRLL-CYC.4), (FRLL-CYC.7), and (FRLL-CYC.13). Equations
   (FRLL-CYC.14)--(FRLL-CYC.15) instantiate the proved universal refinement
   `EIS-R7.1`.
5. **Cocycle.** Telescoping (FRLL-CYC.1) along the path yields
   (FRLL-CYC.8)--(FRLL-CYC.10).

## 6. Exact Boundary

The return is therefore structured in two distinct senses:

- containment holds on $14/15$ edges and fails at one terminal edge; and
- both row collisions realize one mass-circuit value, but the universal
  `EIS-R7` five-for-one refinement changes RLL reachability.

Thus endpoint-circuit arithmetic alone does not determine RLL reachability,
and RLL ascent alone does not determine ideal containment. This finite
classification neither involves nor localizes the zero fiber.
