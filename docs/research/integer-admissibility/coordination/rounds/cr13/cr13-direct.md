# CR13 — joint structure and exact endpoint attainment

Final direction r3, adopted and frozen 2026-10-09, America/Los_Angeles.
Source baseline: `d6ae3f5ca64986bbd07fbb3394aa30e73502e5ff`.
Maintainer approved adoption; the frozen blob and independent checks are in
the [adoption and review receipt](../cr13/2026-10-09-cr13-CPR1-03-int.md). Worker chats require assigned invocation.
Local intake: [contract](AGENTS.md), this direction, [board](cr13-role-status.md)
and [prior map](cr13-prior-map.md). Mathematical sources are read by dependency.

## One focused question

> What prevents one legal departure profile from satisfying both the
> integer-forced structure and its exact endpoint target, and what precise
> coordinated freedom survives if a proposed obstruction does not prevent it?

The target remains generic positive integer cycle exclusion. Every worker begins
an independent substantive attempt on this same joint question. Methods are open:
arithmetic, dynamics, combinatorics, geometry, traces, filters and other
representations are available. The quotient/FIFO language is a reviewed starting
interface, not a prescribed representation.

New marginal counts alone are insufficient as a round outcome. A useful partial
must change attainable joint configurations, identify a nonredundant coupling,
or expose the exact surviving freedom and missing genuine predicate of the
proposed method. A full contradiction is not required for the first partial.

## Genuine target and accepted starting interface

Use one nontrivial positive odd integer cycle of least odd period $u$, with
actual exponents $e_t\ge1$, $n=\sum_{t<u}e_t$, $z=n-u$,
$D=2^n-3^u>0$, and a canonical maximum-walk rooting:

~~~math
2^{e_t}X_{t+1}=3X_t+1,\quad X_u=X_0,\quad u<n<2u,\quad
E_t=\sum_{j<t}e_j,\quad m_t=\lfloor tn/u\rfloor,\quad
L_t=m_t-E_t\ge0,\quad L_0=L_u=0,\quad
DX_0=\rho(L).
\tag{CR13-T1}
~~~

No canonical-root/minimum identification, determinant primality, reversed
integrality or special exponent alphabet is assumed. Retain source basin/size
guards wherever an imported bound uses them.

The exact [IAQH common context and R1–R3](../../../results/IA-quotient-closure-results.md)
provide the following coordinates on that same word. Put
$a=\gcd_t(e_t-1)\ge1$, $z=ak$, $b_t=(e_t-1)/a$:

~~~math
q_t=\lfloor tk/u\rfloor,\quad c_t^{(q)}=q_{t+1}-q_t,\quad
r_t=\lfloor tak/u\rfloor-aq_t,\quad
L_t=r_t+aH_t,\quad b_t=c_t^{(q)}+H_t-H_{t+1},
\quad
H_0=H_u=0,\ H_t\ge0,\ H_{t+1}\le H_t+c_t^{(q)}.
\tag{CR13-T2}
~~~

Full $H$ reconstructs the word. If exploring the larger divisor-$a$ legal
lattice, impose $\gcd b=1$ before claiming exact gap gcd $a$.
Let $\rho_0$ be the quotient-mechanical baseline numerator. Define

~~~math
S(H)=\sum_{t<u}\sum_{h=1}^{H_t}
2^{t+a(q_t-h)}3^{u-1-t},\quad
Q=2^a-1,\quad C=\gcd(D,Q),\quad R=Q/C,\quad
D_*=D/C,\quad A_0=\rho_0/C.
\tag{CR13-T3}
~~~

The single exact endpoint equation is

~~~math
A_0-RS(H)=D_*X_0,\qquad \gcd(R,D_*)=1.
\tag{CR13-T4}
~~~

Its target congruence and secondary root ladder are equivalent views.
Endpoint integrality supplies the full positive integer cyclic profile; least
period remains a separate word predicate except at the proved quotient-coprime
primitivity interface. All basin/root restrictions must apply to the same
profile. Cancellation of automatic $C$ is not a second arithmetic cost.

