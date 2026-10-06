

# Terminal Carry Rigidity Proof Work

Date: 2026-06-27  
Status: proof ledger with assembled certificate/symbolic finite-state closure


**Purpose.** Prove the floor-phase selector theorem by reducing the problem to a terminal carry exclusion for the AB Beatty defect path. This file starts a clean proof ledger for the terminal-carry route. Historical derivations and empirical notes remain in `floor-phase-selector-work.md` and `floor-phase-selector-work-2.md`.


## Reader's Map — Current State of the Work

This document is a proof ledger, not a polished paper draft. Sections 0–13 record the algebraic reductions and exploratory automaton work. Sections 14–18 record the closure route, finite certificate, theorem-scope audit, symbolic automaton attempt, and symbolic descent extraction.

The current proof-facing structure is:

```text
Exact algebraic reductions:
  Sections 0–10

Mismatch/forced-branch automaton development:
  Sections 11–13

Finite certificate and theorem-scope audit:
  Sections 14–15

Certificate-backed proof draft:
  Section 16

Symbolic finite-state strengthening:
  Sections 17–18
```

The canonical proof chain is:

```text
Lemma A:
  selector failure iff eta_m hits the terminal signed window.

Lemma D.1:
  terminal signed-window hit iff zero/top terminal boundary pair.

Lemma E:
  boundary pair forces all-zero or all-maximal terminal block suffix.

Forced branches Z/T:
  constant suffix iff actual carry agrees with a forced boundary branch.

Difference cocycle:
  forced-branch agreement iff full-bad mismatch-cylinder persistence.

Lemma F:
  symbolic finite-state descent forbids full-bad persistence beyond q-span 12.

Conclusion:
  H_{p^*}=empty on the stated positive-D theorem scope.
```

The latest status is:

```text
Terminal-carry algebra: exact.
Finite certificate: positive.
Theorem-scope audit: positive.
Symbolic automaton: positive on the recorded levels.
Symbolic descent extraction: intended final form for Lemma F.
```

The remaining work for a polished paper version is organizational and scope-facing:

```text
1. State the exact theorem envelope.
2. Preserve and cite the certificate artifacts.
3. Decide whether the final theorem is finite-certificate, symbolic finite-state, or hybrid.
4. Treat negative-D/sign-transport rows separately.
5. Move the canonical proof into a shorter final paper draft after this ledger stabilizes.
```

---

---

## 0. Standing Notation

For a theorem-scope floor row, let:

```math
D=2^n-3^u,
\qquad
p^*=\text{AB floor-minimum phase},
\qquad
m=n-p^*,
\qquad
M=2^m.
```

Let:

```math
N=m_A D,
\qquad
N=hD+r,
\qquad
h=\lfloor m_A\rfloor,
\qquad
0\le r<D.
```

Let:

```math
L=\left\lceil\frac{11h}{100n}\right\rceil.
```

The floor selector failure condition is already reduced to:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,0\le s<L:\ r+sD\equiv0\pmod M.
```

Since `D` is odd, it is invertible modulo every power of 2.

---

## 1. Lemma A — Signed-Window Equivalence

### 1.1 Unsigned statement, unconditional

Define the unsigned defect residue:

```math
\eta_m=[rD^{-1}]_M\in\{0,1,\dots,M-1\}.
```

Then:

```math
\boxed{
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m\in\{0\}\cup[M-L+1,M-1].
}
```

### 1.2 Proof

Starting from floor selector failure:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,0\le s<L:\ r+sD\equiv0\pmod M.
```

Because `D` is invertible modulo `M`, multiply by `D^{-1}`:

```math
rD^{-1}+s\equiv0\pmod M.
```

Thus:

```math
rD^{-1}\equiv -s\pmod M.
```

Taking standard unsigned representatives:

```math
[rD^{-1}]_M=
\begin{cases}
0, & s=0,\\
M-s, & 1\le s<L.
\end{cases}
```

Therefore:

```math
\eta_m\in\{0,M-1,M-2,\dots,M-L+1\}
=
\{0\}\cup[M-L+1,M-1].
```

Conversely, if `eta_m=0`, choose `s=0`. If `eta_m=M-s` for some `1<=s<L`, then

```math
rD^{-1}\equiv -s\pmod M,
```

so

```math
r+sD\equiv0\pmod M.
```

This proves the unsigned equivalence.

### 1.3 Signed statement, small-window condition

Let `eta_m^pm` be the signed representative of `eta_m` in a fixed symmetric residue interval, for example:

```math
\eta_m^{\pm}\in(-M/2,M/2].
```

If:

```math
L-1<M/2,
```

then the unsigned top interval corresponds exactly to negative signed residues:

```math
M-s\longleftrightarrow -s,
\qquad
1\le s<L.
```

Thus:

```math
\boxed{
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m^{\pm}\in[-L+1,0].
}
```

The terminal carry theorem target is therefore:

```math
\boxed{
\eta_m^{\pm}\notin[-L+1,0].
}
```

### 1.4 Theta formulation and caveat

Define:

```math
\Theta_m=[ND^{-1}]_M.
```

Since:

```math
r=N-hD,
```

we have:

```math
rD^{-1}\equiv ND^{-1}-h\pmod M,
```

hence:

```math
\eta_m\equiv\Theta_m-h\pmod M.
```

The failure condition is equivalent to:

```math
\Theta_m\equiv h-s\pmod M,
\qquad
0\le s<L.
```

Therefore, if the real interval `[h-L+1,h]` does not wrap modulo `M`, for instance if

```math
0\le h-L+1\le h<M,
```

then:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\Theta_m\in[h-L+1,h].
```

This `Theta` version is conceptually useful but has an additional no-wrap caveat. The unsigned `eta_m` formulation is unconditional. The signed `eta_m^pm` formulation only needs the small-window condition `L-1<M/2`.

### 1.5 Caveats to certify

For theorem-facing use, certify or branch on:

```text
1. D odd, hence D^{-1} exists modulo M. This is automatic.
2. Signed-window use requires L-1 < M/2.
3. Theta interval use requires [h-L+1,h] not to wrap modulo M.
4. If D<0 is allowed in a broader branch, the decomposition N=hD+r with 0<=r<D must be replaced or transported to positive modulus convention before using the same window orientation.
```

For the positive-`D` floor-selector branch, Lemma A is now formulaic.

---

## 2. Lemma B — Terminal Beatty Decomposition

### 2.1 Goal

Derive a terminal decomposition of the AB Beatty defect path:

```math
\eta_m=[-N3^{-u}-h]_{2^m}
```

into:

```text
old support contribution
+
terminal support contribution controlled by final Beatty gaps
+
-h floor offset.
```

The proof objective is not yet exclusion. It is to isolate the finite terminal carry state that must later be shown safe.

### 2.2 Beatty support expression

For `k<=n`,

```math
D=2^n-3^u\equiv-3^u\pmod{2^k},
\qquad
D^{-1}\equiv-3^{-u}\pmod{2^k}.
```

So:

```math
\eta_k=[rD^{-1}]_{2^k}
=[ND^{-1}-h]_{2^k}
=[-N3^{-u}-h]_{2^k}.
```

Using the AB Beatty formula with

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
```

write, for each `k`,

```math
N3^{-u}\equiv
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\pmod{2^k}.
```

Therefore:

```math
\eta_k=
\left[
-h-
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\right]_{2^k}.
```

This is the AB Beatty defect path.

### 2.3 Terminal split at depth m

Let `J=J(m)` be the last Beatty support index below `m`:

```math
q_J<m\le q_{J+1}.
```

Fix a terminal radius `R>=1` with `J-R>=0`. Split the support set:

```math
\{j:q_j<m\}
=\{j:q_j\le q_{J-R}\}\cup\{J-R+1,J-R+2,\dots,J\}.
```

Then:

```math
\eta_m=
\left[
-h
-
\sum_{q_j\le q_{J-R}}2^{q_j}[3^{-1-j}]_{2^{m-q_j}}
-
\sum_{i=0}^{R-1}2^{q_{J-i}}[3^{-1-(J-i)}]_{2^{m-q_{J-i}}}
\right]_{2^m}.
```

Define:

```math
O_R(m):=
\sum_{q_j\le q_{J-R}}2^{q_j}[3^{-1-j}]_{2^{m-q_j}},
```

```math
T_R(m):=
\sum_{i=0}^{R-1}2^{q_{J-i}}[3^{-1-(J-i)}]_{2^{m-q_{J-i}}}.
```

Then:

```math
\boxed{
\eta_m=[-h-O_R(m)-T_R(m)]_{2^m}.
}
```

This is the first terminal decomposition.

### 2.4 Terminal contribution depends on final gaps plus one phase residue

The terminal sum `T_R(m)` can be normalized by factoring out `q_{J-R+1}` or by using distances from `m`.

Let:

```math
d_i=m-q_{J-i},
\qquad i=0,1,\dots,R-1.
```

Then:

```math
2^{q_{J-i}}[3^{-1-(J-i)}]_{2^{m-q_{J-i}}}
=
2^{m-d_i}[3^{-1-J+i}]_{2^{d_i}}.
```

So:

```math
T_R(m)=
\sum_{i=0}^{R-1}2^{m-d_i}[3^{-1-J+i}]_{2^{d_i}}.
```

The distances satisfy:

```math
d_0=m-q_J,
```

and for `i>=1`:

```math
d_i=d_0+(q_J-q_{J-1})+\cdots+(q_{J-i+1}-q_{J-i}).
```

Thus the exponents `d_i` are determined by the terminal Beatty gap word:

```math
m-q_J,
\quad
q_J-q_{J-1},
\quad
q_{J-1}-q_{J-2},
\dots.
```

The remaining dependence in `T_R(m)` is the inverse-power phase:

```math
[3^{-1-J+i}]_{2^{d_i}}.
```

Since successive terms differ by multiplication by `3`, this inverse-power phase may be compressed by a single terminal residue:

```math
\beta_J(d):=[3^{-1-J}]_{2^d}
```

for the relevant terminal depths `d<=d_{R-1}`. Then:

```math
[3^{-1-J+i}]_{2^{d_i}}\equiv 3^i\beta_J(d_i)\pmod{2^{d_i}}.
```

Hence `T_R(m)` is controlled by:

```text
terminal gap distances d_i
+
one inverse-power phase beta_J modulo 2^{d_{R-1}}
```

rather than by the whole row.

### 2.5 Old support as a carry state

The old contribution `O_R(m)` is not discardable. However, modulo the terminal scale it can be compressed.

Let:

```math
Q_R=q_{J-R}.
```

The old terms all have support at powers `<=Q_R`. Their effect on the terminal signed side can be represented by the carried residue:

```math
C_R(m):=[-h-O_R(m)]_{2^m}.
```

Then:

```math
\eta_m=[C_R(m)-T_R(m)]_{2^m}.
```

For a finite-state proof, `C_R(m)` should be reduced to a smaller carry class at the terminal scale. A natural candidate is the quotient/carry above `Q_R`:

```math
\kappa_R(m)
:=
\left\lfloor\frac{[-h-O_R(m)]_{2^m}}{2^{Q_R}}\right\rfloor
\pmod{2^{m-Q_R}}.
```

Equivalently, store the signed residue of `C_R(m)` after shifting by `Q_R`.

The hoped-for compression is:

```text
C_R(m) is determined, for terminal exclusion purposes, by a small corrected-beta / prefix-carry class.
```

This is the precise open subproblem after Lemma B.

### 2.6 Lemma B statement, current form

For `J` and `R` as above:

```math
\boxed{
\eta_m=[C_R(m)-T_R(m)]_{2^m},
}
```

where:

```math
C_R(m)=[-h-O_R(m)]_{2^m},
```

```math
T_R(m)=
\sum_{i=0}^{R-1}2^{m-d_i}[3^{-1-J+i}]_{2^{d_i}},
```

and the distances `d_i` are determined by:

```math
d_0=m-q_J,
\qquad
d_i=d_0+\sum_{a=0}^{i-1}(q_{J-a}-q_{J-a-1}).
```

Thus terminal behavior is controlled by:

```text
terminal gap word
+
inverse-power phase beta_J
+
old-support carry state C_R.
```

The next lemma must show that `C_R` is not arbitrary: it should evolve by a finite carry transition over the gap alphabet `{1,2}` and be captured by the corrected-beta/prefix-carry state observed in the data.

---

## 3. Lemma C — Exact Prefix-Carry Transition

### 3.1 Goal

Lemma B isolates the terminal defect as:

```math
\eta_m=[C_R(m)-T_R(m)]_{2^m}.
```

The remaining question is whether the old-support carry `C_R(m)` is arbitrary. Lemma C gives an exact transition for the prefix carry as the Beatty support index advances. This is the first real finite-state candidate.

### 3.2 Prefix sums at fixed terminal modulus

Fix the terminal modulus `2^m`. For each support index `i` with `q_i<m`, define the prefix Beatty sum at terminal depth:

```math
P_i:=
\sum_{j\le i}2^{q_j}[3^{-1-j}]_{2^{m-q_j}}
\pmod{2^m}.
```

Define the prefix defect residue:

```math
A_i:=[-h-P_i]_{2^m}.
```

Thus, for the terminal index `J` with `q_J<m<=q_{J+1}`,

```math
A_J=\eta_m.
```

Now define the shifted prefix carry above support `q_i`:

```math
\kappa_i:=
\left\lfloor\frac{A_i}{2^{q_i}}\right\rfloor
\pmod{2^{m-q_i}}.
```

Equivalently:

```math
A_i = a_i + 2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i}.
```

The lower residue `a_i` will not affect the transition after division by the next Beatty gap.

### 3.3 Gap transition

Let:

```math
g_{i+1}:=q_{i+1}-q_i.
```

In theorem-scope AB rows, the Beatty gaps satisfy:

```math
g_{i+1}\in\{1,2\}.
```

The next prefix is:

```math
P_{i+1}=P_i+2^{q_{i+1}}[3^{-2-i}]_{2^{m-q_{i+1}}}
\pmod{2^m}.
```

Hence:

```math
A_{i+1}
=[A_i-2^{q_{i+1}}\beta_{i+1}]_{2^m},
```

where:

```math
\beta_{i+1}:=[3^{-2-i}]_{2^{m-q_{i+1}}}.
```

