# D3 Bridge: Harmful-Middle Hit to L5B Upper-Contact Suffix

Status: tightened theorem skeleton after review response.  
Purpose: replace the earlier "by construction" D3 claims with named local lemmas and explicit algebraic obligations.

---

## 0. Goal

D3 sits after

```math
\text{D1 cap endpoint dominance}
\to
\text{D2 selector trichotomy}
\to
\text{D3 bridge}
\to
\text{L5B/no-shield discharge}.
```

The target implication is

```math
Q_b\in H_p
\quad\Longrightarrow\quad
\text{finite/front exit, direct fixed centered damage, or L5B upper-contact suffix}.
```

No global ladder theorem and no H2 whole-row tree theorem are used.

---

## 1. Working Notation

Fix a theorem-scope row $(n,u)$ with

```math
D=2^n-3^u>0.
```

Let $p$ be a Cap-3 active cell. Let $b$ be the legal singleton base coordinate. Let

```math
Q_b\in r_Q+3^{o_p}\mathbb Z
```

be the Cap-3 singleton-normalized base value.

The harmful-middle interval is

```math
H_p=[\alpha_p,\beta_p]\cap(r_Q+3^{o_p}\mathbb Z).
```

For the suffix propagated from base $b$, write the integer affine coordinates as

```math
Y_j(x)=A_jx+C_j,
\qquad A_j>0,
```

and the normalized coordinates as

```math
y_j(x)=\frac{Y_j(x)}{m_A}.
```

Thus the L5B band condition is

```math
f\le y_j(x)\le M,
```

or equivalently

```math
f m_A\le Y_j(x)\le M m_A.
```

The D3 output should be a suffix interval

```math
J=[B,N)
```

with

```math
N-B\ge2,
\qquad
f\le \min_{j\in J}y_j(Q_b)\le M,
```

and with the exact no-shield adjacent transition required by L5B.

---

## 2. D3 Theorem, Tight Form

### Theorem D3: Harmful-Middle Bridge

Assume:

1. $p$ is a theorem-scope Cap-3 active cell.
2. $Q_b$ is legally singleton-normalized.
3. $Q_b\in H_p$.
4. D1 floor endpoint dominance holds for $p$:

   ```math
   m_p=\lfloor \widehat U_p\rfloor,
   \qquad
   N_{p,j}-m_pQ_{p,j}\ge0
   ```

   for every competing endpoint $j$, with the orientation corresponding to

   ```math
   U_p\le V_{p,j}.
   ```

Then exactly one of the following holds:

### F. Finite/front exit

The row, suffix, singleton, endpoint tie, or adjacent transition belongs to an explicitly finite/front bucket.

### D. Direct fixed centered damage

The hit directly implies the fixed centered damage inequality used by L5-main/L5B, for example

```math
G_A^-(w)\ge c_0,
```

or the repo's exact equivalent.

### U. L5B upper-contact suffix

There exist an interval

```math
J=[B,N)
```

and an upper-contact endpoint $i$ such that

```math
N-B\ge2,
\qquad
f\le \min_{j\in J} y_j(Q_b)\le M,
```

and:

1. the endpoint $i$ is the D1-selected AB-floor upper endpoint;
2. no competing cap endpoint or singleton endpoint shields $i$;
3. the adjacent transition at $i$ is one of the exact L5B no-shield transition patterns:
   - `successor_one_one`, or
   - `predecessor_zero_zero`;
4. all internal indices used by L5B are theorem-scope indices.

Consequently, every genuine theorem-scope harmful-middle hit is discharged by L5B/no-shield.

The proof of Theorem D3 is reduced to Lemmas D3.1-D3.6 below.

---

## 3. Lemma D3.1: Singleton Propagation / No Branch Switch

### Statement

Assume legal singleton normalization at the base:

```math
q_b=r_2(s)\pmod{2^L},
\qquad
Q_b\equiv r_Q\pmod{3^{o_p}}.
```

Assume also the Cap-3 transport identity

```math
2^{\ell_p}Q_b-c_p=3^{o_p}q_p(Q_b).
```

Then, for every suffix index used by D3/L5B, the propagated value is computed by the same affine branch

```math
Y_j(Q_b)=A_jQ_b+C_j,
```

with no re-normalization and no selector-branch switch.

