"""Check the L5 parent/child active-cell separation certificate."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path
from statistics import median


def profile_int(values: list[int]) -> str:
    """Return min/q50/top for integers."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]}/{int(median(ordered))}/{ordered[-1]}"


def profile_float(values: list[float]) -> str:
    """Return min/q50/top for floats."""
    if not values:
        return "-"
    ordered = sorted(values)
    return f"{ordered[0]:.6g}/{median(ordered):.6g}/{ordered[-1]:.6g}"


def parent_key(path: Path, row: dict[str, str]) -> tuple[str, int, int, int, int, int]:
    """Return the join key for a parent ridge-basin row."""
    return (
        path.as_posix(),
        int(row["start"]),
        int(row["length"]),
        int(row["odd_steps"]),
        int(row["suffix_start"]),
        int(row["suffix_stop"]),
    )


def child_key(row: dict[str, str]) -> tuple[str, int, int, int, int, int]:
    """Return the join key for a first-downcrossing row."""
    length, odd_steps = (int(part) for part in row["row"].strip("()").split(","))
    return (
        row["source_csv"],
        int(row["start"]),
        length,
        odd_steps,
        int(row["suffix_start"]),
        int(row["suffix_stop"]),
    )


def read_parent_rows(paths: tuple[Path, ...]) -> dict[tuple[str, int, int, int, int, int], dict[str, str]]:
    """Read parent rows with nonempty bad intervals."""
    rows: dict[tuple[str, int, int, int, int, int], dict[str, str]] = {}
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                if int(row["bad_integer_count"]) <= 0:
                    continue
                rows[parent_key(path, row)] = row
    return rows


def read_child_rows(path: Path) -> list[dict[str, str]]:
    """Read first-downcrossing rows."""
    with path.open() as handle:
        return list(csv.DictReader(handle))


def violation_messages(
    child: dict[str, str],
    parent: dict[str, str] | None,
) -> list[str]:
    """Return certificate violations for one child row."""
    if parent is None:
        return ["missing parent"]
    checks = (
        (int(parent["q_p_minus_bad_last_x"]) <= 0, "parent Q_p <= bad_last_x"),
        (int(parent["bad_last_ge_suffix_modulus"]) != 0, "parent bad_last_x >= suffix_modulus"),
        (int(parent["bad_low_prefix_lift_count"]) > 0, "parent low-prefix progression hit"),
        (int(parent["bad_suffix_prefix_lift_count"]) > 0, "parent suffix-prefix progression hit"),
        (int(parent["r2_in_bad_interval"]) != 0, "parent suffix residue in bad interval"),
        (int(child["last_x"]) > int(parent["bad_last_x"]), "child beta_r > parent bad_last_x"),
        (int(child["q_p_minus_last"]) <= 0, "child Q_p <= beta_r"),
        (int(child["low_prefix_hit_count"]) > 0, "child low-prefix progression hit"),
        (int(child["suffix_hit_count"]) > 0, "child suffix progression hit"),
    )
    return [message for failed, message in checks if failed]


def main() -> None:
    """Run the certificate check."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first_downcrossing_csv", type=Path)
    parser.add_argument("parent_csv", nargs="+", type=Path)
    parser.add_argument("--show", type=int, default=10)
    args = parser.parse_args()

    parents = read_parent_rows(tuple(args.parent_csv))
    children = read_child_rows(args.first_downcrossing_csv)
    violations: list[tuple[dict[str, str], list[str]]] = []
    last_minus_parent: list[int] = []
    q_p_minus_parent: list[int] = []
    q_p_minus_child: list[int] = []
    actual_r_margin: list[float] = []
    r_minus_s_out: list[int] = []
    strict_sources: Counter[str] = Counter()
    equality_count = 0
    for child in children:
        parent = parents.get(child_key(child))
        messages = violation_messages(child, parent)
        if messages:
            violations.append((child, messages))
            continue
        if parent is None:
            continue
        parent_last = int(parent["bad_last_x"])
        child_last = int(child["last_x"])
        last_minus_parent.append(child_last - parent_last)
        q_p_minus_parent.append(int(parent["q_p_minus_bad_last_x"]))
        q_p_minus_child.append(int(child["q_p_minus_last"]))
        actual_r_margin.append(float(child["actual_r_scale_margin"]))
        r_minus_s_out.append(int(child["r_arg"]) - int(child["s_out_arg"]))
        strict_sources[child["strict_source"]] += 1
        equality_count += child_last == parent_last

    print("# L5 Separation Certificate Check")
    print()
    print(f"- parent bad intervals: `{len(parents)}`")
    print(f"- child intervals: `{len(children)}`")
    print(f"- violations: `{len(violations)}`")
    print(f"- child beta equals parent beta: `{equality_count}`")
    print(f"- child beta-parent beta min/q50/top: `{profile_int(last_minus_parent)}`")
    print(f"- parent Q_p-parent beta min/q50/top: `{profile_int(q_p_minus_parent)}`")
    print(f"- child Q_p-child beta min/q50/top: `{profile_int(q_p_minus_child)}`")
    print(f"- r_arg-S_out_arg min/q50/top: `{profile_int(r_minus_s_out)}`")
    print(f"- actual q_r(Q_p)/m_A-U min/q50/top: `{profile_float(actual_r_margin)}`")
    print(f"- strict lower sources: {dict(strict_sources)}")
    if violations:
        print()
        print("## Violations")
        for child, messages in violations[: args.show]:
            print(
                "- "
                f"source={child.get('source_csv')} "
                f"start={child.get('start')} "
                f"r={child.get('r_arg')} "
                f"messages={'; '.join(messages)}"
            )
        sys.exit(1)


if __name__ == "__main__":
    main()
