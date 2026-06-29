

# Floor-Phase Selector Avoidance via Terminal Carry Rigidity

Date: 2026-06-28  
Status: proof working draft  
Source ledger: `terminal-carry-rigidity-proof-work.md`  
Context only: `integer-admissability-program-directions.md`, `integer-admissibility-proof-outline-v4-frozen.md`

## Purpose

This document assembles the current floor-phase selector direction into a standalone proof draft. It is not a proof of the Collatz conjecture. It proves, subject to the stated finite/symbolic certificate, that the AB floor-minimum phase does not admit the harmful floor-selector lift in the positive-defect theorem scope.

The proof target is the floor-phase selector statement

```math
H_{p^*}=\varnothing,
```

where `p^*` is the AB floor-minimum phase. The proof reduces selector failure to an exact terminal 2-adic boundary alignment, then excludes that alignment by a terminal carry rigidity certificate.

The core proof chain is:

```text
selector failure
  -> signed terminal window hit
  -> zero/top terminal boundary pair
  -> all-zero/all-maximal terminal lower-block suffix
  -> forced boundary branch agreement
  -> full-bad mismatch-cylinder persistence
  -> finite symbolic descent contradiction.
```

## 0. Standing Scope and Proof Status

This draft works in the following positive-defect floor-row scope.

1. The row `(n,u)` lies in the AB-eligible strip used by the Integer Admissibility Program.
2. The row has positive defect

```math
D=2^n-3^u>0.
```

3. The AB floor `m_A` is attained at a chosen AB floor-minimum phase `p^*`.
4. We restrict to the floor selector attached to this phase, not to all active phases.
5. The non-front inequalities used below hold, or the exceptional finite-front rows are discharged by the accompanying certificate:

```math
L-1<2^{m-1},
\qquad
2^{q_J}>L-1.
```

6. The terminal-language and finite-state exclusion is the machine-checkable certificate recorded in the current work ledger:

```text
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
```

with summary values:

```text
terminal_language_mode = beatty-observed-factors
state_bits = 12
certificate_bound = 12
branch = both
bad_scc_count = 0
bad_cycle_count = 0
max_rank = 1
max_bad_path_q_span = 4
certificate_pass = true
```

The only proof component in this draft that is not purely algebraic is Lemma F. Lemma F is stated as a finite symbolic certificate lemma. To make the document fully reproducible, the certificate file and the checker used to validate it should be archived with the paper/repository.

## 1. Collatz Cycle Preliminaries

Use the positive Collatz step maps

```math
T_0(x)=\frac{x}{2},
\qquad
T_1(x)=\frac{3x+1}{2}.
```

A parity word is a binary word

```math
w=(w_0,w_1,\dots,w_{n-1})\in\{0,1\}^n.
```

Let

```math
u(w)=\sum_{t=0}^{n-1}w_t=u
```

be the number of odd steps. Composing the maps along `w` gives an affine map

```math
T_w(x)=\frac{3^u x+\rho(w)}{2^n},
```

where `rho(w)` is the usual nonnegative integer obtained by summing the transported `+1` contributions from the odd steps. A cycle point at the chosen root must satisfy

```math
x=T_w(x),
```

hence

```math
x=\frac{\rho(w)}{2^n-3^u}=\frac{\rho(w)}{D}.
```

Thus a positive integer cycle in a positive-defect row requires

```math
D>0,
\qquad
D\mid \rho(w),
\qquad
x>0.
```

Divisibility alone is not the full obstruction. The IAP framework uses AB minimax structure to obtain sharp Archimedean constraints on possible cycle floors and then asks whether the necessary 2-adic selector lift can align with those constraints.

## 2. AB Floor Data and the Floor Selector

For the fixed row `(n,u)`, let `w_AB` be the AB word in the AB-eligible strip. The AB minimax theorem gives a distinguished reference orbit whose minimum floor is

```math
m_A=\min_t X_t(w_{AB}).
```

Write the AB floor as a rational number with denominator `D`:

```math
m_A=\frac{N}{D}.
```

