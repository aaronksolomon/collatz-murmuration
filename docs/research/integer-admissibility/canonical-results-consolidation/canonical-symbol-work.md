# IA Canonical Symbol Work

Date opened: 2026-07-25

Status: active append-only symbol-design ledger

## Seed Context

This ledger records accepted notation strategy and unresolved symbol decisions for the IA canonical consolidation. It does not itself authorize edits to `ia-canonical-results.md`, source results files, the project-wide glossary, equation labels, or theorem numbers.

The presumptive canonical center is the established IA-R1--IA-R6 framework. The seven later family candidates, three standalones, and their 109 independently citable source results remain verified and fully inventoried, but most may ultimately remain historical results under their source labels. Symbols needed only by those historical families do not enter the core glossary merely because they appeared in the completed promotion audit.

Each symbol decision must record:

1. the canonical mathematical object and coordinate domain;
2. the proof structures in which it is used;
3. related realizations that should retain the same base;
4. unrelated historical meanings that must be separated;
5. the accepted canonical notation, if decided;
6. historical aliases to preserve in provenance; and
7. migration debts, without performing the migration in this ledger.

The active evidence files are:

- [`canonical-symbol-collision-audit.md`](./canonical-symbol-collision-audit.md);
- [`canonical-symbol-lexical-inventory.csv`](./canonical-symbol-lexical-inventory.csv);
- [`../ia-canonical-symbol-glossary.md`](../ia-canonical-symbol-glossary.md), which remains a draft until the core decisions close; and
- the supplied structural notation review summarized in Entry 1.

## Entry 1: Core-First Adoption Strategy

**Status: Accepted strategy 2026-07-25; implementation deferred.**

The canonical notation program is reorganized around IA-R1--IA-R6 rather than around automatic promotion of all sixteen top-level topology nodes. The completed family DAG remains consolidation provenance and a promotion analysis, not a commitment to assign every later family an `IA-R*` code.

The adopted design rules are:

1. fix the coordinate-index namespace before choosing object symbols;
2. reserve each base glyph for one semantic family;
3. retain a base under coordinate transport only when an explicit canonical map, reindexing, factorization, or specialization relates the forms;
4. use descriptive operators for secondary scalar invariants;
5. do not separate unrelated persistent objects only by font, capitalization, boldface, or semantic superscripts;
6. keep theorem-local variables local and prohibit reuse of a reserved persistent base in the same theorem or proof block; and
7. require source-text and rendered-form ambiguity checks before migration.

The provisional coordinate namespace is:

| Index | Canonical coordinate |
|---|---|
| $j$ | Physical phase in $\mathbb Z/n\mathbb Z$ |
| $t$ | Chronological odd-step or temporal bridge phase in $\mathbb Z/u\mathbb Z$ |
| $r$ | Knight rank in $\mathbb Z/u\mathbb Z$ |
| $s$ | Sheet index in $\mathbb Z/d\mathbb Z$ |
| $i$ | Contracted source or span index |
| $h$ | Bridge superlevel |
| $p$ | Rational prime |
| $e$ | Prime-power or valuation depth |
| $k,\ell,m$ | Theorem-local integers with declared domains |

This namespace remains provisional until the current transfer element $h$ is renamed; $h$ cannot simultaneously be a persistent transfer element and the canonical superlevel index.

No notation migration begins until the four first-order collision decisions close:

1. zero-gap word versus closure gap;
2. transfer element;
3. transfer and Green operators; and
4. Knight subgroup.

## Entry 2: Zero-Gap Word And Physical Lift Coordinate

**Status: Accepted semantic decision 2026-07-25; migration deferred.**

### Canonical object

The temporal zero-gap word is foundational. For odd-step phase $t\in\mathbb Z/u\mathbb Z$, its component is the number of zero steps following odd step $t$. It is used in:

- physical-to-odd-phase elimination;
- the odd-phase transfer operator;
- the exact bridge reconstruction identity;
- the bridge gauge relation;
- rooted translation numerators and their rotational minimum;
- legal bridge characterization; and
- gap-compressed carry formulas.

The accepted canonical notation is

```math
\boxed{\mathbf g=(g_t)_{t\in\mathbb Z/u\mathbb Z}.}
```

The bridge identity becomes

```math
\boxed{g_t=a_t+L_t-L_{t+1}.}
```

The symbols $\mathbf g$ and $g_t$ are reserved for this temporal zero-gap object. Historical source notation $\boldsymbol\gamma=(\gamma_t)_t$ is retained only in source files and provenance. Scalar $\gamma$ remains available exclusively for the coprime Knight unit.

### Derived representative object

The historical physical closure gap

```math
g_j^{\mathrm{old}}
=\frac{R_j-X_j}{2^{n-1}}
```

is not retained as a separate canonical object. It is a scalar multiple of the already established physical lift coordinate

