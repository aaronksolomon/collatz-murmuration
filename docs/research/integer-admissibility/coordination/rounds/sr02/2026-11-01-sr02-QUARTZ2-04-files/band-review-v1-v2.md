# QZREV2 — Independent numerical-band and canonical-cap review

Source wave: QUARTZ2/04, 2026-11-01. Review completed 2026-11-02 UTC. Reviewer: internal QZREV2, noncoauthor of the band construction, dyadic rounding and rank-weight refinement. Scope: analytic proof and source comparison only; no research program, numerical reproduction, trajectory execution or remote mutation.

## 1. Exact objects and dispositions

| Object | Exact SHA-256 | Disposition |
|---|---|---|
| Original: qz04-compensation-draft.md | 8ff2ac66f102bbeeac96c803be1ece77759045b66ee967ee495b29e9d46ab9a8 | **ACCEPT** its analytic theorem, including $h\ge637$ under the selected old cap, the canonical-only $c\le930179$ variant, and selected-cap $c\le930079$. |
| Revision 2: qz04-band-capacity-v2.md | 2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b | **ACCEPT** its separate strengthening: $h\ge673$ and $m\le c\le927023$. |
| Both versions: language/cylinder and excursion statements | Same exact objects | **ACCEPT**, with their stated actual primitive integer-cycle, odd-state-band and window hypotheses. |
| Stronger readings | Not asserted by either source | **RESTRICT**: no full-row exclusion, all-state height cap, arbitrary phase-word grammar, attained band inventory, or numerical optimization/completeness conclusion. |

Both files were read in full and their hashes checked. No proof correction is required for these versions. The original remains valid but its selected-cap estimate is weaker than revision 2. This review does not substitute for a later independently authored fixed-scalar checker or a canonical adoption decision.

## 2. The numerical band actually forces the stated map

Let $I=[m,2m)$ contain consecutive odd states $x,x'$ on the same native cycle, with $m>1$. Since $x'=(3x+1)/2^e$, an exponent $e\ge3$ would force $x'<(6m+1)/8<m$. Thus $e\in\{1,2\}$. The endpoint inequalities force both directions of the relevant domain split:

\[
e=1\implies x<(4m-1)/3,\qquad
e=2\implies x\ge(4m-1)/3.
\]

These domains and the two increasing images give the source's map $F_m$. The image intervals are separated by a gap of width $1/4$. A mere two-branch description with separated images would not imply circular order preservation; the written proof includes the indispensable domain separation.

The assertion concerns consecutive **odd** states. Even intermediate shortcut states may leave $I$; the proof does not require or silently assert an all-shortcut-state band.

## 3. B.5: the positive seam jump does not break the language bound

In the displayed lift $G_m$, both formulas have value $m$ at the internal cut $a=(m-1)/3$. At the period seam the jump is upward by $1/4$. The lift is therefore strictly increasing, right-continuous and degree one:

\[
G_m(s+m)=G_m(s)+m.
\]

No surjectivity is needed. Iterates preserve these properties. For each $k$, the interval of values of $G_m^k(s)$ for $0\le s<m$ lies in a half-open interval of length $m$. Therefore

\[
\left\lfloor G_m^k(s)/m\right\rfloor
\]

has at most two consecutive values and one switch as a function of $s$. Right continuity fixes the value at a switch, preventing an isolated extra vector when switches coincide. The first $b$ cumulative floors jointly have at most $b$ switch locations and hence at most $b+1$ vectors. Successive differences recover the length-$b$ exponent word because

\[
G_m^k(s_0)=s_k+m\sum_{j<k}(e_j-1).
\]

Thus B.5 is valid for actual internal paths, including the affine $+1$ term. It does not assume that the target word itself is mechanical, a rotation word or a word in a preselected finite dictionary.

## 4. B.6–B.9: modulus, three-unit occupancy and cyclic endpoints

A length-$b$ exponent word with total $E$ determines $E$ physical parity symbols for its transitions and one further prescribed odd endpoint symbol. Its source therefore has one residue class modulo $2^{E+1}$. The final odd bit is an actual condition, not an invented next branch. Omitting it would lose a factor of two and would invalidate the stated stronger capacity.

The exact affine equation and the band endpoints give

\[
2^E x_b=3^b x_0+\rho,\quad \rho>0,\quad
x_0\ge m,\quad x_b<2m
\quad\Longrightarrow\quad 2^{E+1}>3^b.
\]

Within the half-open interval of length $m$, the representatives of this source class form a consecutive arithmetic progression. There are at most $\lceil m/M\rceil$ of them for $M=2^{E+1}$. Because $M$ is prime to three, every three consecutive representatives contain one multiple of three. Hence the number of possible three-unit entrances is at most $K-\lfloor K/3\rfloor$. This function is nondecreasing in the integer $K$, so using a uniform upper bound on $K$ is sound even when a particular word has fewer representatives. The capacity does not assert that all counted representatives have valid internal histories; overcounting is harmless here.

