# CY01 selective intake

Prepared at source baseline `4a32408d541c233d764fd61f098b17f788d49a58`. Read the original statements for any claim you rely on. This is selection and status. It is not a theorem export.

## Read first

| What | Where | Why |
|---|---|---|
| The gap, named | [CLDC1/02](../lr03/2026-12-12-lr03-CLDC1-02-rev.md) §§1–2 | Root versus entrance as long division; the four channels, of which this round is channels 2 and 3. Read with the [LS01 report](../ls01/2026-12-13-ls01-CLDC1-03-int.md) §3, which corrects parts of that file |
| Common lift and its limits | [MISTRAL1/01](../ls01/2026-12-13-ls01-MISTRAL1-01-work.md) Propositions 1–5; [SIROCCO1/02](../ls01/2026-12-13-ls01-SIROCCO1-02-rev.md); [LS01 report](../ls01/2026-12-13-ls01-CLDC1-03-int.md) §§2–3 | What a common cover does and does not transfer |
| What the carry-free model proves | [CF01 digest](../cf01/2026-12-13-cf01-CLDC1-03-int.md) §§0–1; [VOLGA1/01](../cf01/2026-12-13-cf01-VOLGA1-01-work.md) §§3–4 | The least-element theorem, its proof, the two reasons it is decisive, and its integer comparison with both partners named |
| The control theorems | [LRNA-R7 and LRNA-R2](../../../direct-exclusion/actual-orbit-packing/results/LR03-native-alignment-results.md) | S5 translates R7's parity-spacing estimate first. R2's proof uses the Subspace Theorem and is not a target |
| The operator of F1 | [ZEPHYR1/01](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md) §4, [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md) | The maintainer's flagged object; reviewed |
| **What OO01 found, added 2026-12-15** | [OO01 digest](../oo01/2026-12-15-oo01-CLDC1-03-int.md) §§1–3; [BAIKAL1/01](../oo01/2026-12-14-oo01-BAIKAL1-01-work.md) §§7, 10; [TAHOE1/02](../oo01/2026-12-14-oo01-TAHOE1-02-rev.md) §2.3 | The three-place picture: forward digits at $x$, backward digits at $m$, coupled exactly by the degree; over $\mathbb Z$ the coupling is the carry. Conjecture E as the model's single-word non-divisibility. Siegel's numen as the integer form of the two readings |
| The steward's advice this round follows, and its revision | [Preparation record](../oo01/2026-12-14-oo01-CLDC1-01-prop.md) §2; [steward's review](../oo01/2026-12-14-oo01-CLDC1-02-int.md) | Source of the flagged points and of the common question |
| Pointwise two-base sources | [SIROCCO1/03](../ls01/2026-12-13-ls01-SIROCCO1-03-work.md) §§2–4 | Starting inventory for the common question, item 1, and S2. Unreviewed |

## Imports

| Import | Source | Status | What a seat must do |
|---|---|---|---|
| O1 decomposition, O2 top-carry rotation word, O3 detuning as a leading run | Direction, Objects | Steward; elementary; checked numerically; **unreviewed** | VEGA1 proves or corrects them first |
| K1 root, entrance and the long-division remainder | CLDC1/02 §1 | Elementary, unreviewed; author is the steward | Check before use |
| K2 common lift at every step | MISTRAL1/01 Proposition 1; SIROCCO1/01 §2 | Cross-family reviewed | Use with its invariant-set domain |
| K3 independence of residues | MISTRAL1/01 Proposition 2 | Reviewed and **restricted** to arbitrary residues | Do not apply to structured $\rho_W$ |
| K4 partner not canonical | MISTRAL1/01 Proposition 3 | Reviewed | Name the partner and convention |
| K5 delayed-carry window exactly $m$ steps | MISTRAL1/01 Proposition 5; SIROCCO1/01 §5 | Reviewed | Use |
| K6 carrying as a 2-cocycle; Witt carries | Isaksen 2002; CLDC1/02 §4.1 | Not inspected in full; Witt formula checked in LS01 | RIGEL1 opens the source |
| K7 carry-free theorems | CF01 digest; CF01 files | See the review table in the digest §4 | Use reviewed items; check the others |
| Unimodular eigenvectors in weight $x^s$, $s>1$, are cycles | ZEPHYR1/01 Lemma 5; BOREAS1-A(i) | Cross-family reviewed. Generic: OO01 direction, Lemma G1 | Use |
| K8 pointwise two-base theorems | SIROCCO1/03 | **Unreviewed; 2026 preprints unvetted** | Use the pre-2026 items; vet anything newer before building on it |

## External sources not yet opened in this program

| Source | What is known of it here | Who opens it |
|---|---|---|
| T. Stérin and D. Woods, "The Collatz process embeds a base conversion algorithm," arXiv:2007.06979 (short version RP 2020) | Abstract: rows are iterates in base 2, columns iterate the map in base 3; the process embeds base-3-to-base-2 conversion | RIGEL1 |
| J. Kari, "Cellular automata, the Collatz conjecture and powers of 3/2," DLT 2012, LNCS 7410, 40–49 | Abstract only (CLDC1/02 reference 1) | RIGEL1 |
| D. C. Isaksen, "A cohomological viewpoint on elementary school arithmetic," Amer. Math. Monthly 109(9) (2002), 796–805 | Secondary descriptions only | RIGEL1 |

## Repository priors to compare against

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition |
|---|---|---|---|---|
| Carry cost of the model's two facts (common question) | CF01 digest §1 names the two facts; the classical bound $n_{\min}<u/(q\Lambda)$; VOLGA1/01 §4 | Measurement | The difference stated as one sentence about carries | Candidate |
| Top-carry word as a rotation word (O2) | $\Lambda=\Omega$ in GTRA2 §1 and LRNA-R1; mechanical words in LRNA-R7 | Reformulation of a known identity, with a new object $\kappa$ | A statement about $\kappa$ and the parity word together that the identity does not give | Candidate |
| Carry translation of a known theorem (S5) | LRNA-R7 (elementary part); Steiner's one-valley theorem; LRNA-R2 (Subspace) | Translation | Which input the carry lacks, named | Candidate |
| Diagram functionals for $R$, $e$, $\Lambda$, $\Omega$ | None located | Open | A dictionary with one statement proved in it | Candidate |
| Common lift and transfer | MISTRAL1/01, SIROCCO1/01 | Reuse | Anything beyond automatic transfer, which is discarded | Reuse |
| Entropy limit on single residues | [CLDC1/01](../lr03/2026-12-11-lr03-CLDC1-01-rev.md) §2.1 | Method caution | A carry argument that is not an equidistribution argument | Note |
| Controls | [GTRA2 §12](../lr03/2026-12-11-lr03-GTRA2-01-rev.md), [PLIT1/01](../lr03/2026-12-09-lr03-PLIT1-01-work.md) | Control list | Name the step that fails | Reuse |
