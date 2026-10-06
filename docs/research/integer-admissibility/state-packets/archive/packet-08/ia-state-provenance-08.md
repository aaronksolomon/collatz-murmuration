# IA State Packet 08 — Provenance And Corrective Boundary

Date: 2026-07-30

## Construction Boundary

Packet 08 is the sequential successor to frozen Packet 07. Packet 07 was used in a substantial GPT assessment and remains byte-preserved with SHA-256 `451a7903ab671ac23657168d22a16ebcfb0cfacb77ce7f6a3ec3a93d41076bde`.

Packet 08 began as an exact copy of Packet 07. Its mathematical, empirical, symbol, and result-code boundaries are unchanged:

```math
\text{canonical IA-R1--IA-R9;}
\qquad
\text{CTF through CTF-R15c and CTF-E18.}
```

The only packet-body delta is a domain-shaping clarification of the already proved and already empirical CTF-R5 boundary. No new result is introduced.

## Governing Sources And Reconciliation

The correction is governed by:

1. CTF-R5a in `cap-tower-first-return/cap-tower-first-return-results.md`, which proves on the integer-admissible branch at $B_{\mathrm{dig}}$ that

   ```math
   \eta_{\mathrm{hi}}^{(B_{\mathrm{dig}})}=0,
   \qquad
   q_{\mathrm{dig}}^{(B_{\mathrm{dig}})}=0;
   ```

2. CTF-E5 in `cap-tower-first-return/cap-tower-first-return-emp-results.md`, which finds six decorated $(011,111,(2,1,-3))$ specimens only among nonintegral rational responses on the exact finite domain $\mathcal L_{10}$; and
3. the completed CTF-R5 rigidity audit, which classifies the decorated pattern as a local affine-lattice countermodel rather than an actual integral CTF-R5 excursion.

Packet 08 therefore states explicitly that the canonical-depth primitive-excursion decomposition is vacuous on the integer-admissible branch. It also adds one $[\mathrm N]$ disposition excluding three unsupported inferences: an integral arbitrary-scale decorated atom, a legality-preserving excursion deletion, and CTF-C2.

The received pattern uses the already local CTF symbols $a$, $v^{\mathrm{temp}}$, and $q$. No canonical symbol-table change is required.

## Strategy Boundary

This repair changes no theorem, empirical-result, direction, debt, TODO, or research priority. It advances only the two current-state pointers and records the correction in the active CTF work ledger. Packet 07 and its provenance companion remain unchanged.

## Validation Record

Final Packet 08 record:

- SHA-256: `28e75504319e017ca56e4ef51240ec3f30cff9f10155f847522b69c08ee7b1f7`;
- size: 4,700 lines, 14,208 whitespace-delimited words, 134,794 bytes;
- equation tags: 82 total and 82 unique;
- fenced-block parity: balanced at 668 fence lines;
- consecutive duplicate nonblank lines: none;
- Packet 07 SHA-256 unchanged at `451a7903ab671ac23657168d22a16ebcfb0cfacb77ce7f6a3ec3a93d41076bde`;
- the Packet 07--08 comparison contains only the version title and the two declared clarification insertions;
- `tools/repair_math.py --check`: clean on Packet 08, this provenance companion, both current-pointer files, and the active CTF work ledger;
- `tools/unwrap_markdown.py --check`: clean on Packet 08 and this provenance companion;
- decimal-precision scan: no decimal literal beyond eight places;
- `tests/test_unwrap_markdown.py` and `tests/test_ia_canonical_symbol_glossary.py`: 7 passed; and
- `git diff --check`: clean on the complete worktree.