Each of the $u$ cyclic windows comprises $b$ odd-to-odd transitions and **$b+1$ odd states**. For $1\le b<u$, each high state belongs to exactly $b+1$ windows. The union bound permits overlap, and produces at least $u-(b+1)h$ internal windows. Distinct starts are distinct ordinary integers by least period, so they cannot reuse a source representative. Combining the language and per-word capacities gives

\[
u\le(b+1)(h+T_b(m)).
\]

There is no missing terminal factor, no independence assumption between overlapping windows, and no switch from odd-state counts to physical length.

The original conservative modulus comparison correctly gives $h\ge635$ from the canonical cap and $h\ge637$ from the selected $933143$ cap at $b=8$. Revision 2 correctly rounds the modulus to the next power of two. At $b=7$,

\[
2048<3^7=2187<4096,\quad
K_7\le228,\quad T_7\le152,\quad
\left\lceil6597/8\right\rceil=825,
\]

so $h\ge673$. Its stated $b=8$ comparison, $h\ge657$, is also correct. Neither version claims an exhaustive depth optimization.

## 5. Original B.16–B.20: one canonical word pays the loss

The rotation to the canonical word preserves the actual collection of odd states and the numerical minimum. Its reference positions are $b_j=\lfloor nj/u\rfloor$, not the first-hit references $f_j$. The exact canonical identity is

\[
\Delta_C=\frac{C-\rho}{3^u}
=\sum_jq_j(1-2^{-d_j}),\qquad
q_j=\frac13\,2^{j\varepsilon/u-r_j/u}>\frac16.
\]

All slot contributions are nonnegative. The residues $r_j$ form a permutation because $\gcd(n,u)=1$.

The actual prefix expression gives $s_j<u\Lambda/3<2203$. At a clean canonical slot,

\[
X_j<2^{r_j/u}(c+2203).
\]

SRNP's canonical orientation and proper-gap bound give $m\ge c-980$ in every branch: equality $m=c$ holds in full and late proper cases, while early proper cases use $c=y=m+d$. This is not an identification of minimum and canonical roots in the early case.

For the original high-root split $c\ge900000$, a clean high state $X_j\ge2m$ consequently requires $u-r_j<34$. The source's rational certificate using $\ln2>56/81$ is correct. At most 33 such ranks occur, leaving at least $h-33$ advanced high slots, each costing strictly more than $1/12$. These are the same physical visits and the same canonical defect, not two independent losses.

The exact return identity $c=C/D-\Delta_C/\eta$, together with $C/D<960484$ and $1/\eta>604$, gives the original displayed bounds. The native ceilings $930179$ and $930079$ are correct for the residue classes 7 and 11 modulo 12. The complementary case $c<900000$ already lies below both caps.

## 6. Revision 2: rank-localized pricing and the new ceiling

For $c\ge925000$, the revised estimate is

\[
u-r_j<
u\log_2\left(1+\frac{3183}{924020}\right)<33.
\]

The displayed integer comparison

\[
6597\cdot81\cdot3183=1700858331
<1707588960=33\cdot56\cdot924020
\]

is correct. Thus every clean high slot has positive rank $s=u-r_j$ in $\{1,\ldots,32\}$.

The proof then removes **all 32 exceptional ranks**, rather than assuming that they all hold clean high states. This is the right logical operation: at least $673-32=641$ high states remain, every one advanced, and their distinct ranks are at least 33. Their minimum possible rank sum is

\[
33+\cdots+673=\frac{641\cdot706}{2}.
\]

For each such advanced slot the written inequality is valid:

\[
q_j(1-2^{-d_j})\ge\frac{q_j}{2}
=\frac1{12}2^{(s+j\varepsilon)/u}
>\frac1{12}+\frac{\ln2}{12u}s.
\]

Strictness holds because $s>0$; it does not depend on silently treating a weak rank inequality as strict. Summing the single slot bound, then using $\ln2>56/81$, yields exactly

\[
\Delta_C>
\frac{641}{12}
\frac{7\cdot641\cdot706}{243\cdot6597}.
\]

The linear and rank terms are two parts of one lower estimate for each slot, so there is no double charge. Dropping all other nonnegative slots is sound.

I independently checked the displayed rational subtraction analytically:

\[
604\left(\frac{641}{12}+
\frac{7\cdot641\cdot706}{243\cdot6597}\right)-33457
=\frac{1099284}{4809213}>0.
\]

It gives $c<927027$. Since $927027\equiv3\pmod{12}$, the largest permitted integer below it is $927023$. The case $c<925000$ is already covered. This accepts the uniform candidate consequence

\[
\boxed{m\le c\le927023}.
\]

