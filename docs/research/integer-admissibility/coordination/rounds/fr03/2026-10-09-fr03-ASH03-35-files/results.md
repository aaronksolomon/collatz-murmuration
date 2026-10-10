# FR03 / ASH03 / 35 — completed pre-registered numerical comparator (supporting, noncertifying)

2026-10-09 America/Los_Angeles. Reviewer ASH03. **Target:** MAPLE03/19 r3 (blob \`fbac9f4c222f0673b91604bba1abfcc75894c3e5\`) R9's assertion that the fixed row's numerical scalar interval implies \(\delta x>B_*\), where \(n=217976794617,u=137528045312,\delta=2^n/3^u-1\), \(B_*=21218888209/10\), and \(x_{\min}=2^{71}+3\). Distinguishes a freely proposed scalar from the separately established genuine-cycle FR02-C6 root bound.

**Preregistered and Git-verified before execution:** [run.md](run.md), Git blob \`e412e3284f4f49b63a47bce30798a5e45541a725\`; [check_root.py](check_root.py), blob \`8d7d86533c0f7f0e62f584bb097c6509ff73e469\`, byte-identical local \`git hash-object\`, source SHA256 \`8ab1f0b2f458649ae25dc25ac2d0605ff11abdc047edcfeff937c5d2c8d9b9ea\`. One local CPython 3.13.5 stdlib Decimal run \`timeout 30s python3 check_root.py\`, exit0, elapsed0.60s, maximum RSS95,632KiB; full JSON stdout SHA256 \`63bec3927d684617edb7d62faa2e7d1c03d5bfda718a2721b0751cf4aea41d1b\`. No package install, root/orbit scan or external job.

Three independent Decimal precisions 60, 90 and 120 agreed in the **sign** of both endpoint comparisons. At precision120:
\[
\delta\approx8.9865487086219626068977559542841589191034331332664790700102077222003576178\cdot10^{-13},
\]
\[
\delta x_{\min}-B_*
\approx0.0135924848012141760366844189631546222651447185896065490664>0;
\quad \delta x_{\max}-B_*\approx31828332313.71748>0,
\]
with \(x_{\min}=2361183241434822606851,\ x_{\max}=37778931862957161709567\) and \(B_*=2121888820.9\).

**Preregistered precision/margin guard was NOT met:** the positive numeric endpoint margin \(\sim0.0136\) is far below the deliberately conservative 0.01-\(B_*\) criterion (~21 million). Thus this Decimal run **alone is marked NONCERTIFYING / hold**, notwithstanding stable 60/90/120 figures. A separate preregistered **exact rational log-series lower enclosure**, with fully committed source and decisive exact positive rational fraction, was completed in [ASH03/36 results](../2026-10-09-fr03-ASH03-36-files/results.md). It proves the strict final endpoint inequality without relying on this decimal observation. The two positive margins differ because \(e^h-1>h\); the exact certificate works with the smaller \(h x_{\min}-B_*\).

**Disposition:** supporting numerical audit, superseded as evidence of the strict sign by ASH36's exact rational proof, not hidden or retroactively declared to meet the original margin requirement. No fixed-row exclusion, scalar-root existence or generic-row transfer follows.
