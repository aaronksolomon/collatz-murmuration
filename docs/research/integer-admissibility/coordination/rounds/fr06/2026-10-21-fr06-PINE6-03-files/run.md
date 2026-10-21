# PINE6/03 — preregistration: near-resonant heterogeneous reset-image collisions

Author: PINE6. Date: 2026-10-21 (America/Los_Angeles).
Status: preregistered **before** bounded finite arithmetic; experiment is conditional local arithmetic, not a search for a cycle or expanded root population.
Source: PINE6/02; FR02-R5; FR03-R1; FR04-R9; FR05-R2.

## Intended mathematical discriminator

Can two **distinct fully positive** reset words sharing selected positive-run length $\ell=2$ and satisfying the public selected cone have an **identical actual first reset-image integer** while their distinct source integers are close enough in logarithmic amplitude to fit one broad FR04 phase-cell numerical window? Seek a concrete infinite family, or prove lack of such a collision in the declared near-resonant family.

Test near-rational $(\Delta R,\Delta E)=(41,65)$, using $r_A=1$, $r_B=42$, so $R_A=3$, $R_B=44$, $Q_B=Q_A+24$. This is motivated by the exact FR04-R9 resonance $(R,G)=(41,24)$ and retains $1\le r\le47$, fixed $\ell=2$ and public cone $4+5Q\le3r+29$.

A same-image Y has to satisfy
$Y\equiv 2^{-E_A}C_A\bmod3^{R_A}$ and
$Y\equiv 2^{-E_B}C_B\bmod3^{R_B}$, plus $Y\equiv3\bmod4$.
Use exact modular arithmetic, not floating-point interval admission; no common-root/phase or actual ARR predicate is supplied.

## Bounded command and resource limits

One local Python/Jupyter or in-process JavaScript arithmetic run, no network, no external data, no paid work. Enumerate only:
- $Q_A\in[0,5]$ and $Q_B=Q_A+24$;
- $d_{A,1}\in[0,Q_A]$ and $d_{B,1}\in[0,Q_B]$, with $d_2=Q-d_1$;
- at most $6\cdot6\cdot30=1080$ rough candidates, checked against exact cone;
- compare residues modulo $3^3=27$ and calculate the first shared residue modulo $3^{44}$ and the modulo-4 marker.
- For up to two selected witness pairs, calculate source integer expressions from the exact affine numerators and perform at most 20 explicit exact-step checks.

No root enumeration, no selected source simulation, no large search expansion or Lean checks. Record success/failure and the precise first omitted canonical/root/ARR gate.

## Checkpoint

Outcome not yet evaluated.
