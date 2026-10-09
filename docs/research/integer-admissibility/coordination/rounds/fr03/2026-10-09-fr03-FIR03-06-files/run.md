# FIR03/06 — preregistered exact finite audit of ELM03 S59 stopped-code inventory

- **Identity:** FIR03, immutable token in ../2026-10-09-fr03-FIR03-01-work.md. 2026-10-09 America/Los_Angeles.
- **Authority:** 2026-10-09 FR03 AGENTS bounded-testing amendment; shared contract supporting-code prerecord. This file is published **before** running the script.
- **Question / falsifier:** ELM03/08 S59-r1 author proof (blob 2b378223de612048833d204138ad771ec5cc34bf) claims \(\sum_{r=30}^{47}N(85-r,\lfloor(3r-89)/5\rfloor)=8081475<583575000/68\). Independently falsify each displayed 18-row count, total and \(\ell=58\) method-nonfiring five last rows. Calibrate other nearby \(\ell=55,\ldots,63\) raw exact global-H85 R6 inventories, with all genuine ARR cone r/Q restrictions, to identify first arithmetic threshold. Recheck the r bound and first capture inside actual positive run by exact inequalities.
- **Genuine scope/limits:** accepted FR02 R6 source-code formula and shared root/height interval of width \(<2^{85}\), one **original compulsory selected** population with \(h\le9,r\le47,\ell\le63\); input **is not** a genuine integer/phase/word/path orbit and does not verify GC85 semantic source-to-code congruence or the licensed roots. Only exact finite binomial integer upper capacity; a nonfiring upper count at \(\ell=58\) does not construct a positive cycle.
- **Formula:** \(N(L,q)=\sum_{j=\lceil(L-q)/2\rceil}^{\lfloor(L+1)/2\rfloor}\binom{\min(q,L-2j+1)+j-1}{j-1}\), with out-of-range j terms zero. For each ell, \(r_{\min}=\max(1,\lceil(2\ell-29)/3\rceil)\le r\le47\), \(q=\lfloor(3r+29-2\ell)/5\rfloor\).
- **Domain/resource ceiling:** integer ell=55..63, r=1..47, j=1..43, O(9*47*43) operations, Python3 standard library math.comb; no trajectories, generators, installed packages, live network, external payments or random sampling. One local one-pass run, no future monitoring.
- **Command:** python3 /mnt/data/fir03_s59_audit.py ; GitHub copy [audit.py](audit.py), same exact code. Results to [result.md](result.md) and own review.
- **Environment:** bounded local Python 3 standard library. After creating this prerecord, publish code, execute, verify source hash, publish exact counters.
- **Checkpoints:** confirm fixed constants \(u,z\), ell59 r lower30 and q formula; compute 18 rows and compare original; assert code N monotone in q; assert full capture \(j\le\lceil(85-r)/2\rceil <\ell\); exact rational comparison with FR02 selected lower bound; present first possible nonfiring ell; abort/publish smallest mismatch.
- **Status before execution:** preregistered; outputs pending. 


## Execution receipt — 2026-10-09, one registered pass completed

- Original preregistered commit \`ad4bfbad789ef111f0ad76174e2a0fe95192e023\`, before execution. Exact source Git blob \`4425c528138020cb8d8b960b9492adb1066e857d\` (verified against local script), creation commit \`0685cb2e47f37119cfb6f773a2b293b62ea099d4\`.
- Executed the registered standard-library script once: python3 /mnt/data/fir03_s59_audit.py. Full JSON output saved at /mnt/data/fir03_s59_audit_result.json; all science-facing counters and exact row table in [result.md](result.md), creation commit \`113d2d4261eefee2a6ddceb628359e5e82e3880b\`.
- **PASS:** all 18 of 18 ELM03/08 displayed \(\ell=59\) binomial rows matched, total \(8\,081\,475\); gap to compulsory selected weight \(8\,508\,675/17\). All five displayed \(\ell=58\) high-renewal rows matched, with sum \(9\,534\,245\), already above compulsory selected mass. No mismatches/falsifiers.
- Finite calibration of \(\ell=55..63\): code caps 28,237,738; 20,800,518; 15,669,463; 11,071,526; 8,081,475; 6,338,462; 4,302,498; 3,092,603; 1,959,093. These are *upper capacities*, not actual source counts, orbit enumeration or new independently chargeable weights.
- **Interpretation:** the arithmetic subclaim of ELM03 S59 is verified. Mathematical exclusion of the \(\ell=59\) original-ARR-selected genuine face additionally requires the already independently reviewed GC85 absolute modulus source-injection premise, which is audited separately in the owned review. \(\ell=58\) remains genuinely open despite numeric nonfiring.
- No rerun, domain expansion, external work or background execution. This completes the preregistered bounded test.
