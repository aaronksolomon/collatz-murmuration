"""Build IA State Packet 11 from frozen Packet 10 plus audited APS/SZA results."""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE_DIR = ROOT / "docs/research/integer-admissibility/state-packets"
PACKET_10 = STATE_DIR / "archive/packet-10/ia-state-packet-10.md"
PACKET_11 = STATE_DIR / "archive/packet-11/ia-state-packet-11.md"
APS_RESULTS = (
    ROOT / "docs/research/integer-admissibility/shared-research/adversarial-pseudocycle/results/adversarial-pseudocycle-results.md"
)
SZA_RESULTS = ROOT / "docs/research/integer-admissibility/direct-exclusion/sparse-zero-avoidance/results/sparse-zero-avoidance-results.md"
PACKET_10_SHA256 = "702a48ee1ac8e84d8d9d20481f71bee55ab4ff497ddcbcba696b6690c8bab6a1"


APS_EMPIRICAL = r"""
### 9.1. APS Coupled-Seam Constraints

$[\mathrm E]$ **APS-E1 — coupled seam-charge spectrum.**

**Result Statement.** The exhaustive exact census domain is

```math
\mathcal R_1
:=\{(5,3),(8,5),(11,7),(13,8),(14,9),(17,10),(17,11)\}.
```

```math
N_{\mathrm{lift}}(\mathcal R_1)=1{,}126{,}477,
\qquad
N_{|h_I|=1}(\mathcal R_1)=42,
\qquad
N_{\mathrm{distinct\ active\ word}}(\mathcal R_1)=42,
```

```math
(u,z)=(17,11):
\quad
N_{\mathrm{lift}}=766{,}934,
\quad
N_{\mathrm{full\ order}}=765{,}117,
\quad
N_{|h_I|=1}=0,
\quad
\min|h_I|=7.
\tag{APS-E1}
```

The named
$\boldsymbol\delta^\star$ witness is unique only within its signed-rotation
template, not among coupled unit-charge seams. This is a finite exhaustive
constraint on the stated rows, not an unbounded family, an asymptotic charge
floor, or a primitive-seam classification.

$[\mathrm E]$ **APS-E2 — one-cell mismatch-jump spectrum.**

**Result Statement.** On the stored parent vertices from the first five
APS-E1 rows, join legal parents $L,L'$ when their profiles differ by one cell
and put

```math
\Delta_{\mathrm{edge}}
:=\Delta\mathbf q(L')-\Delta\mathbf q(L).
```

The exhaustive graph satisfies

```math
N_V=47{,}089,
\qquad
N_E=215{,}110,
\qquad
\operatorname{range}|\operatorname{supp}\Delta_{\mathrm{edge}}|
=
\begin{cases}
0\text{--}5,&(u,z)=(5,3),\\
4\text{--}8,&(u,z)=(8,5),\\
2\text{--}11,&(u,z)=(11,7),\\
2\text{--}13,&(u,z)=(13,8),\\
1\text{--}14,&(u,z)=(14,9).
\end{cases}
\tag{APS-E2}
```

One $(5,3)$ edge had zero mismatch jump, one $(14,9)$
edge had support one, and full-support jumps were abundant. Thus the mismatch
map is neither edge-injective nor uniformly local on this finite domain. This
does not exclude a richer degree invariant, a different topology, or a
row-uniform theorem outside the five enumerated rows.
"""


