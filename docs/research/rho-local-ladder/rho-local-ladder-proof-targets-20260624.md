# Local Ladder: Current Proof Targets (2026-06-24)

This document captures the current state of the proof and the explicit open
targets as of 2026-06-24.  For full derivation history, see
[rho-local-ladder-proof-work.md](rho-local-ladder-proof-work.md).

---

## Theorem statement

Every nonbalanced gap necklace in a positive-multiplier row satisfies
$G := A_q - 2A_r > 0$, where $q = \arg\min S$, $r = \arg\max S$ are
centered-walk extremal roots (plateau-optimized: $r = \arg\min_{S(i)=\max S}
A_i$) and

$$A_i = \sum_{t=1}^{u-1} 2^t 3^{u-1-t} 2^{P_i(t)}.$$

**Plateau optimization is load-bearing.** The extremal pair must be chosen
as plateau-optimized (argmin $A_r$ among argmax-$S$ positions). Without this
choice, apparent counterexamples exist; with it, none have been found through
exhaustive search.

---

## Three separate proof problems

The proof decomposes into three subproblems that should be treated
independently. They interact, but mixing them has obscured the structure.

### Problem 1: All-inner-ones necklaces — coboundary suffix dominance

**Scope.** Primitive positive-multiplier rows $(U,Z)$ with $\gcd(U,Z)=1$.
Necklaces in which $\Delta_t = 1$ for every non-resonant $t$ (i.e., $U\nmid t$).

**Reduction achieved.** For these necklaces the signed geometric sum
$$G/3^{u-1} = \sum_{m=1}^{d-1}(k_m-1)\lambda_0^m$$
holds exactly ($\lambda_0 = 2^{U+Z}/3^U$, $k_m = \Delta_{mU} \in \{0,1,2\}$).
Positivity reduces to **suffix dominance**:
$$C_j := \sum_{m=j}^{d-1}(k_m-1) \geq 0 \quad \forall j.$$

**Known.** $C_1 = 1$ (orbit closure identity). $C_j = 1 - \mathrm{cum}[j-1]$
exactly. Suffix dominance $\Leftrightarrow$ $\mathrm{cum}[j] \leq 1$ for all $j$.

**Open target (Move 4 — tnh-gen query active 2026-06-24).**

> **Orbit infeasibility lemma.** For the dipole coboundary $c_{Um} = 1-k_m$,
> $c_{Um+U-1} = k_{m+1}-1$, if $\mathrm{cum}[j^*] \geq 2$ for some $j^*$,
> then for every shift $h$ some $h$-orbit has cumulative $c$-range $> 1$.

This single lemma, proved for general $(U,Z)$, closes Problem 1.

**Computational status.** Zero violations across 29 positive-multiplier
primitive rows through $U=15$, $d \leq 5$ (`probe_coboundary_multirow.py`).
Row $(U,Z)=(3,2)$ verified through $d=12$ (`probe_coboundary_sat.py`,
777 necklaces).

---

### Problem 2: General zero-return chain charging

**Scope.** Nonprimitive rows $(u,z)$ with $\gcd(u,z)=d>1$, or primitive rows
with $\Delta_{mU} = 0$ for some $m$ (zero-return resonant blocks).

**What is known.** The oriented-transfer sum decomposes into blocks:
$$G = \sum_{m=0}^{d-1} E_m, \quad E_m = \sum_{t=mU}^{(m+1)U-1} W_t(2^{\Delta_t}-2).$$
Individual $E_m$ can be negative when $\Delta_{mU} = 0$ (zero returns).
Per-block positivity ($E_m \geq 0$) is **false**.

**The repayment-chain structure.** Computationally, every negative $E_m$
is repaid by a bounded forward chain of subsequent blocks:
$$\exists L : \sum_{k=m}^{m+L} E_k \geq 0.$$
No necklace in any enumerated positive-multiplier row has an unrepaid
negative block. Maximum repayment window seen: 6 blocks (through $u+z \leq 18$).

**Conjectured theorem (repayment-chain lemma).**

> Every negative zero-return block $E_m < 0$ is repaid within a bounded
> forward chain, OR the chain structure forces the necklace to be periodic
> (balanced), which is excluded by hypothesis.

**Minimal bad profile.** A hypothetical counterexample to $G > 0$ would
require a zero-return chain that:
- has at least one negative block $E_m < 0$;
- is globally unrepaid: $\sum_{k=m}^{m+L} E_k < 0$ for all $L < d-m$;
- is not periodic (nonbalanced hypothesis).

