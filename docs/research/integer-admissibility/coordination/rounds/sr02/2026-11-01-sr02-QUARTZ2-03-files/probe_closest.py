"""One registered QUARTZ2/03 closest-return experiment; standard library only.

Run only under run.md, first published as blob
7eba555d8f9474f3d8677720ec1c034794370785.
The initial integer plus every branch is a lossless encoding of every state.
The decoder below is provided for inspection and is not replayed by this run.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(10000)

OUT = Path(__file__).resolve().parent
CAP = dict(per_case_updates=10000, global_updates=160000,
           wall_seconds=45.0, state_bits=4096, certificate_bits=22000)
STARTED = time.monotonic()
COUNTERS = dict(native_updates=0, affine_word_positions=0,
                exact_affine_checks=0, balanced_envelope_checks=0)


def certificate_cap(*values: int) -> None:
    if any(abs(v).bit_length() > CAP["certificate_bits"] for v in values):
        raise OverflowError("auxiliary_integer_cap")


def word_data(a: int) -> dict:
    power = 3 ** a
    n = power.bit_length()
    positions = []
    p = 1
    for _ in range(a):
        positions.append(p.bit_length() - 1)
        p *= 3
    odd = set(positions)
    rho = 0
    for i in range(n):
        if i in odd:
            rho = 3 * rho + (1 << i)
        COUNTERS["affine_word_positions"] += 1
    modulus = 1 << n
    residue = (-rho * pow(power, -1, modulus)) % modulus
    certificate_cap(power, rho, modulus, residue)
    return dict(A=a, N=n, positions=positions,
                word="".join("1" if i in odd else "0" for i in range(n)),
                rho=str(rho), residue=str(residue))


def declared_cases() -> list[dict]:
    cases = []
    for a in (5, 41, 306, 665):
        w = word_data(a)
        n, r = w["N"], int(w["residue"])
        for mode in ("least", "base", "tall"):
            if mode == "least":
                z, exponent, x = 0, n, r
            else:
                exponent = n if mode == "base" else 2 * n
                z = next(z for z in (a, a + 1)
                         if (r + (z << exponent)) % 3)
                x = r + (z << exponent)
            assert x > 2
            cases.append(dict(label=f"balanced-A{a}-{mode}", kind="balanced",
                              start=x, target=n, mode=mode, lift=z,
                              lift_exponent=exponent, word_data=w))
    for x in (7, 4614):
        cases.append(dict(label=f"calibration-X{x}", kind="calibration",
                          start=x, target=None))
    for a in (2, 5):
        q, k = (3 ** a).bit_length(), 3 ** (a - 1)
        b = q - a
        numerator = (1 << k) + 1
        assert numerator % (3 ** a) == 0
        z = numerator // (3 ** a)
        x, y = (1 << b) * ((1 << a) * z - 1), 1 << k
        assert y < x < 2 * y
        cases.append(dict(label=f"power-target-a{a}", kind="power_target",
                          start=x, target=q, a=a, q=q, b=b, K=k,
                          Z=str(z), Y=str(y), word="0" * b + "1" * a))
    assert len(cases) == 16
    assert all(c["start"].bit_length() <= CAP["state_bits"] for c in cases)
    return cases


def log_metrics(x: int, e: int) -> dict:
    h = math.log2(x)
    if e == 0:
        return dict(status="EXACT_RETURN", H=h, P=None, Q=None,
                    q_ge_half=None, q_ge_quarter=None, q_ge_three_quarters=None)
    return dict(status="NONZERO", H=h, P=h - math.log2(e),
                Q=1.0 - math.log2(e) / h,
                q_ge_half=e * e <= x,
                q_ge_quarter=e ** 4 <= x ** 3,
                q_ge_three_quarters=e ** 4 <= x)


def endpoint_record(x: int, y: int, step: int, a: int, power: int,
                    rho: int, minimum: int, minimum_time: int,
                    peak: int, peak_time: int) -> dict:
    denominator = 1 << step
    detuning = denominator - power
    signed, e = y - x, abs(y - x)
    gap = detuning * x - rho
    certificate_cap(denominator, power, rho, gap, e ** 4, x ** 3)
    assert detuning != 0
    assert denominator * y == power * x + rho
    assert abs(gap) == denominator * e
    COUNTERS["exact_affine_checks"] += 1
    metrics = log_metrics(x, e)
    if e:
        detuning_precision = step - math.log2(abs(detuning))
        cancellation_precision = (
            math.log2(abs(detuning)) + math.log2(x) - math.log2(abs(gap)))
    else:
        detuning_precision, cancellation_precision = None, None
    return dict(time=step, state=str(y), signed_residual=str(signed),
                error=str(e), odd_count=a, detuning_numerator=str(detuning),
                detuning_denominator=str(denominator),
                affine_power=str(power), affine_rho=str(rho),
                affine_root_numerator=str(rho),
                affine_root_denominator=str(detuning),
                root_distance_scaled_numerator=str(abs(gap)),
                root_distance_scaled_denominator=str(abs(detuning) * x),
                minimum_before=str(minimum), minimum_first_time=minimum_time,
                peak_before=str(peak), peak_first_time=peak_time,
                peak_bits=peak.bit_length(), log2_peak=math.log2(peak),
                minimum_ratio=minimum / x,
                log2_coefficient=a * math.log2(3) - step,
                detuning_precision=detuning_precision,
                cancellation_precision=cancellation_precision, **metrics)


def check_balanced(case: dict, states: list[int], branches: str,
                   prefix_best: dict | None) -> dict:
    w = case["word_data"]
    n, a, x = w["N"], w["A"], case["start"]
    observed = min(n, len(branches))
    assert branches[:observed] == w["word"][:observed]
    result = dict(native_prefix_checked=observed, N_reached=len(branches) >= n,
                  B1=x >= a * (1 << n))
    if len(branches) < n:
        return result
    assert prefix_best is not None
    assert (states[n] << n) == (3 ** a) * x + int(w["rho"])
    if not result["B1"]:
        result["envelope_not_asserted_reason"] = "least_lift_outside_B1"
        return result
    assert all(v > x for v in states[1:n])
    assert states[n] < x
    candidates = [(3 ** j).bit_length() - 1 for j in range(1, a + 1)] + [n]
    errors = [(abs(states[t] - x), t) for t in candidates]
    expected_e, expected_t = min(errors)
    assert int(prefix_best["error"]) == expected_e
    assert prefix_best["time"] == expected_t
    # Exact positive detuning fractions, all compared by cross multiplication.
    fractions = [((1 << n) - 3 ** a, 1 << n, n, "terminal")]
    for j in range(1, a + 1):
        p = 3 ** j
        f = p.bit_length() - 1
        fractions.append((p - (1 << f), 1 << f, f, "proper"))
    best = fractions[0]
    for v in fractions[1:]:
        if v[0] * best[1] < best[0] * v[1]:
            best = v
    dn, dd, detuning_time, side = best
    # 2*Delta/3 < E_N/X <= Delta + 2*A/(3*X).
    assert 3 * expected_e * dd > 2 * dn * x
    assert 3 * expected_e * dd <= 3 * dn * x + 2 * a * dd
    COUNTERS["balanced_envelope_checks"] += 1
    result.update(envelope_pass=True, candidate_count=len(candidates),
                  detuning_min_numerator=str(dn),
                  detuning_min_denominator=str(dd),
                  detuning_min_time=detuning_time, detuning_min_side=side)
    return result


def decode_trace(trace: dict):
    """Yield every exact state from the lossless published trace."""
    v = int(trace["start"])
    yield v
    for bit in trace["branches"]:
        assert (v & 1) == int(bit)
        v = (3 * v + 1) // 2 if bit == "1" else v // 2
        yield v


def run_case(case: dict) -> tuple[dict, dict, list[int]]:
    x = case["start"]
    states, branches, seen = [x], [], {x: 0}
    a, power, rho = 0, 1, 0
    minimum, peak, min_time, peak_time = x, x, 0, 0
    best = prefix_best = selected = descent = None
    repeated = None
    error_message = None
    reason = "per_case_update_limit"
    target = case["target"]
    try:
        for step in range(1, CAP["per_case_updates"] + 1):
            if COUNTERS["native_updates"] >= CAP["global_updates"]:
                reason = "global_update_limit"
                break
            if time.monotonic() - STARTED >= CAP["wall_seconds"]:
                reason = "wall_time_limit"
                break
            old = states[-1]
            odd = old & 1
            y = (3 * old + 1) // 2 if odd else old // 2
            branches.append(str(odd))
            states.append(y)
            COUNTERS["native_updates"] += 1
            if odd:
                a += 1
                power *= 3
                rho = 3 * rho + (1 << (step - 1))
            certificate_cap(power, rho, power * x, y << step)
            assert (y << step) == power * x + rho
            COUNTERS["exact_affine_checks"] += 1
            if y < minimum:
                minimum, min_time = y, step
            if y > peak:
                peak, peak_time = y, step
            e = abs(y - x)
            needs_record = (best is None or e < int(best["error"])
                            or (target is not None and step <= target
                                and (prefix_best is None
                                     or e < int(prefix_best["error"])))
                            or step == target or (descent is None and y < x))
            rec = None
            if needs_record:
                rec = endpoint_record(x, y, step, a, power, rho, minimum,
                                      min_time, peak, peak_time)
            if best is None or e < int(best["error"]):
                best = rec
            if target is not None and step <= target:
                if prefix_best is None or e < int(prefix_best["error"]):
                    prefix_best = rec
            if step == target:
                selected = rec
            if descent is None and y < x:
                descent = rec
            if y in seen:
                repeated = dict(value=str(y), previous_time=seen[y],
                                repeated_time=step, period=step - seen[y])
                reason = "first_repeated_state"
                break
            seen[y] = step
            if y.bit_length() > CAP["state_bits"]:
                reason = "state_bit_limit_crossing"
                break
        else:
            reason = "per_case_update_limit"
    except (AssertionError, OverflowError) as exc:
        reason = ("auxiliary_integer_cap" if isinstance(exc, OverflowError)
                  else "assertion_failure")
        error_message = repr(exc)
    branch_string = "".join(branches)
    digest = hashlib.sha256()
    for y in states:
        digest.update((str(y) + "\n").encode("ascii"))
    trace = dict(label=case["label"], start=str(x), branches=branch_string,
                 updates=len(branches), stop_reason=reason, repeated=repeated,
                 state_stream_sha256=digest.hexdigest())
    metadata = {key: val for key, val in case.items() if key != "start"}
    result = dict(**metadata, start=str(x), start_bits=x.bit_length(),
                  updates=len(branches), stop_reason=reason,
                  all_time_certified=repeated is not None,
                  censored=repeated is None,
                  exact_return_to_start=best is not None and best["error"] == "0",
                  repeated=repeated, first_descent=descent,
                  selected_endpoint=selected, constructed_prefix_minimum=prefix_best,
                  observed_closest=best, observed_minimum=str(minimum),
                  observed_minimum_first_time=min_time,
                  observed_peak=str(peak), observed_peak_first_time=peak_time,
                  observed_peak_bits=peak.bit_length(),
                  state_stream_sha256=digest.hexdigest(), error_message=error_message)
    if best is not None and descent is not None:
        result["closest_strictly_after_first_descent"] = best["time"] > descent["time"]
    if reason not in ("assertion_failure", "auxiliary_integer_cap"):
        try:
            if case["kind"] == "balanced":
                result["balanced_checks"] = check_balanced(
                    case, states, branch_string, prefix_best)
            elif case["kind"] == "power_target":
                q, y = case["q"], int(case["Y"])
                observed = min(q, len(branches))
                assert branch_string[:observed] == case["word"][:observed]
                if len(branches) >= q:
                    assert states[q] == y
                    assert all(v <= y for v in states[1:])
                    assert best["time"] == q
                    assert int(best["error"]) == x - y
                    assert descent["time"] == 1
                    assert peak == x
                if repeated is not None:
                    assert states.index(1) == q + case["K"]
                    assert repeated["period"] == 2
                result["power_target_pass"] = True
        except AssertionError as exc:
            result["stop_reason"] = trace["stop_reason"] = "assertion_failure"
            result["error_message"] = repr(exc)
    return result, trace, states


def main() -> int:
    results, traces = [], []
    full = OUT / "local-full-states"
    full.mkdir(exist_ok=True)
    status, failure = "PASS", None
    cases = declared_cases()
    for index, case in enumerate(cases):
        if (COUNTERS["native_updates"] >= CAP["global_updates"]
                or time.monotonic() - STARTED >= CAP["wall_seconds"]):
            status = "GLOBAL_LIMIT"
            for rest in cases[index:]:
                results.append(dict(label=rest["label"], start=str(rest["start"]),
                                    stop_reason="not_started_global_limit",
                                    all_time_certified=False, censored=True))
            break
        rec, trace, states = run_case(case)
        results.append(rec)
        traces.append(trace)
        (full / (case["label"] + ".json")).write_text(
            json.dumps(states, separators=(",", ":")) + "\n", encoding="utf-8")
        best = rec["observed_closest"]
        print(json.dumps(dict(label=case["label"], updates=rec["updates"],
                              stop=rec["stop_reason"],
                              closest_time=None if best is None else best["time"],
                              Q=None if best is None else best["Q"]),
                         separators=(",", ":")), flush=True)
        if rec["stop_reason"] == "assertion_failure":
            status, failure = "FAIL", rec["label"]
            for rest in cases[index + 1:]:
                results.append(dict(label=rest["label"], start=str(rest["start"]),
                                    stop_reason="not_started_after_failure",
                                    all_time_certified=False, censored=True))
            break
    report = dict(schema="quartz2-closest-return-primary-v1", status=status,
                  failure_case=failure, python=platform.python_version(),
                  source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  preregistered_run_blob="7eba555d8f9474f3d8677720ec1c034794370785",
                  caps=CAP, counters=COUNTERS,
                  elapsed_seconds=time.monotonic() - STARTED, cases=results)
    (OUT / "probe-report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (OUT / "probe-traces.json").write_text(
        json.dumps(dict(schema="quartz2-native-lossless-traces-v1",
                        state_stream_encoding="decimal integer plus newline",
                        cases=traces), indent=2, sort_keys=True) + "\n",
        encoding="utf-8")
    print(json.dumps(dict(status=status, counters=COUNTERS,
                          elapsed_seconds=report["elapsed_seconds"]),
                     separators=(",", ":")), flush=True)
    return 1 if status == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