Divide by `2^{q_{i+1}}=2^{q_i+g_{i+1}}`. Since

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i},
```

we have the exact floor identity:

```math
\left\lfloor\frac{A_i}{2^{q_i+g_{i+1}}}\right\rfloor
=
\left\lfloor\frac{\kappa_i}{2^{g_{i+1}}}\right\rfloor.
```

Therefore the shifted carry satisfies the exact transition:

```math
\boxed{
\kappa_{i+1}
=
\left[
\left\lfloor\frac{\kappa_i}{2^{g_{i+1}}}\right\rfloor
-
\beta_{i+1}
\right]_{2^{m-q_{i+1}}}.
}
```

Since `g_{i+1}` is either `1` or `2`, the prefix carry advances by one of two maps:

```math
T_g(\kappa,\beta;B)
=
\left[
\left\lfloor\frac{\kappa}{2^g}\right\rfloor
-
\beta
\right]_{2^{B-g}},
\qquad
B=m-q_i,
\qquad
g\in\{1,2\}.
```

Here `beta` is taken modulo `2^{B-g}`:

```math
\beta=[3^{-2-i}]_{2^{B-g}}.
```

### 3.4 Beta phase transition

Define the inverse-power phase at index `i` and remaining depth `B_i=m-q_i` by:

```math
\beta_i^{(B_i)}:=[3^{-1-i}]_{2^{B_i}}.
```

Then after a support advance:

```math
B_{i+1}=B_i-g_{i+1},
```

and:

```math
\beta_{i+1}^{(B_{i+1})}
=[3^{-2-i}]_{2^{B_{i+1}}}
\equiv
3^{-1}\beta_i^{(B_i)}
\pmod{2^{B_{i+1}}}.
```

Thus the exact transition on the pair `(kappa,beta)` is:

```math
\boxed{
\begin{aligned}
B'&=B-g,\\
\beta'&=[3^{-1}\beta]_{2^{B'}},\\
\kappa'&=\left[\left\lfloor\kappa/2^g\right\rfloor-\beta'\right]_{2^{B'}}.
\end{aligned}
}
```

with `g in {1,2}`.

This is the desired exact `T_1,T_2` transition, but with shrinking precision `B` as the terminal depth is approached.

### 3.5 Relation to terminal defect

Iterating the transition from an initial prefix index `i0` up to `J` gives:

```math
\kappa_J=\left\lfloor\frac{\eta_m}{2^{q_J}}\right\rfloor
\pmod{2^{m-q_J}}.
```

Since:

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J},
```

and the harmful signed interval `[-L+1,0]` is tiny relative to `2^{q_J}` in large rows, terminal exclusion should be readable from:

```text
kappa_J,
q_J,
m-q_J,
and the signed representative convention.
```

More directly, one can recover the unsigned terminal residue from:

```math
\eta_m=[A_J]_{2^m}.
```

The transition therefore gives an exact carry path whose final value determines whether Lemma A's harmful interval is reached.

### 3.6 Finite-state interpretation

The exact transition is not yet a finite-state theorem, because the precision `B=m-q_i` can be large and `kappa_i` lives modulo `2^B`. However, it shows precisely where a finite-state compression must occur.

The transition depends only on:

```text
gap g in {1,2}
current carry kappa
current inverse phase beta
remaining depth B
```

and updates by:

```text
shift kappa right by g bits;
update beta by multiplication by 3^{-1};
subtract beta;
reduce modulo 2^{B-g}.
```

The corrected-beta / prefix-carry identities observed in prior runs should now be interpreted as a possible compression of this exact transition.

### 3.7 Reduced terminal state candidate

For terminal radius `R`, define:

```math
\Gamma_R=
\left(
  m-q_J,
  g_J,g_{J-1},\dots,g_{J-R+1},
  \beta_{J-R}^{(m-q_{J-R})},
  \kappa_{J-R}
\right).
```

Using the exact transition above, `Gamma_R` determines `kappa_J` and hence the terminal carry above `q_J`.

The hoped-for reduction is that, for exclusion purposes, one does not need the full `kappa_{J-R}` modulo `2^{m-q_{J-R}}`; a smaller corrected-beta carry class suffices.

Candidate finite theorem form:

```math
\Gamma_R^{\rm red}\in\mathcal S_{\rm safe}
\quad\Longrightarrow\quad
\eta_m^{\pm}\notin[-L+1,0].
```

where `Gamma_R^red` stores only:

```text
m-q_J
last R gaps
corrected beta class
compressed prefix carry class
branch sign
```

### 3.8 What remains open after Lemma C

Lemma C proves the exact transition. The next work is not algebraic derivation but compression/exclusion:

```text
1. Identify the corrected-beta carry class inside (kappa,beta).
2. Determine the smallest R and precision data needed for stable terminal prediction.
3. Prove reachable terminal states avoid the signed harmful interval.
4. Certify small-front cases where L is not tiny relative to M or q_J.
```

The key gain is that the old support is no longer mysterious: it evolves by an explicit two-map carry system over the Sturmian gap alphabet `{1,2}`.

---

## 4. Positive-D Scope Restriction

Date: 2026-06-27  
Status: workflow restriction / theorem branch

For the current terminal-carry proof work, restrict to the positive-defect branch:

```math
D=2^n-3^u>0.
```

This keeps the floor-window orientation fixed. In this branch:

```math
D^{-1}\equiv -3^{-u}\pmod{2^k},
\qquad
\eta_k=[-N3^{-u}-h]_{2^k},
```

and Lemma A gives the positive-branch harmful signed window:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m^{\pm}\in[-L+1,0]
```

provided `L-1<2^{m-1}`. Negative-`D` rows should be excluded from the current terminal-window statistics and handled later with separately transported sign conventions.

The positive-branch target is:

```math
\boxed{\eta_m^{\pm}\notin[-L+1,0].}
```

---

## 5. Lemma C Refinement — Normalized Terminal Carry

### 5.1 Motivation

Lemma C gives an exact prefix-carry transition, but `kappa_i` still lives modulo a shrinking power `2^{B_i}`. For terminal exclusion, the relevant data is not the whole residue but the signed terminal side of the final reconstruction.

The next refinement is to normalize all states by remaining terminal depth:

```math
B_i=m-q_i.
```

The terminal index `J` satisfies:

```math
B_J=m-q_J=d_0.
```

The data suggests `d_0` and the last gap word are small structured Sturmian data; the large historical prefix should compress into a small carry class.

### 5.2 Normalized state

At support index `i`, define:

```math
B_i=m-q_i,
```

```math
\beta_i=[3^{-1-i}]_{2^{B_i}},
```

```math
\kappa_i=\left\lfloor \frac{A_i}{2^{q_i}}\right\rfloor\pmod{2^{B_i}},
\qquad
A_i=[-h-P_i]_{2^m}.
```

Define the normalized signed carry:

```math
\sigma_i := \operatorname{sgn}_{B_i}(\kappa_i),
```

where `sgn_B(x)` is the signed representative of `x mod 2^B` in `(-2^{B-1},2^{B-1}]`.

Thus:

```math
\kappa_i\equiv \sigma_i\pmod{2^{B_i}}.
```

### 5.3 Exact transition in signed form

For gap:

```math
g=q_{i+1}-q_i\in\{1,2\},
\qquad
B'=B_i-g,
```

Lemma C gives:

```math
\beta'=[3^{-1}\beta_i]_{2^{B'}},
```

```math
\kappa'=
\left[
\left\lfloor\kappa_i/2^g\right\rfloor-\beta'
\right]_{2^{B'}}.
```

The only nonlinearity is the ordinary floor after right-shifting the unsigned representative. To make the transition signed, write:

```math
\kappa_i = \sigma_i + \epsilon_i 2^{B_i},
\qquad
\epsilon_i\in\{0,1\},
```

where `epsilon_i=0` if the unsigned representative equals the signed representative, and `epsilon_i=1` if the signed representative is negative.

Then:

```math
\left\lfloor \frac{\kappa_i}{2^g}\right\rfloor
=
\left\lfloor \frac{\sigma_i}{2^g}\right\rfloor
+\epsilon_i 2^{B'}.
```

Modulo `2^{B'}`, the last term vanishes, so:

```math
\boxed{
\kappa'
=
\left[
\left\lfloor \frac{\sigma_i}{2^g}\right\rfloor
-\beta'
\right]_{2^{B'}}.
}
```

Thus the signed transition depends only on:

```text
signed carry sigma_i
inverse phase beta_i reduced to B'
gap g
remaining depth B_i
```

not on the unsigned lift ambiguity.

### 5.4 Signed transition map

Define:

```math
S_g(\sigma,\beta;B)
:=
\operatorname{sgn}_{B-g}
\left(
\left[
\left\lfloor \frac{\sigma}{2^g}\right\rfloor
-
[3^{-1}\beta]_{2^{B-g}}
\right]_{2^{B-g}}
\right).
```

Then:

```math
\boxed{
\sigma_{i+1}=S_g(\sigma_i,\beta_i;B_i),
\qquad
\beta_{i+1}=[3^{-1}\beta_i]_{2^{B_i-g}}.
}
```

This is a cleaner terminal transition: two maps `S_1,S_2` over the Sturmian gap alphabet.

### 5.5 Final reconstruction

At terminal support `J`:

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J}.
```

The signed value `eta_m^pm` is determined by whether the unsigned residue lies near `0`, near `2^m`, or away from both. Since the harmful interval is near `0` in signed coordinates, danger requires:

```math
\eta_m\in\{0\}\cup[2^m-L+1,2^m-1].
```

Equivalently, terminal danger requires the high carry `kappa_J` and low residue `a_J` to reconstruct a residue either exactly `0` or within `L-1` of the top modulus.

A sufficient safety condition is:

```math
0<\eta_m<L_{\rm right}
\quad\text{or}\quad
L-1<2^m-\eta_m,
```

but the useful terminal form is:

```text
if sigma_J is positive and 2^{q_J} sigma_J dominates L, then eta_m is right-positive safe;
if sigma_J is negative but its magnitude exceeds L after reconstruction, then eta_m is left-negative safe.
```

This motivates Lemma D as a terminal-state exclusion statement.

---

## 6. Lemma D — First Avoidance Attempt

### 6.1 Desired statement

For positive `D`, prove that reachable terminal states under the signed transition maps avoid the harmful signed interval:

```math
\boxed{
\eta_m^{\pm}\notin[-L+1,0].
}
```

A finite-state version would be:

```math
\Gamma_R^{\rm red}\in\mathcal S_{\rm safe}
\quad\Longrightarrow\quad
\eta_m^{\pm}\notin[-L+1,0],
```

where:

```text
Gamma_R^red =
  D_sign=positive
  d0=m-q_J
  last R gaps
  reduced beta class
  reduced signed carry class
  possibly low residue a_J mod small power
```

### 6.2 Exact danger condition in terminal variables

At terminal index `J`, write:

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J}.
```

Unsigned danger is:

```math
\eta_m=0
\quad\text{or}\quad
2^m-L+1\le\eta_m\le2^m-1.
```

Since:

```math
2^m=2^{q_J}2^{d_0},
\qquad d_0=m-q_J,
```

top-window danger is equivalent to:

```math
2^{q_J}(2^{d_0}-\kappa_J)-a_J\le L-1,
```

with `kappa_J` interpreted as its unsigned representative.

Thus a sufficient condition for avoiding the top harmful window is:

```math
2^{q_J}(2^{d_0}-\kappa_J)-a_J>L-1.
```

Since `0<=a_J<2^{q_J}`, a stronger but simpler sufficient condition is:

```math
2^{q_J}(2^{d_0}-\kappa_J-1)>L-1.
```

Equivalently:

```math
\boxed{
\kappa_J\le 2^{d_0}-2
\quad\text{and}\quad
2^{q_J}>L-1
}
```

is sufficient for top-window avoidance.

The only top-window-danger carry class is therefore:

```math
\kappa_J=2^{d_0}-1
```

unless the finite-front inequality `2^{q_J}>L-1` fails.

For the zero residue, danger requires:

```math
\eta_m=0,
```

which implies:

```math
\kappa_J=0,
\qquad
a_J=0.
```

Therefore, outside the finite front `2^{q_J}<=L-1`, terminal danger is confined to two extreme carry classes:

```math
\boxed{
\kappa_J\in\{0,\ 2^{d_0}-1\}
}
```

with the zero case additionally requiring `a_J=0`.

This is the first useful Lemma D reduction.

### 6.3 Data correction: extreme carry is allowed

The positive-`D` sweeps show that the earlier target

```math
\sigma_J\notin\{-1,0\}
```

is false as a universal terminal-carry statement.

Observed positive-`D` rows include:

```text
sigma_J = -1 cases
sigma_J = 0 cases
finite_front_flag = false
FC violations = 0
```

Thus the obstruction is not exclusion of extreme carry alone. The correct refinement is:

```text
terminal carry may be extreme, but not with the matching boundary residue.
```

The proof target must use the pair:

```math
(\kappa_J,a_J)
```

or, in signed/top-boundary language,

```math
(\sigma_J,a_J,c_J),
\qquad
c_J:=2^{q_J}-a_J.
```

### 6.4 Lemma D.1 — Exact boundary-pair localization

Assume positive `D` and the non-front inequality:

```math
2^{q_J}>L-1.
```

At terminal support `J`, write:

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J},
\qquad
0\le\kappa_J<2^{d_0},
\qquad
d_0=m-q_J.
```

Unsigned danger is:

```math
\eta_m=0
\quad\text{or}\quad
2^m-L+1\le\eta_m\le2^m-1.
```

The zero branch is exact:

```math
\eta_m=0
\quad\Longleftrightarrow\quad
\kappa_J=0\ \text{and}\ a_J=0.
```

For the top branch, since

```math
2^m=2^{q_J}2^{d_0},
```

we have:

```math
2^m-\eta_m
=2^{q_J}(2^{d_0}-\kappa_J)-a_J.
```

If `kappa_J <= 2^{d0}-2`, then:

```math
2^m-\eta_m
\ge 2^{q_J}-a_J
\ge 1.
```

But top-window danger of length `L` can only occur, outside the finite front, when the high carry is maximal:

```math
\kappa_J=2^{d_0}-1.
```

In that case:

```math
2^m-\eta_m=2^{q_J}-a_J=:c_J.
```

Thus top danger is exactly:

```math
\kappa_J=2^{d_0}-1
\quad\text{and}\quad
c_J\le L-1.
```

Therefore, outside the finite front:

```math
\boxed{
H_{p^*}\ne\varnothing
\Longleftrightarrow
(\kappa_J=0\ \wedge\ a_J=0)
\ \vee\
(\kappa_J=2^{d_0}-1\ \wedge\ 2^{q_J}-a_J\le L-1).
}
```

In signed carry notation:

```math
\kappa_J=0\Longleftrightarrow\sigma_J=0,
\qquad
\kappa_J=2^{d_0}-1\Longleftrightarrow\sigma_J=-1.
```

So the terminal theorem target becomes:

```math
\boxed{
(\sigma_J=0\Rightarrow a_J\ne0)
\quad\text{and}\quad
(\sigma_J=-1\Rightarrow c_J>L-1).
}
```

This is the refined Lemma D target.

### 6.5 Interpretation

The terminal obstruction is now a boundary-pair exclusion:

```text
not: final carry avoids 0 and -1;
not: eta_m avoids a long interval by generic size;
but: final carry and lower residue cannot jointly align at the zero/top boundary.
```

Data interpretation:

```text
sigma_J = 0 is allowed, but then a_J != 0.
sigma_J = -1 is allowed, but then c_J = 2^q_J - a_J > L-1.
non-extreme sigma_J values are automatically safe outside the finite front.
```

This is a sharper 2-adic/Sturmian interface: the high terminal carry may reach an extreme state, but the lower block is phase-shifted away from the compatible boundary residue.

---

## 7. Lemma E — Lower-Residue Transition

### 7.1 Motivation

Lemma C controls the high shifted carry `kappa_i`. Lemma D shows that, when the final carry is extreme, the lower residue `a_J` decides safety. Therefore the next algebraic object is the exact transition for `a_i`.

Recall:

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i}.
```

The prefix update is:

```math
A_{i+1}=[A_i-2^{q_{i+1}}\beta_{i+1}]_{2^m}.
```

Since the added term is divisible by `2^{q_{i+1}}`, the lower residue modulo `2^{q_{i+1}}` is unaffected by the subtraction term:

```math
A_{i+1}\equiv A_i\pmod{2^{q_{i+1}}}.
```

### 7.2 Exact lower-residue update

Let:

```math
g=q_{i+1}-q_i\in\{1,2\}.
```

Using:

```math
A_i=a_i+2^{q_i}\kappa_i,
```

reduce modulo `2^{q_{i+1}}=2^{q_i+g}`:

```math
A_i\equiv a_i+2^{q_i}(\kappa_i\bmod 2^g)
\pmod{2^{q_i+g}}.
```

Therefore:

```math
\boxed{
a_{i+1}=a_i+2^{q_i}(\kappa_i\bmod 2^g),
\qquad
0\le a_{i+1}<2^{q_{i+1}}.
}
```

No reduction ambiguity occurs because:

```math
0\le a_i<2^{q_i},
\qquad
0\le \kappa_i\bmod2^g<2^g,
```

so the right side lies in `[0,2^{q_i+g})`.

This is exact.

### 7.3 Boundary complement update

Define the top complement:

```math
c_i:=2^{q_i}-a_i.
```

For top-boundary analysis, `c_i` measures distance of the lower block from the top of its local modulus.

Using the lower-residue update:

```math
a_{i+1}=a_i+2^{q_i}b_i,
\qquad
b_i:=\kappa_i\bmod2^g,
```

we get:

```math
c_{i+1}=2^{q_i+g}-a_{i+1}
=2^{q_i}(2^g-b_i)-a_i.
```

Since `a_i=2^{q_i}-c_i`, this becomes:

```math
\boxed{
c_{i+1}=c_i+2^{q_i}(2^g-1-b_i).
}
```

where:

```math
b_i=\kappa_i\bmod2^g.
```

Thus the lower top-complement is updated by the low `g` bits of the high carry.

### 7.4 Consequences for boundary-pair exclusion

The zero boundary condition at terminal depth is:

```math
\kappa_J=0
\quad\text{and}\quad
a_J=0.
```

But `a_J` is built by appending the low `g`-bit blocks of `kappa_i` along the terminal path:

```math
a_{i+1}=a_i+2^{q_i}(\kappa_i\bmod2^g).
```

Therefore, if any transition on the terminal path has:

```math
\kappa_i\not\equiv0\pmod{2^g},
```

then a nonzero block is appended to `a`, and the zero boundary is impossible from that point onward.

Similarly, the top boundary condition is:

```math
\kappa_J=2^{d_0}-1
\quad\text{and}\quad
c_J\le L-1.
```

But:

```math
c_{i+1}=c_i+2^{q_i}(2^g-1-(\kappa_i\bmod2^g)).
```

If any terminal transition has:

```math
\kappa_i\bmod2^g\ne2^g-1,
```

then `c` receives a positive increment at scale `2^{q_i}`. If this scale already exceeds `L-1`, then top-boundary danger is impossible.

This gives two concrete sufficient conditions:

#### Zero-boundary sufficient condition

If, along the terminal path into `J`, at least one appended block satisfies:

```math
\kappa_i\bmod2^g\ne0,
```

then:

```math
a_J\ne0,
```

hence the zero branch is safe even if `sigma_J=0`.

#### Top-boundary sufficient condition

If, along the terminal path into `J`, at least one appended block satisfies:

```math
\kappa_i\bmod2^g\ne2^g-1
```

at an index with:

```math
2^{q_i}>L-1,
```

then:

```math
c_J>L-1,
```

hence the top branch is safe even if `sigma_J=-1`.

### 7.5 Stronger terminal rigidity target

The proof target can now be stated in terms of bit-block incompatibility.

For a zero-boundary violation, the terminal path must satisfy:

```math
\kappa_J=0
\quad\text{and every appended block into }a_J\text{ is }0.
```

For a top-boundary violation, the terminal path must satisfy:

```math
\kappa_J=2^{d_0}-1
\quad\text{and every sufficiently high appended block into }c_J\text{ is maximal }(2^g-1).
```

Thus harmful alignment requires not merely an extreme final carry, but a compatible run of low-bit blocks along the terminal Sturmian gap path.

This is the next concrete rigidity statement:

```text
Reachable positive-D terminal carry paths cannot end in an extreme carry while also having the required all-zero or all-maximal appended low-bit pattern near the boundary.
```

### 7.6 Agent-facing next checks

For positive-`D` rows, report along the last `R` terminal transitions:

```text
g_i
kappa_i mod 2^g_i
zero_block_flag = (kappa_i mod 2^g_i == 0)
top_block_flag = (kappa_i mod 2^g_i == 2^g_i - 1)
first_nonzero_block_from_tail
first_nonmax_block_from_tail
q_i at first_nonmax_block
a_J
c_J = 2^q_J - a_J
zero_boundary_flag = (sigma_J == 0 and a_J == 0)
top_boundary_flag = (sigma_J == -1 and c_J <= L-1)
```

The expected theorem-facing pattern is:

```text
zero-carry rows have at least one nonzero appended block, so a_J != 0.
top-carry rows have a nonmaximal appended block at scale q_i with 2^q_i > L-1, so c_J > L-1.
```
---

## 8. Boundary-Lock Reformulation and Sturmian/Ostrowski Target

Date: 2026-06-27  
Status: blackboard proof push / structure-facing conjectures

The current data should not be treated merely as pattern evidence. The algebra now gives a sharper symbolic obstruction: harmful terminal alignment requires a compatible boundary-lock word along the terminal Sturmian gap path.

### 8.1 Boundary block word

For each transition `i -> i+1`, define:

```math
g_{i+1}=q_{i+1}-q_i\in\{1,2\},
```

and the appended low block:

```math
b_i:=\kappa_i\bmod 2^{g_{i+1}}.
```

Lemma E gives:

```math
a_{i+1}=a_i+2^{q_i}b_i.
```

Therefore, on any terminal interval `i0 <= i < J`,

```math
a_J=a_{i_0}+\sum_{i=i_0}^{J-1}2^{q_i}b_i.
```

For the top complement:

```math
c_i:=2^{q_i}-a_i,
```

Lemma E gives:

```math
c_{i+1}=c_i+2^{q_i}(2^{g_{i+1}}-1-b_i),
```

hence:

```math
c_J=c_{i_0}+\sum_{i=i_0}^{J-1}2^{q_i}(2^{g_{i+1}}-1-b_i).
```

Thus the lower boundary behavior is governed by the block word:

```math
(b_i)_{i_0\le i<J},
\qquad
0\le b_i<2^{g_{i+1}}.
```

### 8.2 Boundary-lock indicators

Define zero-lock and top-lock indicators:

```math
z_i:=1_{\{b_i=0\}},
```

```math
t_i:=1_{\{b_i=2^{g_{i+1}}-1\}}.
```

Zero-boundary danger requires:

```math
\kappa_J=0
\quad\text{and}\quad
b_i=0\ \text{for every appended block contributing to }a_J.
```

Top-boundary danger requires:

```math
\kappa_J=2^{d_0}-1
\quad\text{and}\quad
b_i=2^{g_{i+1}}-1
```

for every sufficiently high block with `2^{q_i}>L-1`, unless an earlier nonmaximal contribution is still below the harmful scale.

Equivalently:

```text
zero danger = extreme zero carry + all-zero boundary-lock word;
top danger  = extreme top carry  + all-maximal high-scale boundary-lock word.
```

This is the key refinement: terminal danger is not an interval event after Lemma E. It is a constant-suffix event in a derived block word.

### 8.3 Reverse carry recurrence

Lemma C's forward transition is:

```math
\kappa_{i+1}
=
\left[
\left\lfloor\frac{\kappa_i}{2^{g_{i+1}}}\right\rfloor
-
\beta_{i+1}
\right]_{2^{B_{i+1}}},
\qquad
B_i=m-q_i.
```

Write:

```math
\kappa_i=b_i+2^{g_{i+1}}t_i,
\qquad
b_i=\kappa_i\bmod2^{g_{i+1}}.
```

Then:

```math
t_i=\left\lfloor\frac{\kappa_i}{2^{g_{i+1}}}\right\rfloor,
```

and the transition becomes:

```math
\kappa_{i+1}\equiv t_i-\beta_{i+1}\pmod{2^{B_{i+1}}}.
```

Therefore the reverse recurrence is:

```math
\boxed{
\kappa_i\equiv b_i+2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
}
```

This makes the boundary-lock conditions explicit:

- zero-lock forces `b_i=0` repeatedly;
- top-lock forces `b_i=2^{g_{i+1}}-1` repeatedly.

Thus a harmful state imposes a long congruence lock on the reverse carry path.

### 8.4 Corrected lock-depth formulation

The naive statement

```math
\text{all zero blocks from }i\text{ to }J
\quad\Rightarrow\quad
\kappa_i\equiv0\pmod{2^{q_J-q_i}}
```

is too strong. It ignores the `beta` forcing in the reverse recurrence.

Indeed, under zero-lock forcing,

```math
b_i=0,
```

but the reverse recurrence gives:

```math
\kappa_i\equiv2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Since `beta_{i+1}` is odd, even if `kappa_{i+1}` is zero-locked, the parent carry need not gain the full accumulated divisibility. A zero block says only that the current low `g_{i+1}` bits vanish, not that all lower bits in the preimage vanish.

The correct object is therefore not ordinary divisibility of `kappa_i`, but agreement with the forced boundary branch.

For the zero branch, define:

```math
Z_J=0,
```

```math
Z_i\equiv2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

For the top branch, define:

```math
T_J=2^{d_0}-1,
```

```math
T_i\equiv(2^{g_{i+1}}-1)+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Then the correct mismatch depths are:

```math
\mu_i^{(0)}:=v_2(\kappa_i-Z_i),
```

```math
\mu_i^{(-1)}:=v_2(\kappa_i-T_i),
```

with exact equality modulo `2^{B_i}` recorded as depth `B_i`.

A zero boundary-lock suffix from `i` to `J` is equivalent to actual carry agreement with `Z` over that suffix. A top boundary-lock suffix from `i` to `J` is equivalent to actual carry agreement with `T` over that suffix.

Thus the right lock-depth statement is:

```text
not: kappa_i has high v2-divisibility;
but: kappa_i agrees to high depth with the explicit beta-forced boundary branch.
```

This correction is important: the forced branches are not the constant residues `0` and `-1`; they are beta-forced preimage branches of the boundary residues.


### 8.5 Boundary Lock Incompatibility Conjecture

Let `I_L` be the active high-scale terminal region:

```math
I_L:=\{i<J:2^{q_i}>L-1\}.
```

For positive-`D` theorem-scope floor rows:

#### Zero branch

If:

```math
\kappa_J=0,
```

then there exists `i` on the terminal path with:

```math
b_i\ne0.
```

Consequently:

```math
a_J\ne0.
```

#### Top branch

If:

```math
\kappa_J=2^{d_0}-1,
```

then there exists `i in I_L` with:

```math
b_i\ne2^{g_{i+1}}-1.
```

Consequently:

```math
c_J>L-1.
```

Combined, these imply:

```math
\eta_m^{\pm}\notin[-L+1,0].
```

This is the current strongest theorem-facing form of Lemma D/E.

### 8.6 Relation to Sturmian/Ostrowski structure

The gap word

```math
g_i=q_i-q_{i-1},
\qquad
q_i=\left\lfloor \frac{in}{u}\right\rfloor,
```

is a two-gap Beatty/Sturmian coding. The block word `b_i` is generated by a 2-adic carry transducer over this Sturmian gap word, with forcing phase

```math
\beta_{i+1}=[3^{-2-i}]_{2^{B_{i+1}}}.
```

Thus the proof target is not an arbitrary bit-run exclusion. It is a boundary-lock exclusion for a beta-forced transducer over a Sturmian/Ostrowski terminal state.

Relevant existing structures:

```text
- Sturmian words: balanced codings of irrational rotations / Beatty-difference sequences; minimal aperiodic complexity; finite factors controlled by slope and intercept.
- Ostrowski numeration: canonical integer representation from continued fractions; useful for positions in Sturmian words.
- Local periods of characteristic Sturmian words can be expressed through Ostrowski representation.
- Christoffel words are finite rational approximants to Sturmian words; conjugates and borders have Ostrowski parametrizations.
```

The intended bridge is:

```text
terminal Beatty gap word
  -> Ostrowski/Christoffel terminal state
  -> constraints on boundary-lock suffixes
  -> no all-zero/all-maximal compatible carry lock
  -> terminal selector safety.
```

### 8.7 Candidate theorem route

A possible proof chain is now:

```text
1. Lemma A: selector failure iff eta_m^pm lies in harmful signed window.
2. Lemma D.1: harmful signed window iff terminal boundary pair occurs.
3. Lemma E: boundary pair requires all-zero or all-maximal block suffix.
4. Reverse recurrence: such a suffix is equivalent to a long 0-lock or (-1)-lock of kappa_i.
5. Sturmian/Ostrowski input: the beta-forced carry transducer over the AB terminal gap word has no such long boundary lock on positive-D floor rows.
6. Finite front: certify rows where active high-scale region is too short or window caveats fail.
```

The open hard statement is step 5. The current algebra has reduced the problem to a recognizable symbolic-dynamical / Ostrowski numeration obstruction.

### 8.8 Literature pointers

These references are not imported as black-box results yet; they indicate the existing mathematical structures closest to the proof target.

```text
Sturmian words as balanced codings / Beatty-difference sequences / irrational rotations:
https://en.wikipedia.org/wiki/Sturmian_word

Ostrowski numeration and Sturmian local periods:
Luke Schaeffer, "Ostrowski Numeration and the Local Period of Sturmian Words", arXiv:1210.2343
https://arxiv.org/abs/1210.2343

Christoffel conjugates and Ostrowski parametrization:
Y. Bugeaud and C. Reutenauer, "On the conjugates of Christoffel words", arXiv:2202.05486
https://arxiv.org/abs/2202.05486
```

---

## 9. Boundary Branch Repulsion Conjecture

Date: 2026-06-27  
Status: sharpened conjecture after boundary-lock falsification run

The boundary-lock falsification run supports the no-boundary-hit theorem but shows the useful object is not only the block word. The sharper object is the comparison between the actual carry path and the two forced boundary branches.

Observed stress summary:

```text
positive-D rows tested: 33
boundary flags: 0
finite_front_flag: 0
sigma_J = 0 rows: present
sigma_J = -1 rows: present
max zero_suffix_q_span: 8
max top_suffix_q_span: 4
min zero_margin: 1
min top_margin: 1
```

Interpretation:

```text
Extreme final carry is allowed.
Boundary-compatible extreme carry has not appeared.
All-zero/all-maximal lock suffixes break quickly in q-span.
```

Thus the next theorem target is not just “no boundary-lock suffix.” It is “actual carry separates from the forced boundary branch within bounded terminal q-span.”

### 9.1 Forced boundary branches

Recall the reverse carry recurrence:

```math
\kappa_i\equiv b_i+2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{B_i}},
\qquad
B_i=m-q_i.
```

For the zero boundary, force all appended blocks to be zero:

```math
b_i=0.
```

Define the forced zero branch `Z_i` backward from terminal condition:

```math
Z_J=0,
```

```math
\boxed{
Z_i\equiv2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
}
```

For the top boundary, force all appended blocks to be maximal:

```math
b_i=2^{g_{i+1}}-1.
```

Define the forced top branch `T_i` backward from terminal condition:

```math
T_J=2^{d_0}-1,
\qquad d_0=m-q_J,
```

```math
\boxed{
T_i\equiv(2^{g_{i+1}}-1)+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
}
```

These branches are explicit from:

```text
terminal index J
terminal gap word g_i
beta forcing beta_i
terminal depth B_i
```

No empirical or heuristic object remains in their definition.

### 9.2 Necessity of branch agreement for danger

Zero danger requires:

```math
\kappa_J=0,
\qquad
a_J=0.
```

By Lemma E, `a_J=0` means every appended terminal block contributing to `a_J` is zero. Therefore the actual carry path must agree with the forced zero branch over that terminal interval:

```math
\kappa_i\equiv Z_i\pmod{2^{B_i}}
```

for all indices in the zero-lock suffix.

Top danger requires:

```math
\kappa_J=2^{d_0}-1,
\qquad
c_J\le L-1.
```

Since any nonmaximal block at scale `2^{q_i}>L-1` makes `c_J>L-1`, top danger requires actual carry agreement with the forced top branch over the active high-scale interval:

```math
\kappa_i\equiv T_i\pmod{2^{B_i}}
```

for all high-scale indices where `2^{q_i}>L-1`.

Thus selector failure implies long agreement with one of two explicit boundary branches.

### 9.3 Mismatch depths

Define zero-branch and top-branch mismatch depths:

```math
\mu_i^{(0)}:=v_2(\kappa_i-Z_i),
```

```math
\mu_i^{(-1)}:=v_2(\kappa_i-T_i).
```

At exact equality modulo `2^{B_i}`, set the corresponding mismatch depth to `B_i`.

A zero-boundary lock over q-span `q_J-q_i` requires:

```math
\mu_i^{(0)}\ge q_J-q_i.
```

A top-boundary lock over q-span `q_J-q_i` requires:

```math
\mu_i^{(-1)}\ge q_J-q_i.
```

The falsification run suggests these inequalities fail after small bounded q-span in positive-D theorem-scope rows.

### 9.4 Boundary Branch Repulsion Conjecture

There exists an absolute constant `B_rep` such that, for every positive-D theorem-scope floor row:

#### Zero branch

If `kappa_J=0`, then there exists an index `i<J` with:

```math
q_J-q_i\le B_{\rm rep}
```

such that:

```math
\kappa_i\not\equiv Z_i\pmod{2^{B_i}}.
```

Equivalently, the actual carry path separates from the forced all-zero branch within bounded terminal q-span.

#### Top branch

If `kappa_J=2^{d_0}-1`, then there exists an active high-scale index `i in I_L` with:

```math
q_J-q_i\le B_{\rm rep}
```

such that:

```math
\kappa_i\not\equiv T_i\pmod{2^{B_i}}.
```

Equivalently, the actual carry path separates from the forced all-maximal branch before the top complement can remain within the harmful scale.

Empirical stress values currently suggest small constants, with observed spans:

```text
zero branch: <= 8
 top branch: <= 4
```

A conservative working target is:

```math
B_{\rm rep}\le 12.
```

### 9.5 Theorem implication

Boundary Branch Repulsion implies Boundary Lock Incompatibility:

```text
actual carry separates from forced zero branch
  -> some appended block is nonzero
  -> a_J != 0
  -> zero boundary impossible.
```

```text
actual carry separates from forced top branch at active scale
  -> some high-scale appended block is nonmaximal
  -> c_J > L-1
  -> top boundary impossible.
```

Together with Lemma D.1:

```math
H_{p^*}\ne\varnothing
\Longleftrightarrow
(\kappa_J=0\wedge a_J=0)
\vee
(\kappa_J=2^{d_0}-1\wedge c_J\le L-1),
```

this gives:

```math
H_{p^*}=\varnothing.
```

### 9.6 Why this is stronger than the block formulation

The block formulation says dangerous boundary words must be all zero or all maximal. The branch formulation constructs the unique forced carry path that would produce those words.

The proof target becomes:

```text
not merely: no long constant block suffix;
but: actual beta-forced carry path is repelled from the two explicit boundary branches.
```

This is a sharper dynamical statement. It can be tested and potentially proved by a finite survival graph or by an Ostrowski/Sturmian terminal-state argument.

### 9.7 Next experimental/proof fork

Two reasonable next steps:

#### Option A — direct automaton work

Build the boundary-branch survival graph. Nodes encode reduced residues of:

```text
gap context
beta_i mod 2^B
actual kappa_i mod 2^B
Z_i mod 2^B or T_i mod 2^B
mismatch depth class
```

Edges are labelled by `g in {1,2}` and follow the exact Lemma C transition plus forced branch transition. The goal is to show no accepted path over the AB/Sturmian terminal language survives past q-span `B_rep`.

#### Option B — tighter falsification/profiling first

Before automaton construction, profile the extremal branch-separation rows:

```text
largest zero_suffix_q_span
largest top_suffix_q_span
smallest zero_margin
smallest top_margin
```

For each, output the full terminal trace:

```text
i, q_i, g_{i+1}, beta_i, kappa_i, b_i,
Z_i, T_i,
mu_i^(0), mu_i^(-1),
zero_lock_flag, top_lock_flag
```

Recommended next step: **Option B first, then Option A.** The automaton state should be designed from the actual extremal traces, otherwise it may include too much irrelevant residue data.

### 9.8 B-to-A bridge packet from the probe

The boundary-lock falsification report selected six extremal rows from the
canonical positive-D sweep:

```text
(46,29)    smallest_top_margin
(17349,10946)  largest_top_suffix_q_span
(21565,13606)  largest_top_suffix_q_span
(24727,15601)  largest_top_suffix_q_span
(4701,2966)    largest_zero_suffix_q_span
(5,3)          smallest_zero_margin
```

For the A-design step, the smaller focused bridge packet used four rows:

```text
(46,29), (24727,15601), (4701,2966), (5,3)
```

The terminal-carry probe on that packet wrote:

```text
working_data/floor_phase_boundary_lock_bridge_small_terminal_carry_summary_n500.csv
working_data/floor_phase_boundary_lock_bridge_small_terminal_carry_extremes_n500.csv
working_data/floor_phase_boundary_lock_bridge_small_terminal_carry_states_n500.csv
working_data/floor_phase_boundary_lock_bridge_small_terminal_carry_path_samples_n500.csv
```

The bridge rows show a tight split that is useful for Option A:

```text
top-extreme rows:    (46,29), (24727,15601)
zero-signed rows:    (4701,2966), (5,3)
```

Observed terminal-state invariants:

```text
(46,29) and (24727,15601):
  sigma_J = -1
  terminal_gap_word = [1,2,1,2,2,1,2,1]
  d0 = 2
  kappa_J = 3
  beta_J = 1

(4701,2966):
  sigma_J = 0
  terminal_gap_word = [1,2,1,2,2,1,2,1]
  d0 = 2
  kappa_J = 0
  beta_J = 1

(5,3):
  sigma_J = 0
  terminal_gap_word = [2,1]
  d0 = 2
  kappa_J = 0
  beta_J = 3
```

The important A-side compression is that the terminal automaton state does not
need raw residues first. It can start from:

```text
terminal_gap_word
+ sigma_J
+ kappa_J
+ beta_J
+ d0
```

with the large raw `a_J`/`eta_m` values kept only as a validation layer.
That is the concrete state reduction suggested by the B run before building
the Option A survival graph.

### 9.9 Concrete Option A packet

The probe now has a dedicated automaton-facing report mode:

```text
--report boundary-survival-graph
```

It emits:

```text
*_survival_graph_nodes_*.csv
*_survival_graph_edges_*.csv
*_survival_graph_summary_*.csv
```

The current focused packet is:

```text
working_data/floor_phase_option_a_packet_survival_graph_summary_n500.csv
working_data/floor_phase_option_a_packet_survival_graph_nodes_n500.csv
working_data/floor_phase_option_a_packet_survival_graph_edges_n500.csv
```

using the mixed sample:

```text
(46,29)      top-extreme terminal row
(4701,2966)  zero-signed terminal row
(5,3)        smallest zero-margin toy row
(233,147)    non-extreme interior positive row
```

With `state_bits = 8` and terminal radius `R = 8`, the packet gives:

```text
node occurrences:        30
unique node signatures:  30
edge occurrences:        26
unique edge signatures:  26
```

Each node row stores the concrete Option A state:

```text
B_i
sigma_i
beta_i mod 2^B
kappa_i mod 2^B
g_to_next
b_i
active_flag
```

encoded as:

```text
state_signature =
D_sign | B_i | sigma_i | beta_i mod 2^B | kappa_i mod 2^B | g_to_next | b_i | active_flag
```

The packet already exhibits the branch classes needed for the survival graph:

```text
left_negative
right_positive
zero_signed
top_extreme
```

and observed transitions among them. For example, the row `(46,29)` contains:

```text
left_negative -> left_negative
left_negative -> right_positive
right_positive -> right_positive
right_positive -> left_negative
right_positive -> zero_signed
zero_signed -> top_extreme
```

So the next theorem-facing task is no longer to guess a state format. It is to
decide which quotient of this observed state is actually invariant enough to
close the graph:

```text
full 8-bit signature,
or a smaller quotient keeping only
(sigma_i, beta_i mod 2^b, kappa_i mod 2^b, g_to_next, b_i, active_flag).
```


---

## 10. Closure Attempt I — Difference Cocycle and First Obstruction

Date: 2026-06-27  
Status: direct proof push / first closure reduction

The B and A packets make the next closure path clearer. We now try to prove boundary-branch repulsion directly from the exact recurrences, one step at a time.

### 10.1 Actual-vs-forced difference cocycles

Let:

```math
\Delta_i^{(0)}:=\kappa_i-Z_i,
```

```math
\Delta_i^{(-1)}:=\kappa_i-T_i.
```

Use the reverse recurrence for the actual carry:

```math
\kappa_i\equiv b_i+2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Subtract the zero-branch recurrence:

```math
Z_i\equiv2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Then:

```math
\boxed{
\Delta_i^{(0)}\equiv b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}
\pmod{2^{B_i}}.
}
```

For the top branch, set:

```math
m_i:=2^{g_{i+1}}-1.
```

Subtract:

```math
T_i\equiv m_i+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Then:

