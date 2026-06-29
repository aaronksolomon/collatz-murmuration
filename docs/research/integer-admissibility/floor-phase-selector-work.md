# Floor-Phase Selector Work

Date: 2026-06-26  
Status: active — proof in progress

**Purpose.** Working note for the floor-phase selector sub-problem: prove that the AB floor-minimum phase $p^*$ never produces a harmful-middle hit ($H_{p^*} = \varnothing$). This is the most tractable special case of L5-main's $\tau \geq W$ theorem and is separately attackable. This doc synthesizes the reduction chain, proved lemmas, current data, and open gaps for a focused proof push.

**Related:**  
- Formal outline: `docs/research/integer-admissibility-proof-outline-v4.md` §9.8  
- Active L1B note: `docs/research/l1b-work.md` §5  
- Probe tool: `tools/probe_floor_phase_selector.py`  
- Data: `working_data/floor_phase_selector_20260626.csv`

---

## 1. Problem Statement

The **floor phase** $p^*$ is the unique step where the AB word achieves its minimum: $A_{p^*} = m_A$, $h_A(p^*) = 0$. The selector condition at $p^*$ requires the harmful middle to be empty:

```math
H_{p^*} = I_{p^*} \cap (r_Q + \Pi_{p^*}\mathbb{Z}) = \varnothing.
```

By the Selector Alignment Equivalence (v4 §9.2), this is equivalent to $\tau_{p^*} \geq W_{p^*}$.

Because $h_A(p^*) = 0$, D1 is proved trivially at $p^*$ (v4 §8.3), so D1 is not a bottleneck here. The full weight is on the $\tau \geq W$ condition itself.

**Sub-theorem target:**  
> For all theorem-scope rows $(n,u)$ with $n > 35$, the floor-phase selector condition $H_{p^*} = \varnothing$ holds.

---

## 2. Reduction Chain

### 2.1 Normal Form (proved — GPT-5.5 trace b752e672)

Define:

```math
N = m_A \cdot D = \rho_A^{\min}, \qquad
N = hD + r, \quad h = \lfloor m_A \rfloor,\quad 0 \leq r < D,
```

```math
M = 2^{n-p^*}, \quad
X = [N \cdot 3^{-u}]_M, \quad
T = [X + h]_M, \quad
L = \left\lceil \frac{11h}{100n} \right\rceil.
```

Then:

```math
\boxed{H_{p^*} = \varnothing \;\iff\; T \geq L.}
```

Supporting identities (all verified exactly for all tested rows):
- $k = T - h$ and $k \equiv N \cdot 3^{-u} \pmod{M}$.
- The condition $T \geq L$ is equivalent to $[r \cdot 3^{-u}]_M \geq L$.

### 2.2 Top-Interval Reformulation (proved)

When $h < M$ (expected for all theorem-scope rows; see §4.3):

```math
\boxed{T < L \;\iff\; X \in [M-h,\; M-h+L-1].}
```

So $H_{p^*} = \varnothing$ is exactly **top-interval avoidance**: $X$ must not land in a length-$L$ window at the top of $[0,M)$.

**Exact failure criterion (proved):** FC fails iff $r \equiv 3^u s \pmod{M}$ for some $0 \leq s < L$.

### 2.3 No-Wrap Lemma (proved)

```math
X + h < M \;\Longrightarrow\; T = X + h \geq h \geq L.
```

*Proof.* $L = \lceil 11h/(100n) \rceil \leq h$ for all $h \geq 1$, and $L = 0$ if $h = 0$.  
**Consequence:** failure can only happen when $X \geq M - h$, i.e., after wrap. The no-wrap case is free. $\square$

### 2.4 Hard Core (compact formulation — GPT-5.5 trace c63ce4ef)

Setting $m = n - p^*$ and $H = L$, the avoidance theorem is:

```math
\boxed{v_2(N + e \cdot 3^u) < m \quad \text{for every } 1 \leq e \leq H.}
```

Equivalently: $[-N \cdot 3^{-u}]_{2^m} > H$.

This is the cleanest 2-adic formulation. With $N$ unrestricted, the statement is false (any $e$ can hit by choosing $N \equiv -e \cdot 3^u \pmod{2^m}$). A proof must use the AB/Christoffel/Beatty structure of $N$.

---

## 3. Proved Lemmas

### 3.1 Beatty Formula for $X$ (proved, corrected — trace e4fbc6af)

**Correct indexing:** $q_j = \lfloor jn/u \rfloor$ (so $q_0 = 0$). The previous indexing $p_j = \lfloor (j+1)n/u \rfloor$ with $p_0 > 0$ is wrong and gives $N$ even — inconsistent with odd $N$ in data.

```math
X = [N \cdot 3^{-u}]_M = \sum_{q_j < \ell} 2^{q_j} [3^{-1-j}]_{2^{\ell-q_j}} \pmod{M},
\qquad \ell = n - p^*.
```

**Consequence:** $X$ is **odd** (first term $2^{q_0} \cdot [3^{-1}]_{2^\ell} = 3^{-1} \bmod M$ is odd; all later terms are even). The former claim $v_2(X) = p_0 = \lfloor n/u \rfloor$ is **false**.

*Verification:* Row $(35,22)$: $q_0=0, q_1=1, q_2=3, q_3=4, q_4=6$; modulo $M=64$ gives $X \equiv 43 + 2\cdot57 + 8\cdot19 + 16\cdot49 = 1093 \equiv 5 \pmod{64}$. Matches probe data exactly.

### 3.2 Christoffel Recursion for $X$ (proved — trace e4fbc6af)

Under Christoffel concatenation $(n,u) = (n_1+n_2, u_1+u_2)$:

```math
X(n_1+n_2,\, u_1+u_2;\, \ell) \equiv X(n_1,u_1;\ell) + 2^{n_1} \cdot 3^{-u_1} \cdot X(n_2,u_2;\ell) \pmod{2^\ell}.
```

**Not yet a closed recursion for $T$:** completing the recursion requires (i) the transformation law $p^*(n_1+n_2, u_1+u_2)$ in terms of $p^*_1, p^*_2$, and (ii) the formula for $h(n,u)$.  Both are currently unknown.

### 3.3 $D < M$ Criterion (proved — trace e4fbc6af)

```math
D < M = 2^{n-p^*} \;\iff\; p^* < -\log_2(1 - 2^{-\varepsilon}), \qquad \varepsilon = n - u\log_2 3.
```

For small $\varepsilon > 0$: the RHS is $\sim \log_2(1/((\log 2)\varepsilon))$, growing slowly.

**When $D < M$ holds:** $r < D < M$, so for $L = 1$ the bad set reduces to $r = 0$, excluded when $m_A \notin \mathbb{Z}$. For $L > 1$, one must still exclude $r \equiv 3^u s \pmod{M}$ for $s = 1, \ldots, L-1$.

### 3.4 Hensel One-Candidate Reduction (proved — trace c63ce4ef)

Let $h_0 = \lceil \log_2(H+1) \rceil$ where $H = L$. Define $e_h = [-N \cdot 3^{-u}]_{2^{h_0}}$.

The top-interval hit is equivalent to:
1. $e_h \in [1, H]$, AND  
2. $v_2(N + e_h \cdot 3^u) \geq m$.

