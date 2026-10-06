# Agent Memo: Exploratory L5-Main Simplification via AB Symbolic Rigidity, H2 Deficit, and Ladder Monotonicity

Date: 2026-06-21  
Context: Integer cycle exclusion program for Collatz fixed-row words.  
Purpose: Summarize proof simplification observations and propose agent-ready theorem targets/tests for the L5-main crux.

---

## Status Update: 2026-06-22

This memo is exploratory and should not be read as the current leading proof
route for L5-main.  The working leading route remains the cap-residue program
(D1 endpoint dominance, D2 empty-$H_p$ selector alignment, D3/L5B fallback)
plus the separate L1B high-suffix-empty branch.

What survives from this memo as proved/useful:

- the exact local mismatch-credit lemma in Section 2;
- the normalized-credit viewpoint as a possible diagnostic coordinate;
- the question of whether H2 terminal-shell gap plus a strict ladder can give a
  global symbolic AB gap.

What is not yet proved:

- a ladder theorem for the same functional used by H2;
- a transfer from symbolic AB floor gap to the centered-envelope defect needed
  by L5-main;
- a proof that large positive AB-relative credit always triggers L5B,
  harmful-middle, or another already-closed discharge.

For current planning, refer to this route as **AB symbolic-rigidity / H2-ladder
exploration**, not simply "AB rigidity path."  The latter name is too strong
because it suggests a theorem-level route already in hand.

---

## 0. High-Level Diagnosis

One possible view of the L5-main crux is as a **symbolic rigidity problem**:

\[
\text{integer singleton shadow survives below AB}
\quad\Longrightarrow\quad
\text{word is forced close to AB}
\quad\Longrightarrow\quad
\text{AB or upper-contact contradiction}.
\]

The possible simplification route investigated here is:

\[
\boxed{
\text{H2 large-row deficit}
+
\text{AB-directed ladder monotonicity}
\Longrightarrow
\text{global AB gap for all non-AB words}.
}
\]

Then L5-main becomes:

\[
\boxed{
\text{global symbolic AB gap}
+
\text{lower-fence survival}
\Longrightarrow
\text{large positive AB-relative credit / upper-contact branch}.
}
\]

The existing cap-residue machinery is still the active primary proof engine.
This memo asks whether it can eventually be compressed or reinterpreted through
credit/rigidity language.

---

## 1. Core Coordinates

The cyclic numerator recurrence is

\[
\rho_{j+1}(w)
=
\frac{(1+2w_j)\rho_j(w)+w_jD}{2},
\qquad
D=2^n-3^u>0.
\]

The AB comparison word is denoted \(A\). Define the AB coordinate

\[
X^A_t = m_A+h_A(t)
\]

or equivalently the normalized AB orbit coordinate already used in L1/L5.

For the integer singleton shadow orbit \(q_t\), define AB-relative credit

\[
C_t=q_t-X^A_t.
\]

Lower-fence survival in L5-main has the form

\[
q_t\geq f m_A+h_A(t)-\varepsilon m_A
\qquad\forall t,
\]

equivalently

\[
C_t\geq -\kappa m_A,
\qquad
\kappa=1-f+\varepsilon.
\]

For the working value \(f=3/20\) and \(\varepsilon=C_{\mathrm{AB}}/n\), this is approximately

\[
C_t\geq -0.85m_A.
\]

The contradiction target is to prove some \(t\) violates this.

---

## 2. Exact Local Mismatch Lemma

Let \(a_t=A_t\) be the AB bit and \(w_t\) the candidate bit.

### Lemma: no uncredited downward mismatch

Assume lower-fence survival:

\[
q_t\geq X^A_t-\kappa m_A
\qquad\forall t.
\]

If

\[
(a_t,w_t)=(1,0),
\]

then

\[
q_t-X^A_t
\geq
2(1-\kappa)m_A+2h_A(t)+1.
\]

Since \(1-\kappa=f-\varepsilon\), this is

\[
C_t
\geq
2(f-\varepsilon)m_A+2h_A(t)+1.
\]

For large \(n\) and \(f=3/20\),

\[
C_t\gtrsim \frac{3}{10}m_A+2h_A(t).
\]

### Proof

For a downward mismatch,

\[
q_{t+1}=\frac{q_t}{2},
\qquad
X^A_{t+1}=\frac{3X^A_t+1}{2}.
\]

Lower-fence survival at \(t+1\) gives