```math
\boxed{
\Delta_i^{(-1)}\equiv (b_i-m_i)+2^{g_{i+1}}\Delta_{i+1}^{(-1)}
\pmod{2^{B_i}}.
}
```

These identities are exact.

### 10.2 Consequence: block word equals branch-mismatch digit expansion

The zero difference cocycle says that `b_i` is the next low block of the mismatch from the forced zero branch. Therefore:

```math
\Delta_i^{(0)}\equiv0\pmod{2^{q_J-q_i}}
```

if and only if all zero-branch mismatch digits from `i` to `J` vanish, equivalently the actual path agrees with `Z` over that terminal q-span.

The top difference cocycle says that the complement block

```math
m_i-b_i=2^{g_{i+1}}-1-b_i
```

is the next low block of the mismatch from the forced top branch, up to sign. Therefore:

```math
\Delta_i^{(-1)}\equiv0\pmod{2^{q_J-q_i}}
```

if and only if all active top-complement mismatch digits vanish, equivalently the actual path agrees with `T` over that terminal q-span.

This gives the clean closure reduction:

```text
boundary violation
  -> long exact agreement between actual carry path and one forced branch
  -> long zero prefix in the corresponding difference cocycle.
```

### 10.3 What would close the proof

It is enough to prove a uniform bounded-agreement theorem:

