# CF01 selective intake

Prepared at source baseline `c2cca336bcea4498aae6cbf6883207bd25c728ba`. Read the original statements for any claim you rely on. This is selection and status. It is not a theorem export.

## Imports

| Import | Source | Status | What a seat must do |
|---|---|---|---|
| K1–K3 of the direction | [CLDC1/02 §§5.1–5.3](../lr03/2026-12-12-lr03-CLDC1-02-rev.md#5-can-channel-1-close) | Unreviewed; author is the steward | Check independently before use |
| K4 exact counts | [CLDC1/02 §5.4](../lr03/2026-12-12-lr03-CLDC1-02-rev.md) and [run record](../lr03/2026-12-12-lr03-CLDC1-02-files/run.md) | Candidate evidence; three programs agree for $u\le16$, one program beyond | Reproduce any row you rely on |
| K5 orbit search | [CLDC1/01 §6.3](../lr03/2026-12-11-lr03-CLDC1-01-rev.md#63-exploratory-computation) and [run record](../lr03/2026-12-11-lr03-CLDC1-01-files/run.md) | Candidate, non-exhaustive | Verify the $u=48$ cycles directly before using them as a control |
| K0 termination for $m=x+1$ | References 2–3 of CLDC1/01; a four-line proof is displayed in [MISTRAL1/01 Proposition 3](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md) | External source inspected at abstract level only. The displayed proof was spot-checked by the steward, which is not a review | Check the displayed proof; read the source before relying on a bound |
| Entropy limit | [CLDC1/01 §2.1](../lr03/2026-12-11-lr03-CLDC1-01-rev.md#21-entropy-fewer-words-than-residues) | Elementary remark, unreviewed | Use as a caution on methods |
| The carry-free partner of $3x+1$ is not canonical | [MISTRAL1/01 Proposition 3](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md), accepted with scope in [SIROCCO1/02 §1](../ls01/2026-12-13-ls01-SIROCCO1-02-rev.md); summary in the [LS01 report §3](../ls01/2026-12-13-ls01-CLDC1-03-int.md) | Added 2026-12-13 after LS01. Cross-family reviewed | Any transfer line to the integers must name the partner $m$ and the digit convention. A common cover alone transfers nothing: $3x+1$ shares one with $T_{x+1}$ and with $T_{x^2+x+1}$. "Carries deleted" in CLDC1/01 §6.1 holds for the digit set $\{0,1\}$ only |

## Repository priors to compare against

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition |
|---|---|---|---|---|
| Cycle classification on rows of $T_m$ over $\mathbb F_2[x]$ | None located. A keyword search of `docs/research` at `59cf37f` for function-field and $\mathbb F_2[x]$ work found only external post titles and the RH toy in CRH1/01 §2. | Orthogonal control | Any proved statement | Candidate; owner per seat |
| One-valley and bounded-valley classification in the model | [LRNA-R2](../../../direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md#lrna-r2) and its Steiner comparison | Model analogue | The model answer and the hypothesis that differs | Note with transfer line |
| Single-residue avoidance on shallow rows | [CRH1/01 §5.1](../lr03/2026-12-01-lr03-CRH1-01-rev.md) (population below the modulus) | Same limit, different ring | A pointwise mechanism | Candidate |
| Controls for any structural argument | [GTRA2 §12](../lr03/2026-12-11-lr03-GTRA2-01-rev.md), [PLIT1/01](../lr03/2026-12-09-lr03-PLIT1-01-work.md) | Extends the control list | Name the step that fails in the model | Reuse |

External literature on polynomial Collatz maps with multipliers of degree two or more was not surveyed. "None located" above is a repository statement only. A seat that relies on novelty must search.
