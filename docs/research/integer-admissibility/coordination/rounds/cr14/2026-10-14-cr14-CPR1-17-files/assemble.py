"""Initial extraction stage; subsequent reviewed normalization is in CPR1/17.

Do not rerun on adopted files. This is provenance, not a regeneration command.
"""
# ruff: noqa: E501 -- exact long source/proof strings retained as assembly evidence.

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
IA = ROOT / "docs/research/integer-admissibility"
ROUNDS = IA / "coordination/rounds"
HERE = Path(__file__).resolve().parent


def rebase(s, source, dest):
    def link(m):
        url = m[1]
        if "://" in url or url.startswith("#"):
            return m[0]
        path, sep, anchor = url.partition("#")
        target = os.path.normpath(source.parent / path)
        return "](" + os.path.relpath(target, dest.parent) + (sep + anchor if sep else "") + ")"

    return re.sub(r"\]\(([^)]+)\)", link, s)


def notation(s):
    s = re.sub(r"\\\[(.*?)\\\]", lambda m: "\n```math\n" + m[1].strip() + "\n```\n", s, flags=re.S)
    s = re.sub(r"\\\((.*?)\\\)", lambda m: "$" + m[1] + "$", s, flags=re.S)
    return s


def tags(s, code):
    count = 0

    def block(m):
        nonlocal count
        count += 1
        body = m[1]
        # Keep any source tag as an explicit legacy alias; canonicalize its name.
        if r"\tag{" in body:
            body = re.sub(r"\\tag\{[^}]+\}", lambda x: r"\tag{" + code + "." + str(count) + "}", body)
        else:
            body = body.rstrip() + "\n" + r"\tag{" + code + "." + str(count) + "}\n"
        return "```math\n" + body + "```"

    return re.sub(r"```math\n(.*?)```", block, s, flags=re.S)


def insert(path, text):
    s = path.read_text()
    if "## Open boundary" in s:
        pos = s.index("## Open boundary")
    elif "## Open Boundary" in s:
        pos = s.index("## Open Boundary")
    elif "## Source map" in s:
        pos = s.index("## Source map")
    else:
        pos = len(s)
    path.write_text(s[:pos] + "\n" + text.strip() + "\n\n" + s[pos:])


cr = ROUNDS / "cr14/2026-10-14-cr14-OTTER14-30-prop.md"
c = cr.read_text()
if "## AOP-R59" in (IA / "direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md").read_text():
    raise SystemExit("Initial extraction already applied; use the adopted results, not this script.")
aop = IA / "direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md"
hs = IA / "results/IA-height-two-sparse-seam-results.md"
blocks = [
    ("AOP-R59", "Repeated-complete-word three-block integer equality", c[c.index("### A.1") : c.index("## 3.")]),
    (
        "AOP-R60",
        "Native integer moment/product bounds and paid common-step optimum",
        c[c.index("### B.1") : c.index("**Supporting hard comparison")],
    ),
    (
        "AOP-R61",
        "Two-break scalar rigidity and the disjoint-cycle boundary",
        c[c.index("**Sources:**", c.index("## 7.")) : c.index("## 8.")],
    ),
]
parts = []
for code, title, body in blocks:
    body = rebase(body, cr, aop)
    body = re.sub(r"^### ([ABC])\.", r"### " + code + r".\1.", body, flags=re.M)
    body = tags(body, code)
    parts.append(
        f"## {code} — {title}\n\n**Status: Proved conditional.** "
        "**Bound Result.** For the explicitly specified original-word, fixed-outside or scalar-profile domain below. "
        "These domains override cyclic-orbit defaults; indexed closure is not assumed. "
        "This is a dependent use of AOP-R56 product and a separately imposed first moment.\n\n" + body
    )
# C's research instruction belongs in the disposition ledger, not a theorem body.
parts[-1] = parts[-1].replace(
    "The actionable method consequence is to seek a genuine nonclosing hard ordinary-integer scalar escape with **at least three actual bad joins**, unless one is intentionally proving actual cycles.",
    "**Discussion.** A nonclosing hard ordinary-integer scalar assignment outside the two-cycle branch must have at least three actual bad joins.",
)
insert(aop, "\n\n".join(parts))

d = c[c.index("### D.1") : c.index("## 9.")]
d = rebase(d, cr, hs)
d = d.replace(
    "Integration must retain this condition and accessible source proofs/certificates; a missing source bridge holds D, not A–C.",
    "The construction is conditional on that inherited population and strengthened compatible selector; it does not establish the population independently.",
)
d = re.sub(r"^### D\.", "### IAHS-R9.", d, flags=re.M)
d = tags(d, "IAHS-R9")
insert(
    hs,
    "## IAHS-R9 — Conditional selected same-polynomial local/global integer obstruction\n\n"
    "**Status: Proved conditional.** **Bound Result.** Retain the explicitly widened source and inherited conditional word supply below; this is a selected method-class obstruction, with no unavoidable cycle-source inclusion.\n\n"
    + d,
)