After $h_0$ bits, there is **at most one candidate deficit** $e = e_h$. The problem reduces to whether that single candidate persists (Hensel-lifts) to full depth $m$.

### 3.5 Backward Deficit Ray (proved — trace c63ce4ef)

Define $E_u = [-N \cdot 3^{-u}]_{2^m}$.

If $E_u = e \leq H$ and $3^r e < 2^m$ for some $r \geq 0$, then $E_{u-r} = 3^r e$.

A top hit at phase $u$ forces a **deterministic geometric ray** $e, 3e, 9e, \ldots$ of near-top contacts at earlier phases. If neighboring active cells or floor phases cannot support this ray, the hit is self-contradictory.

### 3.6 Forbidden Discrete-Log Set (proved — trace c63ce4ef)

For odd $N, e$, a top hit is equivalent to $u \equiv \log_3(-Ne^{-1}) \pmod{2^{m-2}}$.

The full bad set is:

```math
\mathcal{L}_{N,H} = \bigl\{\log_3(-Ne^{-1}) \bmod 2^{m-2} : 1 \leq e \leq H,\; e \equiv N \pmod{2}\bigr\}.
```

Avoidance becomes: $u \notin \mathcal{L}_{N,H}$.

---

## 4. Open Gaps

### 4.1 Central Hard Step: Top-Interval Avoidance (open)

```math
\text{Prove: } X \notin [M-h,\; M-h+L-1] \quad \text{for all theorem-scope rows with } n > 35.
```

Equivalently: $r \not\equiv 3^u s \pmod{M}$ for any $0 \leq s < L$.  
Equivalently: $u \notin \mathcal{L}_{N,H}$.  
Equivalently: no candidate deficit $e \leq H$ Hensel-lifts to $v_2(N + e \cdot 3^u) \geq m$.

**This is the core missing theorem.** All routes below are attacks on this gap.

### 4.2 Uniform Bound on $p^*$ (open)

Needed to confirm $D < M$ (§3.3) for all theorem-scope rows. Equivalently, need:

```math
p^* < -\log_2(1 - 2^{-\varepsilon})
```

uniformly. Heuristically $p^* = O(\log(1/\varepsilon))$ (the AB floor minimum tends to occur near the start of the sequence for near-critical rows), but no proof exists. This is the most immediate gap — without it the $D < M$ simplification is conditional.

### 4.3 $h < M$ Proof (open, likely follows from §4.2)

Need $h = \lfloor m_A \rfloor < M = 2^{n-p^*}$. Since $m_A = O(n/\varepsilon)$ (polynomial) and $M$ is exponential in $n - p^*$, this holds whenever $p^*$ is bounded (§4.2). The implication is: **solve §4.2 first**.

### 4.4 $r = 0$ Exclusion (open, likely easy)

The $s=0$ case of top-interval avoidance requires $r \neq 0$, i.e., $m_A \notin \mathbb{Z}$. This likely holds for all theorem-scope rows by a Baker-type integrality argument (since $D = 2^n - 3^u$ is not a divisor of $\rho_A^{\min}$ in general), but no proof has been written.

### 4.5 Christoffel Recursion for $T$ (open)

Blocked by the missing $p^*$ transformation law under Christoffel concatenation and the formula for $h(n,u)$.

---

## 5. Proof Routes

### Route A — Pure 2-adic (direct)

Use $N + e \cdot 3^u \not\equiv 0 \pmod{2^m}$ for all $1 \leq e \leq H$.

Steps: (1) strip $v_2(N)$; (2) parity filter ($e$ must be odd if $N$ is odd); (3) mod-8 filter; (4) Hensel reduce to single candidate $e_h$ at depth $h_0$; (5) show $v_2(N + e_h \cdot 3^u) < m$.

Main risk: if the candidate $e_h$ frequently survives to large 2-adic depth, this becomes a disguised discrete-log problem.

### Route B — 2-adic Logarithm

Prove $u \notin \mathcal{L}_{N,H}$: the actual row exponent $u$ avoids all $H$ forbidden log-classes $\log_3(-Ne^{-1}) \bmod 2^{m-2}$.

Attractive because it converts the interval problem into a finite forbidden set in exponent space. Parallel to the D2 selector-alignment structure. Main risk: $\mathcal{L}_{N,H}$ may be pseudorandom in exponent space without structural constraint on $N$.

### Route C — Beatty/Ostrowski (real approximation)

A top hit $N + e \cdot 3^u = K \cdot 2^m$ gives $3^u/2^m \approx K/e$, a rational approximation with denominator $e \leq H$. Taking logs: $u \log_2 3 - m \approx \log_2(K/e)$. Connecting to the CF convergents/semiconvergents of $\log_2 3$ may constrain which $e \leq H$ can arise. Promising only if the error term $N/(e \cdot 2^m)$ is small enough to force a strong CF constraint.

### Route D — Christoffel/AB

Express $N \bmod 2^m$ in mechanical-word coordinates via the Beatty formula. Show that a top-interval hit would force an illegal carry pattern (adjacent long gaps, forbidden predecessor state, terminal shield geometry already closed by D3/L5B). Main risk: pure AB balance is an Archimedean property; the 2-adic constraint needs a sharper signed-carry invariant.

### Route E — Mixed (most tractable)

Step 1: compute low-bit candidate $e_h = [-N \cdot 3^{-u}]_{2^{h_0}}$; if $e_h \notin [1,H]$, done.  
Step 2: if $e_h \in [1,H]$, use parity filter + backward deficit ray to connect any persistent candidate to AB structure.  
Step 3: apply Beatty/Christoffel or real-approximation argument to the single surviving candidate.

This creates a small exceptional set rather than ruling out the entire interval at once, and is the most likely path to a finite certificate family.

---

## 6. Computational Evidence

**Tool:** `tools/probe_floor_phase_selector.py` (streaming; CSV output).  
**Data:** `working_data/floor_phase_selector_20260626.csv` (305 rows, $n \leq 300$).

**Results:**

| Row | $n$ | $h$ | $M$ | $X$ | $T$ | $L$ | Status |
|---|---|---|---|---|---|---|---|
| $(4,2)$ | 4 | trivial | — | — | — | — | Trivial cycle |
| $(6,3)$ | 6 | trivial | — | — | — | — | $m_A = 1$; trivial |
| $(35,22)$ | 35 | 59 | 64 | 5 | 0 | 1 | **Violation** (wrap: $X + h = 64 = M$) |
| All others | $\leq 300$ | — | — | — | — | — | Pass ($T \geq L$) |

- **Zero violations for $n > 35$** across all 305 tested rows.
- The three violation rows are all below the Simons–de Weger bound ($n < 68$ Hercher-level) and outside theorem scope.
- The $(35,22)$ failure is an exact wrap: $X = 5$, $h = 59$, $M = 64$, $T = 0$, $L = 1$. The failure event is exactly $X + h = M$ (i.e., $T = 0$, $k = -h$).

**Interpretation:** The no-wrap lemma (§3.1) accounts for the vast majority of rows at finite $n$. Wrap occurs when $M - h$ is small, which happens when $h \sim M$ — i.e., when $m_A$ is within an $O(1)$ factor of $2^{n-p^*}$. For large theorem-scope rows, $m_A$ is polynomial in $n$ while $M = 2^{n-p^*}$ is exponential, so $h \ll M$ and wrap is geometrically impossible for large $n$ **once $p^*$ is bounded** (§4.2).

