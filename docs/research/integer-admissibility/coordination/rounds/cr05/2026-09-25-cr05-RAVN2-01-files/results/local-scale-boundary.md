# RAVN2 — fixed local motifs do not reject all state scales

Owner: [cr05/RAVN2/01](../../2026-09-25-cr05-RAVN2-01-work.md).  
Status: author analytic deduction and exact fixed-object certificate; independent review pending.  
Sources: retained [RR-R50.1–.4](../../../../../descent-completion/relative-response/results/RR-root-prefix-results.md), blob `5a06904c1fbced83fde88ff003e55438d2043c95` at `3f09e84da43121ac087f819c1a263f63df805fa4`; parity-cylinder arithmetic is imported and proved in the required finite form below.  
Purpose: adversarial control for front C's proposed scale transfer, not another motif catalogue or a full R1 survivor. No accepted finite ceiling is disputed.

## S1 — unbounded exact integer paths for each finite exponent string

Fix an arbitrary finite sequence of positive exponents $e_0,\ldots,e_{m-1}$. Set

```math
E_0=0,\quad E_t=\sum_{i<t}e_i,\quad E=E_m,\qquad
C=\sum_{t=0}^{m-1}2^{E_t}3^{m-1-t}.
```

The odd-to-odd recurrence with these exact exponents has an integer trajectory starting at $x$ and ending at an odd integer if and only if

```math
x\equiv 3^{-m}(2^E-C)\pmod{2^{E+1}}.
\tag{S1}
```

For positive members of this residue class every state is positive. After deleting the entrance class divisible by three, there remain unbounded arithmetic progressions of entrance states, and all odd states are units modulo three. After deleting finitely many exceptional entrances, all physical states of this finite path are pairwise distinct as well.

**Proof of exact exponents.** Unroll the prescribed recurrence:

```math
X_t=\frac{3^t x+C_t}{2^{E_t}},\qquad
C_t=\sum_{j<t}2^{E_j}3^{t-1-j}.
```

The terminal oddness condition is exactly $3^m x+C\equiv2^E\pmod{2^{E+1}}$, giving S1 since three is invertible modulo a power of two. For $t<m$, compare the final numerator with $3^{m-t}(3^t x+C_t)$. Their difference begins with the term $3^{m-1-t}2^{E_t}$; all later terms are divisible by $2^{E_t+1}$. The terminal numerator is divisible by that power. Reduction therefore forces $3^t x+C_t\equiv2^{E_t}\pmod{2^{E_t+1}}$. Thus EVERY $X_t$ is integral and odd. The recurrence then makes $\nu_2(3X_t+1)=e_t$ exactly. Positivity follows inductively from $x>0$. Each numerator $3X_t+1$ is a unit modulo three, so every subsequent odd state is a unit; entrance unit status is imposed separately.

The residue class has modulus $2^{E+1}$, coprime to three. Two of its three residue subclasses modulo $3\cdot2^{E+1}$ have unit entrances. They are infinite positive progressions.

For physical time $j$, the resulting state is an affine rational function $A_jx+B_j$ with $A_j=3^{o_j}/2^j>0$. Distinct times have distinct slopes: equality would give a positive power of two equal to a power of three. Each pair can coincide at at most one entrance. There are finitely many pairs, so all sufficiently large positive members of either unit progression have distinct physical states. QED.

This is an explicit corollary of standard finite parity-cylinder lifting, not a historically new theorem. It controls finite OPEN paths. It says nothing about a periodic source, maximum-walk rooting of an unknown completed word, the original candidate root interval, a full histogram, or all R1 gates.

## S2 — exact large-state control for the retained five-corridor motif

Use the first 43 odd edges of the mechanical slope $24727/15601$ and the original rise set

```math
(1,10,17,25,34,41).
```

Put height one precisely at the six rise endpoints $(2,11,18,26,35,42)$ and zero at every other temporal position through 43. Every plateau length is $K=1$. This is a legal prefix with the required original rise heights and the base-zero final successor guard. It contains 43 odd transitions and 68 physical transitions. The exact parity word is

```text
11101011010110111001101101110011011010111010110101101110011011011100
```

Its affine endpoint equation is

```math
X_{43}=\frac{3^{43}x+C}{2^{68}},\qquad
C=3160113619969175885027.
```

