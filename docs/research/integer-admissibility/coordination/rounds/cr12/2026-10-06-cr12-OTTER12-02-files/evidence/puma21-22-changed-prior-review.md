# OTTER12/02 — narrow PUMA21–22 changed-prior review

Private source-local review by identity_check. No remote mutation, numerical experiment, scan, or re-audit of the full imported source chain.

## 1. Exact source pins

Both files were fetched at main 70732e33ae8a70a43c3a702f6637b40473e1f4b6:

| Source | Exact blob |
|---|---|
| PUMA12/21 RBP/SPL | d3a81741b758eec8da46f390ae44d4e0a42f5b1d |
| PUMA12/22 SLD | d135e19c5f9286e63145c2bb57a721acf32d55ad |

Repository paths are docs/research/integer-admissibility/coordination/rounds/cr12/2026-10-06-cr12-PUMA12-21-work.md and the corresponding -22-work.md. The local source caches are otter12-02-peer-puma21.md and otter12-02-peer-puma22.md.

The directly relevant target, denominator, root-lattice, and prior-disposition sections were read. No peer file was edited.

## 2. Coprime quotient rows have no secondary baseline factor

Keep the source notation
~~~math
Q=2^a-1,\quad C=\gcd(D,Q),\quad R_{\rm sh}=Q/C,
\quad D_*=D/C,\quad A_0=\rho_0/C.
~~~
On $\gcd(u,k)=1$, the already independently accepted QM denominator theorem gives
~~~math
\gcd(D,\rho_0)=C.
~~~
Therefore PUMA20–21's secondary factor is exactly
~~~math
\boxed{g_0=\gcd(A_0,D_*)=1.}
~~~
In PUMA21 SPL notation this simplifies to
~~~math
\widehat D=D_*,\qquad \widehat A=A_0,\qquad m=S(H).
~~~
The normalized target is the original QNF target
~~~math
T\equiv R_{\rm sh}^{-1}A_0\pmod{D_*},
~~~
and is a unit whenever $D_*>1$. The modulus-one case is vacuous.

Thus the secondary cancellation is absent on this coprime subbranch. The condition $g_0\mid S(H)$ carries no information there. For every prime $p\mid D_*$, SPL4's baseline valuation c is zero, and the entire prime-power modulus is a residual unit-target layer:
~~~math
\nu_p(S(H))=0
~~~
for an attained target. No baseline-cancelled prime layer remains.

This is a stronger exact statement than PDEN's small common-factor fraction. It is not a new independent endpoint budget.

For imprimitive quotient-mechanical rows, g0 need not be one. The primitive-reduction part of QM, and the source's secondary normalization, remain necessary. No all-row g0=1 assertion is made.

## 3. What survives in the ladder and root window

The SPL equation becomes simply
~~~math
A_0-R_{\rm sh}S(H)=D_*X_0,
~~~
with positive target masses
~~~math
S(H)=m_0+\ell D_*,\qquad \ell\ge0.
~~~
The SLD root lattice is unchanged:
~~~math
X_0=X_*-R_{\rm sh}\ell.
~~~
Consequently SLD's cancellation of the exponential denominator from the generic root count remains valid. Exact g0=1 does not by itself make the least representative large or shrink the root window.

SPL's upper truncations reduce to
~~~math
J_{\max}=S_{\max},\qquad
J_{\rm root}=\left\lfloor\frac{A_0-D_*}{R_{\rm sh}}\right\rfloor,
\qquad J_*=\min(J_{\max},J_{\rm root}),
~~~
because Smax is an integer. The finite rejection condition m0>J* remains a valid row test after the source's mechanical-branch premise. It is not rendered generic by knowing g0 exactly.

FALCON15 PRD already gives the equivalent explicit target representation $T\equiv2B_1\pmod{D_*}$. That representation does not bound its least residue at the desired end of the interval.

## 4. Formal levels versus legal-profile attainment

SLD3 gives mass-window width $J_{\max}/\widehat D=\Omega(u)$ on its stated fully absorbed fixed-a family. When combined on the same family with its $x_{\rm base}=\Theta(u)$ and $R_{\rm sh}=1$, its positive-root bound also gives $J_{\rm root}/\widehat D=\Omega(u)$. Hence $J_*/\widehat D=\Omega(u)$.

For any least positive representative $1\le m_0\le\widehat D$, the formal arithmetic progression
~~~math
m_0+\ell\widehat D\le J_*
~~~
then has $\Omega(u)$ levels. Placement of m0 within its first modulus interval cannot remove those formal levels.

What is not proved is that legal quotient profiles attain these levels, or that their roots retain the other integer predicates. Accordingly SLD3's wording about not knowing whether m0 lands low enough should be read with this distinction: the arithmetic interval is wide; actual profile attainment remains open. This observation only normalizes the source's own same-family bounds and constructs no new target profiles.

## 5. First-defect and unit-control comparison

Neither PUMA21 nor PUMA22 introduces a new first-defect dyadic theorem. RBP1 uses the earlier QPA downset dyadic divisor; SLD mentions QLD/QDS thinning and expressly treats it as already identified prefix/run information. These do not alter the PUMA18/FALCON15 absorption of the root-alignment idea.

Neither source constructs a high-perimeter primitive minimal profile whose mass is proved coprime to the determinant. They continue to cite PUMA19's arbitrary-phase controls. Thus they do not absorb the spike construction's exact unit-gcd calculation.

The spike construction remains only a control of the specified predicates. Its growing version is explicitly rejected by the full low-height integer factor-injection test and eventually misses the distinguished target. PUMA21–22 provide no reason to weaken that failure statement.

## 6. Routing consequence

On coprime quotient rows, the unresolved endpoint quantity is the original unit target and its incidence with legal profiles; no unknown secondary g0 remains. Further work must preserve the appropriate height-sensitive factor complexity and the distinguished target relation. A denominator lower bound, a dyadic prefix shell, or a unit residue by itself does not supply that coupling.

This is a source correction and routing clarification only. It neither changes peer work nor establishes a generic exclusion.