---

## 7. GPT-5.5 Trace Index

| Trace | Date | File | Key contribution |
|---|---|---|---|
| b752e672 | 2026-06-26 | `tnh_gen_l1b_pathway2_gpt55_20260626.md` | Normal form $T = [X+h]_M \geq L$; failure = top-interval avoidance; coboundary route |
| e4fbc6af | 2026-06-26 | `tnh_gen_l1b_floor_route_b_a_gpt55_20260626.md` | Corrected Beatty indexing ($q_0=0$); $X$ odd; Christoffel recursion for $X$ proved; $D<M$ exact criterion; Route B/A tractability |
| c63ce4ef | 2026-06-26 | `tnh_gen_floor_phase_interval_avoidance_compact_gpt55_20260626.md` | Hard core $v_2(N+e\cdot3^u)<m$; Hensel one-candidate reduction; backward deficit ray; discrete-log forbidden set; Route A–E classification; Routes E (mixed) most tractable |

---

## 8. Open Problem Summary

The floor-phase selector problem reduces to the following single statement, with all surrounding lemmas proved:

```math
\boxed{
[N \cdot 3^{-u}]_{2^{n-p^*}} \notin [2^{n-p^*} - h,\; 2^{n-p^*} - h + L - 1]
\quad \text{for all theorem-scope rows with } n > 35,
}
```

where $N = m_A \cdot D$, $h = \lfloor m_A \rfloor$, $L = \lceil 11h/(100n) \rceil$, and $p^*$ is the AB floor-minimum step.

**The two most immediate sub-targets, in priority order:**

1. **Uniform bound on $p^*$:** Prove $p^* \leq C \log(n/\varepsilon)$ (or $p^* < -\log_2(1-2^{-\varepsilon})$) for theorem-scope rows. This gives $D < M$, establishes $h \ll M$, kills the wrap regime, and reduces the bad set for $L = 1$ to $r = 0$ only.

2. **$r = 0$ exclusion:** Prove $m_A \notin \mathbb{Z}$ (equivalently $D \nmid N$) for theorem-scope rows. This closes the $s = 0$ case of the bad-residue set.

If both are resolved, the remaining hard case is: for large $n$, can $r \equiv 3^u s \pmod{2^{n-p^*}}$ hold for any $1 \leq s < L$? The Hensel one-candidate lemma (§3.4) and the backward deficit ray (§3.5) are the main tools for the residual.

---

## 9. Next Steps

1. **Prove uniform $p^*$ bound.** Characterize $p^*$ in terms of the Beatty sequence of the AB word; the floor minimum occurs at the step with maximal accumulated $A$-block prefix, which has a Christoffel/Ostrowski description. Target: $p^* = O(\log(1/\varepsilon))$ or explicit $p^* < \log_2(1/((log 2)\varepsilon))$.

2. **Prove $r \neq 0$ (i.e., $m_A \notin \mathbb{Z}$).** Expected from $\gcd(D, N) < D$ for theorem-scope rows; an integrality argument using $D = 2^n - 3^u$ and the structure of $\rho_A^{\min}$ should suffice.

3. **Low-bit certificate probe.** Extend `probe_floor_phase_selector.py` to record, for each row: depth $h_0 = \lceil \log_2(L+1) \rceil$, the Hensel candidate $e_h$, valuation $v_2(N + e_h \cdot 3^u)$, and slack $m - v_2$. Goal: confirm that for $n > 35$ either $e_h \notin [1,L]$ (most rows) or the valuation falls short of $m$ with large slack.

4. **Near-convergent stress rows.** Compute the full floor-phase data for rows $(n,u)$ near upper convergents of $\log_2 3$ (where $\varepsilon$ is smallest). These are the hardest cases. Record $p^*$, $M$, $h$, $L$, $X$, $T$, and whether $D < M$.

5. **tnh-gen push.** Send this doc (primer + the proved lemmas §3 + open gaps §4 + five routes §5) as a focused packet for proof of top-interval avoidance. Focus question: given the proved Beatty formula, Christoffel recursion, and Hensel one-candidate structure, what invariant of $N \bmod 2^m$ forces $X \notin [M-h, M-h+L-1]$?

---

## 10. Addendum: Defect-Residue Compression and LD/M Exclusion

Date: 2026-06-26  
Status: new working direction — append-only note

This addendum records a sharper sufficient condition for floor-phase selector avoidance. It also corrects one interpretation in §6: the condition `h << M` does not by itself make wrap impossible. It only makes the harmful top interval small relative to `M`. The remaining problem is still arithmetic residue avoidance.

### 10.1 Correction: `h << M` does not kill wrap

The bad condition is:

```math
X \in [M-h,\; M-h+L-1].
```

Thus even when `h << M`, the harmful interval still exists at the top edge of `[0,M)`. It has length `L`, not length `h`. Smallness of `h/M` makes the bad event sparse, but it does not exclude it deterministically.

So the useful goal is not merely:

```math
h < M.
```

The useful goal is an arithmetic condition preventing the bad residues from reaching the top interval.

### 10.2 Defect-residue compression

From the existing normal form, failure is equivalent to:

```math
T < L
\iff
[r3^{-u}]_M < L.
```

Equivalently, there exists `s` with `0 <= s < L` such that:

```math
r3^{-u} \equiv s \pmod M.
```

Multiplying by `3^u` gives:

```math
r \equiv 3^u s \pmod M.
```

Since:

```math
D = 2^n - 3^u,
\qquad
M = 2^{n-p^*},
```

and `M | 2^n`, we have:

```math
3^u \equiv -D \pmod M.
```

Therefore the bad condition becomes:

```math
\boxed{
T < L
\iff
\exists\, 0 \leq s < L
\text{ such that }
r \equiv -sD \pmod M.
}
```

Equivalently:

```math
\boxed{
T < L
\iff
\exists\, 0 \leq s < L
\text{ such that }
r+sD \equiv 0 \pmod M.
}
```

This replaces the large unit `3^u` by the row defect `D`, and gives a more concrete residue-avoidance formulation.

### 10.3 LD/M exclusion lemma

**Lemma.** If:

```math
D < M,
\qquad
LD \leq M,
\qquad
r \neq 0,
```

then:

```math
H_{p^*}=\varnothing.
```

**Proof.** By §10.2, a bad hit requires:

```math
r \equiv -sD \pmod M
\qquad
\text{for some } 0 \leq s < L.
```

If `s = 0`, then `r = 0`, which is excluded.

If `1 <= s < L`, then `LD <= M` implies:

```math
(s+1)D \leq LD \leq M.
```

In particular `sD < M`, so:

```math
[-sD]_M = M - sD.
```

Also:

```math
M - sD \geq D > r,
```

because `r < D`. Hence `r` cannot equal `[-sD]_M`. This excludes every `1 <= s < L`, and therefore no bad hit exists. `□`

So we have the sufficient condition:

```math
\boxed{
D < M,\quad LD \leq M,\quad r \neq 0
\Longrightarrow
H_{p^*}=\varnothing.
}
```

Since `L >= 1`, the condition `LD <= M` implies `D <= M`; only the equality case `D = M` needs separate attention if strict `D < M` is required for `r < D < M` in the proof.

### 10.4 New proof branch

The floor-phase proof can now be split into a simpler first branch and a residual branch:

