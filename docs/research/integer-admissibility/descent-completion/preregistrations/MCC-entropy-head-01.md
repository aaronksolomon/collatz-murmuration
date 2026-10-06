# Finite cheap-head entropy calibration — 01

Date: 2026-09-19. Status: preregistered before execution. User authorization:
continued targeted theory work with informative bounded probes. Primary owner:
descent completion; common-parent B2/B5 continuation after the audited pinned
root certificates. No word or orbit search is involved.

## Exact question and domain

Fix $(n,u,z)=(217976794617,137528045312,80448749305)$. Import its TRA-HC
membership and mechanical ceiling $m_{\mathrm{mech}}<2^{75}$. The pinned
certificate, TRA-S113 and S115 reduce every zero to first support $r\le43$
and first physical departure $s\le67$, in the 25-element set

```math
(\{2,5,8,10,13,16,18\}+19\{0,1,2,3\})\cap[0,67].
```

For each such $s$, determine its unique $r\in[1,43]$ with
$\lfloor rn/u\rfloor-1=s$ and $a_{r-1}=1$. On the exposed cheap-prefix
class $1\le M<2^{s-2}$, RR-R29 bounds support and rise by

```math
C=\min\{u-r,\lceil12(\Lambda_{n,u}-1)2^s\rceil\},\qquad
R=\min\{C,z-\lfloor rz/u\rfloor,\lceil9(\Lambda_{n,u}-1)2^s\rceil\}.
```

Use conservative upper bounds for these caps. Put $N=u-C>0$ and use the
uniform valid separation length $\ell=76$ in DX-R18 (since $2m_{\mathrm{mech}}<2^{76}$
and $152<n$). Certify the sign of

```math
\log N-\log153-76H(R/N),
```

where $H(p)=-2p\log p-(1-2p)\log(1-2p)$ for $p\le1/3$ and $H(p)=\log3$
otherwise. A strictly positive lower bound excludes that departure class;
a nonpositive upper bound only says this conservative test does not fire.
The $s=2$ cheap exposed class is already empty ($1\le M<1$); retain its
calibration with that explicit status.

Also record the simple analytic gate $\Lambda_{n,u}-1\le2^{-40}$,
without assuming it. No actual mechanical numerator or exponentially large
$2^n,3^u$ is constructed.

## Arithmetic, limits and durable records

Use 64 terms in the positive atanh series with exact rational remainder.
For logarithms of rational $x>0$, reduce $x$ to $2^k v$ with $1\le v<2$,
then combine bounds for $k\log2+\log v$ with correct endpoint ordering.
For $t=n\log2-u\log3$, require $0<t_{\rm lo}\le t_{\rm hi}<1$;
bound $\Lambda-1=e^t-1$ between $t_{\rm lo}$ and
$t_{\rm hi}/(1-t_{\rm hi})$. Ceil the upper endpoint for conservative caps;
preserve whether the lower and upper endpoints give the same ceiling.
Intervals for the margin must use outward rational arithmetic, not floats.

Exactly one row, 25 classes, no adaptive precision, no retries or extension;
ceiling 60 seconds. Stream each accepted row to CSV and JSONL and flush;
checkpoint counters and arguments after each row. Record all interval
numerators/denominators, caps, $N,R$, margin signs and the gate. Emit progress
at each stage/class with a separate wrapper heartbeat every two seconds.
Outputs: `working_data/descent-completion/mcc-barrier/entropy-01/`.
Launch detached via a recorded `screen` wrapper; stdout/stderr to its log.
Toy-only focused tests and independent saved-record verification precede
any mathematical promotion.

## Branch contract

| Discriminator | Preserved payload | Successor or terminal conclusion |
|---|---|---|
| All 25 class margins have positive lower bounds | Exact intervals and caps, full class coverage | B5 independent arithmetic/proof audit; if valid, exclude exposed cheap-prefix zeros on this row. General full-zero exclusion, non-cheap minimal parents and ER remain separate. Feed the scoped closure to joint-03. |
| Some margins are positive, others are non-firing | Complete excluded and remaining class sets, exact intervals | Exclude only certified classes; joint-03 receives the earliest surviving class and the explicit residual entropy inequality as the common-parent target. |
| All non-firing | All finite inequalities and exact gap bounds | Terminal limit of this 76-bit conservative calibration; joint-03 asks whether actual marker locations or the smaller actual separation length force additional loss. No claim of actual occupancy. |
| Sign interval straddles zero or arithmetic precondition fails | Exact interval/failed precondition | B5 determines whether the issue is precision or invalid scope; no automatic higher precision or promotion. Export exact undecided inequality. |
| Partial/interrupted | Accepted rows, counters and unstarted classes | Only completed certified classes may be used; remaining explicit classes stay unresolved. |

Expected adversarial outcome: later departure classes can retain sufficient
edit capacity; their exact remaining inequalities are the declared payload.
All-class exclusion is possible but is not assumed.
