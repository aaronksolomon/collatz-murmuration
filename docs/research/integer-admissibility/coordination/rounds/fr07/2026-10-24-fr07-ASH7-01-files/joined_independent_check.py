"""Independent review of saved ell20 counts and their exact recombination.

No continued fraction, reset word, trajectory, root or length is enumerated.
Read the two pinned peer certificates, compare their thirty selected20 main
count fields, then perform integer/rational arithmetic on ten height rows.
The author recombination script is neither imported nor executed.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def git_blob(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def exact(value: Fraction) -> dict[str, object]:
    return {"numerator": value.numerator, "denominator": value.denominator,
            "fraction": str(value), "floor": value.numerator // value.denominator}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("producer_rows", type=Path)
    parser.add_argument("peer_independent_report", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    target = here / "joined_independent_output.json"
    if target.exists():
        raise FileExistsError("Preserve existing independent review evidence")

    assert git_blob(args.producer_rows) == "e956247f52da9173b2274ee3d3bdd03eb3f10fd0"
    assert git_blob(args.peer_independent_report) == "d0f88a81febabb26bb69062679b0d5c092eaf0a4"
    producer = [json.loads(line) for line in args.producer_rows.read_text().splitlines() if line.strip()]
    report = json.loads(args.peer_independent_report.read_text())
    assert report["review"]["verdict"] == "ACCEPT"
    assert report["producer_comparison"]["status"] == "EXACT_MATCH"

    def selected(rows: list[dict], key: str) -> dict[tuple[int, str], int]:
        result = {}
        for row in rows:
            if row["ell"] != 20:
                continue
            coordinate = (row["h"], row["pair"])
            assert coordinate not in result
            assert type(row[key]) is int and row[key] >= 0
            result[coordinate] = row[key]
        assert set(result) == {(h, pair) for h in range(10) for pair in ("AA", "AB", "BA")}
        return result

    counts = selected(producer, "greedy_upper")
    assert counts == selected(report["rows"], "upper")
    cache_path = here / "ba20_peer_counts.json"
    cache = json.loads(cache_path.read_text())
    assert len(cache["rows"]) == 10
    assert {row["h"] for row in cache["rows"]} == set(range(10))
    for row in cache["rows"]:
        h = row["h"]
        assert (row["AA"], row["AB"], row["BA_prior"]) == tuple(counts[h, p] for p in ("AA", "AB", "BA"))
        assert row["AA_plus_AB"] == counts[h, "AA"] + counts[h, "AB"]

    # Use one integer scale for the ten weighted rows, independently of the
    # author's sum of Fraction terms. No CF parameters are recalculated.
    scaled_AA = sum(counts[h, "AA"] << (9-h) for h in range(10))
    scaled_AB = sum(counts[h, "AB"] << (9-h) for h in range(10))
    scaled_pair = [(counts[h, "AA"] + counts[h, "AB"]) << (9-h) for h in range(10)]
    maximum = Fraction(max(scaled_pair), 512)
    maximizing_heights = [h for h, value in enumerate(scaled_pair) if value == max(scaled_pair)]
    charge = Fraction(53*scaled_AA + 38*scaled_AB, 512)
    alpha = Fraction(3**53, 2**84)
    beta = Fraction(3**41, 2**65)
    assert beta < 1 < alpha
    heavy = (15319-maximum)/(1+alpha)
    whole = (Fraction(145839979, 17)-charge)/(1+alpha)

    count_bounds = []
    for h in range(10):
        count_upper = counts[h, "AA"] + counts[h, "AB"]
        # N > 15319*2^h, and N <= 2e + count_upper, with integer N,e.
        n_lower = 15319*(1 << h) + 1
        e_lower = (15319*(1 << h)-count_upper)//2 + 1
        count_bounds.append({"h": h, "source_count_lower": n_lower,
                             "exit_count_lower": e_lower,
                             "source_exit_union_count_lower": n_lower+e_lower})

    author = json.loads((here / "joined_bounds.json").read_text())
    assert maximum == 1462 and maximizing_heights == [0]
    assert charge == Fraction(125545291, 256)
    assert heavy == Fraction(author["heavy_exit_strict_lower"]["exact"])
    assert whole == Fraction(author["whole_trim_exit_strict_lower"]["exact"])
    assert 6921 < heavy < 6922 and 4039983 < whole < 4039984
    assert min(row["exit_count_lower"] for row in count_bounds) == 6929
    assert min(row["source_exit_union_count_lower"] for row in count_bounds) == 22249
    work = here.parent / "2026-10-24-fr07-ASH7-01-work.md"
    assert git_blob(work) == "a55358a81d8d8513ce5957930c17a8b4947b9452"
    c0 = Fraction(23343*1036078, 5440000*2**20*(2**40+1))

    result = {
        "status": "ACCEPT",
        "scope": "Saved peer-count equality and dependent exact arithmetic only; no CF or word rerun",
        "destination_work_blob": git_blob(work),
        "peer_work_blob": "8c127184786852a5bad727102635c1bc41a1b95d",
        "peer_rows_blob": git_blob(args.producer_rows),
        "peer_independent_report_blob": git_blob(args.peer_independent_report),
        "source_count_fields_compared": 30,
        "excluded_peer_fields": report["producer_comparison"]["not_independently_reproduced"],
        "counts_by_height": cache["rows"],
        "maximum_normalized_two_term_count": exact(maximum),
        "maximizing_heights": maximizing_heights,
        "weighted_AA_count_sum": exact(Fraction(scaled_AA, 512)),
        "weighted_AB_count_sum": exact(Fraction(scaled_AB, 512)),
        "class_multiplicities": {"AA": 53, "AB": 38, "BA_actual": 0},
        "whole_trim_two_edge_start_charge": exact(charge),
        "alpha": exact(alpha),
        "heavy_exit_strict_lower": exact(heavy),
        "whole_trim_exit_strict_lower": exact(whole),
        "heavy_6921_margin_numerator": heavy.numerator-6921*heavy.denominator,
        "whole_4039983_margin_numerator": whole.numerator-4039983*whole.denominator,
        "height_specific_cardinality_bounds": count_bounds,
        "root_dependent_lower_slope": exact(c0/(1+alpha)),
        "root_dependent_lower_constant": exact(-(3163+charge)/(1+alpha)),
        "author_arithmetic_exact_match": True,
        "artifact_pins": {p.name: git_blob(p) for p in (cache_path, here / "joined_bounds.py", here / "joined_bounds.json", here / "review.md", Path(__file__))},
        "reviewer_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "limitations": "Analytic inclusion and cell eligibility are reviewed separately. No attained source, global disjoint image stock, image capacity upper, or selected20 exclusion is certified.",
    }
    target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": result["status"], "matched_count_fields": 30,
                      "maximum": str(maximum), "L20": str(charge),
                      "heavy_floor": heavy.numerator//heavy.denominator,
                      "whole_floor": whole.numerator//whole.denominator,
                      "minimum_exit_count": 6929, "minimum_source_exit_union": 22249}))


if __name__ == "__main__":
    main()