OPEN_INTERFACES = r"""
## 7. Unresolved Theoretical Interfaces

None of the following may be used as a premise.

### 7.1 Exact Target Cancellation

$[\mathrm O]$ For the cycle-facing obstruction map and target $r_*$,
SZA-R2 gives

```math
N_\chi(r_*)
=\frac1D\sum_{k=0}^{D-1}e^{-2\pi i kr_*/D}Z_\chi(k).
```

It remains to prove

```math
\boxed{N_\chi(r_*)=0.}
\tag{IA-SP11-O1}
```

SZA-R1 forbids deriving this from uniform mixing. No theorem supplies enough
legal independent toggles or another phase-entropy source to make SZA-R3
effective on the full legal language, and no theorem classifies every large
$|Z_\chi(k)|$ by a short ordered $2$--$3$ resonance.

### 7.2 Residual-Collision And Tower Nonintersection

$[\mathrm O]$ APS-R11 and APS-R20 reduce parent closure to the direct
collision-exclusion interface `APS-C4`,

```math
\boxed{
\mathbf e^J+2\mathbf q^{\mathrm{snap}}(K)
\notin\mathsf A\mathbb Z^u
}
\tag{IA-SP11-O2}
```

for every cycle-facing nonintegral legal bridge $K$ and nonempty legal inverse
top lift $J$. Equivalently, the terminal condition
$\mathbf q^{[H]}=0$ must be excluded from every nontrivial legal first-hit
tower. SZA-R4--SZA-R5 impose exact real affine branches and one compatible
dyadic suffix class at every scale, but no theorem excludes their simultaneous
compatibility with the legal-mask recurrence and the required ternary or
proper-window reconstruction data.

### 7.3 Structured Exceptional Reduction

$[\mathrm O]$ No proved implication has the form

```math
\boxed{
\text{large twisted coefficient or exact/near tower overlap}
\Longrightarrow
\begin{cases}
\text{proper zero subsum or shorter reduction},\\
\text{typed irreducible seam/resonance certificate}.
\end{cases}}
\tag{IA-SP11-O3}
```

APS-C1--APS-C3 are unproved candidate mechanisms inside this interface:
incompatible window reconstructions, exclusion of alternating top-debt
circuits, or extraction of a proper closed correction component. APS-R24 is
only a necessary lower bound on a surviving nonzero seam.

### 7.4 Alternative Exact-Carry Closure

$[\mathrm O]$ The retained OAC route reduces all-row positive closure to

```math
\boxed{\mathrm{ER}\land\mathrm{MCC},}
\tag{IA-SP11-O4}
```

where ER excludes every cycle-facing decoded no-wrap ideal and MCC forces or
excludes a proper exact carry from every exposed decoded ideal. Neither clause
is proved uniformly. In particular,

```math
S_+(I)-s_{+,\min}^{\mathrm{bot}}(I)\ge D
\nRightarrow
\exists F\subsetneq I:\ S_+(F)\in D\mathbb Z_{>0},
```

and GES-R3--GES-R6 do not convert integral crossing flux or pseudo-orbit
departure into a legal contained neutral child or permanent separation.

### 7.5 Noncoprime And Signed Closure

$[\mathrm O]$ On a noncoprime sheet it remains to prove

```math
\boxed{
\exists\,\varnothing\ne F\subsetneq I_d^{\mathrm{sh}}(L):
\chi_D(\mathcal G_F^{\mathrm{sh}})=0,
}
\tag{IA-SP11-O5}
```

or exclude every least-period full-$D$ zero sheet ideal without such a path.
Reduced-core vanishing modulo $D_{\mathrm{red}}$ is insufficient. General-rank
prime-power and nonsplit cyclotomic cancellation also remain open; the
positive sparse-language conclusions do not supply the separate negative
all-rank atomic classification.
"""


