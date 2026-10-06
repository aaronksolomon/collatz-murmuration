# CTF Theory-Snapshot Directions Proof Audit

Date: 2026-07-30

Status: proof and scope audit complete; CTF-R16--CTF-R17b and CTF-E19
promoted

Governing theory snapshot:
[`ctf-overall-assessment-theory-return-2026-07-30.txt`](./snapshots/ctf-overall-assessment-theory-return-2026-07-30.txt)

Active work ledger:
[`cap-tower-first-return-work-05.md`](./cap-tower-first-return-work-05.md)

Promoted theorem layer:
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)

Promoted empirical layer:
[`cap-tower-first-return-emp-results.md`](./cap-tower-first-return-emp-results.md)

## 1. Scope

The user clarified that the theory snapshot, rather than State Packet 08,
governs this research round. Packet 08 and the current result files were used
only as exact evidence boundaries for notation, hypotheses, and prior claim
status.

Three independent theory passes examined:

1. complementary global pinning and proper-window existence;
2. complexity and parameter reduction; and
3. deeper arithmetic, ordered inverse, and complementary standard-run
   closure.

Two further independent passes audited the resulting proofs. No theory pass
ran a computation. The only new finite calculation was the exact derived
CTF-E19 classification of frozen same-bridge CRT records.

## 2. Claim Audit

| Interface | Audited outcome | Promotion |
|---|---|---|
| Snapshot $(H,m)$ split | Incomplete: coarea slack is an independent exact coordinate | CTF-R16 |
| Exceptional-rank forcing | Proved with exact run and Gouillon bounds | CTF-R16 |
| Small height and small slack | Explicit rectangles excluded using IA-R9.0 | CTF-R16a |
| Complement of a standard run | Exact $4D$ shifted-source pin and source gate proved | CTF-R16b |
| Complementary window lift | Exact scalar lift/source relation proved | CTF-R17 |
| Shortest local arc | Exactly pinned on the eligible positive integral CTF branch when $m_{\mathrm{top}}\ge3$ | CTF-R17a |
| Proper forward-window existence | False from local alphabet, positivity, and minimum geometry alone | CTF-R17b and CTF-E19 |
| Complexity creates independent pins | False in this simple form: complement splits repeat one full-$D$ residue | CTF-R17 scope boundary |
| Generic resultant required now | Not established; current complementary identities already use full $D$ | Work-ledger disposition only |
| Pure ordered-inverse uniqueness | False without source and exponent data | Work-ledger disposition only |
| Negative-row contrast | Already completed as NDC-R1--NDC-R6c | No new CTF result |

## 3. Notation And Hypothesis Repairs

### 3.1 Parameter forcing

The initial theory derivation used a local bare $\Lambda$ for

```math
\log_2
\frac7{
3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1)
}.
```

That conflicts with the canonical row expansion
$\Lambda_{n,u}=2^n/3^u$. CTF-R16 uses the theorem-local
$\Gamma_{\mathrm{run}}$ instead.

The exact dependency is CTF-R3b plus CTF-R15a--CTF-R15b. The row-uniform
consequence additionally imports RBN-R9.3. It is not a consequence of
CTF-R15b alone.

All strict inequalities were checked. In particular,

```math
c_{\mathrm{amp}}
:=
3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1)
<
\frac12
```

implies $Y_{n,u,H}>2^H\ge2$, so
$Y_{n,u,H}+5<(7/2)Y_{n,u,H}$. This is the strict step behind
CTF-R16.4--CTF-R16.7.

The asymptotic conclusion

```math
\operatorname{slack}_{\mathrm{co}}(L)
\left(
\operatorname{ht}(L)+\log u
\right)
=\Omega(u)
```

is product control. It does not separately force large slack when height is
unrestricted.

### 3.2 Complementary standard-run gate

CTF-R15c explicitly states its source envelope for one top arc. The initial
proposal applied it to a multi-arc complement without naming the extension.
CTF-R16b now proves the arbitrary top-entrance-aligned block expansion
directly from the temporal peeled recurrence, the positive-source bound, and
mechanical interval balance.

The complement orientation was checked:

```math
A_Cx_{\mathrm{in}}-B_Cx_{\mathrm{out}}=q_C.
```

With $y=x+5$ and a standard run of length $k$,

```math
y_{\mathrm{in}}=8^ks,
\qquad
y_{\mathrm{out}}=9^ks,
\qquad
s\in4\mathbb Z_{>0},
```

