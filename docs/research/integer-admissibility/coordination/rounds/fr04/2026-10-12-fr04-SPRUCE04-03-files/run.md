# SPRUCE04/03 — exact HC3 and conditioned-neighbor audit (R1)

**Prerecord before execution, dated 2026-10-12 America/Los_Angeles.**

- Owner: SPRUCE04, active resumed FR04 invocation. Python 3 standard library only. Scientific object: independent critical constants and arithmetic challenge of ELM04-HC2/HC3, followed by WILLOW04-CN1/CN2 chronological near-pair transfer on the *identical* original high-Q/attained-head-surplus source set.
- Fixed source: adopted FR03 r3/R3 `T_ell` values and original compulsory mass `F`, reviewed SPRUCE04-CIS cell-face `N_ell`, reviewed ELM04 B1 high-positive upper `U_ell`, ELM04/07 `M_ell^{<a},n_ell^{>=a}`, ELM04/08 HC3 and WILLOW04/06 CN1–CN2. Relevant source revision blobs are pinned in SPRUCE04/03 Entry 1.
- Exact finite domain: frozen `u=137528045312,z=80448749305`; all selected lengths `ell=26..44`; `a=3`, `b=18000,80000`; test ell32,33,34,35,37,38,44 and uniform checks on subranges. No integer Collatz or cycle search.
- Falsifiers: `M_ell^{<3}`, `n_ell^{>=3}`, true-row `U_ell,T_ell,N_ell`, five HC3 conservative margins vs `Cmono` and earlier-label upper, and the head-duration exact rational `(8/5)^{10}<111` and `d_s+1` threshold. Compute conditioned internal-neighbor weight with `T=500000` on ell27..44 and `T=200000` on ell32..44, using `Q_T=floor((u-1)/T)`. Compute minimum integer matching-pair count and maximum source-label capacity `J_ell=1120 n_ell^{>=3}`; test if at least 2 or 3 identical-earlier-label pairs are genuinely compelled on the near pairs. Record nonfiring lower lengths instead of broadening.
- Script/command: [audit_hc3_near.py](audit_hc3_near.py), command `python3 audit_hc3_near.py` from its owned files directory; exact `Fraction` arithmetic and integer loops with bounded r<=47, a<=4, ell<=44 only. No Lean execution or packages.
- Resource ceilings: wall time 30 s, 200 table rows, output <128 KiB, memory <20 MiB; one run. Never expand the domain automatically.
- Checkpoints: stdout saved to [results.json](results.json) (or [failure.txt](failure.txt) on assertion/nonzero exit). Preserve complete output including negative/nonfiring cases. The script uses no network. A failed assertion blocks only the affected HC3/near numerical claim pending analytic revision; unrelated adopted FR03 and reviewed predecessor statements remain unchanged.
- Scope: numerical sanity checks do not constitute independent analytic proof review. A matching/near-pair theorem requires proof of source inclusion and same-witness handling recorded in owned work, and stays a conditional genuine-cycle necessity, not cycle construction/exclusion.

## Outcome

Pending: the prerecord and checker were published before execution.


### Completed R1 — exact-byte retained outcome

