"""ROWAN04: independent exact E1 witness/return and small E2 block replay.

Python >=3.12, stdlib. No imports from candidate producers. No searches.
The --e1-check mode requires actual ASH04 results and pinned source witnesses.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import tempfile
import unittest

WITNESS_SHA = "c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d"
U, Z = 137528045312, 80448749305
LOW_ROOT, HIGH_ROOT, MIN_STATE = (1 << 71) + 3, 1 << 75, 1 << 71
MAX_STEPS, MAX_BITS, MAX_E, MAX_INPUT = 2048, 512, 4096, 2 << 20

class Invalid(ValueError):
    """A purported finite witness did not pass an exact independent check."""


def require(ok: bool, why: str):
    if not ok:
        raise Invalid(why)


def asint(value, field: str) -> int:
    require(type(value) in (str, int), f"{field}: not decimal integer")
    try:
        return int(value)
    except (ValueError, TypeError, OverflowError) as e:
        raise Invalid(f"{field}: not decimal integer") from e


def odd_step(x: int, bits: int = MAX_BITS) -> tuple[int, int]:
    require(x > 0 and x % 2 == 1 and x.bit_length() <= bits,
            "odd step source outside positive-odd/bit domain")
    v, e = 3*x + 1, 0
    while v % 2 == 0:
        v //= 2
        e += 1
    require(v > 0 and v.bit_length() <= bits, "odd step target bit/domain violation")
    return v, e


def trace(x: int, word: list[int], bits: int = MAX_BITS) -> list[int]:
    require(len(word) <= MAX_STEPS and all(type(e) is int and e > 0 for e in word),
            "word count/positive exponent violation")
    require(sum(word) <= MAX_E, "physical word-length cap")
    states = [x]
    for pos, exp in enumerate(word):
        y, actual = odd_step(states[-1], bits)
        require(actual == exp, f"actual valuation mismatch at index {pos}: {actual} != {exp}")
        states.append(y)
    return states


def native_backwards(word: list[int], following_e1: bool = False) -> tuple[int, int]:
    """Independent inversion of each exact odd-step congruence, from terminal."""
    require(bool(word) and len(word) <= MAX_STEPS and
            all(type(e) is int and e > 0 for e in word) and sum(word) <= MAX_E,
            "invalid native word")
    residue, modulus = (3, 4) if following_e1 else (1, 2)
    for e in reversed(word):
        modulus *= 1 << e
        residue = ((residue << e) - 1) * pow(3, -1, modulus) % modulus
    return residue, modulus


def coefficients(word: list[int]) -> tuple[int, int, int]:
    """Direct summation, not candidate producer's iterative recurrence."""
    require(bool(word) and all(type(e) is int and e >= 1 for e in word),
            "invalid coefficients word")
    E = sum(word)
    require(E <= MAX_E, "exponent sum cap")
    powers = 0
    C = 0
    for j, e in enumerate(word):
        C += pow(3, len(word)-1-j) * (1 << powers)
        powers += e
    return C, (1 << E) - pow(3, len(word)), E