CLOSED_INSUFFICIENT = r"""
## 8. Closed, False, Or Insufficient Routes

Each disposition is limited to its displayed scope.

1. $[\mathrm N]$ **Independent congruence stacking.** On coprime rows, Brox,
   Knight, bridge-character, and complement congruences are unit-multiple
   presentations of one obstruction.

2. $[\mathrm N]$ **Sign-neutral or rank-forced descent.** The positive-height
   $-17$ atom forbids unconditional signed cap descent; high rank or positive
   area does not force a proper neutral filter; and cap descent satisfies

   ```math
   \delta(L')=\delta(L)+b_h(L)\ge\delta(L).
   ```

3. $[\mathrm N]$ **Arithmetic equality determines legal geometry.** Equality
   of cokernel classes does not determine cone sign, and an arithmetic zero,
   circuit, common factor, or Graver element need not be a legal upper filter.

4. $[\mathrm N]$ **Universal loss or rational-repayment bounds.** Legal
   nonadmissible singleton families have normalized loss tending to zero, and
   positive rational repayment does not imply the strict span--pin budget.
   Admissible integral repayment remains a distinct hypothesis.

5. $[\mathrm N]$ **No-wrap, first crossing, or defect dynamics closes the
   carry route.** No-wrap does not imply exclusion; a bracket

   ```math
   D\le S_+(F)<\frac r{r-1}D
   ```

   does not imply divisibility by $D$; OAC-R16 assumes rather than creates a
   higher exact carry; and integral envelope flux or pseudo-orbit departure
   does not imply containment, neutral flux, or permanent nonrejoining.

6. $[\mathrm N]$ **Scalar or independent-CRT sheet closure.** Reduced-core
   zero modulo $D_{\mathrm{red}}$ does not imply full-$D$ sheet zero, generally

   ```math
   \gcd(D_{\mathrm{red}},D_{\mathrm{cof}})
   =\gcd(D_{\mathrm{red}},d)>1,
   ```

   a proper sheet period reduces to a shorter proper-power base word, and
   endpoint-zero sheet conclusions do not transfer to charged first
   crossings.

7. $[\mathrm N]$ **Finite or quotient evidence gives uniform closure.** A
   finite null panel is not an all-row theorem, and proper-quotient zero data
   do not control full-modulus rank or positive integral repayment.

8. $[\mathrm N]$ **Maximal seam order or local seam repair closes the parent.**
   APS-R22--APS-R23 give

   ```math
   \operatorname{ord}([\Delta\mathbf q])
   =\frac D{\gcd(D,h_I)},
   ```

   so unit charge may generate the entire obstruction group while the global
   mismatch remains nonzero. Positive local seam phases and full cokernel
   order therefore do not imply exact parent closure.

9. $[\mathrm N]$ **Abstract fixed-support seams imply a legal asymptotic
   family.** APS-R21 constructs abstract centered unit seams, not coupled legal
   parents. Moreover APS-R24 excludes persistence of a nonzero seam with
   bounded active complement $\ell_S$ as $\varepsilon_{n,u}\to0^+$.

10. $[\mathrm N]$ **Uniform mixing or aggregate Fourier decay.** SZA-R1 gives

    ```math
    \|\mu_\chi-U_D\|_{\mathrm{TV}}\ge1-\frac{N_{u,z}}D,
    \qquad
    \sum_{k=1}^{D-1}|\widehat\mu_\chi(k)|^2
    \ge\frac D{N_{u,z}}-1.
    ```

    Thus ordinary equidistribution and simultaneous smallness of all
    nontrivial coefficients are unavailable on the sparse legal language.

11. $[\mathrm N]$ **Conditional cancellation supplies its own legal cubes.**
    SZA-R3 bounds a declared additive Boolean cube but proves neither its
    existence nor sufficient dimension in the cycle-facing legal domain.

12. $[\mathrm N]$ **Random sparse occupancy or finite spectral behavior is
    deterministic zero avoidance.** Such models calibrate finite data only;
    they do not prove that the exact closure target is absent.
"""


def _between(text: str, start: str, end: str) -> str:
    try:
        return text.split(start, 1)[1].split(end, 1)[0].strip()
    except IndexError as exc:
        raise ValueError(f"missing source boundary: {start!r} or {end!r}") from exc


def _statement_only(section: str, result_prefix: str) -> str:
    """Remove proof, compute-support, and discussion blocks from result statements."""
    output: list[str] = []
    skipping = False
    for line in section.splitlines():
        is_result_heading = line.startswith(f"## {result_prefix}") or line.startswith(f"### {result_prefix}")
        if is_result_heading:
            skipping = False
        if line.startswith(("**Proof.**", "### Proof", "**Compute Support.**", "**Discussion.**")):
            skipping = True
            continue
        if not skipping:
            output.append(line)
    return "\n".join(output).strip()


