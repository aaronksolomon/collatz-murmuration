# IA Low-Complexity / One-Resultant Reframe — 2026-07-18

Status: accepted current program snapshot; theorem and evidence scopes below

This snapshot preserves the theory-agent interpretation of PLC-E1, its local
data audit, and the resulting proof-path refinement. It supersedes the
first-defect-dichotomy priority in the earlier same-day Occam contact snapshot,
but not the proved WU-R19--WU-R20 reductions.

## Audited Mathematical State

- **Proved:** R54 gives, for every legal cap in its scope,
  $D\mid F(L)\Rightarrow D\mid R_2(Q_J)$, where
  $R_2(Q_J)=\operatorname{Res}(Q_J,X^u-2)$.
- **Proved:** WU-R19 makes every hypothetical positive cycle in scope
  phasewise lift-zero and carry-free; WU-R20 gives its reciprocal canonical
  quarter-cylinder contact.
- **Finite empirical:** on all `738,963` legal two-Knight caps through
  $n\le60$, both $D\nmid R_2$ and $D\nmid R_3$ hold separately.
- **Finite empirical refinement:** on all `2,064,674` cap--prime-power
  records, the capped depths satisfy $a_p\le b_p$. The inequality is strict
  on `18,108` records from `17,975` caps. Hence
  $\gcd(D,R_2)\mid\gcd(D,R_3)$ throughout this finite domain, with strict
  divisibility on those `17,975` caps.
- **Finite empirical correction:** the proposed duality
  $p^e\mid R_2\Longleftrightarrow p^e\mid R_3$ is false. Exactly `17,499`
  records from `17,389` caps have $p^e\mid R_3$ but $p^e\nmid R_2$; the
  reverse pattern never occurs in this domain.
- **Finite empirical:** every shared norm-overcount record is switch filled:
  `73` have $d_p<e=c_p$, and none has $d_p<c_p<e$. This is not a theorem and
  does not imply dual-resultant equality.

## Current Proof Architecture

The strongest supported minimal pathway is

```math
\boxed{
\text{legal general bridge}
\Longrightarrow
\text{low-complexity cap or local circuit}
\Longrightarrow
D\nmid\operatorname{Res}(Q,X^u-2).
}
```

The first arrow is now the central geometric/localization debt. Bridge/Green,
first-defect, reciprocal-cylinder, Christoffel, and continued-fraction tools
should be judged by whether they force a bounded-rank cap or circuit. The
short-versus-long repayment dichotomy remains one possible reduction lemma,
not the governing architecture.

The second arrow is the immediate exact arithmetic theorem target. PLC-E1
selects the canonical R54 resultant $R_2$ over the supplementary $R_3$:
$R_2$ is never locally less deficient in the tested domain. Complementary
gcd, switch saturation, and off-diagonal local algebra remain fallbacks only
if direct one-resultant nondivisibility exposes a specific obstruction.

“CRT noncoverage” is a useful local description—uniform exclusion amounts to
guaranteeing at least one deficient prime power—but it is not a new invariant
or a theorem beyond the original divisibility condition. No larger census is
authorized by this reframe; the next evidence should be symbolic reduction or
one-resultant algebra.
