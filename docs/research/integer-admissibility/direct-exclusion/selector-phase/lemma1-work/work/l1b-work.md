# L1B Branch Reduction — Working Note

Last updated: 2026-06-26

**Purpose.** Full working context for L1B proof development, suitable for agent handoff.
Formal definitions are in `docs/research/integer-admissibility-proof-outline-v4.md` §6.

---

## 1. Branch Map and Current Status

```mermaid
flowchart TD
    A("Large integer cycle candidate"):::open
    A --> B{"floor gate: m(w)/m_A ≥ f?"}
    B -->|"No"| C["LOW FLOOR<br/>m(w) < f·m_A<br/>Barina: closed for m_A < 2^71<br/>open for m_A > 2^71 (large rows)"]:::partial
    B -->|"Yes"| D{"centered: G_A-(w) ≤ C/n?"}
    D -->|"No"| E["LARGE-DEFECT<br/>G_A-(w) > C/n<br/>Archimedean/Sturmian only<br/>open — discrepancy recurrence"]:::open
    D -->|"Yes"| F{"HSE: min_J X_t > M·m_A?"}
    F -->|"No"| G["Case A: suffix upper-gate<br/>L5B local lemma proved<br/>D3 theorem lift open"]:::partial
    F -->|"Yes"| H["Case B: high-suffix escape<br/>= L5-main (confirmed identical)"]:::open

    classDef open    fill:#cccccc,stroke:#444444,color:#111111
    classDef partial fill:#e0e0e0,stroke:#555555,color:#111111
    linkStyle default stroke:#aaaaaa,stroke-width:1.5px
```

| Branch | Status | Key reference |
|---|---|---|
| Low-floor ($m(w) < fm_A$) | Barina closes for $m_A < 2^{71}$ (all $n \leq 1.14\times10^{11}$); open for larger rows | §1.2 below |
| Large-defect ($G_A^-(w) > C/n$) | Open — pure Archimedean; discrepancy recurrence is best current tool | §1.3 below |
| HSE Case A (suffix upper-gate) | Local no-shield lemma proved; D3 theorem lift open | §1.4 below |
| HSE Case B (high-suffix escape) | = L5-main; confirmed identical by two GPT-5.5 reviews | §1.5 below |

---

## 1.2 Low-Floor Complement

A positive integer cycle has $m(w) \leq m_A$ (AB minimax). If $m_A < 2^{71}$, then
$m(w) < 2^{71}$ and Barina (2025) excludes any cycle coordinate below $2^{71}$.

**Discharged**: For all rows with $m_A < 2^{71}$ — which holds for $n \leq 114{,}208{,}327{,}603$
from the AB-envelope certificate — the low-floor branch is fully excluded.

**Open**: For $n > 114$ billion where $m_A > 2^{71}$: a cycle with $m(w) \in [2^{71}, fm_A)$
is not yet excluded. This is a genuine open obligation but affects only very large rows
already above the Hercher cycle-length bound.

---

## 1.3 Large-Defect Complement

**What it is.** Words with $G_A^-(w) > C/n$ are geometrically far from the AB profile.
The normalized defect formula (GPT-5.5, trace 8d2b67d3, 2026-06-25):

```math
G_A^-(w) = \max_t \frac{h_t - \delta_t}{m_A}, \qquad h_t = h_A(t),\; \delta_t = X_t(w)-m(w).
```

The damage-witness phase $t^*$ satisfies $\delta_{t^*} < h_{t^*} - \eta$ where $\eta = C m_A/n$.
The witness must have $h_{t^*} > 0$ (AB-floor-minimum phase cannot witness defect).

**Barina ceiling correction** (GPT-5.5, trace 2fc92e6f, 2026-06-25): The discharge
$m_A < 2^{71} \Rightarrow W_{t^*} < 2^{71}$ (Barina) requires $\max_{h_t>\eta} A_t < 2^{71}+\eta$
(the full AB high-band, not just the floor). Need a stronger AB-band certificate.