def clipped_best(word: list[int], low: int, high: int,
                 following_e1: bool = False) -> dict:
    require(low <= high, "invalid inclusive interval")
    residue, modulus = native_backwards(word, following_e1)
    k0 = -((residue-low)//modulus)   # ceil((low-residue)/modulus)
    k1 = (high-residue)//modulus
    if k0 > k1:
        return {"status": "EMPTY_WINDOW", "count": 0}
    C, D, E = coefficients(word)
    require(D != 0, "D=0")
    near = (C-D*residue)//(D*modulus)
    ks = {k0, k1, max(k0, min(k1, near)), max(k0, min(k1, near+1))}
    ranked = []
    for k in ks:
        x = residue + modulus*k
        diff = C-D*x
        require(diff % (1 << E) == 0, "noninteger native return")
        ret = diff // (1 << E)
        ranked.append((abs(ret), x, k, ret))
    best = min(ranked)
    return {"status": "NONEMPTY", "count": k1-k0+1,
            "min_abs_return": str(best[0]), "best_source": str(best[1]),
            "best_index": best[2], "signed_return": str(best[3]),
            "parity_floor": best[0] == 2, "calibration_only": True}


def canonical_first(root: int, states: list[int], word: list[int]) -> dict:
    """Independently recompute *necessary* FR prefix gates, not S129 admission."""
    first = None
    if root % 2 == 0 or not (LOW_ROOT <= root < HIGH_ROOT):
        first = {"phase": 0, "predicate": "root_necessary_band"}
    heights = [0]
    s = 0
    for pos, exp in enumerate(word, 1):
        s += exp
        h = pos + pos*Z//U - s
        heights.append(h)
        xt = states[pos]
        if first is None and (h < 0 or xt < MIN_STATE or
                              not ((1 << h)*root < xt < (1 << (h+1))*root)):
            first = {"phase": pos, "predicate": "height_or_floor_or_minimum",
                     "height": h, "state": str(xt)}
    return {"first_necessary_failure": first,
            "height_range": [min(heights), max(heights)]}


def check_e1_item(source: dict, observed: dict, max_pairs: int = 2) -> dict:
    label = str(source["seed_id"])
    require(observed.get("seed_id") == label, f"{label}: source id mismatch")
    root, word = asint(source["root"], "root"), source["exponents"]
    states = trace(root, word)
    require(observed.get("root") == str(root), f"{label}: root mismatch")
    require(observed.get("observed_steps") == len(word), f"{label}: step-count mismatch")
    actual = canonical_first(root, states, word)
    canon = observed.get("canonical", {})
    require(canon.get("first_necessary_failure") == actual["first_necessary_failure"],
            f"{label}: earliest necessary failure mismatch")
    require(canon.get("height_range") == actual["height_range"],
            f"{label}: height-range mismatch")
    require(observed.get("first_failure") == actual["first_necessary_failure"],
            f"{label}: outer failure mismatch")
    require(canon.get("S129_license") == "UNOBSERVED" and
            canon.get("original_ARR_selection") == "UNOBSERVED", f"{label}: target scope upgraded")
    pairs = source.get("same_length_positive_gaps", [])[:max_pairs]
    result_segments = observed.get("segments")
    require(type(result_segments) is list and len(result_segments) == len(pairs),
            f"{label}: segment count/order mismatched to selected prefix")
    for j, (pair, segment) in enumerate(zip(pairs, result_segments)):
        a, b = asint(pair["reset_phase"], "reset_phase"), asint(pair["next_source_phase"], "next_source_phase")
        source_pos = asint(pair["source_phase"], "source_phase")
        require(0 <= source_pos <= a < b <= len(word), f"{label}/{j}: invalid phases")
        # This validates saved annotation, not any original ARR membership.
        require(asint(pair["gap"], "gap") == b-a, f"{label}/{j}: saved gap not cut length")
        require(pair["word"] == word[a:b], f"{label}/{j}: saved pair word differs from cut")
        selected_word = word[a:b]
        start, end = states[a], states[b]
        marker = b < len(word) and word[b] == 1
        residue, modulus = native_backwards(selected_word, marker)
        require(start % modulus == residue, f"{label}/{j}: source not in backward cylinder")
        require((end % 4 == 3) if marker else (end % 2 == 1),
                f"{label}/{j}: terminal marker mismatch")
        C, D, E = coefficients(selected_word)
        require(C-D*start == (end-start)*(1 << E),
                f"{label}/{j}: affine actual return mismatch")
        expected = {"start_phase": a, "end_phase": b, "odd_steps": b-a,
                    "physical_exponent": E, "source": str(start), "end": str(end),
                    "signed_return": str(end-start), "abs_return": str(abs(end-start)),
                    "relative_return_num": str(end-start), "relative_return_den": str(start),
                    "fixed_point_num": str(C), "fixed_point_den": str(D),
                    "native_cylinder_modulus": str(modulus),
                    "native_cylinder_residue": str(residue),
                    "source_Git_witness": label}
        for key, val in expected.items():
            require(segment.get(key) == val, f"{label}/{j}: invalid {key}; expected {val}")
        expected_baseline = {"window": "observed_singleton",
                             **clipped_best(selected_word, start, start, marker)}
        require(segment.get("baseline") == expected_baseline,
                f"{label}/{j}: claimed clipped optimum inconsistent")
        edit = segment.get("fixed_one_letter_repair", {})
        changed_exp = 2 if selected_word[0] == 1 else 1
        require(edit.get("edit_positions") == [0] and
                edit.get("new_first_exponent") == changed_exp and
                edit.get("retained_start_integer") == str(start) and
                edit.get("complete_modified_word_attained") is False and
                edit.get("first_failed_index") == 0 and
                edit.get("lawful_under_retained_actual_word") is False and
                edit.get("new_return") == "UNOBSERVED", f"{label}/{j}: false repair status")
        active = segment.get("FR04_R7_activation", {})
        require(active.get("actual_attained_local_gap") == "VERIFIED" and
                all(active.get(k) == "UNOBSERVED" for k in
                  ("licensed_root", "original_selected_pair", "global_matched_later_weight_upper")),
                f"{label}/{j}: unsupported theorem activation")
    require(observed.get("sampling") == "SAVED_BIASED_PREFIX_ONLY",
            f"{label}: sampling bias omitted")
    return {"seed_id": label, "segments": len(pairs), "first_failure": actual["first_necessary_failure"],
            "original_ARR_selection": "UNOBSERVED"}


def git_blob_sha(raw: bytes) -> str:
    return hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()


def parse_bounded_jsonl(path: Path, max_records: int) -> tuple[list[dict], bool]:
    """Read complete records; permit only an unterminated final fragment as partial."""
    require(path.stat().st_size <= MAX_INPUT, "output exceeds checker input cap")
    records, partial_tail = [], False
    with path.open("rb") as stream:
        for i, rawline in enumerate(stream, 1):
            require(i <= max_records, "excess JSONL records/fragments")
            require(bool(rawline.strip()), f"blank line {i}")
            try:
                record = json.loads(rawline)
            except (UnicodeDecodeError, ValueError) as exc:
                require(not rawline.endswith(b"\n") and stream.peek(1) == b"",
                        f"malformed complete or interior JSONL record {i}")
                partial_tail = True
                break
            records.append(record)
    return records, partial_tail


def check_e1_files(witness_path: Path, results_path: Path) -> dict:
    raw = witness_path.read_bytes()
    require(len(raw) <= MAX_INPUT, "witness input exceeds fixed checker cap")
    source_hash = git_blob_sha(raw)
    require(source_hash == WITNESS_SHA, "pinned witness Git blob mismatch")
    sources = json.loads(raw)
    require(type(sources) is list and len(sources) == 3, "expected exactly three tracked roots")
    keys = [str(x["seed_id"]) for x in sources]
    require(len(keys) == len(set(keys)), "source duplicate id")
    records, tail_fragment = parse_bounded_jsonl(results_path, 3)
    outputs = {}
    for item in records:
        require(type(item) is dict, "non-object E1 JSONL record")
        k = str(item.get("seed_id"))
        require(k in keys and k not in outputs, f"unexpected/duplicate output root {k}")
        outputs[k] = item
    verified = []
    for k in keys:
        if k in outputs:
            verified.append(check_e1_item(sources[keys.index(k)], outputs[k]))
    complete = not tail_fragment and len(outputs) == len(sources)
    return {"status": "VERIFIED_COMPLETE" if complete else "VERIFIED_PARTIAL",
            "source_Git_SHA": source_hash, "roots_verified": len(verified),
            "roots_expected": len(sources), "segments_verified": sum(v["segments"] for v in verified),
            "tail_fragment": tail_fragment, "notes": "No target population or R7 upper certified"}


def check_e2_blocks(record: dict) -> dict:
    """Schema-neutral one-witness E2 adapter, *not* a finite-family core proof."""
    blocks = record["blocks"]
    require(1 <= len(blocks) <= 4, "E2 block-count fixture cap")
    traces, source, terminal = [], [], []
    for j, block in enumerate(blocks):
        x = asint(block["start"], f"block {j} start")
        words = block["exponents"]
        path = trace(x, words)
        if "window" in block:
            a, b = map(int, block["window"])
            require(a <= x <= b and all(a <= s <= b for s in path),
                    f"block {j}: state window violation")
        traces.append(path)
        source.append(x)
        terminal.append(path[-1])
    joins = [terminal[j] == source[(j+1) % len(blocks)] for j in range(len(blocks))]
    moment = sum(y-x for x, y in zip(source, terminal))
    product = Fraction(1, 1)
    for x, y in zip(source, terminal):
        product *= Fraction(y, x)
    return {"joined": joins, "moment": str(moment),
            "product_num": str(product.numerator), "product_den": str(product.denominator),
            "closed": all(joins), "ordinary_integer_blocks": True,
            "finite_family_exhaustiveness": "UNOBSERVED"}


class FixedControls(unittest.TestCase):
    def test_known_odd_steps_and_signed_return(self):
        w = [1, 1, 2, 3]
        self.assertEqual(trace(7, w), [7, 11, 17, 13, 5])
        self.assertEqual(coefficients(w), (73, 47, 7))
        self.assertEqual(native_backwards(w), (7, 256))
        self.assertEqual(clipped_best(w, 7, 7)["min_abs_return"], "2")

    def test_odd_marker_and_two_marginal_witnesses(self):
        self.assertEqual(native_backwards([1, 2], True), (27, 32))
        self.assertEqual(native_backwards([1, 3], True), (19, 64))
        self.assertEqual(trace(27, [1, 2]), [27, 41, 31])
        self.assertEqual(trace(19, [1, 3]), [19, 29, 11])
        self.assertEqual(clipped_best([1, 2], 1, 25, True)["status"], "EMPTY_WINDOW")

    def test_changed_first_exponent_is_physically_false(self):
        with self.assertRaises(Invalid):
            trace(27, [1, 3])
        with self.assertRaises(Invalid):
            trace(7, [1, 2, 2, 3])

    def test_trivial_repeat_excluded_from_nontrivial_inference(self):
        self.assertEqual(trace(1, [2]), [1, 1])
        e = check_e2_blocks({"blocks": [{"start": "1", "exponents": [2]}]})
        self.assertTrue(e["closed"])
        self.assertEqual((e["moment"], e["product_num"], e["product_den"]), ("0", "1", "1"))

    def test_e2_broken_indexed_join_not_closed(self):
        e = check_e2_blocks({"blocks": [{"start": "27", "exponents": [1, 2]},
                                         {"start": "19", "exponents": [1, 3]}]})
        self.assertEqual(e["joined"], [False, False])
        self.assertFalse(e["closed"])

    def test_integer_source_window_required(self):
        with self.assertRaises(Invalid):
            check_e2_blocks({"blocks": [{"start": "27", "exponents": [1, 2], "window": [19, 19]}]})

    def test_bit_and_word_limits(self):
        with self.assertRaises(Invalid):
            odd_step((1 << 513)+1)
        with self.assertRaises(Invalid):
            native_backwards([4097])

    def test_empty_interval_and_nontrivial_boundaries(self):
        self.assertEqual(clipped_best([1, 2], 27, 27, True)["count"], 1)
        self.assertEqual(clipped_best([1, 2], 1, 25, True)["count"], 0)
        with self.assertRaises(Invalid):
            clipped_best([1, 2], 27, 26, True)

    def test_partial_jsonl_preserves_completed_rows(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td)/"partial.jsonl"
            p.write_bytes(b'{"seed_id":"A"}\n{"seed_id":')
            rows, partial = parse_bounded_jsonl(p, 3)
            self.assertTrue(partial)
            self.assertEqual([x["seed_id"] for x in rows], ["A"])
            p.write_bytes(b'{"seed_id":"A"}\n{"seed_id":oops}\n')
            with self.assertRaises(Invalid):
                parse_bounded_jsonl(p, 3)
            p.write_bytes(b'{"seed_id":"A"}\n{"seed_id":"B"}')
            rows, partial = parse_bounded_jsonl(p, 3)
            self.assertFalse(partial)
            self.assertEqual(len(rows), 2)

    def test_truncated_or_mutated_e1_record(self):
        source = {"seed_id": "T", "root": "7", "exponents": [1, 1, 2, 3],
                  "same_length_positive_gaps": []}
        states = trace(7, source["exponents"])
        c = canonical_first(7, states, source["exponents"])
        item = {"seed_id": "T", "root": "7", "observed_steps": 4,
                "canonical": {**c, "S129_license": "UNOBSERVED",
                              "original_ARR_selection": "UNOBSERVED"},
                "first_failure": c["first_necessary_failure"],
                "segments": [], "sampling": "SAVED_BIASED_PREFIX_ONLY"}
        self.assertEqual(check_e1_item(source, item)["segments"], 0)
        item["observed_steps"] = 3
        with self.assertRaises(Invalid):
            check_e1_item(source, item)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--e1-witnesses", type=Path)
    mode.add_argument("--e2-fixture", type=Path)
    parser.add_argument("--e1-results", type=Path)
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(FixedControls)
        run = unittest.TextTestRunner(verbosity=2).run(suite)
        print(json.dumps({"suite": "ROWAN04_FIXED", "tests": run.testsRun,
                          "failures": len(run.failures), "errors": len(run.errors)}, sort_keys=True))
        return 0 if run.wasSuccessful() else 1
    if args.e1_witnesses:
        require(args.e1_results is not None, "--e1-results required")
        print(json.dumps(check_e1_files(args.e1_witnesses, args.e1_results), sort_keys=True))
        return 0
    require(args.e2_fixture is not None and args.e2_fixture.stat().st_size <= MAX_INPUT,
            "missing/out-of-cap E2 fixture")
    print(json.dumps(check_e2_blocks(json.loads(args.e2_fixture.read_text())), sort_keys=True))
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (Invalid, KeyError, TypeError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "INVALID", "error": str(exc)}, sort_keys=True))
        raise SystemExit(2)