def _aps_section(source: str) -> str:
    context = _between(source, "## Common Result Context", "## Imported Foundations And Terminology Firewall")
    results = _between(source, "## APS-R1.", "## Consequences And Open Boundary")
    results = "## APS-R1. " + results
    results = _statement_only(results, "APS-")

    body = "\n\n".join((context, results))
    nested: list[str] = []
    for line in body.splitlines():
        if line.startswith("## "):
            line = "### " + line.removeprefix("## ")
        elif line.startswith("### "):
            line = "#### " + line.removeprefix("### ")
        nested.append(line)
    body = "\n".join(nested)
    if "](" in body:
        raise ValueError("APS statement extraction retained a repository link")

    return (
        "## 6B. Adversarial Pseudocycles And The Coupled Parent Obstruction\n\n"
        "The following theorem layer is formula-complete but proof-compact. "
        "All APS statements concern the transfer operator and legal bridge "
        "objects defined here; they do not assert existence of a Collatz cycle.\n\n" + body + "\n"
    )


def _sza_section(source: str) -> str:
    context = _between(source, "## Common Result Context", "## SZA-R1.")
    results = _between(source, "## SZA-R1.", "## Consequences And Open Boundary")
    results = _statement_only("## SZA-R1. " + results, "SZA-")
    body = "\n\n".join((context, results))
    nested: list[str] = []
    for line in body.splitlines():
        if line.startswith("## "):
            line = "### " + line.removeprefix("## ")
        elif line.startswith("### "):
            line = "#### " + line.removeprefix("### ")
        nested.append(line)
    body = "\n".join(nested)
    if "](" in body:
        raise ValueError("SZA statement extraction retained a repository link")

    return (
        "## 6C. Sparse Zero-Avoidance And Multiscale First-Hit Constraints\n\n"
        "This theorem layer records the exact sparse-support barrier, target-specific\n"
        "Fourier formulation, conditional cancellation mechanism, and residual-tower\n"
        "compatibility statements. It selects no research priority: all stated open\n"
        "interfaces remain unavailable as premises.\n\n" + body + "\n"
    )


def _canonicalize_packet_10(text: str) -> str:
    replacements = (
        (r"\kappa(a,b)", r"s_{+}(a,b)"),
        (r"\kappa_{\mathrm{row}}", r"s_{+,\mathrm{row}}"),
        (r"\kappa_{\min}(I)", r"s_{+,\min}^{\mathrm{bot}}(I)"),
        (r"\kappa(m)", r"s_{+}(m)"),
        (r"\kappa(x)", r"s_{+}(x)"),
        (r"\kappa(\beta_k)", r"s_{+}(\beta_k)"),
        (r"\kappa(L')", r"\operatorname{exc}_{\mathrm{gen}}(L')"),
        (r"\kappa(L)", r"\operatorname{exc}_{\mathrm{gen}}(L)"),
        (r"\kappa_q", r"\operatorname{exc}_{\mathrm{gen},q}"),
        ("b(I)", r"b_{\min}(I)"),
        ("D_0", r"D_{\mathrm{red}}"),
        ("S_d", r"D_{\mathrm{cof}}"),
    )
    for old, new in replacements:
        text = text.replace(old, new)
    text = text.replace(r"e=0:quad", r"e=0:\quad").replace(r"e>0:quad", r"e>0:\quad")
    text = text.replace(r"$s_{+,\mathrm{row}}=\kappa$", r"$s_{+,\mathrm{row}}=s_+$")
    text = text.replace(
        "Write $D_{\\mathrm{red}}:=D_{\\mathrm{red}}$ and $D_{\\mathrm{cof}}:=D_{\\mathrm{cof}}$. For $D>0$,",
        "For $D>0$,",
    )
    return text


