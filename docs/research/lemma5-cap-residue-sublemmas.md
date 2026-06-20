# Lemma 5 Cap-Residue Sublemmas

Purpose: split the current L5-main cap-residue exclusion route into three
separately checkable proof debts.  This note should be the short proof-contract
map; the live algebra spike is `lemma5-cap-residue-core-spike.md`, and the
longer route history is `lemma5-interval-residue-proof-attempt.md`.

## Current Theorem Shape

In the L5 lift-zero hard branch, every candidate centered active cell is an
integer interval

```math
I_p=[\alpha_p,\beta_p]\cap\mathbb Z
```

in the entrance variable $x=q_b$.  The proof-facing exclusion target is

```math
\left(Q_b+2^L\mathbb Z\right)\cap I_p=\emptyset
```

for each relevant nonempty active cell.  Here $L$ is the pinned suffix length,
$M=2^L$, and $Q_b$ is the low-prefix entrance representative.

The dominant observed branch is cap-dominated: the upper endpoint is the AB
floor cap at the active minimizer $p$,

```math
\widehat U_p=
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}},
\qquad
\beta_p=\lfloor\widehat U_p\rfloor.
```

With active width

```math
W_p=\beta_p-\alpha_p+1,
```

the lifted cap-residue exclusion is exactly

```math
0<W_p<M,
\qquad
1\le (Q_b-\beta_p)\bmod M\le M-W_p.
```

In the long-suffix singleton representative branch, when
$0\le Q_b,\alpha_p,\beta_p<M$, the observed cap-above branch reduces to

```math
Q_b>\beta_p.
```

## Sublemma L5-Cap-1: Legal Fiber Normalization

**Claim.**  For a fixed entrance $b$, suffix length $L$, low-prefix affine
data $(s_b,A_b)$, and suffix residue $r_2(s)\pmod {2^L}$, the legal entrance
fiber is exactly the suffix congruence together with the bounded low-prefix
representative condition.  In the long-suffix singleton hypotheses this
reduces to either emptiness or the singleton identity

```math
Q_b=r_2(s).
```

**Inputs.**

- low-prefix affine normal form

```math
C_b(R)={3^{s_b}R+A_b\over2^b};
```

- bounded low-prefix condition $1\le R<2^b$;
- suffix compatibility modulo $2^L$;
- size or cap hypotheses ensuring the chosen representative convention.

**Proof obligation.**  Keep the exact legal representative distinct from the
stronger lifted progression.  The lifted target

```math
\left(Q_b+2^L\mathbb Z\right)\cap I_p=\emptyset
```

is sufficient, but stronger than exact low-prefix legality unless the
representative-size hypotheses have collapsed the fiber to the singleton
$Q_b$.

**Current evidence.**  The lifted exclusion has been robust in the probe data.
The exact low-entry row `(377,237)`, `B=28` run confirms that broad legal
representatives are extremely sparse and do not naturally populate the
theorem hard band: `18` low-entry matches among `268435455` starts, zero
records through the tested Q-gates, top floor only `0.095089`.

**Failure mode.**  Confusing lifted exclusion with exact legal exclusion can
make the theorem statement too strong or misrepresent evidence.  This sublemma
is bookkeeping mathematically, but it is essential for a correct proof.

## Sublemma L5-Cap-2: Cap Endpoint Dominance

**Claim.**  In every theorem-branch nonempty centered active cell that is not
already discharged by fixed centered damage or a stronger order/center
endpoint, the active upper endpoint is the AB floor cap endpoint:

```math
\beta_p=
\left\lfloor
{3^{o_p}\rho_{\min}^A+D c_p\over D2^{\ell_p}}
\right\rfloor.
```

Ties with order constraints are allowed only if they do not lower the integer
endpoint.

**Inputs.**

- row $(n,u)$ with $D=2^n-3^u>0$;
- AB coordinate profile $A_t=\rho_t^A/D$ and $m_A=\rho_{\min}^A/D$;
- theorem constants $f$ and $\varepsilon=C_{\mathrm{AB}}/n$;
- active-cell inequalities defining $I_p$.

**Proof obligation.**  At $x=\widehat U_p$, all other upper-bound-producing
active inequalities must still hold at integer endpoint scale.  It is not
enough to check the rational endpoint informally; the integer statement is

```math
\lfloor\widehat U_p\rfloor\le\lfloor V_j\rfloor
```

for every competing upper endpoint $V_j$, and

