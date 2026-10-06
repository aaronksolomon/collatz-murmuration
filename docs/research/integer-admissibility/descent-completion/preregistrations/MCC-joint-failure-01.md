# Joint candidate-failure controls — 01

Date: 2026-09-18. Status: preregistered before research computation.
User authorization: current full-go common-parent theory campaign, including
bounded numerical information and adverse-outcome pivots. Governing scope:
[Direction 02](../directions/DC-directions-02.md), B4 and its successors.

## Predicate and model boundary

Fix $(n,u,z)=(27,17,10)$ and $D=2^{27}-3^{17}$.
For a legal parent $L$, define the exact available multiplier range
$1\le m\le\lfloor E(I(L))/D\rfloor$ and exhaust all nonempty proper
legal children $K<L$. A neutral hit has
$S_+(I(L)\setminus I(K))=mD$.

Primary discriminator: an exposed **nonzero-phase** parent with at least
three available multipliers, gcd of all occupied cell masses equal to one,
outside every TRA-S98 cap certified by the implemented uniform criterion
$2^{\tau_c+c}>m_{\mathrm{mech}}$, passing the active direct-exclusion
tests below, but having no neutral child at any available multiplier.
This would falsify only a phase-blind strengthening of the joint premise
package. It cannot falsify positive MCC or establish a positive full-zero
parent. The computation never applies RR-R18's integer-parent dynamics to
a rational control.

## Direct-exclusion tests and exact records

Let $b=\min\{r\ge1:2^r\ge3m_{\mathrm{mech}}+1/2\}$.
For $0\le h\le\max L$, put $\ell=h+b$. Whenever $\ell<n$, test
injectivity of actual cyclic length-$\ell$ parity factors among physical
starts with DX-R17 effective height at most $h$. Also run the existing
DX-R3 odd-start localized factor test at its exact rational thresholds.
A primary witness requires all tests to pass and at least one physical
test to contain two or more starts at length strictly below $n$.
Record every tested level, selected starts, distinct factors, collisions,
and rational threshold. A vacuous bound or singleton test is not active.
Record DX-R17 occupancy and unweighted dyadic-mass slacks as diagnostics.

Preserve each parent, word, phase, mass, exposure, multiplier count, cell gcd,
cap memberships and selection disposition. For every accepted legal child,
stream its profile, word, phase, removed mass and boundary/neutral status.
For every multiplier retain hit count and witness, closest legal masses
below/above its target, signed defects and corresponding children.
Only complete enumeration licenses absence of a neutral child. Check the
mass dictionary and exact proper-removal maximum against $E(I(L))$.
Record neutrality of the empty child separately: absence among nonempty
proper children alone is not full phase-minimality for a nonzero-phase parent.
The occupied-cell gcd $g$ only forces $g\mid m$ (since $\gcd(g,D)=1$);
nonunit gcd does not itself certify absence unless $m_{\max}<g$ or another
explicit divisibility exclusion applies.
Cap membership here uses the stated uniform certificate only; it does not
test the sharper exact-span sufficient condition from TRA-S98's discussion.

## Fixed panel and resource ceiling

P0: the supplied carry-5 parent and child from `neutral_pair_control()`,
then `cap_ideal(row,c)` for the least certified cap parameter. Deduplicate
profiles but preserve selection labels. The pair must recover its known
carry-5 containment; the completed cap enumeration must agree with its
no-neutral-child certificate. A missing cap is recorded explicitly.

Only if P0 yields no primary witness, P1 performs twelve legal-growth
attempts with seed zero: four attempts each at 15, 20 and 25 occupied cells,
in that order. Each step chooses uniformly from sorted currently addable
cells; the resulting parent distribution is not uniform. No rejection
sampling based on neutrality. Save every attempt, including duplicates.
All P0 parents are analyzed; P1 descendant enumeration is required only
for parents passing the primary preconditions. Other P1 parents retain
their exact diagnostic rejection and are not classified by neutrality.

Ceilings: at most 15 distinct selected parents; 100,000 child records per
parent; 1,000,000 accepted child records overall; 300 seconds total research
execution. Progress and durable checkpoint intervals are at most two seconds
or 256 child records, whichever comes first. A checkpoint includes parent
identity, current child profile/ordinal, counts, selection RNG state and
current target hit/nearest records. The deterministic iterator and last
accepted ordinal allow reproduction of any interrupted prefix.

## Branch dispositions

| Discriminator | Preserved payload | Successor / conclusion |
|---|---|---|
| Supplied pair or cap contradicts its exact certificate | Complete conflicting records and code hashes | Stop interpretation; audit model/code before further phases. |
| Primary nonzero-phase witness exists | Complete all-child spectrum, all-target table, active DX checks and cap exclusions | B3: the stated phase-blind premise package is insufficient; theory must identify the missing absolute-integer condition. |
| Every eligible completed parent has a neutral child | Exact child and multiplier for each; declared coverage | Finite positive calibration only; B2 seeks a symbolic explanation without silently expanding the sample. |
| No eligible parent or only non-firing tests | Failed-premise counts and explicit collision/threshold records | Terminal underpowered panel; B3 receives the exact excluding premise as the relaxation question. |
| Complete failure occurs only in certified caps or outside the unit-gcd primary domain | Complete spectrum; distinguish a cap certificate, proved gcd exclusion, and merely nonunit gcd | Typed secondary control; claim a known exclusion only where its certificate fires. P1 runs only under its declared gate. |
| Time/record ceiling or interruption | Streamed rows and last checkpoint | Partial outcome; only completed parents have attainment/absence decisions. |
| Any positive full-zero control is found | Exact numerator/divisibility and parent records | Pause substantive interpretation for independent verification. |

Expected near-worst outcome: complete failure survives the joint tests or
appears only for known cap/gcd reasons. No proposed zero-specific bridge is
presumed false from such controls. No outcome is promoted as an empirical
result merely because it is exact.

## Execution and ownership

The collector is `tools/probe_mcc_barrier.py`, with pure helpers in
`collatz/mcc_barrier.py` and focused tests. Launch detached with `screen`;
stdout/stderr and append-only records go to
`working_data/descent-completion/mcc-barrier/probe-01/`.
Exact command, session, code hashes and terminal counters are recorded in
the [campaign manifest](../../../../../working_data/descent-completion/mcc-barrier/notes/barrier-summary.md)
before launch. Use a new output directory; never overwrite an earlier run.
One factual ledger entry closes the numerical round. Any Bokeh visualization
and tables describe only this finite typed panel and link the raw records.
