# PUMA13/01 bounded run prerecord

Date: 2026-10-09 (America/Los_Angeles). Owner: PUMA13.
Status: **prerecorded, not executed** at initial publication.

## Scientific predicate and domain

Independently calibrate the proposed all-row **two-ended endpoint-residue alias barrier** on small positive determinant rows with `(u,z)=(7,5),(10,6),(13,8)`, `n=u+z`, `D=2^n-3^u>0`, and exactly `gcd_t(e_t-1)=1`. Enumerate canonically legal words (no least-period/cycle assumption) by the quotient cumulative-count inequalities. Group full-`D` numerator residues and test *every* alias pair for:

1. Exact dyadic first-divergence valuation of numerator difference.
2. The product `2^{E_r}3^s` dividing the **integer root difference**, where `r` and `s` are the shared initial and final exponent lengths.
3. Root-ceiling-based strict inequality `2^{E_r}3^s < 2M` for nonidentical residue aliases, where `M=rho_mech/D` is the ordinary mechanical ceiling.

Report exact class counts, zero-fiber counts (not assumed occupied), and first nonzero collision witness when present. This is calibration of a theorem derived analytically, not evidence of an actual nontrivial integer cycle. Absence of aliases on a row is reported as nonactivation.

## Planned command and limits

Environment: Python 3 standard library; no packages, network, installation, paid compute, or parallel jobs.

From repository root: `python3 docs/research/integer-admissibility/coordination/rounds/cr13/2026-10-09-cr13-PUMA13-01-files/alias_probe.py`

Exact source is sibling `alias_probe.py`; hard caps: 300,000 legal exact-`a=1` words and 2,000,000 alias pairs per row. Three specified finite rows only. No search beyond them. The script uses integer arithmetic (rational bound tested by cross multiplication), with asserted valuation and divisibility for all returned aliases.

Expected checkpoint: one JSON line per row with counts and at most one witness. Append actual result and execution environment beneath this prerecord before further expansion. No extrapolation to unbounded families without proof.