On the IAQH-R6 domain $u\ge512$, $X_t>2^{71}$, the accepted uniform floor is
$C_q=\#\{t:H_t\ne H_{t+1}\}=\Omega(\sqrt{u/\log u})$, with the explicit finite
inequality at its source. IAQH-R7 restricts single-service and common-batch
resonant descents; arbitrary simultaneous moves are not classified.

## Hard case and proposed first discriminator

Confront **minimal physical-root spacing $R=1$** through two distinct mechanisms:

~~~math
a=1\Longrightarrow Q=C=R=1,\quad D_*=D;\qquad
a>1,\ R=1\Longleftrightarrow Q\mid D.
\tag{CR13-T5}
~~~

The first is automatic and includes prime $D$ with the full remaining modulus;
the second is nontrivial Mersenne absorption. Neither may be dropped to obtain
a generic conclusion. Also retain sparse but diverging departures and coordinated
service changes whose weighted effects cancel modulo $D_*$. Large reduced
denominator alone does not give large physical root spacing.
For $D_*=1$, the congruence is vacuous; the exact equality, legal profile,
positive root and period conditions remain. Apply this branch only at its
licensed domain, without bypassing stronger imported large-period bounds.
No individual-move theorem supplies the missing multi-coordinate bound.

A natural first discriminator is the set of endpoint residues attainable by
legal profiles subject to a **proved genuine-target structural restriction**.
An alternative invariant is welcome if it controls the same joint condition.
State the information retained and lost, target inclusion, prior comparison,
hard surviving branch and closure consequence before expanding the approach.

Rare-return local mechanicality is an optional alternate interface. On IARR-R5's
fixed-shell and basin domain, for each fixed window length $R$, a proportion
$1-o(1)$ of cyclic $R$-blocks of the **IARR second-level return sequence $b_j$**
is mechanical along a hypothetical family with $u_k\to\infty$.
This supplies no uniform statement for growing windows or the original exponent
sequence, and leaves sparse arithmetic correction uncontrolled. Quotient changes
and rare exceptions are different objects; any transfer between them requires proof.

## Outcome tree and next mathematical action

| Node / discriminator | Useful payload | Successor |
|---|---|---|
| C0: Does the proposed carrier retain the genuine target and a nonautomatic joint predicate? | Exact inclusion and dependency map, or the smallest missing predicate | If sound, C1; if reconstruction/automatic, C2 with the exposed free mode |
| C1: Can legal structured profiles attain the distinguished endpoint target? | Scoped nonattainment proof, attained-class restriction, or faithful accommodation | Nonattainment to C3 coverage; target survives to C2 |
| C2: What correlated freedom defeats the proposed restriction? | Strongest jointly compatible survivor and exact missing gate | C2a for a broader connector, or C2b for constructive method-class escape |
| C2a: Can a broader correlated invariant constrain the retained target? | New residue, placement, genealogy or other coupling with sound inclusion | C1 in the new representation; preserve the strongest survivor of the old one |
| C2b: Does a constructive family escape the declared observation/cancellation class? | A generator/nonemptiness proof, jointly realized gates, quantitative deficit and method-class scope | Terminate only that class; export its first missing attachment to a broader C0 |
| C3: Does the exclusion cover every retained stratum? | Exact coverage and residual-domain partition | Covered domain closes; uncovered branch returns to C1 with its precise surviving condition |
| Inactive selection, empty premise or underpowered count | Nonactivation proof and exact selector/weight debt | C0 on a new justified joint selector; never continue the old activation by renaming it |

An escape in a relaxation is evidence about that method, not an actual countercycle.
A few sample survivors do not prove a uniform method-impossibility theorem.
Each result must say what it removes from or reveals about the hardest retained
case. Constant sharpening requires a stated consequence for C1 or C3.

C2a/C2b are choices, not a mandatory sequence. A quick defeat should broaden
the connector or representation, rather than trap the team in that particular
restriction. New invariants, dualities and other early mathematical structures
are welcome when their new joint question and strongest prior are clear.
Reconstruction defeats a claimed compression benefit, not all full-information
analytic arguments.

## Constructive escape as a principal outcome