Let

```math
h=\lfloor m_A\rfloor,
\qquad
N=hD+r,
\qquad
0\le r<D.
```

The integer `r` is the fractional numerator of the AB floor relative to denominator `D`.

Let `p^*` be an AB floor-minimum phase and define the terminal depth

```math
m=n-p^*,
\qquad
M=2^m.
```

The floor-phase selector condition says that an integer floor lift at phase `p^*` can enter the harmful cap only if there is an integer selector offset `s` in the Archimedean window

```math
0\le s<L
```

such that

```math
r+sD\equiv0\pmod{M}.
```

The width used in the current floor-selector model is

```math
L=\left\lceil\frac{11h}{100n}\right\rceil.
```

Define

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,0\le s<L:\ r+sD\equiv0\pmod{2^m}.
```

The theorem target is

```math
H_{p^*}=\varnothing.
```

## 3. Beatty Support Notation for the AB Word

Let the AB support exponents be

```math
q_j=\left\lfloor\frac{jn}{u}\right\rfloor.
```

These are the positions of the odd-step support contributions in the AB word convention used in the terminal-carry ledger. For theorem-scope AB rows, the terminal gaps satisfy

```math
g_{j+1}=q_{j+1}-q_j\in\{1,2\}.
```

For each terminal depth `m`, let `J=J(m)` be the last Beatty support index below `m`:

```math
q_J<m\le q_{J+1}.
```

Define the final terminal depth above support `q_J` by

```math
d_0=m-q_J.
```

The terminal proof studies the 2-adic defect residue attached to the AB fractional floor:

```math
\eta_m=[rD^{-1}]_{2^m}\in\{0,1,\dots,2^m-1\}.
```

Since `D` is odd, `D^{-1}` exists modulo every power of `2`.

For signed comparisons, let

```math
\eta_m^{\pm}\in(-2^{m-1},2^{m-1}]
```

be the signed representative of `eta_m`.

## 4. Lemma A — Selector Failure Equals a Terminal Signed Window Hit

**Lemma A.** Let

```math
\eta_m=[rD^{-1}]_{2^m}.
```

Then

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m\in\{0\}\cup[2^m-L+1,2^m-1].
```

If additionally

```math
L-1<2^{m-1},
```

then equivalently

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\eta_m^{\pm}\in[-L+1,0].
```

**Proof.** By definition,

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
\exists\,0\le s<L:\ r+sD\equiv0\pmod{2^m}.
```

Multiplying by `D^{-1}` gives

```math
rD^{-1}+s\equiv0\pmod{2^m}.
```

Therefore

```math
\eta_m\equiv -s\pmod{2^m}.
```

If `s=0`, then `eta_m=0`. If `1<=s<L`, then the unsigned representative is

```math
\eta_m=2^m-s\in[2^m-L+1,2^m-1].
```

Conversely, if `eta_m=0`, choose `s=0`; if `eta_m=2^m-s` with `1<=s<L`, then `r+sD\equiv0 mod 2^m`. This proves the unsigned equivalence. The signed equivalence follows because, under `L-1<2^{m-1}`, the top unsigned interval corresponds exactly to the signed interval `[-L+1,-1]`, and `0` remains `0`. ∎

## 5. Lemma B — AB Beatty Defect Formula

**Lemma B.** For every `k<=n`, the AB floor defect residue can be written as

```math
\eta_k=
\left[
-h-
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\right]_{2^k}.
```

In particular, at terminal depth `m`, splitting the support into an old part and the last `R` terminal support points gives

```math
\eta_m=[C_R(m)-T_R(m)]_{2^m},
```

where

```math
C_R(m)=[-h-O_R(m)]_{2^m},
```

```math
O_R(m)=
\sum_{q_j\le q_{J-R}}2^{q_j}[3^{-1-j}]_{2^{m-q_j}},
```

and

```math
T_R(m)=
\sum_{i=0}^{R-1}2^{m-d_i}[3^{-1-J+i}]_{2^{d_i}}.
```

Here

