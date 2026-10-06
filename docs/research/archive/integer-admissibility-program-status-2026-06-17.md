# Integer Admissibility Program Status

Date: 2026-06-17

Archive note: this snapshot is historical.  The current theorem-facing entry
point is `../integer-admissibility-proof-outline.md`, which supersedes the
Step 4 expanded-basin / ridge-witness framing below with the shifted-margin
lower-hull formulation.

Purpose: quick orientation for agents entering the integer cycle admissibility
bound program.  This is a status snapshot, not a proof document.  Detailed
append logs remain in `../step3-closure-cocycle-probe-log.md`,
`../step3-integer-itinerary-ab-mismatch-spike.md`, and
`../step3-centered-envelope-working-log.md`.

## Executive Read

The program has a plausible and increasingly rigid proof shape, but it is not
yet a proof.  The data gives strong structural evidence for an obstruction to
large integer cycles, and many of the theoretical coordinates are now exact.
The remaining debt is concentrated in turning the observed phase/near-trough
mechanism into theorem-level algebraic and asymptotic lemmas.

Current high-level route:

```text
integer cycle candidate
  -> AB-like high-floor / centered stability pressure
  -> low-entry or supplied integer segment
  -> long zero-address integer-itinerary suffix
  -> exact affine suffix decomposition
  -> shadow-basin phase mismatch
  -> word near-trough on a high AB ridge
  -> centered AB-envelope damage
  -> contradiction to AB stability.
```

This is no longer blind exploration.  The main uncertainty is whether the
Step 4 phase-geometric relation can be proved cleanly and uniformly.

## Current Coordinates

The active coordinates are not generic H2/H4 shell coordinates.  H2/H4 remain
useful audit families, but the theorem-facing language is:

- fixed cyclic coordinate profile $X_j(w)$;
- minimum $m(w)=\min_jX_j(w)$ and centered height
  $h_w(j)=X_j(w)-m(w)$;
- AB profile minimum $m_A$ and centered height $h_A(j)$;
- centered negative AB-envelope defect

  ```math
  G_A^-(w)=\frac1{m_A}\max_j\left(h_A(j)-h_w(j)\right)_+;
  ```

- forced suffix affine decomposition

  ```math
  X_{B+t}=P_tX_B+H_t,\qquad P_t=\frac{3^{S_t}}{2^t};
  ```

- offset range

  ```math
  R_H=\max_tH_t-\min_tH_t;
  ```

- expanded shadow basins

  ```math
  \mathcal B_\lambda(J)=
  \left\{B+t\in J:P_t\le P_{\min}+\lambda R_H/X_B\right\}.
  ```

- suffix-local minimum height

  ```math
  \Delta_J=\min_{B\le k<n-C}h_w(k).
  ```

- exact lower-hull ridge excess

  ```math
  \tau_R(A)=
  \min_{j:h_A(j)\ge a m_A}
  \frac{X_j(w)-\min_{k\in J}X_k(w)}{m_A},
  \qquad A=X_B-q_B.
  ```

These coordinates are a major simplification over earlier Hamming-based
pressure descriptions.

## Evidence Status

The strongest current evidence is that forced low-entry records are far
outside the centered AB-stability cell.

At row $(233,147)$, the AB active-well stability scale is roughly

```math
nG_A^-\approx1.
```

But forced low-entry records through caps $B=22,24,25$ have

```math
nG_A^-\approx300\text{--}460.
```

This is not a marginal effect.  It suggests the obstruction is fixed-size
centered-envelope damage, not a delicate $1/n$ perturbation.

The current mechanism is sharper:

```text
forced integer itinerary
  -> shadow basin in wrong phase
  -> bounded expanded basin crosses a high AB ridge
  -> word height stays low there
  -> G_A^- is large.
```

For row $(233,147)$, cap $B=24$, in the low-discrepancy/high-floor dangerous
cell:

- active wells are in the shadow basin;
- the shadow basin is separated from AB wells;
- $R_H/m_A$ is about $2^{-3.6}$;
- the centered witness lies within a small expanded basin, empirically
  $\lambda\lesssim4$;
- witness AB height is about $1.9m_A$, while word height is about
  `0.06--0.32` times $m_A$.

This supports fixed-size centered damage, much stronger than the required
$C/n$ exclusion scale.

## Current Candidate Lemma Chain

