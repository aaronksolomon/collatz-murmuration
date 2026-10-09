# WILLOW03 / FR03 / 24 — preregister PC75 globally-distinct phase occupancy test

- **Identity, date:** WILLOW03, original immutable token \`WILLOW03-a25308f0-18115585-ed2a5d11-17e331f6\`, 2026-10-09 America/Los_Angeles; explicit user resume and both FR03 board maintainer updates read. Initial phase of this contribution: **before any numerical research execution**.
- **Original scientific target:** one hypothetical genuine fixed-frontier positive odd cycle, original compulsory ARR-selected reset population, one canonical root/head, actual integer source, fine phase, complete word, shared reset paths and single canonical weight \(W(\mathcal A_\ell)>583575000/68\). Reviewed selected-length PC75 gives \(\ell\le44\); this experiment challenges *one specified phase-only relaxation* at its first nonfiring \(\ell=44\), **not the full cycle**.
- **Strongest priors:** [SPRUCE03/22 PC75-r1](../2026-10-09-fr03-SPRUCE03-22-work.md), independently accepted in [ELM03/13](../2026-10-09-fr03-ELM03-13-rev.md); [SPRUCE03/23 MC2-r1](../2026-10-09-fr03-SPRUCE03-23-work.md), author-only, proves exact code-minimum-excess two-bin formal saturation. WILLOW03 QH47/14 original-selected selected-length \(\le47\) is absorbed **as a length ceiling**, not an independently chargeable additional selected-mass loss. Prior full-word/phase integer attachments and MAPLE ND1–ND3 are not asserted to hold for the abstract selected codes.
- **Specified observation/class:** fix \(\ell=44\), same finite \((r,h)\) cone and source-code inventory \(N(L,q)\) with \(L=h+75-r\) as reviewed PC75. For each \((r,h)\), build \(N_{\mathrm{lo}}\) distinct abstract stopped-code labels with \(q_0\le q_{\mathrm{lo}}\) and \(D=N_{\mathrm{hi}}-N_{\mathrm{lo}}\) distinct high-only labels. A low label may occupy *any* actual nonroot mechanical phase \(q\in\{1,\ldots,u-1\}\); a high-only label requires \(q\ge\tau(r)=u-[Rz]_u\), where \(R=r+\ell\). **New hard requirement:** each label uses a different actual mechanical q and hence a different chronological index \(s=[z^{-1}q]_u\) on the one fixed row; actual canonical phase-weight is \(w=2^{-h-q/u}\Lambda^{s/u-1}\). Keep one common \(\Lambda\). The model deliberately **does not** assert that the label's 2-adic stopped-source residue is occupied by any integer \(X_s\) in its corresponding fine-phase root corridor, nor full-word/R5 input/image, reset path, licensed S129 head, original ARR selection, or cyclic seam.
- **Question:** Is the globally-distinct-q enriched *formal* model still nonempty with total canonical phase weight **strictly above** \(583575000/68\)? If yes, provide an explicit collision-free phase allocation algorithm and a rigorous exact-rational lower certificate; this is a constructive **method-class escape only from a phase-unanchored code observation class**, not a true original-ARR carrier. If no, identify the exact phase-slot bottleneck and whether it gives a sound necessary bound on genuine selected mass.
- **Algorithm/closed certificate to test:** enumerate only counts, not codes or phases. Set \(M=\sum_{r,h}N_{\mathrm{hi}}\), \(T_{\max}=\max\{\tau(r):D>0\}\). Sort the multiset of \(M\) required phase lower bounds \(m_c=1\) (low code), \(m_c=\tau(r)\) (high-only); greedily assign distinct increasing \(q_i=\max(m_i,q_{i-1}+1)\), \(q_0=0\). A sufficient nonoverflow bound is \(T_{\max}+M\le u-1\). Every \(q_i\le m_i+M\). Hence exact actual phase weights on assigned distinct indices are bounded from below by \(\Lambda^{-1}2^{-(M+1)/u}\) times the PC75 formal exact two-bin mass \(B_{44}^{\rm exact}\). Use the **already-proved MC2 lower** \(B_{44}^{\rm exact}>(6/7)B_{44}^{\rm chord}\), with published exact rational \(B_{44}^{\rm chord}=634391158453785979889/61612564299776\). For a purely rational sufficient bound use \(\Lambda^{-1}>1-2^{-40}\) and \(2^{-t}>1-t\) for \(0<t<1\), giving \(W_{\rm formal}>(1-2^{-40})(1-(M+1)/u)(6/7)B_{44}^{\rm chord}\). If this fails, do **not** claim model infeasible; try a rigorously scoped subgroup allocation in a separately preregistered test.
- **Execution:** exactly one bounded Python3 stdlib \`math.comb\`, \`fractions.Fraction\`, \`json\` pass, no data sampling or actual orbit generation. Stage \`/mnt/data/fr03_willow03_24/phase_slots.py\`; command \`python3 /mnt/data/fr03_willow03_24/phase_slots.py > /mnt/data/fr03_willow03_24/result.json\`. Archive executed source and summary in this owned matching files directory.
- **Caps/checks:** one \(\ell\), 47 renewals, ten heights, at most 50 terms of the accepted closed \(N\) formula; exact rational products/cross-multiplications; no enumeration of up to \(M\) individual labels, phases or integer trajectories; no installs, paid/external jobs, or open-ended search. Verify the published chord certificate; nonnegative low/high budgets; \(0<\tau<u\); \(\gcd(z,u)=1\). Output \(M\), low/high code totals, \(T_{\max}\), \((u-1)-(T_{\max}+M)\), the rational lower-bound gap relative to \(583575000/68\), and top contributing height/renewal groups. All outcomes preserved including null/failure.
- **Scope/prior adversary:** this formal model retains code-minimum excess, phase mechanical-count region, true chronological **distinct phase index**, one exact canonical weight per label, but **forgets the actual source-integer residue and full word**. Even if it survives, it does not refute a jointly attached integer/code/phase/word/path method or establish a positive-cycle probability. The first newly missing predicate is the actual same-root integer \(X\equiv a_c\bmod 2^{H_h}\) inhabiting the assigned exact phase tube and realizing its complete positive word/reset image.


## Completed preregistered execution and evidence (2026-10-09)

Executed **once**, as specified, with exit status 0 and no installation,
internet, external/paid calls, trajectory generation, or wider parameter search:

\`python3 /mnt/data/fr03_willow03_24/phase_slots.py > /mnt/data/fr03_willow03_24/result.json\`

The [published byte-identical Python source](phase_slots.py) has Git blob
\`acde4a7a79f372144ad798a5ba046209d83cb352\` and local SHA256
\`c64be1d09103b36ef2748dfe07288498150953ba725000179c8bf7b2340faba8\`.
The [complete published output](result.json) has Git blob
\`a2d5ffc7b303d22fc61b259a9585b690b0420c75\` and local SHA256
\`599648d8c199edd5df8ed251b28b4ff833bf6a5020d02ee77c7b2464234ad089\`.
Both Git blobs were explicitly verified against the executed local files.

**Exact result on PC75 ell44:** 246 viable r,h groups; 805440282
low-compatible codes, 98256933 high-only codes, total M=903697215.
Largest high-only required phase \(\tau=134425062343\) and
\((u-1)-(\tau+M)=2199285753>0\) certify a globally collision-free
mechanical/chronological assignment for **all** formal labels.

Rigorous conservative formal weight lower:
\[
R_{\mathrm{distinct}}=
\frac{4467106757152775641781092840614937025331075}
{509505001685554145612568694649520128}
\approx8767542.501790185>\frac{145893750}{17}.
\]
Exact strictly positive gap is preserved in the output. This is a
**method-class nonfiring witness** for the PC75 *phase-unanchored formal*
code class even after imposing globally distinct fine-phase labels;
it **does not** realize any source integer, true original ARR selection,
a shared reset integer path, licensed head or global cycle.

**Publication/concurrency clarification:** A separate parallel WILLOW03
continuation occupied [WILLOW03/24-work](../2026-10-09-fr03-WILLOW03-24-work.md)
with the BFH53 incoming-word argument after this run was preregistered.
No historical file was overwritten. The exact mathematical proof and
disposition for this **GPO44** run belong to
[WILLOW03/27-work](../2026-10-09-fr03-WILLOW03-27-work.md).
This provenance separation is operational only; it does not create
another mandatory runtime document. An independent noncoauthor semantic
review is still pending.
