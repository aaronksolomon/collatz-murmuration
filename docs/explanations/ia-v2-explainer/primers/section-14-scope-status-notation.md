## §14. Scope, status, and notation

> **Status: Mixed.** This section does not introduce a new theorem. It records
> which conclusions in the explainer are proved, which use finite
> computation, which are conditional, and where the two branches developed
> in this explainer stop.

The RE, V2, and RT frameworks now provide several exact descriptions of
integer admissibility. Their scopes are different. An identity proved for an
arbitrary element of a quotient ring is not automatically a statement about
a legal bridge. A statement about a legal bridge is not automatically a
positive repayment theorem. A necessary condition for a hypothetical cycle
is not a cycle exclusion. These distinctions are part of the mathematical
content, rather than editorial cautions added after it.

### How to read the status labels

The document uses five claim-level status types.

- **Proved** means that a derivation establishes the claim for every object
  satisfying the displayed hypotheses. Imported theorems remain limited by
  their own hypotheses.
- **Computer-assisted proved** means that an exhaustive, reproducible
  computation establishes a finite statement on an exact stated domain. It
  is a proof of that finite statement, not evidence for an unrestricted one.
- **Conditional** means that the displayed implication is proved after an
  additional hypothesis. The condition is not silently asserted.
- **Empirical** means that a finite or sampled computation reports an
  observation without proving the corresponding general statement. No
  empirical claim is used as a theorem in this explainer.
- **Open** or **conjectural** identifies a required statement for which the
  current repository has no proof. A proved identity followed by a
  conjectural preservation step remains an open route overall.

**Mixed** is a section-level summary used when one section records claims of
several types. **Proved framework** means proved with a scope qualifier; it
is not a sixth claim-level status.

“Formal” is a scope word, not a weaker proof status. The formal RT identities
are fully proved over their rings and modules. The limitation is that their
inputs may be arbitrary algebraic representatives, while the Collatz
application requires representatives arising from legal bridges and often
requires positivity as well.

Status attaches to a complete statement, including its quantifiers. For
example, an exhaustive classification at one row can be
computer-assisted proved while the same classification over all rows remains
open. A conditional corollary can be proved as an implication while its
extra premise is unknown for the intended family. Conversely, a theorem does
not become empirical merely because finite computation was used to discover
it, provided the displayed proof no longer depends on that computation.
Throughout this section, the domain column is therefore part of the result,
not supplementary commentary.

### The established spine

The results used in Parts I and II have the following scope.

| Result group | Exact conclusion | Domain |
|---|---|---|
| ML-R4 and RE-R1 | $\operatorname{coker}A_w\cong\mathbb Z/D\mathbb Z$ and the physical obstruction/carry classes | every rooted positive-$D$ word |
| RE-R2 | integral monodromy splitting is equivalent to integer admissibility | the same rooted word domain |
| RE-R3 | lifted determinant height and the Laurent-section character; the arithmetic evaluation criterion in the coprime case | every legal canonical bridge; the criterion requires a coprime row |
| RE-R4 | exact Knight quotient and Laurent-ideal membership test | every coprime positive-$D$ row |
| RE-R5 | odd-phase elimination and the bridge-gauge representative | legal canonical bridges in the canonical odd-step root |
| RE-R6 | six exact realizations of one obstruction class | the legal, canonical, coprime positive-$D$ overlap, at a canonical odd-step root |
| V2 boundary theorem | primitive lossless boundary and unique integral quotient when admissible | nonzero legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 orbit recovery | a separate positive quotient recovers the odd orbit by exact $2$-valuations | nonzero integer-admissible legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 packing theorem | gap divisibility and coefficient-norm lower bounds | nonzero least-period integer-admissible legal bridge on a coprime row with $0<z<u$ and $D>0$ |
| V2 Corollary 5.7 | $\liminf K/\sqrt u\ge\sqrt{\log_2 3}$, conditional on $\log(1/\delta)=o(\sqrt u)$ | a sequence of coprime rows with $0<z<u$ and $D>0$, carrying nonzero least-period integer-admissible legal bridges, with $u\to\infty$ |
| V2 Corollary 5.8 | the same asymptotic lower bound, with the $\delta$ hypothesis verified by Laurent's estimate | a hypothetical sequence of coprime nontrivial positive cycles of least period, with $u\to\infty$ |
| V2 low-rank theorem | zero and legal singleton bridges do not give nontrivial positive cycles | every positive-$D$ row, with separate coprime and noncoprime proofs |

Least period is material in the packing branch: it supplies full support of
the boundary quotient and rules out a repeated shorter word. Section 9 gives
the full asymptotic hypothesis and its caveats. Corollary 5.7 is a conditional
necessary complexity statement for the specified bridge sequences;
Corollary 5.8 specializes it to hypothetical coprime least-period cycle
sequences by importing Laurent's two-logarithm estimate. The coprime
singleton exclusion separately imports the published Laurent and Eliahou
bounds. Those imports do not enlarge the domains stated in the table.