frsource = ROUNDS / "fr04/2026-10-14-fr04-MAPLE04-15-files/results/FR04-supplement.md"
frdest = ROUNDS / "fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md"
f = frsource.read_text()
f = f[f.index("## Common Result Context") :]
f = f.replace("## Common Result Context", "## Supplemental common context for FR04-R9–R14", 1)
f = f.replace(
    "proposed consolidated statement pending assembly review", "adopted with independent final assembly acceptance"
)
f = f.replace("proposed consolidated statement", "adopted consolidated statement")
# Final receipt supersedes the draft's r0 review status without rewriting sources.
end = f.find("The independently returned `2026-10-14-fr04-ASPEN04-19-rev.md`")
if end >= 0:
    f = f[:end]
for i in range(6, 0, -1):
    f = f.replace(f"FRC15-R{i}", f"FR04-R{i + 8}")
f = f.replace("FRC15-C", "FR04-SC")
f = rebase(f, frsource, frdest)
f = f.replace("R3–R6", "FR04-R11–R14")
f = (
    """The 2026-10-14 supplement adopts two principal conditional interfaces
(FR04-R9/R10). FR04-R11–R14 are supporting analytic method/comparison lemmas,
carried as dependent scope guards rather than independent closing mechanisms.
Legacy FRC15-R1–R6 correspond respectively to FR04-R9–R14.

"""
    + f
)
f += "\nFinal assembled-source acceptance: [ASPEN04/20](../../2026-10-14-fr04-ASPEN04-20-rev.md). No optional held extension is a premise.\n"
insert(frdest, f)

