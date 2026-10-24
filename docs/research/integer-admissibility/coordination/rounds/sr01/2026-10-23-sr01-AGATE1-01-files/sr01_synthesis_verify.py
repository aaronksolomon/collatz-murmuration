"""Independent saved-data verifier for SR01 strongest-certificate synthesis."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import signal
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path


def demand(value: bool, message: str) -> None:
    if not value:
        raise RuntimeError(message)


def verify(base: Path) -> dict:
    signal.alarm(30)
    n, u = 65, 41
    D = 2**n - 3**u
    b = [(n*t)//u for t in range(u)]
    mechanical = sum(3**(u-1-t)*2**b[t] for t in range(u))
    demand(mechanical == 364625035073295549935, "mechanical sum")
    demand(2**19 < 3**12 and 3**41 < 2**65 and 12*65-19*41 == 1,
           "unimodular neighbor arithmetic")
    demand(86*D < 3**41-2**41 < 87*D and
           867*D < mechanical < 868*D, "attained endpoint integer bounds")
    carrier192 = sorted(12*k+r for k in range(96) for r in (7, 11))
    carrier130 = sorted(12*k+r for k in range(7, 72) for r in (7, 11))
    demand(len(carrier130) == 130, "carrier130 count")
    traces_list = [json.loads(line) for line in (base/"prefixes.jsonl").read_text().splitlines()]
    demand([row["m"] for row in traces_list] == carrier192, "saved carrier192")
    traces = {r["m"]: r for r in traces_list}
    with (base/"minimal-certificate.csv").open(newline="") as source:
        certificate = list(csv.DictReader(source))
    demand([int(row["m"]) for row in certificate] == carrier130, "assembled coverage")
    alternative = []
    for record in certificate:
        m, j, s, x = (int(record[k]) for k in ("m", "j", "s_j", "x_j"))
        xs = traces[m]["states"]
        demand(xs[j] == x and sum(z&1 for z in xs[:j]) == s,
               f"assembled witness differs {m}")
        if record["reason"] == "strict_descent":
            demand(m != 703 and 1 <= j <= 45 and x < m, f"descent witness {m}")
            demand(all(y >= m for y in xs[:j]), f"descent not first {m}")
        elif record["reason"] == "minimum_product_deficit":
            demand((m, j, s, x) == (703, 31, 21, 3431), "exceptional witness")
            demand(all(y >= m for y in xs[:j+1]), "minimum product guard")
            demand(3431*2110**20 < 2**34*703**21, "exact minimum-only deficit")
        else:
            raise RuntimeError("Unknown assembled witness kind")
        alternative.append([m, record["reason"], j, s, x])
    counts = Counter(row[1] for row in alternative)
    demand(counts == {"strict_descent": 129, "minimum_product_deficit": 1},
           "assembled mechanism counts")
    alternative_summary = json.loads((base/"minimal-summary.json").read_text())
    demand(alternative_summary["records"] == 130 and
           alternative_summary["strict_descent_count"] == 129 and
           alternative_summary["minimum_product_deficit_count"] == 1,
           "assembled summary counts")
    demand(max(row[2] for row in alternative) == 45 and
           alternative_summary["maximum_witness_boundary"] == 45,
           "assembled maximum depth")
    demand([row for row in alternative if row[2] == 45] ==
           alternative_summary["last_witnesses"] ==
           [[91, "strict_descent", 45, 28, 61]], "assembled last witness")

    # Independent canonical-prefix calculation. No producer is imported,
    # and no trajectory is generated beyond the saved input.
    canonical_witnesses = []
    zero_rejected = []
    for ordinal, m in enumerate(carrier192, 1):
        xs = traces[m]["states"][:29]
        found = None
        for j in range(29):
            positions = [k for k, x in enumerate(xs[:j]) if x & 1]
            a = len(positions)
            v, L = u-a, n-j
            geometry = (0 <= v <= L and
                        all(p <= b[t] for t, p in enumerate(positions)) and
                        (v == 0 or j <= b[a]))
            if not geometry:
                found = {"m": m, "j": j, "a": a, "x_j": xs[j], "reason": "geometry"}
                break
            # Sum directly over the two extreme completion position lists.
            lower = sum(2**k * 3**(v-1-k) for k in range(v))
            upper = sum(2**(b[t]-j) * 3**(u-1-t) for t in range(a, u))
            residual = (1 << L)*m - 3**v*xs[j]
            if not lower <= residual <= upper:
                found = {
                    "m": m, "j": j, "a": a, "x_j": xs[j],
                    "reason": "lower" if residual < lower else "upper",
                    "lower": lower, "residual": residual, "upper": upper,
                }
                break
        demand(found is not None, f"no canonical rejection through28 for {m}")
        canonical_witnesses.append(found)
        if found["j"] == 0:
            zero_rejected.append(m)
        if ordinal % 16 == 0:
            print(f"verified canonical saved prefixes {ordinal}/192", flush=True)
    demand(set(carrier192)-set(zero_rejected) == set(carrier130),
           "step-zero rejection is not exactly the carrier reduction")
    demand(len(zero_rejected) == 62, "step-zero count")
    demand(max(r["j"] for r in canonical_witnesses) == 28 and
           [r["m"] for r in canonical_witnesses if r["j"] == 28] == [223],
           "canonical depth and unique last witness")
    index = {r["m"]: r for r in canonical_witnesses}
    expected = {
        703: (15, 13, 34262, "upper", 7702971418490890, 7475922081024736),
        671: (27, 19, 5831, "upper", 1460116979345, 1452771370984),
        223: (28, 18, 325, "lower", 52353505481, 94134790219),
    }
    for m, (j, a, x, reason, residual, bound) in expected.items():
        witness = index[m]
        demand((witness["j"], witness["a"], witness["x_j"], witness["reason"],
                witness["residual"], witness[reason]) ==
               (j, a, x, reason, residual, bound), f"published hard witness {m}")
    demand(index[1055]["j"] == 0, "1055 not excluded geometrically at zero")

    boundaries = [json.loads(line) for line in
                  (base/"boundary-witnesses.jsonl").read_text().splitlines()]
    demand([r["m"] for r in boundaries] == carrier192, "incoming data carrier")
    ord_none = lambda x: 66 if x is None else x
    incoming_gain = {}
    generic_gain = {}
    for key in ("trailing_mod3", "trailing_mod9", "incoming_union"):
        incoming_gain[key] = [
            r["m"] for r in boundaries
            if ord_none(r["first"][key]) < index[r["m"]]["j"]
        ]
        generic_gain[key] = [
            r["m"] for r in boundaries
            if ord_none(r["first"][key]) < ord_none(r["first"]["generic_hull"])
        ]
        demand(incoming_gain[key] == [], f"incoming gain over canonical {key}")
        demand(generic_gain[key] == [703, 1055], f"unexpected generic exceptions {key}")
        demand(all(r["m"] in (703, 1055) or
                   r["first"][key] == r["first"]["generic_hull"]
                   for r in boundaries), f"nonexception changes {key}")
    demand(all(index[r["m"]]["j"] <= ord_none(r["first"]["generic_hull"])
               for r in boundaries), "generic rejection not dominated")
    names = ("assemble_certificate.py", "minimal-certificate.csv", "minimal-summary.json",
             "prefixes.jsonl", "boundary-witnesses.jsonl")
    result = {
        "status": "PASS", "reviewer": "/root/independent_review",
        "source_blob": "b62ea184e851bda89049a07c6a93de527a0ebc34",
        "domain": "saved data only; no trajectory generation",
        "alternative130": {
            "records": 130, "mechanisms": dict(counts), "max_boundary": 45,
            "last": [91, 45, 28, 61],
            "product_witness": [703, 31, 21, 3431],
        },
        "canonical192": {
            "records": 192, "boundaries_inspected_at_most": 29,
            "max_boundary": 28, "last": 223,
            "step_zero_rejections": len(zero_rejected),
            "first_failure_reason_counts": dict(Counter(r["reason"] for r in canonical_witnesses)),
            "selected": [index[m] for m in (703, 671, 223, 1055)],
        },
        "incoming_gains_over_canonical": incoming_gain,
        "incoming_gains_over_generic": generic_gain,
        "sha256": {name: hashlib.sha256((base/name).read_bytes()).hexdigest() for name in names},
    }
    signal.alarm(0)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact_dir", type=Path)
    parser.add_argument("--output", type=Path, default=Path("/tmp/sr01_synthesis_verification.json"))
    args = parser.parse_args()
    result = verify(args.artifact_dir)
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2), flush=True)