- **Prerecord first published:** commit \`9edafd4fc3315ebf9601e47060899c02b7126d2d\`; prerecord blob \`f319e10ecf03843754501b0fe8751419b262b31b\`, checker blob \`78adfcb1ab764475a91806069655444c24946087\`.
- **Environment:** Python 3.13.5, standard library. Script reconstructed locally from published source and checked by \`git hash-object\` to match \`78adfcb1ab764475a91806069655444c24946087\` **before execution**.
- **Outcome:** exit 0, all assertions passed, including HC3 critical length-32 and 35/37 thresholds, the 18000/80000 head age conversion, all 18 lengths \(\ell=27..44\) at \(T=500000\) and all 13 lengths \(\ell=32..44\) at \(T=200000\). No failed row, larger rerun, Collatz-cycle search, Lean action, installation or scope expansion.
- **Full evidence:** the complete terminal Python JSON output is retained in [results.json](results.json), Git blob \`26b2a1cb071406ed7cd6d6b55d26bc9d2a30cf55\`. Deterministic transfer to the repository was checked **byte for byte** against the local \`git hash-object\` of the Python stdout; they match. Eighteen and thirteen per-length rows, exact rational lower bounds and repeated-earlier-label thresholds are preserved.
- **Scientific scope:** this verifies the finite arithmetic **only**. ELM-HC3 and HN1 semantic reviews and root-inclusive attained occupied-capacity claims are separate. In particular it cannot verify or construct a full genuine cycle or reject every allowed true-head integer gap.


## Prerecord R2 — captured early-spacing refinement and AQ19 matched connectors (before execution)

- **Owner/authority:** SPRUCE04, explicitly resumed FR04 analytic researcher, standard-library Python 3 only. This is a bounded exact arithmetic audit, not an iteration search, Lean check, installation or external job.
- **New mathematical delta:** independently challenge ELM04/10 SS1 captured source spacing (47-phase minimum) and apply it to the **same unchanged** SPRUCE04 AQ19 original selected captured \(Q\ge3,C^-\le300000\), \(s\ge1785000\), image-separated and true-head-attained population. Unlike the previous AQ19 estimate which deleted \(b=1785000\) units for the prefix, charge at most \(\lceil b/47\rceil=37979\) **captured** source weights and a **separate at-most-one root** already excluded from captured membership. Retain the FR03 missed-capture \(T_\ell\), source low-clock 91, bounded-incoming 536323, exceptional \(N_\ell^{cell}\), and complete-word \(Q<3\) charge \(M_\ell^{<3}\) as one union upper, not independent selected masses. Every surviving source keeps the same one licensed head/root and original actual path. Do not transfer this into short \(1..25\) or length26.
- **Falsifiers/finite domain:** \(u=137528045312,z=80448749305\); lengths \(\ell=27..32\); verify exact \(T_\ell\), \(N_\ell^{cell}\), low-\(Q\) word inventory \(M_\ell^{<3}\le37351\), permitted earlier \((r,Q\ge3)\) labels \(n_\ell^{\ge3}\), formula
  \[
  L_\ell^*=F-1-T_\ell-\lceil1785000/47\rceil-91
    -\lfloor2z/300001\rfloor-N_\ell^{cell}-37351.
  \]
  Verify uniform strict source bounds \(>6954762\) for 27..32, \(>7815643\) for 28..32, \(>7949249\) for 29..32. Test original \(q\)-inversion/common-earlier-label contradictions with \(m=30,37,39\), using height-weighted \( (907337+224mn_\ell)S, S=1023/512\). Test WILLOW source-internal near-neighbor parity matchings \(T=20000\) and \(T=25000\) with exact \(\lfloor(u-1)/T\rfloor\), forced later-endpoint pair and repeated earlier-label counts, and the true-head \(\Gamma\ge19\) power bound. If any constant fails, preserve counterexample row and restrict the affected proposal; do not silently broaden.
- **Command:** [aq19_spacing_audit.py](aq19_spacing_audit.py), execute \`python3 aq19_spacing_audit.py\` from this owned files directory. Only \`fractions\`, \`math\`, \`json\`; no random samples.
- **Resources/evidence:** <=30-second wall, <=6 lengths ×2 horizons and 50 short summaries, <128 KiB stdout, <20 MiB memory, a single run. Preserve exact stdout in [spacing_result.json](spacing_result.json), failures in output or [spacing_failure.txt](spacing_failure.txt). Script and prerecord publication MUST be verified before execution; source's exact Git blob must match the bytes executed. No automatic rerun/expansion.
- **Scientific limit:** finite arithmetic only; independent source proof must establish source membership, captured 47-spacing despite missing/uncaptured other selected phases, root singleton counted **once**, same original ARR source, actual gap attainment under hypothetical cycle, and distinct inversion vs near pair matchings. The audit cannot prove that a constructed positive cycle exists, or a strict occupied-capacity upper.

### R2 outcome

Pending. No R2 research execution has occurred at prerecord publication.