```math
\alpha_p\le\lfloor\widehat U_p\rfloor.
```

**Scope caution.**  "Relevant" must be interpreted as the cells that the proof
has not routed elsewhere and that could intersect the legal fiber.  The
current high-row adversarial tool verifies selected beam/frontier cells, not
all nonempty cells in rows `(1024,646)` or `(4096,2584)`.

**Current evidence.**  Row `(89,56)` and row `(145,91)` H2 active-cell probes
show cap-dominated nearest active endpoints.  The high-row adversarial runs at
`(1024,646)` and `(4096,2584)` show the same behavior on the selected exact
cells that survive the loose theorem screen.

**Failure mode.**  If a competing center/order endpoint systematically lowers
$\beta_p$, the cap-residue core still may work but must be restated with the
true endpoint.  If such cells already force fixed centered damage, they should
be routed out of L5-main before this sublemma.

## Sublemma L5-Cap-3: Dyadic Cap-Residue Gap

**Claim.**  For every theorem-branch cap endpoint cell supplied by
L5-Cap-1 and L5-Cap-2,

```math
0<W_p<2^L,
\qquad
1\le (Q_b-\beta_p)\bmod 2^L\le 2^L-W_p.
```

In singleton cap-above form, this is the sharper-looking comparison

```math
Q_b>\beta_p.
```

**Equivalent numerator form.**  Let

```math
A_p=D2^{\ell_p},
\qquad
N_p=3^{o_p}\rho_{\min}^A+D c_p.
```

Since $\beta_p=\lfloor N_p/A_p\rfloor$, for integer $Q_b$,

```math
Q_b-\beta_p
=
\left\lceil {A_pQ_b-N_p\over A_p}\right\rceil.
```

Thus the singleton cap-above inequality is equivalent to

```math
A_pQ_b-N_p>0.
```

This is the hard core.  It compares the dyadic low-prefix phase $Q_b$ with an
AB mechanical cap endpoint.

**Inputs.**

- L5-Cap-1 endpoint identification;
- low-prefix normal form for $Q_b$;
- suffix compatibility $Q_b\equiv r_2(s)\pmod {2^L}$;
- theorem hard-band hypotheses restricting the active cell.

**Proof obligation.**  Prove the sign and no-wrap/range room of

```math
P_p=A_pQ_b-N_p
```

from exact low-prefix/suffix algebra and AB active-cell structure, not by
generic rarity.  For the lifted progression version, prove the circular gap

```math
\delta_p=(Q_b-\beta_p)\bmod 2^L
```

lies outside the interval residue block with enough room for $W_p$.

**Current evidence.**

- rows `(89,56)` and `(145,91)`: `4,900 / 4,900` exact lifted exclusions;
- row `(1024,646)`: `39 / 39` exact active cap cells excluded, best
  $\log_2(\delta/W)=18.4409`;
- row `(4096,2584)`: `6 / 6` exact active cap cells excluded, best
  $\log_2(\delta/W)=22.3956`.

**Failure mode.**  An exact theorem-branch record with
$(Q_b+2^L\mathbb Z)\cap I_p\ne\emptyset$ would falsify this sublemma and push
the proof back to independent cap-fiber separation, one-cone overspend, or a
different active endpoint.

## Dependency Graph

```text
exact active-cell construction
        |
        v
L5-Cap-1: legal fiber normalization
        |
        v
L5-Cap-2: endpoint = floor(Uhat_p)
        |
        v
L5-Cap-3: dyadic cap-residue gap on the legal or lifted fiber
        |
        v
L5-main lift-zero hard branch closes
```

Fallbacks if L5-Cap-3 fails:

- prove independent cap-fiber separation for a forced second contact;
- prove one-cone overspend at the first positive child;
- build a one-dimensional Chvatal/Farkas certificate using the full active
  inequality system.

## Immediate Work Queue

1. Spike L5-Cap-2 in `lemma5-cap-residue-core-spike.md`.
2. Add exact endpoint audit fields to the high-row adversarial tool:
   $\widehat U_p$ floor, $\beta_p-\lfloor\widehat U_p\rfloor$, cap endpoint
   numerator/denominator, and circular margin divided by $W_p$.
3. Keep running bounded high-row adversarial searches, but judge them by
   whether they drive $\log_2(\delta/W)$ toward `0` or find actual active hits.
4. Ask reviewers to attack the three sublemmas independently; do not preload
   them with the current favored proof route unless they are reviewing that
   route.