### The RT ladder

RT begins with an all-row formal connector and then adds legality or
positivity in explicitly narrower domains. RT-R1–RT-R6 connect directly to
the mechanisms explained in §§11–13. RT-R7–RT-R16 are included below as
scope-only pointers to later results in the RT source; their specialized
terminology is not needed for the preceding argument and is not developed
into additional primer sections here. RT-R14 and RT-R14a are then singled
out because they locate the finite fixed-lift frontier summarized below.

| Results | What is established | Scope boundary |
|---|---|---|
| RT-R1–RT-R4 | cyclic transfer, twisted-sheet ring, Green factorization, two-boundary reconstruction, and primewise routing | formal integral algebra for every positive-$D$ row |
| RT-R5 | rational profile, parity residue, positive source, and compressed carry in one commuting representative square | every legal bridge |
| RT-R6 | augmentation/cofactor cancellation and periodic carry structure | algebraically unrestricted; legal interpretation is an additional constraint |
| RT-R7 | finite pin–lift descent | bounded nonnegative cyclic circuits |
| RT-R8 | sheet boundary equals the cyclic derivative of the block-defect language | concatenated endpoint-zero legal reduced blocks |
| RT-R9 | integral sheet potential, quantized work, and a short decoder | cofactor-admissible defect vectors; boundary clauses use the RT-R8 domain |
| RT-R10 | interval-transfer hull and positive-cost exclusions | nonnegative circuits with an exact positive-weight budget |
| RT-R11 | first exact height-two wall crossing | computer-assisted proved on every reduced closest positive row with $2\le u_0\le306$ (187 rows), with exhaustive $(23,14)$ classification |
| RT-R12 | lifted-cylinder seam factorization | legal reduced-block tuples; full modulus uses the positive fixed-point interpretation |
| RT-R13 | four-quantum legal carry closure and envelope | maximum-walk legal blocks; basin corollary imports verification below $2^{71}$ |
| RT-R14 | early divergence; under full gluing, a deterministic finite constant-seam map | bounded-height legal reduced blocks satisfying the constant-seam equations; the finite-map clause additionally uses the bounded fully glued positive lift state |
| RT-R14a | cyclewise lift constancy and reduction to finitely many fixed-lift maps | the narrower RT-R14 fully glued positive state space |
| RT-R15 | exact positive top-layer peel identity | positive dense repayment; positivity-preserving absorption remains conjectural |
| RT-R16 | reduced mechanical ceiling and fixed-lift smoothing consequences | fully glued positive states; one exclusion clause imports IA-R7.3 and the verified basin |

The RT-R14a reduction locates a particularly concrete residual problem. On a
directed cycle the lift is constant, so each surviving state lies in one of
finitely many fixed-lift maps. A fixed point represents a constant-block
proper power. The unresolved part is the exclusion of directed cycles of
length at least two in those maps. This reduction is exact, but it does not
itself show that such cycles cannot occur.

### The V2 and RT frontiers described here

The coprime V2 branch and the all-row RT branch stop for different reasons.

In the coprime branch, the legal boundary polynomial has an integral quotient
with full support, and gap packing imposes strong finite and asymptotic
conditions. The remaining high-complexity bridge range is nevertheless broad.
The existing inequalities do not exclude every legal bridge in that range.

In the RT branch, the all-row algebra is exact, the two signed boundaries are
jointly complete, and later results impose legal finite-state, seam, work, and
smoothing constraints. What is missing is a universal rigidity theorem that
couples those signed boundaries to the reconstructed legal positive source.
Split exactness and primewise completeness cannot supply positivity: both
boundary operators take differences and therefore create signs.

The principal open tasks within these two branches are consequently:

- exclude the remaining general coprime bridge families, or find a stronger
  invariant that controls the permitted high-$K$ range;
- retain legality, positivity, reconstruction, and packing strength
  simultaneously in the noncoprime boundary theory;
- exclude nontrivial directed cycles in the finite fixed-lift maps;
- prove a positivity-preserving absorption step for the RT-R15 peel, or
  replace that induction route.

None of the results in this explainer proves Collatz cycle nonexistence.

![Result-and-scope map grouping the established RE, V2, and RT results and the remaining open boundaries.](../figures/fig12_proof_roadmap.png)

*Figure 14. Current result-and-scope map. The boxes group results by proved
scope; their adjacency records the organization of the program, not an
implication graph. Dashed boxes mark boundaries that remain open.*

### Notation by layer

The following groups are more useful than one alphabetical list. Each layer
links back to the section where its objects are first explained in full.