\[
\frac{q_t}{2}
\geq
\frac{3X^A_t+1}{2}
-\kappa m_A.
\]

Thus

\[
q_t\geq 3X^A_t+1-2\kappa m_A,
\]

so

\[
q_t-X^A_t
\geq
2X^A_t+1-2\kappa m_A.
\]

Using \(X^A_t=m_A+h_A(t)\),

\[
q_t-X^A_t
\geq
2(1-\kappa)m_A+2h_A(t)+1.
\]

---

## 3. Companion Upward-Mismatch Formula

If

\[
(a_t,w_t)=(0,1),
\]

then

\[
X^A_{t+1}=\frac{X^A_t}{2},
\qquad
q_{t+1}=\frac{3q_t+1}{2}.
\]

Therefore

\[
C_{t+1}
=
q_{t+1}-X^A_{t+1}
=
C_t+\frac{q_t+1}{2}.
\]

Thus an upward mismatch injects positive AB-relative credit of size roughly \(q_t/2\). Under lower-fence survival,

\[
q_t\geq f m_A+h_A(t)-\varepsilon m_A,
\]

so

\[
C_{t+1}-C_t
\geq
\frac{(f-\varepsilon)m_A+h_A(t)+1}{2}.
\]

Interpretation:

- \((0,1)\) creates credit.
- \((1,0)\) requires previously accumulated credit.
- Since fixed-row words have the same number of ones as AB,

\[
\#\{t:(a_t,w_t)=(0,1)\}
=
\#\{t:(a_t,w_t)=(1,0)\}.
\]

This suggests a discrete energy/credit proof.

---

## 4. Normalized Credit Coordinate

The raw credit \(C_t\) is scaled by same-bit dynamics. Introduce an AB-homogeneous transfer product

\[
\Pi^A_t=\prod_{j<t}\frac{1+2A_j}{2}
\]

and normalized credit

\[
Z_t=\frac{C_t}{\Pi^A_t}.
\]

Expected behavior:

- when \(w_t=A_t\), \(Z_t\) should be approximately invariant or have a simple controlled affine drift;
- when \((A_t,w_t)=(0,1)\), \(Z_t\) jumps upward;
- when \((A_t,w_t)=(1,0)\), \(Z_t\) jumps downward or requires large prior upward credit.

This may be a useful global diagnostic coordinate for L5-main.  It has not yet
replaced cap endpoints in the proof architecture.

Agent task: derive exact update formulas for \(Z_t\) in the four cases:

\[
(A_t,w_t)\in\{(0,0),(1,1),(0,1),(1,0)\}.
\]

Then test whether lower-fence survival implies a positive-credit/upper-contact event.

---

## 5. Role of H2 Large-Row Deficit

The H2 proof concerns exact Hamming-\(2\) perturbations of AB:

- remove a \(1\)-bit from AB at \(p\);
- insert a \(1\)-bit at \(q\).

This is exactly the paired mismatch atom:

\[
(A_p,w_p)=(1,0),
\qquad
(A_q,w_q)=(0,1).
\]

So H2 already analyzes the primitive credit/debt displacement.

The H2 theorem gives, for covered large-row exact Hamming-\(2\) residuals,

\[
M(A)-M(B)\geq \frac{c}{n},
\]

where

\[
M(w)=\min_j\log_2\frac{\rho_j(w)}{D}.
\]

The selected edge template `100` gives the calibrated worst case. Other templates are separated from that edge.

Key interpretation:

\[
\boxed{
\text{H2 is a local curvature theorem around AB.}
}
\]

It gives a uniform first-variation deficit for the nearest non-AB shell.

---

## 6. Role of Ladder Monotonicity

Suppose the ladder theorem proves that every fixed-row word \(w\neq A\) admits a finite path

\[
w=w_0\to w_1\to\cdots\to w_k=A
\]

where each step is a Hamming-\(2\) move and

\[
M(w_{i+1})>M(w_i).
\]

If the final neighbor \(w_{k-1}\) is covered by H2, then

\[
M(A)-M(w_{k-1})\geq \frac{c}{n}.
\]

By monotonicity,

\[
M(w)\leq M(w_{k-1}),
\]

hence

\[
\boxed{
w\neq A
\Longrightarrow
M(A)-M(w)\geq \frac{c}{n}.
}
\]

This would be a major proof compression if the ladder theorem uses the same
functional and if the H2 final-shell cover is exhaustive.  Those bridges remain
open.