Equivalently, the two residue systems agree along the suffix:

```math
Q_b\equiv r_Q\pmod{3^{o_p}}
\quad\Longrightarrow\quad
q_j(Q_b)\text{ is the legal singleton descendant for every internal }j.
```

### Proof obligation

Clear the transport identity at each internal suffix coordinate. For each transition from $j$ to $j+1$, prove that the recurrence preserves the selected branch:

```math
2^{\ell_{p,j}}Q_b-c_{p,j}=3^{o_{p,j}}q_j(Q_b)
```

and that the next step satisfies the corresponding identity

```math
2^{\ell_{p,j+1}}Q_b-c_{p,j+1}=3^{o_{p,j+1}}q_{j+1}(Q_b).
```

The proof should be purely algebraic: substitute the recurrence and compare coefficients of $Q_b$ and constants.

### Exit policy

If a suffix index requires a different residue representative, different branch, wraparound, or front reset, classify the hit as **F** unless the mismatch itself implies fixed centered damage, in which case classify as **D**.

---

## 4. Lemma D3.2: Lower-Band Lemma

### Statement

Assume $Q_b\in H_p$ and singleton propagation holds. Let $[B,N)$ be the chosen suffix until upper contact. Then either direct fixed centered damage holds, or

```math
y_j(Q_b)\ge f
\qquad
\text{for every internal }j\in[B,N).
```

Equivalently,

```math
Y_j(Q_b)\ge f m_A
\qquad
\text{for every internal }j\in[B,N).
```

### Required unpacking of $\alpha_p$

This lemma is valid only if $\alpha_p$ is the maximum of all lower-band constraints relevant to the internal suffix:

```math
\alpha_p
=
\max_{j\in\mathcal I_p^-}
\left\lceil
\frac{f m_A-C_j}{A_j}
\right\rceil
```

up to the repo's endpoint-equality and residue conventions.

Here $\mathcal I_p^-$ must include every internal suffix coordinate for which L5B needs

```math
Y_j(Q_b)\ge f m_A.
```

### Cleared inequality

For each internal $j$, the lower-band constraint is

```math
A_jQ_b+C_j\ge f m_A.
```

Since $A_j>0$, this is equivalent to

```math
Q_b\ge \frac{f m_A-C_j}{A_j}.
```

Thus, if

```math
Q_b\ge\alpha_p
\qquad\text{and}\qquad
\alpha_p\ge
\left\lceil
\frac{f m_A-C_j}{A_j}
\right\rceil,
```

then

```math
A_jQ_b+C_j\ge f m_A.
```

### Disproof / missing-constraint diagnostic

If any internal suffix coordinate $j$ is not included in $\mathcal I_p^-$, then the implication

```math
Q_b\in H_p\Longrightarrow y_j(Q_b)\ge f
```

is not proved by the current definition of $\alpha_p$.

In that case add $j$'s lower constraint to $\alpha_p$, or classify the uncovered case as **F** or **D**.

---

## 5. Lemma D3.3: Integer Floor Endpoint Margins for L5B

### Problem

D1 certifies integer-floor dominance:

```math
m_p=\lfloor\widehat U_p\rfloor,
\qquad
N_{p,j}-m_pQ_{p,j}\ge0.
```

But L5B wants an actual upper-contact band:

```math
f\le \min_{j\in J}y_j(Q_b)\le M.
```

The review result in `working_data/tnh_gen_d3_integer_floor_l5b_gpt55_20260622.md` clears one ambiguity: L5B only needs weak band membership for the actual amplitude $Q_b$. It does not require $Q_b$ to equal the artificial $M$-contact endpoint.

For the same suffix $J$, define:

```math
L_f=\max_{j\in J}\frac{f m_A-C_j}{A_j},
\qquad
\Omega_M=\max_{j\in J}\frac{M m_A-C_j}{A_j}.
```

Then, since every $A_j>0$,

```math
Q_b\in[L_f,\Omega_M]
\quad\Longleftrightarrow\quad
f\le\min_{j\in J}y_j(Q_b)\le M.
```

The artificial endpoint $\Omega_M$ is still where the L5B no-shield certificate is built; D3 only has to put the actual integer $Q_b$ inside the weak band.

### Statement, endpoint-margin version

Assume $Q_b\in H_p$ with

