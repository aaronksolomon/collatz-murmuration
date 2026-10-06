#!/usr/bin/env python3
# ruff: noqa: E501
"""Build the Phase D historical-symbol and RT/RE translation audit."""

from __future__ import annotations

import argparse
import csv
import io
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools.ia_layout import ROOT as LAYOUT_ROOT
    from tools.ia_layout import relocate_markdown, resolve_path
except ModuleNotFoundError:  # Direct execution from tools/.
    from ia_layout import ROOT as LAYOUT_ROOT
    from ia_layout import relocate_markdown, resolve_path

FIELDS = (
    "source_result",
    "provenance_family",
    "canonical_treatment",
    "admitted",
    "source_lexical_core",
    "rooting_and_order",
    "ambient_type",
    "orientation_and_endpoints",
    "legality_and_positivity",
    "finite_population",
    "exact_scope",
    "rt_re_outcome",
    "rt_re_connector",
    "translation_proof",
    "projection_loss",
    "glossary_action",
)

ADMITTED_OUTCOMES = {
    "exact equivalent realization",
    "proved corollary",
    "retained source-form companion",
    "no lossless translation",
}

ARCHIVE_OUTCOME = "not assessed (archive-only provenance)"


@dataclass(frozen=True)
class FamilyProfile:
    rooting_and_order: str
    ambient_type: str
    orientation_and_endpoints: str
    legality_and_positivity: str
    rt_re_outcome: str
    rt_re_connector: str
    projection_loss: str
    glossary_action: str