Equality/near-failure of the global sum would force near-periodic structure
(repeated quotient-block alignment), which constrains the necklace type
severely. The proof should establish this forcing.

**Open.** No proof of the repayment-chain lemma. Phase-rigidity arguments
(repeated quotient-block structure $\Rightarrow$ balance) are the likely tool.

---

### Problem 3: Phase rigidity — repeated quotient-block alignment

**Scope.** Necklaces that nearly minimize $G$ via near-periodic block
alignment (relevant to Problem 2's "or periodic" branch).

**Structure.** A necklace is periodic (balanced) iff its gap sequence is a
$d$-fold repetition of the primitive block $(U,Z)$. The oriented-transfer sum
$G$ is minimized (among a fixed $\lambda_0$ row) by necklaces closest to
balanced. The chain-charging failures in Problem 2 require the necklace to
have an extended "periodic phase" — a long subsequence that looks like
repeated primitive blocks.

**Conjectured.** Phase rigidity: if a nonbalanced necklace has an unrepaid
zero-return chain of length $L$, its quotient block structure (the sequence
of $k_m$ values) must be $(L+1)$-fold periodic, hence the whole necklace
must be globally balanced (contradiction).

**Connection to Problem 1.** For all-inner-ones necklaces, the quotient
block is determined by the coboundary. Orbit infeasibility (Problem 1's
lemma) is essentially a phase-rigidity statement: any arrangement with
$\mathrm{cum}[j^*] \geq 2$ is not a valid orbit structure, i.e., the coboundary
forces a non-generic phase alignment incompatible with the binary gap
constraint.

**Open.** No general proof of phase rigidity for Problem 3.

---

## Plateau optimization: why it is load-bearing

The choice $r = \arg\min_{S(i)=\max S} A_i$ is not just a tie-breaking
convention; it is structurally required for the theorem:

1. **In the all-inner-ones case:** coboundary SAT without the global walk
   conditions (ballot + argmin) finds roots that are not plateau-optimized.
   These produce spurious boundary words with $k_{d-1} \neq 2$ and
   $\mathrm{cum}[j] \geq 2$. Adding the global walk conditions restores the
   plateau selection and all violations vanish.

2. **In the chain-charging case:** plateau optimization changes the extremal
   root for 2150 necklaces in the enumerated range ($u+z \leq 18$), but all
   necklaces remain $G > 0$ regardless. The plateau effect is less visible
   here, but it becomes critical for the near-balanced necklaces where
   multiple max-walk roots compete.

3. **Proof implication:** any proof of $G > 0$ must account for the plateau
   selection. A proof that $G > 0$ for some root $r$ is insufficient if
   that root is not the plateau-optimized one.

**Operational rule.** All SAT search tools, necklace probes, and analytical
arguments must enforce plateau optimization as a precondition, not an
afterthought.

---

## Current durable evidence (as of 2026-06-24)

| Evidence | Tool | Range | Result |
|---|---|---|---|
| All-inner-ones, row $(3,2)$ | `probe_coboundary_sat.py` | $d \leq 12$ | 0 violations |
| All-inner-ones, all rows $U \leq 15$ | `probe_coboundary_multirow.py` | $d \leq 5$ | 0 violations (29 rows) |
| Chain charging, nonprimitive rows | `probe_local_ladder_chain_charging.py` | $u+z \leq 18$ | 0 violations, max window 6 |
| Move 4 tnh-gen | see `working_data/tnh_gen_local_ladder_move4_*` | — | in progress |

CSV and markdown evidence records:
- `working_data/chain_charging_20260624.csv` — per-necklace chain charging data
- `working_data/chain_charging_20260624.md` — per-row summary table

---

## What a complete proof looks like

1. **Problem 1 closed** (via orbit infeasibility lemma, tnh-gen Move 4 target):
   all-inner-ones necklaces in all positive-multiplier rows satisfy $G > 0$.

2. **Reduction to all-inner-ones** (currently unproved): show that every
   nonbalanced necklace in a positive-multiplier row is either all-inner-ones
   or dominated by an all-inner-ones necklace in the partial order.

   *Alternative:* prove the repayment-chain lemma (Problem 2) for general
   necklaces directly.

3. **Phase rigidity** (Problem 3) handles the boundary between Problems 1 and 2:
   unrepaid chains force balance.

Total estimated length once assembled: 10–15 pages (Problems 1+2+3 combined).