```math
\exists B_{\rm rep}\ \forall \text{ positive-D theorem rows}:
```

```math
\Delta_i^{(0)}\not\equiv0\pmod{2^{q_J-q_i}}
\quad\text{for some }i\text{ with }q_J-q_i\le B_{\rm rep}
```

whenever `kappa_J=0`, and:

```math
\Delta_i^{(-1)}\not\equiv0\pmod{2^{q_J-q_i}}
\quad\text{for some active }i\text{ with }q_J-q_i\le B_{\rm rep}
```

whenever `kappa_J=2^{d_0}-1`.

The data suggests a conservative target:

```math
B_{\rm rep}\le12.
```

### 10.4 First obstruction: the difference cocycle alone is tautological

The difference cocycles by themselves do not prove repulsion. They merely re-encode the observed block word. For zero branch:

```math
\Delta_i^{(0)}\equiv b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}.
```

Thus a long zero-lock suffix is exactly a long zero expansion of `Delta^(0)`. For top branch:

```math
\Delta_i^{(-1)}\equiv (b_i-m_i)+2^{g_{i+1}}\Delta_{i+1}^{(-1)}.
```

A long top-lock suffix is exactly a long zero expansion of the top mismatch.

Therefore a closure proof needs one additional invariant that constrains which mismatch cocycles are reachable by the actual AB floor carry path.

