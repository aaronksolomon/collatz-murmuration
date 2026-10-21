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

Outcome now recorded below.


## Completed bounded outcome

The declared exact-integer $\eta_A\equiv\eta_B\pmod{27}$ comparison found **42 compatible word-pairs** among the finite preregistered choices. The first is
$$
w_A=(1,2,2),\ (R_A,G_A,E_A,C_A)=(3,2,5,23),
$$
$$
w_B=(1^{42},8,20),\ (R_B,G_B,E_B,C_B)
=(44,26,70,984772001695239008881).
$$
Its reversed terminal congruences give
$$
\eta_A=10\pmod{27},\quad
\eta_B=565419819939525810226\pmod{3^{44}},
\quad
M=3^{44}=984770902183611232881.
$$
Choose the common terminal reset integer
$$
Y=\eta_B+5M=5489274330857581974631\equiv3\pmod4.
$$
The two *distinct* sources then are
$$
X_A=\frac{2^5Y-23}{27}=6505806614349726784747,\quad
X_B=\frac{2^{70}Y-C_B}{3^{44}}=6580811094702029799423.
$$
Exact integer checks confirmed both displayed division remainders zero, $X_A\equiv X_B\equiv Y\equiv3\pmod4$, $2^{71}<X_A<X_B<2^{75}$, and $1000X_B<1013X_A$. The three A-edges and first six B-edges were directly checked for exact positive odd successors. The rest of both complete finite reset words follow *analytically* from the established FR03-R1.2 exact 2-adic cylinder and $Y\equiv3\pmod4$, not an unreported numerical traversal. Since $\eta_A\equiv\eta_B\pmod{27}$, $Y\equiv\eta_B\pmod{3^{44}}$ and $Y\equiv3\pmod4$, infinitely many shared positive reset images $Y+4M k$ exist with true local odd-word realizations for all sufficiently large $k\ge0$.

Here $\Delta R=41$, $\Delta E=65$ and
$$
\frac{X_B}{X_A}\to\frac{2^{65}}{3^{41}}
=2^{b/u+41\lambda/u},\quad b=24u-41z=2274365983.
$$
The source ratio is only about $1.01153$, far closer than the earlier PINE6/02 example's ratio approaching two, and fits inside the *width* of a maximal FR04 strict cell ($d/u\approx0.01955$ on a $\log_2$ scale). **This does not establish the two sources' placement in one licensed root/head/cell**, because the exact phase labels, chronological positions, common clock and original ARR selected population have not been realized. The words satisfy the public selected cone at common $\ell=2$ but are not asserted ARR-selected.

### Interpretation and first omitted attachment

The two local positive histories share a reset image and therefore **cannot** both occur at distinct phases of one least-period cycle. In addition, any *hypothetical* common-root same-height placement of these two physical packet types with identical image would force canonical source phase difference $q_B-q_A=b$ (see PINE6/03), hence $s_B-s_A\equiv-41\bmod u$. Their reset lengths $R_B=44$ and $R_A=3$ then violate nonoverlap of genuine reset packets in either cyclic orientation. The near-resonant relaxation thus does **not** evade cyclic genealogy/phase order merely by fitting a broad numerical cell width.

No larger panel, original-root enumeration, exhaustive cycle test, external job, or Lean/formal run took place.
