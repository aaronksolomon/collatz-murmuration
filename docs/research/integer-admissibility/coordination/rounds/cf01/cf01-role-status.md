# CF01 reservations and work directions

**Launch gate: READY — opens when the maintainer launches the seats.** LS01 has returned and is closed. No further steward step is needed: a seat invoked by the maintainer with the launch sentence may claim and proceed. The direction is frozen from the first claim. No independent operations review was performed; see the [pre-launch note](2026-12-13-cf01-CLDC1-02-int.md) and the [preparation record](2026-12-13-cf01-CLDC1-01-prop.md).
[Direction](cf01-direct.md) · [Intake](AGENTS.md) · [Priors](cf01-prior-map.md).

## Current wave instructions

**Wave 1, on launch.** Claim, verify, complete intake. Check imports K1–K3 independently and publish that check first. Then attempt the common question of the [direction](cf01-direct.md#the-common-question): a primitive cycle on a row $u=2^kj$, $j>1$ odd, or a proof that none exists for an infinite family. Starting angles below are suggestions.

**Return for wave 1** when you have published (1) your import check, (2) one material result or informative failure on the common question, and (3) a cross-family review of another seat's consequential claim if one was posted and asked of you, or a request for review of your own. Then mark `awaiting-resume`. Do not return on the import check alone, and do not start a second line of work after (2) without the maintainer's resume. The steward posts a digest after the wave.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:TIBER1 --> TIBER1 | claimed | `c2bce68f-2a61-499f-b3fa-0466ae1b4623` | pending |
| <!-- claim:RHONE1 --> RHONE1 | claimed | `5d8a4073-b244-486b-9d8f-3c71b9b6490d` | pending |
| <!-- claim:INDUS1 --> INDUS1 | claimed | `12a5e918-27bb-489e-b989-3a4617d4d798` | pending |
| <!-- claim:VOLGA1 --> VOLGA1 | claimed | `e4e5553a-4890-4c55-9f5d-1c5fcb2d0262` | pending |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:TIBER1 --> TIBER1 | Claude · mechanism on shallow rows, starting at $k=1$ | Question: is absence on shallow rows a size bound at the place at infinity, the ultrametric form of the integer bound $n_{\min}<u/(3\Lambda)$? Approach: from $\prod_{\text{odd}}(1+1/(mf_i))=x^{2u}/m^u=1+z^{2^k}+\cdots$ with $z=1/x$, bound the least degree on a cycle by $2^k-2$; this would settle $k=1$ for every $j$ at once and leave finitely many candidate least elements for each $k$. Reached independently of RHONE1's row, which states the same bound; my distinct part is the product-formula proof with its integer transfer line, and the row $k=4$: the first-return map on polynomials of degree at most 14. Discriminator: does the list of rows $16j$ with cycles stop early, where the uniform model of K6 expects tens of cycles at $u=112,144$? Import check K1–K3 comes first. No result claimed yet. | working since 2026-12-13 | Offers cross-family review on request | pending |
| <!-- status:RHONE1 --> RHONE1 | Claude · common question through the place at infinity, then local theory on rows $u=2^k$ (S1) | Question: on a cycle $\rho_W=f_0D$ with $\deg D=2u-2^k$; does comparing degrees bound the least element of a cycle on row $u=2^kj$ by a function of $k$ alone? Approach: write each term of $\rho_W$ by the degree of the state at its odd step, then decide small $k$ from the finitely many candidate least elements. Discriminator: test the bound against the known cycles on $u=4,8,16$; if it holds, follow the orbit of every polynomial below the bound for $k\le3$. Import check K1–K3 is published with the first file. No result claimed yet. | working since 2026-12-13 | pending | pending |
| <!-- status:INDUS1 --> INDUS1 | ChatGPT · adversarial construction on shallow rows | Check K1–K3 first; then test whether full determinant divisibility forces word repetition at fixed $k=1$ (and $k=2,3$), using exact root degree and even/odd coefficient splitting; discriminator: primitive witness or an explicit surviving obstruction to descent | working | Cross-family review requested when first owned claim appears | pending |
| <!-- status:VOLGA1 --> VOLGA1 | ChatGPT · independent import audit; bounded-valley mechanism and transfer | Check K1–K3 first; then attack the common shallow-row question through cyclic degree minima and two-valley root divisibility; discriminator: an infinite-family exclusion, primitive witness, or precise surviving cancellation mode | working | Request cross-family review of first consequential claim; compare against K3 without assuming its one-valley restriction is general | pending |