A proved constructive method limit may be the main outcome of this round.
Specify the parameter domain, a generator and nonemptiness proof, which genuine
predicates the **same witness** satisfies, the first omitted gates, hardest
covered stratum and precise finite/uniform/asymptotic/conditional scope.
Compare against the strongest rational or local-integer control, not an easy
weaker surrogate. Prime-family asymptotics require their own existence premise;
no infinite prime supply is assumed.

For an endpoint-nearness diagnostic, specify a licensed integer root domain
$\mathcal X$ and candidate-selection rule. Define $\mathcal X$ from stated,
independently licensed root restrictions, not from endpoint attainment. Do not
assume every integer in it admits a genuine profile; endpoint-dependent
restrictions must be stated separately as conditional predicates.
If $\mathcal X\cap\mathbb Z$ is empty,
report that. Otherwise one possible diagnostic is

~~~math
d_{\rm end}(H;\mathcal X)=
\min_{x\in\mathcal X\cap\mathbb Z}|A_0-RS(H)-D_*x|.
\tag{CR13-T6}
~~~

Record the exact defect/residue as well as physical discrepancy $d_{\rm end}/D_*$
and root-window size. Small normalized error with a huge modulus is weak
evidence; this diagnostic is optional and is not an independent obstruction.
At $D_*=1$, test exact root/legal conditions rather than invent a modular gate.
Report actual integer successor/valuation and cyclic predicates separately
from merely legal rational periodicity.

A family surviving necessary tests shows room for a method to fail. Use
likelihood/density language only relative to an explicit candidate distribution,
conditioning event, validated frequency and baseline, with unchecked gates
stated. It does not give an unconditional probability of a nontrivial cycle.

## One mathematical lead and fluid roles

Mathematical lead: **OTTER13** (fresh reserved lineage). The lead makes a mathematical attempt with
the team, then maintains the candidate/premise/dependency map in owned work.
It names the leading candidate, first vulnerable step, surviving freedom and
next discriminator. It requests independent and adversarial checks where those
change the decision. Selection for effort is not proof acceptance.
Preserve a serious orthogonal representation through the leading candidate's
first adversarial challenge; agreement alone must not narrow the mathematics.

There is one mathematical lead in this team. Other researchers may construct,
challenge, generalize, audit or synthesize as the mathematics requires; no
permanent lanes, all-agent barrier or parallel command hierarchy is introduced.
An unavailable lead does not stop useful in-scope work. Follow the shared
contract's published-partial, acknowledgment, race and sustained-work rules.

## Cross-round interface, predecessor debt and resources

FR03 tests a fixed-row joint integer/phase/word/path conjunction. Send exact
parameterized lemmas or checked specializations directly to its lead and peers;
no constants or witness intersections transfer by analogy.

This is a local direct-exclusion collaboration within
[IA17 X-COMPAT/X-ARITH/X-INTEGER](../../../directions/ia-directions-17.md#42-direct-exclusion).
Scoped failures and coverage debts can export to
[COVER/V-TRANSFER/C-MODEL](../../../directions/ia-directions-17.md#43-certificates-shared-laboratories-and-transfer)
under its [scale/transfer discipline](../../../directions/ia-directions-17.md#5-scale-handoff-and-compute-selection).
These are selected scientific references, not extra mandatory startup documents
or an amendment of the full IA portfolio.

The [prior map](cr13-prior-map.md) separates accepted imports from CR12's held
selected-packet, doubled-row and control claims. Those remain preserved
predecessor debts. A candidate needing one must rederive or independently
audit that dependency; preparation does not close CR12 or promote it silently.

CR13 keeps CR12's resource boundary: after explicit active invocation, bounded
local supporting checks are allowed under the shared contract with an owned
files/run.md prerecord. No central search or resource expansion is launched.
Long/open-ended computations, installations, paid calls and external
jobs require separate authorization. Preparation permits inspection, writing
and mechanical document checks only.

Status: adopted and frozen. Independent semantic/operations dispositions are
recorded in the adoption receipt. Preserve these bytes; any substantive mission
replacement requires an agreed successor direction. No worker is invoked by
file publication.
