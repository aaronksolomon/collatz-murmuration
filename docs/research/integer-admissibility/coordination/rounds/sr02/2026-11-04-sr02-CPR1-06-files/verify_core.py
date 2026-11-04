"""Fixed SR02 promotion identities; no trajectory, root or word search."""

import hashlib
import json
import platform
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
checks = {}


def check(name: str, predicate: bool) -> None:
    checks[name] = bool(predicate)
    if not predicate:
        raise ValueError(name)


check("3^5<2^8", 3**5 < 2**8)
check("3^12>2^19", 3**12 > 2**19)
check("3^41<2^65", 3**41 < 2**65)
check("A18", 3 * 6**18 < 80 * 5**18)
check("B11", 2 * 24**11 < 27 * 19**11)
check("split_A_B11", 10 * 24**11 < 131 * 19**11)
R = F(195, 164)
sharp = F(184500 + 2976 * 13, 961) * (R**18 - 1) - F(288 * 18, 31)
check("split_B_A18", sharp < F(10617, 2) < 5396)
check("R_coarse_bounds", R**4 < F(201, 100) and F(201, 100) ** 4 < F(41, 10) ** 2 < 17 and R**2 < F(10, 7))
check("selected_middle", 360 * (F(6, 5) ** 18 - 1) - 162 < 9078)
check("bootstrap_windows", F(960407, 729) + 8 == 1325 + F(314, 729))
check("bootstrap_high_visits", (6597 - 1325 + 5) // 6 == 879)
check("bootstrap_rank32", 6597 * 81 * 3183 < 33 * 56 * 924020)
check("bootstrap_cap", 960484 - F(604 * 847, 12) == 917851 + F(2, 3) < 925000)
check("intermediate_windows", F(933143, 729) + 8 == 1288 + F(23, 729))
check("intermediate_high_visits", (6597 - 1288 + 5) // 6 == 885)
check("proper_gap952", 983 * 933143 < 956 * 960407)
check("rank32", 6597 * 81 * 3155 < 33 * 56 * 913048)


def price(k: int) -> F:
    return F(k, 12) + F(7 * k * (k + 65), 243 * 6597)


check("first_price", 604 * price(853) - 44999 == F(2835162, 4809213))
check("first_residue_cap", max(x for x in range(915473, 915485) if x % 12 in (7, 11)) == 915479)
check("feedback_windows", F(915479, 729) + 8 == 1263 + F(584, 729))
check("feedback_high_visits", (6597 - 1263 + 5) // 6 == 889)
check("final_price", 604 * price(857) - 45219 == F(3119586, 4809213))
check("final_residue_cap", max(x for x in range(915253, 915265) if x % 12 in (7, 11)) == 915263)
check("proper_gap936", 983 * 915263 < 940 * 960407)
check("proper_endpoint", 915263 + 936 == 916199)

prior = ROUND / "2026-10-31-sr02-TOPAZ2-02-files/agate-three-root-receipt.json"
records = json.loads(prior.read_text())["records"]
records.append(
    dict(
        m=2111,
        a=43,
        endpoint64=37624,
        rho_head="1089840859380399129787",
        word="1111110001111110110101110010001111011111011101110010100111011110",
    )
)
head_checks = []
for rec in records:
    word = rec["word"]
    positions = [j for j, bit in enumerate(word) if bit == "1"]
    a = len(positions)
    rho = sum(3 ** (a - 1 - t) * 2**p for t, p in enumerate(positions))
    m = rec["m"]
    check(f"head{m}_word", len(word) == 64 and set(word) <= {"0", "1"} and a == rec["a"])
    check(f"head{m}_rho", rho == int(rec["rho_head"]))
    check(f"head{m}_endpoint", 3**a * m + rho == 2**64 * rec["endpoint64"])
    margin = 604 * (rho + (2**66 if m == 2111 else 0)) - m * 3**a
    check(f"head{m}_margin", margin > 0)
    if m != 2111:
        check(f"head{m}_reported_margin", margin == int(rec["margin"]))
    else:
        check("head2111_valuation", rec["endpoint64"] == 8 * 4703)
        check("head2111_small_margin", margin == 9880754577975580225007)
    head_checks.append(dict(root=m, odd_count=a, endpoint=rec["endpoint64"], rho=str(rho), margin=str(margin)))
result = dict(
    status="PASS",
    checks=checks,
    heads=head_checks,
    scope=(
        "Fixed displayed arithmetic and four supplied 64-bit affine head certificates only; "
        "zero native trajectory transitions; no new E64 census or A10 replay."
    ),
    python=platform.python_version(),
    code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    input_sha256=hashlib.sha256(prior.read_bytes()).hexdigest(),
)
(HERE / "checks.json").write_text(json.dumps(result, indent=2) + "\n")
print(f"PASS: {len(checks)} fixed checks, four head certificates, zero native trajectory transitions.")