FAMILY_PROFILES = {
    "IAH:rho-cylinder-christoffel": FamilyProfile(
        "Rooted binary blocks or a declared mechanical contact cut; suffixes and ordered pairs are not quotiented by rotation.",
        "Integer affine branch maps with simultaneous dyadic entrance and ternary endpoint residues; ordered determinant identities remain in the source word grammar.",
        "Forward word orientation, least nonnegative cylinder representatives, half-open residue ranges, and the displayed left/right standard-pair order.",
        "Positive-D scope where stated; bridge rows retain legal nonnegative bridge and canonical-root hypotheses; no-lift and modulus-domination premises are statement-local.",
        "retained source-form companion",
        "RT-R1 interval contraction, RT-R5 carry-completed representative transfer, and RT-R12 lifted-cylinder seams express parts of the affine transport.",
        "A scalar or sheet transfer projection forgets least-representative choice, mechanical contact cut, ordered Christoffel genealogy, and statement-specific no-lift or canonical-root hypotheses.",
        "Use canonical cylinder, row, residue, carry, loss, and selector symbols; retain contact-cut coefficients and ordered-grammar exponents as source-local.",
    ),
    "IAH:sturmian-determinant": FamilyProfile(
        "Mechanical support index with a fixed intercept and centered local word; determinant rays retain their declared parent and support adjacency.",
        "Rotation coding on a rational circle, continued-fraction determinant pairs, and integer endpoint inequalities.",
        "Half-open Sturmian cylinders, signed wall depth, declared parent orientation, and no-wrap branch where stated.",
        "Mechanical-word and intercept hypotheses are essential; positivity enters through the declared near-critical positive-D profile and endpoint branch.",
        "no lossless translation",
        "RT-R1 can reproduce a contracted affine determinant after a root and interval are fixed.",
        "RT/RE class and transfer data do not recover the mechanical intercept, centered word, continued-fraction parent genealogy, wall side, or support-adjacency convention.",
        "Keep Sturmian cylinders, wall depths, and determinant-ray variables source-local; only already canonical row and parent symbols are shared.",
    ),
    "IAH:centered-damage-reset": FamilyProfile(
        "Physical suffix phases with the AB comparison and candidate rooted in the same orientation; reset direction is ordered.",
        "Real affine profile response and centered-height inequalities, with exact branchwise Green propagation.",
        "Consecutive suffix interval, upper-contact endpoint, and signed reset type (AB,candidate) are part of the theorem.",
        "Positive profile and positive suffix multipliers; SP-R36 is conditional on the stated floor-loss bound and SP-R37 on its contact-size hypotheses.",
        "retained source-form companion",
        "RT-R3 Green factorization expresses the same linear propagation once the source profile and cut are supplied.",
        "The Green projection alone forgets which local contact is last, the sign of the reset, the AB/candidate branch order, and the conditional floor-loss or contact premises.",
        "Use canonical centered heights, defect, segment multiplier, and Green kernel; keep contact endpoints and reset-local margins source-local.",
    ),
    "IAH:run-skeleton-endpoint-clearance": FamilyProfile(
        "Cyclic AB run skeleton rooted at the reflected cut or at a declared endpoint-root candidate; no independent rerooting of runs.",
        "Positive affine run recurrences over real/rational scalars, lifted discrepancy walks, cyclic interval counts, and Farey arithmetic.",
        "Forward run orientation, endpoint-pinned excursions, cyclic suffix intervals, strict endpoint convention, and lower-mechanical intercept convention.",
        "Positive sources and multipliers where stated; balanced/Christoffel, primitive, coprime, critical-pair, and parent-anchor hypotheses remain statement-local.",
        "no lossless translation",
        "RT-R10 interval-transfer hulls and RT-R3 Green response can encode individual affine intervals after the run skeleton and cut are supplied.",
        "The RT/RE projection does not reconstruct the AB run decomposition, reflected-cut convention, suffix interval order, critical Farey neighbor, or parent-anchor phase map.",
        "Keep run potentials, critical slopes, endpoint clearances, and reflected-cut maps source-local; share only canonical profile and parent notation.",
    ),
    "IAH:selector-terminal-arithmetic": FamilyProfile(
        "Declared selector phase or terminal prefix, with the active interval oriented in the standard integer order and residues represented least-nonnegatively unless signed explicitly.",
        "Integer intervals and congruence classes in Z/(3^o) or Z/(2^m), plus finite prefix-carry recurrences.",
        "Closed active cells, half-open modular residue conventions, signed interval (-2^(m-1),2^(m-1)], and ordered terminal zero/top boundaries.",
        "Positive-D and one-residue or small-window hypotheses where stated; terminal certificates retain their exact finite row/language envelope.",
        "retained source-form companion",
        "RT-R5 representative carry, RT-R7 bounded pin descent, and RT-R10 interval-transfer hulls express parts of the congruence and interval machinery.",
        "A transfer or pin projection forgets the selected active cell, backward endpoint orientation, Beatty support, terminal zero/top branch, and finite-language boundary.",
        "Reserve the selector modulus, residue, backward offset, active width, and signed terminal residue; keep Beatty and prefix-carry auxiliaries source-local.",
    ),
    "IAH:universal-loss-counterfamily": FamilyProfile(
        "Canonical maximum-walk bridge root in temporal odd-step order.",
        "Integer legal bridges, rooted translation-numerator loss, cyclic minimum, and a Knight boundary polynomial.",
        "Declared canonical root and forward temporal/Knight orders; the family is not rerooting-invariant.",
        "Coprime positive-D legal singleton bridges; the counterfamily is explicitly not integer admissible.",
        "retained source-form companion",
        "RE-R5 and RE-R6 supply the weighted bridge gauge and distinguish class-level obstruction from representative loss.",
        "Collapsing to the RE obstruction class discards the quantitative rooted and rotational loss ratios that make the counterexample.",
        "All persistent bridge, Knight, loss, and mechanical numerator symbols are already canonical; theorem-local family parameters remain local.",
    ),
    "IAH:span-pin-counterexample-certificate": FamilyProfile(
        "Canonical legal bridge root, contracted spans in source order, and both rearranged and actual Knight orientations.",
        "Rational repayment modulo X^u-2, adjacent CRT pins, ordered real-algebraic costs, and exact rational interval certificates.",
        "Contracted edge order is retained; rearranged order and actual Knight order are distinct typed evaluations.",
        "Legal low-height bridges with positive rational repayment on the exact deterministic panels; no integer-admissibility premise.",
        "retained source-form companion",
        "RT-R7 pin-lift descent and the canonical span/pin objects express the circuit being tested.",
        "The finite negative gap depends on population construction and cost ordering; the abstract RT pin circuit does not encode either certificate panel or admissibility status.",
        "Use canonical repayment, span, pin, lift-budget, and bridge symbols; keep the two certified gap functions theorem-local.",
    ),
    "source-level-historical": FamilyProfile(
        "Source-declared root, word, panel, or routing split; no additional canonical rerooting is inferred.",
        "Varies by source: combinatorial necklace counts, denominator bounds, generalized affine maps, finite exact panels, or selector routing predicates.",
        "Retain every source endpoint, parity, sign, and finite-domain convention literally.",
        "Retain the exact source hypotheses; diagnostic panels and routing identities do not gain theorem scope through canonicalization.",
        "retained source-form companion",
        "Only the row, affine-map, bridge, residue, or selector objects explicitly shared with current RT/RE are reusable.",
        "No uniform RT/RE projection exists across these source-level statements; generalized maps, external bounds, finite panels, and workflow splits carry distinct data.",
        "Use existing canonical objects where exact; introduce no persistent symbol for diagnostic panels, routing partitions, or generalized-map parameters.",
    ),
}


