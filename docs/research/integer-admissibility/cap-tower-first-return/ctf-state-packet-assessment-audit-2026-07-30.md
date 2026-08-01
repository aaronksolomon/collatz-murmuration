# CTF State-Packet Assessment Audit

Date: 2026-07-30

Status: completed claim, scope, and symbol reconciliation

Source:
[`ctf-overall-assessment-theory-return-2026-07-30.txt`](./snapshots/ctf-overall-assessment-theory-return-2026-07-30.txt)

Governing evidence boundary:
[`IA State Packet 07`](../state-packets/ia-state-packet-07.md)

Current CTF results:
[`cap-tower-first-return-results.md`](./cap-tower-first-return-results.md)

## 1. Audit Outcome

The response gives a useful high-level account of the present CTF program,
but it does not supply a new proof with hypotheses and derivation suitable
for results-file promotion. Its durable contribution is a strategic
assessment:

```math
\text{the unresolved positive-}D\text{ branch is a global same-bridge
compatibility problem, not a demonstrated local-contraction problem.}
```

That assessment belongs in the work ledger. All exact mathematical and
finite claims in the response are either already promoted, require a scope
repair, or have since been superseded by a stronger audit.

## 2. Symbol Reconciliation

The snapshot is byte-exact and retains damaged parenthetical display math.
Audited CTF prose uses the following translations.

| Received use | Audited use | Disposition |
|---|---|---|
| row $((n,u))$ | row $(n,u)$ | Formatting repair only |
| $(D)$ | $D=2^n-3^u$ | Canonical |
| bridge $(L)$ and height $(H)$ | $L$ and $H=\operatorname{ht}(L)$ | Canonical after typing |
| plateau count $(K)$ and height $(M)$ | $K(L)=\operatorname{plat}_{\mathrm K}(L)$ and $M(L)=\operatorname{ht}(L)$ | Use only in the IA-R8 context |
| top-component count $(m)$ | $m_{\mathrm{top}}(L)$ | Prevents collision with generic circuit length |
| excess $(\varepsilon)$ | $\varepsilon_{n,u}=n-u\log_2 3$ | Canonical total row excess |
| response $(\eta)$ on $D<0$ | signed response $\eta^{\mathrm{sgn}}$ or positive magnitude $\mu=-\eta^{\mathrm{sgn}}$ | Required by NDC-R1--NDC-R2 |
| carry source $(q)$ | $q_{\mathrm{dig}}^{(B)}$ or $q_i^{\mathrm{FR}}$, according to context | The two source families must not be conflated |

The response introduces no new project-wide symbol. In particular, its
local proper-window radius and asymptotic notation remain local and require
their hypotheses at every use.

## 3. Claim Dispositions

| Received claim group | Disposition | Audited boundary |
|---|---|---|
| affine return map, rational fixed point, and $D\mid\rho(w)$ integer criterion | Already proved | IA-R1/IA-R2 and the canonical cycle formulation |
| legal bridge to minimal cap-primitive tower to coupled top debt to positive first return | Accurate conditional architecture | Each arrow retains the exact positive-$D$, coprime, binary-strip, integrality, primitivity, and minimality hypotheses of CTF-R1--CTF-R3 |
| CTF-C1 or CTF-C2 would close the minimal terminal branch | Open strategic interface | Neither implication is proved |
| exact full low-digit code is profile-rigid | Already proved | CTF-R5a at the amplitude-clearing canonical depth |
| non-elementary $(011,111,(2,1,-3))$ excursion exists at arbitrary scales in the integral CTF-R5 branch | Rejected as stated | The object is a local affine/rational countermodel; CTF-E5 finds six decorated nonintegral specimens, while CTF-R5a gives zero canonical-depth integral carry |
| admissibility forces $K(L)(M(L)+\log u)=\Omega(u)$ | Already proved with hypotheses | IA-R8 requires a coprime positive-$D$ legal, nonzero, integer-admissible, least-period sequence with $u\to\infty$ |
| $m_{\mathrm{top}}(L)+\operatorname{ht}(L)\le z+1$ | Already proved with hypotheses | CTF-R3 positive integral first-return branch |
| all $5{,}874$ low-height circuits are excluded with observed radius at most $6$ | Existing finite evidence | RT-E1 only on $\mathcal P_{\mathrm{LH}}$; no row-uniform radius |
| bounded first-return graph has no directed cycle “among $777{,}777$ edges and two million states” | Existing finite evidence after wording repair | CTF-E2 has $472{,}222$ retained states and $777{,}777$ edges; $2{,}000{,}000$ is the state-value ceiling, not the state count |
| relaxed catalog and state-unbounded rank-one/rank-two tests find no positive circuit | Existing finite evidence | CTF-E3--CTF-E4 only on the ten-row arc catalog; rank at least three and new arc types remain open |
| no proper or full cap zero in the small-row census | Existing finite evidence | CTF-E1 on exactly $1{,}552{,}622$ bridges in $\mathcal L_{10}$; the full-zero antecedent of CTF-C1 is empty there |
| RT-R16 excludes the noncoprime fully glued branch through reduced length $114{,}208{,}327{,}603$ | Already proved conditional | The input is $n_0$, not full row length $n$; the claim also imports the verified basin below $2^{71}$ |
| displayed large-$u$ asymptotic for $Y_{n,u,H}$ | Valid only after adding an asymptotic regime | It follows when $\varepsilon_{n,u}/u\to0$; “large $u$” alone does not force this |
| a controlled failure witness depending on height, top-component count, or decorated atom type would make CTF tractable | Strategic proposal | No existence or uniform-complexity theorem is supplied |
| the $-17$ word gives an exact negative cycle and exposes cone orientation | Correct but already superseded locally | The negative-$D$ workspace independently proves the oriented character, sign audit, and exact specimens as NDC-R1--NDC-R6c |

## 4. Amplitude Asymptotic Repair

CTF-R3b defines

```math
Y_{n,u,H}
=
\frac{2^{H-1}}
{3(2^{1/u}-1)(2^{\varepsilon_{n,u}/u}-1)}.
```

For a sequence with $u\to\infty$ and
$\varepsilon_{n,u}/u\to0$,

```math
2^{1/u}-1\sim\frac{\log2}{u},
\qquad
2^{\varepsilon_{n,u}/u}-1
\sim
\frac{\varepsilon_{n,u}\log2}{u},
```

and therefore

```math
Y_{n,u,H}
\sim
\frac{2^{H-1}u^2}
{3(\log2)^2\varepsilon_{n,u}}.
```

This is an algebraic consequence of the existing exact bound, not a new CTF
result. If $\varepsilon_{n,u}/u$ does not tend to zero, the second
linearization is unavailable, so the response's unqualified “for large
$u$” wording is insufficient.

## 5. Promotion Decision

No new CTF result code is created. The exact positive-$D$ claims already
exist as IA-R8, RT-R16, CTF-R1--CTF-R5a, RT-E1, and
CTF-E1--CTF-E5. The negative-$D$ content is already stronger and properly
scoped in the separate NDC results file.

The strategic synthesis is retained in
[`cap-tower-first-return-work-05.md`](./cap-tower-first-return-work-05.md).
No results file, empirical-results file, theory-result index, canonical
directions, debt matrix, state packet, TODO, or broader navigation update is
warranted by this assessment.
