#!/usr/bin/env python3
"""Read-only CR11 PACG1 checks. Exact fixed fixtures; no search or network."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
from fractions import Fraction as F
from pathlib import Path

BASE = "69b2f398e7404b25520fcb32ecdde15b2452ebca"
SCOPE = "docs/research/integer-admissibility/coordination/rounds/cr11"
TREE = "2dfd7dd9c1f7a79eb1142e39f3b6f4bcfaac16f1"


def numerator(e: tuple[int, ...]) -> int:
    value, power = 0, 1
    for exponent in e:
        if exponent < 1:
            raise ValueError("Exponents must be positive")
        value = 3 * value + power
        power <<= exponent
    return value


def rotate(e: tuple[int, ...], t: int) -> tuple[int, ...]:
    return e[t:] + e[:t]


def block(e: tuple[int, ...], t: int, k: int) -> int:
    return numerator(rotate(e, t)[:k])


def primitive(e: tuple[int, ...]) -> bool:
    return all(rotate(e, t) != e for t in range(1, len(e)))


def slopes(e: tuple[int, ...], p: int) -> list[int]:
    a, result = 1, []
    for exponent in e:
        result.append(a)
        a = a * 3 * pow(pow(2, exponent, p), -1, p) % p
    if a != 1:
        raise ValueError("The multiplicative walk must close")
    return result


def cis_difference(e: tuple[int, ...], modulus: int) -> int:
    u, n = len(e), sum(e)
    left = pow(-pow(3, u - 1, modulus), u, modulus)
    right = pow(2, n, modulus)
    for t in range(u):
        right = right * block(e, (t + 1) % u, u - 1) % modulus
    return (right - left) % modulus


def fixture_checks() -> dict:
    rows, count = [], 0

    def record(name: str, metrics: dict, predicates: dict[str, bool], scope: str) -> None:
        nonlocal count
        count += len(predicates)
        rows.append({"id": name, "scope": scope, "metrics": metrics,
                     "checks": predicates, "passed": all(predicates.values())})

    e = (3, 1, 1, 1, 3, 2, 1)
    u, n, p = len(e), sum(e), 23
    d, rho = 2**n - 3**u, numerator(e)
    residues = [block(e, t, k) % p for t in range(u) for k in range(1, u)]
    a = slopes(e, p)
    b, translations = 0, []
    for exponent in e:
        translations.append(b)
        b = (3*b + 1) * pow(pow(2, exponent, p), -1, p) % p
    scale = -(d // p) * pow(pow(3, u - 1, p), -1, p) % p
    sc, tc = scale * sum(a) % p, scale * sum(translations) % p
    mod = p*p
    den = pow(-pow(3, u - 1, mod), u, mod)
    num = pow(2, n, mod)
    for t in range(u):
        num = num * block(e, (t + 1) % u, u - 1) % mod
    ratio = num * pow(den, -1, mod) % mod
    theta = ((ratio - 1) // p) % p
    root = ((rho // p) * pow(d // p, -1, p)) % p
    maximum = 3**(u-1) + 2**(n-u+1) * (3**(u-1) - 2**(u-1))
    bound = F(maximum, d)
    record("ORCA23", {"D": d, "rho": rho, "residues": residues,
        "S_T_Theta": [sc, tc, theta], "root": root, "bound": str(bound),
        "global_CIS": cis_difference(e, d)}, {
        "row": (d, rho) == (1909, 8993), "primitive": primitive(e),
        "all_42_local_units": len(residues) == 42 and all(residues),
        "coefficient": (sc, tc, theta) == (14, 19, 19),
        "first_lift_exists": ratio % p == 1,
        "window_rejects": root == 0 and 0 < bound < p,
        "bound_value": bound == F(43289, 1909),
        "CIS_rejects": cis_difference(e, d) == 1564 and cis_difference(e, 83) == 70,
        "reverse": numerator(e[::-1]) == 6023}, "local control; global/window failure")

    for name, gaps, k, want_d, want_rho, want_rem in [
        ("WAC1", "110101100011011", 5, 2428309, 81810613, 1676416),
        ("WAC2", "1110101011110110111001011", 8, 3550757901661,
         21440335903453, 135788493487)]:
        e = tuple(1 + int(c) for c in gaps)
        d, rho, u = 2**sum(e) - 3**len(e), numerator(e), len(e)
        contents = [math.gcd(block(e,t,k), block(e,(t+k)%u,u-k)) for t in range(u)]
        record(name, {"D": d, "rho": rho, "remainder": rho % d,
                      "complement_contents": contents}, {
            "row": (d,rho,rho%d) == (want_d,want_rho,want_rem),
            "primitive": primitive(e),
            "unique_factors": len({rotate(e,t)[:k] for t in range(u)}) == u,
            "all_contents_one": all(h == 1 for h in contents),
            "nonintegral": rho % d != 0}, "word control only; no endpoint integer gcd or primality assertion")

    e = (1,1,2,3)
    d = 2**sum(e) - 3**len(e)
    x = [F(numerator(rotate(e,t)), d) for t in range(len(e))]
    rev = e[::-1]
    y = [F(numerator(rotate(rev,t)), d) for t in range(len(e))]
    prefix, ar = 0, F(0)
    for t, exponent in enumerate(e):
        ar += F(3**t, 2**prefix)
        prefix += exponent
    record("REV47", {"sum": str(sum(x)), "second_forward": str(sum(v*v for v in x)),
        "second_reverse": str(sum(v*v for v in y))}, {
        "D": d == 47, "first_moments": sum(x) == sum(y) == F(608,47),
        "second_moments": (sum(v*v for v in x),sum(v*v for v in y)) ==
                           (F(104788,2209),F(110260,2209)),
        "REV1": 2**sum(e)*ar == d + 3*numerator(rev)}, "rational-profile moments, not extracted CIS integers")

    for name, e, p in [("NCD13", (1,1,2,2,2),13),
                       ("NCD13R", (1,1,2,2,2)*13,13),
                       ("NCD11", (2,)*5,11)]:
        u, n = len(e), sum(e)
        d = 2**n - 3**u
        delta, valuation = d, 0
        while delta % p == 0:
            delta //= p
            valuation += 1
        a, sums = slopes(e,p), {}
        for k in (1,2,3):
            cs = [block(e,t,k) % p for t in range(u)]
            if any(c == 0 for c in cs):
                raise ValueError("Unregistered nonunit NCD fixture")
            sums[k] = -delta * pow(pow(3,u-k,p),-1,p) * sum(
                at*pow(c,-1,p) for at,c in zip(a,cs)) % p
        centroid = sum(a) % p
        checks = {"primary": valuation > 0,
            "NCD2": sums[2] == 17*pow(35,-1,p)*sums[1] % p,
            "REV": centroid == 3*pow(pow(2,n,p),-1,p)*numerator(e[::-1]) % p}
        pair = {(i,j): sum(a[t] for t in range(u)
                 if (e[t],e[(t+1)%u]) == (i,j)) % p for i in (1,2) for j in (1,2)}
        if centroid == 0:
            j = pair[1,1]
            checks["NCD6"] = [pair[1,1],pair[1,2],pair[2,1],pair[2,2]] == [j,-j%p,-2*j%p,2*j%p]
            checks["NCD8"] = sums[3] == delta*pow(pow(3,u-3,p),-1,p)*2700*j*pow(19*23*29*37,-1,p) % p
        if name in ("NCD13R", "NCD11"):
            checks["required_singular"] = centroid == sums[1] == sums[2] == 0
        record(name, {"u":u,"p":p,"v":valuation,"centroid":centroid,
                      "coefficients":sums,"k3_conditional_premise":centroid==0},
               checks, "fixed coefficient calibration; no target-survival claim")

    for aa,bb,cc in [(0,1,4),(1,1,4),(2,2,4),(3,1,4),(1,3,5),(0,2,5),(0,1,1)]:
        e = (2,)*aa + (1,)*bb + (2,)*cc + (1,)
        u, n, rho = len(e), sum(e), numerator(e)
        d = 2**n - 3**u
        rem = 3**(aa+bb) + 2**(2*aa+1)*(3**bb-2**bb)
        formula3 = (3**(bb+cc+1)*(4**aa-3**aa) +
                    2**(2*aa)*3**(cc+1)*(3**bb-2**bb) +
                    2**(2*aa+bb)*(4**(cc+1)-3**(cc+1)))
        checks = {"AFAR3": rho == formula3,
                  "exact_remainder": rho == 2*d + 3**(cc+1)*rem,
                  "equivalence": (rho % d == 0) == (rem % d == 0)}
        if (aa,bb,cc) == (0,1,1):
            checks["negative_domain_only"] = d < 0
        else:
            checks["positive_family_exclusion"] = 0 < rem < d and rho % d != 0
        record(f"AFAR-{aa}-{bb}-{cc}", {"D":d,"rho":rho,"remainder":rem},
               checks, "fixed family algebra; no asymptotic extrapolation")

    for name, p,q,a,b in [("RDO-equality-noninteger",11,5,11,F(11,5)),
                          ("RDO-equality-integer",5,1,5,F(5))]:
        r = a*pow(q,-1,p) % p
        m = (q*r-a)//p
        record(name, {"P":p,"Q":q,"x":str(F(a,q)),"B":str(b),"R":r,"m":m},
            {"boundary": p == b*q,"zero_representative":r==0,
             "negative_residual":m == -1,"root_in_envelope":0 < F(a,q) <= b},
            "synthetic endpoint countermodel, NOT a Collatz word")
    record("closed-interval-equality", {"x":"3/2","y":4,"modulus":5},
        {"collision":(2*4-3)%5==0,"not_equal":F(3,2)!=4,
         "threshold_equality":2*(4-F(3,2))==5}, "synthetic sharpness control")
    if count >= 10000:
        raise RuntimeError("Preregistered assertion bound exceeded")
    return {"schema_version":1,"baseline":BASE,"mode":"fixtures",
            "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "word_fixtures":7,"run_parameter_fixtures":7,"synthetic_fixtures":3,
            "assertions":count,"rows":rows,"passed":all(r["passed"] for r in rows),
            "search_nodes":0,"repository_checks_executed":False}


def repository_checks(repo: Path, manifest: Path) -> dict:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    def git(*args: str) -> str:
        return subprocess.run(["git","-C",str(repo),*args],check=True,
            text=True,capture_output=True,timeout=20).stdout.strip()
    if data["baseline"] != BASE or data["cr11_tree"] != TREE:
        raise ValueError("Manifest baseline does not match this checker")
    if git("rev-parse", f"{BASE}:{SCOPE}") != TREE:
        raise ValueError("Baseline CR11 tree mismatch")
    inventory = {}
    for line in git("ls-tree","-r",f"{BASE}:{SCOPE}").splitlines():
        meta, path = line.split("\t",1)
        inventory[path] = {"blob":meta.split()[2],"read_extent":"unassessed",
                           "claim_coverage":[]}
    verified, drift = [], []
    for source in data["sources"]:
        path, sha = source["path"],source["blob"]
        if not re.fullmatch(r"[0-9a-f]{40}",sha):
            raise ValueError("Invalid source hash")
        actual = git("rev-parse", f"{BASE}:{path}")
        if actual != sha:
            raise ValueError(f"Source mismatch: {source['id']}")
        verified.append(source["id"])
        try:
            current = git("rev-parse", f"HEAD:{path}")
        except subprocess.CalledProcessError:
            current = "missing"
        if current != sha:
            drift.append({"id":source["id"],"frozen":sha,"current":current})
        if path.startswith(SCOPE+"/"):
            entry = inventory[path[len(SCOPE)+1:]]
            entry["read_extent"] = source["read_extent"]
            entry["claim_coverage"] = [c["id"] for c in data["claims"] if source["id"] in c["sources"]]
    known = set(verified)
    ids = {c["id"] for c in data["claims"]}
    if len(ids) != len(data["claims"]):
        raise ValueError("Duplicate claim ID")
    for claim in data["claims"]:
        if set(claim["sources"]) - known or set(claim["depends_on"]) - ids:
            raise ValueError(f"Unresolved dependency: {claim['id']}")
        if claim["action"] == "hold_for_independent_review" and not claim["blockers"]:
            raise ValueError("Held claims must name their blockers")
    head_paths = set(git("ls-tree","-r","--name-only",f"HEAD:{SCOPE}").splitlines())
    additions = sorted(p for p in head_paths-set(inventory) if "-PACG1-" not in p)
    return {"schema_version":1,"mode":"repo","baseline":BASE,"verified_sources":verified,
        "source_drift":drift,"post_cutoff_files":additions,"inventory":inventory,
        "provenance_ok":True,"requires_delta_intake":bool(drift or additions),
        "promotion_authority":"None: this checker validates provenance, not mathematical proofs",
        "unassessed_files":sum(v["read_extent"]=="unassessed" for v in inventory.values())}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",choices=("fixtures","repo"),required=True)
    parser.add_argument("--repo",type=Path)
    parser.add_argument("--manifest",type=Path,default=Path(__file__).with_name("integration-manifest.json"))
    args = parser.parse_args()
    try:
        if args.mode == "repo" and args.repo is None:
            parser.error("--repo is required for repo mode")
        report = fixture_checks() if args.mode == "fixtures" else repository_checks(args.repo,args.manifest)
        print(json.dumps(report,indent=2,sort_keys=True))
        return 0 if report.get("passed",True) and not report.get("requires_delta_intake",False) else 2
    except (ValueError,KeyError,OSError,subprocess.SubprocessError) as exc:
        print(json.dumps({"error":str(exc),"mode":args.mode}),file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
