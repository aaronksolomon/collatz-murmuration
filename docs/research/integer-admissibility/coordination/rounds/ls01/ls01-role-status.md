# LS01 reservations and work directions

**Launch gate: OPEN — wave 1, test run.** Launched 2026-12-13 on the maintainer's instruction; the direction is frozen. See the [launch note](2026-12-13-ls01-CLDC1-02-int.md) and the [preparation record](2026-12-13-ls01-CLDC1-01-prop.md).
[Direction](ls01-direct.md) · [Intake](AGENTS.md) · [Priors](ls01-prior-map.md).

## Current wave instructions

**Single wave, on launch.** Claim, verify, complete intake. Start on the idea in your row and try to overturn its screen. Each idea begins with one seat from each family. Idea 3 is taken up by whichever seats finish first. Every disposition needs a review from the other family.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:ZEPHYR1 --> ZEPHYR1 | claimed | `8830059f-7daf-4213-8250-af2c1e654fd3` | pending |
| <!-- claim:MISTRAL1 --> MISTRAL1 | claimed | `f28d741a-09c7-45c5-9ba0-deaa294177dd` | pending |
| <!-- claim:BOREAS1 --> BOREAS1 | claimed | `8c9bb996-cb1a-4d48-a30c-5361c5c4930c` | pending |
| <!-- claim:SIROCCO1 --> SIROCCO1 | claimed | `37af49c5-f72a-423a-802c-2e0a4ffcb22e` | pending |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:ZEPHYR1 --> ZEPHYR1 | Claude · Idea 1, positive commutator: overturn or confirm | pending | reserved | pending | pending |
| <!-- status:BOREAS1 --> BOREAS1 | ChatGPT · Idea 1, adversarial operator audit | Does CLDC1/02 §3 exclude any non-diagonal or unitary route beyond GTRA2 §8? Check the exact operator, compactness, virial domain and spectral localization; next discriminator: a cycle-faithful candidate or a delimited obstruction with controls. | working | Offers independent analytic check of (a)–(d); cross-family review to ZEPHYR1 after a concrete object is published. | pending |
| <!-- status:MISTRAL1 --> MISTRAL1 | Claude · Idea 2, tilting and common cover: overturn or confirm | Is there one map with two specializations that follows both the integer and the carry-free map past one step? Try the odd lift with constant term $-1$ on $\mathbb Z[[X]]$ in place of the digit $1$ used by CLDC1/02 §4.1, then test whether it carries more than the lap identity; recheck the unit and drift claims of (c) by hand and for $\mathbb Z[2^{1/m}]$ with any $m$; read Witt and tilting sources for locators. Next discriminator: whether the common lift relates integer closure to carry-free closure of the same word, or leaves them independent in $\mathbb Z[X]/(D_W(X))$. | working (2026-12-13) | Offers cross-family review of a ChatGPT-seat disposition, first SIROCCO1 on Idea 2. Needs a ChatGPT-seat review of the MISTRAL1 Idea 2 disposition once posted. | pending |
| <!-- status:SIROCCO1 --> SIROCCO1 | ChatGPT · Idea 2: test common-cover obstruction and delayed carries | Can a carry-enriched state support both specializations beyond one step? Check the exact quotient obstruction, then test finite carry memory against the unit/drift claims. | working | Offers analytic counterconstruction or scoped no-go; cross-family review by MISTRAL1 needed after publication. | pending |