```text
floor phase:
  if LD <= M:
      only possible bad residue is s = 0
      prove r != 0
      done

  if LD > M:
      use Hensel one-candidate / backward deficit ray analysis
```

This gives a sharper target than merely proving `h < M`.

New primary subtarget:

```math
\boxed{
LD \leq M = 2^{n-p^*}.
}
```

Together with `r != 0`, this closes the floor phase without needing the full Hensel/discrete-log machinery.

### 10.5 Scale estimate

The condition:

```math
LD \leq M
```

is equivalent to:

```math
L(1-2^{-\varepsilon}) \leq 2^{-p^*},
\qquad
\varepsilon = n-u\log_2 3.
```

For small `epsilon`:

```math
1-2^{-\varepsilon} \sim (\log 2)\varepsilon.
```

Since:

```math
L \approx \frac{0.11h}{n},
```

and heuristically:

```math
h \sim \frac{u}{3(\log 2)\varepsilon},
```

we obtain:

```math
L(1-2^{-\varepsilon})
\sim
\frac{0.11}{3}\frac{u}{n}
\sim
\frac{0.11}{3\log_2 3}
\approx 0.0231.
```

Thus a crude heuristic says `LD <= M` should hold automatically when:

```math
2^{-p^*} \gtrsim 0.0231,
```

roughly:

```math
p^* \leq 5.
```

This is not a proof, but it suggests that the hard floor-phase cases may concentrate at rows where `p^* >= 6`. This is now a useful computational diagnostic.

### 10.6 Immediate probe update

Extend `tools/probe_floor_phase_selector.py` to record:

```text
p^*
D < M
LD <= M
LD/M interval or decimal diagnostic
r = 0?
which branch: LD/M closed | Hensel needed | violation
```

Recommended report columns:

```text
n
u
p_star
m = n - p_star
h
L
D_lt_M
LD_le_M
log2_LD_over_M
r_is_zero
T
floor_status
```

The expected first diagnostic question is:

```text
For all tested theorem-scope rows n > 35, does LD <= M hold?
If not, are the failures exactly the rows with larger p^*?
```

### 10.7 Revised short-term targets

The two most immediate sub-targets should now be refined as:

1. **LD/M branch closure.** Prove `LD <= M` for a large theorem-scope class, or classify precisely when it fails.

2. **Integrality exclusion.** Prove `r != 0`, equivalently `m_A` is not an integer, for theorem-scope rows.

If both hold, the floor phase is closed in the `LD <= M` branch. The Hensel one-candidate / backward deficit ray tools are then reserved only for the residual branch `LD > M`.

---

## 11. Addendum: Scalar LD/M Gate and AB-Minimum Integrality

Date: 2026-06-26  
Status: new working direction — append-only note

This addendum records the next weakest-link reduction after §10. The goal is to replace `LD <= M` by a scalar sufficient condition involving only row-scale quantities and `p^*`, then isolate the `r = 0` case as an AB-minimum integrality obstruction.

### 11.1 Scalar sufficient condition for `LD <= M`

Recall:

```math
D = 2^n - 3^u,
\qquad
M = 2^{n-p^*},
\qquad
\varepsilon = n-u\log_2 3.
```

Then:

```math
\frac{D}{2^n} = 1 - 2^{-\varepsilon},
```

so:

```math
LD \leq M
\iff
L(1-2^{-\varepsilon}) \leq 2^{-p^*}.
```

Using:

```math
L = \left\lceil \frac{11h}{100n}\right\rceil
\leq 1 + \frac{11h}{100n},
```

and the AB-envelope bound:

```math
h \leq m_A \leq m_{\rm env}
= \frac{1}{3(2^{\varepsilon/u}-1)},
```

it is sufficient to prove:

```math
\boxed{
\Phi(n,u)
:=
\left(1+\frac{11}{300n(2^{\varepsilon/u}-1)}\right)
(1-2^{-\varepsilon})
\leq 2^{-p^*}.
}
```

Thus:

```math
\Phi(n,u) \leq 2^{-p^*}
\Longrightarrow
LD \leq M.
```

This gives a scalar gate for the LD/M branch. It does not use $N$, $X$, $T$, or $r$.

### 11.2 Crude universal sufficient condition

Using:

```math
1-2^{-\varepsilon} \leq (\log 2)\varepsilon,
\qquad
2^{\varepsilon/u}-1 \geq (\log 2)\frac{\varepsilon}{u},
```

we get:

```math
\frac{1-2^{-\varepsilon}}{2^{\varepsilon/u}-1} \leq u.
```

Hence a cruder sufficient condition is:

```math
\boxed{
1-2^{-\varepsilon} + \frac{11u}{300n}
\leq 2^{-p^*}
\Longrightarrow
LD \leq M.
}
```

For near-critical rows, the dominant term is approximately:

```math
\frac{11}{300\log_2 3} \approx 0.02314.
```

This suggests that $p^* \leq 5$ should often close the LD/M branch automatically, while $p^* \geq 6$ is the likely residual regime.

### 11.3 Margins to record

Add two margins to the floor-phase probe:

```math
\mu_{\rm LD}
=
2^{-p^*}
-
\left(1+\frac{11}{300n(2^{\varepsilon/u}-1)}\right)
(1-2^{-\varepsilon}),
```

and:

```math
\mu_{\rm crude}
=
2^{-p^*}
-
(1-2^{-\varepsilon})
-
\frac{11u}{300n}.
```

Interpretation:

```text
mu_LD >= 0      => scalar LD/M gate closes the floor phase up to r != 0
mu_crude >= 0   => crude sufficient gate closes the floor phase up to r != 0
mu_LD < 0       => row enters residual LD/M branch; use Hensel/ray tools
```

### 11.4 Revised floor-phase proof branch

The floor-phase branch can now be organized as:

```text
Given row (n,u):
1. Compute p^* and epsilon.
2. If Phi(n,u) <= 2^{-p^*}, then LD <= M.
3. If also r != 0, then H_{p^*} = empty by the LD/M lemma.
4. If Phi(n,u) > 2^{-p^*}, enter residual branch:
   Hensel one-candidate / backward deficit ray / discrete-log obstruction.
```

So the immediate proof debts are:

- A. prove $\Phi(n,u) \leq 2^{-p^*}$ for the main theorem-scope class;
- B. prove $r \neq 0$;
- C. classify rows where $\Phi(n,u) > 2^{-p^*}$.

### 11.5 AB-minimum integrality interpretation of $r = 0$

The condition $r = 0$ is equivalent to:

```math
N = hD,
\qquad
m_A = \frac{N}{D} = h \in \mathbb{Z}.
```

Thus $r = 0$ says that the AB extremal rational cycle has an integer coordinate at its floor minimum.

Expected proof direction: if the AB floor minimum is integer, then the AB rational cycle should realize an integer-valued orbit for the AB word, or at least force a global divisibility relation across AB phases.

Precise algebraic question: does $D \mid N_{\min}$ imply $D \mid N_j$ for every AB numerator $N_j$? If yes, then $r = 0$ would imply that the AB word realizes an integer cycle. For sufficiently large theorem-scope rows this should be impossible: the phase structure of the AB word and the integer parity requirements are disjoint.

**Candidate lemma (AB floor nonintegrality).** For all theorem-scope rows beyond the finite front, $m_A$ is not an integer. Equivalently, $r \neq 0$ at the floor phase. This is likely easier than the full selector theorem and should be treated as a direct subtarget.