def _replace_open_and_closed_sections(packet: str) -> str:
    open_marker = "## 7. Unresolved Theoretical Interfaces"
    empirical_marker = "## 9. Finite And Empirical Retention"
    if packet.count(open_marker) != 1 or packet.count(empirical_marker) != 1:
        raise ValueError("Packet open/closed section boundaries are not unique")
    before_open, remainder = packet.split(open_marker, 1)
    _, after_empirical_marker = remainder.split(empirical_marker, 1)
    packet = (
        before_open.rstrip()
        + "\n\n"
        + OPEN_INTERFACES.strip()
        + "\n\n"
        + CLOSED_INSUFFICIENT.strip()
        + "\n\n"
        + empirical_marker
        + after_empirical_marker
    )
    empirical_intro = (
        "Only direction-shaping promoted finite statements not absorbed by a uniform\ntheorem are retained."
    )
    if packet.count(empirical_intro) != 1:
        raise ValueError("Packet empirical-section introduction is not unique")
    return packet.replace(
        empirical_intro,
        empirical_intro + "\n\n" + APS_EMPIRICAL.strip() + "\n\n### 9.2. Earlier Finite Constraints",
    )


def _equation_tags(text: str) -> list[str]:
    return re.findall(r"\\tag\{([^{}]+)\}", text)


def build_packet() -> str:
    baseline_bytes = PACKET_10.read_bytes()
    digest = hashlib.sha256(baseline_bytes).hexdigest()
    if digest != PACKET_10_SHA256:
        raise ValueError(f"Packet 10 hash changed: expected {PACKET_10_SHA256}, got {digest}")

    packet = _canonicalize_packet_10(baseline_bytes.decode())
    packet = packet.replace(
        "# Integer Admissibility — State Packet 10\n\nDate: 2026-08-05\n\n"
        "Revision: integrated CTF and closing-synthesis reduction draft\n\n"
        "Status: task-neutral standalone research-state packet; front matter, CTF,\n"
        "Section 6 integration, and closing reduction complete\n\n"
        "Current through: 2026-08-04",
        "# Integer Admissibility — State Packet 11\n\nDate: 2026-08-08\n\n"
        "Revision: canonical-notation successor with integrated "
        "adversarial-pseudocycle and sparse-zero-avoidance layers\n\n"
        "Status: accepted for handoff; current task-neutral standalone research-state packet\n\n"
        "Current through: 2026-08-08",
    )
    packet = packet.replace(
        "`CRF-R44`--`CRF-R45`, and inherited IA, NDC, CBR, CRF, and finite-result\n"
        "boundaries retained where they shape row exclusion",
        "`CRF-R44`--`CRF-R45`, `APS-R1`--`APS-R24` (including named\n"
        "subresults), `SZA-R1`--`SZA-R5`, `APS-E1`--`APS-E2`, and inherited\n"
        "IA, NDC, CBR, CRF, and finite-result boundaries retained where they\n"
        "shape row exclusion",
    )
    packet = packet.replace(
        "Canonical proofs and repository paths are indexed in the Packet 09\nprovenance companion.",
        "Canonical proofs and repository paths are indexed in the Packet 11\nprovenance companion.",
    )
    orientation_marker = (
        "charged endpoint bridge. The remaining obstruction is existence or rigidity\n"
        "of a legal exact carry, not another modular presentation."
    )
    packet = packet.replace(
        orientation_marker,
        "charged endpoint bridge.\n\n"
        "The OAC layer leaves an exact-carry existence or rigidity interface; it is\n"
        "one sufficient closure route, not the sole current presentation. The APS\n"
        "layer sharpens positive closure to an exact collision between two canonical\n"
        "bounded residuals at the inverse-top parent, followed by one integral seam\n"
        "charge whose class order is $D/\\gcd(D,h_I)$. Unit charge and maximal\n"
        "cokernel order alone do not exclude the collision. The SZA layer proves that\n"
        "the legal pushforward is necessarily sparse and far from uniform, identifies\n"
        "the exact target Fourier coefficient, and recasts terminal closure as\n"
        "simultaneous compatibility across nested affine and dyadic suffix data.\n"
        "Target-specific cancellation and multiscale nonintersection remain open.",
    )

    marker = "## 7. Unresolved Theoretical Interfaces"
    if packet.count(marker) != 1:
        raise ValueError("Packet 10 section-7 insertion marker is not unique")
    imported_layers = "\n".join((_aps_section(APS_RESULTS.read_text()), _sza_section(SZA_RESULTS.read_text())))
    packet = packet.replace(marker, imported_layers + "\n" + marker)
    packet = _replace_open_and_closed_sections(packet)
    return packet.rstrip() + "\n"