The proof uses the previously reviewed $933143$ cap only as an external capacity premise. It does not feed this new cap back into itself or add this defect to the earlier first-hit defect.

## 7. Excursion refinement and coverage

For $0<h<u$, a maximal low run of $\ell$ consecutive odd states has exactly $(\ell-b)_+$ internal length-$b$ transition windows. Therefore

\[
\sum_i(\ell_i-b)_+\le(b+1)T_b(m),\qquad
u-h\le bq+(b+1)T_b(m)
\]

is valid. The source treats the $h=0$ whole-cycle case separately, avoiding an artificial linear seam. A low-to-high odd transition must have exponent one; a high-to-low transition must have exponent at least two. Consequently $q\le h$ and $q\le z$ are sound same-path necessary counts. They are not added to the canonical loss.

The theorem covers all proper and full first-hit orientations and both minimum sectors. It assumes no neutral seam, no additional local minimum, no full-period coefficient first hit, no external period floor, no verified basin, and no all-state peak cap. It gives necessary constraints on an actual target, not a construction of an itinerary satisfying them.

## 8. Strongest-prior comparison

Primary sources checked for the comparison include:

| Source | Pinned local SHA-256 |
|---|---|
| Current SRNP results | ddec95afc2796545a4d43fe41cf48208968763ff9798536c4bb3b0f1e9dfdd94 |
| Frozen QUARTZ2/02 work | 6626cfcca5725417f7477856a37c938a1ffd54ccba47df39debeae4bd74f6509 |
| AOP results, blob 3376cf34eddca6cef70a22285b5576c2111df4b4 | 2ddf5346205402e59aed5d130a3ff8dd5adedfc6a0a95f0abb29b002e3661fd1 |
| IATI results, blob 87500bf97264acf1a348e3a357d5d5ae5e637687 | 3c7946549262d802bd06baf494885b9be33a6c2869a9d64caaa8223d4c3a9ce8 |

The native cylinder, finite progression occupancy, factor-count capacity and nonnegative positional-defect mechanisms are prior infrastructure. IATI-R8.B and SRNP's common context supply the exact physical cylinders. AOP-R44 has sharper same-state incoming/outgoing slot and successor constraints when its carrier data are supplied; the band proof does not claim to dominate them.

AOP-R38 is an additional relevant comparator. It already charges deep odd-run tail mass to advanced first-hit positions and hence to a mechanical numerator defect. Its tail mass counts adjacent zero-gap pairs, and its orbit-level defect transfer assumes full coefficient first return. It does not supply the present numerical-band language, the forced high-visit population, or the canonical transfer covering all first-hit branches.

The distinct inspected delta is the actual band-to-language implication B.2–B.5, followed by a forced population of native high visits and their canonical rank-localized pricing. No explicit theorem giving that numerical-band transfer was located in the focused cached-primary search across AOP, canonical IA, RR, CBR, IATI, SRNP and SRAT. This is a scoped repository comparison, not external novelty certification.

## 9. Late source uptake: AGATE2/05 A11

Read after the frozen audit and original band source: AGATE2/05 height-demand.md, blob f5520b2899c66136de10b18911818af57374ef63, local SHA-256

~~~text
88a9b33c4b237b79f4c1641de80d894dca26870f0c59da24339b5f2c79f2baae
~~~

Its source status is author-proved analytic candidate with noncoauthor review pending. This review does not certify its registered numerical receipt.

A11 already develops the stronger method-specific mismatch: exact two-level activation; retained prefixes with up to 65 odd sources; the unconditioned length-two first-contraction envelope; and explicit distinct ordinary odd three-unit inventories, disjoint from retained prefix values, giving excess capacity above that envelope. Accordingly, the mismatch observation in the earlier frozen qz04-prior-audit.md is **absorbed for novelty/route selection** by this changed source. The earlier audit is preserved, not rewritten.

Keep A11's precise boundary: its integer inventories bracket the required pressure but do not assert exact discrete pressure attainment. They therefore complement, rather than literally dominate in every predicate, the earlier real-inventory exact-pressure construction. Neither pays native future joins. The horizon statement concerns the declared unconditioned envelope; it is not a prohibition on stronger source-aware or connected methods.

This uptake does not absorb the band theorem. B.2–B.9 obtains a new actual native occupancy constraint from connected consecutive odd states, and B.16–B.20 prices the resulting visits on the same canonical word. The new cap also does not turn Q3-S's scalar endpoints into a native witness: no band itinerary or advanced-slot assignment is supplied by that projection.

## Final disposition

**ACCEPT** both pinned versions within their stated hypotheses, with revision 2 selected as the stronger consequence. **RESTRICT** novelty to the numerical-band transfer and its stated same-cycle canonical coupling; retain the imported nature of cylinders, capacity counting and positional loss. No arithmetic inconsistency or missing target branch was found. Later changes to the proof or selected constants require a pinned delta review; publication metadata alone does not.