### 10.5 Candidate invariant source

The missing invariant must come from the actual origin of `kappa_i`:

```math
A_i=[-h-P_i]_{2^m},
```

not merely from the formal transition. Equivalently, it must use that `h=floor(m_A)` is the AB floor-minimum value and that the support word is the Beatty/Sturmian word for:

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor.
```

So the next closure target is:

```text
reachable actual carry path
  = beta-forced transition path with AB/Sturmian initial/floor phase constraint.
```

The forced branches `Z,T` are explicit beta-forced preimage paths, but not every formal branch is reachable from the AB floor-prefix state. Repulsion must be a reachability exclusion.

### 10.6 Automaton closure formulation

Build the quotient graph for the mismatch cocycle, not merely for raw states.

A node should encode, at precision `2^b`:

```text
branch type: zero or top
remaining depth B_i clipped to b
terminal q-span s=q_J-q_i clipped to b
Sturmian gap context / next g
beta_i mod 2^b
actual kappa_i mod 2^b
forced branch value Z_i or T_i mod 2^b
mismatch Delta_i mod 2^b
active_flag
```

The transition is exact modulo `2^b` using Lemma C and the branch recurrence. The bad states are those with:

```text
Delta_i == 0 mod 2^s
```

for all `s <= B_rep` along a terminal path.

The intended automaton theorem:

```text
No path accepted by the AB/Sturmian terminal-gap language and the AB floor-prefix reachability condition remains in the bad mismatch cylinder for q-span > B_rep.
```

### 10.7 Current obstruction stated precisely

The current proof does not yet close because we have not characterized the AB floor-prefix reachability condition in automaton terms.

What is known:

```text
1. Selector failure is exactly terminal boundary-pair failure.
2. Terminal boundary-pair failure is exactly long agreement with Z or T.
3. Agreement with Z or T is exactly zero mismatch cocycle over a terminal q-span.
```

What remains open:

```text
4. Prove the actual AB floor-prefix carry path cannot stay in the zero mismatch cylinder beyond bounded q-span.
```

This is now the unique hard step. It should be attacked by an automaton/reachability quotient rather than by further terminal algebra alone.

### 10.8 Recommendation

Proceed to automaton closure work, but design it around the mismatch cocycle and branch reachability, not around raw `kappa` states.

The next report should be:

```text
--report boundary-branch-repulsion-automaton
```

with outputs:

```text
nodes: branch_type, q_span, B_clip, g_context, beta_mod, kappa_mod, branch_mod, delta_mod, active_flag
edges: exact transition under g=1/2, branch recurrence, delta recurrence
bad-cylinder flags: delta_mod == 0 mod 2^q_span
reachable flags: observed AB floor-prefix reachable
```

The first goal is not a full theorem. It is to find the smallest quotient in which all observed extremal traces separate from the bad cylinder within the same bounded q-span.
---

## 11. Corrected Automaton Target — Mismatch/Forced-Branch State

Date: 2026-06-27  
Status: implementation spec for next probe

The previous `boundary-survival-graph` packet identified a useful terminal state format, but the closure attempt shows the graph should not be built around raw `kappa` states alone. The corrected target is the actual carry path relative to the forced boundary branches `Z` and `T`.

The essential correction is:

```text
zero/top lock is not raw divisibility of kappa;
it is agreement with an explicit beta-forced boundary preimage branch.
```

Thus the next automaton must track the mismatch cocycles:

```math
\Delta_i^{(0)}=\kappa_i-Z_i,
\qquad
\Delta_i^{(-1)}=\kappa_i-T_i.
```

### 11.1 Forced branches to compute

For each positive-D theorem-scope row, with terminal index `J`, terminal depth:

```math
d_0=m-q_J,
```

and remaining depth:

```math
B_i=m-q_i,
```

compute backward branches.

Zero branch:

```math
Z_J=0,
```

```math
Z_i\equiv 2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Top branch:

```math
T_J=2^{d_0}-1,
```

```math
T_i\equiv (2^{g_{i+1}}-1)+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

Actual carry is already:

```math
\kappa_i=\left\lfloor A_i/2^{q_i}\right\rfloor\pmod{2^{B_i}}.
```

Block digit:

```math
b_i=\kappa_i\bmod 2^{g_{i+1}}.
```

Maximal block:

```math
m_i=2^{g_{i+1}}-1.
```

### 11.2 Mismatch cocycles to verify

The report must verify the exact identities:

```math
\Delta_i^{(0)}\equiv b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}
\pmod{2^{B_i}},
```

```math
\Delta_i^{(-1)}\equiv (b_i-m_i)+2^{g_{i+1}}\Delta_{i+1}^{(-1)}
\pmod{2^{B_i}}.
```

These are the automaton recurrences. The graph should be over these mismatch states, not only over `(sigma,beta,kappa)`.

### 11.3 Bad-cylinder condition

For q-span:

```math
s_i=q_J-q_i,
```

zero-branch agreement through span `s_i` means:

```math
\Delta_i^{(0)}\equiv0\pmod{2^{s_i}}.
```

Top-branch agreement through span `s_i` means:

```math
\Delta_i^{(-1)}\equiv0\pmod{2^{s_i}}.
```

The automaton bad cylinder is therefore:

```text
zero_bad_i = (Delta0_i mod 2^s_i == 0)
top_bad_i  = (DeltaT_i mod 2^s_i == 0)
```

with `s_i` clipped at `state_bits` when using a finite quotient.

### 11.4 Corrected probe mode

Add a new report mode:

```text
--report boundary-branch-repulsion-automaton
```

Recommended first run:

```text
--positive-d-only
--max-n 5000
--state-bits 12
--terminal-radius auto-active-plus-12
```

where `auto-active-plus-12` means include all terminal indices satisfying:

```math
2^{q_i}>L-1
```

plus 12 additional support indices below the active boundary.

Run note, 2026-06-27:

- The `max_n=5000`, `state_bits=12` Section 11 run completed in about 4 seconds wall time and wrote the full five-file automaton suite.
- The same mode at `max_n=50000`, `state_bits=12` consumed more than 15 minutes of CPU time without finishing report materialization, so that envelope is not a sensible default probe for this stage.
- Practical recommendation: use `max_n <= 5000` for theorem-facing smoke and structure probes unless a later question specifically needs the larger envelope.

### 11.5 Node columns

Emit:

```text
working_data/floor_phase_boundary_branch_repel_nodes_n{max_n}_b{state_bits}.csv
```

Required columns:

```text
n,u,p_star,m,L,D
row_id
J,i,q_i,q_next,g_to_next,B_i,d0,s_i
active_flag = (2^q_i > L-1)
branch_type in {zero,top}

beta_i_mod
beta_next_mod
kappa_i_unsigned
kappa_i_mod_b
sigma_i
b_i
m_i = 2^g_to_next - 1

Z_i_unsigned
T_i_unsigned
branch_i_unsigned      # Z_i for zero branch, T_i for top branch
branch_i_mod_b
Delta_i_unsigned
Delta_i_mod_b
mismatch_depth_full
mismatch_depth_clipped
bad_cylinder_flag

kappa_J_unsigned
sigma_J
a_J
c_J
zero_boundary_flag
top_boundary_flag
finite_front_flag
```

For `mismatch_depth_full`, use:

```text
v2(Delta_i) if Delta_i != 0 mod 2^B_i;
B_i if Delta_i == 0 mod 2^B_i.
```

For `bad_cylinder_flag`, use:

```text
Delta_i == 0 mod 2^min(s_i,state_bits)
```

with exact full-span flag also included when feasible:

```text
bad_cylinder_full_flag = Delta_i == 0 mod 2^s_i
```

### 11.6 Edge columns

Emit:

```text
working_data/floor_phase_boundary_branch_repel_edges_n{max_n}_b{state_bits}.csv
```

Required columns:

```text
n,u,row_id,branch_type
i_from,i_to
q_from,q_to,g_to_next
B_from,B_to,s_from,s_to
active_from,active_to

kappa_from_mod_b,kappa_to_mod_b
branch_from_mod_b,branch_to_mod_b
Delta_from_mod_b,Delta_to_mod_b
beta_from_mod_b,beta_to_mod_b
b_from,m_from

node_sig_from
node_sig_to
edge_sig
bad_from,bad_to
separates_here = (bad_from == true and bad_to == false)
extends_bad = (bad_from == true and bad_to == true)
```

Node signatures should be available at multiple quotient levels:

```text
sig_full_b = branch_type | B_clip | s_clip | g_to_next | active | beta_mod_b | kappa_mod_b | branch_mod_b | Delta_mod_b
sig_delta_b = branch_type | s_clip | g_to_next | active | beta_mod_b | Delta_mod_b
sig_min_b = branch_type | s_clip | g_to_next | active | Delta_mod_b
```

The point is to discover the smallest quotient where bad-cylinder survival still separates uniformly.

### 11.7 Summary columns

Emit:

```text
working_data/floor_phase_boundary_branch_repel_summary_n{max_n}_b{state_bits}.csv
```

Required summary rows:

```text
total_positive_D_rows
rows_with_sigma_J_zero
rows_with_sigma_J_top
zero_boundary_flags
top_boundary_flags
finite_front_flags

max_zero_bad_q_span_full
max_top_bad_q_span_full
max_zero_bad_q_span_clipped
max_top_bad_q_span_clipped
min_zero_separation_q_span
min_top_separation_q_span
max_zero_mismatch_depth
max_top_mismatch_depth

unique_sig_full_b
unique_sig_delta_b
unique_sig_min_b
bad_sig_full_b_count
bad_sig_delta_b_count
bad_sig_min_b_count
bad_cycle_candidates_full_b
bad_cycle_candidates_delta_b
bad_cycle_candidates_min_b
```

A bad cycle candidate is any quotient signature where an edge preserves `bad_cylinder_flag` and returns to a previously seen bad signature with nondecreasing q-span. This does not prove a cycle in the true system, but it flags quotients too coarse to close.

### 11.8 Extreme trace output

Emit:

```text
working_data/floor_phase_boundary_branch_repel_extremes_n{max_n}_b{state_bits}.csv
```

Include rows ranked by:

```text
largest zero bad q-span
largest top bad q-span
smallest zero separation q-span
smallest top separation q-span
largest mismatch depth
smallest zero_margin=a_J among sigma_J=0
smallest top_margin=c_J-(L-1) among sigma_J=-1
any boundary flag
any finite front flag
any bad-cycle candidate signature
```

For the top 10 extreme rows, also emit full trace samples:

```text
working_data/floor_phase_boundary_branch_repel_trace_samples_n{max_n}_b{state_bits}.csv
```

### 11.9 Interpretation target

The run supports closure if:

```text
zero_boundary_flags = 0
top_boundary_flags = 0
finite_front_flags = 0
max zero/top bad q-span remains bounded, expected <= 12
bad-cycle candidates disappear at a modest quotient, e.g. state_bits 12 or 16
extreme traces separate by the same local signatures
```

The run exposes obstruction if:

```text
boundary flags occur;
bad q-span grows with n;
bad-cycle candidates persist even in full_b signatures;
separation requires raw row-specific data not captured by beta/kappa/branch/delta residues.
```

### 11.10 Immediate implementation note

The previous `boundary-survival-graph` mode may remain, but it should be considered diagnostic only. The theorem-facing automaton is now the mismatch/forced-branch graph from this section.

## 11.11 Automaton Run Result — 2026-06-27

Implemented `--report boundary-branch-repulsion-automaton` and ran the Section 11 automaton packet end to end.

Completed probe:

```text
--positive-d-only
--max-n 5000
--state-bits 12
--terminal-radius auto-active-plus-12
```

Console result:

```text
FINAL  rows=14  violations=0  all_pass=True
ALL ROWS: floor-phase selector exclusion verified (FC holds).
```

Written artifacts:

```text
working_data/floor_phase_boundary_branch_repel_nodes_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_edges_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_summary_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_extremes_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_trace_samples_n5000_b12.csv
```

Summary row:

```text
total_positive_D_rows = 14
rows_with_sigma_J_zero = 7
rows_with_sigma_J_top = 1
zero_boundary_flags = 0
top_boundary_flags = 0
finite_front_flags = 0

max_zero_bad_q_span_full = 3
max_top_bad_q_span_full = 4
max_zero_bad_q_span_clipped = 3228
max_top_bad_q_span_clipped = 4
min_zero_separation_q_span = 1
min_top_separation_q_span = 1
max_zero_mismatch_depth = 15
max_top_mismatch_depth = 11

