"""Independent checks of two supplied analytic fixtures; no parameter sweep."""

import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PATH15 = [1025915, 1538873, 1154155, 1731233, 1298425,
          973819, 1460729, 1095547, 1643321, 1232491,
          1848737, 1386553, 1039915, 1559873, 1169905]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    output = ROOT / "attachment_review.json"
    require(not output.exists(), "Preserve existing receipt")
    catalogue_path = ROOT / "catalogue.jsonl"
    rows = [json.loads(line) for line in catalogue_path.read_text().splitlines()]
    r13 = [r for r in rows if r["b"] == 13 and r["native_three_unit_count"]]
    require(len(r13) == 1 and r13[0]["native_three_unit_count"] == 1,
            "Unique eligible maximal window not established")
    w13 = r13[0]["first_three_unit_witness"]
    require(w13["entrance"] == 322667 and w13["states"][-1] == 245305,
            "Wrong attached path")
    require(w13["band_interval"] == [242001, 245305], "Wrong attached band")
    next_odd = 183979
    require(3 * 245305 + 1 == 4 * next_odd and next_odd % 2 == 1,
            "Next odd state not exact")
    require(next_odd < w13["band_interval"][0], "Next state does not leave below minimum")

    r14 = [r for r in rows if r["b"] == 14]
    require(len(r14) == 15, "Missing fixed language rows")
    selected = next(r for r in r14 if r["cut_index"] == 5)
    require(selected["residue"] == PATH15[0] == 1025915, "Wrong supplied residue")
    require(all(x > 0 and x % 2 == 1 for x in PATH15), "Fixture not positive odd")
    require(all(3 * x + 1 == 2**e * y for x, y, e in
                zip(PATH15, PATH15[1:], selected["word"])), "Fixture recurrence failed")
    lo = (max(PATH15) + 1) // 2
    hi = min(PATH15)
    require((lo, hi) == (924369, 973819), "Wrong sharp band interval")
    require(all(lo <= x < 2 * lo for x in PATH15), "Fixture band fails")
    other_residues = [r["residue"] for r in r14 if r["cut_index"] != 5]
    require(min(other_residues) == 1935865 and min(other_residues) > max(PATH15),
            "Competing least residue can defeat global band lower bound")
    require(all(0 < r["residue"] < r["modulus"] for r in r14),
            "Positive lifts do not start at listed residue")
    # All forward coefficients are 3^j/2^S > 0, so higher lifts only raise maxima.
    require(all(e > 0 for r in r14 for e in r["word"]), "Nonpositive exponent")
    receipt = {
        "status": "PASS",
        "reviewer": "/root/certificate_review",
        "authorization": "Parent requested exact verification of these two fixtures after fixed-domain replay; no parameter sweep.",
        "catalogue_sha256": sha(catalogue_path),
        "checker_sha256": sha(Path(__file__)),
        "cycle_attachment": {
            "entrance": 322667,
            "last_state": 245305,
            "next_odd_state": next_odd,
            "admitted_band_interval": [242001, 245305],
            "conclusion": "The sole cycle-eligible14-state band window exits below every compatible actual minimum; L13=0 for the moderate target, hence episode length<=13 odd states.",
        },
        "sharp_guarded_band_fixture": {
            "states": PATH15,
            "word": selected["word"],
            "band_interval": [lo, hi],
            "least_other_residue": min(other_residues),
            "scope": "Sharp minimum freely chosen INTEGER band parameter for15-state native dyadic episodes with m>=4255, using the fixed-slope guard. No cycle completion or sharp cycle-minimum assertion.",
        },
    }
    output.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"status": "PASS", "cycle_episode_cap": 13,
                      "sharp_integer_band_parameter": lo}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
