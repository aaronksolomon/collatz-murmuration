"""Recombine reviewed PINE7 saved counts with ASH7's selected20 no-BA theorem.

This evaluates ten saved height rows; it performs no word, trajectory, root,
continued-fraction or other-domain enumeration.
"""

from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path


def fraction_record(value: Fraction) -> dict[str, object]:
    return {"exact": str(value), "display_only": float(value),
            "floor": value.numerator // value.denominator}


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "ba20_peer_counts.json"
    output = here / "joined_bounds.json"
    if output.exists():
        raise FileExistsError("Preserve existing recombination evidence")
    data = json.loads(source.read_text(encoding="utf-8"))
    rows = data["rows"]
    if len(rows) != 10 or [row["h"] for row in rows] != list(range(10)):
        raise ValueError("Saved domain must be the ten selected20 heights")
    for row in rows:
        if any(not isinstance(row[key], int) or row[key] < 0
               for key in ("AA", "AB", "BA_prior", "AA_plus_AB")):
            raise ValueError("Noninteger or negative count")
        if row["AA_plus_AB"] != row["AA"] + row["AB"]:
            raise ValueError("Saved two-term count mismatch")

    alpha = Fraction(3**53, 2**84)
    normalized = [Fraction(row["AA"] + row["AB"], 2**row["h"]) for row in rows]
    worst = max(normalized)
    class_charge = sum((Fraction(53*row["AA"] + 38*row["AB"], 2**row["h"])
                        for row in rows), Fraction())
    heavy = (Fraction(15319) - worst) / (1 + alpha)
    whole = (Fraction(145839979, 17) - class_charge) / (1 + alpha)
    result = {
        "status": "complete",
        "scope": "Exact saved-count recombination only; same selected20 original sources",
        "source_work_blob": data["source_work_blob"],
        "source_rows_blob": data["source_rows_blob"],
        "source_independent_report_blob": data["source_independent_report_blob"],
        "saved_counts_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "alpha": str(alpha),
        "normalized_counts": [{"h": row["h"], "count_exact": str(value)}
                              for row, value in zip(rows, normalized, strict=True)],
        "maximum_normalized_count": str(worst),
        "maximizing_heights": [row["h"] for row, value in zip(rows, normalized, strict=True)
                               if value == worst],
        "heavy_exit_strict_lower": fraction_record(heavy),
        "heavy_exit_count_lower": 6929,
        "cell_multiplicities": {"AA_eligible": 53, "AB_eligible": 38, "BA_actual": 0},
        "whole_class_two_edge_charge": str(class_charge),
        "whole_trim_exit_strict_lower": fraction_record(whole),
        "checks": {"K_is_1462": worst == 1462,
                   "class_charge_is_125545291_over_256": class_charge == Fraction(125545291, 256),
                   "heavy_gt_6921": heavy > 6921,
                   "whole_gt_4039983": whole > 4039983},
        "limitations": "No exited-image capacity upper or selected-length exclusion",
    }
    if not all(result["checks"].values()):
        raise ValueError("Saved-count arithmetic disagrees with proposed constants")
    output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": "complete", "K": str(worst), "L20": str(class_charge),
                      "heavy_floor": heavy.numerator // heavy.denominator,
                      "whole_floor": whole.numerator // whole.denominator}), flush=True)


if __name__ == "__main__":
    main()