SOURCE_LEXICAL_CORES = {
    "CRF-R20": "$B_k,\\ell_k,m_k,s_k,r_k,h_k,d_k,q_k$",
    "CRF-R23": "$r_k,d_k,q_k,\\ell_{k+1},J,c,L$",
    "CRF-R24": "$\\operatorname{Cyl}(W),R(W),H(W),n_W,u_W,a,b$",
    "CRF-R28": "$A_W,B_W,D_W,\\rho_W,\\Omega(U,V),\\alpha,\\beta$",
    "SP-R1": "$R(w),q_t^{\\mathrm{tri}},\\ell_t,B$",
    "SP-R5": "$\\delta_{\\mathrm{cyc}},\\Delta_{\\mathrm{sh}},E_{\\mathrm{sh}},A_t^{\\mathrm{hom}},R_j,X_j,k_j$",
    "CRF-R18": "$B,k,s,a,v,\\ell,m,A,C,S,r_s,h_s,C_B^*,K_B$",
    "CRF-R22": "$k,t,L,d,v_{k,t},r_k,r_t,\\ell_t,c_k$",
    "CRF-R26": "$U,V,P,B,k,R(U),H(V),\\Xi(U,V),A,K_B$",
    "CRF-R30": "$U_{\\mathrm L},U_{\\mathrm R},\\Omega,\\alpha,\\beta,n(W),u(W)$",
    "CRF-F8": "$B(n),m_A,X_j,R_j,k_j,r_2(s),L$",
    "CRF-R19": "$p,K_B,\\Delta_{\\mathrm{mech}}^{\\mathrm{root}},\\omega_t^{(k)},s_{<k}$",
    "CRF-R31": "$U,V,b,t,c(U,V),D_U,D_V,n_U,u_U$",
    "CRF-R33": "$U,V,s,t,c(U,V),D_U,D_V$",
    "WU-R16": "$M,R_B,\\chi_B,C_B,\\tau_B,U_{\\mathrm{AB}},H(U_{\\mathrm{AB}}),A_B,e,p,N_p$",
    "WU-R17": "$p_{\\mathrm{loss}},e_{\\mathrm{loss}},U_{\\mathrm{loss}},R_{\\mathrm{loss}},H_{\\mathrm{loss}},s,S_{\\mathrm{loss}},V,s_V,Q_V$",
    "WU-R18": "$U,B,k,R,H,\\mathscr E(U;R),\\varepsilon_{n,u},\\bar\\varepsilon_{n,u},V,N,v$",
    "CRF-R29": "$U,V,N,s,t,\\Omega(U,V),D_U,D_V,A_U,B_V$",
    "L1-R1": "$r,s,\\mathfrak g_j,\\theta_j,d_j,q_j,I_w(s),A_w(s),B_w(s)$",
    "L1-R3": "$I_{2212121}(s),\\delta,M,J,P,n,u$",
    "L1-R4": "$\\delta,M,3u-2n,8u-5n,5u-3n$",
    "L2-R26": "$a_i,b_i,m,k,g_i,\\sigma_i,c_i,\\delta_i$",
    "L1-R7": "$U_{\\mathrm{par}},V_{\\mathrm{par}},u_\\Delta,\\Delta,\\delta_\\Delta,M_\\Delta$",
    "L1-R9": "$(n_k,u_k),k_{\\mathrm{cyl}},k_{\\mathrm{CFsmall}},\\Delta,U_{\\mathrm{par}},V_{\\mathrm{par}}$",
    "L1-R10": "$P,J,\\delta,\\kappa,n,u$",
    "L1-R11": "$A_{p,t},B_{p,t},\\Phi^{\\mathbb Z}_{p,t},\\Phi_{p,t},\\Pi_p,\\Pi_t,h_A^{\\mathrm{cmp}}(t)$",
    "L1-R12": "$U_{\\mathrm{par}},V_{\\mathrm{par}},p,t,b,h,O_*,C_*,\\Pi_*$",
    "SP-R12": "$J,y_j(x),z_j,P_j,r_j,\\mu_s,I_s,\\Omega_M,\\Delta_j$",
    "SP-R36": "$\\sigma_i,X_A(i),q_i,G_A^-(w),K_\\Delta,m_A$",
    "SP-R37": "$A(p+1,t),\\sigma_t,q_p,X_A(p),\\kappa,h_A(p),m_A$",
    "L2-R19": "$y_q,T_A,T_B,\\eta_q,P,\\mathcal E_q,N_A,N_B$",
    "L2-R22": "$q_i,a_i,b_i,u_i,\\phi_i,\\Gamma_i,H_i,P,\\mathcal H_i$",
    "L2-R24": "$\\phi_0,\\gamma_t,\\widehat H_t,A_t,S_t,G_t,\\delta_t,B_t,T_t,L_t$",
    "L2-R29": "$c_i,k,\\lambda_*,C_j,D,E_{\\rho_*},N_i(L),\\mu(i)$",
    "L2-R30": "$L_*,p_*,N_i(L),i_h,\\lambda_*,\\mu(i),E_{\\rho_*}$",
    "L2-R31": "$\\alpha,k,m,\\lambda_*,f(L),L_*,p_*,\\delta_*$",
    "L2-R32": "$\\alpha,k,m,\\lambda_*,\\delta_\\lambda,f(L),K,Q,\\mathcal D$",
    "L2-R33": "$c_j(\\beta),q(i),q_0,k,m,\\beta_i,\\mathcal D,i_h,\\Chi_{\\mathrm{rab}}$",
    "SP-R17": "$q_j,p^*,\\ell,X$",
    "SP-R20": "$m,H,N,e,h_0,e_h,v_2$",
    "SP-R22": "$m,N,e,u,\\langle3\\rangle_m,\\log_3,\\mathcal L_{N,H}$",
    "SP-R13": "$\\Pi_p,r_Q,W_p,\\tau_p,I_p,\\mathcal M_p$",
    "SP-R26": "$B_i,\\beta_i,\\mathcal A_i^{\\mathrm{term}},a_i,q_i,\\kappa_i,g$",
    "SP-R27": "$a_i,\\kappa_i,q_i,g,c_i,L$",
    "SP-R29": "$\\mathcal M_{p^*},n,m,L,\\eta_m^{\\pm}$",
    "CBR-R1": "$\\boldsymbol\\gamma_u,L_u,Q_{L_u}^{\\mathrm K},\\rho_{\\mathrm{mech}},\\Delta_{\\mathrm{mech}}^{\\mathrm{root}},\\Delta_{\\mathrm{rot}}$",
    "CBR-C2": "$\\mathcal P_{\\mathrm{LH}},B_L^{\\mathbb Q},\\theta,\\mu_i^{\\mathrm{pin}},\\operatorname{gap}_{\\mathrm{rearr}},\\operatorname{gap}_{\\mathrm{actual}}$",
    "CC-R9": "$I(n),\\mu(d),n,d$",
    "CC-R10": "$n,u,c_1,D$",
    "CRF-C1": "$(n,u,z),D,\\boldsymbol\\gamma,L,\\Delta_{\\mathrm{mech}}^{\\mathrm{root}},\\rho$",
    "CRF-C2": "$L,e_p,\\omega_p,\\Delta_{\\mathrm{mech}}^{\\mathrm{root}}$",
    "CBR-C1": "$(n,u,z),D,L,Q_L^\\partial,\\operatorname{ht}(L),\\operatorname{plat}_{\\mathrm K}(L)$",
    "ML-R7": "$m,d,\\rho_m(w),D_m,d_{\\min}(w;m)$",
    "ML-R8": "$m,d,w,[w],\\rho_m(w),D_m,d_{\\min}(w;m)$",
    "SP-R10": "$m(w),m_A,G_A^-(w),f,C,n,J,M$",
    "SP-R23": "$D,M,L,r,\\mathcal M_{p^*}$",
}

