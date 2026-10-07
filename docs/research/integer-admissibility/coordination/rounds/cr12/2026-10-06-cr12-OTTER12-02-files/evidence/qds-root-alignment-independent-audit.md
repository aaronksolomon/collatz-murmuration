# OTTER12/02 — QDS prior disposition and coprime quotient-fiber audit

Private independent analytic receipt by identity_check for the existing OTTER12 lineage. No researcher identity claimed, remote mutation, scan, numerical experiment, or cycle-existence claim. Parent controls integration.

## 1. Sources and cutoff

The narrow changed-source comparison used these exact repository blobs:

| Source | Blob | Relevant statement |
|---|---|---|
| PUMA12/13 QFI | e46d1bc0019a62c19a0acad396d83533833b99b3 | QFI.3–.15, factor injection and quotient perimeter |
| PUMA12/16 QLD | 95a39207b3effb4dbd1203ad999464441e34334f | Exact full scalar S injects legal fixed-row profiles |
| PUMA12/17 QDS | a93eefb300ed922028e9ebd18a442dc2124b8c78 | Global and first-defect dyadic rung classes |
| PUMA12/18 QPC/QIL | 2cea7fd0e0bed05e209b387525b9ba2ee8e2c59d | QPC1 demotes QDS prefix shell; QIL legal fiber and primitive-minimality interface |
| FALCON12/13 SQA | 2fa1f857fe0c6ce6a1be99b075db778a80b229df | Minimum-state run and shifted genealogy |
| FALCON12/15 PRD | 0b27b5582beb9f4d628a88e56fe23871ddd5ec74 | PRD.16–.23 complementary root/rung and canonical-run lattice |
| KITE12/14 HSO20–21 | 2d45a29d58fbe40d1c4541899367d8464d09308e | Distinguished minimum run |
| KITE12/19 HSO27 | d8b4895dcf62bc516376ffa8b14add2bc073c9a8 | Imports PRD4 and distinguishes its canonical-root lattice from minimum-run complement |
| TRA all-row structure, S135–137 | d08d6c0501acbdd5aec8fb136771edced1faca82 | Gcd-free rational ceiling, integer past-factor injection, and s<u for u>=512 |

PUMA16–17 were read at bfcaea2e92d084d30ef2d77bb48b1bb66ce76883. FALCON15 and KITE19 were fetched at df283bd142f9cc92976e8e2ca220c585c29a0b37. PUMA18 was fetched directly by the blob pinned by parent at 4d8dbb821dca4267630c6555b9c4e7f3564f21c5. The cached TRA text has SHA256 31b1228fa6b4daa06842390bdd7472d7716fa49c456f70fc1e870d4a1edab538; its common context and S135–137 proof were read directly.

All work files above are under docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-06-cr12-IDENTITY-NN-work.md. TRA is docs/research/integer-admissibility/shared-research/tractable-row-atlas/results/TRA-all-row-structure-results.md.

## 2. QDS alignment: accepted, already absorbed by prior

Write $q_t=\lfloor tk/u\rfloor$, $c_t=q_{t+1}-q_t$, and
~~~math
b_t=c_t+H_t-H_{t+1}\ge0,\quad H_0=H_u=0,\quad H_t\ge0.
~~~
Let $p_0=\lceil u/k\rceil$, with $0<k<u$. For $t<p_0$, $q_t=H_t=0$. Therefore $e_t=1+ab_t=1$ for $t=0,\ldots,p_0-2$: exactly $p_0-1$ forced initial one-edges, possibly followed by more.

For r such edges,
~~~math
2^r(X_r+1)=3^r(X_0+1).
~~~
Odd $X_r$ gives $2^{r+1}\mid X_0+1$. Hence $2^{p_0}\mid X_0+1$, without a coprimality assumption on u,k. MAC also gives $R_{\rm sh}=Q/\gcd(D,Q)\mid X_0+1$, and $R_{\rm sh}$ is odd. Thus
~~~math
B:=2^{p_0}R_{\rm sh}\mid X_0+1.
~~~
Positive roots therefore lie on $X_0=B\ell-1,\ \ell\ge1$. Under a ceiling $X_0<2M$, the exact necessary inequality is $B<2M+1$. Exclusion follows when $B\ge2M+1$. The weaker phrase “B>2M eliminates the last level” is not valid without an additional integer-rounding argument.

