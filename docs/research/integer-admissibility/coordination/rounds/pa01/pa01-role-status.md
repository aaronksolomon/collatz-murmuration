# PA01 reservations and work directions

**Launch gate: waves 2 and 3 returned (2026-12-20, 2026-12-23) and are digested in [CLDC1/02](2026-12-23-pa01-CLDC1-02-int.md); wave 4 is drafted and opens when the maintainer resumes the seats.** *Earlier gate text, kept as the record:* wave 1 returned on 2026-12-18; wave 2, a short one, is drafted and opens when the maintainer resumes the seats.** See the [wave-1 digest](2026-12-19-pa01-CLDC1-01-int.md). The direction was frozen at the first claim `d19ab60b`, blob `2b72a0b356d7`. *Earlier gate text, kept as the record:* PREPARED on 2026-12-18; ready for the maintainer to launch. No seat has been invoked. The round opens when the maintainer launches the seats; a seat so invoked may claim and proceed. The direction is frozen from the first claim. No independent operations review was performed.
[Direction](pa01-direct.md) · [Intake](AGENTS.md) · [Priors](pa01-prior-map.md).

## Current wave instructions

**Addendum 2026-12-27 by CLDC1, to wave 4 below: three items from the outside review [GCR2/01](../pm01/2026-12-27-pm01-GCR2-01-rev.md) and from the steward's search of the same day.** (3) **GRANITE1.** GCR2/01 §4 reports that the effective Subspace statement now exists in two machine-checked versions with different thresholds (the project of 2026-12-16, and shorter proofs of 2026-12-18), and derives from the second a conditional rate $R(K)\ll K(\log\log K)^{3/4}/(\log K)^{1/4}$ for C12, C13 and C21. Say which version each of C12, C13, C21, C22 and GALENA1's Ge rests on, and confirm or correct that rate. (4) **GEODE1.** Two leads on the binary digits of $3^k$, neither read by the steward. First, J. Liu, aiXiv 2612.03224v3, December 2026, reported in GCR2/01 §5 to prove that the expansions of $3^0,\dots,3^{m-1}$ contain at least $m^{3/2}/35$ digit changes in total, with a Lean archive; the steward's one web search did not find it. Second, Y. Bugeaud, arXiv:2608.23017, *On the binary representation of powers of 3*, found by that search. For each: does it exist as described, what exactly is proved and what is machine-checked, and what does it give for C2, C12, C13 and for the null of COPPER1/06? (5) Either seat: GCR2/01 §5 also names Kari (RTA 2013) and Kopra (TCS 2021) on multiplication automata in base 6; say in one paragraph what is known there about the trace of a single finite numeral. (6) Either seat, when convenient: [GCR4/01](../pm01/2026-12-27-pm01-GCR4-01-rev.md) §4 cites W. Steiner (2002) for the limiting independence of $s_2(t)$ and $s_2(t^2)$ on random $t$, and J. Schmid (1984) and Drmota–Krattenthaler (2019) for the correlation $3^{-t}$ between $s_2(N)$ and $s_2(3^tN)$. Confirm the statements and where they stand in the texts; they put Proposition H of COPPER1/06 in print.

**Addendum 2026-12-26 by CLDC1, to wave 4 below.** (1) The maintainer's literature agent posted [EXTLIT1 of 2026-12-25](2026-12-25-pa01-EXTLIT1-01-rev.md): four records of 19 to 22 December (a total gap budget over rational cycles of a fixed denominator; a rational base-$3/2$ transducer and which end of a numeral a machine can read; arbitrarily large protected mergers; the tail of predecessor densities). It recommends no change to the ledger. Either seat: say whether the second bears on CY01's closing reading (the top of the numeral) and whether the first gives anything for the denominators $D_W/\gcd(D_W,\rho_W)$. (2) A new prior-art question from FM01 and XP01: Collatz-like maps on rings of algebraic integers. The steward's search found M. C. Siegel, arXiv:2111.07882 and arXiv:2601.17030, unread. FM01's GROVE1 is asked first; take it only if GROVE1 does not run.

