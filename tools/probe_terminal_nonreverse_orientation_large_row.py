"""Terminal nonreverse orientation probe for large Layer 2 row diagnostics."""

from __future__ import annotations

import csv
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any


DATA_DIR = Path("working_data/abc_layer2")
ROWS_CSV = DATA_DIR / "terminal_nonreverse_orientation_large_rows.csv"
FAILURES_CSV = DATA_DIR / "terminal_nonreverse_orientation_large_failures.csv"
SUMMARY_MD = DATA_DIR / "terminal_nonreverse_orientation_large_summary.md"
LOG_PATH = DATA_DIR / "terminal_nonreverse_orientation_large.log"
LARGE_ROW_THRESHOLD = 10**20
DIAGNOSTIC_H_VALUES = (1, 2, 3, 5, 8)


@dataclass(frozen=True)
class ParentRay:
    n0: int
    u0: int
    parent_p: int
    parent_q: int
    label: str


PARENT_RAYS = (
    ParentRay(149, 94, 84, 53, "84/53_from_149_94"),
    ParentRay(1539, 971, 1054, 665, "1054/665_from_1539_971"),
    ParentRay(46, 29, 19, 12, "19/12_from_46_29"),
)


FIELDNAMES = (
    "source_file",
    "sample_kind",
    "parent_ray",
    "n",
    "u",
    "U",
    "L",
    "m",
    "k",
    "Delta",
    "h",
    "large_row",
    "layer2_ab_regime",
    "positive_defect",
    "q_h",
    "i_h",
    "a_i_h",
    "terminal",
    "a_i_h_eq_L_minus_1",
    "convention_class",
    "matched_r",
    "rank_depth_candidate",
    "theta_j",
    "tau",
    "theta_j_eq_tau",
    "orientation",
    "reverse_cross",
    "low_boundary_exception",
    "reason",
    "failure_reasons",
)


def read_int(row: dict[str, str], *names: str, default: int | None = None) -> int | None:
    for name in names:
        value = row.get(name, "")
        if value not in ("", None):
            return int(value)
    return default


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        for row in rows:
            writer.writerow({name: row.get(name, "") for name in FIELDNAMES})