This is not a new obstruction. PUMA18 QPC1 states the forced run and its dyadic shell, explicitly demoting the QDS representative search. FALCON15 PRD4 already imposes the stronger actual canonical-run lattice $2^{B_0+1}G\mid X_0+1$ and its complementary-rung version. KITE19 expressly distinguishes this PRD lattice from its numerical-minimum run bound. The MAC combination is therefore a source-absorbed corollary.

Likewise the first-defect dyadic signature remains a decoder of the first changed exponent, as PUMA18 states. It should not be counted as a second endpoint resource.

## 3. Coprime total forces every quotient word to be primitive

Fix integers $u\ge2,a\ge1,0<k<u$, with $\gcd(u,k)=1$. Every nonnegative integer word $b_0,\ldots,b_{u-1}$ of total k is primitive.

Indeed, a proper cyclic period d may be taken to divide u. Repetition u/d times gives
~~~math
k=(u/d)\sum_{t=0}^{d-1}b_t,
~~~
so $u\mid kd$. Coprimality implies $u\mid d$, a contradiction.

The affine relabeling $e_t=1+ab_t$ is injective, so the exponent word is also primitive. This argument does not require b to be mechanical, H=0, exact gap gcd a, or any bound on the number of nonzero symbols.

In particular every member of PUMA18's quotient legal lattice on this row has primitive temporal word. The imprimitive-descent caveat in QIL section 6 is appropriate on general rows, but is absent on this coprime subbranch.

## 4. Direct one-root integrality and least physical period

Set $z=ak,n=u+z,D=2^n-3^u>0,Q=2^a-1$. Let H be any legal quotient profile on the fixed row. Its positive exponent word defines rotated numerator
~~~math
\rho_t=\sum_{j=0}^{u-1}
  2^{e_t+\cdots+e_{t+j-1}}3^{u-1-j},
~~~
where the empty exponent sum is zero. Each $\rho_t$ is a positive odd integer and the cyclic rational solution is $X_t=\rho_t/D$. Direct rotation gives
~~~math
2^{e_t}\rho_{t+1}=3\rho_t+D.
\tag{QF1}
~~~

PUMA QNF writes $\rho_0=\rho_{\rm base}-Q S(H)$. With $C=\gcd(D,Q)$, $D_*=D/C$ and $R_{\rm sh}=Q/C$, its distinguished fiber condition
~~~math
S(H)\equiv T_{a,D}\pmod{D_*}
~~~
is equivalent to $D\mid\rho_0$. This uses the absorbed baseline content $C\mid\rho_{\rm base}$ and $\gcd(R_{\rm sh},D_*)=1$, as in QNF.

Since D is odd, QF1 propagates $D\mid\rho_t$ around every phase. Thus every $X_t$ is a positive integer. It is odd because $\rho_t$ and D are odd. Dividing QF1 by D gives
~~~math
2^{e_t}X_{t+1}=3X_t+1,
~~~
and oddness of $X_{t+1}$ makes $e_t$ the exact 2-adic valuation of $3X_t+1$. The rational circuit has therefore become an actual accelerated positive odd-state circuit.

If two phases had equal states, deterministic forward iteration would repeat with a proper least state period d dividing u. Exact outgoing valuations would then make the exponent word periodic with that same period. Section 3 excludes this. Therefore all u states are distinct and the circuit is a genuine least-period cycle.

This proof applies to every occupied distinguished fiber member, including all its inclusion-minimal members, whenever $\gcd(u,k)=1$. It does not assert the fiber is nonempty.