NO_LOSSLESS_CODES = {
    "CRF-R30",
    "L1-R1",
    "L1-R3",
    "L1-R4",
    "L2-R26",
    "L1-R7",
    "L1-R9",
    "L1-R10",
    "L1-R11",
    "L1-R12",
    "L2-R19",
    "L2-R22",
    "L2-R24",
    "L2-R29",
    "L2-R30",
    "L2-R31",
    "L2-R32",
    "L2-R33",
    "CC-R9",
    "CC-R10",
    "ML-R7",
    "ML-R8",
}

FINITE_POPULATIONS = {
    "CBR-C2": "Two deterministic seeded panels: 155,220 plus 144,000 unique legal bridges; 5,874 filtered residuals and both exact cost orientations.",
    "CRF-C1": "Certified exhaustive: 43 positive-D rows, 608 gap necklaces, 2<=n<=12.",
    "CRF-C2": "Certified exhaustive: 99 positive-D rows, 26,911 necklaces, 2<=n<=18; template claims retain their displayed subdomains.",
    "CBR-C1": "Certified exhaustive: 72,168 nonzero legal maximum-walk roots on 19 coprime IA-strip rows, 3<=n<=22.",
    "SP-R29": "Computer-assisted certificate on the 19 declared positive-D canonical convergent rows with 4<=n<=10000 and the exact SP-R28 language parameters.",
}

