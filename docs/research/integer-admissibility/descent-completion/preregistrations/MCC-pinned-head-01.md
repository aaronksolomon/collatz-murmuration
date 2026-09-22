# Pinned mechanical-head roots — 01

Date: 2026-09-19. Status: preregistered before research execution.
User authorization: continued coordinated theory work with informative bounded
probes. Primary owner: descent and completion, common-parent direction B2/B5.
The finite obligation is TRA-S116's necessary root list for
$\operatorname{PrefDown}_{25}$, including the two TRA-S118/S119 root fibers.

## Exact domain and question

Retain the complete TRA-HC domain:

```math
n=u+z,\quad0<z<u,\quad\gcd(u,z)=1,\quad D=2^n-3^u>1,\quad
u\ge64,\quad19/12<n/u<65/41,\quad m_{\mathrm{mech}}<2^{75}.
```

TRA-S116 gives every full zero in $\operatorname{PrefDown}_{25}$ a root in
the following fixed list, without requiring the optional lower root bound:

```math
x_{\mathrm{base}}=\frac{7005\,2^{70}-1568693}{7153},\qquad
x^{(i)}=x_{\mathrm{base}}+i2^{71},\qquad i=0,\ldots,15.
```

Trace these sixteen integers in increasing $i$, using the physical map
$T(x)=(3x+1)/2$ for odd $x$, $T(x)=x/2$ otherwise. At each prefix length
$N\ge1$, let $A_N$ count odd departures. Seek the first witness

```math
65A_N\le41N.
```

This would contradict a canonical full-zero root on the stated strip:
its repeated legal word has $nA_N-uN\ge0$ for every $N\ge0$, whereas
$u/n>41/65$. The repeated-word argument, rather than an assumption $N<n$,
licenses a witness at any tested length. Reaching state 1 is a separate
exact exclusion certificate because every listed root exceeds 2 and a
periodic positive trajectory through 1 stays in the cycle $1,2$.
Neither argument assumes general Collatz convergence.

No other roots, row sweep, sampling, or adaptive extension. The fixed list
overcounts any candidates already rejected by the actual mechanical ceiling
or a ternary condition; retaining them keeps the certificate self-contained.

## Ceilings, records and checks

At most 4,096 transitions per root, 65,536 total, 4,096 bits per integer
state, and 30 seconds. Stop each root at its first density witness or state 1.
Record any repeated state separately; an unexpected nontrivial cycle halts
the entire run for independent audit. A root/time/size ceiling preserves the
observed prefix and an explicit unresolved disposition. No automatic retry.

Before launch, verify source arithmetic (integer division, distinct positive
roots), freeze source hashes and record the exact detached `screen` command
in the operational manifest. Unit tests may use only small known toy orbits;
do not execute the sixteen research trajectories before launch.

Outputs belong under `working_data/descent-completion/mcc-barrier/pinned-01/`.
Stream every transition to CSV/JSONL with root index, initial root, prefix
length, departure parity, resulting state, odd count and signed density
$65A_N-41N$. Flush accepted rows and checkpoint current root, state, counts,
arguments and source hashes during execution. Emit flushed progress at least
every two seconds and at root boundaries. An interruption must leave a usable
partial certificate. Save exact per-root summaries, elapsed time and total
counters; combined stdout/stderr goes to a durable log.

Independently verify the recorded transitions, first witness, candidate
formula, root coverage and uniform-strip implication. A reviewed short exact
certificate may be promoted only if it discharges this named necessary root
obligation; generic finite convergence is not itself a new result.

## Branch contract

| Discriminator | Durable payload | Successor or terminal conclusion |
|---|---|---|
| All sixteen roots have density or state-1 witnesses | Exact first witnesses and full replayable prefixes | B5 independently checks the certificate; if valid, conclude $\operatorname{PrefDown}_{25}\cap\mathcal Z_{u,z}=\varnothing$ on precisely TRA-HC, closing both S118 root fibers there. Feed this scope correction into the next theory handoff. |
| Some roots are certified, others meet a ceiling | Certified subset plus every unresolved final state and prefix | Exclude only the certified fibers. Export the remaining explicit root set and the question whether its future density must cross $41/65$, or whether an independent legal-head/tail condition excludes it. No larger trace is automatic. |
| Unexpected repeated nontrivial positive cycle | Complete cycle segment, root path and exact transitions | B5 halts interpretation; independently verify least period and relation to the stated canonical class before any mathematical promotion. |
| Formula, parity, reconstruction or counter disagreement | Both values and exact root/prefix | B5 model audit; no exclusion until corrected and independently rechecked. |
| Interrupted before completing the list | Accepted rows and precise completed/unstarted root indices | Terminal partial scope; preserve the same explicit unresolved-root question. |

Expected outcome: ordinary forward trajectories eventually give density or
state-1 witnesses, but no such outcome is assumed and no untested prefix is
used. This is a finite test of already pinned integer roots, not a search over
all legal words or evidence for general MCC.