**Discrepancy recurrence** (most promising tool):
```math
\Delta_t = X_t(w) - X_t(w_{\mathrm{AB}}), \quad
(w_t=0,b_t=1): \Delta_{t+1} = \tfrac12\Delta_t - A_t - \tfrac12, \quad
(w_t=1,b_t=0): \Delta_{t+1} = \tfrac32\Delta_t + A_t + \tfrac12.
```
A large-defect witness requires accumulated $(w=0, b=1)$ mismatches.

**Low-band constraint**: Cycle global minima must occur only where $h_t \leq \eta$ (AB low band).

**Current status**: No Hercher bridge (reciprocal sums don't connect to pointwise height deficit),
no integer-supply route, no Barina discharge for large rows. Hard open.

**GPT-5.5 recommended next check**: Compute $\mathcal{M} = \max_{h_t > \eta} A_t - \eta$ vs $2^{71}$
to see if the corrected Barina discharge holds for certified rows.

---

## 1.4 HSE Case A — Suffix Upper-Gate

**Setup.** The candidate has $m(w) \geq fm_A$, $G_A^-(w) \leq C/n$, and
$\min_{t\in J} X_t \leq Mm_A$ (suffix touches the upper gate).

**L5B local no-shield lemma** (proved locally, 2026-06-20):
Working constants $f=3/20$, $M=1/4$, $c_0=1/100$, $K=11/100$, $\gamma_0=53/200$.
At the upper-contact step $i_*$ (where $X_{B+i_*} = Mm_A$):
- High endpoint ($r_{i_*} \geq K$): $G_A^-(w) \geq c_0$ directly. Exact.
- Low endpoint ($r_{i_*} < K$): successor/predecessor witness gives $g_{h(i_*)} \geq K+\gamma_0$.

Two smoke panels (rows $(233,147)$ $B=25$; $(317,200)$ $B=46$): zero no-shield failures,
zero singleton suffixes.

**D3 theorem lift (open, narrowed)**: The local lemma needs only a finite
theorem-scope audit: every theorem-scope L5B suffix must have $N-B \geq 2$,
exact internal indexing, consistent endpoint tie policy, and no singleton or
front leakage. The local algebra is theorem-ready; the remaining debt is
scope alignment, not new mathematics.

---

## 1.5 HSE Case B — High-Suffix Escape

**What it is.** The candidate has $m(w) \geq fm_A$, $G_A^-(w) \leq C/n$, and
$\min_{t\in J} X_t > Mm_A$ (suffix minimum stays above upper gate throughout).

**HSE Case B = L5-main** (confirmed, two independent GPT-5.5 reviews):
- From `lemma1b-low-entry-damage-spike.md` §Case B (2026-06-18): explicitly identified.
- GPT-5.5 trace 8d2b67d3 (2026-06-25): the prefix-gap argument fails because $3^B \sim m_A^{1.585} \gg m_A$; "Sturmian structure of $b$ alone cannot prove the lemma."

**Formal structure**: In the lift-zero branch ($E=0$), the global pullback $\Theta_{\mathrm{all}}(f,C/n)>0$ is the only tool, which IS L5-main.

**Empirical data (15,148 exact records)**: No record satisfies both theorem gates.
HSE records with floor $\geq 0.15$ have $nG_A^-$ min 86.18 (8.6× above stability scale).

---

## 2. Terminal-Deficit-1 Certificate Data

Shield-to-cap ledger, $L=32$, rows $(89,56)$, $(145,91)$, $(233,147)$ — 172 records:

| Row | Records | Deficit-1 | Terminal absorber | Positive ridge | Shield+no-ridge |
|---|---:|---:|---:|---:|---:|
| $(89,56)$ | 150 | 150 | 150 | 0 | **0** |
| $(145,91)$ | 21 | 21 | 10 | 11 | **0** |
| $(233,147)$ | 1 | 1 | 0 | 1 | **0** |
| **Total** | **172** | **172** | **160** | **12** | **0** |

**V-step certificate probe** (`tools/probe_l1b_v_step_certificate.py`, 2026-06-26):
record-conditioned empirical sweep only.  The current tool replays the existing
low-entry HSE CSV records and measures the smallest block limit that certifies
those records.  It is not a theorem-scope proof over arbitrary suffix entry
orbits.

| Row | $v=n-u$ | $L^*$ (min certifying) |
|---|---:|---:|
| $(89,56)$ | 33 | **33** ($= v$ tight) |
| $(145,91)$ | 54 | **40** ($< v$) |
| $(233,147)$ | 86 | **79** ($< v$) |

**Cancellation lemma** (GPT-5.5 trace fca3577b, 2026-06-26): $F(s,e) = 0$ when
singleton and AB follow the same word. Certificate blocks work via **word mismatches**
$(w_t \neq b_t)$, not position alone.

**Block sign convention** (confirmed by computation):
- $(b=1, w=0)$: $F > 0$ (positive certificate charge — singleton even, AB odd)
- $(b=0, w=1)$: $F < 0$ (negative — singleton odd, AB even)

**All-ones obstruction**: GPT-5.5 (trace b2bae95d) found that the all-ones singleton
($w_t=1$ for all $t\in[s,s+v)$) is a formal local obstruction to a Sturmian-only
bounded-excursion proof.  For the audited row $(89,56)$, the required value
$q_s=2^v-1$ has **zero predecessors** in $[0,2^B)$, and the max actual ones-run
observed was 13 (far from $v=33$).  This is evidence for a 2-adic predecessor /
run-length invariant, not yet a theorem: the formal task is to connect the
singleton bound and predecessor structure to a uniform exclusion of long
all-ones or no-up-mismatch windows.

**Missing invariant for bounded excursion**: Sturmian structure of $b$ alone does not
prove the lemma. The barrier is the 2-adic singleton structure.

---

## 3. Large-Defect Complement — Current State

### 3.1 Normal form (GPT-5.5 trace 2fc92e6f)

```math
G_A^-(w) = \max_t \frac{h_t - \delta_t}{m_A}, \qquad
\text{damage witness at } t^*: \; \delta_{t^*} < h_{t^*} - \eta.
```

For large defect, the witness is a positive-height AB phase where the candidate
height sits below the AB height by more than the stability budget:
$\delta_{t^*} < h_{t^*}-\eta$.  Equivalently, the candidate coordinate at the
witness lies below the corresponding AB coordinate by the permitted centered
damage allowance.  This is separate from the floor-phase top-interval condition
in §5.

### 3.2 GPT-5.5 assessment

- Hercher bridge: need to turn pointwise $h_t - \delta_t$ into block reciprocal-sum violation — not yet found.
- Integer supply: admissibility probability appears uniform across defect classes.
- Barina: needs full AB high-band bound (not just floor bound).
- Discrepancy recurrence: most promising combinatorial bridge.

### 3.3 Key fact

Cycle global minima must occur only where $h_t \leq \eta$ (AB low band). Stable cycles
are confined to the AB near-floor region. Large-defect damages occur at positive-height phases.

---

## 4. Pathway 1 — Bounded Excursion (HSE Case B / L5-main)

**Target** (from GPT-5.5 trace b2bae95d, 2026-06-26): Let $Y_t = \varepsilon_t / \Lambda_{B,t}$
where $\varepsilon_t = \alpha_t - q_t$ and $\Lambda_{B,t} = 3^{o_t}/2^{t-B}$. Block positivity
$F(s,e) \geq 0 \iff Y_e \geq Y_s$. The target is:

```math
\forall s \in [B,N),\; \exists e \in (s, s+v]:\; Y_e \geq Y_s.
```

**Hard core**: Only starts with $(b_s=0, w_s=1)$ (D-start) are difficult. The all-ones
obstruction ($w=1$ throughout) gives $Y$ strictly decreasing and is the formal blocker.

**Key formula**: $Y_{t+1} - Y_t = (b_t - w_t)\kappa_t / \Lambda_{B,t+1}$.

**Mismatch charges** (verified by computation):
- $(b=1,w=0)$: $Y$ increases
- $(b=0,w=1)$: $Y$ decreases

**Adversarial DP** (GPT-5.5 recommended): For each start $s$ and each constraint
class on $w$, compute the worst-case $\max_{j\leq v}(Y_{s+j}-Y_s)$. This tests
which singleton invariant is needed.

**D-start audit** (computed 2026-06-26): preliminary record-level audits found many
D-start positions with no U-mismatch within the following $v$ steps.  This does
not by itself refute block certificates, because those starts may occur inside
an already chosen suffix block and the overall partition can cut elsewhere.  The
claim needs a durable output file before it should be used quantitatively.

**The missing singleton invariant**: The 2-adic constraint on $q_B = r_2(s) < 2^{2B}$
prevents long all-ones runs. But a formal proof connecting this to the bounded-excursion
lemma is missing.

---

## 5. Pathway 2 — Floor-Phase Selector Exclusion

**Sub-problem**: For the specific AB floor-minimum phase $p^*$ (where $A_{p^*}=m_A$),
prove $H_{p^*} = \varnothing$. This is a special case of L5-main's $\tau \geq W$ theorem.

### 5.1 Complete reduction (GPT-5.5 trace b752e672, 2026-06-26)

Write $N = hD + r$, $X = [N \cdot 3^{-u}]_M$ where $M = 2^{n-p^*}$:

```math
H_{p^*} = \varnothing \;\iff\; T := [X+h]_M \geq L := \lceil 11h/(100n) \rceil.
```

Key identities:
- $k = T - h$ and $k \equiv N \cdot 3^{-u} \pmod{M}$ (verified exactly for all rows)
- No-wrap lemma: $X + h < M \Rightarrow T = X+h \geq h \geq L$ (proved)
- Failure = $X \in [M-h,\, M-h+L-1]$ (top-interval avoidance)
- Exact failure: $r \equiv 3^u s \pmod{M}$ for some $0 \leq s < L$

### 5.2 Beatty formula (corrected, GPT-5.5 trace e4fbc6af, 2026-06-26)

Correct indexing: $q_j = \lfloor jn/u \rfloor$ ($q_0 = 0$, not $p_j = \lfloor(j+1)n/u\rfloor$).
Consequence: $X$ is **odd** (first term $2^0 \cdot 3^{-1}$ is odd, all later terms even).

Previous Claim B.2 ($v_2(X) = 1$) was based on wrong indexing — **false**.

### 5.3 Christoffel recursion for $X$ (proved)

```math
X(n_1+n_2, u_1+u_2; \ell) \equiv X(n_1,u_1;\ell) + 2^{n_1} 3^{-u_1} X(n_2,u_2;\ell) \pmod{2^\ell}.
```

Not yet a closed recursion for $T$ since $p^*$ transformation under concatenation is unknown.

### 5.4 $D < M$ criterion (proved)

```math
D < 2^{n-p^*} \iff p^* < -\log_2(1 - 2^{-\varepsilon}), \quad \varepsilon = n - u\log_2 3.
```

When $D < M$: $r < D < M$, so bad set for $L=1$ reduced to $r = 0$ (excluded when $m_A \notin \mathbb{Z}$).

### 5.5 Probe and computational evidence

**Tool**: `tools/probe_floor_phase_selector.py` (streaming, CSV output)  
**Data**: `working_data/floor_phase_selector_20260626.csv` (305 rows, $n \leq 300$)

Results:
- 3 violations: $(4,2)$, $(6,3)$ ($m_A=1$, trivial cycle), $(35,22)$ ($n=35 <$ Simons-de Weger)
- **Zero violations for $n > 35$** in all 305 tested rows
- Row $(35,22)$: failure via exact wrap $X+h = M$ ($X=5$, $h=59$, $M=64$)

### 5.6 Open gaps for floor-phase proof

- **Uniform bound on $p^*$**: needed to confirm $D < M$ for theorem-scope rows
- **Top-interval avoidance**: prove $X \notin [M-h, M-h+L-1]$ for $n > 35$
- **$r = 0$ exclusion**: prove $m_A \notin \mathbb{Z}$ for theorem-scope rows (likely easy)
- **$h < M$ proof**: polynomial $h = \lfloor m_A \rfloor$ vs exponential $M = 2^{n-p^*}$

---

## 6. Key Algebraic Objects (Normalized Forms)

All from GPT-5.5 reviews, 2026-06-25/26:

| Object | Formula | Status |
|---|---|---|
| Defect | $G_A^-(w) = \mu - \nu$, $\mu=m(w)/m_A$, $\nu=\min_t(Y_t-a_t)$ | Exact |
| Mismatch recurrence | $\varepsilon_{t+1} = \mu_t\varepsilon_t + (b_t-w_t)\kappa_t$ | Exact |
| Block forcing sign | $(b=1,w=0)\Rightarrow F>0$; $(b=0,w=1)\Rightarrow F<0$ | Verified |
| Floor-phase FC | $100n\cdot 2^{n-p^*}\cdot J^+ > 11N$ | Reduced |
| Normal form | $T=[X+h]_M\geq L$, $X=[N\cdot3^{-u}]_M$ | Proved equiv. |
| Christoffel recursion | $X_{12}\equiv X_1+2^{n_1}3^{-u_1}X_2\pmod{2^\ell}$ | Proved |
| AB-minimum phase | Cannot witness $G_A^-$ (contribution $\mu-Y_{p^*}\leq0$) | Proved |

---

## 7. Proof Tools and Probes

| Tool | Purpose | Output |
|---|---|---|
| `probe_l1b_v_step_certificate.py` | V-step block cert: min certifying $L$ per row | `working_data/l1b_v_step_cert_summary_20260626.csv` |
| `probe_floor_phase_selector.py` | Floor-phase $(h,r,t,L,F)$ sweep | `working_data/floor_phase_selector_20260626.csv` |
| `probe_l1b_hse_shield_to_cap_ledger.py` | Terminal-deficit-1 and absorber analysis | `working_data/l1b_hse_shield_to_cap_L32_rows89_145_233_C24_20260623.csv` |
| `probe_d1_cap_endpoint_dominance.py` | D1 transport-collapse verification | `working_data/d1_dominance_records_20260625.csv` |

---

## 7.1 TNH-Gen Packet Policy

Every substantial `tnh-gen` proof/review packet should be standalone and should
start from the canonical primer `working_data/tnh_gen_problem_space_primer_20260622.md`,
unless the run is explicitly non-Collatz or deliberately primer-free and says why.

For current L1B/L5 work, append the focused current notes after the primer:
the relevant v4 excerpts, this working note, and any probe summaries needed to
audit the claim.  Prefer broad, open-ended requests for solution directions,
invariants, simplifications, reductions, or failure modes.  Avoid prompts that
ask only for a narrow preselected subclaim unless the goal is specifically to
audit that subclaim.

---

## 8. GPT-5.5 Review Trace Index

| Trace | Date | Topic | Key finding |
|---|---|---|---|
| 8d2b67d3 | 2026-06-25 | HSE-empty attempt | HSE Case B = L5-main; prefix-gap fails; Sturmian insufficient |
| 2fc92e6f | 2026-06-25 | Large-defect strategy | Normal form $G_A^- = \max(h_t-\delta_t)/m_A$; no current route |
| fca3577b | 2026-06-26 | V-step cert algebra | $F=0$ for same-word blocks; $(b=1,w=0)\Rightarrow F>0$ |
| b2bae95d | 2026-06-26 | Bounded excursion | D-start is only hard case; all-ones obstruction unreachable |
| b752e672 | 2026-06-26 | Floor-phase normal form | $T=[X+h]_M\geq L$; failure = top-interval avoidance |
| e4fbc6af | 2026-06-26 | Floor-phase Routes B+A | Correct Beatty indexing; $X$ odd; Christoffel recursion proved |

---

## 9. Recommended Next Steps (Priority Order)

1. **Floor-phase top-interval proof**: Prove $X \notin [M-h, M-h+L-1]$ for $n > 35$.
   - Route B: use Beatty formula $X = \sum_{q_j<\ell} 2^{q_j}[3^{-1-j}]_{2^{\ell-q_j}}$ + exact computation of $X \bmod M$ to show avoidance.
   - Sub-target: prove $p^* < -\log_2(1-2^{-\varepsilon})$ (gives $D<M$, simplifying bad set).
   - See `working_data/tnh_gen_l1b_floor_route_b_a_gpt55_20260626.md` (trace e4fbc6af).

2. **D3 L5B theorem lift**: Bookkeeping — verify every theorem-scope suffix has $N-B\geq2$, exact indexing, no singleton leakage. See `docs/research/lemma5b-final-scale-proof.md`.

3. **Adversarial DP for bounded excursion**: For each tested row and each start $s$, compute $\min_w \max_{j\leq v}(Y_{s+j}-Y_s)$ under candidate singleton constraints (fixed $W$, bounded run length). This reveals which invariant is sufficient to exclude the all-ones obstruction.

4. **Low-floor / large-defect complement for large rows**: Investigate whether $p^* < \log_2(1/(2\varepsilon))$ holds for near-critical theorem-scope rows, giving $D < 2^{n-p^*}$ and reducing the Barina condition.

5. **Survivor funnel probe**: Run the routing pipeline (low-entry → floor gate → stability gate → HSE → terminal-deficit-1 → no-absorber → no-ridge → harmful-middle) on near-convergent stress rows to empirically test whether L5-main is ever reached.

---

## 10. Files and References

**Formal proof outline**: `docs/research/integer-admissibility-proof-outline-v4.md` §6 (L1B), §7 (L5B), §9 (L5-main/selector), §9.8 (floor-phase)

**Floor-phase synthesis**: `docs/research/floor-phase-selector-work.md` — full reduction chain, proved lemmas, open gaps, proof routes, and next steps for a tnh-gen push

**Prior L1B working docs**:
- `docs/research/lemma1b-low-entry-damage-spike.md` — L1B low-entry damage structure, Case A/B
- `docs/research/lemma1b-asymptotic-collapse-summary.md` — terminal-deficit-1 normal form
- `docs/research/integer-admissibility/abc-program-directions.md` — ABC program: Archimedean–Beatty–Carry synthesis

**D1 proof** (proved): `docs/research/d1-work.md`

**GPT-5.5 input/output packets** (all in `working_data/`):
- `tnh_gen_l1b_hse_empty_*` — HSE-empty attempt
- `tnh_gen_l1b_large_defect_*` — Large-defect strategy
- `tnh_gen_l1b_v_step_cert_*` — V-step cert algebra
- `tnh_gen_l1b_pathway1_*` — Bounded excursion
- `tnh_gen_l1b_pathway2_*` — Floor-phase exclusion
- `tnh_gen_l1b_sturmian_combinatorics_*` — Sturmian combinatorics
- `tnh_gen_l1b_floor_proof_formal_*` — Formal floor proof attempt
- `tnh_gen_l1b_floor_route_b_a_*` — Route B+A (corrected Beatty, Christoffel)

**Computational data** (all in `working_data/`):
- `floor_phase_selector_20260626.csv` — floor-phase $(h,r,t,L,F)$ for 305 rows
- `l1b_v_step_cert_summary_20260626.csv` — v-step certificate sweep
- `l1b_hse_shield_to_cap_L32_rows89_145_233_C24_20260623.csv` — 172-record ledger
- `high_suffix_escape_low_entry_rows89_145_233_C24_low_entry_spike_20260618.csv` — 15,148 records
- `terminal_deficit1_cert_findings_20260625.md` — v-step absorber analysis