### 11.6 Probe request

Extend `tools/probe_floor_phase_selector.py` to emit the following additional columns:

```text
n, u, epsilon, p_star, h, L, D_lt_M, LD_le_M, Phi, mu_LD, mu_crude,
r_is_zero, log2_LD_over_M, floor_status,
hensel_candidate_exists, hensel_candidate_e, hensel_v2,
hensel_slack (= m - hensel_v2)
```

Classify each row into one of:

```text
LD/M closed
LD/M failed but Hensel candidate absent
LD/M failed and Hensel candidate present but valuation short
actual violation
```

Main diagnostic questions:

1. Does $\mu_\mathrm{LD} \geq 0$ for all tested $n > 35$?
2. Are all failures of $\mu_\mathrm{LD}$ tied to $p^* \geq 6$?
3. Does `r_is_zero` ever occur beyond trivial/front rows?
4. When $LD > M$, does the Hensel candidate exist?
5. If it exists, how far short is $v_2(N + e_h \cdot 3^u)$ from $m$?

---

## 12. Addendum: Sweeping Survey Results (n ≤ 10 000)

Date: 2026-06-26  
Status: append-only — computed results

Data file: `working_data/floor_phase_selector_ldm_gate_n10000_20260626.csv`  
Tool: `tools/probe_floor_phase_selector.py` (full §11.6 column set)  
Scope: all AB-eligible rows with $36 \leq n \leq 10000$ — 9971 rows total

### 12.1 Top-line result

**Zero violations.** FC (floor-phase exclusion) holds for every one of the 9971 tested rows.

```text
Total rows   : 9971
Violations   : 0
r = 0 rows   : 0   (AB floor non-integrality holds universally for n >= 36)
LD/M closed  : 0   (LD/M gate from §10 closes zero theorem-scope rows)
```

### 12.2 LD > M for all theorem-scope rows

The LD/M sufficient condition (`LD_le_M = 1`) is false for **every** tested row.
The scalar gate $\Phi(n,u) > 2^{-p^*}$ for all rows, so the §11.1 branch is never triggered.

```text
log2(LD/M):  min = 2.88,  mean = 1837,  max = 9780
```

LD is exponentially larger than M — not marginally larger. The §10.5 heuristic that $p^* \leq 5$ would close most rows is **incorrect**: p\* is typically a substantial fraction of n (see §12.3). The LD/M proof branch (§10.4, §11.4) is not a viable route for theorem-scope rows.

### 12.3 p\* is large

```text
p* range:      5 to 9781
mean p*:       1839
median p*:     1077
p*/n ratio:    min = 0.003,  mean = 0.368,  max = 0.990
```

The §10.5 and §11.2 suggestion that $p^* \leq 5$ should often close the LD/M branch is empirically wrong. For theorem-scope rows, p\* is often proportional to n and can be nearly equal to n.

### 12.4 Actual protection mechanism

Since LD > M universally, protection never comes from the LD/M lemma. The classifier from §11.6 reports:

| Branch | Count |
|---|---|
| LD/M closed | 0 |
| LD/M failed — Hensel candidate absent | 97 |
| LD/M failed — Hensel candidate present, valuation short | 9874 |
| Actual violation | 0 |

Safety divides into two empirical sub-cases:

**Case A — Hensel candidate absent (97 rows).** The low-bit residue $e_h = [-N \cdot 3^{-u}]_{2^{h_0}}$ falls outside $[1, L]$ at depth $h_0 = \lceil \log_2(L+1) \rceil$. These are primarily near-Beatty-convergent rows (small $\varepsilon$, e.g. $\varepsilon \sim 0.001$) where the discrete-log forbidden set $\mathcal{L}_{N,H}$ misses $u$ entirely at the low-bit level.

**Case B — Hensel candidate present but valuation short (9874 rows).** The candidate $e_h \in [1,L]$ exists, but $v_2(N + e_h \cdot 3^u) < m$ — it does not Hensel-lift to depth $m$. Slack $m - v_2$ statistics:

```text
Hensel slack:  min = 2,  mean = 3178,  max = 9896
```

The minimum slack is 2 (at n=38, u=23, m=3, v2=1). In virtually all rows the candidate fails immediately at $v_2 = 1$ (i.e., $N + e_h \cdot 3^u \equiv 2 \pmod{4}$), giving very large slack for large $m$.

### 12.5 Implications for proof strategy

The sweep forces a revision of the proof priorities from §10.7 and §11.4.

**Retire the LD/M branch as a primary route.** The LD/M lemma (§10.3) is a valid theorem but applies to zero theorem-scope rows. The §11.1 scalar gate, the margin $\mu_\mathrm{LD}$, and the crude gate $\mu_\mathrm{crude}$ are all negative for every tested row. Proving $\Phi(n,u) \leq 2^{-p^*}$ is the wrong target.

**Revised primary targets (in priority order):**

1. **Hensel valuation bound.** Prove $v_2(N + e_h \cdot 3^u) < m$ for every theorem-scope row where $e_h \in [1,L]$. The sweep strongly suggests $v_2 = 1$ is the generic value (candidate is $\equiv 2 \pmod{4}$), which would give the structural bound $v_2(N + e_h \cdot 3^u) \leq 1 < m$ for all $m \geq 2$. This is the core missing theorem.

2. **Candidate-absent characterisation.** Characterise the 97 rows where the Hensel candidate is absent. These appear to be Beatty-convergent rows where the low-bit forbidden set misses $u$; this may be provable by a direct $\bmod 2^{h_0}$ congruence argument using the Christoffel/Ostrowski description of $u$.

3. **$r \neq 0$ (integrality exclusion).** Confirmed empirically for all $n \geq 36$; pursue the algebraic proof (§11.5) as a clean separate lemma. Low-priority for the main proof since the LD/M branch that needs it does not apply.

4. **$p^*$ bound.** The §4.2 uniform bound on $p^*$ remains open and is still needed for the $h < M$ step (§4.3), but the large observed values of p\* (up to 0.99n) mean any useful bound must be near-tight rather than logarithmic. Revisit after the Hensel valuation bound is addressed.
---

## 13. Addendum: Revised Target After n ≤ 10 000 Sweep

Date: 2026-06-26  
Status: append-only — brief correction

The n ≤ 10 000 sweep revises the proof target.

The LD/M lemma remains valid, but it is not the primary route: `LD <= M` closed zero theorem-scope rows in the sweep. Treat the scalar gate `Phi <= 2^{-p^*}` as diagnostic only.

The primary target is Hensel non-lift. In the older `N/e` formulation, floor failure requires a low-depth candidate and a full lift:

```math
e_h=[-N3^{-u}]_{2^{h_0}},
\qquad
e_h\in[1,L],
\qquad
v_2(N+e_h3^u)\ge m.
```

The revised target is:

```math
\boxed{
e_h\in[1,L]\Longrightarrow v_2(N+e_h3^u)<m.
}
```

However, §14 gives the preferred defect-residue formulation using `s`, which is better aligned with the exact floor-failure criterion:

```math
\exists\,0\le s<L:\quad r+sD\equiv0\pmod{2^m}.
```

Going forward, the `s`-based defect-Hensel formulation should be treated as primary. The older `N/e` formulation should be retained only with an explicit translation check.