SOURCE_LEVEL_OVERRIDES = {
    "CC-R9": (
        "Primitive necklace counting over binary rotation classes.",
        "No transfer representative, legality, or positivity structure is part of the counting theorem.",
        "The necklace count has no lossless RT/RE translation because RT/RE begins after a word and representative data are fixed.",
    ),
    "CC-R10": (
        "Archimedean denominator lower bound over integer rows.",
        "Global n>=2 scope; no word, root, or representative hypotheses.",
        "The scalar Baker-type estimate is external analytic input, not a transfer-circuit realization.",
    ),
    "ML-R7": (
        "Generalized accelerated mx+d affine map over integers.",
        "Odd multiplier m, odd offset d, and D_m nonzero; not restricted to Collatz m=3,d=1.",
        "Specializing to the Collatz RT/RE circuit would discard the generalized multiplier and offset parameters.",
    ),
    "ML-R8": (
        "Generalized accelerated mx+d affine map plus primitive parity-necklace classification.",
        "Retains parity, sign, and primitivity checks after the generalized divisor criterion.",
        "The Collatz RT/RE formalism does not encode the full generalized-map classification without changing its coefficient data.",
    ),
}


@dataclass(frozen=True)
class TranslationRow:
    source_result: str
    provenance_family: str
    canonical_treatment: str
    admitted: str
    source_lexical_core: str
    rooting_and_order: str
    ambient_type: str
    orientation_and_endpoints: str
    legality_and_positivity: str
    finite_population: str
    exact_scope: str
    rt_re_outcome: str
    rt_re_connector: str
    translation_proof: str
    projection_loss: str
    glossary_action: str


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def build_rows(classification: list[dict[str, str]]) -> list[TranslationRow]:
    """Build the exact Phase D statement-level audit."""
    result: list[TranslationRow] = []
    admitted_codes = {
        row["source_result"] for row in classification if row["canonical_treatment"] != "archive-only provenance"
    }
    if admitted_codes != set(SOURCE_LEXICAL_CORES):
        missing = sorted(admitted_codes - set(SOURCE_LEXICAL_CORES))
        extra = sorted(set(SOURCE_LEXICAL_CORES) - admitted_codes)
        raise ValueError(f"lexical audit mismatch: missing={missing}, extra={extra}")

    for source in classification:
        code = source["source_result"]
        family = source["provenance_family"]
        profile = FAMILY_PROFILES[family]
        admitted = source["canonical_treatment"] != "archive-only provenance"
        if not admitted:
            result.append(
                TranslationRow(
                    source_result=code,
                    provenance_family=family,
                    canonical_treatment=source["canonical_treatment"],
                    admitted="no",
                    source_lexical_core="Not inventoried: archive-only provenance row.",
                    rooting_and_order="Not assessed in Phase D.",
                    ambient_type="Not assessed in Phase D.",
                    orientation_and_endpoints="Not assessed in Phase D.",
                    legality_and_positivity="Retain source status; no canonical import.",
                    finite_population="Not applicable.",
                    exact_scope=source["exact_scope"],
                    rt_re_outcome=ARCHIVE_OUTCOME,
                    rt_re_connector="None claimed.",
                    translation_proof="Not required because the row was not admitted in Phase C.",
                    projection_loss="Not assessed.",
                    glossary_action="No canonical symbol action.",
                )
            )
            continue

        ambient_type = profile.ambient_type
        legality = profile.legality_and_positivity
        projection_loss = profile.projection_loss
        if code in SOURCE_LEVEL_OVERRIDES:
            ambient_type, legality, projection_loss = SOURCE_LEVEL_OVERRIDES[code]
        outcome = "no lossless translation" if code in NO_LOSSLESS_CODES else profile.rt_re_outcome
        proof = (
            "No equivalence or corollary is claimed. The source proof remains "
            "authoritative; the connector comparison records shared typed "
            "operations only."
        )
        result.append(
            TranslationRow(
                source_result=code,
                provenance_family=family,
                canonical_treatment=source["canonical_treatment"],
                admitted="yes",
                source_lexical_core=SOURCE_LEXICAL_CORES[code],
                rooting_and_order=profile.rooting_and_order,
                ambient_type=ambient_type,
                orientation_and_endpoints=profile.orientation_and_endpoints,
                legality_and_positivity=legality,
                finite_population=FINITE_POPULATIONS.get(
                    code,
                    "Not a finite-population claim; retain the exact theorem scope.",
                ),
                exact_scope=source["exact_scope"],
                rt_re_outcome=outcome,
                rt_re_connector=profile.rt_re_connector,
                translation_proof=proof,
                projection_loss=projection_loss,
                glossary_action=profile.glossary_action,
            )
        )

    if len(result) != 60 or len({row.source_result for row in result}) != 60:
        raise ValueError("Phase D audit must contain 60 unique rows")
    admitted_rows = [row for row in result if row.admitted == "yes"]
    if len(admitted_rows) != 56:
        raise ValueError(f"expected 56 admitted rows, found {len(admitted_rows)}")
    if any(row.rt_re_outcome not in ADMITTED_OUTCOMES for row in admitted_rows):
        raise ValueError("admitted row has an invalid RT/RE outcome")
    if any(
        row.rt_re_outcome in {"exact equivalent realization", "proved corollary"}
        and "No equivalence or corollary is claimed" in row.translation_proof
        for row in admitted_rows
    ):
        raise ValueError("claimed RT/RE absorption lacks a translation proof")
    return result