## 5. QFI needs a common divisor, not the exact gap gcd

The source introduces a as the exact gcd of $e_t-1$. Its displayed proof QFI.3–.15 uses only the following:

1. $e_t-1=ab_t$, with a a positive integer and b nonnegative integral;
2. $b_t=c_t+H_t-H_{t+1}$, with nonnegative legal H;
3. $L_t=r_t+aH_t$, where $0\le r_t<a$;
4. an actual least-period positive integer cycle on the fixed row.

All four remain true when a is merely a common divisor of the gaps. An occupied fiber profile may have exact gap gcd $a\gcd_t(b_t)>a$; this does not invalidate any proof step.

For completeness, let $C_q=\#\{t:H_t\ne H_{t+1}\}$, and $H_{\max}=\max H_t$. Unit upward steps give $H_{\max}\le C_q$. Hence
~~~math
L_{\max}+1\le a(H_{\max}+1)\le a(C_q+1).
\tag{QF2}
~~~
Let $p_b(s)$ be the number of cyclic length-s quotient factors. Multiplication by a is injective on symbols, and a mechanical word has at most s+1 factors. Each of the $C_q$ changed positions affects at most s length-s factors. Thus
~~~math
p_{e-1}(s)=p_b(s)\le s+1+sC_q.
\tag{QF3}
~~~
No exact-gcd assertion enters QF2 or QF3.

## 6. Every occupied coprime fiber member inherits the perimeter floor

Assume additionally the TRA domain
~~~math
0<z<u,\quad D>0,\quad u\ge512.
~~~
Canonical legality follows directly from $L_t=r_t+aH_t$ and the original mechanical gap identity. The root need not be the numerical minimum.

TRA-S135 bounds all states by $2^{L_{\max}+1}M$, with $M=\rho_{\rm mech}/D$ and
~~~math
M<(1000/3)n^{14.3}.
~~~
Let $\lambda=\log_3 2$ and $B_n=\log_3((1000/3)n^{14.3})$. TRA-S137's row-only estimate ensures
~~~math
s=\min\{j\ge1:3^j\ge2^{L_{\max}+1}M\}<u.
~~~
All states in section 4 are distinct integers. Equal length-s past factors would force $3^s\mid X_t-X_v$, contradicting the strict state ceiling. Consequently
~~~math
u\le p_b(s),\qquad
s\le\lambda a(C_q+1)+B_n+1.
~~~
Combining with QF3 gives
~~~math
\boxed{u-1\le[\lambda a(C_q+1)+B_n+1](C_q+1).}
\tag{QF4}
~~~
Equivalently,
~~~math
C_q+1\ge
\frac{\sqrt{(B_n+1)^2+4\lambda a(u-1)}-(B_n+1)}
 {2\lambda a}.
\tag{QF5}
~~~

Therefore every occupied distinguished fiber profile on the coprime large row, and every inclusion-minimal occupied profile, obeys the QFI floor.

The checked TRA common context requires positive rational recurrence for S135 and actual least-period positive integrality for S136 onward. S137 adds u>=512. The proofs do not impose a selected packet, a minimum-state root, a separately chosen head class, an exact alphabet gcd, or the retained absolute basin floor. Those extra predicates do not need to be inherited for QF4–QF5.

## 7. Useful delta and unresolved implication

The source-local correction is that QIL's possible loss of primitivity under a same-fiber descent is removed throughout the coprime-total subbranch, and the displayed QFI perimeter law survives even if the exact gap gcd increases.

This does not remove the primary combinatorial difficulty. No argument above supplies an occupied inclusion-minimal ideal with perimeter below QF5, proves that a legal distinguished fiber is occupied, or rules out high-perimeter minimal ideals. Nor does it preserve an unrelated selected head, weighted packet, common-field occurrence, or fixed-FR corridor. A further theorem must retain whichever of those predicates it uses.

No generic all-row primitivity claim is made. If gcd(u,k)>1, repetition remains possible and the QIL warning must be retained.

