# CR13 — joint structure and exact endpoint attainment

**Required intake:** Before substantive work, read and follow the
[IA structural heuristics](../../../reference/ia-structural-heuristics.md)
throughout the round. Revisit the relevant sections when changing approach.
Heuristics and open hypotheses remain distinct from proved premises.

Draft preparation r1, 2026-10-08, America/Los_Angeles.
Source baseline: `d6ae3f5ca64986bbd07fbb3394aa30e73502e5ff`.
Maintainer authorized preparation; this draft launches no researchers.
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

Confront fully absorbed content ($R=1$), sparse but diverging departures,
and coordinated service changes whose weighted effects cancel modulo $D_*$.
Large reduced denominator alone does not give large physical root spacing.
No individual-move theorem supplies the missing multi-coordinate bound.

A natural first discriminator is the set of endpoint residues attainable by
legal profiles subject to a **proved genuine-target structural restriction**.
An alternative invariant is welcome if it controls the same joint condition.
State the information retained and lost, target inclusion, prior comparison,
hard surviving branch and closure consequence before expanding the approach.

Rare-return local mechanicality is an optional alternate interface: every fixed
window is mechanical at density one along a hypothetical unbounded family.
It leaves sparse arithmetic correction uncontrolled. Quotient changes and rare
exceptions are different objects; any transfer between them requires proof.

## Outcome tree and next mathematical action

| Node / discriminator | Useful payload | Successor |
|---|---|---|
| C0: Does the proposed carrier retain the genuine target and a nonautomatic joint predicate? | Exact inclusion and dependency map, or the smallest missing predicate | If sound, C1; if reconstruction/automatic, C2 with the exposed free mode |
| C1: Can legal structured profiles attain the distinguished endpoint target? | Scoped nonattainment proof, attained-class restriction, or faithful accommodation | Nonattainment to C3 coverage; target survives to C2 |
| C2: What correlated freedom defeats the proposed restriction? | A proved accommodation/method boundary with declared omissions, or a new coupling lemma | Test that specific omitted attachment at C1; if this method class is delimited, record its terminal scope and switch representation |
| C3: Does the exclusion cover every retained stratum? | Exact coverage and residual-domain partition | Covered domain closes; uncovered branch returns to C1 with its precise surviving condition |
| Inactive selection, empty premise or underpowered count | Nonactivation proof and exact selector/weight debt | C0 on a new justified joint selector; never continue the old activation by renaming it |

An escape in a relaxation is evidence about that method, not an actual countercycle.
A few sample survivors do not prove a uniform method-impossibility theorem.
Each result must say what it removes from or reveals about the hardest retained
case. Constant sharpening requires a stated consequence for C1 or C3.

## One mathematical lead and fluid roles

Proposed fresh lead: **OTTER13**. The lead makes a mathematical attempt with
the team, then maintains the candidate/premise/dependency map in owned work.
It names the leading candidate, first vulnerable step, surviving freedom and
next discriminator. It requests independent and adversarial checks where those
change the decision. Selection for effort is not proof acceptance.

There is one mathematical lead in this team. Other researchers may construct,
challenge, generalize, audit or synthesize as the mathematics requires; no
permanent lanes, all-agent barrier or parallel command hierarchy is introduced.
An unavailable lead does not stop useful in-scope work. Follow the shared
contract's published-partial, acknowledgment, race and sustained-work rules.

## Cross-round interface, predecessor debt and resources

FR03 tests a fixed-row joint integer/phase/word/path conjunction. Send exact
parameterized lemmas or checked specializations directly to its lead and peers;
no constants or witness intersections transfer by analogy.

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

Status: draft until agreed launch/invocation freezes this direction. Independent
semantic and operations review of the actual setup remains a prelaunch gate.