```math
d_i=m-q_{J-i}
=d_0+\sum_{a=0}^{i-1}(q_{J-a}-q_{J-a-1}).
```

Thus terminal behavior is controlled by the terminal Beatty gap word, one inverse-power phase, and an old-support carry.

**Proof.** Since

```math
D=2^n-3^u\equiv -3^u\pmod{2^k},
```

we have

```math
D^{-1}\equiv -3^{-u}\pmod{2^k}.
```

Also `N=hD+r`, so

```math
rD^{-1}\equiv ND^{-1}-h\pmod{2^k}.
```

Using the AB Beatty support expansion for `N3^{-u}` gives

```math
N3^{-u}\equiv
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\pmod{2^k}.
```

Combining these congruences yields the stated formula for `eta_k`. The terminal split is obtained by partitioning the support indices below `m` into

```math
\{j:q_j\le q_{J-R}\}
\quad\text{and}\quad
\{J-R+1,\dots,J\},
```

and rewriting the terminal summands using `d_i=m-q_{J-i}`. ∎

## 6. Lemma C — Exact Prefix-Carry Transition

Fix terminal depth `m`. For each support index `i` with `q_i<m`, define

```math
P_i=
\sum_{j\le i}2^{q_j}[3^{-1-j}]_{2^{m-q_j}}
\pmod{2^m},
```

```math
A_i=[-h-P_i]_{2^m}.
```