def render_csv(rows: list[TranslationRow]) -> str:
    """Render deterministic CSV text."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(row) for row in rows)
    return output.getvalue()


def _compact(text: str, limit: int = 150) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else f"{text[: limit - 1].rstrip()}…"


def render_markdown(rows: list[TranslationRow]) -> str:
    """Render the readable Phase D audit."""
    admitted = [row for row in rows if row.admitted == "yes"]
    outcomes = Counter(row.rt_re_outcome for row in admitted)
    families: dict[str, list[TranslationRow]] = {}
    for row in admitted:
        families.setdefault(row.provenance_family, []).append(row)

    lines = [
        "# IA Historical Symbol And RT/RE Translation Audit",
        "",
        "Date: 2026-07-27",
        "",
        "Status: complete Phase D typed-symbol and RT/RE-absorption audit",
        "",
        "This audit covers all 60 Phase C rows. The 56 statements admitted as",
        "canonical statements, companions, or source-linked summaries receive a",
        "typed symbol boundary and a final RT/RE outcome. The four archive-only",
        "provenance rows remain visible but are not translated.",
        "",
        "The machine-readable authority is",
        "[`canonical-historical-symbol-translation.csv`](./canonical-historical-symbol-translation.csv).",
        "The lexical column inventories the type-bearing source symbols needed to",
        "identify each theorem; generic dummy indices and one-use proof variables",
        "remain theorem-local.",
        "",
        "## Absorption Result",
        "",
        "| RT/RE outcome | Admitted statements |",
        "|---|---:|",
    ]
    for outcome in sorted(ADMITTED_OUTCOMES):
        lines.append(f"| {outcome} | {outcomes[outcome]} |")
    lines.extend(
        [
            "",
            "No theorem-for-theorem exact equivalence or corollary is promoted by",
            "this pass. Shared affine, Green, carry, pin, and interval operations",
            "are recorded as connectors only. This is an affirmative audit result:",
            "none of the inspected source proofs establishes the root-, order-,",
            "representative-, and hypothesis-preserving translation required for",
            "an RT/RE equivalence claim.",
            "",
            "The two counterexample families remain in the exact bridge/loss and",
            "span/pin notation used by their canonical statements. Rewriting them",
            "into class-level RT/RE notation would remove the quantitative feature",
            "that supplies each counterexample.",
            "",
            "## Family Boundaries",
            "",
            "| Provenance family | Count | Default outcome | Shared connector | Data not preserved by projection |",
            "|---|---:|---|---|---|",
        ]
    )
    for family, family_rows in families.items():
        profile = FAMILY_PROFILES[family]
        family_outcomes = Counter(row.rt_re_outcome for row in family_rows)
        outcome_text = ", ".join(f"{key}: {value}" for key, value in sorted(family_outcomes.items()))
        lines.append(
            f"| `{family}` | {len(family_rows)} | {outcome_text} | "
            f"{_compact(profile.rt_re_connector)} | {_compact(profile.projection_loss)} |"
        )

    lines.extend(
        [
            "",
            "## Statement Audit",
            "",
            "Each typed boundary below combines the source root/order, ambient",
            "coefficient domain, endpoint convention, positivity/legality premise,",
            "and any exact finite-population field. The full unabridged values are",
            "in the CSV.",
            "",
        ]
    )
    for family, family_rows in families.items():
        lines.extend(
            [
                f"### `{family}`",
                "",
                "| Code | Source lexical core | Typed boundary | RT/RE disposition |",
                "|---|---|---|---|",
            ]
        )
        for row in family_rows:
            typed = (
                f"{row.rooting_and_order} {row.ambient_type} "
                f"{row.orientation_and_endpoints} {row.legality_and_positivity} "
                f"{row.finite_population}"
            )
            disposition = f"**{row.rt_re_outcome}.** {row.rt_re_connector} Projection loss: {row.projection_loss}"
            lines.append(
                f"| `{row.source_result}` | {row.source_lexical_core} | "
                f"{_compact(typed, 310)} | {_compact(disposition, 310)} |"
            )
        lines.append("")

    archive_rows = [row for row in rows if row.admitted == "no"]
    lines.extend(
        [
            "## Archive-Only Provenance Rows",
            "",
            "| Code | Phase D treatment |",
            "|---|---|",
        ]
    )
    lines.extend(
        f"| `{row.source_result}` | {row.rt_re_outcome}; no canonical symbol action. |" for row in archive_rows
    )
    lines.extend(
        [
            "",
            "## Translation-Proof Gate",
            "",
            "A future change to `exact equivalent realization` must prove a",
            "bijection or two inverse typed maps preserving the declared root,",
            "cyclic order, coefficient domain, endpoint representatives, and all",
            "legality and positivity hypotheses. A future `proved corollary` must",
            "name the exact RT/RE theorem and give the specialization proof.",
            "Vocabulary overlap, equality after forgetting a root, or agreement of",
            "one scalar determinant is insufficient.",
            "",
            "Existing source statements and their proofs remain authoritative. This",
            "register changes discoverability and symbol governance, not theorem",
            "scope or truth status.",
            "",
        ]
    )
    original = LAYOUT_ROOT / "docs/research/integer-admissibility/canonical-results-consolidation/canonical-historical-symbol-translation.md"
    return relocate_markdown("\n".join(lines), original, resolve_path(original))


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default input and output paths."""
    workspace = repo_root / "docs" / "research" / "integer-admissibility" / "canonical-results-consolidation"
    return {
        "classification": workspace / "reference/canonical-historical-classification.csv",
        "csv_output": workspace / "reference/canonical-historical-symbol-translation.csv",
        "markdown_output": workspace / "reference/canonical-historical-symbol-translation.md",
    }