```math
\alpha_p\le Q_b\le\beta_p,
\qquad
\beta_p=m_p=\lfloor\widehat U_p\rfloor.
```

If the chosen suffix $J$ satisfies the two endpoint margins

```math
\alpha_p\ge L_f,
\qquad
m_p\le\Omega_M,
```

then

```math
Q_b\in[L_f,\Omega_M]
```

and therefore

```math
f\le\min_{j\in J}y_j(Q_b)\le M.
```

### Cleared inequalities

The lower endpoint margin is

```math
\alpha_p\ge L_f
\quad\Longleftrightarrow\quad
A_j\alpha_p+C_j\ge f m_A
\quad\forall j\in J.
```

The upper endpoint margin is

```math
m_p\le\Omega_M
\quad\Longleftrightarrow\quad
\exists i\in J:\ A_i m_p+C_i\le M m_A.
```

Equivalently, for the index $i$ attaining $\Omega_M$,

```math
Y_i(m_p)\le M m_A.
```

These are the exact D3 falsifiers to audit:

```math
\Delta_{\rm low}=\alpha_p-L_f,
\qquad
\Delta_{\rm up}=\Omega_M-m_p.
```

The cleared versions are

```math
\delta^-_j=A_j\alpha_p+C_j-fm_A,
\qquad
\delta^+_j=Mm_A-A_jm_p-C_j.
```

### D1 interface debt

D1's displayed inequalities do not by themselves imply $m_p\le\Omega_M$. They prove upper endpoint dominance only after the competing endpoint list is identified with the L5B $M$-contact endpoints.

Thus D3.3 is closed if either:

1. a D1 competing endpoint $V_{p,j}$ is exactly an L5B endpoint

   ```math
   t_i=\frac{Mm_A-C_i}{A_i},
   ```

   with the cleared residual proving $m_p\le t_i\le\Omega_M$; or

2. a separate bridge lemma proves directly that every theorem-scope harmful-middle branch has a suffix $J$ with

   ```math
   L_f\le\alpha_p\le Q_b\le m_p\le\Omega_M.
   ```

### Review and probe support

The focused `tnh-gen` review was run with `gpt-5.5`; see `working_data/tnh_gen_d3_integer_floor_l5b_gpt55_20260622.md` with trace id `6418d085c0534e608c144273697b802b`.

`tools/probe_l5_adversarial_cap_residue.py` now exports these exact audit fields for L5B candidates:

- `l5b_L_f_num`, `l5b_L_f_den`
- `l5b_Omega_M_num`, `l5b_Omega_M_den`
- `l5b_alpha_minus_L_f_num`, `l5b_alpha_minus_L_f_den`
- `l5b_Omega_M_minus_beta_num`, `l5b_Omega_M_minus_beta_den`
- `l5b_lower_cleared_margin_num`, `l5b_lower_cleared_margin_den`
- `l5b_upper_cleared_margin_num`, `l5b_upper_cleared_margin_den`

Nonnegative `l5b_alpha_minus_L_f` and `l5b_Omega_M_minus_beta` are the direct Option-A certificate. A negative value is the shortest concrete counterexample to the proposed D3/L5B bridge and should be routed to finite/front or fixed damage if possible.

### Exit policy

If a theorem-scope harmful-middle branch has

```math
\alpha_p<L_f
\quad\text{or}\quad
m_p>\Omega_M,
```

and is not finite/front or direct damage, classify it as an unresolved D1/D3 bridge debt.

Do not claim that integer-floor dominance alone supplies L5B upper band membership.


---

## 6. Lemma D3.4: First-Contact Selection with Tie Policy

### Statement

Let $U_p$ denote the AB-floor upper endpoint and $V_{p,j}$ the competing upper endpoints, all in the same endpoint orientation. Assume

```math
U_p\le V_{p,j}
\qquad\forall j.
```

Then the first active upper bound in the propagated suffix is the AB-floor endpoint $U_p$, except for equality ties, which are classified by the tie policy below.

### Orientation

The endpoint orientation must be fixed as follows:

- smaller endpoint means earlier/stronger upper restriction;
- upper admissibility is of the form

  ```math
  x\le U_p
  ```

  or

  ```math
  x\le V_{p,j}.
  ```

Then

```math
U_p\le V_{p,j}
```

