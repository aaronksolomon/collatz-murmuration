# Cap-Tower First-Return Proof Audit

**Date:** 2026-07-27  
**Status:** Complete claim-by-claim audit of the 2026-07-27 theory return  
**Source snapshot:** [`snapshots/cap-tower-first-return-theory-return-2026-07-27.txt`](snapshots/cap-tower-first-return-theory-return-2026-07-27.txt)

This audit checks notation, hypotheses, dependencies, proof closure, and overlap
with the canonical integer-admissibility results before promotion.

## Audit conventions

- $\mathsf A_a^{\mathrm{br}}$ is the canonical bridge operator.
- $D=2^n-3^u>0$ and $\gcd(n,u)=1$ in the coprime fixed-row statements.
- $L$ is a legal temporal height profile, $H=\operatorname{ht}(L)$, and
  $v_t^{\mathrm{temp}}(L)=2^{H-L_t}$.
- $\eta$ is the positive integral dense repayment satisfying
  $\mathsf A_a^{\mathrm{br}}\eta=v^{\mathrm{temp}}(L)$.
- $\operatorname{Cap}_k(L)$ and
  $\operatorname{comp}_{\mathrm{temp}}(h)$ are family-local notation recorded
  in the accompanying
  [`cap-tower-first-return-symbol-audit.md`](archive/cap-tower-first-return-symbol-audit.md).

## Claim dispositions

| Received claim | Disposition | Audit correction or scope |
|---|---|---|
| Exact mechanical obstruction character | Imported reformulation | This is the canonical cyclic-cokernel character criterion, not a new result. |
| Arbitrary legal superlevel deletion | Pass | Exact for every $1\le h\le H$; positivity and the exact valuation profile require proof and are supplied in CTF-R1. |
| Cap tower $S_k$ | Pass after renaming | Renamed $\operatorname{Cap}_k(L)$ to avoid collision with the canonical sheet coordinate $S$. Only $0\le k<H$ represents a legal layer deletion; $\operatorname{Cap}_H(L)=v^{\mathrm{temp}}(L)$ is the full source. |
| Minimal-height nonvanishing of proper cap classes | Pass with fixed-row hypothesis | Valid on a fixed coprime row $(n,u)\ne(2,1)$ when the chosen object has minimal positive height. A descent remains on the same row; coprimality rules out a proper repetition. |
| Modular top-$B$ determination | Pass | Exact because $D$ is odd, so the bridge matrix is invertible modulo $2^B$. |
| Exact top absorption | Pass | The descent criterion is the $k=0$ case of cap descent; the two peel terms have opposite half-top obstruction classes, and the peel-debt Green response is strictly negative. |
| Combined peel sign localization | Pass in the binary increment strip | Requires $a_t\in\{0,1\}$. Every negative entry is exactly a top entrance and equals $-1$. |
| Unique first repayment residual | Pass in the binary increment strip | The first positive repayment lies within the entered top component and is unique as a first-return event. |
| Three cap pin factorizations | Pass | The three factorizations and congruence classes follow exactly from the local interval equations. |
| Five closest-row cap types | Pass only conditionally | Exact only when the row is independently known to be closest and $u\ge67$, hence its binary word has neither $00$ nor $111$. No result here proves that an arbitrary high-height row is closest. |
| Positive entrance-to-entrance first-return circuit | Pass | Exact for every positive-height legal object in the binary increment strip. |
| Product identity and $q_i^{\mathrm{FR}}/B_i\ge1/9$ | Pass | The identity is multiplicative/logarithmic. It is not the additive IA-R5 span-area budget. |
| Height–rank duality | Pass after clarifying rank | Counts temporal superlevel components, not the ordinary Knight interval rank. |
| Minimal-counterexample primitive cap normal form | Pass | After repeated compatible descent, a minimal-height nontrivial candidate has no proper cap zero. Here “primitive cap tower” names this normal form; it is not ordinary word primitivity. |
| Universal proper-cap descent | Open conjecture | The proposed powerful implication is that every nonzero full obstruction-zero cap tower has some proper cap zero. This is opposite in direction to the minimal-counterexample normal form. |
| No cap-primitive tower supports a closing positive first-return circuit | Open conjecture | This is the proposed closure theorem, not a consequence of the proved circuit identities. |
| Prefix-weighted noncoprime energy | Pass | Exact weighted divisibility inequality. Any graph-theoretic consequence remains conditional on proving a suitable prefix-depth/divisibility relation. |

## Key proof checks

### 1. Positivity and integrality in cap descent

For $e^{(h)}=\mathbf 1_{\{L\ge h\}}$ and
$s^{(h)}=v^{\mathrm{temp}}(L)e^{(h)}$, put
$\xi^{(h)}=(\mathsf A_a^{\mathrm{br}})^{-1}s^{(h)}$. The deleted profile is
$\widetilde L=L-e^{(h)}$ and its source is

```math
\widetilde v=\frac{v^{\mathrm{temp}}(L)+s^{(h)}}2.
```

The cokernel character gives
$\xi^{(h)}\in\mathbb Z^u$ exactly when
$D\mid\operatorname{Char}_a(s^{(h)})$. Since
$\mathsf A_a^{\mathrm{br}}\equiv I\pmod2$,
$\xi^{(h)}\equiv s^{(h)}\pmod2$; the exact valuation law for $\eta$ gives the
same parity, so

```math
\widetilde\eta=\frac{\eta+\xi^{(h)}}2\in\mathbb Z^u.
```

The positive Green kernel and
$0\le s^{(h)}\le v^{\mathrm{temp}}(L)$ give
$0<\xi^{(h)}<\eta$: the superlevel is nonempty, and its complement is
nonempty because $\min_tL_t=0<h$. Hence
$0<\widetilde\eta<\eta$.

### 2. Exact valuation rigidity after descent

If $K$ is legal of height $G$ and an integral $X$ satisfies

```math
\mathsf A_a^{\mathrm{br}}X=2^{G-K},
```

then

```math
\nu_2(X_t)=G-K_t.
```

Indeed, if
$m=\min_t(\nu_2(X_t)-(G-K_t))<0$, choose an index attaining the minimum.
Legality makes the shifted term in the bridge equation divisible by one more
power of $2$ than the $-3X_t$ term, contradicting the valuation of the right
side. Thus every excess is nonnegative; the same equation then forces equality
at every index. This closes the compatibility step that was implicit in the
received deletion argument.

### 3. Minimal-height consequence

Cap descent preserves $(a,n,u)$, so it remains on the fixed row. If the
descended word had a proper temporal period $d<u$, its repeated block would
force $d\mid u$ and the corresponding physical length to divide $n$, contrary
to $\gcd(n,u)=1$. The same nontrivial row cannot descend to the trivial
$(2,1)$ object. Therefore a fixed-row primitive object of minimal positive
height has no vanishing proper cap obstruction.

### 4. First-return normalization

After the canonical top peel, every negative source entry is $-1$ at a top
entrance. Along the entered top component the normalized residual is negative
until the first positive source, and that first positive residual is one of the
three audited pin forms. The smallest possible normalized value is

```math
\frac{4-3}{3^2}=\frac19.
```

All later source terms are nonnegative, so extension to the next entrance
cannot lower the normalized first-return residual. This proves
$q_i^{\mathrm{FR}}/B_i\ge1/9$ without importing the separate additive
span-area formalism.

## Promotion decision

The passing material is promoted as CTF-R1 through CTF-R4 in
[`cap-tower-first-return-results.md`](cap-tower-first-return-results.md).
The universal descent and cap-primitive circuit exclusions remain explicitly
conjectural.
No canonical directions or state packet is changed by this audit.