1. **Forced suffix lemma.**  Low-entry / supplied-integer constraints force a
   long zero-address suffix:

   ```math
   \ell_j=0\qquad(B\le j<n-C).
   ```

   Equivalently, the high suffix is an ordinary integer itinerary of the
   triangular quotient.

2. **Affine suffix identity.**  On that suffix,

   ```math
   X_{B+t}=P_tX_B+H_t.
   ```

   This identity is exact and already certified by probe tooling.

3. **Centered AB stability.**  AB-like cycle survivors must lie in a centered
   stability cell:

   ```math
   G_A^-(w)=O(1/n).
   ```

   The AB minimax / Green work should be imported only in this coordinate
   form, not through generic H2 shells.

4. **Direct centered-envelope damage.**  The active target is

   ```math
   \ell_j=0\ (B\le j<n-C)
   \quad\Longrightarrow\quad
   G_A^-(w)\gg1/n.
   ```

5. **Step 4 lower-hull ridge witness.**  The cleaner theorem-capable
   sufficient condition is:

   ```math
   \Delta_J/m_A\le d_0,
   \qquad
   \tau_R(A)\le\tau_0,
   \qquad
   d_0+\tau_0<a-c/n.
   ```

   Then

   ```math
   G_A^-(w)
   \ge a-\Delta_J/m_A-\tau_R(A)
   >c/n.
   ```

   Expanded basins remain useful as a coarse certificate for bounding
   $\tau_R(A)$, but the B=25 data suggests that fixed small basin width is not
   the final object to prove.

6. **Fallback scale-transfer route.**  If direct expanded-basin witnesses fail,
   return to proving

   ```math
   X_B\gg R_H+\operatorname{edge}_n
   ```

   to localize active wells near the shadow basin.  This is no longer the
   working route, but it remains a coherent fallback.

## Proof Debt

The current debt is real and should be treated explicitly:

1. Formalize the forced suffix implication from cycle admissibility or
   low-entry/supplied-integer hypotheses.
2. Promote the exact affine suffix identity into the theorem document with
   project-consistent indexing.
3. State and prove centered AB stability at the $C/n$ scale in the coordinates
   $G_A^-$, $h_w$, $h_A$, $m_A$.
4. Prove suffix-near-minimum control: dangerous forced records have small
   $\Delta_J/m_A$, ideally $\Delta_J=0$ after the finite front.
5. Prove the Step 4 lower-hull ridge relation:

   ```math
   \tau_R(A)\le\tau_0.
   ```

6. Develop lower-hull or amplitude-interval certificates for admissible
   $A=X_B-q_B$.  Expanded-basin and offset-scale bounds are fallback coarse
   certificates for this step.
7. Identify the finite-front exceptions and the row-asymptotic regime in which
   constants $\lambda_0,a_0,r_0$ are valid.
8. Keep the cycle-connection gap explicit: a Step 3 admissibility obstruction
   must still be tied back to the full integer cycle criterion.

## Challenges And Risks

The main hard point is Step 4.  The data suggests a simple fixed-width
expanded-basin relation, but a proof may require a sharper symbolic or
Diophantine description of forced suffixes than we currently have.

Specific risks:

- the expanded-basin ridge relation may have small-row exceptions that require
  a finite-front theorem;
- low-discrepancy gates may not be the right formal hypothesis, even though
  they are the right empirical classifier;
- $R_H/m_A$ may need a more structural bound than the current offset-range
  estimate;
- the centered AB-stability statement must be proved without importing
  irrelevant H2 complexity;
- the final cycle exclusion may require additional pressure outside the
  forced suffix.

None of these currently look fatal.  They are localized proof obligations.

## Recommended Next Work

1. Formalize Step 4 as a lemma family in
   `step3-centered-envelope-working-log.md`.
2. Probe the expanded-basin constants across additional rows and caps:
   $\lambda_0$, $a_0$, $R_H/m_A$, basin-to-AB separation.
3. Try to prove the expanded-basin ridge statement algebraically from the
   forced suffix word structure and AB ridge geometry.
4. Separately prove or bound $R_H/m_A$ in the dangerous cell.
5. Only if this stalls, revive the fallback scale-transfer lemma.

Current judgment: evidence is strong, proof shape is clear, coordinates are
much improved, and the formal debt is high but now concentrated.  This is a
serious candidate program rather than a loose collection of probes.
