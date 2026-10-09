# ELM03/15 — bounded exact results, immutable input witnesses

- **Source**: [back_54.py](back_54.py), Git blob \`4458d38b1c55a7503678c403d3fc20eab147a7d9\`, SHA256 \`183f68e7bf2b5424c14053218cca5437636fa09ac366bf602189b462d1fbf5b1\`.
- **Prerecord**: [run.md](run.md) published commit \`8eb2834097fd9dc1914b8d2011b4a7cde9e793b6\` before exact execution.
- **Command**: \`python3 /mnt/data/fr03_elm03_15_back_54.py > /mnt/data/fr03_elm03_15_back_54.log\` (one run; CPython 3.13.5, Linux, stdlib).
- **Outcome**: exit 0; 3/3 passed, 111 states and 110 exact consecutive integer edges each; phases 946–1056; 54 incoming edges (including original incoming), 26 e=1 / 28 e>=2; 56 forward edges from the unchanged s=1000 source through its first complete next reset plus outgoing marker. Every assigned state has exact positive clock below 42, state floor, oddness, 3-coprimality and nonnegative height.
- **Output log SHA256**: \`62544e8dd46dad30412a8ebb380ea0b2dfa47b58a852c3fa64a9b66a3515f1f1\`.
- **Canonical compact-JSON full-state digest SHA256**: \`bde6d67de08c476b2f80c5a26bfc5ef2938180576635f0f57de9151105b6e967\`. Pretty-printed full 45,420-byte states JSON SHA256 \`230c5a30fe14aadf91b2b0e75399bc1c9a545315f7d57cfb227740f717632acb\`. Full JSON was retained in this execution environment only at \`/mnt/data/fr03_elm03_15_full.json\`; it is **not asserted committed**. All its entries are reproducible from the pinned script with no search.
- **First omitted genuine gates:** S129 head licensing; original ARR incoming-54 multi-change selection and its compulsory source mass; multi-packet same-root shared paths; full integer period and seam. No cycle, target-including mass bound or model-relative likelihood asserted.

| Witness | Fixed scalar x | Original source X1000 | eprev | X1055 first next reset | Leftmost L946 | Rightmost X1056 |
|---|---:|---:|---:|---:|---:|---:|
| A | 16098196493149089077939 | 16061598777924485457641471 | 3 | 282922955215528245469111 | 484 | 424384432823292368203667 |
| B | 28792157307465274138629 | 28726701082335394589048831 | 5 | 506017070665345645588567 | 453 | 759025605998018468382851 |
| C | 8604359057155670349563 | 8584797867018748235350015 | 2 | 151220088114962065134535 | 471 | 226830132172443097701803 |

**Exact big inverse exponents** (each alternating with one exponent-one inverse except the final large edge; newest-to-oldest order):

- A: \`29,16,22,24,20,16,18,28,22,20,14,26,24,16,14,20,12,20,20,14,26,18,14,26,12,12,28\`.
- B: \`26,12,18,16,26,14,26,20,18,24,22,12,16,24,16,18,14,18,14,20,24,12,18,16,16,14,24\`.
- C: \`29,22,20,14,28,16,14,22,24,24,14,18,12,14,16,22,12,20,12,16,16,18,28,22,24,14,28\`.

The largest incoming canonical heights were 484 (A), 453 (B), 471 (C); they are genuine legal local heights but do **not** certify a global legal integer cycle or a licensed root.