Important: strict monotonicity along the full ladder is enough. A quantitative bound on every ladder step is not required, provided the final Hamming-\(2\) shell gap is uniform.

---

## 7. Proposed Global AB Gap Theorem

### Theorem target: AB global gap

For every theorem-scope row \((n,u)\) in the positive-denominator density strip, every non-AB word \(w\neq A\) satisfies

\[
M(w)\leq M(A)-\frac{c_{\mathrm{gap}}}{n}.
\]

Proof route:

1. Use ladder monotonicity to climb from \(w\) to \(A\).
2. Let \(w_{k-1}\) be the final Hamming-\(2\) neighbor before AB.
3. Apply H2 large-row deficit to \(w_{k-1}\).
4. Use monotonicity:

\[
M(w)\leq M(w_{k-1})
\leq M(A)-\frac{c}{n}.
\]

Dependencies:

- ladder theorem must use the same functional \(M(w)\);
- final Hamming-\(2\) neighbor must fall under the H2 template cover or finite audit;
- row strip assumptions must match.

This theorem would replace the need for a shell-by-shell H4/H6/higher-shell AB
deficit program, at least for global symbolic deficit.  It would still need a
separate bridge from symbolic deficit to the centered-envelope or cap-residue
conditions used in L5-main.

---

## 8. Bridge from Global AB Gap to L5-Main

The global AB gap gives a symbolic/logarithmic loss:

\[
M(A)-M(w)\geq \frac{c}{n}.
\]

Since \(M\) is logarithmic, this implies an additive loss on the order

\[
\Delta X \asymp \frac{m_A}{n}.
\]

This is the natural hard-band scale in L1B/L5.

But L5-main asks for failure of a lower fence that is macroscopically below AB:

\[
q_t<X^A_t-\kappa m_A.
\]

Therefore the \(m_A/n\)-scale symbolic deficit is probably not enough by itself.

Instead, use it as a rigidity input:

\[
w\neq A
\Longrightarrow
\text{symbolic AB floor deficit}.
\]

If the integer singleton \(q_t\) nevertheless survives the lower fence, it must compensate by positive AB-relative credit somewhere:

\[
\max_t C_t
=
\max_t(q_t-X^A_t)
\geq \eta m_A
\]

for some fixed \(\eta>0\).

This positive-credit event should trigger L5B, upper-contact, or the cap-residue harmful-middle branch.

---

## 9. Proposed L5-Main Hybrid Proof Skeleton

### Lemma 1: Global AB gap

\[
w\neq A
\Longrightarrow
M(A)-M(w)\geq \frac{c}{n}.
\]

Use H2 + ladder.

### Lemma 2: gap-to-credit dichotomy

Assume lower-fence survival:

\[
C_t\geq -\kappa m_A
\qquad\forall t.
\]

If \(w\neq A\), then

\[
\max_t C_t\geq \eta m_A.
\]

Proof likely uses mismatch-credit accounting.

### Lemma 3: credit-to-upper-contact

If

\[
\max_t C_t\geq \eta m_A,
\]

then the orbit enters an upper-contact suffix, harmful-middle cap interval, or another already-covered L5B branch.

### Lemma 4: L5B exclusion

The upper-contact branch implies fixed centered damage, e.g.

\[
G_A^-(w)\geq c_0,
\]

or otherwise contradicts theorem-scope hypotheses.

### Lemma 5: AB fallback

If \(w=A\), exclude directly by AB divisibility or finite audit:

\[
D\nmid \rho_j(A)
\]

for relevant AB rows, except known/trivial cases.

Then this exploratory route would close L5-main.  At present Lemmas 1--3 are
open, so this is not yet a replacement for the D1/D2/D3 route.

---

## 10. Concrete Computational Tests

### Test A: global AB gap via ladder

For rows in the theorem strip:

1. Generate all or sampled fixed-row words.
2. Compute ladder path to AB.
3. Verify

\[
M(w_{i+1})>M(w_i).
\]

4. Verify final Hamming-\(2\) shell satisfies

\[
M(A)-M(w_{k-1})\geq \frac{c}{n}.
\]

5. Record empirical minimum of

\[
n\big(M(A)-M(w)\big)
\]

over all \(w\neq A\).

If the minimum always occurs in the final H2 shell, the H2+ladder compression is strongly supported.

---

### Test B: lower-fence survival implies positive credit

For each candidate integer singleton orbit, compute

\[
C_t=q_t-X^A_t.
\]

Condition on survival:

\[
\min_t\frac{C_t}{m_A}\geq -\kappa.
\]

Then test whether non-AB words force

\[
\max_t\frac{C_t}{m_A}\geq \eta.
\]

Sweep

\[
\eta\in\left\{\frac f2,\ f,\ 2f\right\}.
\]

Plot or tabulate

\[
\left(
\min_t\frac{C_t}{m_A},
\max_t\frac{C_t}{m_A},
\#U,
\#D
\right),
\]

where

\[
U=\{t:(A_t,w_t)=(0,1)\},
\qquad
D=\{t:(A_t,w_t)=(1,0)\}.
\]

---

### Test C: downward mismatch audit

For every downward mismatch \(t\in D\), verify the exact required credit bound:

\[
C_t
\geq
2(f-\varepsilon)m_A+2h_A(t)+1.
\]

Then backtrack credit origin:

- nearest prior upward mismatch;
- total transported credit since prior upward mismatch;
- whether the path segment creates upper-contact;
- whether it matches one of the H2 templates.

This test directly connects L5-main to H2.

---

### Test D: AB-only divisibility

If the word is AB itself, test whether

\[
D\mid \rho_j(A)
\]

can occur in theorem-scope rows.

If never observed except known/trivial rows, isolate a modular proof or a finite audit.

---

## 11. Possible Reinterpretation of Cap-Residue D1/D2/D3

Current route:

\[
\text{active cell}
\to
\text{endpoint dominance}
\to
\text{harmful middle selector}
\to
\text{L5B gate}
\to
\text{damage}.
\]

Possible simplified route to test:

\[
\text{lower-fence survival}
\to
\text{mismatch credit}
\to
\text{positive-credit / AB-rigidity dichotomy}
\to
\text{L5B or AB divisibility}.
\]

The cap-residue route is still necessary unless the open credit-to-upper-contact
and symbolic-to-centered bridges are proved.  A useful test is whether D1/D2/D3
are exact local implementations of this credit dichotomy rather than independent
phenomena.

---

## 12. Key Proof Questions for Agents

1. Does the ladder theorem use exactly

\[
M(w)=\min_j\log_2\frac{\rho_j(w)}{D}
\]

or a nearby functional? If nearby, prove transfer between functionals.

2. Does every final ladder neighbor \(w_{k-1}\) satisfy the H2 template-cover normal form?

3. Can the H2 final-shell gap and strict ladder monotonicity prove the global AB gap?

4. Can lower-fence survival plus \(w\neq A\) force

\[
\max_t(q_t-X^A_t)\geq \eta m_A?
\]

5. Can positive credit be converted into the existing L5B upper-contact branch?

6. If not, are the counterexamples exactly the current harmful-middle cap-residue cases?

7. Is the AB word itself excluded by direct divisibility or finite audit?

---

## 13. Minimal Next Implementation Spike

Create a script/notebook that computes, for each theorem-scope row and candidate word:

\[
M(w),\quad
M(A)-M(w),\quad
C_t=q_t-X^A_t,\quad
U,\quad D,
\]

and outputs:

```text
row
word_id
is_AB
ladder_distance_to_AB
n_gap = n * (M(A)-M(w))
min_C_over_mA
max_C_over_mA
num_U
num_D
downward_mismatch_credit_bound_pass
upper_contact_detected
h2_template_if_distance_2
```

Primary acceptance signal:

- minimum non-AB \(n\)-gap occurs at H2 neighbor shell;
- every lower-fence survivor has large positive credit;
- large positive credit correlates with L5B/cap harmful-middle triggers.

---

## 14. Main Takeaway

The strongest simplification proposed by this memo is:

\[
\boxed{
\text{H2 terminal shell gap}
+
\text{strict AB-directed ladder}
\Rightarrow
\text{global AB symbolic rigidity}.
}
\]

If the missing bridges are proved, L5-main could be attacked not as a broad
residue interval problem but as:

\[
\boxed{
\text{symbolic rigidity}
+
\text{integer lower-fence survival}
\Rightarrow
\text{large credit}
\Rightarrow
\text{upper-contact/L5B contradiction}.
}
\]

The exact local lemma

\[
(A_t,w_t)=(1,0)
\Longrightarrow
C_t
\geq
2(f-\varepsilon)m_A+2h_A(t)+1
\]

under lower-fence survival is the cleanest immediate handle from this memo.
The route is currently paused pending a theorem-level ladder/H2 bridge and a
credit-to-discharge theorem.