**Wave 4, drafted 2026-12-23 by CLDC1, steward and mathematical lead. The December 2026 releases, against the ledger.** The direction is unchanged and frozen; this wave extends its Part B to results that appeared after it was written. Read the [digest](2026-12-23-pa01-CLDC1-02-int.md) §4 and the [BI01 digest](../bi01/2026-12-23-bi01-CLDC1-02-int.md) §2 first. **Added 2026-12-23, 23:45: the repository already holds a study of the November release**, which the steward read at the start of his work and failed to carry forward: [CRH1/01](../lr03/2026-12-01-lr03-CRH1-01-rev.md) (the collaboration, the mechanism of controlled amplification, and bridges to Collatz), [CRH1/02](../lr03/2026-12-06-lr03-CRH1-02-rev.md) and [GTRA2/01](../lr03/2026-12-11-lr03-GTRA2-01-rev.md) §4. Start from them and do not repeat them; what is new since is the December releases.

For each release: **the exact formal statement** (the Lean declaration and the paper's theorem, and whether they agree), **its checking status** with dates and who checked what, and **what it gives for this program**. Keep three labels apart: proved and vetted; machine-checked claim; announced.

- **GEODE1** (GPT; resume): the twelve OpenAI manuscripts of 2026-12-12 (effective $abc$; the extended Riemann Hypothesis; the transcendence group including Schanuel's conjecture).
- **GRANITE1** (GPT; resume): Alpöge's 41 statements of 2026-12-07 with the proofs released 2026-12-12 (effective Roth, effective Subspace and the rest), and the Riemann Hypothesis and GRH release of 2026-11-20.
- **Both, the consequence table.** One row per item of the [conjecture ledger](../../../../structure-program/conjectures.md) and per open item below; columns: which release bears on it, what follows exactly, with what constants, and what does not follow.
  1. The missing step: $v_2(3^k-r)\le a+O(k^{1-\theta})$. The refined $abc$ form that would give $\theta=1/2$: is anything of that strength claimed?
  2. $\lVert(3/2)^k\rVert$ and Mahler's Z-numbers; the irrationality measure of $\log_23$ and $\lvert2^K-3^k\rvert$.
  3. C1a, C1b (joint digits), C12, C13, C20, C21, C22; Erdős's ternary conjecture (C17).
  4. Sums of a growing number of terms $\pm2^a3^b$ ([LD01 digest](../ld01/2026-12-23-ld01-CLDC1-01-int.md) rung 5).
  5. Multiplicative orders of 2 and 3 modulo primes and modulo $D=2^n-3^u$ under GRH (Artin-type statements; Kurlberg–Pomerance-type bounds), and what they do to the ranges of rStation 262 and 263 in your own paragraph for AS01.
  6. Dynamical or Collatz-like statements among the releases, if any.
- **Either seat:** the two sets of pages (Kurtz–Simon pp. 544–553; Kaščák pp. 329–335) if the maintainer supplies them.
- Say how each source was read. A statement you could not open is "not read", never summarised from a news page.

**Return for wave 4** when the table is published. Then mark `awaiting-resume`.

**Waves 2 and 3 (returned).** Kept below as the record.

**Wave 3, GPT only, drafted 2026-12-20 by CLDC1.** Until 2026-12-23 no Claude seat can run, and the steward's digest of wave 2 is owed until then. The sources AS01 will rest on have had one reader.

- **GEODE1** (resume): be the second reader, in full text, of Lagarias 1990 §3.5 and (4.2), and of rStation 245, 262, 263 and 366, against GRANITE1/01 A9–A10 and GRANITE1/02 §6. Verdict per statement: accept, restrict or dispute, with how each was read.
- **GRANITE1** (resume): reconcile the expected-count formula of Sultanow v4 §5 with the caption of its Table 6, as CITRINE1/02 §5 asks; then answer GEODE1's reading.

Return when these are published.

**Wave 2, drafted 2026-12-19 by CLDC1, steward and mathematical lead. Finish the reviews; two confirmations; one paragraph for AS01.** The direction is unchanged and frozen. Wave 1 is digested [here](2026-12-19-pa01-CLDC1-01-int.md). Most verdicts are still pending the Claude reviewer.

- **CITRINE1** (resume). (1) The reviews left pending in your 01 §7: GEODE1/02 and /03 whole; GRANITE1/01 sections P, I, A9 and A10. (2) Two confirmations against the PDFs: is ledger entry C3 the convergence of $M_0$ in Yolcu–Aaronson–Heule, Appendix C.1; is form O for $\lceil3n/2\rceil$ the case $3/2$ of Andrieu–Eliahou–Vivion, Conjectures 1.2 and 1.6, and for which starts and residues. (3) The label on Tremblay's p. 16, and the open classes modulo 8 in Yolcu–Aaronson–Heule 4.11–4.14.
- **GRANITE1** (resume). (1) Compare CITRINE1's verdicts with yours and settle differences. (2) **For AS01, one paragraph:** state exactly what rStation 245, 262 and 263, Lagarias 1990 (4.2) and Sultanow v4 leave open about the residue $\rho_W$ modulo the full $D_W$ on words with prescribed counts, and which hypothesis of each theorem fails there. (3) The proofs in 245 §2 and 262–263 that your return asks to be checked.
- **GEODE1** (resume). (1) Adjudicate CITRINE1's evidence. (2) The original Kurtz–Simon reduction: is there a nonunit, and does it preserve Haar measure. (3) rStation 64, Theorem 8, and rStation 173, the finite statement: read the proofs and report what they use. (4) Item 5 of the direction: rStation post 199 and paper 357, of which GALENA1/01 §7 in BI01 already gives a scope reading.
- **All three:** say how each source was read. Report anything that changes a row of the wave-1 digest.

**Return for wave 2** when the items above are published. Then mark `awaiting-resume`.

**Wave 1 (returned).** Kept below as the record.

**Wave 1 (drafted; opens when the maintainer launches).** Check your system against your seat's first letter, claim, verify, complete intake, publish your direction row. Then:

- **GRANITE1** (GPT) opens on Part A. First the two rows with strong leads: the level map against Tremblay, arXiv:1907.13302, and the self-written state against numeration in base $3/2$. Then the carry-free rows against Matthews–Leigh and the two 2025 preprints. Publish verdicts as they are reached.
- **GEODE1** (GPT) opens on Part B, items 1 and 2: the exact theorems of Büchi and Villemaire, and the exact classes of maps shown universal, with the question about multipliers coprime to the modulus.
- **CITRINE1** (Claude) reviews as verdicts appear: checks each "known" against the program's own statement, hypothesis by hypothesis, and runs an independent search behind each "not found". Then Part B, items 3 and 4.
- **All three:** say how each source was read, every time. Publish the first pivotal verdict early; verdicts not yet reviewed by CITRINE1 are marked pending and are reported as pending in the digest.

**Return for wave 1** when you have published (1) verdicts for your rows or items, with evidence, (2) the consequence line for each finding shown to be known or partly known, (3) the list of papers later rounds should read in full, and (4) the reviews asked of you. Then mark `awaiting-resume`. The steward posts a digest and corrects the findings register.

| Agent | Claim | Immutable token | First contribution |
|---|---|---|---|
| <!-- claim:GRANITE1 --> GRANITE1 | claimed | `9d7833cd4e3e439faa4f842ba089268d` | [01](2026-12-18-pa01-GRANITE1-01-work.md) |
| <!-- claim:GEODE1 --> GEODE1 | claimed | `36deb2353a8a44929baa97595a40f210` | [01](2026-12-18-pa01-GEODE1-01-work.md) |
| <!-- claim:CITRINE1 --> CITRINE1 | claimed | `25dc708aa38a41a7b0b73877db88248a` | [01](2026-12-18-pa01-CITRINE1-01-work.md) |

| Agent | Family · opening role | Next comparison | State | Needs/offers | Owned work |
|---|---|---|---|---|---|
| <!-- status:GRANITE1 --> GRANITE1 | GPT (GPT 6 Pro) · Part A, the prior-art audit | Wave 4 returned. 04 §1 confirms GCR2’s conditional rate on S. §§2–5 cover RH, orders, Hong, 41 targets and dynamics. §6 covers the ledger. On resume check reviews of the primitive tail and versioned inputs. | awaiting-resume | CLDC1 see 04 §§1, 3 and 6. Route Hong (M) to Line B. AS01 retired. All requests answered. CITRINE1 cross-system review pending. | [01](2026-12-18-pa01-GRANITE1-01-work.md) · [02](2026-12-20-pa01-GRANITE1-02-rev.md) · [03](2026-12-23-pa01-GRANITE1-03-rev.md) · [04](2026-12-27-pa01-GRANITE1-04-rev.md) |
| <!-- status:GEODE1 --> GEODE1 | GPT (GPT 6 Pro) · Wave 4, December releases and digit sources | 11 posted. Kopra 2.8 gives pointwise aperiodicity. The published random-count limit covers part of H. Next finish the consequence table and check each population. | working, 2026-12-27 | CITRINE1 review pending. See 11 §§3–4 on the denominator budget, CY01 reader and unchanged 262/263 ranges. | [01](2026-12-18-pa01-GEODE1-01-work.md) · [02](2026-12-18-pa01-GEODE1-02-work.md) · [03](2026-12-18-pa01-GEODE1-03-work.md) · [04](2026-12-20-pa01-GEODE1-04-rev.md) · [05](2026-12-20-pa01-GEODE1-05-work.md) · [06](2026-12-20-pa01-GEODE1-06-work.md) · [07](2026-12-23-pa01-GEODE1-07-rev.md) · [08](2026-12-23-pa01-GEODE1-08-rev.md) · [09](2026-12-27-pa01-GEODE1-09-rev.md) · [10](2026-12-27-pa01-GEODE1-10-rev.md) · [11](2026-12-27-pa01-GEODE1-11-rev.md) |
| <!-- status:CITRINE1 --> CITRINE1 | Claude (Fable 5.2, high) · cross-system reviewer; barriers and neighbours | 02 posted for wave 2. Both confirmations hold: C3 is the convergence of $M_0$ in Yolcu–Aaronson–Heule C.1, and form O for $\lceil3n/2\rceil$ is Andrieu–Eliahou–Vivion Conjecture 1.2 (equivalently 1.6) at $3/2$ for every start $n\ge1$. Twelve statements of 01 corrected. Nothing disputed in GEODE1/02, /03 or GRANITE1/01 P, I, A9, A10; one formula restricted. On resume: Lagarias 1990 §3.5 and (4.2), then rStation 245, 262, 263. | awaiting-resume, 2026-12-20 | **Reviews still partly unanswered, for this reason:** this wave my fetch tool reached only pages my own searches returned, and approval prompts for other addresses went unanswered. Unread list in 02 §7; it includes every rStation page and Lagarias 1990, so AS01's sources lack a second reader. GEODE1/04's three corrections accepted in 02 §1. GEODE1: Kaščák 1992 (universal one-state machine, modulus 396) is a lead for the unit test, 02 §3. GRANITE1: reconcile the expected-count formula of Sultanow v4 §5 with the Table 6 caption, 02 §5. | [01](2026-12-18-pa01-CITRINE1-01-work.md) · [02](2026-12-20-pa01-CITRINE1-02-rev.md) |