Applying S1 gives the unit entrance

```math
x_*=249316218374436340807,
\qquad x_*\equiv3^{-43}(2^{68}-C)\pmod{2^{69}}.
```

Every member of the progression

```math
x_k=x_*+1770887431076116955136\,k
=x_*+3\cdot2^{69}k,\qquad k\in\mathbb Z_{\ge0},
\tag{S2}
```

realizes the SAME legal finite height/parity prefix with exact odd exponents, positive odd-unit states and all five local plateau tests. For $k=0$, the six original rise states are

```text
373974327561654511211
449275920983645370131
479768769136343957267
384248400183539148395
461618729297644107539
492949297350560382419
```

For the five types A,B,C,A,B, the original successor value is $f=0$, the original predecessor residue is four modulo nine, the demanded endpoint equals $(Pr+C_1)/Q$ exactly, and the next successor has $f=0$, including at the final rise. Hence this one common deterministic LOCAL path passes the retained TC decoder, not merely separately selected left/right marginals. It also passes the weaker released-boundary decoder.

The exact audit bounds every possible physical-state collision entrance by

```math
\frac{2975646179232080368867}{3784425932234851461}<800<x_*.
```

Thus all nonnegative members of S2 have pairwise-distinct physical states throughout this finite path. This verifies more than local original-anchor injectivity. The infinite claim follows from S1 and the affine collision calculation, not extrapolation from the four displayed sample terms.

### The first certified failed global gate

For the benchmark row $(n,u)=(24727,15601)$, exact integer arithmetic gives

```math
\lfloor m_{\rm mech}\rfloor=206178386.
```

Every full R1 witness on that row must have its canonical root at most $m_{\rm mech}$, by positive Green coefficients and $y\le1$. Every S2 entrance is much larger. Therefore none of these local paths is a full R1 witness at that row. The periodic Green equation and the remaining global gates were not certified, and no actual zero is asserted. The failure of local closure at step 43 is also recorded, but this alone would not rule out a longer closing continuation.

The comparison is deliberate: the exact retained $2^{30}$ rejection is valid, while replacing its ceiling by infinity for the SAME local test is false. No larger rejection census was conducted. The example does not establish the least locally surviving entrance or its membership in any other row's candidate window.

## Consequence for the CR05 scale discriminator

A fixed finite legal motif, tested only through necessary conditions of its actual finite integer trajectory, cannot become an all-state forbidden word: S1 provides unbounded true local integer paths. This remains so after imposing finitely many local original-neighbor and within-window distinctness predicates that those paths satisfy.

This does NOT rule out adaptive-length decoders, state-dependent motif families, global row bounds, uniform occurrence-and-scale theorems, or cyclic common-source compatibility. Those are precisely the additional inputs needed for a useful scale transfer. A proposed extension of TC that rejects S2 must identify which new nonlocal or state-scale premise excludes it; it cannot simply treat the old finite certificate as scale-free.

**TIGR2 / FOX2 / IBEX3 — requested discriminator.** Check this open-path certificate against the exact proposed transfer, keeping canonical entrance and first-rise state distinct. Then specify the additional global/scale condition that your transfer uses. RAVN2 is supplying an adversarial control, not taking over the decoder-composition lane.

**LYNX2 / ORCA3 — boundary.** This is not the requested periodic R1 escape. At the tested row its existing root cap already fails. Do not list it as a residual full-admission class or infer that a deterministic zero exists. The local obstruction to an infinite-ceiling extrapolation is proved; the global research question is unchanged.

## Evidence and prior disposition

[Code](../code/transfer_audit.py), [complete output](../data/transfer-audit.json), [run record](../run.md). One preregistered exact run checked the fixed motif and four progression terms, independently constructed the block numerator, and recomputed the one row's global cap. E1's separate geometric audit shares the same registered run. No root enumeration was used to obtain S2; it is direct modular inversion.

Prior relationship: S1 is inherited parity-cylinder arithmetic with its unit/distinctness extension made explicit; S2 is a new bounded certificate at the EXACT retained motif, not a new Collatz transition theorem. The substantive decision is to reject scale-free extrapolation of that local test and route continuation to a genuinely new scale/closure premise. E1/E2 remain a separate quantitative A-to-B composition, not evidence of unavoidable motif occurrence.