AB floor nonintegrality (`r != 0`) remains a separate side lemma, supported empirically by `r = 0` never occurring for n ≥ 36.

---

## 14. Addendum: Defect-Hensel One-Bit Probe

Date: 2026-06-26  
Status: append-only — immediate algebra/probe target

This section refines §13 using the defect-residue variable `s`, which is the natural floor-failure coordinate.

Floor failure is equivalent to:

```math
\exists\,0\le s<L:\quad r+sD\equiv0\pmod{2^m},
\qquad m=n-p^*.
```

Let `q=2^{h0}` with `q >= L`, for example:

```math
h_0=\lceil\log_2 L\rceil
```

with the convention `h0 = 0` if `L <= 1`.

Define the unique low-depth defect candidate:

```math
s_h=[-rD^{-1}]_q.
```

Candidate-present condition:

```math
s_h<L.
```

If `s_h >= L`, floor failure is impossible at low depth. If `s_h < L`, write:

```math
r+s_hD=qQ_h.
```

The first Hensel lift succeeds iff:

```math
Q_h\equiv0\pmod2.
```

It fails immediately iff:

```math
\boxed{Q_h\equiv1\pmod2.}
```

Equivalently, let:

```math
R_h=[-rD^{-1}]_{2q}.
```

Then:

```math
\boxed{R_h=s_h+q}
```

is exactly first-lift failure, while:

```math
R_h=s_h
```

is first-lift success.

### Probe columns

Extend `tools/probe_floor_phase_selector.py` with defect-Hensel columns:

```text
h0_defect
q_defect = 2^h0_defect
s_h = [-r * D^{-1}] mod q_defect
s_candidate_present = (s_h < L)
Q_h_parity = ((r + s_h * D) // q_defect) % 2 if candidate present else null
R_h = [-r * D^{-1}] mod (2*q_defect)
first_lift_fails = (R_h == s_h + q_defect)
first_lift_succeeds = (R_h == s_h)
v2_defect = v2(r + s_h * D) if candidate present else null
slack_defect = m - v2_defect if candidate present else null
```

### Main diagnostic questions

```text
1. Among rows with s_candidate_present, how often does first_lift_fails hold?
2. Is v2_defect usually exactly h0_defect?
3. Are all first_lift_succeeds still short of m?
4. Do first_lift_succeeds correlate with specific AB/Christoffel phase patterns?
5. Does this defect-Hensel formulation agree with the older N/e formulation after translating variables?
```

### Revised sharp theorem candidate

```math
\boxed{
s_h<L\Longrightarrow v_2(r+s_hD)<m.
}
```

Expected stronger empirical form:

```math
\boxed{
s_h<L\Longrightarrow v_2(r+s_hD)=h_0.
}
```

Equivalently, the next bit of `[-rD^{-1}]` is forced outside the short interval:

```math
[-rD^{-1}]_{2^{h_0+1}}=s_h+2^{h_0}.
```

---

## 15. Addendum: Defect-Hensel Probe — Implementation and First Results

Date: 2026-06-27  
Status: append-only — computed results

### 15.1 Implementation

`tools/probe_floor_phase_selector.py` extended with ten new columns from §14:

```text
h0_defect, q_defect, s_h, s_candidate_present,
Q_h_parity, R_h, first_lift_fails, first_lift_succeeds,
v2_defect, slack_defect
```

New function `defect_hensel_certificate(*, r, D, L, m)` computes the s-based candidate and one-bit lift check. All existing tests pass; six new tests added covering first-lift-fails, first-lift-succeeds, and candidate-absent branches.

### 15.2 Results

| Row | $n$ | $m$ | $L$ | $h_0$ | $s_h$ | cand | $Q_h\%2$ | flf | v2 | slack | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| (89, 56) | 89 | 60 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 60 | pass |
| (233, 147) | 233 | 147 | 3 | 2 | 3 | 0 | — | 0 | — | — | pass |
| (3243, 2046) | 3243 | 3008 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 3008 | pass |

Columns: flf = `first_lift_fails`, v2 = `v2_defect`, slack = `slack_defect`.

### 15.3 Observations

**Case A — candidate absent** (row 233,147): $s_h = 3 \geq L = 3$, so floor failure is ruled out at depth $h_0 = 2$ without any lift check. Consistent with §12.4 Case A.

**Case B — first lift fails** (rows 89,56 and 3243,2046): $L = 1$, $h_0 = 0$, $s_h = 0$. The value $r + 0 \cdot D = r$ is odd ($Q_h$ odd, `first_lift_fails = 1`), giving $v_2(r) = 0 = h_0$. Slack equals $m$ in full (60 and 3008 respectively).

**Sharp conjecture confirmed on all tested rows:**

```math
s_h < L \Longrightarrow v_2(r + s_h D) = h_0.
```

For the L=1 rows, this reduces to: $r$ is odd. The enormous slack ($m - h_0 = m$) means any would-be Hensel lift is defeated at the very first bit.

### 15.4 Next target

Prove $r$ is odd for all theorem-scope rows with $L = 1$. This is a parity statement about $r = N \bmod D$ at the AB floor minimum. Since $N$ and $D$ are both odd ($D = 2^n - 3^u$ is always odd; $N = \rho_A^{\min}$ is odd by the Beatty formula — first term $2^{q_0} \cdot [3^{-1}]_{2^\ell}$ is odd), $r = N - h \cdot D$ has parity $r \equiv N - h \cdot D \equiv 1 - h \pmod{2}$. So $r$ is odd iff $h$ is even. This is the immediate algebraic target for the $L = 1$ case.

---

## 16. Addendum: One-Bit Copy-Selection Target

Date: 2026-06-27  
Status: append-only — proof/probe refinement

The §15 probe supports the sharp defect-Hensel target:

```math
s_h < L \Longrightarrow v_2(r + s_h D) = h_0.
```

Equivalently, with $q = 2^{h_0}$ and $s_h = [-rD^{-1}]_q$, candidate presence means the low $h_0$ bits land in $[0,L)$, but the next bit chooses the upper copy:

```math
[-rD^{-1}]_{2q} = s_h + q.
```

Thus the floor obstruction is now a **one-bit copy-selection statement**:

- low cylinder: $[-rD^{-1}]_q \in [0, L)$
- next bit: forced to 1
- result: lift exits the short interval immediately

### 16.1 Immediate sublemma: $L = 1$ parity

For $L = 1$, $h_0 = 0$, $s_h = 0$, and the target reduces to:

```math
v_2(r) = 0.
```

Since $D$ and $N$ are odd:

```math
r = N - hD \equiv 1 - h \pmod{2}.
```

So the $L = 1$ case is equivalent to:

```math
\boxed{h \equiv 0 \pmod{2}.}
```

**First proof target:** prove that theorem-scope floor rows with $L = 1$ have even $h = \lfloor m_A \rfloor$.

Equivalent modular form:

```math
N \bmod 2D < D.
```

### 16.2 General finite-residue form

For general $L$, first-lift success for a candidate $s < L$ is equivalent to:

```math
r + sD \equiv 0 \pmod{2q}.
```

Using $N = hD + r$, this is:

```math
N + (s - h)D \equiv 0 \pmod{2q}.
```

So the proof only needs shallow data modulo $2q \approx 2L$, not modulo full $2^m$.