means the AB-floor endpoint is at least as restrictive as every competing endpoint.

### Proof

The total upper-admissible region is

```math
x\le \min\left(U_p,\min_j V_{p,j}\right).
```

By D1,

```math
\min\left(U_p,\min_j V_{p,j}\right)=U_p.
```

Therefore the first active upper bound is $U_p$.

### Integer-cleared D1 interface

If D1 is represented by

```math
N_{p,j}-m_pQ_{p,j}\ge0,
```

then the proof must include the exact equivalence

```math
N_{p,j}-m_pQ_{p,j}\ge0
\quad\Longleftrightarrow\quad
m_p\le V_{p,j}
```

or the repo's exact floor-compatible version.

This equivalence is mandatory. Without it, D1 proves only a cleared integer inequality, not first-contact selection.

### Tie policy

If

```math
U_p=V_{p,j}
```

for some competing endpoint, classify the tie as one of:

1. **same floor band**: the endpoints share the same floor and produce the same L5B suffix;
2. **valid L5B contact**: either endpoint gives the same no-shield transition;
3. **finite/front**: the tie occurs only in an audited small/front boundary case;
4. **direct damage**: the tie creates fixed centered damage without L5B.

No proof step may say "D1 selects $U_p$" until equality ties have been assigned to one of these buckets.

---

## 7. Lemma D3.5: Adjacent Transition Classification

### Statement

Assume an upper-contact endpoint $i$ has been selected and the suffix interval $J=[B,N)$ satisfies

```math
N-B\ge2.
```

Then exactly one of the following holds:

1. if $i<N-1$, the contact supplies the L5B `successor_one_one` transition;
2. if $i=N-1$, the contact supplies the L5B `predecessor_zero_zero` transition;
3. otherwise the case is classified as `singleton_suffix`, finite/front, or direct damage.

This classification should match the fields emitted by

```text
tools/probe_step4_low_residual_shield.py
```

specifically the transition labels:

```text
successor_one_one
predecessor_zero_zero
singleton_suffix
```

### Required local proof

This lemma must be proved from:

1. the forced zero-address suffix recurrence;
2. the endpoint index convention defining $i,B,N$;
3. the Cap-3 selector branch that produced the harmful-middle hit;
4. legal singleton propagation.

D1 does not prove this transition pattern by itself.

### Proof skeleton

Let $i$ be the selected upper-contact endpoint.

#### Case 1: $i<N-1$

Use the zero-address suffix recurrence to show the two successor bits following contact are both one in the no-shield indexing convention. Therefore the local transition is

```text
successor_one_one
```

and L5B applies.

The exact algebraic check should identify the two affine transitions

```math
Y_i(Q_b)\to Y_{i+1}(Q_b)\to Y_{i+2}(Q_b)
```

and prove that their selector bits are $1,1$.

#### Case 2: $i=N-1$

Use the endpoint boundary convention to move one step backward. The forced predecessor transition must have two zero bits in the no-shield indexing convention. Therefore the local transition is

```text
predecessor_zero_zero
```

and L5B applies.

The exact algebraic check should identify

```math
Y_{i-2}(Q_b)\to Y_{i-1}(Q_b)\to Y_i(Q_b)
```

and prove that the selector bits are $0,0$.

#### Case 3: neither internal successor nor predecessor case applies

Then the suffix has no valid adjacent pair for no-shield. Classify as:

```text
singleton_suffix
```

