# ELM03/19 — exact first deterministic successor failures

**Identity:** ELM03, 2026-10-09. **Scope:** exactly the six frozen source/root/phase/word packets selected in ELM03/18's A and C fractional three-packet chains. Candidate author result, independent review pending. These scalar roots are not certified S129 heads and no genuine cycle is constructed or excluded.

[Prerecord](run.md) commit \`722c861b63ad17bed6a2db099f4281e117bff5a1\`; executed exact [forward.py](forward.py), Git blob \`33e47d6cfd86596137c2464b60e052efeaeca4f1\` and source SHA256 \`0bcc604d184b0cef982db0f0b32f9cd58c0ae40159f792d9504859e0bb97c49d\`. No source/root/word search; 56 known local edges verified for each and up to 1024 further forced odd-map transitions (stopped on the first negative legal height).

| Scalar root | Exact packet source phase | New correct steps after local 56 | First forced failing new edge | Its absolute phase | \(e\) | \(\Delta L\) (start→end) |
|---|---:|---:|---:|---:|---:|---|
| A | 1000 | 9 | 10 | 1065 | 4 | 1→−1 |
| A | 38531079682 | 0 | 1 | 38531079738 | 7 | 4→−2 |
| A | 59222476010 | 2 | 3 | 59222476068 | 6 | 2→−2 |
| C | 1000 | 20 | 21 | 1076 | 4 | 1→−1 |
| C | 33100047697 | 27 | 28 | 33100047780 | 2 | 0→−1 |
| C | 90798102340 | 14 | 15 | 90798102410 | 6 | 3→−1 |

Every first failure is **canonical negative height** under the forced exact exponent \(e=v_2(3X_t+1)\) and \(L_{t+1}=L_t+a_t-(e_t-1)\). No alternative legal integer gap can extend these same six fixed packet inputs into an actual positive root cycle. This **does not** falsify the separately valid convexified-height fractional-price method class from ELM03/18, other source tuples, the accepted compulsory ARR population or the frontier row.

**Output:** full result JSON SHA256 \`00b611484125a0c9aa35a6626cb0dc58bc3ab0d7dcf375b1868e8b416366b128\`; canonical compact JSON SHA256 \`e2ae53e3212ef8c10443451b48d4a951f574c9059a67d2ee9ac5a6b89c3b6881\`; stdout SHA256 \`98e7145888f53acec97ec0011023449ad73f7eac7e0426795a4d62558ad0b216\`. All six complete unchanged input tuples and exact failing integer values are deterministically reproducible from /17 results and published [forward.py](forward.py). Full pretty JSON is local-only at \`/mnt/data/fr03_elm03_19_forward.json\`, not silently asserted uploaded.

Next mathematical discriminator: on **genuine same-root licensed/head ARR-selected inputs**, require finite forward legality alongside full word, exact fine phase and the common reset image, then bound *joint* selected mass or exhibit a strong surviving forward-valid control. Keep \(\ell\le32\) and all S129 heads open.