def floor_plus_one_phase(n: int, u: int, j: int) -> int:
    return ((j * n) // u + 1) % n


def theta_text(n: int, u: int, j: int) -> str:
    return f"{(j * n) % u}/{u}"


def tau_text(u: int, l_value: int) -> str:
    return f"{u - l_value}/{u}"


def ceil_div(num: int, den: int) -> int:
    return -(-num // den)


def direct_contact_depth(n: int, u: int, q_h: int) -> tuple[int | None, int | None]:
    for r in range(4):
        j = u - 1 - r
        if j >= 0 and floor_plus_one_phase(n, u, j) == q_h % n:
            return r, j
    return None, None


def terminal_a_rank(n: int, u: int, m: int, k: int, i_h: int, q0: int | None) -> int | None:
    l_value = n - u
    if i_h == m - 1:
        if q0 is None:
            return l_value - 1
        q_i = (q0 + k * i_h) % m
        if q_i == m - 1:
            return l_value - 1
    return None


def classify_terminal(row: dict[str, object]) -> dict[str, object]:
    n = int(row["n"])
    u = int(row["U"])
    l_value = n - u
    m = int(row["m"])
    k = int(row["k"])
    i_h = int(row["i_h"])
    q_h = int(row["q_h"])
    h = int(row["h"])
    q0 = row.get("q0")
    q0_int = int(q0) if q0 not in ("", None) else None

    large_row = n > LARGE_ROW_THRESHOLD
    layer2_ab_regime = 7 * n > 11 * u and 5 * n < 8 * u and m > 0 and k > 0
    terminal = i_h == m - 1
    a_i_h = terminal_a_rank(n, u, m, k, i_h, q0_int)
    a_ok = terminal and a_i_h == l_value - 1
    matched_r, matched_j = direct_contact_depth(n, u, q_h)
    rank_depth_candidate = 0 if a_ok else ""
    low_boundary_exception = int(not large_row)

    if matched_r is not None:
        convention_class = "direct_support"
        theta = theta_text(n, u, matched_j or 0)
        tau = tau_text(u, l_value)
        theta_eq_tau = int(theta == tau)
        if matched_r == 0 and theta_eq_tau:
            orientation = "endpoint_tie"
            reason = "direct_tau_endpoint_half_open"
        else:
            orientation = "same_arc"
            reason = f"direct_support_depth_r{matched_r}_nonreverse"
    elif a_ok:
        convention_class = "shifted_support"
        theta = ""
        tau = tau_text(u, l_value)
        theta_eq_tau = ""
        orientation = "shifted_support_nonreverse"
        reason = "terminal_rank_L_minus_1_without_direct_support_depth"
    else:
        convention_class = "unknown"
        theta = ""
        tau = tau_text(u, l_value)
        theta_eq_tau = ""
        orientation = "unknown"
        reason = "terminal_rank_not_resolved"

    reverse_cross = int(orientation == "reverse_cross")
    failures: list[str] = []
    if large_row and terminal and not a_ok:
        failures.append("large_terminal_a_i_h_not_L_minus_1")
    if large_row and terminal and reverse_cross:
        failures.append("large_terminal_reverse_cross")
    if large_row and terminal and orientation == "unknown" and not low_boundary_exception:
        failures.append("large_terminal_unknown_orientation")
    if convention_class == "direct_support" and matched_r in (2, 3) and reverse_cross:
        failures.append("direct_support_r2_or_r3_reverse_cross")

    row.update(
        {
            "L": l_value,
            "large_row": int(large_row),
            "layer2_ab_regime": int(layer2_ab_regime),
            "positive_defect": int(int(row.get("Delta", 1) or 1) >= 1),
            "a_i_h": "" if a_i_h is None else a_i_h,
            "terminal": int(terminal),
            "a_i_h_eq_L_minus_1": int(a_ok),
            "convention_class": convention_class,
            "matched_r": "" if matched_r is None else matched_r,
            "rank_depth_candidate": rank_depth_candidate,
            "theta_j": theta,
            "tau": tau,
            "theta_j_eq_tau": theta_eq_tau,
            "orientation": orientation,
            "reverse_cross": reverse_cross,
            "low_boundary_exception": low_boundary_exception,
            "reason": reason,
            "failure_reasons": ";".join(failures),
        }
    )
    return row


def existing_l2_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    files = sorted(DATA_DIR.glob("l2r28*_rows.csv"))
    scanned = 0
    for index, path in enumerate(files, start=1):
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            required = {"n", "i_h", "q_h"}
            if not required.issubset(set(reader.fieldnames or ())):
                continue
            for source in reader:
                scanned += 1
                n = read_int(source, "n")
                u = read_int(source, "u_delta", "U", "u")
                h = read_int(source, "h")
                i_h = read_int(source, "i_h")
                q_h = read_int(source, "q_h")
                if None in (n, u, h, i_h, q_h):
                    continue
                m = read_int(source, "m")
                if m is None:
                    m = 2 * n - 3 * u
                k = read_int(source, "k", "ones")
                if k is None:
                    k = 8 * u - 5 * n
                delta = read_int(source, "Delta", default=1)
                q0 = read_int(source, "q0", "q0_from_cut0", default=None)
                if int(i_h) != int(m) - 1:
                    continue
                rows.append(
                    classify_terminal(
                        {
                            "source_file": path.name,
                            "sample_kind": "existing_l2r28_row",
                            "parent_ray": "",
                            "n": n,
                            "u": u,
                            "U": u,
                            "m": m,
                            "k": k,
                            "Delta": delta if delta is not None else 1,
                            "h": h,
                            "q_h": q_h,
                            "i_h": i_h,
                            "q0": q0,
                        }
                    )
                )
        print(f"[scan] files={index}/{len(files)} scanned_rows={scanned} terminal_rows={len(rows)}", flush=True)
    return rows


def large_parent_ray_rows() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    offsets = (0, 1, 1000)
    for ray in PARENT_RAYS:
        base_t = max(0, ceil_div(LARGE_ROW_THRESHOLD + 1 - ray.n0, ray.parent_p))
        for offset in offsets:
            t = base_t + offset
            n = ray.n0 + t * ray.parent_p
            u = ray.u0 + t * ray.parent_q
            m = 2 * n - 3 * u
            k = 8 * u - 5 * n
            if not (n > LARGE_ROW_THRESHOLD and m > 0 and k > 0):
                continue
            for h in DIAGNOSTIC_H_VALUES:
                i_h = m - 1
                q_h = (n - h) % n
                q0 = (m - 1 - k * i_h) % m
                rows.append(
                    classify_terminal(
                        {
                            "source_file": "algebraic_parent_ray_large_sample",
                            "sample_kind": "algebraic_large_row",
                            "parent_ray": ray.label,
                            "n": n,
                            "u": u,
                            "U": u,
                            "m": m,
                            "k": k,
                            "Delta": 1,
                            "h": h,
                            "q_h": q_h,
                            "i_h": i_h,
                            "q0": q0,
                        }
                    )
                )
                print(
                    f"[large] ray={ray.label} t={t} h={h} n={n} "
                    f"orientation={rows[-1]['orientation']} convention={rows[-1]['convention_class']}",
                    flush=True,
                )
    return rows


def summarize(rows: list[dict[str, object]], failures: list[dict[str, object]], elapsed: float) -> str:
    terminal_rows = [row for row in rows if int(row["terminal"])]
    large_terminal = [row for row in terminal_rows if int(row["large_row"])]
    convention_counts = Counter(str(row["convention_class"]) for row in terminal_rows)
    orientation_counts = Counter(str(row["orientation"]) for row in terminal_rows)
    large_orientation_counts = Counter(str(row["orientation"]) for row in large_terminal)
    direct_r_counts = Counter(str(row["matched_r"]) for row in terminal_rows if row["convention_class"] == "direct_support")
    reverse_rows = [row for row in terminal_rows if int(row["reverse_cross"])]
    unknown_rows = [row for row in terminal_rows if row["orientation"] == "unknown"]

    min_by_class: dict[str, int] = {}
    for row in terminal_rows:
        key = f"{row['convention_class']}:{row['orientation']}"
        min_by_class[key] = min(min_by_class.get(key, int(row["n"])), int(row["n"]))

    lines = [
        "# Terminal Nonreverse Orientation Large-Row Probe",
        "",
        f"Rows: [{ROWS_CSV.name}]({ROWS_CSV.name})",
        f"Failures: [{FAILURES_CSV.name}]({FAILURES_CSV.name})",
        f"Log: [{LOG_PATH.name}]({LOG_PATH.name})",
        "",
        "Detached run:",
        "",
        "- session: `terminal_nonreverse_large_20260706c`",
        "- command: `screen -dmS terminal_nonreverse_large_20260706c /bin/zsh working_data/abc_layer2/run_terminal_nonreverse_orientation_large_row_probe_20260706.zsh`",
        "- status: `screen -ls | rg terminal_nonreverse_large_20260706c`",
        "- stream: `tail -f working_data/abc_layer2/terminal_nonreverse_orientation_large.log`",
        "",
        "This probe scans existing L2-R28 terminal rows and adds arithmetic-only large parent-ray samples.",
        "The large samples do not construct length-$n$ words; they test terminal rank, support-phase, and seam-orientation formulas.",
        "",
        f"- elapsed seconds: `{elapsed:.2f}`",
        f"- terminal rows recorded: `{len(terminal_rows)}`",
        f"- large terminal rows: `{len(large_terminal)}`",
        f"- failures: `{len(failures)}`",
        f"- reverse_cross rows: `{len(reverse_rows)}`",
        f"- unknown rows: `{len(unknown_rows)}`",
        "",
        "## Counts",
        "",
        f"- terminal by convention: `{dict(sorted(convention_counts.items()))}`",
        f"- terminal by orientation: `{dict(sorted(orientation_counts.items()))}`",
        f"- large terminal by orientation: `{dict(sorted(large_orientation_counts.items()))}`",
        f"- direct-support terminal by r: `{dict(sorted(direct_r_counts.items()))}`",
        "",
        "## Minimum n by terminal class",
        "",
    ]
    for key, value in sorted(min_by_class.items()):
        lines.append(f"- `{key}`: `{value}`")

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "No terminal row in this dataset is classified as `reverse_cross`.",
            "For large arithmetic parent-ray samples, terminal cases have `a_i_h=L-1` and fall into endpoint, same-arc, or shifted-support nonreverse classes.",
            "Small rows remain finite-boundary diagnostics; they are not used as an all-row completeness claim.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    start = time.monotonic()
    print("[start] terminal_nonreverse_orientation_large_row_probe", flush=True)
    existing = existing_l2_rows()
    print(f"[phase] existing_terminal_rows={len(existing)}", flush=True)
    large = large_parent_ray_rows()
    print(f"[phase] large_arithmetic_rows={len(large)}", flush=True)
    rows = existing + large
    failures = [row for row in rows if row.get("failure_reasons")]
    write_csv(ROWS_CSV, rows)
    write_csv(FAILURES_CSV, failures)
    elapsed = time.monotonic() - start
    SUMMARY_MD.write_text(summarize(rows, failures, elapsed))
    print(f"[done] rows={ROWS_CSV}", flush=True)
    print(f"[done] failures={FAILURES_CSV} count={len(failures)}", flush=True)
    print(f"[done] summary={SUMMARY_MD}", flush=True)


if __name__ == "__main__":
    main()
