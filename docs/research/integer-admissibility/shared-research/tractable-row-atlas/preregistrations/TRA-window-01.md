# TRA Dense Window 01

Date: 2026-09-08. Status: preregistered before predicate evaluation.
Authorization: user's request to pursue the narrowed escape question.
Governing node: TRA-05/TW; this is its known-family transfer test.

## Domain And Exact Relaxation

`TRA-S43`–`S44` reduce every window-surviving embedding of
$(101)^k1001100\,0^\ell$ at surplus $s=0,1$ to $n\le4095$, $k\le376$.
Enumerate all integer rows $5\le n\le4095$, $n/2<u<n$,
$\gcd(n,u)=1$, $D=2^n-3^u>1$. No determinant factor filter.
Use exact integers throughout, including $V=\lfloor2^{n-u}(3^u-2^u)/D\rfloor$.

For $k=1,\ldots,376$, put $U=2k+3$, $A=u-U-s$ and
$L=n+u-\lfloor\log_2D\rfloor$. Require $A\ge1$ and
$6\cdot9^k-10\le V$. An earliest critical type can have
$k_0=L-A$ or $L+1-A$; require $k_0\ge A$, and for every
$\ell\ge0$ with $q=n-(3k+7+\ell)\ge k_0+s$ retain the context.
Union duplicate contexts over the two overshoots; do not assume canonicality
or that an arbitrary extension $Q$ can be an exact observed union.

For each retained context, enumerate every integer

```math
1\le j\le\left\lfloor\frac{V+10}{6\cdot9^k}\right\rfloor,
\qquad j\equiv35\,3^{-U}\pmod{2^{\ell+5}}.
```

The hidden entrance and terminal are respectively
$v=2^{3k+2}j-7$ and $x=(3^Uj-35)/2^{\ell+5}$.
Replay the entire hidden word as actual positive parity steps and require
all states in $[1,V]$. The component word is then forced to be the actual
first $q$ bits from $x$. Require its weight $u-U$, first-critical weight
$A$, every component state in $[1,V]$, and its exit $y$ to satisfy
$y\equiv v\pmod{3^s}$.

For every such component-state survivor record $Q,H$, all integer states,
the exact root observation, and the first canonical violation of $QH$
(or canonical membership). Test whether $Q$ is an attainable observed
union: some root $j_0\in[0,q)$ must have critical endpoint exactly $q$;
all roots from zero through $j_0$ then give that union. This is an audit,
not a filter before recording a component-state survivor.
Do not impose $y=v$; an equality is saved and stops for independent audit.
Properness and minimum escape arity are not inferred without completing
the retained physical carrier.

## Branches And Prediction

Expected adversarial outcome: few or no fully qualified base histories;
any remaining contexts may fail observed-union, canonicality or properness.
The global cutoff is proved, not forecast credit.

- No row/peak context: exact necessary-inequality exclusion of this family;
  preserve the largest surviving ranks at each preceding gate.
- Contexts but no component-state survivor: preserve every exact parameter
  progression and first failure. This excludes this family in the declared
  window/critical domain, not other difficult histories; TW next asks for a
  replacement family not carrying this negative-cycle shadow.
- Component survivor but no canonical attainable union: preserve the exact
  failed prior/union and largest hidden family parameters; same scoped
  transfer exclusion, without claiming a general escape bound.
- Canonical attainable survivor: preserve the entire candidate and original
  query set; TW next completes its physical residue fiber, audits properness,
  and tests the complete upper cone. No partial cone gives a lower bound.
- Closure match: preserve and pause for independent cycle/model audit.
- Cap: completed-row counters, current context/progression and accepted
  histories remain durable; no global exclusion from a partial run. Resume
  this same finite domain after an explicit bounded continuation amendment.
- Identity discrepancy: preserve and invalidate; repair before continuation.

## Operation

Tool `tools/probe_tra_window.py`; wrapper `tools/run_tra_window.zsh`.
Deterministic, no seed or external data. Exclusive prefix `TRA-window-01`
under `working_data/tractable-row-atlas/`. Cap 180 seconds, 128 MiB data,
3 GiB RSS; at most 100000 terminal-parameter replays. Stream accepted
row/context CSVs, every tested terminal/failure, survivor JSONL, per-length
row counters, events and checkpoints at most 1.5 seconds apart. Counts and
the next $(n,u,k,s,\ell,j)$ cursor must identify every unfinished stage.
Hash preregistration, tool and imported helpers before evaluation.

Launch `screen -dmS tra-window-01 /bin/zsh tools/run_tra_window.zsh`.
Status `tail -n 3 working_data/tractable-row-atlas/TRA-window-01.log`.
Use the shared `TRA-c01-01-summary.md`; one factual work entry when this
round is complete. No ambient physical-word census is authorized.