| Layer | Symbols |
|---|---|
| [Row and word](../ia-v2-explainer.md#section-1) | $(n,u)$: row length and odd-step count; $z=n-u$: zero-step count; $D=2^n-3^u$; $w$: rooted binary word; $\rho(w)$: translation numerator |
| [Physical obstruction](../ia-v2-explainer.md#section-2) | $A_w$: cyclic branch operator; $\mathfrak o(w)=[\mathbf w]$; $\kappa$: physical carry; $\operatorname{coker}A_w$ |
| [Monodromy](../ia-v2-explainer.md#section-3) | $M_w$: triangular affine monodromy with off-diagonal entry $\rho(w)$; an integral invariant complement exists exactly when $D\mid\rho(w)$ |
| [Coprime Knight coordinate](../ia-v2-explainer.md#section-4) | $\gamma$ in RE and $\xi$ in V2: the scalar Knight unit; $\mathscr K_{n,u}=\mathbb Z[Y,Y^{-1}]/(Y^u-2,Y^n-3)\cong\mathbb Z/D\mathbb Z$; $\mathcal P_L$: Laurent section |
| [Bridge gauge](../ia-v2-explainer.md#section-5) | $L=(L_t)_{t=0}^{u}$ with terminal anchors $L_0=L_u=0$; $a_t$: mechanical increments; $\boldsymbol\gamma=(\gamma_t)$: actual zero-gap vector; $\mathfrak h_t=r_t+uL_t$: lifted determinant height; $F(L)$: bridge numerator; $M_{u,z}=F(\mathbf0)$: mechanical numerator |
| [Coprime profile and boundary](../ia-v2-explainer.md#section-7) | $r_t=tz\bmod u$; $\pi$: inverse residue permutation; $H_r=L_{\pi(r)}$; $M=\max H_r$; $d_r=2^{M-H_r}$; $K$: number of linear plateaux; $\mathcal V_L(X)$: positive profile; $Q_L^\partial(X)$: signed boundary |
| [Integral factorization](../ia-v2-explainer.md#section-8) | $\mathcal A=\mathbb Z[X]/(X^u-2)$; $\mathfrak r_{n,u}=2X^z-3$; $W(X)$: explicit cofactor with $\mathfrak r_{n,u}W=D$; $B_{Q_L^\partial}$: signed boundary quotient used in packing; $B_{\mathcal V_L}$: positive profile quotient used in orbit recovery |
| [Scalar row size and packing](../ia-v2-explainer.md#section-9) | $\delta=D/2^n$; $m_i$: occupied-to-occupied spacings; $\lVert B\rVert_p$: coefficient norms |
| [Reduced row and sheets](../ia-v2-explainer.md#section-11) | $d=\gcd(n,u)$; $(n_0,u_0,z_0)=(n,u,z)/d$; $\mathsf U=2^{n_0}$; $\mathsf V=3^{u_0}$; $D_0=\mathsf U-\mathsf V$; $S_d=D/D_0$ |
| [Twisted-sheet ring](../ia-v2-explainer.md#section-11) | $\mathscr K_d$; $S$: formal sheet variable; $Y$: reduced-position variable; $c u_0+k z_0=1$; $S^\sigma Y^r$: integral sheet/residue basis; $h=2S^cY^{z_0}-3$; evaluation sends $S\mapsto\sigma_D=\mathsf V\mathsf U^{-1}$ and $Y\mapsto\gamma=2^{c-k}3^k\pmod D$ |
| [Green factorization](../ia-v2-explainer.md#section-12) | $W_{\mathrm{in}},W_{\mathrm{out}}$; $W=W_{\mathrm{in}}W_{\mathrm{out}}$; $hW=D$ |
| [Two-boundary complex](../ia-v2-explainer.md#section-13) | $Q_Y=(Y-1)V$; $Q_S=(S-1)V$; $\delta_{\mathrm{curl}}(P,Q)=(S-1)P-(Y-1)Q$ |

Several collisions deserve explicit attention. The scalar Knight unit
$\gamma$ is not the zero-gap vector $\boldsymbol\gamma$. The formal sheet
variable $S$ is not the integer cofactor $S_d$. The ring element $V$ in
$hU=V$ is not the reduced-row scalar $\mathsf V=3^{u_0}$. Part I's Laurent
$Y$, Part II's polynomial $X$, and Part III's reduced-position $Y$ belong to
different ambient rings; §13 identifies $X$ with the Part III $Y$ only after
the coprime specialization $d=1$. Part II's cofactor $W(X)$ is likewise
distinct from the total RT Green cofactor
$W=W_{\mathrm{in}}W_{\mathrm{out}}$.

Rooting conventions also carry mathematical information. A rooted word fixes
a starting position; its cyclic rotations form a necklace. Scalar
coordinates may change by a unit under rotation even though vanishing does
not. The canonical odd-step root is used when an exact representative, rather
than only its unrooted obstruction, is compared across RE coordinates.

### Reading paths

For the class-level obstruction, read §§1–2 and §6, using §§3–5 for the
individual coordinates. For the coprime exclusion mechanism, read §§1,
5, and 7–10. For the noncoprime transfer framework, read §§2 and 11–13 before
this status section. Section 1 supplies the compact handoff needed here; V1
contains the full original derivations and historical constructions.
