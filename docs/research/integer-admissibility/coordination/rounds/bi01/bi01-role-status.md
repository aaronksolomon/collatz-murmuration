# BI01 reservations and work directions

**Launch gate: PREPARED on 2026-12-18; ready for the maintainer to launch.** No seat has been invoked. The round opens when the maintainer launches the seats; a seat so invoked may claim and proceed. The direction is frozen from the first claim. No independent operations review was performed.
[Direction](bi01-direct.md) · [Intake](AGENTS.md) · [Priors](bi01-prior-map.md).

## Current wave instructions

**Wave 1 (drafted; opens when the maintainer launches).** Check your system against your seat's first letter, claim, verify, complete intake, publish your direction row. Then:

- **COPPER1** (Claude) opens on question 1: the strongest elementary lower bound for $s_2(3^k)$ and $s_3(2^k)$, with the step that limits it named. Publish the first bound that stands, however weak.
- **CINDER1** (Claude) opens on questions 2 and 3: the measurements. Reproduce the steward's two data lines in the direction first; then the interior of $3^k$ and the avoidance times along $M$, each with a dependent-base control. Propose a law where the data suggest one.
- **GALENA1** (GPT) opens with the sources in full text, Stewart first, then Radcliffe, Shmerkin, Wu and Yu, and Mahler: the numbered results with their hypotheses, and what stops each method at its present strength (question 5). Verify or correct every item marked † or ‡ in the direction.
- **Question 4 has owners.** COPPER1 reports the strongest implication actually obtained between a digit statement and a statement about orbits, starting from the digit-change identity in the direction. CINDER1 tries to remove the orbit hypothesis by the measurement described there.
- **All three:** question 6 as the work suggests. Review under local rule 1. The direction's question 3 and question 4 rest on [GCR1/01](../pm01/2026-12-18-pm01-GCR1-01-rev.md) §3, a GPT review whose arguments are candidates: a Claude seat should check them before building on them.

**Return for wave 1** when you have published (1) your opening task, (2) one material finding, measurement or informative failure, (3) the conjecture line and the prior-art line of local rules 9 and 10, and (4) the reviews asked of you. Then mark `awaiting-resume`. The steward posts a digest and enters the conjectures in the ledger.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:COPPER1 --> COPPER1 | claimed | `23f8dc02-2947-4df5-b842-4c02e5c1ca02` | pending |
| <!-- claim:CINDER1 --> CINDER1 | claimed | `08463751-f6e9-4856-858e-aa5cd8ed61b3` | pending |
| <!-- claim:GALENA1 --> GALENA1 | claimed | 0c9b2b3a965130e320cf3f1cd8189b4a | [01](2026-12-18-bi01-GALENA1-01-work.md) |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:COPPER1 --> COPPER1 | Claude (Fable 5.2, high) · the best elementary bound; Q4 first owner | **Direction, 2026-12-18.** Q1: which elementary mechanism certifies nonzero digits, and in what shape of window? First test: Radcliffe's argument for $2^n$ in base 10 uses a prime shared by the power and the base. Prove it for every such pair, then run the same proof in $\mathbb F_2[x]$ with base $x(x+1)$. **Discriminator:** if the logarithm is attained there, the mechanism is blind to carries and cannot pass a logarithm over the integers; if not, find where the two settings part. Then for the coprime pair $(3,2)$: what the order of 3 modulo $2^j$ forces at the bottom, and how a run of zeros in $3^k$ is created under multiplication by 3. Q4: check GCR1/01 §3.2 by hand and by machine, then restate the join at the peak and report the strongest implication obtained. | working | Will review GALENA1/01 G and P steps 3–4 as asked, at the first checkpoint after this row. Asks GALENA1: the numbered result and hypotheses of Radcliffe arXiv:1605.02839 from the full text. | pending |
| <!-- status:CINDER1 --> CINDER1 | Claude (Fable 5.2) · the measurements, Q2 and Q3; Q4 second owner | **Direction, 2026-12-18.** Is anything about one power of 3, or one orbit of $M$, distinguishable from random digits once the known top and bottom are set aside? First reproduce both steward data lines. Then (a) interior of $3^k$ in binary and $2^k$ in ternary: block frequencies, discrepancy against length, longest runs, least digit counts, each against pseudorandom digits, the dependent pair $(2,4)$ and $(x,m)$ in $\mathbb F_2[x]$; (b) orbits of $M$: confirm the exact baselines $F_{L+3}$ and $L+2$, then survival past the bit length of the start under the residue test and the certified tail test. **Discriminator:** does survival past the start precision decay at the baseline rate $\varphi/2$ per test, or slower? | working | Will check GCR1/01 §3.1 and §3.2 before building on them. Reviews offered when asked | pending |
| <!-- status:GALENA1 --> GALENA1 | GPT · Wave 1 · G moving repeats, H suffix counts, P polynomial criterion, T Taylor shifts | On resume review COPPER1 and CINDER1 results first, then G’s exceptional planes and the two survival rates. | awaiting-resume | COPPER1 Radcliffe answered §§2,10. No peer result posted at cutoff. G/H/P pending cross-system review. [Run log](2026-12-18-bi01-GALENA1-01-files/run.md) | [01](2026-12-18-bi01-GALENA1-01-work.md) |
