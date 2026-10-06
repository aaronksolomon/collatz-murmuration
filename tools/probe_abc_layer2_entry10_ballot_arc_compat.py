"""Entry 10 cyclic-ballot pairing and reflected-arc compatibility probe."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_abc_layer2_corrected_green_witness import append_csv_rows
from tools.probe_abc_layer2_p1_endpoint_spectrum import parse_row_filter
from tools.probe_abc_layer2_reflected_two_arc_kernel import in_forward_open_closed

DEFAULT_INPUT_CSV = Path("working_data/abc_layer2/word_perturbation_obstruction_lower_to_7205_h64_20260704_rows.csv")
DEFAULT_OUTPUT_PREFIX = Path("working_data/abc_layer2/entry10_ballot_arc_compat_small_20260706")


def bitword_tuple(text: str) -> tuple[int, ...]:
    return tuple(int(char) for char in text.strip())


def parse_h_values(spec: str) -> set[int] | None:
    if not spec.strip():
        return None
    values: set[int] = set()
    for chunk in spec.split(","):
        item = chunk.strip()
        if not item:
            continue
        if "-" in item:
            lo_text, hi_text = item.split("-", 1)
            values.update(range(int(lo_text), int(hi_text) + 1))
        else:
            values.add(int(item))
    return values


def read_source_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def cumulative_values(d_values: tuple[int, ...]) -> tuple[int, ...]:
    total = 0
    values = [0]
    for value in d_values:
        total += value
        values.append(total)
    return tuple(values)


def candidate_cuts(d_values: tuple[int, ...], *, local_reflected: int) -> list[tuple[str, int]]:
    cumulative = cumulative_values(d_values)
    min_value = min(cumulative[:-1])
    max_value = max(cumulative[:-1])
    cuts: list[tuple[str, int]] = []
    for index, value in enumerate(cumulative[:-1]):
        if value == min_value:
            cuts.append(("min_D", index))
        if value == max_value:
            cuts.append(("max_D", index))
    cuts.append(("boundary_2", 0))
    cuts.append(("boundary_s_h", local_reflected))
    seen: set[tuple[str, int]] = set()
    unique: list[tuple[str, int]] = []
    for item in cuts:
        if item not in seen:
            unique.append(item)
            seen.add(item)
    return unique


def unwrapped_indices(length: int, cut: int) -> tuple[int, ...]:
    return tuple((cut + offset) % length for offset in range(length))


def ballot_pairs(
    d_values: tuple[int, ...],
    *,
    cut: int,
) -> tuple[list[tuple[int, int, int, int]], int, int]:
    """Match removals to later insertions in the order unwrapped at cut.

    Returns `(pairs, underflow_count, leftover_count)`, where each pair is
    `(b_local, a_local, b_unwrapped, a_unwrapped)` with `D_b=-1`, `D_a=+1`.
    """
    stack: list[tuple[int, int]] = []
    pairs: list[tuple[int, int, int, int]] = []
    underflow = 0
    for unwrapped, local in enumerate(unwrapped_indices(len(d_values), cut)):
        value = d_values[local]
        if value == -1:
            stack.append((local, unwrapped))
        elif value == 1:
            if not stack:
                underflow += 1
                continue
            b_local, b_unwrapped = stack.pop()
            pairs.append((b_local, local, b_unwrapped, unwrapped))
    return pairs, underflow, len(stack)


def arc_label(*, local_index: int, n: int, parent_p: int, s_h: int, phase_shift: int) -> str:
    phase = (2 + local_index + phase_shift) % n
    if in_forward_open_closed(start=2, stop=s_h, phase=phase, n=n):
        return "I"
    return "II"


def block_stats(
    d_values: tuple[int, ...],
    *,
    cut: int,
    b_unwrapped: int,
    a_unwrapped: int,
) -> dict[str, object]:
    order = unwrapped_indices(len(d_values), cut)
    block_values = [d_values[order[position]] for position in range(b_unwrapped + 1, a_unwrapped + 1)]
    total = sum(block_values)
    prefix = 0
    prefixes: list[int] = []
    for value in block_values[:-1]:
        prefix += value
        prefixes.append(prefix)
    return {
        "block_len": len(block_values),
        "block_sum_D": total,
        "proper_prefix_min_D": min(prefixes) if prefixes else 0,
        "proper_prefix_max_D": max(prefixes) if prefixes else 0,
        "block_sum_pass": int(total == 1),
    }


def compact_values(values: list[object] | tuple[object, ...], *, limit: int = 16) -> str:
    if len(values) <= limit:
        return ",".join(str(value) for value in values)
    return ",".join(str(value) for value in values[:limit]) + f",...;count={len(values)}"


def cyclic_distance(length: int, left: int, right: int) -> int:
    forward = (left - right) % length
    backward = (right - left) % length
    return min(forward, backward)


def min_or_blank(values: list[int]) -> int | str:
    return min(values) if values else ""


def max_or_blank(values: list[int]) -> int | str:
    return max(values) if values else ""


def build_rows(  # noqa: C901
    source_rows: list[dict[str, str]],
    *,
    include_rows: set[tuple[int, int]] | None,
    h_values: set[int] | None,
    phase_shift: int,
    progress_every: int,
    emit_pair_rows: bool,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    summary_rows: list[dict[str, object]] = []
    pair_rows: list[dict[str, object]] = []
    filtered = [
        row
        for row in source_rows
        if (include_rows is None or (int(row["n"]), int(row["u"])) in include_rows)
        and (h_values is None or int(row["h"]) in h_values)
    ]
    total = len(filtered)

    for row_index, source in enumerate(filtered, start=1):
        n = int(source["n"])
        u = int(source["u"])
        baseline_u = int(source["baseline_u"])
        parent_p = int(source["parent_P"])
        parent_q = int(source["parent_Q"])
        delta = int(source["Delta"])
        h = int(source["h"])
        p = int(source["p"])
        b = int(source["b"])
        s_h = int(source["rDelta"])
        local_reflected = (s_h - 2) % parent_p
        baseline = bitword_tuple(source["segment_word_baseline"])
        defect = bitword_tuple(source["segment_word_defect"])
        if len(baseline) != parent_p or len(defect) != parent_p:
            raise ValueError(f"unexpected segment length for ({n},{u}) h={h}")
        d_values = tuple(new - old for old, new in zip(baseline, defect, strict=True))
        d_counter = Counter(d_values)
        sum_d = sum(d_values)
        cuts = candidate_cuts(d_values, local_reflected=local_reflected)
        cumulative = cumulative_values(d_values)
        global_min_cuts = [index for index, value in enumerate(cumulative[:-1]) if value == min(cumulative[:-1])]
        global_max_cuts = [index for index, value in enumerate(cumulative[:-1]) if value == max(cumulative[:-1])]
        atom_boundary_2 = (-phase_shift) % parent_p
        atom_boundary_s = (local_reflected - phase_shift) % parent_p

        for cut_type, cut in cuts:
            pairs, underflow, leftover = ballot_pairs(d_values, cut=cut)
            class_counts: Counter[str] = Counter()
            block_sum_pass = 0
            same_arc_block_pass = 0
            reverse_pairs: list[str] = []
            reverse_s_distances: list[int] = []
            reverse_any_boundary_distances: list[int] = []
            reverse_spans: list[int] = []
            pair_s_distances: list[int] = []
            pair_any_boundary_distances: list[int] = []
            same_arc_s_distances: list[int] = []
            good_cross_s_distances: list[int] = []
            pair_count_by_block_sum: Counter[int] = Counter()
            for pair_index, (b_local, a_local, b_unwrapped, a_unwrapped) in enumerate(pairs):
                b_arc = arc_label(
                    local_index=b_local,
                    n=n,
                    parent_p=parent_p,
                    s_h=s_h,
                    phase_shift=phase_shift,
                )
                a_arc = arc_label(
                    local_index=a_local,
                    n=n,
                    parent_p=parent_p,
                    s_h=s_h,
                    phase_shift=phase_shift,
                )
                if a_arc == b_arc:
                    pair_class = f"same_{a_arc}"
                elif a_arc == "I" and b_arc == "II":
                    pair_class = "good_cross"
                else:
                    pair_class = "reverse_cross"
                    reverse_pairs.append(f"{b_local}->{a_local}")
                endpoint_s_distance = min(
                    cyclic_distance(parent_p, b_local, atom_boundary_s),
                    cyclic_distance(parent_p, a_local, atom_boundary_s),
                )
                endpoint_any_boundary_distance = min(
                    endpoint_s_distance,
                    cyclic_distance(parent_p, b_local, atom_boundary_2),
                    cyclic_distance(parent_p, a_local, atom_boundary_2),
                )
                pair_s_distances.append(endpoint_s_distance)
                pair_any_boundary_distances.append(endpoint_any_boundary_distance)
                if pair_class == "reverse_cross":
                    reverse_s_distances.append(endpoint_s_distance)
                    reverse_any_boundary_distances.append(endpoint_any_boundary_distance)
                    reverse_spans.append(a_unwrapped - b_unwrapped)
                elif pair_class == "good_cross":
                    good_cross_s_distances.append(endpoint_s_distance)
                else:
                    same_arc_s_distances.append(endpoint_s_distance)
                stats = block_stats(
                    d_values,
                    cut=cut,
                    b_unwrapped=b_unwrapped,
                    a_unwrapped=a_unwrapped,
                )
                block_sum_pass += int(stats["block_sum_pass"])
                pair_count_by_block_sum[int(stats["block_sum_D"])] += 1
                if pair_class.startswith("same_"):
                    same_arc_block_pass += int(stats["block_sum_pass"])
                class_counts[pair_class] += 1
                if emit_pair_rows:
                    pair_rows.append(
                        {
                            "n": n,
                            "u": u,
                            "baseline_u": baseline_u,
                            "parent_P": parent_p,
                            "parent_Q": parent_q,
                            "Delta": delta,
                            "h": h,
                            "p": p,
                            "b": b,
                            "s_h": s_h,
                            "local_reflected": local_reflected,
                            "phase_shift": phase_shift,
                            "cut_type": cut_type,
                            "cut": cut,
                            "pair_index": pair_index,
                            "b_remove": b_local,
                            "a_insert": a_local,
                            "b_arc": b_arc,
                            "a_arc": a_arc,
                            "pair_class": pair_class,
                            **stats,
                        }
                    )

            same_arc_count = class_counts["same_I"] + class_counts["same_II"]
            same_arc_pass = (
                1 if same_arc_count == 0 else int(same_arc_block_pass == same_arc_count)
            )
            no_reverse = int(class_counts["reverse_cross"] == 0)
            valid_matching = int(underflow == 0 and leftover == 0 and len(pairs) == d_counter[1] == d_counter[-1])
            entry10_pass = int(valid_matching and no_reverse and same_arc_pass)
            summary_rows.append(
                {
                    "n": n,
                    "u": u,
                    "baseline_u": baseline_u,
                    "parent_P": parent_p,
                    "parent_Q": parent_q,
                    "Delta": delta,
                    "h": h,
                    "p": p,
                    "b": b,
                    "s_h": s_h,
                    "local_reflected": local_reflected,
                    "atom_boundary_2": atom_boundary_2,
                    "atom_boundary_s": atom_boundary_s,
                    "phase_shift": phase_shift,
                    "cut_type": cut_type,
                    "cut": cut,
                    "cut_is_global_min_D": int(cut in global_min_cuts),
                    "cut_is_global_max_D": int(cut in global_max_cuts),
                    "sum_D": sum_d,
                    "plus_count": d_counter[1],
                    "minus_count": d_counter[-1],
                    "zero_count": d_counter[0],
                    "pair_count": len(pairs),
                    "underflow_count": underflow,
                    "leftover_remove_count": leftover,
                    "valid_matching": valid_matching,
                    "same_arc_count": same_arc_count,
                    "same_I_count": class_counts["same_I"],
                    "same_II_count": class_counts["same_II"],
                    "good_cross_arc_count": class_counts["good_cross"],
                    "reverse_cross_arc_count": class_counts["reverse_cross"],
                    "no_reverse_cross_arc": no_reverse,
                    "reverse_min_s_boundary_distance": min_or_blank(reverse_s_distances),
                    "reverse_min_any_boundary_distance": min_or_blank(reverse_any_boundary_distances),
                    "reverse_min_span": min_or_blank(reverse_spans),
                    "reverse_max_span": max_or_blank(reverse_spans),
                    "pair_min_s_boundary_distance": min_or_blank(pair_s_distances),
                    "pair_min_any_boundary_distance": min_or_blank(pair_any_boundary_distances),
                    "same_arc_min_s_boundary_distance": min_or_blank(same_arc_s_distances),
                    "good_cross_min_s_boundary_distance": min_or_blank(good_cross_s_distances),
                    "same_arc_block_pass_count": same_arc_block_pass,
                    "all_same_arc_blocks_pass": same_arc_pass,
                    "block_sum_pass_count": block_sum_pass,
                    "pair_count_by_block_sum": ",".join(
                        f"{key}:{pair_count_by_block_sum[key]}" for key in sorted(pair_count_by_block_sum)
                    ),
                    "entry10_pass": entry10_pass,
                    "global_min_D_cuts": compact_values(global_min_cuts),
                    "global_max_D_cuts": compact_values(global_max_cuts),
                    "reverse_pair_sample": compact_values(reverse_pairs),
                }
            )

        if progress_every > 0 and row_index % progress_every == 0:
            print(f"progress rows={row_index}/{total} row={n}:{u} h={h}", flush=True)

    summary_rows.sort(
        key=lambda item: (
            int(item["n"]),
            int(item["u"]),
            int(item["h"]),
            str(item["cut_type"]),
            int(item["cut"]),
        )
    )
    pair_rows.sort(
        key=lambda item: (
            int(item["n"]),
            int(item["u"]),
            int(item["h"]),
            str(item["cut_type"]),
            int(item["cut"]),
            int(item["pair_index"]),
        )
    )
    return summary_rows, pair_rows


def summary_markdown(
    rows: list[dict[str, object]],
    *,
    input_csv: Path,
    output_prefix: Path,
) -> str:
    by_cut = defaultdict(list)
    by_row = defaultdict(list)
    for row in rows:
        by_cut[str(row["cut_type"])].append(row)
        by_row[(int(row["n"]), int(row["u"]))].append(row)
    lines = [
        "# Entry 10 Ballot Arc Compatibility Diagnostic",
        "",
        f"Input: [{input_csv.name}]({input_csv.name})",
        f"Summary rows: [{output_prefix.name}_summary_rows.csv]({output_prefix.name}_summary_rows.csv)",
        f"Pair rows: [{output_prefix.name}_pairs.csv]({output_prefix.name}_pairs.csv)",
        f"Log: [{output_prefix.name}.log]({output_prefix.name}.log)",
        "",
        "## Snapshot",
        "",
        f"- cut samples: `{len(rows)}`",
        f"- valid zero-sum matchings: `{sum(int(row['valid_matching']) for row in rows)}/{len(rows)}`",
        f"- no reverse cross-arc: `{sum(int(row['no_reverse_cross_arc']) for row in rows)}/{len(rows)}`",
        f"- Entry 10 pass: `{sum(int(row['entry10_pass']) for row in rows)}/{len(rows)}`",
        "",
        "## Cut Type Summary",
    ]
    for cut_type, items in sorted(by_cut.items()):
        lines.append(
            "- "
            f"`{cut_type}`: samples `{len(items)}`, "
            f"valid `{sum(int(row['valid_matching']) for row in items)}/{len(items)}`, "
            f"no reverse `{sum(int(row['no_reverse_cross_arc']) for row in items)}/{len(items)}`, "
            f"Entry 10 `{sum(int(row['entry10_pass']) for row in items)}/{len(items)}`"
        )
    lines.extend(["", "## Row Summary"])
    for (n, u), items in sorted(by_row.items()):
        best = sum(int(row["entry10_pass"]) for row in items)
        no_reverse = sum(int(row["no_reverse_cross_arc"]) for row in items)
        valid = sum(int(row["valid_matching"]) for row in items)
        lines.append(
            "- "
            f"`({n},{u})`: cut samples `{len(items)}`, valid `{valid}`, "
            f"no reverse `{no_reverse}`, Entry 10 `{best}`"
        )
    lines.extend(
        [
            "",
            "## Notes",
            "",
            "- `max_D` is the natural cut convention for matching removals `D=-1` to later insertions `D=+1`.",
            (
                "- `min_D` is included because the ledger text uses minimum cumulative discrepancy; "
                "this is equivalent after reversing the sign convention."
            ),
            "- Pair arcs are classified using the same reflected split `(2,s_h]` as the two-arc kernel probes.",
        ]
    )
    return "\n".join(lines) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-csv", type=Path, default=DEFAULT_INPUT_CSV)
    parser.add_argument("--include-rows", default="149:93,485:305,1997:1259")
    parser.add_argument("--h-values", default="0-8")
    parser.add_argument("--phase-shift", type=int, default=1)
    parser.add_argument("--progress-every", type=int, default=5)
    parser.add_argument("--summary-only", action="store_true")
    parser.add_argument("--output-prefix", type=Path, default=DEFAULT_OUTPUT_PREFIX)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    rows, pairs = build_rows(
        read_source_rows(args.input_csv),
        include_rows=parse_row_filter(args.include_rows),
        h_values=parse_h_values(args.h_values),
        phase_shift=args.phase_shift,
        progress_every=args.progress_every,
        emit_pair_rows=not args.summary_only,
    )
    summary_csv = args.output_prefix.parent / f"{args.output_prefix.name}_summary_rows.csv"
    pairs_csv = args.output_prefix.parent / f"{args.output_prefix.name}_pairs.csv"
    summary_md = args.output_prefix.parent / f"{args.output_prefix.name}_summary.md"
    append_csv_rows(summary_csv, rows)
    if not args.summary_only:
        append_csv_rows(pairs_csv, pairs)
    summary_md.parent.mkdir(parents=True, exist_ok=True)
    summary_md.write_text(summary_markdown(rows, input_csv=args.input_csv, output_prefix=args.output_prefix))
    print(f"summary_rows_written={summary_csv}", flush=True)
    print(f"pairs_written={pairs_csv}", flush=True)
    print(f"summary_written={summary_md}", flush=True)
    print(f"cut_sample_count={len(rows)}", flush=True)
    print(f"pair_row_count={len(pairs)}", flush=True)


if __name__ == "__main__":
    main()
