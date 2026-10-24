"""Six analytic canonical maxima with prescribed root residue modulo nine."""
from __future__ import annotations
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = 2**65 - 3**41
C = sum(3 ** (40-t) * 2 ** (65*t//41) for t in range(41))
EXPONENT = {1: 2, 2: 3, 4: 2, 5: 3, 7: 4, 8: 5}
LOSS = {1: (0, 0), 2: (1, 62), 4: (15, 59), 5: (23, 59),
        7: (411, 56), 8: (2341, 54)}


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def main() -> None:
    rows = []
    for residue, e in EXPONENT.items():
        q = 65-e
        incoming = pow(2, e, 9)*residue % 9
        require(incoming in (4, 7), "incoming residue not native")
        parity = 0 if incoming == 4 else 1
        a = min(61, q-1)
        if (q-a) % 2 != parity:
            a -= 1
        require(a >= 39, "empty residue class")
        positions = [min(65*t//41, a-39+t) for t in range(40)] + [q]
        require(positions[0] == 0, "not rooted")
        require(all(positions[t] < positions[t+1] for t in range(40)),
                "not strictly increasing")
        require(all(positions[t] <= 65*t//41 for t in range(41)),
                "not canonical")
        numerator = sum(3 ** (40-t) * 2 ** positions[t] for t in range(41))
        root_residue = numerator * pow(D, -1, 9) % 9
        require(root_residue == residue, "root-residue attachment failed")
        coefficient, power = LOSS[residue]
        require(numerator == C-coefficient*2**power, "symbolic loss differs")
        rows.append({"root_residue_mod9": residue, "least_incoming_exponent": e,
                     "last_odd_position": q, "penultimate_odd_position": a,
                     "positions": positions, "upper_numerator": numerator,
                     "denominator": D, "integer_floor": numerator//D,
                     "loss_coefficient": coefficient, "loss_power_of_two": power,
                     "verified_root_residue_mod9": root_residue})
    carrier192 = sorted(12*k+a for k in range(96) for a in (7, 11))
    carrier130 = [m for m in carrier192 if 87 <= m <= 867]
    maxima = {row["root_residue_mod9"]: row["upper_numerator"] for row in rows}
    result_carrier = [m for m in carrier130 if D*m <= maxima[m % 9]]
    previous = json.loads((HERE/"joint-summary.json").read_text())
    carrier127 = previous["root_subcarrier"]
    require(set(result_carrier) <= set(carrier127), "root refinement not nested")
    result = {"row": [65, 41], "mechanical_numerator": C, "maxima": rows,
              "carrier": result_carrier, "carrier_size": len(result_carrier),
              "removed_from_carrier130": sorted(set(carrier130)-set(result_carrier)),
              "removed_from_carrier127": sorted(set(carrier127)-set(result_carrier)),
              "sha256": {"residue_caps.py": sha256(Path(__file__).read_bytes()).hexdigest(),
                         "joint-summary.json": sha256((HERE/"joint-summary.json").read_bytes()).hexdigest()},
              "status": "fixed arithmetic complete; independent validation pending",
              "trajectory_generation": False, "word_search": False}
    output = json.dumps(result, indent=2, sort_keys=True)+"\n"
    (HERE/"residue-caps.json").write_text(output)
    print(output, end="", flush=True)


if __name__ == "__main__":
    main()