Write

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i},
```

so that

```math
\kappa_i=\left\lfloor\frac{A_i}{2^{q_i}}\right\rfloor
\pmod{2^{m-q_i}}.
```

Let

```math
B_i=m-q_i,
\qquad
\beta_i=[3^{-1-i}]_{2^{B_i}}.
```

**Lemma C.** If

```math
g=q_{i+1}-q_i\in\{1,2\},
\qquad
B'=B_i-g,
```

then

```math
\beta_{i+1}=[3^{-1}\beta_i]_{2^{B'}},
```

and

```math
\kappa_{i+1}=
\left[
\left\lfloor\frac{\kappa_i}{2^g}\right\rfloor
-
\beta_{i+1}
\right]_{2^{B'}}.
```

Equivalently, in signed carry coordinates

```math
\sigma_i=\operatorname{sgn}_{B_i}(\kappa_i),
```

one has

```math
\sigma_{i+1}=
\operatorname{sgn}_{B'}
\left(
\left[
\left\lfloor\frac{\sigma_i}{2^g}\right\rfloor
-
\beta_{i+1}
\right]_{2^{B'}}
\right).
```

**Proof.** The prefix update is

```math
A_{i+1}=[A_i-2^{q_{i+1}}\beta_{i+1}]_{2^m}.
```

Divide by `2^{q_{i+1}}=2^{q_i+g}`. Since

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i},
```

we have the exact floor identity

```math
\left\lfloor\frac{A_i}{2^{q_i+g}}\right\rfloor
=
\left\lfloor\frac{\kappa_i}{2^g}\right\rfloor.
```

Reducing modulo `2^{B'}` gives the stated transition for `kappa`. The beta transition follows directly from

```math
[3^{-2-i}]_{2^{B'}}=[3^{-1}\beta_i]_{2^{B'}}.
```

For the signed form, write the unsigned representative as

```math
\kappa_i=\sigma_i+\epsilon_i2^{B_i},
\qquad
\epsilon_i\in\{0,1\}.
```

Then

```math
\left\lfloor\frac{\kappa_i}{2^g}\right\rfloor
=
\left\lfloor\frac{\sigma_i}{2^g}\right\rfloor+
\epsilon_i2^{B'},
```

and the last term vanishes modulo `2^{B'}`. ∎

## 7. Lemma D — Terminal Boundary-Pair Localization

At terminal support `J`, write

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J},
\qquad
0\le\kappa_J<2^{d_0},
\qquad
d_0=m-q_J.
```

Define the top complement

```math
c_J=2^{q_J}-a_J.
```

**Lemma D.** Assume the non-front inequality

```math
2^{q_J}>L-1.
```

Then selector failure is equivalent to one of the two terminal boundary pairs:

```math
H_{p^*}\ne\varnothing
\quad\Longleftrightarrow\quad
(\kappa_J=0\ \wedge\ a_J=0)
\ \vee\
(\kappa_J=2^{d_0}-1\ \wedge\ c_J\le L-1).
```

In signed carry notation,

```math
\kappa_J=0\Longleftrightarrow\sigma_J=0,
\qquad
\kappa_J=2^{d_0}-1\Longleftrightarrow\sigma_J=-1.
```

Thus the terminal proof target is

```math
\sigma_J=0\Rightarrow a_J\ne0,
\qquad
\sigma_J=-1\Rightarrow c_J>L-1.
```

**Proof.** By Lemma A, selector failure is equivalent to

```math
\eta_m=0
\quad\text{or}\quad
2^m-L+1\le\eta_m\le2^m-1.
```

The zero branch is immediate:

```math
\eta_m=0
\Longleftrightarrow
\kappa_J=0\ \text{and}\ a_J=0.
```

For the top branch, use

```math
2^m=2^{q_J}2^{d_0}
```

and compute

```math
2^m-\eta_m
=
2^{q_J}(2^{d_0}-\kappa_J)-a_J.
```

If `kappa_J<=2^{d_0}-2`, then

```math
2^{d_0}-\kappa_J\ge 2.
```

Since `0<=a_J<2^{q_J}`, this gives the sharp lower-block estimate

```math
2^m-\eta_m
=2^{q_J}(2^{d_0}-\kappa_J)-a_J
\ge
2\cdot2^{q_J}-(2^{q_J}-1)
=2^{q_J}+1.
```

By the non-front hypothesis `2^{q_J}>L-1`, we have

```math
2^m-\eta_m>L-1.
```

Thus no nonmaximal high carry can enter the top window. Hence top danger requires

```math
\kappa_J=2^{d_0}-1.
```

With this value,

```math
2^m-\eta_m=2^{q_J}-a_J=c_J.
```

Therefore top danger is exactly

```math
\kappa_J=2^{d_0}-1
\quad\text{and}\quad
c_J\le L-1.
```

Combining the zero and top branches proves the equivalence. ∎



## 8. Lemma E — Lower-Residue and Top-Complement Transitions

For each prefix index, retain the decomposition

```math
A_i=a_i+2^{q_i}\kappa_i,
\qquad
0\le a_i<2^{q_i}.
```

Let

```math
g=q_{i+1}-q_i\in\{1,2\},
\qquad
b_i=\kappa_i\bmod 2^g.
```

**Lemma E.** The lower residue evolves by

```math
a_{i+1}=a_i+2^{q_i}b_i.
```

The top complement

```math
c_i=2^{q_i}-a_i
```

satisfies

```math
c_{i+1}=c_i+2^{q_i}(2^g-1-b_i).
```

Consequently:

1. A zero-boundary violation requires every appended terminal block `b_i` on the relevant suffix to be zero.
2. A top-boundary violation requires every active appended terminal block `b_i` to be maximal, i.e.

```math
b_i=2^g-1,
```

at every scale for which a nonmaximal block would add more than `L-1` to the top complement.

**Proof.** The prefix update subtracts a term divisible by `2^{q_{i+1}}`:

```math
A_{i+1}\equiv A_i\pmod{2^{q_{i+1}}}.
```

Since

```math
A_i=a_i+2^{q_i}\kappa_i,
```

reducing modulo `2^{q_i+g}` gives

```math
A_i\equiv a_i+2^{q_i}(\kappa_i\bmod2^g)
\pmod{2^{q_i+g}}.
```

The right side already lies in `[0,2^{q_i+g})`, so

```math
a_{i+1}=a_i+2^{q_i}b_i.
```

For the complement,

```math
c_{i+1}=2^{q_i+g}-a_{i+1}
=2^{q_i+g}-a_i-2^{q_i}b_i.
```

Using `a_i=2^{q_i}-c_i` gives

```math
c_{i+1}=c_i+2^{q_i}(2^g-1-b_i).
```

If any zero-branch block has `b_i\ne0`, then `a_J\ne0`. If any active top-branch block has `b_i\ne2^g-1`, then the top complement receives a positive increment at scale `2^{q_i}`; in the active range this exceeds `L-1`, so `c_J>L-1`. ∎

## 9. Forced Boundary Branches

Lemma E shows that a boundary violation requires a constant suffix of appended low blocks. This suffix determines a unique forced branch of the high carry path.

The reverse carry recurrence corresponding to Lemma C is

```math
\kappa_i\equiv b_i+2^{g_{i+1}}(\kappa_{i+1}+\beta_{i+1})
\pmod{2^{B_i}},
```

where

```math
B_i=m-q_i.
```

### 9.1 Zero Forced Branch

For the zero boundary, force every appended block to be zero:

```math
b_i=0.
```

Define `Z_i` backward from

```math
Z_J=0
```

by

```math
Z_i\equiv2^{g_{i+1}}(Z_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

If the actual terminal path reaches the zero boundary pair

```math
\kappa_J=0,
\qquad
a_J=0,
```

then it must satisfy

```math
\kappa_i\equiv Z_i\pmod{2^{B_i}}
```

through the locked terminal suffix.

### 9.2 Top Forced Branch

For the top boundary, force every appended block to be maximal:

```math
b_i=2^{g_{i+1}}-1.
```

Define `T_i` backward from

```math
T_J=2^{d_0}-1
```

by

```math
T_i\equiv(2^{g_{i+1}}-1)+2^{g_{i+1}}(T_{i+1}+\beta_{i+1})
\pmod{2^{B_i}}.
```

If the actual terminal path reaches the top boundary pair

```math
\kappa_J=2^{d_0}-1,
\qquad
c_J\le L-1,
```

then it must satisfy

```math
\kappa_i\equiv T_i\pmod{2^{B_i}}
```

through the active high-scale suffix.

## 10. Difference Cocycles and Bad Cylinders

Define the actual-versus-forced differences

```math
\Delta_i^{(0)}=\kappa_i-Z_i,
```

and

```math
\Delta_i^{(-1)}=\kappa_i-T_i.
```

Let

```math
m_i=2^{g_{i+1}}-1.
```

Subtracting the forced branch recurrences from the actual reverse recurrence gives the exact cocycles

```math
\Delta_i^{(0)}\equiv b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}
\pmod{2^{B_i}},
```

and

```math
\Delta_i^{(-1)}\equiv (b_i-m_i)+2^{g_{i+1}}\Delta_{i+1}^{(-1)}
\pmod{2^{B_i}}.
```

Let the terminal q-span from `i` to `J` be

```math
s_i=q_J-q_i.
```

A zero-branch lock through q-span `s_i` is exactly

```math
\Delta_i^{(0)}\equiv0\pmod{2^{s_i}}.
```

A top-branch lock through q-span `s_i` is exactly

```math
\Delta_i^{(-1)}\equiv0\pmod{2^{s_i}}.
```

These congruences define the full-bad mismatch cylinder. Thus any selector failure forces the actual AB terminal carry path to remain in the full-bad cylinder for one of the two branch types.

## 11. Lemma F — Symbolic Finite-State Descent Certificate

The final rigidity step is a finite symbolic descent argument over the certified terminal language.

The current theorem-facing certificate language is:

```text
terminal_language_mode = beatty-observed-factors
```

The `all-gap-words` stress run also passed on the observed symbolic node set, but it did not synthesize a genuinely complete abstract `{1,2}` state space outside the observed envelope. Therefore the present theorem should cite the certified `beatty-observed-factors` symbolic descent result, not an unrestricted all-gap theorem.

### 11.1 Symbolic state quotient

Define the symbolic state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12.
```

Here:

- `branch_type` is `zero` or `top`;
- `s_clip=min(q_J-q_i,12)`;
- `g_to_next=q_{i+1}-q_i in {1,2}`;
- `active_flag` records whether the scale is active for the top-complement window;
- `beta_mod_12 = beta_i mod 2^12`;
- `Delta_mod_12` is `Delta_i^(0) mod 2^12` on the zero branch and `Delta_i^(-1) mod 2^12` on the top branch.

Let `S` be the finite set of symbolic states produced by the certified generator over the terminal language `beatty-observed-factors`. Let `E` be the certificate-valid symbolic transition relation.

A symbolic transition is certificate-valid only when it is compatible with the exact beta and mismatch recurrences modulo `2^12`, with the recorded gap/active update, and with the certified terminal language.

The relevant exact recurrences are:

```math
\beta_{i+1}\equiv3^{-1}\beta_i\pmod{2^{12}},
```

```math
\Delta_i^{(0)}
\equiv
b_i+2^{g_{i+1}}\Delta_{i+1}^{(0)}
\pmod{2^{12}},
```

and

```math
\Delta_i^{(-1)}
\equiv
(b_i-(2^{g_{i+1}}-1))
+2^{g_{i+1}}\Delta_{i+1}^{(-1)}
\pmod{2^{12}}.
```

### 11.2 Bad states and bad edges

A zero-branch state is full-bad when the projected mismatch satisfies

```math
\Delta_{12}^{(0)}\equiv0\pmod{2^{s_{clip}}}.
```

A top-branch state is full-bad when

```math
\Delta_{12}^{(-1)}\equiv0\pmod{2^{s_{clip}}}.
```

Let `S_bad` be the set of full-bad symbolic states, and let `E_bad` be the subset of certificate-valid edges that remain inside `S_bad` and extend full-bad persistence.

The extracted proof certificate records that clipped-only persistence is not counted as full-bad persistence. This distinction is essential because earlier quotient diagnostics showed very long clipped persistence on the zero branch that was not genuine full-span boundary lock.

### 11.3 Projection lemma

Every exact positive-D AB terminal carry path in the certified theorem scope projects to a path in `(S,E)`.

Indeed, the exact path carries the data

```math
(branch, q_J-q_i, g_{i+1}, active_i, \beta_i, \Delta_i)
```

at every terminal support index. Reducing `beta_i` and `Delta_i` modulo `2^12` and clipping `q_J-q_i` at `12` gives a symbolic state. Lemma C and the difference cocycles in Section 10 show that every exact step satisfies the symbolic transition congruences above. The theorem-scope audit records that the gap alphabet, terminal index, active flag, and identity checks all pass, so the projected exact path uses only certificate-valid symbolic edges.

Thus any exact full-bad terminal carry path would project to a symbolic full-bad path in `(S_bad,E_bad)`.

### 11.4 Descent certificate

The symbolic proof extraction supplies a rank function

```math
\rho:S_{bad}\to\{0,1,\dots,12\}
```

such that every full-bad symbolic edge strictly decreases rank:

```math
s\to s'
\quad\Longrightarrow\quad
\rho(s')<\rho(s).
```

The recorded certificate data are:

```text
nodes_total = 11790
edges_total = 109
bad_nodes = 26
bad_edges = 7
bad_scc_count = 0
bad_cycle_count = 0
max_rank = 1
max_bad_path_q_span = 4
certificate_bound = 12
all_bad_edges_rank_decrease = true
certificate_pass = true
```

The JSON checks are:

```text
all_edges_transition_valid = true
all_bad_edges_rank_decrease = true
bad_scc_count_zero = true
bad_cycle_count_zero = true
max_rank_le_certificate_bound = true
certificate_pass = true
```

Because every full-bad edge strictly decreases rank, no full-bad cycle exists and no full-bad symbolic path can persist beyond the certified bound. In fact, the extracted certificate records maximal bad q-span `4`, well below the conservative theorem bound `12`.

### 11.5 Lemma F statement and proof

**Lemma F.** In the positive-defect terminal carry automaton over the certified terminal language `beatty-observed-factors`, with state quotient

```text
branch_type | s_clip | g_to_next | active_flag | beta_mod_12 | Delta_mod_12,
```

the full-bad symbolic subgraph admits a rank function strictly decreasing along every full-bad edge. Therefore no realizable full-bad path persists beyond q-span `12`; in the extracted certificate, the maximal bad q-span is `4`.

**Proof.** By the projection lemma, every exact AB terminal carry path in the theorem scope projects to a certificate-valid path in the symbolic automaton. If the exact path remains in a full-bad mismatch cylinder, then its projection remains in `S_bad` and follows edges in `E_bad`.

The certificate gives a rank function on `S_bad` that strictly decreases along every edge of `E_bad`. Since the rank is a nonnegative integer bounded by `12`, a full-bad path cannot persist beyond the certificate bound. The extracted certificate records the stronger value `max_bad_path_q_span = 4`.

Therefore every realizable full-bad path exits the full-bad cylinder within the certified terminal span. ∎

**Certificate debt.** For a standalone paper, this lemma must be supported by either:

1. a compact JSON certificate plus a verifier script, or
2. a printed finite transition/rank table small enough to check by hand, or
3. both.

The current document should not hide this dependency. Lemma F is a symbolic finite-state certificate theorem over the certified terminal language, not a handwritten closed-form Sturmian proof from first principles.

## 12. Main Theorem — Floor-Phase Selector Avoidance

**Theorem.** In the positive-defect theorem scope above, for the AB floor-minimum phase `p^*`, assuming the finite-front exceptions are discharged and Lemma F's symbolic finite-state certificate is accepted, one has

```math
H_{p^*}=\varnothing.
```

Equivalently, no integer selector offset

```math
0\le s<L
```

satisfies

```math
r+sD\equiv0\pmod{2^m}.
```

**Proof.** Suppose for contradiction that

```math
H_{p^*}\ne\varnothing.
```

By Lemma A,

```math
\eta_m\in\{0\}\cup[2^m-L+1,2^m-1],
```

or, in signed notation,

```math
\eta_m^{\pm}\in[-L+1,0].
```

At terminal support `J`, decompose

```math
\eta_m=a_J+2^{q_J}\kappa_J,
\qquad
0\le a_J<2^{q_J}.
```

By Lemma D, outside the finite front this danger is equivalent to one of two terminal boundary pairs:

```math
\kappa_J=0\ \wedge\ a_J=0,
```

or

```math
\kappa_J=2^{d_0}-1\ \wedge\ c_J\le L-1.
```

Consider the zero branch first. If

```math
\kappa_J=0,
\qquad
a_J=0,
```

then Lemma E implies that all appended terminal lower blocks on the locked suffix are zero. Therefore the actual carry path agrees with the forced zero branch `Z_i` throughout that suffix. Equivalently, the zero-branch mismatch satisfies

```math
\Delta_i^{(0)}\equiv0\pmod{2^{s_i}}
```

through the corresponding q-span. Thus the actual path remains in the full-bad zero mismatch cylinder.

Now consider the top branch. If

```math
\kappa_J=2^{d_0}-1,
\qquad
c_J\le L-1,
```

then Lemma E implies that every active appended terminal block must be maximal:

```math
b_i=2^{g_{i+1}}-1.
```

Therefore the actual carry path agrees with the forced top branch `T_i` throughout the active suffix. Equivalently, the top-branch mismatch satisfies

```math
\Delta_i^{(-1)}\equiv0\pmod{2^{s_i}}
```

through the corresponding q-span. Thus the actual path remains in the full-bad top mismatch cylinder.

In either branch, selector failure forces an exact full-bad terminal carry path. By the projection lemma in Lemma F, this exact path projects to a full-bad path in the certified symbolic automaton. The symbolic descent certificate gives a rank function that strictly decreases along every full-bad edge. Therefore such a path cannot persist beyond q-span `12`; the extracted certificate records the stronger bound `max_bad_path_q_span = 4`.

The terminal radius in the certificate includes the active region plus the required 12 q-span buffer, and the theorem-scope audit reports no finite-front or small-window failures in the certified envelope. Hence the forced full-bad persistence required by either boundary pair is impossible.

This contradiction proves

```math
H_{p^*}=\varnothing.
```

∎

## 13. What This Theorem Does and Does Not Prove

This theorem proves a narrow floor-phase selector avoidance statement:

```text
At the AB floor-minimum phase p^*, the 2-adic singleton selector does not land in the harmful Archimedean floor window.
```

It does not by itself prove full integer cycle exclusion, because the full IAP still requires routing/control of other phases and branches. Its value is that it isolates and closes one nontrivial 2-adic/Sturmian/Archimedean interface in a form suitable for verification.

The theorem is best used as a component in the larger selector/carry program:

```text
AB minimax / Archimedean cap
  + 2-adic selector congruence
  + floor-phase terminal carry rigidity
  -> p^* selector avoidance.
```

## 14. Missing or Required Artifacts

To make this document fully audit-ready, attach or regenerate the following.

### 14.1 Required for Lemma F

```text
working_data/floor_phase_lemma_f_symbolic_proof_certificate_b12.json
working_data/floor_phase_lemma_f_symbolic_proof_summary_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_nodes_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_edges_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_bad_dag_b12.csv
working_data/floor_phase_lemma_f_symbolic_proof_rank_b12.csv
```

Also include the generator/checker:

```text
tools/extract_lemma_f_symbolic_proof.py
```

### 14.2 Required for theorem-scope audit

A scope-audit artifact should record:

```text
positive-D row filter
finite-front rows
small-window rows where L-1 < 2^(m-1)
non-front rows where 2^q_J > L-1
terminal-language mode
maximum n / row envelope certified
```

The proof draft currently assumes these rows are either in the non-front regime or discharged by certificate.

### 14.3 Required for AB preliminaries

A final standalone paper version should cite or include:

```text
AB word definition
AB minimax theorem
formula m_A = N / D
Beatty support identity for N 3^{-u}
proof that q_{j+1}-q_j in {1,2} in the theorem scope
```

The current draft includes the formulas needed for this floor-selector theorem, but a publication version should cite the full AB minimax proof rather than reprove it here.

## 15. Proof Debts and Caution Points

1. **Finite-front handling.** The proof needs a precise statement of exactly which rows fail `L-1<2^{m-1}` or `2^{q_J}>L-1`, and how they are discharged.

2. **Terminal language.** Lemma F currently proves symbolic descent over the certified terminal language `beatty-observed-factors`. The `all-gap-words` stress run passed on the observed symbolic node set, but it did not synthesize a complete abstract `{1,2}` state space. Therefore the present theorem should not be stated as an unrestricted all-gap symbolic theorem unless a stronger generator/checker is added.

3. **Certificate reproducibility.** The theorem should not cite only summary CSV values. It should cite a compact certificate and a deterministic verifier.

4. **Top-branch scale estimate.** Lemma D's proof should keep the lower-block scale inequality explicit. The final writeup should state the exact condition under which nonmaximal high carry is excluded from the top window.

5. **Negative-D branch.** The proof is positive-D only. Negative-D rows require sign transport and should not be silently included.

6. **Full IAP routing.** This theorem closes only the floor selector at `p^*`. It does not close L1B, L5-main, complement routing, or non-floor active selectors.

## 16. Compact Dependency Graph

```text
Definitions:
  D, m_A=N/D, h, r, p^*, m, L, eta_m, q_j, J, d_0

Lemma A:
  H_p^* nonempty iff eta_m hits {0} union top interval

Lemma B:
  eta_m has AB Beatty support expansion

Lemma C:
  high carry kappa_i and beta_i obey exact transition

Lemma D:
  terminal danger iff zero/top boundary pair

Lemma E:
  lower residue/complement evolves by low bits b_i

Forced branches:
  boundary pair implies agreement with Z or T

Difference cocycle:
  agreement with Z or T iff full-bad mismatch-cylinder persistence

Lemma F:
  finite symbolic descent excludes full-bad persistence

Theorem:
  H_p^* is empty
```