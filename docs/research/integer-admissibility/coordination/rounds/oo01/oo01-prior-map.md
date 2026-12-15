# OO01 selective intake

Prepared at source baseline `4a32408d541c233d764fd61f098b17f788d49a58`. Read the original statements for any claim you rely on. This is selection and status. It is not a theorem export.

## Read first

| What | Where | Why |
|---|---|---|
| CF01 wave-1 digest | [CLDC1/03](../cf01/2026-12-13-cf01-CLDC1-03-int.md) | The state this round starts from, including corrections to CF01's own direction |
| The orbit of $b$ and the renormalisation | [RHONE1/01](../cf01/2026-12-13-cf01-RHONE1-01-work.md) §6 and Lemma 6; [RHONE1/02](../cf01/2026-12-13-cf01-RHONE1-02-rev.md) §§2, 4 | The route named for L1 |
| Residual theorem for rows $8j$ | [VOLGA1/01](../cf01/2026-12-13-cf01-VOLGA1-01-work.md) §7 | Why $b$ is the only remaining least element |
| Census, long classes, literature | [TIBER1/01](../cf01/2026-12-13-cf01-TIBER1-01-work.md) §§5–7, 10 | Rows $16j$, the failure of the uniform model, Nichols and Matthews–Leigh as read by extraction |
| The operator of F1 | [ZEPHYR1/01](../ls01/2026-12-13-ls01-ZEPHYR1-01-work.md) §4 (Lemmas 4–6), [BOREAS1/01](../ls01/2026-12-13-ls01-BOREAS1-01-work.md) §2, [BOREAS1/02](../ls01/2026-12-13-ls01-BOREAS1-02-rev.md) | The maintainer's flagged object; reviewed |
| The steward's advice this round follows, and its revision | [Preparation record](2026-12-14-oo01-CLDC1-01-prop.md) §2; [steward's review](2026-12-14-oo01-CLDC1-02-int.md) | Source of the flagged points F1–F4 and of the two lines L1, L2 |

## Imports

| Import | Source | Status | What a seat must do |
|---|---|---|---|
| C1 least-element theorem | INDUS1/01 §2.1, VOLGA1/01 §3.1, RHONE1/01 Theorem 1, TIBER1/01 Theorem 2 | Cross-family reviewed (RHONE1/02; TIBER1/01 §9) | Use |
| C2 rows $2j$, $4j$ | INDUS1/01, VOLGA1/01 | Cross-family reviewed | Use |
| C3 residual at $k=3$ | VOLGA1/01 §7; RHONE1/01 Proposition 5 | Reviewed in RHONE1/02; the horizon $u>10^7$ is from TIBER1/01 run 7, single seat | Reproduce the horizon before quoting it |
| C4 Frobenius doubling | RHONE1/01 Lemma 6 | **Not reviewed.** Owed since CF01 wave 1; assigned to CF01 wave 2 (INDUS1) | Check the CF01 board for the review before relying on it; if none has landed, check the four-line proof yourself and say so |
| C5 renormalisation families | RHONE1/01 §6 | **Observed, not proved, not reviewed** | Treat as a conjecture to prove or refute |
| C6 orbit statistics | TIBER1/01 §5, RHONE1/01 §6, RHONE1/02 §2, steward spot check | Candidate evidence, three programs | Reproduce any number you rely on |
| C7 rows $16j$ census | TIBER1/01 §§6–7 | **Single seat, not reviewed** | Review before building on it |
| C8 Nichols (arXiv:1610.02545); Matthews–Leigh 1987 | TIBER1/01 §§5, 10, via extraction; abstracts read by the steward | **Not opened in full text by any seat.** Assigned to CF01 wave 2 (VOLGA1) | Use VOLGA1's report if it has landed; otherwise BAIKAL1 asks TAHOE1 for the Matthews–Leigh argument |
| G1 generic lemma: summable unit-circle eigenvectors are cycle vectors | Direction, F1 | Steward, elementary, **unreviewed** | TAHOE1 checks it first |
| Weighted operator, unimodular eigenvectors are cycles | ZEPHYR1/01 Lemma 5; BOREAS1-A(i) | Cross-family reviewed (BOREAS1/02) | Use; the model analogue in S3 must be proved separately |
| Essential spectral radius at least $(3/2)^{s/2}$ in weight $x^s$ | ZEPHYR1/01 Lemma 6 | Reviewed with a restriction: it excludes only strategies that need $r_{\mathrm{ess}}<1$ (BOREAS1/02) | Read the restriction before citing |
| Carry-free partner is not canonical | MISTRAL1/01 Proposition 3 | Cross-family reviewed (SIROCCO1/02) | Every transfer line names the partner and the digit convention |
| Parity coding: every $T_m$ on $\mathbb F_2[[x]]$ is a full shift | MISTRAL1/01 Lemma 0, Proposition 1 | Reviewed | Use |