rpsource = ROUNDS / "rp01/2026-10-14-rp01-DENALI01-55-prop.md"
rpdest = IA / "results/IA-temporal-information-results.md"
r = rpsource.read_text()
# Copy the reviewed scientific shared context, omitting operational header.
scientific = r[r.index("- **Scientific boundary:**") : r.index("## 1.")]
scientific = (
    scientific.replace("- **Scientific boundary:**", "**Domain.**")
    .replace("- **Eventual domain:**", "**Eventual domain.**")
    .replace("- **Structural grammar guard:**", "**Scope.**")
)
body = r[r.index("### R7.0") : r.index("## 2.")]
body = (
    body.replace("select for direct promotion", "original source information and cost")
    .replace("select for promotion", "source-dependent cost")
    .replace("promote only with repaired finite padding", "repaired physical/recognition padding")
    .replace(
        "select one reviewed information module with two distinguishable lemmas", "two distinct information lemmas"
    )
    .replace("select with exact Fuji correction", "rank price and corrected fixed-source application")
)
body = body.replace(
    "SUPPORTING DEPENDENT GEOMETRY, NOT NEW INDEPENDENT R7 INTEGER THEOREM", "Supporting dependent Green geometry"
)
body = body.replace("subject to HERON review", "independently accepted in HERON14/46")
body = body.replace(
    "**FUJI01/24 IS A SELF-CORRECTION TO THE PREVIOUS INDEPENDENT REVIEW, NOT AN INDEPENDENT REVIEW OF THE CORRECTION; its elementary fixed-source weight calculation is displayed below as a promotion-critical certificate for HERON14 to audit.**",
    "**The fixed-source correction in FUJI01/24 was independently checked and accepted in HERON14/45 and /46; the calculation below is a dependent same-source consequence.**",
)
# Remove draft audit language if present; no mathematical hypothesis changes.
body = body.replace("upon HERON independent acceptance", "with HERON14/46 independent acceptance")
body = notation(body)
scientific = notation(scientific)
# Add explicit derivations to each export module, preserving displayed statements.
proofs = {
    "A": """**Derivation.** Mechanical increments have neither consecutive zeros nor three consecutive ones in the stated strip. Eligible 11 centers have disjoint five-bit footprints. Enclosing a physical window in complete mechanical gap blocks bounds its eligible centers by the displayed ceiling plus boundary allowance. A mechanical factor and the chosen binary images determine the normal actual factor, giving F_11. Under full-D attainment, two distinct bounded positive odd states cannot have the same b-bit factor: their common parity cylinder is a single residue modulo 2^b, while both states lie below 2^b. Exceptions remove only the displayed endpoint-zero component allowance. Every exceptional positive site costs more than 3^{u-1}/4, whereas rho_mech is at most u Lambda 3^{u-1}; combining the factor shortage and this same-source loss gives the stated bound. Since C_0/8<1, F_11=o(u), proving the eventual conclusion.\n\n""",
    "B": """**Derivation.** Condition a uniformly chosen normal physical start on its mechanical source factor. That factor fixes eligible source positions; selected five-choice labels determine the actual factor. The entropy chain rule and concavity bound their total by the source frequency times the single original word's empirical label entropy, plus the mechanical/boundary code. Actual integer factor injectivity supplies the opposite logarithmic phase-count bound. The five disjoint-support Green prices give the stated cost mean on this same word. Gibbs' inequality for probabilities proportional to 2^{-4k_j} gives the displayed entropy upper, and the strict constants contradict the required factor diversity at cost at most 9/200. Exception frequency is o(1); no finite onset follows.\n\n""",
    "C": """**Derivation.** Extend a physical window by w_f at each end to include every intersecting footprint, then by w_r to decide all eligible images. The balanced mechanical word has at most its extended length plus one such factors. Independently enumerating all eligible choices overcounts the disjoint legal selections, so it is a valid upper. When a separate every-window selected cap is proved, enumeration by selected subsets yields the binomial sum; a global count alone cannot justify that replacement. Endpoint-zero components have the stated mechanical-aligned physical extent by telescoping g_t-a_t. Removing their padded windows, integer-cylinder injectivity bounds the remaining normal phases by the resulting factor repertoire. The positive Green price and the sublinear repertoire give the same exceptional-support and cost implication as A.\n\n""",
    "D": """**Derivation.** For D1, an equal-one-count selected patch is incident to at most (u/n)b+O(1) actual odd-root forward windows, by mechanical balance and the two cut footprints. Sum this incidence over all selected patches. For each fixed deficient selection threshold, binomial counting with the actual eligible list gives o(u) distinct words at the stated strict entropy exponent. Integer injectivity forces almost all normal odd starts above that threshold; summing their patch incidences yields N/n at least tau in the limit. For D2, use all normal physical starts instead: each selected footprint lies in at most b+w_f windows. Condition on the bounded extended mechanical factor and apply entropy subadditivity to the type bits, then Jensen to their actual mean incidences. This proves the displayed finite entropy inequality. At the stated good-start fractions, its strict exponent is below one, forcing the exceptional positive supports shown; G converts that support on the same bridge into cost.\n\n""",
    "E": """**Derivation.** Mechanical balance fixes the two eligible-source physical frequencies delta_0 and delta_1. Conditional factor entropy is bounded by the sum of their binary entropies; full-D integer injectivity gives the lower information demand. The displayed minimum loss per selected source is 3W/8 and W. Here eligible densities are per n physical starts, so N_selected/u tends to (1+alpha) delta_j P_j. Dividing by rho_mech/(uW) tending to 1/(2 ln 2) gives 2 ln 2 (1+alpha)=2 ln 3 as the coefficient of the weighted selection mean. Applying binary Gibbs with parameter 3 proves the displayed cost floor. The independent fixed-count source upper uses counts per u instead and therefore has coefficient 2 ln 2. These are conversions of one source measure, not two loss budgets.\n\n""",
    "F": """**Derivation.** The mechanical rotation intercept determines both source positions and rank-price bands after only O(b) shifted partition cuts. Conditional on this cell, encode each actual selected bit with the Gibbs distribution at its source's lower band price. Entropy subadditivity bounds the normal factor information by the sum of log_2(1+2^{-4k}) terms and four times the single original normalized loss. Mechanical balance gives the stated asymptotic band frequencies; the cell cost is O(log b)=o(b). Integer factor injectivity requires the displayed lower information rate. Summing the fixed eight bands gives I_8(4); rearrangement gives delta_*. For DTX39 use its actual selected counts and exact disjoint-support prices to obtain the uniform upper shown. The strict upper/lower separation excludes only that same source family.\n\n""",
    "G": """**Derivation.** Since L_t is a positive integer on its S support sites, each contributes at least omega_t/2 to Delta. The coprime rank map permutes 0,...,u-1 and Lambda^{t/u} is at least one. The minimum sum of S terms 2^{-r/u} uses the S largest ranks; summing that geometric tail and dividing by the upper bound rho_mech<=Lambda 3^{u-1} sum_r 2^{-r/u} yields (2^{S/u}-1)/(2 Lambda), with strictness from Lambda>1 and a nonzero bridge. The displayed support consequences use this same inequality once.\n\n""",
}
# Append proof at each subsection's end before the next source group.
chunks = re.split(r"(?=^### (?:R7\.[A-F]|G) —)", body, flags=re.M)
rebuilt = []
for chunk in chunks:
    m = re.match(r"### (?:R7\.([A-F])|(G)) —", chunk)
    if m:
        key = m[1] or m[2]
        chunk = chunk.rstrip() + "\n\n" + proofs[key]
        chunk = (
            chunk.replace("### R7." + key, "### IATI-R7." + key, 1)
            if key != "G"
            else chunk.replace("### G —", "### IATI-R7.G —", 1)
        )
    rebuilt.append(chunk)
body = "".join(rebuilt)
body = tags(body, "IATI-R7")
text = (
    "## IATI-R7 — Local source-template information and original positive cost\n\n**Status: Proved conditional.** **Bound Result.** Modules A–F retain their separate source grammars; G is a dependent geometry lemma, not an additional integer-selective resource.\n\n"
    + scientific
    + "\n"
    + body
)
text = rebase(text, rpsource, rpdest)
text += "\nIndependent final assembly and correction acceptance: [HERON14/46](../coordination/rounds/cr14/2026-10-14-cr14-HERON14-46-rev.md).\n"
insert(rpdest, text)

# Record exact reviewed inputs and current export identities for integration review.
paths = [cr, frsource, rpsource, aop, hs, frdest, rpdest]
(HERE / "assembly-hashes.json").write_text(
    json.dumps({str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}, indent=2) + "\n"
)
print("Assembled four existing result objects.")