so

```math
q_C+5(A_C-B_C)=Ds.
```

The sign remains correct even when $A_C-B_C<0$. The rank-one specialization
was already present as ES-A9.8; promotion is warranted because the proof now
covers a complement containing any number of exceptional arcs.

### 3.3 Complementary lift

For blocks

```math
U=[i-r,i),
\qquad
V=[i,i+s),
\qquad
K=[i+s,i-r),
```

the numerator defining $q_K^{(0)}$ was checked independently modulo $B_U$
and $A_V$. The two moduli are coprime, so its divisibility by
$N=B_UA_V$ is exact.

The phrase “gluing equivalence” is restricted to contracted boundary
compatibility for fixed block and source data. It does not infer
coordinatewise integrality or legal adjacency inside the blocks.

### 3.4 Shortest-arc pin

The source estimate uses

```math
B_KG_\vartheta(d_K)
<
d_K2^{nd_K/u},
\qquad
d_K\le\frac{u}{m_{\mathrm{top}}}.
```

Together with
$H\le n-u-m_{\mathrm{top}}$, this yields the displayed CTF-R17a bound.
The theorem's scope is a positive integral CTF-R15/CTF-R16b first-return
circuit with $0<z<u$ arising from a hypothetical nontrivial positive cycle.
The CC-R11 comparison was checked only after imposing
$m_{\mathrm{top}}\ge3$ and the IA-R9.0 lower range. No statement is made for
rank one or rank two, or for a positive cycle without the stated CTF
first-return hypotheses.

### 3.5 Relaxed terminal-crossing family

The $E/S$ construction uses free concatenation of two members of the
CTF-R2a arc inventory. It has the correct total dyadic and ternary products,
but it is not asserted to reconstruct the row's one actual mechanical
bridge.

Its local path integrality uses exact pullback congruences. Its global fixed
point is nonintegral on the declared sufficiently large upper-convergent
sequence. Hence it falsifies only routes that discard same-bridge adjacency
or a globally common amplitude.

## 4. Empirical Falsification Audit

The first derived analyzer run failed its integrity gate because it included
rank-one and rank-two bridge rows outside the source window probe's domain.
The repair received a regression test.

The second complete pass retained the source probe's combined exclusion
label. Final pass `v3` separated:

```math
\begin{array}{lr}
\text{backward supercriticality failure} & 218{,}881,\\
\text{empty two-sided CRT interval} & 225{,}445,\\
\text{terminal crossing} & 174{,}553,\\
\text{available-window survivor} & 0.
\end{array}
```

The final analyzer passed Ruff and five focused tests. It used the required
detached, streaming launch and preserved exact input hashes. CTF-E19 states
the absent-full-zero boundary explicitly.

The minimum-slack terminal witness and CTF-R17b independently reject a
legality-only proper-forward-window theorem. Neither reaches the
positive-integral full-zero branch.

## 5. Deeper-Arithmetic Disposition

The complementary identities already reach the complete modulus $D$. A
generic resultant is therefore not the missing algebraic operation at the
present frontier. It could become useful only if it proves that a
complement-predicted residue avoids the exact legal local-source language.

Pure ordered-inverse uniqueness is false. For example, the positive odd
state $1$ has distinct positive odd predecessors under different even
exponents. Full-lap determinant and CRT pins are also tautological in a
relaxed rank-one circuit: choosing $q=Dx$ automatically satisfies them.

The surviving arithmetic target is consequently an ordered source-avoidance
statement:

> For the shortest legal top arc, the exact residue predicted by its proper
> complement does not belong to the local source set allowed by the arc's
> temporal word, height, entrance debt, and repayment type.

This is a precise open interface, not a promoted direction or conjecture.

## 6. Stopping Boundary

The five snapshot directions are now mapped to:

1. exact parameter constrictions and explicit excluded rectangles;
2. an exact complementary lift and full-$D$ source pin;
3. a sharper arbitrary-run complementary gate;
4. rigorous local and finite countermodels to automatic proper-window
   existence;
5. an explicit source-avoidance wall for any next inverse or resultant
   input; and
6. the already completed oriented-cone contrast in the negative-$D$
   workspace.

No current theorem excludes the remaining high-height/high-slack
positive-integral branch. Further computation is not justified until a new
bridge-specific source-avoidance predicate is stated. Strategy files, debt
matrices, state packets, and root navigation remain outside this ordinary
theory round.