## Repository priors to compare against

| Proposed claim or target | Strongest repository prior | Relationship | Genuine delta required | Disposition |
|---|---|---|---|---|
| Non-return of the orbit of $b$ | None located. CF01 has only computational horizons. | Open | Any proof | Candidate; owner per seat |
| A divergent orbit of $T_{x^2+x+1}$ | Matthews–Leigh for $x^2+1$ (external, unread in full) | Model analogue | A proof for this multiplier, or the step that fails | Candidate |
| Spectral reading of model results (L2) | ZEPHYR1/01 §4 and BOREAS1/01 §2 over $\mathbb N$; Leventides–Poulios Theorem 6.7 for $\lambda=1$ on $\ell^1$ (cited in ZEPHYR1/01 §10.2, read by extraction) | Model analogue | A statement about the model operator that is not a restatement of C1–C5 | Candidate |
| Least element of an integer cycle | Classical bound $n_{\min}<u/(q\Lambda)$; [CF01 digest §1](../cf01/2026-12-13-cf01-CLDC1-03-int.md) | Integer analogue of C1 | Transfer lines under S4 | Note |
| Controls | [GTRA2 §12](../lr03/2026-12-11-lr03-GTRA2-01-rev.md), [PLIT1/01](../lr03/2026-12-09-lr03-PLIT1-01-work.md); cycles on rows $2^k$ and $u=48$ | Control list | Name the step that fails | Reuse |

"None located" is a repository statement only.

## External sources not yet opened in this program

What is said of each is from an abstract, a search snippet or an extraction, read by the steward on 2026-12-14 unless noted. None is a numbered result with hypotheses.

| Source | What is known of it here | Line | Who opens it |
|---|---|---|---|
| L. Berg and G. Meinardus, "Functional equations connected with the Collatz problem," Results Math. 25 (1994) 1–12; "The $3n+1$ Collatz problem and functional equations," Rostock. Math. Kolloq. 48 (1995) 11–18 | The conjecture is equivalent to a two-dimensional space of holomorphic solutions on the unit disc for a functional equation | L2 | TAHOE1 |
| M. Neklyudov, "Functional analysis approach to the Collatz conjecture," arXiv:2106.11859 | $z^n\mapsto z^{T(n)}$ on Bergman and Hardy spaces; adjoint to the Berg–Meinardus operator on $H^2$; eigenvalues of infinite multiplicity in a disc; the number of cycles bounded by an index | L2 | TAHOE1 |
| M. C. Siegel, "The Collatz conjecture and non-archimedean spectral theory, Part I," arXiv:2007.15936; thesis arXiv:2412.02902; arXiv:2601.17030 | A function $\chi_q:\mathbb Z_2\to\mathbb Z_q$, the numen; Correspondence Principle: the nonzero integer periodic points of $T_q$ are its integer values at suitable 2-adic arguments | L2 | TAHOE1 |
| J. C. Lagarias, "The set of rational cycles for the $3x+1$ problem," Acta Arith. 56 (1990) 33–53 | Rational cycles with a given denominator correspond to cycles of $3x+k$ | L2 | TAHOE1 |
| J. Leventides and C. Poulios, "Koopman operators and the $3x+1$-dynamical system," arXiv:2010.12987 | Theorem 6.7: on $\ell^1$ the eigenvalue-$1$ space is spanned by cycle sums. Its printed proof uses Lemma 6.1, which assumes no divergent trajectories (ZEPHYR1/01 §4.2; BOREAS1 read it in page images). Lemma G1 needs no such hypothesis | L2 | TAHOE1 |
| D. Nichols, "Analogues of the $3x+1$ problem in polynomial rings of characteristic 2," arXiv:1610.02545 | Studies $T_m$ over $\mathbb F_2$; proves an analogue of Terras's theorem; random-walk models; reports the long trajectory of $t^6+t^2+t+1$ for $m=t^2+t+1$ | L1 | CF01 wave 2 (VOLGA1) |
| K. R. Matthews and G. M. Leigh, "A generalization of the Syracuse algorithm in $\mathbb F_q[x]$," J. Number Theory 25 (1987) 274–278 | Example 2: the trajectory of $1+x+x^3$ under $m=1+x^2$ is unbounded | L1 | CF01 wave 2 (VOLGA1) |
| K. G. Monks, "On $q$-analogs of the $3x+1$ dynamical system," arXiv:2508.10153; L. H. Gallardo and O. Rahavandrainy, arXiv:2510.07530 | Recent work on these maps over $\mathbb F_2[x]$ and $\mathbb F_2[[x]]$; content not read | L1 | Optional; either seat |
| K. Hicks, G. L. Mullen, J. L. Yucas and R. Zavislak, "A polynomial analogue of the $3n+1$ problem," Amer. Math. Monthly (2008) | Termination for $m=x+1$ | Context | Not needed |