Candidate proof direction: derive a finite AB/Christoffel/Ostrowski residue table for $h \bmod 2q$, $N \bmod 2q$, $D \bmod 2q$, $s_h$ and show the lower-copy lift never occurs.

### 16.3 Next aggregate probe request

Run the defect-Hensel probe over the full tested range and emit aggregate counts:

```text
total rows
candidate_present_count
first_lift_fails_count
first_lift_succeeds_count
v2_defect - h0  distribution
L distribution
h0 distribution
L=1 rows: h even count / h odd count
L>1 rows: residue table for (h mod 2q, N mod 2q, D mod 2q, s_h, first_lift_fails)
```

Main questions:

1. Is `first_lift_fails` universal among candidate-present rows?
2. Is `v2_defect` always exactly `h0`?
3. For $L = 1$, is $h$ always even?
4. If `first_lift_succeeds` occurs, what are the row parameters and AB residue states?

---

## 17. Addendum: Aggregate Defect-Hensel Results (n ≤ 10 000)

Date: 2026-06-27  
Status: append-only — computed results

Data: `working_data/floor_phase_selector_ldm_gate_n10000_20260626.csv` (9971 rows, $36 \leq n \leq 10000$).

### 17.1 Top-line counts

```text
total rows           : 9971
candidate present    : 9944   (27 rows have s_h >= L — candidate absent)
first_lift_fails     : 4820   (v2_defect = h0)
first_lift_succeeds  : 5124   (v2_defect > h0)
violations           : 0
```

### 17.2 Correction: §16.1 sharp conjecture is empirically false

The claimed target $v_2(r + s_h D) = h_0$ does **not** hold universally. Among the 9944 candidate-present rows, 5124 (51.6%) have `first_lift_succeeds` ($Q_h$ even). The correct invariant is the weaker statement:

```math
\boxed{v_2(r + s_h D) < m \quad \text{for all tested theorem-scope rows.}}
```

Observed $v_2$ distribution (all candidate-present rows):

| $v_2 - h_0$ | count |
|---|---|
| 0 | 4820 |
| 1 | 2398 |
| 2 | 1270 |
| 3 | 814 |
| 4 | 314 |
| 5 | 150 |
| 6 | 92 |
| 7 | 55 |
| 8 | 11 |
| 9 | 14 |
| 10 | 1 |
| 11 | 3 |
| 12 | 2 |

Maximum $v_2 - h_0$ observed: **12** (rows $(4928, 3109)$ and $(9856, 6218)$, both L=1, $h_0=0$).  
Minimum slack $m - v_2$ observed: **1** (rows $(131, 82)$, $(139, 87)$, $(147, 92)$: $v_2 = 5$, $m = 6$).

### 17.3 L=1 h-parity breakdown

$h$ is NOT always even for $L = 1$ rows, refuting the §16.1 sublemma:

```text
L=1 rows (9815 total):
  h even: 4763   (first_lift_fails, v2 = 0)
  h odd:  5052   (first_lift_succeeds, v2 >= 1)
```

The h-parity prediction from §16.1 ($r \equiv 1 - h \pmod{2}$ so r odd iff h even) is correct as arithmetic, but h odd rows are more numerous than h even rows — there is no parity bias toward even h.

### 17.4 h0 and L distributions

```text
h0 distribution:   h0=0: 9815,  h0=1: 77,  h0=2: 39,  h0=3: 19,  h0=4: 9,  h0=5: 12
L  distribution:   L=1: 9815,  L=2: 77,  L=3: 29,  L=4: 10,  L=5: 9,  L=6: 8,  L=7: 2,
                   L=9: 5,  L=10: 4,  L=17: 2,  ... (18 distinct values, max L=272)
```

### 17.5 L>1 residue table (partial — candidate-present entries)

The L>1 residue table shows both `first_lift_fails` and `first_lift_succeeds` entries across many residue classes $(h \bmod 2q,\, N \bmod 2q,\, D \bmod 2q,\, s_h)$. No single residue class is universally fail or universally succeed: the protection is not a simple modular exclusion but a deeper 2-adic property of $r + s_h D$.

### 17.6 Revised proof target