def main() -> int:
    """Write or verify the Phase D audit outputs."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classification", type=Path, default=defaults["classification"])
    parser.add_argument("--csv-output", type=Path, default=defaults["csv_output"])
    parser.add_argument(
        "--markdown-output",
        type=Path,
        default=defaults["markdown_output"],
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if tracked outputs differ from generated content",
    )
    args = parser.parse_args()

    rows = build_rows(csv_rows(args.classification))
    rendered_csv = render_csv(rows)
    rendered_markdown = render_markdown(rows)
    if args.check:
        mismatches = []
        if not args.csv_output.exists() or args.csv_output.read_text(encoding="utf-8") != rendered_csv:
            mismatches.append(str(args.csv_output))
        if not args.markdown_output.exists() or args.markdown_output.read_text(encoding="utf-8") != rendered_markdown:
            mismatches.append(str(args.markdown_output))
        if mismatches:
            raise SystemExit(f"out-of-date Phase D outputs: {', '.join(mismatches)}")
        print("verified Phase D historical symbol/translation audit (56 admitted; 4 archive-only)")
        return 0

    args.csv_output.write_text(rendered_csv, encoding="utf-8")
    args.markdown_output.write_text(rendered_markdown, encoding="utf-8")
    print("wrote Phase D historical symbol/translation audit (56 admitted; 4 archive-only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