if the suffix has only one usable coordinate, or as **F**/**D** according to the finite/front and damage policies.

---

## 8. Lemma D3.6: Length-One Suffix Discharge

### Statement

If the maximal candidate suffix satisfies

```math
N-B<2,
```

then the case is finite/front or direct fixed centered damage.

### Required finite buckets

This lemma must not remain an unnamed audit placeholder. The exact finite/front bucket must be one of:

1. row below large-row threshold;
2. suffix touches the front boundary;
3. singleton suffix emitted by `probe_step4_low_residual_shield.py`;
4. endpoint equality/tie bucket;
5. cap cell listed in the finite Cap-3 exception table;
6. adjacent transition outside the internal theorem-scope index range.

### Direct damage alternative

If the length-one interval is not in a finite/front bucket, then the single transition adjacent to the interval must imply fixed centered damage.

The required proof form is:

```math
N-B<2
\quad\text{and not finite/front}
\quad\Longrightarrow\quad
G_A^-(w)\ge c_0.
```

or the repo's exact fixed centered damage inequality.

### Current status

This is likely the most delicate D3 bookkeeping debt. The theorem should not claim full D3 closure until this lemma is either proved or an explicit finite table is referenced.

---

## 9. Proof of Theorem D3 from Lemmas D3.1-D3.6

Assume $Q_b\in H_p$ for a theorem-scope Cap-3 cell satisfying D1.

1. Apply Lemma D3.1 to align the low-prefix singleton residue, the Cap-3 congruence, and the transported suffix identities. If propagation fails, exit **F** or **D**.

2. Apply Lemma D3.2. If lower-band survival fails, exit **D**. Otherwise,

   ```math
   y_j(Q_b)\ge f
   ```

   for every internal suffix coordinate before upper contact.

3. Apply Lemma D3.3 to prove the endpoint margins

   ```math
   L_f\le\alpha_p,
   \qquad
   m_p\le\Omega_M.
   ```

   If either margin fails and the branch is not finite/front or direct damage, record an unresolved D1/D3 bridge debt.

4. Apply Lemma D3.4 to prove that the first active upper bound is the AB-floor endpoint, with equality ties assigned to same-band, L5B-valid, finite/front, or direct-damage buckets. The key algebraic check is whether a D1 competing endpoint is the same as the L5B endpoint $t_i=(Mm_A-C_i)/A_i$.

5. Let $J=[B,N)$ be the maximal suffix between lower-band entry and first selected upper contact. Lemmas D3.2 and D3.3 give

   ```math
   f\le\min_{j\in J}y_j(Q_b)\le M.
   ```

6. If $N-B<2$, apply Lemma D3.6 and exit **F** or **D**.

7. If $N-B\ge2$, apply Lemma D3.5. The adjacent transition is `successor_one_one` or `predecessor_zero_zero`, unless the case is `singleton_suffix`, finite/front, or direct damage.

8. In the remaining case, all L5B/no-shield hypotheses hold. Apply L5B/no-shield to discharge the harmful-middle hit.

Thus every theorem-scope harmful-middle hit exits through **F**, **D**, or **U**.

---

## 10. Immediate Agent Tasks

### Task 1: instantiate $\alpha_p$

Locate the repo definition of $\alpha_p$. Verify whether

```math
\alpha_p
=
\max_{j\in\mathcal I_p^-}
\left\lceil
\frac{f m_A-C_j}{A_j}
\right\rceil.
```

If not, list the missing lower constraints.

### Task 2: prove D3/L5B endpoint margins

For the selected suffix $J$, prove

```math
L_f\le\alpha_p,
\qquad
m_p\le\Omega_M.
```

Use the cleared forms:

```math
A_j\alpha_p+C_j\ge f m_A
\quad\forall j\in J,
\qquad
\exists i\in J:\ A_i m_p+C_i\le M m_A.
```

### Task 3: clear D1 orientation

Prove the exact equivalence between

```math
N_{p,j}-m_pQ_{p,j}\ge0
```

and

```math
U_p\le V_{p,j}
```

with floors and ties handled.

### Task 4: match transition labels

Use `tools/probe_step4_low_residual_shield.py` to verify that the local classification is exactly:

```text
if i < N - 1: successor_one_one
if i = N - 1: predecessor_zero_zero
else: singleton_suffix / finite-front / direct damage
```

### Task 5: close length-one suffix

Prove or tabulate:

```math
N-B<2
\Longrightarrow
\text{finite/front or fixed centered damage}.
```

No D3 theorem should be marked closed until this is explicit.

### Task 6: audit endpoint margins in data

Run `tools/probe_l5_adversarial_cap_residue.py` on theorem-scope harmful-middle rows and inspect:

- `l5b_alpha_minus_L_f_num / l5b_alpha_minus_L_f_den`
- `l5b_Omega_M_minus_beta_num / l5b_Omega_M_minus_beta_den`
- `l5b_lower_cleared_margin_num / l5b_lower_cleared_margin_den`
- `l5b_upper_cleared_margin_num / l5b_upper_cleared_margin_den`

Negative values are not proof failures by themselves, but they identify the exact branches that must be routed to finite/front or fixed damage.

### 2026-06-22 follow-up

Durable row1024 audit:

- run script: `working_data/run_d3_l5b_margin_audit_row1024_20260622.zsh`
- report: `working_data/d3_l5b_margin_audit_row1024_20260622.md`
- records: `working_data/d3_l5b_margin_audit_row1024_20260622.csv`
- selector certificates: `working_data/d3_l5b_margin_audit_row1024_20260622.certificates.csv`
- endpoint audit: `working_data/d3_l5b_margin_audit_row1024_20260622.endpoints.csv`
- constraint audit: `working_data/d3_l5b_margin_audit_row1024_20260622.constraints.csv`

Result: the accepted-floor-tie row1024 run completed with no harmful-middle hits:

```text
H+ cap = 0
Q_b in H = 0
selector hits = 0
```

Therefore the new L5B margin fields are structurally present but empty on this sample. The run is still a regression check for the CSV instrumentation, not evidence for or against D3.

Second `tnh-gen` algebra push:

- input: `working_data/tnh_gen_d3_endpoint_identification_input_20260622.md`
- output: `working_data/tnh_gen_d3_endpoint_identification_gpt55_20260622.md`
- trace id: `2c6c4da49bf748be833c58b8247bf541`

Main recommendation: keep the D3 margin route, but split it into two independent sublemmas.

1. Upper cap-domination:

   ```math
   E_{\rm D1}\le\Omega_M.
   ```

   Strong form: the D1 `cap:i` endpoint equals $V_i=(Mm_A-q_i)/s_i$.

   Weaker sufficient form:

   ```math
   \exists k\in J:\quad E_{\rm D1}\le V_k.
   ```

2. Lower containment:

   ```math
   \alpha_p\ge L_f.
   ```

   Cleared form:

   ```math
   q_j+s_j\alpha_p-fm_A\ge0
   \qquad\forall j\in J.
   ```

Auxiliary frontier audits:

- `working_data/d3_l5b_endpoint_cross_product_row1024_20260622.md`
- `working_data/d3_l5b_margin_direct_frontier_row1024_20260622.md`

On the non-harmful row1024 frontier, the same-coordinate endpoint identity fails for `cap:p151`:

```text
exact/favorable/unfavorable = 0 / 0 / 96
```

and direct upper margin at the active upper endpoint fails on the same 96 non-hit records:

```text
lower ok / upper ok / both ok = 96 / 0 / 0
```

This is not a D3 counterexample because these records all have `Q_b` outside $H_p$. It does mean the upper bridge should be stated as a conditional harmful-middle sublemma or as a separate domination lemma, not as a generic frontier fact.

### 2026-06-22 Empty-$H_p$ Pivot

The next review round tested whether D3 should instead be replaced, in theorem
scope, by an empty harmful-middle selector.

Inputs and outputs:

- local data: `working_data/d3_empty_h_existing_data_summary_20260622.md`
- local proof attempt: `working_data/d3_empty_h_local_attempt_20260622.md`
- reduced-gap data: `working_data/d3_empty_h_reduced_gap_data_20260622.md`
- asymptotic gap data: `working_data/d3_empty_h_asymptotic_gap_data_20260622.md`
- `tnh-gen` empty selector: `working_data/tnh_gen_d3_empty_h_selector_gpt55_20260622.md`
- `tnh-gen` asymptotic selector: `working_data/tnh_gen_d3_empty_h_asymptotic_gpt55_20260622.md`

For

```math
I_p=[\alpha_p,\beta_p],
\qquad
W_p=\beta_p-\alpha_p+1,
\qquad
B_p=3^{o_p},
```

define the reduced residue gap

```math
\delta_p\equiv r_Q-\beta_p\pmod {B_p},
\qquad
0\le\delta_p<B_p.
```

Equivalently, when $Q_b$ is in the same residue class,

```math
\delta_p\equiv Q_b-\beta_p\pmod {B_p}.
```

Then, if $W_p\le B_p$,

```math
H_p=\varnothing
\quad\Longleftrightarrow\quad
1\le\delta_p\le B_p-W_p.
```

This reduced-gap criterion is better than the raw no-wrap condition
$1\le Q_b-\beta_p\le B_p-W_p$, because it also explains low/front smoke records
where the raw representative is not the nearest right representative.

Existing panels:

```text
all existing harmful-middle audits: H max = 0
all existing reduced-gap checks: pass
row1024 high panels: reduced-gap slack about 873+ bits
row4096 high panel: reduced-gap slack about 3945+ bits
```

The asymptotic theorem target should therefore be:

```math
\text{for all sufficiently large theorem-scope cap cells,}\qquad
1\le\delta_p\le3^{o_p}-W_p,
```

hence $H_p=\varnothing$.

A sufficient growth version is:

```math
0<\Delta_p,
\qquad
\Delta_p+W_p<3^{o_p},
```

where $\Delta_p=Q_b-\beta_p$ in the nearest-right representative branch.  More
generally it is enough to prove

```math
W_p+\delta_p<3^{o_p}.
```

The hard missing invariant is not the final empty-$H_p$ step; that is
elementary.  The hard invariant is proving that theorem-scope construction
places the dangerous residue in the safe right gap:

```math
0<\delta_p\ll3^{o_p}.
```

Recommended computational fields for the next probe round:

- `delta_reduced = (Q_b - beta_p) mod 3^o`
- `reduced_gap_pass = 1 <= delta_reduced <= 3^o - W_p`
- `reduced_gap_margin = 3^o - W_p - delta_reduced`
- `log2(W_p + delta_reduced)` and `log2(3^o)`
- nearest-right representative fields `r_Q`, `k_plus`, `Q_plus`, and `Q_b == Q_plus`
- contact-side starvation fields `C_p`, `F_p`, `R_p`, `R_p-F_p`, `C_p+d_p-R_p`

Main recommendation: pivot the main theorem-scope selector toward empty
$H_p$, preferably asymptotically with finite/front audit.  Keep the D3/L5B
bridge as a fallback for any front, low-$o_p$, tie, or outside-theorem-scope
case until the reduced-gap invariant is proved.

### Proof status after algebra pass

The proof work in `working_data/d3_empty_h_proof_attempt_20260622.md` and the
independent `tnh-gen` pass
`working_data/tnh_gen_d3_empty_h_proof_gpt55_20260622.md` agree on the exact
hard core.  The reduced-gap lemma is complete; the remaining issue is selector
alignment, not harmful-middle interval counting.

For a cap cell with

```math
A=2^{\ell_p},
\qquad
B_p=3^{o_p},
\qquad
d_p=D A,
```

and endpoint remainder

```math
r_p=B_p\rho_{\min}^A+D c_p-d_p\beta_p,
```

one has

```math
d_p[Q_b-\beta_p]_{B_p}\equiv r_p\pmod {B_p}.
```

Thus

```math
H_p\ne\varnothing
\quad\Longleftrightarrow\quad
\exists j\in[0,W_p-1]:
r_p+d_pj\equiv0\pmod {B_p}.
```

Equivalently, with

```math
\tau_p=[-d_p^{-1}r_p]_{B_p},
```

the exact empty-middle target is

```math
\tau_p\ge W_p.
```

Current CSVs already support this exact zero-hit criterion:

```text
row89 smoke: 6/6 pass
row1024 harmful-middle prefix: 128/128 pass
row4096 harmful-middle prefix: 96/96 pass
row1024 D2/L5B route records: 15/15 pass
```

The endpoint-size fact $0\le r_p<d_p$ is not enough by itself, because
modular inversion can send a small $r_p$ to an arbitrary residue modulo
$3^{o_p}$.  The next theorem task should therefore be stated explicitly as the
selector-alignment lemma:

```math
r_p+d_pj\not\equiv0\pmod {B_p}
\qquad
0\le j<W_p
```

for all sufficiently large theorem-scope active cap cells, with finite/front
exceptions audited separately.

---

## 11. Main Caution

The following statements are not allowed as proof steps without the lemmas above:

1. "By construction, harmful-middle membership gives lower-band survival."
2. "D1 implies the first upper contact is AB-floor contact."
3. "Integer floor dominance gives L5B upper contact."
4. "The adjacent no-shield transition follows from D1."
5. "Length-one suffixes are finite/front."
6. "Legal singleton normalization means no branch switch."

Each must be replaced by Lemmas D3.1-D3.6 or by an explicit finite/front or direct-damage exit.
