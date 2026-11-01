"""Independent, fixed three-word check; see run.md before execution."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import resource
import signal
import sys
import time
import traceback

HERE = Path(__file__).resolve().parent
EXPECTED_BLOB = "2cc08c36a96bb0e8eace92fd997f1d0ed83dc605"
ROOTS = [703, 1055, 1583]
HEAD_LENGTH = 64
OUTPUT_LIMIT = 64 * 1024


def main() -> int:
    started = time.monotonic()
    def stop_on_timeout(signum, frame):
        raise TimeoutError(f"registered resource signal {signum}")

    signal.signal(signal.SIGALRM, stop_on_timeout)
    signal.signal(signal.SIGXCPU, stop_on_timeout)
    signal.alarm(20)
    resource.setrlimit(resource.RLIMIT_CPU, (19, 20))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2,) * 2)
    receipt = {
        "status": "STARTED",
        "row": [10456, 6597],
        "roots": ROOTS,
        "head_length": HEAD_LENGTH,
        "native_transitions": 0,
        "records": [],
        "failures": [],
        "scope": "Only the three supplied native-head and positive-margin witnesses; no other heads, full-count ceilings, E64 reconstruction or return claim.",
        "python": sys.version,
        "platform": sys.platform,
    }
    def save_checkpoint():
        snapshot = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
        assert len(snapshot.encode()) <= OUTPUT_LIMIT
        (HERE / "agate-three-root-receipt.json").write_text(snapshot, encoding="utf-8")

    save_checkpoint()
    print(json.dumps({"status": "STARTED", "native_transitions": 0}), flush=True)
    try:
        raw = (HERE / "agate-three-root-input.json").read_bytes()
        code = Path(__file__).read_bytes()
        blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
        receipt.update(
            input_git_blob=blob,
            input_sha256=hashlib.sha256(raw).hexdigest(),
            code_sha256=hashlib.sha256(code).hexdigest(),
        )
        assert blob == EXPECTED_BLOB, "source blob mismatch"
        source = json.loads(raw)
        assert source["row"] == receipt["row"]
        assert source["head_length"] == HEAD_LENGTH
        witnesses = source["witnesses"]
        assert [w["m"] for w in witnesses] == ROOTS
        assert len(witnesses) == 3
        receipt["status"] = "RUNNING"
        for witness in witnesses:
            m, word = witness["m"], witness["word"]
            assert len(word) == HEAD_LENGTH and set(word) <= {"0", "1"}
            positions = [j for j, bit in enumerate(word) if bit == "1"]
            weight = len(positions)
            power = 3**weight
            numerator = sum(
                (1 << j) * 3 ** (weight - 1 - rank)
                for rank, j in enumerate(positions)
            )
            x = m
            parity_failures = []
            for j, bit in enumerate(word):
                actual = x & 1
                if actual != int(bit):
                    parity_failures.append(j)
                x = (3 * x + 1) // 2 if actual else x // 2
                receipt["native_transitions"] += 1
            margin = 604 * numerator - m * power
            checks = {
                "weight": weight == witness["a"],
                "power": power == int(witness["three_power"]),
                "numerator": numerator == int(witness["rho_head"]),
                "native_bits": not parity_failures,
                "native_endpoint": x == witness["endpoint64"],
                "affine_endpoint": power * m + numerator == (1 << HEAD_LENGTH) * x,
                "reported_margin": margin == int(witness["positive_margin_604rho_minus_m3a"]),
                "strict_positive_margin": margin > 0,
                "positive_remaining_weight": 0 < weight < receipt["row"][1],
            }
            record = {
                "m": m,
                "word": word,
                "a": weight,
                "endpoint64": x,
                "rho_head": str(numerator),
                "three_power": str(power),
                "margin": str(margin),
                "parity_failure_indices": parity_failures,
                "checks": checks,
            }
            receipt["records"].append(record)
            receipt["failures"].extend(
                {"m": m, "check": name}
                for name, passed in checks.items()
                if not passed
            )
            save_checkpoint()
            print(json.dumps({"m": m, "native_transitions": receipt["native_transitions"], "checks": checks}, sort_keys=True), flush=True)
        assert receipt["native_transitions"] == 192
        receipt["status"] = "PASS" if not receipt["failures"] else "FAIL"
    except Exception as error:
        receipt["status"] = "EXECUTION_FAILURE"
        receipt["failures"].append(
            {"exception": type(error).__name__, "message": str(error)}
        )
        traceback.print_exc()
    receipt["elapsed_seconds"] = time.monotonic() - started
    output = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    assert len(output.encode()) <= OUTPUT_LIMIT
    (HERE / "agate-three-root-receipt.json").write_text(output, encoding="utf-8")
    print(json.dumps({
        "status": receipt["status"],
        "native_transitions": receipt["native_transitions"],
        "elapsed_seconds": receipt["elapsed_seconds"],
        "failures": receipt["failures"],
    }, sort_keys=True), flush=True)
    return 0 if receipt["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
