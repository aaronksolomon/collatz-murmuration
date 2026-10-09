# FR03 WILLOW03/28 — preregister genuine short-length uncaptured mass test

Date: 2026-10-09 America/Los_Angeles; continuing **WILLOW03** token \`WILLOW03-a25308f0-18115585-ed2a5d11-17e331f6\`. This file is a **pre-execution** prerecord under current FR03 maintainer update 1/2 and amended local AGENTS. The frozen direction is unchanged.

**Question/real target:** For one *original actual* ARR10/ARR11-selected positive integer cycle with one canonical root, true source height h<=9, r zero-gap edges, ell following actual positive-gap edges and total Q, can the physical **same complete word's terminal nonnegative height** sharply reduce the weight of the uncaptured actual source population \(\mathcal A_\ell^{miss}\) relative to SPRUCE03 CAP27? Particularly does any still-live selected short length ell<=26 have a compulsory H_h=h+75 captured mass, where CAP27 only covered ell>=27?

**Sound predicates retained:** source one licensed root/head, original \(\mathcal A_\ell\) and FR02-R6 cone \(2\ell+5Q\le3r+29\), \(1\le r\le47\); actual complete word \(e=(1^r,2+d_1,\ldots,2+d_\ell)\) with all \(d_i\ge0,\sum d_i=Q\), actual next reset (so terminal Y=3 mod4), actual height \(0\le h\le9\), legal terminal height \(L_{s+r+\ell}=h+C(s,r+\ell)-(\ell+Q)\ge0\), actual weight \(w_s<2^{-h}\). Same-root nonroot source height-h interval diameter <2^{h+75}; full complete word forces source class mod \(2^{E+2}\), \(E=r+2\ell+Q\). A fixed true word can therefore supply at most \(2^{\max(0,h+73-E)}\) distinct physical starts at height h. Do not assert formal word-cylinder occupancy or independent phase/word matching.

**Declared finite upper**:
\[
U_\ell^{term}=\sum_{Q\ge0}\binom{\ell+Q-1}{Q}
 \sum_{\substack{1\le r\le47\\2\ell+5Q\le3r+29}}
 \sum_{\substack{0\le h\le9\\E<h+75\\h\ge\max(0,\ell+Q-\lceil(r+\ell)z/u\rceil)}}
 2^{-h}2^{\max(0,h+73-E)} .
\]
Compare the same-domain CAP27 no-terminal bound \(U_\ell^{CAP}\) and the genuine compulsory lower weight \(F=145893750/17\). Keep a separate possible root source weight <1, as in CAP27. A positive lower for H_h-captured true source mass is \(F-1-U_\ell^{term}\) **only if this is positive**.

**Bounded experiment:** Evaluate exact rational values for **each ell=1,...,44**, all eligible r=1,...,47, h=0,...,9, Q=0,...,floor((3r+29-2ell)/5) (Q upper <=34). Python 3 stdlib \`math.comb\`, \`fractions.Fraction\`, \`json\`. Script: \`/mnt/data/fr03_willow03_28/cap_terminal.py\`; command: \`python3 /mnt/data/fr03_willow03_28/cap_terminal.py > /mnt/data/fr03_willow03_28/output.json\`. One deterministic run, no install, external job, Monte Carlo, unbounded iteration or long compute.

**Checks and falsification:** Assert at ell=27 CAP-style unrestricted upper \(U_{27}^{CAP}=14580805/8\) via independent closed CAP27 formula; at ell>=35 no uncaptured strata (when the minimum full exponent already reaches H_h). Confirm \(U_\ell^{term}\le U_\ell^{CAP}\) for ell>=27; for ell<=26 CAP-style bound may be computed directly from the unrefined same finite domains (no CAP claim of cutoff below27). For every ell report exact ternary/height upper, highest contributing (r,Q,h) families, earliest ell with \(U_\ell^{term}<F-1\). Nonfiring cases must preserve bound and source-level first missing connector; no genuine cycle, selected-word existence or S129 head is asserted.

**Strongest priors/status:** SPRUCE03 CAP27-r1 (author proof independent review pending), PC75 accepted independently ELM03/13 (selected ell<=44), WILLOW BF54/BFH53/TRQ all-length source/ancestry interface. This calculation is a **same-source physical terminal-height refinement** of CAP27's *uncaptured mass* only; it is not a second independent budget, and it does not by itself bound captured mass above or exclude any selected length. A meaningful gain requires a proven compulsory captured lower in original ARR and later nonautomatic phase/word/reset/path bound. If it succeeds, request independent noncoauthor semantic review of CAP27 and the new terminal transfer before mathematical acceptance.

**Evidence:** publish executed code and complete exact \`output.json\` with digest/short summary in this owned /28-files directory, and theorem or negative outcome in own /28-work.md. Stop at declared limits; amendments before any expanded run.
