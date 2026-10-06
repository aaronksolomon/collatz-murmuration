# CR08 dispatch refinement R2 — the global ternary vacancy baseline

This mathematical/tactical addendum supersedes the earlier assignment's
suggestion that RR-R59's low-complement branch should lead the asymptotic
attack. All canonical imports below remain valid at their stated scopes.
The mission and model/resource allocation are unchanged. No paid call used
the earlier inputs. This addendum is independently reviewed before dispatch.

## Local corollary from the supplied canonical imports

Assume the RR-R56 domain: one containment-minimal zero, $2\le b<n$,
$G=2^{b-2}$, $Q=2^nG$, and $Q\le E_L<2Q$. Define
```math
m_*=\lfloor E_L/D\rfloor,\qquad q_*=\lfloor Q/D\rfloor,\qquad
R=m_*-q_*,\qquad h_*=\lceil q_*/2\rceil.
```
Let $U,V$ count all bounded nonempty-child survivors of the two signs and
$F=m_*-U-V$ their typed complement, exactly as in RR-R56. Then
```math
U,V\le\left\lceil\frac{2R}{3}\right\rceil,\qquad
F\ge m_*-2\left\lceil\frac{2R}{3}\right\rceil,
\qquad m_*\ge16\Longrightarrow F\ge h_*.
```

**Proof.** RR-R31 puts every upward source in $[1,R]$ and every downward
source in $[q_*+1,m_*]$, each an integer interval of length $R$.
Their respective actual return states are $x_0+4(m+G)$ and
$x_0+4(m-G)$. These states are prime to three: an orbit started odd has
undergone an odd Collatz step by the positive return time, after which
division by two preserves nondivisibility by three. For each sign, one
residue class of $m$ modulo three is therefore forbidden. An interval of
$R$ integers contains at least $\lfloor R/3\rfloor$ members of that
class. This gives both sign caps and the complement inequality.

Since $E_L<2Q$, $q_*\ge\lfloor m_*/2\rfloor$, so write
$R=3a+r$ with $a\ge0$, $r\in\{0,1,2\}$, and
$q_*=R-1+t$ with integral $t\ge0$. The lower bound on $F$ becomes
$2a-1+t$. It is at least $\lceil q_*/2\rceil$ exactly when
$a+t\ge r+1$. If this inequality fails, then
```math
m_*=2R-1+t=6a+2r-1+t\le8r-1\le15.
```
Thus $m_*\ge16$ suffices. This finite threshold belongs to this rounded
bound, not a numerical cutoff on the row length $u$.

**Status and novelty.** This is an elementary consequence of the existing
ordered-sign and ternary-unit machinery, not a new independent congruence
budget or a row-exclusion theorem. It strengthens the generic sign caps
$U,V\le R$ for this purpose. RR-R57 forces $m_*\to\infty$ along
unbounded zero families, and the supplied mass-window corollary supplies
some suitable depth. Consequently the branch $F<h_*$ of RR-R59 cannot
persist asymptotically. Its conditional theorem remains true. Large
opposite-sign populations at lower density can still coexist with
$F\ge h_*$; neither those populations nor all overlap geometry are excluded.

## Sharpened opening remits

- **CNS8, constructive:** seek a new same-parent arithmetic coupling beyond
  this automatic vacancy baseline. Determine what useful combination of
  prefix failure, terminal mismatch and landing geometry is forced, or find
  a cleaner neutral/direct arithmetic mechanism. A large $F$ alone adds no
  new obstruction. Retain RR-R60 and the individual edge-signature bounds
  when actual populations are supplied, but do not assume RR-R59 now forces
  its heavy branch. A restricted theorem needs its population/coverage debt.
- **ADV8, adversarial:** attack attempts to charge the automatic ternary
  vacancies twice or relabel them as first-period failures. Can one genuine
  common-parent mechanism absorb the entire sharpened bound without extra
  cost? Identify the first omitted integer coupling and a precise typed
  discriminator. Prove useful positive structure if that is the better route.
- **ARI8, orthogonal arithmetic:** retain the earlier protected direct
  arithmetic remit, with this stronger prior control. An approach avoiding
  trial-failure bookkeeping is especially useful if it gives a cleaner exact
  condition for one ordered integer orbit.

All three roles may pivot toward a stronger in-scope route. The desired output
remains a complete candidate proof, a sharply scoped counterfamily/method
limit, or an exact reduction with the genuinely new remaining obligation.
Do not merely reprove this addendum or tune its finite threshold.
