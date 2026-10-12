# ASH04 / FR04 / 10 — preregistered exact word-fiber inventory check

- Author/ID: ASH04 (unchanged claim token from ASH04/01).
- Local date: 2026-10-12 America/Los_Angeles.
- Remit: check the finite arithmetic behind the candidate *original-selected* high-outgoing-precision complement theorem. Do not infer cycle exclusion or source attainment from integer counts.
- **Status on initial publication: prerecord, BEFORE any code execution**. The run result and any corrections will be appended afterward.

## Exact hypotheses and quantity

Use only the frozen FR04 row and accepted original ARR cone:
\`1<=ell<=44, 1<=r<=47, Q>=0, 2ell+5Q<=3r+29\`,
outgoing total exponent \`E=r+2ell+Q\`.
For a complete literal word with a true next-reset marker, adopted FR03-R1.2 fixes the start modulo \`2^(E+2)\`. Every genuine original selected source integer belongs to
\`[2^71, U_*)\`, where \`U_*=2^85+2^45\` and
\`U_*-2^71<2^85\`. Therefore when \`E<=82\`,
at most \`2^(83-E)\` distinct physical source integers fit one full-word residue. There are \`comb(ell+Q-1,Q)\` positive excess compositions per fixed \`(ell,r,Q)\`.

Define
\`C_ell=sum_{r,Q: cone, E<=82} comb(ell+Q-1,Q)*2^(83-E)\`.
A safe source count and canonical weight upper is
\`N(A_ell ∩ {E<=82})<=C_ell\` and
\`W(A_ell∩{E<=82})<=C_ell\`.
The population inclusion and injectivity proof are *mathematics*, not consequences of running this inventory.

## Single bounded command and environment

- Environment: Python 3 standard library, \`math.comb\`, \`fractions.Fraction\`, no dependency installation, no network, deterministic.
- Script to preserve: \`word_fiber_inventory.py\` in this same \`10-files\` directory.
- Execution: \`python3 word_fiber_inventory.py\` (one execution; exact integer operations only).
- Domain: all \`ell=1..44\`, \`r=1..47\`, \`Q=0..floor((3r+29-2ell)/5)\`, retaining only \`E<=82\`; no enumeration of actual source integers, no Collatz orbit search, no root trials.
- Output: \`result.txt\` with \`C_ell\` for \`ell=26..44\`, exact sum component rows for \`ell=31..34\`, and rational comparisons with compulsory ELM04-H3 threshold \`39975191/1088\`. Outputs must be independently reproducible from the script, not manually interpolated.
- Resource cap: <=44*47*35 terms evaluated, negligible memory, normal single local process; stop after declared outputs. No long/open-ended search.
- Falsifiers: disagreement with hand-sums \`C_32=4382\`, \`C_33=228\`, \`C_34=6\`, \`C_31=57536\`; failure of positive complement \`39975191/1088-C_32>0\`; or any exceptional term with r,Q outside cone or E>82. Preserve even negative/failed outcome and recompute proofs before any claim.

## Interpretation limits

The run checks a combinatorial upper over **formal complete words**. It does not prove that any word is realized, that two independently selected endpoints form one attained integer trajectory, or that a source is in the compulsory original ARR selection. Original inclusion and the canonical weight argument must be proved separately from adopted FR03. Only on the one genuine selected original population may the ELM H3 union lower be intersected with this *same-source* E-low exclusion, charging the discarded source weights once. This is not an independent mass budget or a transferable lower on other captured subfamilies.


## Completed bounded run — 2026-10-12

- Executed **once**, after prerecord and script publication, using exactly Python 3 standard library command: python3 word_fiber_inventory.py. A local exact copy was run with stdout redirected to result.txt.
- Full stdout and all decomposition rows preserved in [result.txt](result.txt). Local SHA-256 of [script](word_fiber_inventory.py): af3d067638029c7b23d31202533161ba4464c64551db5c14a3dd44561927c009; of stdout: 3605988787ab84c88268dca8f570b3fd914ae49b96764ed32f24d5256bf56029. Preserved files have respectively 2,283 and 3,027 bytes.
- All preregistered exact checks **PASS**: C[31]=57536, C[32]=4382, C[33]=228, C[34]=6; H3 minus C32 strictly positive, H3 minus C31 nonpositive. No failure, exception, timeout, third-party library or unapproved follow-on execution.
- Additionally, the complete exact row table shows C[29]=4837600, C[30]=582000, and C[ell]=0 on 35..44. C[28]=34669936>F, whereas C[29]=4837600<F: the full original selected mass forces a high-E source class starting at selected length 29, while ELM-H3 hard union forces high-E mass starting at length 32.
- Output certificate is a **finite integer combinatorial inventory only**; no source integer/cycle/word existence search or head-root test. The rigorous theorem must separately prove original selection inclusion, absolute source interval and one-word source injection. Independent semantic review and canonical integration have not occurred.
