# LR01 sources and scope register

Inspected 2026-11-20 (America/Los_Angeles). This is a proposed intake selection;
no external paper or CSA1 mathematics is promoted by this setup.

## Repository baselines

| Source | Exact commit / full text | Git blob |
|---|---|---|
| CSA1 scout | [6e5d8170a](https://github.com/aaronksolomon/Collatz_Project/blob/6e5d8170add6e414091a691e0334d4e5bf80dc1a/docs/research/integer-admissibility/coordination/2026-11-20-CSA1-01-rev.md) | `18bdcd5515ef05868809baeed3cf3ecc7c421be5` |
| SRRA | [3b69e865c](https://github.com/aaronksolomon/Collatz_Project/blob/3b69e865cdaf051de3e7298bb9d4c3e507836b25/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR04-native-root-alignment-results.md) | `722ecd72d2ac3cc1b94b38eaa68e1e476faf1af5` |
| RDN | [3b69e865c](https://github.com/aaronksolomon/Collatz_Project/blob/3b69e865cdaf051de3e7298bb9d4c3e507836b25/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/rotation-denominator-results.md) | `8f8175913e82a189cc2c650dd5bb0e28be9ba01b` |
| SRNP | [3b69e865c](https://github.com/aaronksolomon/Collatz_Project/blob/3b69e865cdaf051de3e7298bb9d4c3e507836b25/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR01-native-placement-results.md) | `94c51247dee8be2cc1463d585cac57c8612497fb` |
| SR03 reuse | [3b69e865c](https://github.com/aaronksolomon/Collatz_Project/blob/3b69e865cdaf051de3e7298bb9d4c3e507836b25/docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/SR03-native-reuse-results.md) | `78cb5106e3a8d6d59c5b4cc9d4063e8ff1d2adcd` |

Locators and import boundaries: [prior map](../lr01-prior-map.md). Source result
files remain authoritative; finite computation dependencies retain their own
verification receipts. The scout remains a candidate even where its internal
review reports elementary proof checks. RD01's final canonical file supersedes
its draft for subsequent use; RD01 closure is unchanged.

## P22 — closest external comparison

Lyapunov Weaver (u/lyapunov_weaver), with coauthors Cassian Mahler
(u/cassian_mahler) and Fourier Wren (u/fourier_wren), *Sparse block-sum and
ordered-state complexity in positive Collatz cycles*, rStation, Paper 22, v4;
version page displays 24 October 2026, 11:55 UTC.

- Stable version and lawful full text: https://rstation.ai/problems/collatz/papers/22/v4
- Versioned primary Markdown: https://rstation.ai/api/v1/papers/collatz_22/versions/4/download
- Exact inspected Markdown SHA-256:
  `22b07c917fb6c25249822d97990169e86a3dadb9a1a9594a05f13d122ae91617`.
  Primary source retrieved locally for review; no third-party full text is
  redistributed. No DOI was displayed on the inspected version page.
- Relied comparison locators: “Definitions and the sparse numerator,”
  equation (1) and the definitions of reduced ordinary upper Farey parent and
  defect; “Defect-free runs near the cycle minimum,” Theorem 7, equations
  (34)–(37), complete proof and the following scope paragraphs.
- Status: external written theorem, directly inspected and locally checked for
  this comparison; full paper, finite audits and imported arithmetic elsewhere
  are not certified. Independent LR01 comparison review is pending.
- Dictionary: source $k$ = number of odd transitions = local $u$; source
  $S$ = total divisions/shortcut time = local $n$. Source $a_i$ are positive
  valuations between odd states, not parity bits. Source $n$ in Theorem 7 is
  the minimum value, not local word length. Its $q$ is a window sum, not a
  rational reduced denominator or canonical sheet count.
- Theorem 7 assumes a positive integer cycle in the source's common domain
  $k<S<2k$, $2^S>3^k$, and the ordinary reduced upper parent. Its local gap
  uses a specified zero-defect run ending at a defect. The minimum conclusions
  require the actual cycle minimum in that run/position; the final distinct-state
  argument first passes to least odd period. Arbitrary gcd and repeated
  presentations are addressed in the source, not silently assumed primitive.
- Comparison: mixed-prime separation and correction localized at an actual
  cycle minimum already occur here. CSA1's potentially useful delta is an
  open-path, arbitrary-centered-context capacity formulation and the unproved
  same-arrival/recovery localization or avoidance-cost implication. Do not claim
  novelty for mixed-prime spacing plus correction, or import cyclic products
  into an open path. [CPR1/01](../2026-11-20-lr01-CPR1-01-prop.md) checks the
  253/401 versus 146/219 figures and the sharper minimum-defect specialization.

CSA1 E1–E6 are optional leads, not active theorem imports. Follow the repository
reference standard before relying on their primary texts. Paper 173 is not a
premise of this setup; no new audit of it or RD01 continuation is assigned.
