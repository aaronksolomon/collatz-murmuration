# Signed Descent Polygon Directions

Date: 2026-08-01

Status: current direction for this contained workspace; not yet a
repository-wide IA strategy reconciliation

## 1. Accepted Architecture

The shared closure object is the descent boundary of the lifted-height
character. On coprime signed rows, SDP-R3 proves that its evaluations appear
as unit multiples in every one of the following forms:

```math
\mathscr H_i,
\qquad
\mathcal P_L(\gamma),
\qquad
\operatorname{Char}_{a,0}(\mathbf v(L)),
\qquad
Q_L^{\mathrm K}(\gamma).
```

Changing among these coordinates cannot create a second modulus. Each form
retains different structure:

- descent compression retains only the positive-gap boundary and its odd
  quotient potential;
- `\mathcal P_L` retains the complete lifted-height graph;
- the Knight boundary retains the dyadic profile boundary;
- CTF retains every proper cap truncation, coarea slack, and positive-cone
  first-return geometry.

The negative atoms $-1,-5,-17$ are calibration cases. In particular, the
$-17$ bridge is a cap-primitive rank-two descent atom, so a sign-uniform
theorem must classify low-rank atoms rather than assert unconditional cap
descent or nonvanishing.

## 2. Lead Conjectural Target

### 2.1 Tight-ray exponent descent

For $\operatorname{Ray}_s(p)=2^p-s$, define the partial first-return exponent
$\operatorname{Ret}_s(p)$ when the forward $\Psi_s$-orbit first meets a
tight ray at a later step (possibly the starting ray again); on the negative
branch also allow the terminal boundary symbol
$\partial_-$ when it reaches $r=1$ first.

Prove

```math
\operatorname{Ret}_+(1)=1,
\qquad
\operatorname{Ret}_+(p)<p\quad(p>1),
```

and

```math
\operatorname{Ret}_-(2)=2,
\qquad
\operatorname{Ret}_-(4)=4,
```

while every other negative exponent maps to $\partial_-$ or to a smaller
positive exponent. This implies the packet's tight-ray periodic-orbit
theorem by well-founded descent.

SDP-R9 and SDP-R12 reduce the negative branch to even starting exponents.
On the positive branch paired odd/even starts have the same target, but the
full paired descent statement requires the stronger even-source inequality
$\operatorname{Ret}_+(2k)\le2k-3$ for $k\ge2$; ordinary strict descent from
$2k$ leaves the adjacent periodicity loophole. SDP-R9a forces every landing
height to be odd, with odd positive targets and even negative targets.
SDP-R10 proves the full statement for $p\le128$. The remaining uniform debt
includes first-return existence; finite convergence alone must not be
substituted for it.

### 2.2 Signed atomic classification

**Signed atomic classification.** Let a primitive positive-height legal
profile on a coprime signed row have vanishing full lifted-height character,
no vanishing proper dyadic cap, and a positive odd periodic quotient circuit.
Prove that its positive-gap rank is at most two.

This target is conjectural. If proved, the existing low-descent
classification would leave no residual positive atom and only the known
negative $-17$ positive-height atom.

## 3. Work Order

1. Seek a uniform even-exponent return mechanism for $\operatorname{Ret}_s$, beginning
   with congruence or polygon-height control on the segment before the next
   $M=1$ vertex; on the positive branch retain the two-exponent margin above.
2. Treat defect rank three as the first unresolved sparse periodic case. The
   positive-sign case is already excluded by SDP-R8, so the live branch is
   negative; use tight-ray descent whenever one quotient vertex has $M=1$.
3. Use `\operatorname{Poly}_{\mathrm{desc}}(L;X)` from SDP-R7 for
   prime-power common-norm analysis, keeping the same distinguished Knight
   root in both norm projections.
4. Couple any arithmetic decomposition back to the cap filtration; an
   unlabelled vanishing subset is not yet a legal component deletion.
5. Use CTF-R18--CTF-R19 as a positive complexity amplifier from coarea slack
   to descent rank and sparse ascent tokens.
6. Transport the exact Laurent factorization, rather than the scalar Knight
   generator, into the noncoprime sheet ring.

## 4. Closed Or Demoted Routes

- Brox, Knight, bridge-character, and complement congruences are not
  independent moduli.
- A sign-neutral extension of CTF-C1 is false by NDC-R6b.
- Cap class alone cannot distinguish the positive and negative cone lifts;
  SDP-R1 shows that the missing datum is the integral Green-cone
  representative.
- Further unconditioned necklace census work is not authorized by this
  direction. A new probe requires a stated lift, resultant, or legal
  decomposition falsification target.