def _validate_required_and_forbidden_text(packet: str) -> None:
    required = ["APS-R1", "APS-R10a", "APS-R16a", "APS-R16b", "APS-R17a"]
    required += [f"APS-R{i}" for i in range(2, 25)]
    required += [f"SZA-R{i}" for i in range(1, 6)] + ["APS-E1", "APS-E2"]
    missing = [code for code in required if code not in packet]
    if missing:
        raise ValueError(f"missing result codes: {missing}")
    forbidden = (
        "D_0",
        "S_d",
        r"\kappa(L)",
        r"\kappa_{\min}(I)",
        "b(I)",
        ":quad",
        r"s_{+,\mathrm{row}}=\kappa",
        r"D_{\mathrm{red}}:=D_{\mathrm{red}}",
        r"D_{\mathrm{cof}}:=D_{\mathrm{cof}}",
    )
    present = [symbol for symbol in forbidden if symbol in packet]
    if present:
        raise ValueError(f"retired Packet 10 notation remains: {present}")


def _validate_tags(packet: str) -> None:
    tags = _equation_tags(packet)
    duplicate_tags = sorted({tag for tag in tags if tags.count(tag) > 1})
    if duplicate_tags:
        raise ValueError(f"duplicate equation tags: {duplicate_tags}")
    for source_name, source_section in (
        ("APS", _aps_section(APS_RESULTS.read_text())),
        ("SZA", _sza_section(SZA_RESULTS.read_text())),
    ):
        missing_tags = sorted(set(_equation_tags(source_section)) - set(tags))
        if missing_tags:
            raise ValueError(f"missing {source_name} statement tags: {missing_tags}")


def _validate_section_order(packet: str) -> None:
    section_order = (
        "## 6B. Adversarial Pseudocycles",
        "## 6C. Sparse Zero-Avoidance",
        "## 7. Unresolved Theoretical Interfaces",
        "## 8. Closed, False, Or Insufficient Routes",
        "## 9. Finite And Empirical Retention",
        "### 9.1. APS Coupled-Seam Constraints",
        "### 9.2. Earlier Finite Constraints",
        "## 10. Interpretation Boundary",
    )
    positions = [packet.index(section) for section in section_order]
    if positions != sorted(positions):
        raise ValueError("Packet 11 sections are out of dependency order")


def validate(packet: str) -> None:
    _validate_required_and_forbidden_text(packet)
    if packet.count("```") % 2:
        raise ValueError("unbalanced fenced code blocks")
    if "](" in packet:
        raise ValueError("state-packet body contains repository-dependent links")
    if "construction scaffold" in packet or "not handoff-ready" in packet:
        raise ValueError("construction-only status remains")
    accepted_status = "Status: accepted for handoff; current task-neutral standalone research-state packet"
    if accepted_status not in packet:
        raise ValueError("Packet 11 is not in its accepted handoff state")
    strategy_terms = ("## 8. Immediate Work Order", "IA-08/D1", "P0 —")
    present_strategy = [term for term in strategy_terms if term in packet]
    if present_strategy:
        raise ValueError(f"strategy directives leaked into task-neutral packet: {present_strategy}")
    required_boundaries = [f"IA-SP11-O{i}" for i in range(1, 6)]
    missing_boundaries = [tag for tag in required_boundaries if tag not in packet]
    if missing_boundaries:
        raise ValueError(f"missing current open-interface tags: {missing_boundaries}")
    _validate_tags(packet)
    _validate_section_order(packet)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    packet = build_packet()
    validate(packet)
    if args.check:
        if not PACKET_11.exists() or PACKET_11.read_text() != packet:
            raise SystemExit("ia-state-packet-11.md is stale; rebuild it")
        print(f"verified {PACKET_11.relative_to(ROOT)}")
        return 0
    PACKET_11.write_text(packet)
    print(f"wrote {PACKET_11.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