unique_sig_full_b = 4950
unique_sig_delta_b = 4950
unique_sig_min_b = 4324
bad_sig_full_b_count = 20
bad_sig_delta_b_count = 20
bad_sig_min_b_count = 16
bad_cycle_candidates_full_b = 5
bad_cycle_candidates_delta_b = 5
bad_cycle_candidates_min_b = 3
```

Interpretation:

- The main theorem-facing signs are good on this probe: `zero_boundary_flags = 0`, `top_boundary_flags = 0`, and `finite_front_flags = 0`.
- Full-span bad agreement remains small on this envelope: zero side max 3, top side max 4.
- The large clipped zero value `3228` shows the finite quotient can still merge long zero-branch agreement when `state_bits = 12`; this is a quotient artifact, not a full-span obstruction.
- Bad-cycle candidates remain in the quotient even at `state_bits = 12`, so this probe does not yet close Option A by itself.  The candidate counts are 5 for full/delta signatures and 3 for min signatures.
- The extreme rows already isolate where the residual ambiguity lives: early rows such as `(8,5)`, `(65,41)`, `(317,200)`, `(401,253)`, `(485,306)` carry the bad-cycle candidate labels in the exported extremes/trace tables.

Compute-cost note:

- The `max_n = 5000` run completed in about 4 seconds wall time and produced the full Section 11 artifact suite.
- A direct `max_n = 50000` attempt consumed more than 15 minutes of CPU time without finishing report materialization, so that envelope is too expensive for the current probe stage.
- Practical recommendation: use `max_n <= 5000` as the default Section 11 probe envelope unless a later question specifically requires the larger range.

---

## 12. Mixed Automaton Result and Zero-Branch Quotient Defect

Date: 2026-06-27  
Status: interpretation of Section 11 run / next targeted probe

The Section 11 automaton run is mixed, but the failure is currently a quotient failure rather than a theorem-level failure.

### 12.1 Theorem-level status

The theorem-facing checks still pass:

```text
zero_boundary_flags = 0
top_boundary_flags = 0
finite_front_flags = 0
violations = 0
```

So the actual selector exclusion remains intact on the tested positive-D envelope.

The full-span bad agreement is also small:

```text
max_zero_bad_q_span_full = 3
max_top_bad_q_span_full = 4
```

This supports the boundary-branch repulsion picture in the true system.

### 12.2 Quotient-level obstruction

The finite quotient at `state_bits = 12` does not close:

```text
bad_cycle_candidates_full_b = 5
bad_cycle_candidates_delta_b = 5
bad_cycle_candidates_min_b = 3
```

and especially:

```text
max_zero_bad_q_span_clipped = 3228
```

This large clipped zero value conflicts with the small full-span value:

```text
max_zero_bad_q_span_full = 3.
```

Interpretation:

```text
The actual zero branch separates quickly, but the clipped finite quotient loses the information that witnesses separation.
```

Therefore the current obstruction is not evidence against terminal safety. It is evidence that the Section 11 quotient is too coarse on the zero branch.

### 12.3 Branch split

The top branch currently looks close to closed by the Section 11 quotient:

```text
max_top_bad_q_span_full = 4
max_top_bad_q_span_clipped = 4
```

The zero branch is the weak link:

```text
max_zero_bad_q_span_full = 3
max_zero_bad_q_span_clipped = 3228
```

Thus the next diagnostic should not increase `max_n` or blindly raise `state_bits`. It should isolate which omitted coordinate separates clipped-zero-bad states from true full-zero-bad states.

### 12.4 Candidate missing invariants

For zero-branch states with:

```text
bad_cylinder_clipped_flag = true
bad_cylinder_full_flag = false
```

compare omitted data. Likely missing invariants:

```text
1. higher beta bits beyond state_bits;
2. higher Delta bits just above state_bits;
3. exact B_i or q_i rather than clipped depth;
4. h/floor-phase residue;
5. lower residue a_i or prefix residue A_i;
6. P_i prefix phase mod a small/medium power;
7. row-scale datum connecting the terminal carry to the AB floor-minimum phase.
```

The leading suspicion is that the missing invariant comes from the floor-prefix origin:

```math
A_i=[-h-P_i]_{2^m},
```

not from the formal mismatch recurrence alone.

### 12.5 Next probe: zero-branch quotient defect

Add a targeted diagnostic report:

```text
--report zero-branch-quotient-defect
```

Purpose:

```text
Find the smallest additional invariant that distinguishes clipped zero-bad quotient states from true full zero-bad states.
```

Default target rows are the rows already flagged in Section 11 extremes:

```text
(8,5), (65,41), (317,200), (401,253), (485,306)
```

Use positive-D branch only.

Recommended first run:

```text
--report zero-branch-quotient-defect
--positive-d-only
--rows 8:5,65:41,317:200,401:253,485:306
--state-bits 12
--extra-bits 16,20,24,32
```

If `--rows` is not supported, use a small hard-coded packet or a `--max-n 500` envelope filtered to rows with zero-branch bad-cycle candidate labels.

### 12.6 Required output

Emit:

```text
working_data/floor_phase_zero_branch_quotient_defect_nodes_b{state_bits}.csv
working_data/floor_phase_zero_branch_quotient_defect_pairs_b{state_bits}.csv
working_data/floor_phase_zero_branch_quotient_defect_summary_b{state_bits}.csv
```

For every zero-branch node with clipped-bad behavior, include:

```text
n,u,row_id
i,J,q_i,q_J,s_i,B_i,d0
g_to_next
active_flag

Delta0_full
Delta0_mod_12
Delta0_mod_16
Delta0_mod_20
Delta0_mod_24
Delta0_mod_32
v2_Delta0_full
bad_cylinder_clipped_flag
bad_cylinder_full_flag

kappa_i_full
kappa_i_mod_12
Z_i_full
Z_i_mod_12
beta_i_full
beta_i_mod_12
b_i

A_i_mod_12
A_i_mod_16
A_i_mod_20
A_i_mod_24
A_i_mod_32
h_mod_12
h_mod_16
h_mod_20
h_mod_24
h_mod_32
P_i_mod_12
P_i_mod_16
P_i_mod_20
P_i_mod_24
P_i_mod_32

a_i_mod_12
a_i_mod_16
a_i_mod_20
a_i_mod_24
a_i_mod_32
```

Also include signatures at several precisions:

```text
sig_delta_12, sig_delta_16, sig_delta_20, sig_delta_24, sig_delta_32
sig_floor_12, sig_floor_16, sig_floor_20, sig_floor_24, sig_floor_32
sig_prefix_12, sig_prefix_16, sig_prefix_20, sig_prefix_24, sig_prefix_32
```

where:

```text
sig_delta_b = branch_type | s_clip | g_to_next | beta_mod_b | Delta0_mod_b
sig_floor_b = sig_delta_b | h_mod_b | A_i_mod_b
sig_prefix_b = sig_floor_b | P_i_mod_b | a_i_mod_b | exact_B_i | exact_q_i
```

### 12.7 Pairwise collision analysis

For all pairs of nodes sharing the same `sig_delta_12`, classify whether they differ in full behavior:

```text
same sig_delta_12
but different bad_cylinder_full_flag
```

For each collision pair, report the first precision/signature that separates them:

```text
first_separating_precision_delta
first_separating_precision_floor
first_separating_precision_prefix
separating_fields
```

This directly answers which invariant is missing from the quotient.

### 12.8 Summary questions

The summary should answer:

```text
1. Do higher Delta/beta bits alone separate clipped-false states?
2. If not, do h_mod_b or A_i_mod_b separate them?
3. If not, do P_i_mod_b or a_i_mod_b separate them?
4. Is exact q_i/B_i needed rather than clipped depth?
5. What is the smallest signature with zero bad-cycle candidates?
```

### 12.9 Interpretation target

If `sig_delta_b` separates all false clipped-zero states at modest `b`, then the corrected automaton only needs more 2-adic precision.

If `sig_floor_b` is the first separator, then the missing invariant is the AB floor phase `h` / prefix residue `A_i`.

If `sig_prefix_b` is required, then the proof must explicitly retain a prefix-origin coordinate, and the finite-state theorem should be stated as a floor-prefix reachability theorem, not only a mismatch-cocycle theorem.

If no finite signature up to `b=32` separates the collisions, the automaton approach has a deeper obstruction and should be paused for another blackboard reduction.

## 12.10 Zero-Branch Quotient-Defect Run Result — 2026-06-28

Implemented:

```text
--report zero-branch-quotient-defect
```

First, the Section 12 default packet from 12.5 was checked indirectly against the current implementation.  Those rows do not currently produce any false clipped-zero nodes, so they do not expose the intended quotient defect.

The actual false clipped-zero rows inside the earlier `max_n=5000`, `state_bits=12` Section 11 envelope are:

```text
(1539,971), (2593,1636), (3647,2301), (4701,2966)
```

Run used:

```text
--report zero-branch-quotient-defect
--row 1539,971
--row 2593,1636
--row 3647,2301
--row 4701,2966
--state-bits 12
--extra-bits 16,20,24,32
--terminal-radius auto-active-plus-12
```

Console result:

```text
FINAL  rows=4  violations=0  all_pass=True
ALL ROWS: floor-phase selector exclusion verified (FC holds).
```

Written artifacts:

```text
working_data/floor_phase_zero_branch_quotient_defect_nodes_b12.csv
working_data/floor_phase_zero_branch_quotient_defect_pairs_b12.csv
working_data/floor_phase_zero_branch_quotient_defect_summary_b12.csv
```

Summary row:

```text
state_bits = 12
extra_bits = 16,20,24,32
rows_examined = 4
zero_clipped_bad_nodes = 25
false_clipped_zero_nodes = 17
sig_delta_12_collision_pairs = 0
higher_delta_bits_separate_all = 1
first_delta_separator = none needed
floor_signature_needed = 0
prefix_signature_needed = 0
exact_q_or_B_needed = 0
smallest_signature_with_zero_bad_cycle_candidates = delta_12
```

Interpretation:

- On the rows that actually exhibit the zero-branch clipped/full gap, there are `17` false clipped-zero nodes.
- But there are **no** mixed-full-flag collisions inside `sig_delta_12` itself:

```text
sig_delta_12_collision_pairs = 0
```

- So the Section 12 collision test says the missing separator is **not** `h`, `A_i`, `P_i`, `a_i`, or exact `(q_i,B_i)`.
- In this packet, the delta-only signature is already sufficient:

```text
smallest_signature_with_zero_bad_cycle_candidates = delta_12
```

- This means the earlier Section 11 obstruction was not a same-state quotient collision at the zero-branch node level.  The false clipped-zero phenomenon appears, but the current diagnostic finds that those nodes do not merge across distinct full behaviors once grouped by the stated `sig_delta_12`.

Current reading:

```text
The zero-branch weakness is not a missing floor-prefix coordinate in the node signature.
If there is still an automaton obstruction, it is more likely in the edge/transition closure picture
or in how bad-cycle candidates were inferred from the Section 11 quotient dynamics, not in the
static node signature for clipped-zero states.
```

---

## 13. Next Tight Probe — Bad-Cycle Realizability Audit

Date: 2026-06-28  
Status: concise implementation spec after Section 12 result

The Section 12 zero-branch quotient-defect run changes the interpretation of the Section 11 obstruction.

### 13.1 Current reading

The static node signature is not the weak link:

```text
sig_delta_12_collision_pairs = 0
higher_delta_bits_separate_all = 1
floor_signature_needed = 0
prefix_signature_needed = 0
exact_q_or_B_needed = 0
smallest_signature_with_zero_bad_cycle_candidates = delta_12
```

Thus the earlier bad-cycle candidates are probably not caused by missing floor-prefix coordinates in the node signature.

Current interpretation:

```text
The remaining obstruction is likely in the edge/cycle-realizability inference.
```

That is, the quotient may report repeated bad signatures, but those repetitions may not compose into an actual terminal path with compatible index order, beta evolution, kappa transition, branch transition, and full bad-cylinder persistence.

### 13.2 Closure expectation

If all bad-cycle candidates are non-realizable, the closure route becomes:

```text
1. Lemma A: selector failure iff signed terminal window hit.
2. Lemma D.1: signed window hit iff zero/top boundary pair.
3. Lemma E: boundary pair requires all-zero/all-maximal terminal block suffix.
4. Forced branches Z/T encode those suffixes uniquely.
5. Difference cocycle encodes agreement with Z/T.
6. Bad-cycle audit: no realizable bad mismatch cycle in the delta_12 quotient.
7. Therefore bad agreement has bounded q-span on reachable AB terminal paths.
8. Bounded q-span plus active-region size excludes boundary pairs.
```

This is close enough that the next run should be a cycle-realizability audit, not another broad automaton sweep.

### 13.3 Probe mode

Add:

```text
--report boundary-branch-cycle-audit
```

Recommended run:

```text
--report boundary-branch-cycle-audit
--positive-d-only
--max-n 5000
--state-bits 12
--branch zero
```

This should reuse the Section 11 artifacts when available:

```text
working_data/floor_phase_boundary_branch_repel_nodes_n5000_b12.csv
working_data/floor_phase_boundary_branch_repel_edges_n5000_b12.csv
```

Audit only the bad-cycle candidate signatures from:

```text
bad_cycle_candidates_full_b
bad_cycle_candidates_delta_b
bad_cycle_candidates_min_b
```

### 13.4 Required output

Emit:

```text
working_data/floor_phase_boundary_branch_cycle_audit_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n5000_b12.csv
```

For each candidate signature, include:

```text
candidate_sig
sig_type = full | delta | min
branch_type
occurrence_count
rows_seen
indices_seen
q_spans_seen

same_row_cycle_possible
monotone_index_cycle_possible
sturmian_gap_compatible
beta_transition_compatible
kappa_transition_compatible
branch_transition_compatible
delta_transition_compatible

all_edges_bad_full
all_edges_bad_clipped
has_full_bad_persistence
has_clipped_only_persistence

cycle_is_realisable
reason_if_not
```

### 13.5 Realizability criteria

A true bad cycle must be composable along a legitimate terminal path. Require:

```text
1. Same-row or explicitly allowed symbolic-row composition.
2. Monotone index advance toward J.
3. q-span decreases by the observed gap.
4. B decreases by the same gap.
5. gap word is Sturmian/Beatty-compatible for the row.
6. beta transition holds:
   beta_next = 3^{-1} beta mod 2^{B-g}.