```math
\boxed{
\upsilon_j
=\frac{X_j-R_j}{2^n},
\qquad
g_j^{\mathrm{old}}=-2\upsilon_j.}
```

The lift coordinate has the direct arithmetic meaning

```math
X_j=R_j+2^n\upsilon_j,
```

and the physical carry recurrence

```math
2\upsilon_{j+1}
=3^{w_j}\upsilon_j-\kappa_j.
```

It lives in the physical lift equation, least-residue versus fixed-profile comparison, integral-lift rigidity, carry and overflow arguments, and terminal lift-zero reductions. On an integral positive branch, $\upsilon_j\in\mathbb Z_{\ge0}$.

### Adoption boundary

Canonical prose will use:

- $\mathbf g=(g_t)_t$ for temporal zero-gap counts; and
- $\upsilon=(\upsilon_j)_j$ for the physical lift profile.

It will not introduce another persistent symbol for the closure gap, integral closure error, or normalized closure error when these are fixed scalar transforms of $\upsilon_j$. The historical translations involving $g_j^{\mathrm{old}}$, $E_j$, and $\mathfrak e_j$ belong in provenance.

No source result file is renamed. Later migration must update only the canonical layer and its glossary, then validate every transformed identity against the unchanged source statements.

## Active Decision Queue

1. Rename the transfer element currently denoted $h$.
2. Unify the related transfer operators and distinguish forward operators from genuine Green inverses.
3. Rename the Knight subgroup without colliding with Knight rings or the Green-operator family.
4. Complete the core-only glossary after those decisions.
5. Prepare, but do not yet execute, the exact old-to-new migration map for IA-R1--IA-R6.

## Entry 3: Transfer Factor, Principal Ideal, And The Reserved F-Family

**Status: Accepted semantic decision 2026-07-25; migration deferred.**

### Canonical object

The element historically denoted

```math
h=2S^cY^{z_0}-3
```

is the distinguished transfer factor in the sheet Knight ring. It is foundational to:

- representation of the mechanical transfer by ring multiplication;
- the cyclic obstruction quotient and Smith form;
- the exact cofactor identity;
- integral repayment and simultaneous boundary repayment; and
- the coprime polynomial quotient.

The accepted canonical notation is

```math
\boxed{
f_d:=2S^cY^{z_0}-3
\in\mathscr K_d.}
```

Its principal transfer ideal is

```math
\boxed{
\mathfrak f_d:=(f_d)\subseteq\mathscr K_d.}
```

These are related forms of one semantic family: $f_d$ is the ring element and $\mathfrak f_d$ is the principal ideal it generates. Multiplication by the element remains provisionally $m_{f_d}$ until the transfer/Green operator decision fixes the canonical operator family.

The core identities will eventually read

```math
f_dW=D,
\qquad
f_dU=V,
\qquad
\mathscr K_d/\mathfrak f_d
\cong\mathbb Z/D\mathbb Z.
```

The coprime specialization is

```math
\boxed{f_1=2Y^z-3.}
```

The historical transfer-element alias $h$ remains unchanged in source files and is recorded only in provenance after migration. This releases $h$ for the bridge-superlevel index required by the fixed coordinate namespace.

### F-family cleanup

The base $f$ is reserved for the transfer-factor family. The following conflicting uses must move during canonical migration:

1. The coprime modulus polynomial

   ```math
   f=Y^u-2
   ```

   becomes

   ```math
   P_2(Y):=Y^u-2.
   ```

2. A local sheet-defect polynomial

   ```math
   f(Y)=\sum_j\delta_jY^j
   ```

   becomes

   ```math
   \delta(Y):=\sum_j\delta_jY^j.
   ```

3. The uppercase quantity $F(L)$ and the rooted family $F_i(\mathbf g)$ are translation numerators. They must join the canonical $\rho$-family rather than remain unrelated objects distinguished from $f_d$ only by capitalization:

   ```math
   F(L)\longrightarrow\rho(L),
   \qquad
   F_i(\mathbf g)\longrightarrow\rho_i(\mathbf g).
   ```

The exact argument conventions for $\rho(L)$ and $\rho_i(\mathbf g)$ will be checked during the migration-map pass so that they remain visibly compatible with the physical translation numerators $\rho_j(w)$.

### Rejected alternatives

- $\digamma_d$ was source-text free but rejected because its spoken name is too close to the scalar Knight unit $\gamma$ and its renderer portability is less certain.
- $\mathfrak f_d$ alone was rejected for the element because fraktur is better used for the generated principal ideal.
- $\mathsf f_d$ and $\mathrm f_d$ were rejected because they distinguish the object only by font.
- $\phi_d$, $\varphi_d$, and $\mathcal F_d$ were rejected because their families already carry phase, cyclotomic, Fourier, or function-space meanings.

No canonical or source theorem file is changed by this strategy decision.

The first item in the earlier active decision queue is now closed. The remaining queue begins with transfer/Green operator reconciliation, followed by the Knight subgroup.