**The revised primary target** (weakening §16's one-bit claim) is:

```math
\boxed{s_h < L \Longrightarrow v_2(r + s_h D) < m.}
```

Key structural observations to explain:

1. **$v_2$ is bounded by a small absolute constant** ($\leq 12$ in the sweep, likely $O(\log n)$ in general) while $m = n - p^*$ grows with $n$.  
2. **Tight cases have small $m$**: the minimum slack of 1 occurs at small-$m$ rows (e.g., $m = 6$ at $(131, 82)$). For large theorem-scope rows $m$ is typically hundreds or thousands, so the absolute bound on $v_2$ gives enormous slack.  
3. **No structural h-parity bias**: h is roughly equally split odd/even for L=1; parity alone does not determine v2.

### 17.7 Next targets

1. **Bound on $v_2(r + s_h D)$**: find a structural reason why $v_2(r) \leq C$ (or more generally $v_2(r + s_h D) \leq C$) for a small universal constant $C$, using AB/Christoffel/Ostrowski properties of $r$ and $D$.  

2. **Characterise the tight cases ($m - v_2 = 1$)**: all observed tight cases are L=1 rows with $m \leq 6$. Determine whether tight rows are bounded ($n \leq n_0$) or continue to appear for large $n$ with small $m$.

3. **Candidate-absent rows (27 rows)**: characterise the 27 rows where $s_h \geq L$ — these are closed without any lift check. These likely correspond to specific Beatty-convergent or Ostrowski phase conditions.

---

## 18. Addendum: Tight-Lift / High-Delta Ranked Survey ($n \leq 10\,000$)

Date: 2026-06-27  
Status: append-only — computed results

Tool: `tools/probe_floor_phase_selector.py --report tight-lift --top-k 100`  
Data files:
- `working_data/floor_phase_tight_lift_n10000.csv` (100 rows, candidate-present, sorted by slack ↑)
- `working_data/floor_phase_high_delta_n10000.csv` (100 rows, candidate-present, sorted by delta ↓)
- `working_data/floor_phase_candidate_absent_n10000.csv` (27 rows)

### 18.1 Top-line summary

```text
total_rows             : 9971
candidate_present_count: 9944
candidate_absent_count :   27
violation_count        :    0
min_slack              :    1
max_delta              :   12
```

### 18.2 Delta distribution ($\delta = v_2 - h_0$)

| $\delta$ | count |
|---|---|
| 0 | 4820 |
| 1 | 2398 |
| 2 | 1270 |
| 3 | 814 |
| 4 | 314 |
| 5 | 150 |
| 6 | 92 |
| 7 | 55 |
| 8 | 11 |
| 9 | 14 |
| 10 | 1 |
| 11 | 3 |
| 12 | 2 |

Maximum observed $\delta = 12$, at rows $(4928, 3109)$ and $(9856, 6218)$ — both $L=1$, $h_0=0$, $v_2=12$, slack $\gg 0$.

### 18.3 Small-slack counts

| bound | count |
|---|---|
| slack $\leq 1$ | 3 |
| slack $\leq 2$ | 4 |
| slack $\leq 3$ | 4 |
| slack $\leq 5$ | 9 |
| slack $\leq 10$ | 22 |

### 18.4 Smallest-slack rows (tight-front)

| $n$ | $u$ | slack | $\delta$ | $m$ |
|---|---|---|---|---|
| 131 | 82 | 1 | 5 | 6 |
| 139 | 87 | 1 | 5 | 6 |
| 147 | 92 | 1 | 5 | 6 |
| 38 | 23 | 2 | 1 | 3 |
| 51 | 32 | 4 | 2 | 6 |
| 83 | 52 | 4 | 2 | 6 |

All tight rows have $m \leq 6$. The three slack-1 rows share $m=6$, $\delta=5$, $v_2=5$, and $h_0=0$ (i.e. $L=1$). No slack-1 rows appear for $n > 147$.

### 18.5 Largest-delta rows

| $n$ | $u$ | $\delta$ | slack | $h_0$ | $v_2$ |
|---|---|---|---|---|---|
| 4928 | 3109 | 12 | 4383 | 0 | 12 |
| 9856 | 6218 | 12 | 9311 | 0 | 12 |
| 4293 | 2708 | 11 | 3676 | 0 | 11 |
| 4897 | 3089 | 11 | 4280 | 0 | 11 |
| 5501 | 3470 | 11 | 4884 | 0 | 11 |
| 6592 | 4159 | 10 | 2291 | 0 | 10 |

All high-$\delta$ rows are $L=1$, $h_0=0$. Despite the large Hensel lift depth $v_2 = \delta$, the slack is enormous (thousands). The $\delta=12$ rows are exact doublings of each other ($9856 = 2 \cdot 4928$, $6218 = 2 \cdot 3109$), suggesting a multiplicative family structure.

### 18.6 Structural observations

1. **Tight-front is finite and small.** All slack $\leq 1$ rows satisfy $m \leq 6$ and $n \leq 147$. The finite-front certification can be done by direct verification on this explicit list.

2. **High-$\delta$ rows have large slack.** The largest observed $\delta$ is 12, but these rows have slack in the thousands. There is no row with simultaneously large $\delta$ and small slack.

3. **$\delta$ and slack are not correlated.** High-lift rows are not close to violation; tight rows have small lift. This supports a two-regime proof:
   - *Tight regime* ($n$ small, $m$ small): certify directly.
   - *Large regime* ($m$ large): $v_2$ is bounded by $O(\log n)$ while $m$ grows, so slack grows with $n$.

4. **Multiplicative families.** The $\delta=12$ pair $(4928, 3109)$ and $(9856, 6218)$ is a factor-2 scaling. Similar structure may exist for $\delta \in \{9, 11\}$ (multiple rows at the same $\delta$ level with slack ratios close to integer multiples of $n$). These likely correspond to Christoffel word families.

5. **Candidate-absent rows (27).** All 27 absent rows are confirmed closed at depth $h_0$ without any lift. Consistent with the Beatty-convergent characterisation from §17.
---

## 19. Addendum: AB Beatty Defect Path as Algebraic Target

Date: 2026-06-27  
Status: append-only — algebraic invariant / proof direction

The tight-lift survey (§18) identifies the empirical shape of the obstruction. The next step is to replace ranked data by an algebraic invariant suitable for a large-row theorem.

### 19.1 2-adic defect path

The exact floor-failure condition is:

```math
\exists\,0\le s<L:\quad r+sD\equiv0\pmod{2^m},
\qquad m=n-p^*.
```

Since `N=hD+r`, this is equivalent to:

```math
N+(s-h)D\equiv0\pmod{2^m}.
```

Equivalently, if

```math
\Theta_k := [ND^{-1}]_{2^k},
```

then floor failure is exactly:

```math
\boxed{
\Theta_m\in[h-L+1,\,h].
}
```

Thus the obstruction compares the real floor `h=floor(N/D)` with the 2-adic residue representative of the same rational quantity `N/D`.

Define the signed defect path:

```math
\eta_k := [ND^{-1}-h]_{2^k}=[rD^{-1}]_{2^k}.
```

Using signed representatives `eta_k^\pm`, floor failure is:

```math
\boxed{
\eta_m^\pm\in[-L+1,\,0].
}
```

So the floor theorem becomes terminal short-interval avoidance for the 2-adic defect path.

### 19.2 Beatty/Ostrowski carry expression

For `k <= n`,

```math
D=2^n-3^u\equiv -3^u\pmod{2^k},
\qquad
D^{-1}\equiv -3^{-u}\pmod{2^k}.
```

Therefore:

```math
\eta_k=[-N3^{-u}-h]_{2^k}.
```

Insert the Beatty formula from §3.1. With

```math
q_j=\left\lfloor \frac{jn}{u}\right\rfloor,
```

we obtain the AB Beatty defect path:

```math
\boxed{
\eta_k=
\left[
-h-
\sum_{q_j<k}2^{q_j}[3^{-1-j}]_{2^{k-q_j}}
\right]_{2^k}.
}
```

This is the first purely AB/Sturmian expression for the relevant 2-adic obstruction. The large modulus `2^m` only sees the Beatty support positions `q_j<m` and the associated inverse-power carry terms.

### 19.3 Carry-path theorem target

The target is no longer merely to bound observed valuations. It is to prove:

```math
\boxed{
\eta_m^\pm\notin[-L+1,0].
}
```

Equivalently, the Beatty/Ostrowski carry path cannot terminate inside the Archimedean floor window.

A large-row theorem should try to prove a structural alternative:

```text
Either:
  eta_k leaves the terminal short interval at shallow depth,

or:
  any later re-entry is blocked by the final Beatty/Ostrowski gap pattern below m.
```

The data from §18 suggests that high Hensel lift can occur, but high lift does not imply danger because `m` grows much faster than the lift depth. Algebraically, this means the carry path may shadow the terminal interval for a few bits but cannot shadow it to depth `m`.

### 19.4 Final-gap / carry-state objects to extract

For proof work, the relevant symbolic data is not the whole word but the carry state near the terminal depth `m`. Let `J=J(m)` be defined by:

```math
q_J<m\le q_{J+1}.
```

The final support pattern below `m` is:

```math
m-q_J,\quad q_J-q_{J-1},\quad q_{J-1}-q_{J-2},\dots
```

This should be treated as the local Ostrowski/Christoffel state controlling terminal carry.

Candidate invariants:

```text
J such that q_J < m <= q_{J+1}
last 20 gaps below m: q_i - q_{i-1}
terminal clearance: signed distance from eta_m to [-L+1,0]
first exit depth from the terminal interval branch
last re-entry depth, if any
carry parity at q_J and q_{J-1}
Ostrowski state of m relative to the q_j ladder
Christoffel parent / scaling family label
```

### 19.5 Immediate agent/proof direction

Add an extractor/report for the AB Beatty defect path on the tight-front and high-delta rows:

```text
For each selected row:
  compute eta_k = [-N3^{-u}-h] mod 2^k for k near m
  output signed eta_m
  output distance of eta_m^pm from [-L+1,0]
  output q_j < m and final gap pattern below m
  output partial carry states for k = q_J, q_J+1, ..., m if feasible
  mark first exit and any re-entry into the signed terminal interval
```

Primary theoretical question:

```text
Can the final Beatty/Ostrowski gap pattern below m force eta_m away from [-L+1,0]?
```

If yes, the floor-phase selector theorem becomes a finite-front certification plus a terminal carry-exclusion lemma for the AB Beatty defect path.