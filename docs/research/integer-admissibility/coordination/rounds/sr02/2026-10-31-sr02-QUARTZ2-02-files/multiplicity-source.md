# QUARTZ2 — Arbitrary-depth local component capacity

Analytic successor to Q3-D, 2026-10-31 America/Los_Angeles. This is a
QUARTZ2 candidate specialization, not a new capacity principle. QZREV2 is
its requested independent reviewer. No numerical optimization or research
execution was used in this note. The first registered scalar calculation
uses the earlier depth-21 bound and remains a separate preserved stage.

## 1. Exact same-block statement

Retain Q3-D's one positive native coefficient-first-hit word of length N,
weight A and entrance v, with distinct source states. Its unadvanced
physical source blocks lie in the same interval [v,3v+A), and its advanced
components contain every reference/actual bit mismatch. Let r count
advanced odd slots, c_d count their components, and tau indicate a trailing
component. The total bad physical interval length is at most 2r+c_d+tau.

For any positive integer b define

\[
K_b=\left\lceil\frac{2v+A}{2^b}\right\rceil.
\]

One native b-bit factor identifies one ordinary residue class modulo 2^b.
Its representatives inside the shared half-open interval form a finite
consecutive arithmetic progression, with at most K_b terms. Indeed its
extreme terms differ by less than 2v+A. Distinct actual starts select
different members of this progression; their number is at most K_b.

If all selected states are prime to three, as on an actual positive cycle,
the progression advances by a unit modulo three. Among any q consecutive
terms at least floor(q/3) are divisible by three. Since q<=K_b and
q-floor(q/3) is nondecreasing, the factor occupancy is at most

\[
T_b=K_b-\lfloor K_b/3\rfloor.
\tag{Q3-M.1}
\]

No assumption that the actually selected states are consecutive is used:
the full interval progression contains their selection, including its
unselected holes. For a native path not known to be three-free, replace
T_b by K_b throughout.

Count b-windows only in the first N-1 symbols, as in Q3-D. The finite
first-hit reference's terminal zero is excluded because the infinite
mechanical coding has its next one there. There are N-b windows, at most
2r+c_db+tau touching a bad component, and at most b+1 clean mechanical
factor types. Each type occurs at most T_b times among distinct actual
clean starts. Therefore

\[
\boxed{N-b-\tau-(b+1)T_b\le2r+c_db.}
\tag{Q3-M.2}
\]

For b>N-1 the display is automatic, since its left side is negative.
Since c_d<=r and tau<=1, every three-free actual first-hit block obeys

\[
r\ge R_b(N):=\max\left\{0,
\left\lceil\frac{N-b-1-(b+1)T_b}{b+2}\right\rceil\right\}.
\tag{Q3-M.3}
\]

Whenever this bound forces r>0, the same single defect has Delta>r/12.
Different depths constrain this same r and Delta; take their maximum,
never add their prices.

## 2. Full-first-hit extra premise and fixed SR02 width

For the full-first-hit SR02 target only, SRNP-R5 supplies maximum advance
at least two. Thus c_d<=r-1 and the disjoint slot argument of Q3-D.6 gives
Delta>r/12+1/24. Equation (Q3-M.2) yields

\[
r\ge R_b^{\rm full}(N):=\max\left\{2,
\left\lceil\frac{N-1-(b+1)T_b}{b+2}\right\rceil\right\}.
\tag{Q3-M.4}
\]

The harmless lower value two states the existing maximum-advance premise;
it is not imported into any proper block.

Using only the old adopted cap, every actual target first-hit entrance
and count satisfy 2v+A<=W_*=1929371<2^21. Replace K_b by the conservative
uniform value ceil(W_*/2^b), with T_b as in (Q3-M.1). The true occupancies
are no larger, so (Q3-M.2)--(Q3-M.4) remain valid. No new cap is used as its
own premise, and no feedback iteration is hidden in this uniform width.

For every b>=21, K_b=T_b=1. The two unrounded lower bounds simplify to

\[
\frac{N+2}{b+2}-2,\qquad \frac{N}{b+2}-1,
\]

respectively. Both are nonincreasing in b, including after ceiling and
the stated lower clipping. Therefore the maximum over all positive integer
depths is exactly attained within **b=1,...,21**. At b=21 the formula
recovers the earlier selected generic and full-period component bounds.

This completes the resolution choice within this stated conservative
capacity model. It does not optimize the true word-specific intercepts,
actual residue addresses, common-start subintervals, or attainable advanced
component pattern. The bound (b+1)T_b may include many incompatible
representatives; it is a necessary capacity ceiling, not a constructed
same-trajectory supply.

## 3. Strongest-prior relationship and exact next discriminator

CBR-R33.2 at blob c8b439268b28532b0843a965a56ac94837ab9100 already keeps an
arbitrary-depth clean-window factor capacity before specializing to an
injective depth. Its incoming ternary factors, canonical bridge support,
and same-source height envelope differ from the present binary first-hit
component coordinates. AOP-R44.2 at blob
3376cf34eddca6cef70a22285b5576c2111df4b4 gives exact finite factor multiplicity
ceilings on actual ordinary representatives. Three-freeness and residue
packing are also established in AOP-R8 and SRNP-R1.

Thus this is a finite first-hit/local-component specialization and
three-unit occupancy refinement of adopted methods. It is not a newly
discovered resolution-versus-capacity mechanism. Q3-D's local physical
component accounting and shared interval remain the proof-specific inputs.

The next calculation, if independently accepted and preregistered, is
exactly the same eleven count pairs and the 21 proved sufficient depths.
For each proper block take R=max_b R_b(N), L=R/12. For the full first hit
take R=max_b R_b^full(10456), L=R/12+1/24. Insert these single lower defect
floors into the already reviewed Q3-D.7--9 equations, with the same gap,
residue rounding and canonical orientation. Compare against the first
preserved scalar run and the adopted bounds. No new row, trajectory,
root/word census, cap feedback or numerical onset assumption is proposed.