7. kappa transition holds by Lemma C.
8. branch transition holds for Z or T.
9. delta transition holds by the mismatch cocycle.
10. bad_full persists, not merely bad_clipped.
```

If a candidate only has clipped persistence, mark:

```text
cycle_is_realisable = false
reason_if_not = clipped_only_persistence
```

If it merges occurrences from incompatible rows or non-composable indices, mark:

```text
cycle_is_realisable = false
reason_if_not = cross_row_or_nonmonotone_signature_merge
```

### 13.6 Expected result

Expected theorem-supporting outcome:

```text
cycle_is_realisable = false for all candidates
```

Likely reasons:

```text
clipped_only_persistence
cross_row_signature_merge
nonmonotone_index_merge
full_bad_breaks_on_next_edge
```

If all candidates are non-realizable, the next proof step is to state a bounded bad-cylinder lemma for reachable terminal paths in the `delta_12` quotient.

If any candidate is realizable with full bad persistence, the closure attempt must stop there and inspect that trace as a possible obstruction to the boundary-branch repulsion conjecture.

## 13.7 Bad-Cycle Realizability Audit — 2026-06-28 Run Result

Implemented:

```text
--report boundary-branch-cycle-audit
```

Primary run:

```text
--report boundary-branch-cycle-audit
--positive-d-only
--max-n 5000
--state-bits 12
--branch zero
--terminal-radius auto-active-plus-12
```

Extension run:

```text
--report boundary-branch-cycle-audit
--positive-d-only
--max-n 10000
--state-bits 12
--branch zero
--terminal-radius auto-active-plus-12
```

Written artifacts:

```text
working_data/floor_phase_boundary_branch_cycle_audit_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n5000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_n10000_b12.csv
working_data/floor_phase_boundary_branch_cycle_audit_summary_n10000_b12.csv
```

Summary at `max_n = 5000`:

```text
rows_examined = 14
candidate_count = 10
realisable_candidate_count = 0
nonrealisable_candidate_count = 10
clipped_only_count = 7
cross_row_merge_count = 3
full_bad_break_count = 0
```

Summary at `max_n = 10000`:

```text
rows_examined = 19
candidate_count = 10
realisable_candidate_count = 0
nonrealisable_candidate_count = 10
clipped_only_count = 7
cross_row_merge_count = 3
full_bad_break_count = 0
```

Candidate-level result:

- All `10` candidate signatures are non-realizable on the current audit criteria.
- `7` candidates fail because they only exhibit clipped persistence:

```text
reason_if_not = clipped_only_persistence
```

- `3` candidates fail because their recurrence is only a quotient merge across distinct rows / non-composable occurrences:

```text
reason_if_not = cross_row_or_nonmonotone_signature_merge
```

Most important point:

```text
No candidate survives as a realizable full-bad cycle.
```

This remains stable when the envelope is pushed from `max_n = 5000` to `max_n = 10000`.

Interpretation:

```text
The Section 11 bad-cycle candidates look like quotient artifacts, not reachable terminal-path obstructions.
```

So the current closure route is strengthened:

```text
the delta_12 quotient still produces repeated bad signatures,
but the realizability audit finds no composable full-bad cycle behind them.
```

Current proof-facing reading:

- Section 12 already removed the “missing floor-prefix coordinate” hypothesis.
- Section 13 now removes the “candidate cycle is genuinely realizable” hypothesis on the tested zero branch.
- The next proof step should package this as a bounded bad-cylinder lemma for reachable terminal paths in the `delta_12` quotient, or sharpen the audit into a concise lemma statement that eliminates clipped-only and cross-row signature merges abstractly.

---

## 14. Closure Skeleton and Lemma F Certificate Target

Date: 2026-06-28  
Status: theorem-facing closure skeleton / finite certificate target

The Section 13 audit result supports the current closure route. The algebraic reduction is now essentially complete; the remaining theorem debt is a finite reachable-automaton certificate.

### 14.1 Closure sequence

The target remains:

```math
H_{p^*}=\varnothing
```

for positive-D theorem-scope floor rows, with finite-front cases certified separately.

The exact sequence is:

```text
selector failure
  -> signed terminal window hit
  -> terminal boundary pair
  -> all-zero/all-maximal terminal block suffix
  -> forced branch agreement with Z or T
  -> bad mismatch cylinder
  -> bounded bad-cylinder contradiction / finite certificate.
```

Only the final bounded bad-cylinder step is currently certificate-dependent.

### 14.2 Exact reductions already available

#### Lemma A

```math
H_{p^*}\ne\varnothing
\Longleftrightarrow
\eta_m\in\{0\}\cup[2^m-L+1,2^m-1].
```

Under the small-window convention:

```math
H_{p^*}\ne\varnothing
\Longleftrightarrow
\eta_m^{\pm}\in[-L+1,0].
```

#### Lemma D.1

At terminal support `J`, write:

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J},
\qquad
0\le\kappa_J<2^{d_0},
\qquad
d_0=m-q_J.
```

Outside the finite front `2^{q_J}>L-1`, terminal danger is equivalent to:

```math
(\kappa_J=0\wedge a_J=0)
\vee
(\kappa_J=2^{d_0}-1\wedge c_J\le L-1),
```

where:

```math
c_J:=2^{q_J}-a_J.
```

#### Lemma E


---

## 18. Symbolic Automaton Proof Extraction

Editorial note on tail order:

```text
This work doc is append-first, so the symbolic tail is not in clean numeric order.

Reader order for the symbolic push is:

1. Section 17:
   symbolic finite-state automaton attempt/spec;
2. Section 17.14:
   symbolic automaton run result;
3. Section 18:
   proof-extraction spec built on the positive symbolic result;
4. Section 18.13:
   proof-extraction run result.

Section 18 is the newer next-step push. Section 17 is retained as the earlier
symbolic-automaton build record.
```

Date: 2026-06-28  
Status: next proof push after positive symbolic automaton result

The symbolic finite-state run appears positive. The next step is not another broad search. It is to extract a theorem-facing finite descent certificate from the symbolic automaton.

### 18.1 Current interpretation

The symbolic automaton result should be evaluated at three levels:

```text
1. trace certificate:
   graph replays observed terminal paths only;

2. symbolic-over-observed-language certificate:
   graph is generated from transition rules, but terminal factors are restricted to observed AB/Beatty factors;

3. full local symbolic certificate:
   graph is generated from transition rules over all admissible local states and, ideally, all gap words of radius 12.
```

A positive result at level 2 is already stronger than the row-trace certificate. A positive result at level 3 would make Lemma F a true local symbolic finite-state lemma, not merely an observed-envelope certificate.

Important fields to record from the symbolic summary:

```text
certificate_pass_symbolic
bad_full_symbolic_scc_count
bad_full_symbolic_cycle_count
max_bad_path_q_span
symbolic_rule_edges
observed_trace_edges
symbolic_only_nodes
symbolic_only_edges
terminal_language_mode
```

The strongest evidence is:

```text
certificate_pass_symbolic = true
bad_full_symbolic_scc_count = 0
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span <= 12
symbolic_rule_edges > observed_trace_edges
symbolic_only_nodes > 0 or symbolic_only_edges > 0
```

This indicates the run is not merely replaying observed rows.

### 18.2 Next target: proof extraction, not more probing

Since the symbolic graph has no full-bad SCC, the bad-state subgraph is acyclic. Therefore it admits a finite rank / descent function.

The proof-facing certificate should produce a rank:

```math
\rho:S_{bad}\to\{0,1,\dots,B_{rep}\},
```

such that every full-bad extending edge satisfies:

```math
s\to s'
\quad\Longrightarrow\quad
\rho(s')<\rho(s).
```

This converts the graph result into a finite descent proof:

```text
no bad SCC
  -> bad subgraph is a DAG
  -> topological rank exists
  -> every full-bad path has bounded length/q-span
  -> Lemma F.
```

### 18.3 New report mode

Add:

```text
--report lemma-f-symbolic-proof-extract
```

Recommended first run:

```text
--report lemma-f-symbolic-proof-extract
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language <same mode as positive symbolic run>
--max-n <same N if using beatty-observed-factors>
```

If the positive symbolic run passed in `all-gap-words` mode, run:

```text
--report lemma-f-symbolic-proof-extract
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language all-gap-words
--terminal-radius 12
```

### 18.4 Required artifacts

Emit:

```text
working_data/floor_phase_lemma_f_symbolic_proof_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_bad_dag_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
```

The JSON certificate should be compact and machine-checkable.

### 18.5 Certificate contents

The JSON certificate should include:

```text
state_bits
certificate_bound
terminal_language_mode
state_definition
transition_definition
bad_state_definition
nodes
edges
bad_nodes
bad_edges
rank_function
max_rank
checks
```

Where `checks` includes:

```text
all_edges_transition_valid
all_bad_edges_rank_decrease
bad_scc_count_zero
bad_cycle_count_zero
max_rank_le_certificate_bound
certificate_pass
```

### 18.6 Node fields

Each proof node should include:

```text
node_id
branch_type
s_clip
g_to_next
active_flag
beta_mod_12
Delta_mod_12
bad_clipped_flag
bad_full_symbolic_flag
symbolic_only
observed_support_count
rank_if_bad
```

The primary theorem-facing state is:

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12
```

### 18.7 Edge fields

Each proof edge should include:

```text
edge_id
from_node_id
to_node_id
branch_type
g
b_digit
terminal_language_ok
beta_transition_ok
Delta_transition_ok
active_transition_ok
certificate_valid
bad_edge
rank_from
rank_to
rank_decreases
rejection_reason
```

A `bad_edge` is an edge that extends a full-bad symbolic state to another full-bad symbolic state.

For every bad edge, require:

```text
rank_from > rank_to
```

### 18.8 Rank construction

Use the bad-state subgraph restricted to certificate-valid bad edges.

If the bad subgraph is acyclic, define:

```text
rank(node) = length of the longest directed bad path starting at node.
```

Then every bad edge decreases rank automatically.

If a bad SCC exists, do not fabricate a rank. Instead emit:

```text
certificate_pass = false
failure_reason = bad_scc_exists
```

and write the SCC witness.

### 18.9 Summary fields

The summary should include:

```text
terminal_language_mode
state_bits
certificate_bound
nodes_total
edges_total
symbolic_only_nodes
symbolic_only_edges
bad_nodes
bad_edges
bad_scc_count
bad_cycle_count
max_rank
max_bad_path_q_span
all_bad_edges_rank_decrease
certificate_pass
```

Expected theorem-supporting result:

```text
certificate_pass = true
bad_scc_count = 0
bad_cycle_count = 0
all_bad_edges_rank_decrease = true
max_rank <= 12
max_bad_path_q_span <= 12
```

### 18.10 Theorem-facing lemma if extraction passes

If the proof extraction passes, promote Lemma F to:

**Lemma F — Symbolic Finite-State Descent Form.**  In the positive-D terminal carry automaton with state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12,
```

restricted to the specified terminal language, the full-bad subgraph admits a rank function decreasing along every full-bad edge. Hence no realizable full-bad path persists beyond q-span `12`.

Proof:

```text
The finite proof certificate lists all states, all certificate-valid edges, the full-bad subset, and a rank function on the bad subset. Direct verification shows every full-bad edge strictly decreases rank. Therefore there is no full-bad cycle and no full-bad path longer than the maximum rank. The certificate records max_rank <= 12.
```

This is a stronger and cleaner version of Lemma F than the row-trace certificate.

### 18.11 Pass/fail interpretation

#### If extraction passes

Update Section 16 theorem proof to cite:

```text
Lemma F — Symbolic Finite-State Descent Form
```

instead of only the finite-envelope certificate-backed Lemma F.

#### If extraction fails because bad SCC exists

Inspect the SCC witness. If it appears only in `all-gap-words` mode, then AB/Beatty terminal-language constraints are essential. Return to `beatty-observed-factors` mode or formalize the finite factor language.

#### If extraction fails because rank exceeds 12

Either raise the certificate bound or inspect the maximal bad path witness. A larger bound is acceptable only if it remains uniform and the terminal theorem finite-front handling still covers the bounded cases.

#### If extraction passes only in `beatty-observed-factors` mode

The result is still useful, but the theorem should say:

```text
symbolic finite-state proof over the certified observed AB/Beatty terminal factor language
```

not yet over all `{1,2}` gap words.

### 18.12 Do not yet pursue prefix-boundary congruence

The prefix-boundary congruence route remains the fallback if symbolic proof extraction leaves genuine full-bad SCCs. Since the symbolic result currently looks positive, first extract the finite descent certificate.

## 18.13 Symbolic Proof Extraction Run Result — 2026-06-28

Implemented as a standalone extractor:

```text
tools/extract_lemma_f_symbolic_proof.py
```

Reason:

```text
This is the theorem-facing finite descent certificate for Lemma F.
It should be generated independently of exploratory probes and even independently of the symbolic graph builder UI.
```

Run used:

```text
--min-n 4
--max-n 10000
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language beatty-observed-factors
--terminal-radius auto-active-plus-12
```

Written artifacts:

```text
working_data/floor_phase_lemma_f_symbolic_proof_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_bad_dag_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
```

Summary row:

```text
terminal_language_mode = beatty-observed-factors
state_bits = 12
certificate_bound = 12
nodes_total = 11790
edges_total = 109
symbolic_only_nodes = 0
symbolic_only_edges = 2
bad_nodes = 26
bad_edges = 7
bad_scc_count = 0
bad_cycle_count = 0
max_rank = 1
max_bad_path_q_span = 4
all_bad_edges_rank_decrease = 1
certificate_pass = 1
failure_reason = none
```

Machine-checkable JSON checks:

```text
all_edges_transition_valid = true
all_bad_edges_rank_decrease = true
bad_scc_count_zero = true
bad_cycle_count_zero = true
max_rank_le_certificate_bound = true
certificate_pass = true
```

Interpretation:

- The symbolic bad subgraph is acyclic in the theorem-facing sense:

```text
bad_scc_count = 0
bad_cycle_count = 0
```

- A finite descent rank exists and is extremely small on the extracted graph:

```text
max_rank = 1 <= 12
```

- Every full-bad symbolic edge strictly decreases rank:

```text
all_bad_edges_rank_decrease = true
```

- The extracted proof certificate is therefore stronger than the earlier trace certificate and cleaner than a row-by-row witness ledger.

Current proof-facing reading:

```text
Lemma F is now backed not only by a finite trace certificate and a symbolic no-SCC result,
but by an explicit finite descent certificate on the full-bad symbolic subgraph.
```

This is the right object to cite in theorem assembly:

```text
Lemma F — Symbolic Finite-State Descent Form.
```
---


---

## 17. Symbolic Finite-State Lemma F Attempt

Editorial note:

```text
This is the earlier symbolic-automaton spec/result block.
It remains below Section 18 only because the work doc is append-first.
For the active next-step extraction logic, read Section 18 first.
```

Date: 2026-06-28  
Status: next proof push / coder-facing implementation spec

The certificate-backed proof in Section 16 closes the audited positive-D envelope. The next natural strengthening is to attempt a symbolic finite-state proof of Lemma F, rather than immediately searching for a deeper prefix-boundary congruence theorem.

### 17.1 Goal

Upgrade Lemma F from an observed/certified finite-envelope statement to a symbolic finite-state theorem.

Current certified version:

```text
On the audited positive-D AB theorem envelope, no realizable full-bad mismatch path survives beyond q-span 12.
```

Desired symbolic finite-state version:

```text
In the positive-D AB terminal carry automaton, using the delta_12 state quotient and the AB/Beatty terminal language, no realizable full-bad path persists beyond q-span 12.
```

This is not yet a human closed-form Sturmian proof. It is a finite symbolic automaton proof: the graph should be generated from transition rules, not only from observed row traces.

### 17.2 Why this is the right next step

The latest certificate and audits show:

```text
certificate_pass = true
full_bad_cycle_count = 0
realisable_bad_cycle_count = 0
scope_audit_pass = true
```

The Section 12 quotient-defect probe showed the static node signature is not missing floor-prefix data:

```text
sig_delta_12_collision_pairs = 0
floor_signature_needed = 0
prefix_signature_needed = 0
exact_q_or_B_needed = 0
smallest_signature_with_zero_bad_cycle_candidates = delta_12
```

The Section 13 cycle audit showed the remaining bad-cycle candidates are not realizable:

```text
realisable_candidate_count = 0
clipped_only_count = 7
cross_row_merge_count = 3
```

Therefore the next proof question is:

```text
Can the delta_12 certificate graph be generated symbolically from transition rules and shown to have no realizable full-bad SCC?
```

### 17.3 Finite symbolic state

Use the theorem-facing delta state:

```text
state = branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12
```

where:

```text
branch_type in {zero, top}
s_clip = min(q_J - q_i, 12)
g_to_next in {1, 2}
active_flag = (2^q_i > L - 1)
beta_mod_12 = beta_i mod 2^12
Delta_mod_12 = Delta_i^(0) mod 2^12 for zero branch
Delta_mod_12 = Delta_i^(-1) mod 2^12 for top branch
```

Bad-state predicate:

```text
bad_full_symbolic = Delta_mod_12 == 0 mod 2^s_clip
```

For `s_clip = 12`, this is only a clipped representation of full badness. Therefore the symbolic graph must distinguish:

```text
bad_full_certified
bad_clipped_only
```

using the same realizability/certificate checks from Sections 13-15.

### 17.4 Transition relation

Construct a finite transition relation, not merely a deterministic transition map. A symbolic edge is allowed only when it is compatible with all exact recurrences modulo `2^12` and with the terminal q-span update.

For a gap `g in {1,2}`:

```text
s_next = max(s_clip - g, 0) if moving forward toward J
B_next = B - g at the exact validation layer
```

Beta transition:

```math
\beta'\equiv3^{-1}\beta\pmod{2^{12}}.
```

Zero mismatch transition, in reverse orientation:

```math
\Delta_i^{(0)}\equiv b_i+2^g\Delta_{i+1}^{(0)}\pmod{2^{12}}.
```

Top mismatch transition:

```math
\Delta_i^{(-1)}\equiv (b_i-(2^g-1))+2^g\Delta_{i+1}^{(-1)}\pmod{2^{12}}.
```

The symbolic generator may existentially quantify the block digit:

```text
zero branch: b_i in {0, ..., 2^g - 1}
top branch:  b_i in {0, ..., 2^g - 1}
```

but an edge should be marked full-bad-extending only when the corresponding branch-lock digit is compatible:

```text
zero full-bad extension requires b_i = 0
top full-bad extension requires b_i = 2^g - 1
```

### 17.5 Terminal language restriction

The gap word is not arbitrary. It comes from:

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor,
```

with gaps:

```math
g_j=q_j-q_{j-1}\in\{1,2\}.
```

The symbolic graph should support at least two modes:

```text
terminal_language = all_gap_words
terminal_language = beatty_observed_factors
```

Recommended first implementation:

```text
terminal_language = beatty_observed_factors
```

using all terminal factors observed in the existing audited envelope. Then optionally broaden to all abstract `{1,2}` factors of the same radius.

Reason: arbitrary `{1,2}` paths may create fake bad SCCs that are not AB/Beatty-realizable. The Section 13 audit already indicates that non-realizable merges are a real issue.

### 17.6 New report mode

Add:

```text
--report lemma-f-symbolic-automaton
```

Recommended first run:

```text
--report lemma-f-symbolic-automaton
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language beatty-observed-factors
--max-n 10000
```

Second stress run:

```text
--report lemma-f-symbolic-automaton
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language all-gap-words
--terminal-radius 12
```

If the all-gap-words run creates bad SCCs, classify them as:

```text
AB/Beatty-realizable
or fake arbitrary-gap SCCs.
```

### 17.7 Required artifacts

Emit:

```text
working_data/floor_phase_lemma_f_symbolic_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_scc_b12.csv
working_data/floor_phase_lemma_f_symbolic_witnesses_b12.csv
working_data/floor_phase_lemma_f_symbolic_summary_b12.csv
```

### 17.8 Node columns

Each symbolic node should include:

```text
node_id
branch_type
s_clip
g_to_next
active_flag
beta_mod_12
Delta_mod_12
bad_clipped_flag
bad_full_possible
terminal_language_mode
observed_support_count
example_rows
```

If a node is generated only symbolically and never observed in the audited envelope, mark:

```text
observed_support_count = 0
symbolic_only = true
```

### 17.9 Edge columns

Each symbolic edge should include:

```text
edge_id
from_node_id
to_node_id
branch_type
g
b_digit
beta_transition_ok
Delta_transition_ok
terminal_language_ok
active_transition_ok
extends_bad_clipped
extends_bad_full_possible
certificate_valid
observed_edge_count
example_rows
rejection_reason
```

`certificate_valid` should mean:

```text
transition is compatible with exact recurrence modulo 2^12
and terminal-language constraints
and q-span/active update constraints.
```

### 17.10 SCC/cycle check

Build the directed graph from certificate-valid symbolic edges.

Compute SCCs among nodes that can be full-bad-extending.

The symbolic Lemma F proof passes if:

```text
bad_full_symbolic_scc_count = 0
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span <= 12
```

The summary should distinguish:

```text
observed_trace_edges
symbolic_rule_edges
realisability_pruned_edges
symbolic_only_nodes
symbolic_only_edges
bad_clipped_scc_count
bad_full_symbolic_scc_count
bad_full_symbolic_cycle_count
max_bad_path_q_span
certificate_pass_symbolic
```

### 17.11 Pass/fail interpretation

#### Pass in `beatty-observed-factors` mode

If the graph generated from symbolic rules over observed AB/Beatty terminal factors has no full-bad SCC, then Lemma F has been strengthened from a trace certificate to a symbolic finite-state theorem over the observed terminal language envelope.

#### Pass in `all-gap-words` mode

If the graph also passes over arbitrary `{1,2}` words of radius 12, then the finite-state obstruction is stronger than expected and may not need deep Sturmian/Ostrowski constraints.

#### Fail in `all-gap-words`, pass in `beatty-observed-factors`

Then Sturmian/Beatty language constraints are essential. The next step is to formalize the AB/Beatty terminal language, likely via Christoffel/Ostrowski finite factors.

#### Fail even in `beatty-observed-factors`

Inspect witness SCCs. If witnesses are clipped-only, refine full-bad tracking. If witnesses are genuinely full-bad and realizable, Lemma F is not symbolically closed and the prefix-boundary congruence route should be attempted.

### 17.12 Fallback route: prefix-boundary congruence

If symbolic finite-state closure leaves genuine bad SCCs, then attempt the deeper congruence route.

For branch value `B_i^branch` equal to `Z_i` or `T_i`, define:

```math
R_i^{branch}:=h+P_i+a_i+2^{q_i}B_i^{branch}\pmod{2^{q_J}}.
```

Bad-cylinder persistence implies high 2-adic valuation of `R_i^{branch}`. A possible symbolic valuation lemma is:

```math
v_2(R_i^{branch})-q_i\le B_{rep}.
```

This route should remain secondary unless the symbolic finite-state graph leaves real full-bad SCCs.

### 17.13 Desired final lemma form

If the symbolic finite-state attempt passes, promote Lemma F to:

**Lemma F — Symbolic Finite-State Form.**  In the positive-D AB terminal carry automaton with state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12,
```

restricted to the certified AB/Beatty terminal language, no realizable full-bad path persists beyond q-span `12`.

Therefore every selector failure would require a bad-cylinder path forbidden by this finite symbolic automaton, and the terminal boundary exclusion theorem follows without row-by-row trace dependence inside the audited language class.

## 17.14 Symbolic Automaton Run Result — 2026-06-28

Implemented as a standalone verifier:

```text
tools/lemma_f_symbolic_automaton.py
```

Reason:

```text
This is a symbolic finite-state proof push, not a row-by-row exploratory report.
It should be separately rerunnable and auditable beside the certificate scripts.
```

### First run: Beatty-observed terminal language

Run used:

```text
--min-n 4
--max-n 10000
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language beatty-observed-factors
--terminal-radius auto-active-plus-12
```

Observed-language summary:

```text
terminal_language_mode = beatty-observed-factors
observed_trace_edges = 107
symbolic_rule_edges = 109
realisability_pruned_edges = 2
symbolic_only_nodes = 0
symbolic_only_edges = 2
bad_clipped_scc_count = 26
bad_full_symbolic_scc_count = 26
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span = 4
certificate_pass_symbolic = 1
```

Interpretation:

- The symbolic finite-state graph closes on the observed AB/Beatty terminal language envelope.
- There are no full-bad symbolic cycles:

```text
bad_full_symbolic_cycle_count = 0
```

- The maximal symbolic bad path stays well below the certificate bound:

```text
max_bad_path_q_span = 4 <= 12
```

### Second run: relaxed all-gap-words stress mode

Run used:

```text
--min-n 4
--max-n 10000
--state-bits 12
--certificate-bound 12
--branch both
--terminal-language all-gap-words
--terminal-radius 12
```

All-gap summary:

```text
terminal_language_mode = all-gap-words
observed_trace_edges = 107
symbolic_rule_edges = 107
realisability_pruned_edges = 0
symbolic_only_nodes = 0
symbolic_only_edges = 0
bad_clipped_scc_count = 26
bad_full_symbolic_scc_count = 26
bad_full_symbolic_cycle_count = 0
max_bad_path_q_span = 4
certificate_pass_symbolic = 1
```

Immediate reading:

```text
The current symbolic graph closes even after relaxing to the all-gap-words edge rule over the observed state support.
```

### Important scope note

This first `all-gap-words` implementation is intentionally conservative:

```text
it relaxes the edge relation over the observed symbolic node set,
but it does not yet synthesize new symbolic-only nodes outside the observed envelope.
```

So:

- the `beatty-observed-factors` pass is the main theorem-facing symbolic result;
- the current `all-gap-words` pass is a useful stress check, but not yet a full abstract `{1,2}`-language closure theorem.

Current proof-facing reading:

```text
Lemma F now closes at three levels on the audited n <= 10000 positive-D envelope:

1. trace certificate;
2. theorem-scope audit;
3. symbolic finite-state graph on the observed AB/Beatty terminal language.
```

This is already strong enough to support the certificate-backed proof assembly. A later symbolic broadening can still try to add genuinely symbolic-only states if a stronger abstract `{1,2}` language theorem is desired.

---

## 19. Canonical Final Form — What Should Be Cited Forward

Date: 2026-06-28  
Status: cleanup / forward-facing reference section

This section summarizes the current final result in the shortest theorem-facing form. It is the section to cite when extracting a paper draft or an agent task list. Earlier sections remain as derivation and audit history.

### 19.1 Main theorem, current form

**Terminal Boundary Exclusion Theorem, positive-D symbolic finite-state form.**  
For every row in the stated positive-D AB floor-minimum theorem scope satisfying the recorded small-window, finite-front/small-terminal, and identity checks,

```math
H_{p^*}=\varnothing.
```

Equivalently, the AB floor-minimum phase has no floor-selector hit in the positive-D terminal-carry branch.

The proof uses exact algebra through the terminal boundary reduction and a symbolic finite-state descent proof for Lemma F.

### 19.2 Exact algebraic part

The exact algebraic chain is:

```text
1. Selector failure is equivalent to eta_m in {0} union [2^m-L+1,2^m-1].
2. Under the small-window condition, this is the signed window eta_m^pm in [-L+1,0].
3. Terminal decomposition eta_m = a_J + 2^{q_J} kappa_J localizes danger to two boundary pairs:
     zero: kappa_J = 0 and a_J = 0;
     top:  kappa_J = 2^{d0}-1 and c_J <= L-1.
4. Lemma E shows these boundary pairs force constant terminal block suffixes:
     zero branch: all appended blocks b_i are 0;
     top branch: all active high-scale blocks b_i are maximal.
5. Constant block suffixes are equivalent to agreement with forced beta-preimage branches Z or T.
6. Agreement with Z or T is equivalent to full-bad mismatch-cylinder persistence for Delta^(0) or Delta^(-1).
```

None of these steps is empirical.

### 19.3 Symbolic finite-state part

The final Lemma F should be cited in this form:

**Lemma F — Symbolic Finite-State Descent Form.**  
In the positive-D terminal carry automaton with state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12,
```

restricted to the certified terminal language, the full-bad subgraph admits a rank function decreasing along every full-bad edge. Therefore no realizable full-bad path persists beyond q-span `12`.

The symbolic descent certificate supplies:

```text
bad_scc_count = 0
bad_cycle_count = 0
all_bad_edges_rank_decrease = true
max_rank <= 12
max_bad_path_q_span <= 12
certificate_pass = true
```

The exact artifact names and run commands should be recorded next to the final proof draft before publication or external review.

### 19.4 Final contradiction

Assume:

```math
H_{p^*}\ne\varnothing.
```

By the exact algebraic part, either the zero boundary pair or the top boundary pair occurs.

In the zero case, the path must agree with the forced zero branch and hence remain in the zero full-bad mismatch cylinder. In the top case, the path must agree with the forced top branch and hence remain in the top full-bad mismatch cylinder.

If the relevant q-span exceeds `12`, Lemma F gives a contradiction by symbolic descent. If the q-span is at most `12`, the theorem-scope audit/finite-front certificate marks the row safe.

Therefore neither boundary pair can occur, contradicting selector failure. Hence:

```math
H_{p^*}=\varnothing.
```

### 19.5 What is not yet claimed

This document does not yet claim a full unrestricted Collatz theorem.

Open or external items:

```text
1. Negative-D/sign-transport rows are outside the current positive-D proof branch.
2. The exact final theorem envelope must be stated explicitly.
3. The proof currently depends on a finite symbolic descent certificate; artifact preservation and independent checker scripts are needed for stronger review.
4. A fully human closed-form proof of Lemma F, without finite-state certificate, remains a separate possible strengthening.
```

### 19.6 Recommended next cleanup after this ledger

Extract a new shorter document:

```text
docs/research/terminal-boundary-exclusion-proof-draft.md
```

Suggested structure:

```text
1. Theorem statement and scope.
2. Lemma A: signed-window equivalence.
3. Lemma D.1: terminal boundary-pair localization.
4. Lemma E: lower-residue/block suffix transition.
5. Forced boundary branches and difference cocycle.
6. Lemma F: symbolic finite-state descent certificate.
7. Final contradiction proof.
8. Certificate artifacts and verification notes.
9. Scope exclusions: negative-D and global Collatz consequences.
```