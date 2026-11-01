#!/usr/bin/env python3
"""QZNUM2: independent, single-run reproduction of QUARTZ2/03.

The initial cylinder is constructed by deterministic binary lifting, without
modular inversion and without reading the primary source or output. The only
native trajectories executed are the sixteen registered, labelled starts.
The decoder below is supplied for evidence reconstruction; main does not replay
its already executed trajectories or run an additional verification trajectory.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
import resource
import sys
import time
from pathlib import Path


CASE_STEPS = 10_000
TOTAL_STEPS = 160_000
WALL_SECONDS = 45.0
STATE_BITS = 4096
AUX_BITS = 22_000
REGISTERED_RUN_SHA256 = (
    "7501d5527e8a713c655e3ad2b0112c6f8e585a833f9346d6b48042e5191be4b2"
)
REGISTERED_SCOPE_SHA256 = (
    "ca47882059433b0e27507c3708063a3bb96466bd0e06d2332c1f6bbae6a00189"
)
HERE = Path(__file__).resolve().parent

# 22,000 bits need fewer than 6,624 decimal digits. Keep a finite conversion
# bound, allowing every permitted certificate integer to be preserved exactly.
sys.set_int_max_str_digits(10_000)


class LimitReached(Exception):
    pass


class MathematicalFailure(Exception):
    pass


def require(condition, message):
    if not condition:
        raise MathematicalFailure(message)


class Budget:
    def __init__(self):
        self.started = time.monotonic()
        self.cpu_started = time.process_time()
        self.updates = 0
        self.max_aux_bits = 0
        self.global_stop = None

    def checkpoint(self):
        if time.monotonic() - self.started >= WALL_SECONDS:
            self.global_stop = "global_runtime_limit"
            raise LimitReached(self.global_stop)

    def before_update(self):
        self.checkpoint()
        if self.updates >= TOTAL_STEPS:
            self.global_stop = "global_update_limit"
            raise LimitReached(self.global_stop)

    def integers(self, *values):
        for value in values:
            bits = abs(value).bit_length()
            if bits > AUX_BITS:
                raise LimitReached("auxiliary_limit")
            self.max_aux_bits = max(self.max_aux_bits, bits)


def sha256_bytes(value):
    return hashlib.sha256(value).hexdigest()


def decimal_hash(values):
    """Canonical complete state stream: decimal integer plus LF per state."""
    digest = hashlib.sha256()
    for value in values:
        digest.update((str(value) + "\n").encode("ascii"))
    return digest.hexdigest()


def decode_native_trace(start, parity):
    """Losslessly decode published evidence; not invoked by this execution."""
    value = int(start)
    yield value
    for branch in parity:
        if branch not in ("0", "1") or (value & 1) != int(branch):
            raise ValueError("Recorded branch is not the native parity")
        value = (3 * value + 1) // 2 if branch == "1" else value // 2
        yield value


def balanced_definition(A, budget):
    """Exact positions and a bitwise cylinder lift; no inverse is used."""
    positions = []
    three_power = 1
    for _ in range(A):
        budget.checkpoint()
        positions.append(three_power.bit_length() - 1)
        three_power *= 3
        budget.integers(three_power)
    N = three_power.bit_length()
    ones = set(positions)
    word = "".join("1" if index in ones else "0" for index in range(N))
    r, P, Q, rho = 0, 1, 1, 0
    for index, branch in enumerate(word):
        budget.checkpoint()
        total = P * r + rho
        budget.integers(total)
        require(total % Q == 0, "Nonintegral bitwise lift prefix")
        prefix_value = total // Q
        bit = (prefix_value & 1) ^ int(branch)
        r += bit * Q
        if branch == "1":
            rho = 3 * rho + Q
            P *= 3
        Q *= 2
        budget.integers(r, P, Q, rho)
        require(Q == 1 << (index + 1), "Binary-lift denominator mismatch")
    require(P == three_power and word.count("1") == A,
            "Balanced word odd count mismatch")
    require(0 <= r < Q and (P * r + rho) % Q == 0,
            "Invalid final cylinder representative")
    require(r > 2, "A registered balanced start is not greater than two")
    return {
        "A": A, "N": N, "positions": positions, "word": word,
        "r": r, "modulus": Q, "power_three": P, "rho": rho,
    }


def ordered_cases():
    cases = []
    for A in (5, 41, 306, 665):
        for lift in ("least", "base", "tall"):
            cases.append({"label": f"balanced_A{A}_{lift}",
                          "kind": "balanced", "A": A, "lift": lift})
    for X in (7, 4614):
        cases.append({"label": f"calibration_X{X}",
                      "kind": "calibration", "X": X})
    for a in (2, 5):
        cases.append({"label": f"power_a{a}", "kind": "power_target", "a": a})
    return cases


def construct_case(spec, cache, budget):
    budget.checkpoint()
    case = dict(spec)
    if case["kind"] == "balanced":
        A = case["A"]
        if A not in cache:
            cache[A] = balanced_definition(A, budget)
        construction = cache[A]
        r, N = construction["r"], construction["N"]
        z = None
        if case["lift"] == "least":
            X = r
        else:
            lift_exponent = N if case["lift"] == "base" else 2 * N
            lift_unit = 1 << lift_exponent
            z = A
            X = r + z * lift_unit
            if X % 3 == 0:
                z = A + 1
                X = r + z * lift_unit
            require(X % 3 != 0, "No registered three-unit lift")
            require(X >= A * (1 << N), "Large lift violates B1")
        case.update(X=X, target_time=N, prescribed_word=construction["word"],
                    construction=construction, z=z)
    elif case["kind"] == "calibration":
        case.update(target_time=None, prescribed_word=None)
    else:
        a = case["a"]
        denominator = 3 ** a
        q = denominator.bit_length()
        b, K = q - a, 3 ** (a - 1)
        Y = 1 << K
        quotient, remainder = divmod(Y + 1, denominator)
        require(remainder == 0, "Power-target divisibility failed")
        X = (1 << b) * ((1 << a) * quotient - 1)
        budget.integers(denominator, Y, quotient, X)
        require(b >= 1 and Y < X < 2 * Y,
                "Power-target control is outside its registered comparison")
        case.update(X=X, target_time=q, prescribed_word="0" * b + "1" * a,
                    q=q, b=b, K=K, Z=quotient, Y=Y)
    budget.integers(case["X"])
    require(case["X"] > 2, "Start must exceed two")
    return case


def raw_snapshot(k, value, odd, P, Q, rho, valley, valley_time, peak, peak_time):
    return dict(time=k, state=value, odd_count=odd, power_three=P,
                power_two=Q, rho=rho, path_minimum=valley,
                path_minimum_first_time=valley_time, path_peak=peak,
                path_peak_first_time=peak_time)


def exact_fraction(numerator, denominator, budget):
    require(denominator != 0, "A rational denominator vanished")
    budget.integers(numerator, denominator)
    return {"numerator": str(numerator), "denominator": str(denominator),
            "encoding": "unreduced signed integers"}


def display_ratio(numerator, denominator):
    """A finite diagnostic float, or null if its magnitude would overflow."""
    if math.log2(numerator) - math.log2(denominator) > 1023:
        return None
    return numerator / denominator


def point_metrics(snapshot, X, budget):
    if snapshot is None:
        return None
    budget.checkpoint()
    k, value = snapshot["time"], snapshot["state"]
    P, Q, rho = (snapshot["power_three"], snapshot["power_two"],
                 snapshot["rho"])
    signed = value - X
    error = abs(signed)
    common = {
        "time": k, "state": str(value), "signed_residual": str(signed),
        "absolute_residual": str(error), "return_candidate": k > 0,
        "odd_count": snapshot["odd_count"],
        "power_three": str(P), "power_two": str(Q), "rho": str(rho),
        "path_minimum": str(snapshot["path_minimum"]),
        "path_minimum_first_time": snapshot["path_minimum_first_time"],
        "path_peak": str(snapshot["path_peak"]),
        "path_peak_first_time": snapshot["path_peak_first_time"],
        "state_bits": value.bit_length(),
        "path_peak_bits": snapshot["path_peak"].bit_length(),
    }
    if k == 0:
        common["status"] = "initial_state_not_a_return"
        return common
    D = Q - P
    cancellation = rho - D * X
    left_affine = Q * value
    right_affine = P * X + rho
    signed_check = Q * signed
    budget.integers(D, cancellation, left_affine, right_affine, signed_check)
    require(D != 0, "Distinct powers of two and three were equal")
    require(left_affine == right_affine and cancellation == signed_check,
            "Named-point exact affine identity failed")
    normalized_root_denominator = abs(D) * X
    budget.integers(normalized_root_denominator)
    common.update(
        status="exact_return" if error == 0 else "nonzero_residual",
        detuning=exact_fraction(D, Q, budget),
        affine_root=exact_fraction(rho, D, budget),
        root_minus_start=exact_fraction(cancellation, D, budget),
        normalized_root_distance=exact_fraction(
            abs(cancellation), normalized_root_denominator, budget),
        relative_error=exact_fraction(error, X, budget),
        affine_identity_verified=True,
        residual_identity_verified=True,
    )
    logX = math.log2(X)
    common["display_only"] = {
        "state_over_start": display_ratio(value, X),
        "log2_state_over_log2_start": math.log2(value) / logX,
        "minimum_over_start": display_ratio(snapshot["path_minimum"], X),
        "log2_minimum_over_log2_start": math.log2(snapshot["path_minimum"]) / logX,
        "peak_over_start": display_ratio(snapshot["path_peak"], X),
        "log2_peak_over_log2_start": math.log2(snapshot["path_peak"]) / logX,
    }
    if error:
        e2, e3, e4 = error * error, error ** 3, error ** 4
        budget.integers(e2, e3, e4)
        common["positive_error_Q_thresholds"] = {
            "at_least_one_half": e2 <= X,
            "at_least_two_thirds": e3 <= X,
            "at_least_three_quarters": e4 <= X,
        }
        common["display_only"].update(
            Q=1.0 - math.log2(error) / logX,
            detuning_Q_contribution=(k - math.log2(abs(D))) / logX,
            root_Q_contribution=(
                math.log2(abs(D)) + logX - math.log2(abs(cancellation))
            ) / logX,
        )
    else:
        common["positive_error_Q_thresholds"] = None
        common["display_only"]["Q"] = None
    return common


def balanced_checks(case, states, prefix_best, budget):
    construction = case["construction"]
    A, N, X = case["A"], case["target_time"], case["X"]
    if len(states) <= N:
        return {"status": "not_reached"}
    require(states[N] * (1 << N) ==
            construction["power_three"] * X + construction["rho"],
            "Balanced endpoint construction does not match its native path")
    result = {
        "status": "checked",
        "native_prescribed_word_verified": True,
        "satisfies_B1": X >= A * (1 << N),
        "endpoint_affine_verified": True,
    }
    if not result["satisfies_B1"]:
        result["B4_B5_status"] = "outside_B1_not_asserted"
        return result
    require(all(value > X for value in states[1:N]),
            "Large balanced lift has an early nonexpanding state")
    require(states[N] < X, "Large balanced endpoint did not descend")
    QN, PA = 1 << N, construction["power_three"]
    delta_numerator, delta_denominator = QN - PA, QN
    delta_sources = [{"type": "endpoint", "time": N, "odd_count": A}]
    candidates = [(N, X - states[N])]
    P, F = 1, 0
    for j in range(1, A + 1):
        budget.checkpoint()
        F = 3 * F + (1 << construction["positions"][j - 1])
        P *= 3
        f = P.bit_length() - 1
        denominator = 1 << f
        numerator = P - denominator
        actual = states[f] - X
        affine_left = denominator * actual
        affine_right = numerator * X + F
        budget.integers(F, P, affine_left, affine_right)
        require(actual > 0 and affine_left == affine_right,
                "Balanced proper candidate identity failed")
        require(3 * F < 2 * j * denominator,
                "Balanced proper additive bound failed")
        candidates.append((f, actual))
        comparison_left = numerator * delta_denominator
        comparison_right = delta_numerator * denominator
        budget.integers(comparison_left, comparison_right)
        source = {"type": "proper", "time": f, "odd_count": j}
        if comparison_left < comparison_right:
            delta_numerator, delta_denominator = numerator, denominator
            delta_sources = [source]
        elif comparison_left == comparison_right:
            delta_sources.append(source)
    observed = abs(prefix_best["state"] - X)
    expected = min(error for _, error in candidates)
    require(expected == observed, "B4 candidate minimum differs from E_N")
    lower_margin = 3 * observed * delta_denominator - 2 * delta_numerator * X
    upper_margin = (
        3 * delta_numerator * X + 2 * A * delta_denominator
        - 3 * observed * delta_denominator
    )
    budget.integers(lower_margin, upper_margin)
    require(lower_margin > 0 and upper_margin >= 0, "B5 envelope failed")
    result.update(
        B4_B5_status="passed",
        B4_candidate_minimum=str(expected),
        B4_minimizing_candidate_times=sorted(
            k for k, error in candidates if error == expected),
        Delta=exact_fraction(delta_numerator, delta_denominator, budget),
        Delta_sources=delta_sources,
        B5_strict_lower_margin=str(lower_margin),
        B5_upper_margin=str(upper_margin),
        proper_states_above_start=True,
        selected_endpoint_below_start=True,
    )
    return result


def construction_record(case):
    if case["kind"] == "balanced":
        c = case["construction"]
        return {
            "A": c["A"], "N": c["N"], "odd_positions": c["positions"],
            "word": c["word"], "least_residue": str(c["r"]),
            "modulus": str(c["modulus"]), "power_three": str(c["power_three"]),
            "rho": str(c["rho"]), "lift": case["lift"], "z": case["z"],
            "method": "one binary digit per prefix; no modular inverse",
        }
    if case["kind"] == "power_target":
        return {key: str(case[key]) for key in ("a", "q", "b", "K", "Z", "Y")}
    return {"named_start": str(case["X"])}


def run_case(case, budget):
    X, target = case["X"], case["target_time"]
    states, parity, seen = [X], [], {X: 0}
    state_digest = hashlib.sha256((str(X) + "\n").encode("ascii"))
    value, odd, P, Q, rho = X, 0, 1, 1, 0
    valley, peak, valley_time, peak_time = X, X, 0, 0
    current = raw_snapshot(0, X, 0, P, Q, rho, X, 0, X, 0)
    best = prefix_best = selected = first_descent = None
    best_error = prefix_error = None
    repeated = failure = None
    reason = None
    checks = {"status": "not_completed"}
    formatted = {}
    try:
        if X.bit_length() > STATE_BITS:
            raise LimitReached("initial_state_limit")
        while True:
            budget.before_update()
            if len(parity) >= CASE_STEPS:
                reason = "per_case_update_limit"
                break
            branch = value & 1
            next_value = (3 * value + 1) // 2 if branch else value // 2
            # This is the single native update for this iteration.
            budget.updates += 1
            parity.append(str(branch))
            states.append(next_value)
            state_digest.update((str(next_value) + "\n").encode("ascii"))
            if branch:
                rho = 3 * rho + Q
                P *= 3
                odd += 1
            Q *= 2
            value = next_value
            k = len(parity)
            if value < valley:
                valley, valley_time = value, k
            if value > peak:
                peak, peak_time = value, k
            current = raw_snapshot(k, value, odd, P, Q, rho, valley,
                                   valley_time, peak, peak_time)
            error = abs(value - X)
            if best_error is None or error < best_error:
                best, best_error = current, error
            if target is not None and k <= target:
                if prefix_error is None or error < prefix_error:
                    prefix_best, prefix_error = current, error
            if target == k:
                selected = current
            if first_descent is None and value < X:
                first_descent = current
            if value in seen:
                repeated = {"value": str(value), "previous_index": seen[value],
                            "repeat_index": k, "cycle_length": k - seen[value]}
            else:
                seen[value] = k
            left, right = Q * value, P * X + rho
            budget.integers(P, Q, rho, left, right)
            require(left == right, "Per-update native affine identity failed")
            require(value > 0, "A positive native path became nonpositive")
            if target is not None and k <= target:
                require(str(branch) == case["prescribed_word"][k - 1],
                        "Native branch disagrees with the constructed word")
            if value.bit_length() > STATE_BITS:
                reason = "state_bit_limit_crossing"
                break
            if repeated is not None:
                reason = "first_repeat"
                break
        budget.checkpoint()
        if case["kind"] == "balanced":
            checks = balanced_checks(case, states, prefix_best, budget)
        elif case["kind"] == "power_target":
            checks = {"status": "not_reached"}
            if selected is not None:
                require(selected["state"] == case["Y"],
                        "Power target was not reached at q")
                checks = {"status": "selected_endpoint_passed",
                          "divisibility_verified": True,
                          "native_prescribed_word_verified": True}
            if repeated is not None:
                require(selected is not None, "Power control repeated before q")
                require(best_error == X - case["Y"] and best["time"] == target,
                        "Power-target all-time closest return failed")
                require(first_descent["time"] == 1 and peak == X and valley == 1,
                        "Power-target descent or path extrema failed")
                checks.update(status="all_time_passed",
                              expected_error=str(X - case["Y"]),
                              expected_earliest_time=target)
        else:
            checks = {"status": "native_trace_only"}
        named = {
            "selected_endpoint": selected,
            "constructed_prefix_minimizer": prefix_best,
            "first_descent": first_descent,
            "observed_minimizer": best,
            "terminal": current,
        }
        for name, snapshot in named.items():
            formatted[name] = point_metrics(snapshot, X, budget)
    except LimitReached as exc:
        if reason is None:
            reason = str(exc)
        else:
            failure = {"type": "analysis_limit", "reason": str(exc)}
    except MathematicalFailure as exc:
        reason = "mathematical_assertion_failure"
        failure = {"type": type(exc).__name__, "message": str(exc)}
    except Exception as exc:
        reason = "program_fault"
        failure = {"type": type(exc).__name__, "message": str(exc)}
    # Raw snapshots are always retained, even if formatting or a check stopped.
    named_raw = {
        "selected_endpoint": selected, "constructed_prefix_minimizer": prefix_best,
        "first_descent": first_descent, "observed_minimizer": best, "terminal": current,
    }
    encoded_raw = {
        name: None if snapshot is None else {
            key: item if key.endswith("time") or key in ("time", "odd_count")
            else str(item) for key, item in snapshot.items()
        } for name, snapshot in named_raw.items()
    }
    word = "".join(parity)
    certified = repeated is not None
    report = {
        "label": case["label"], "kind": case["kind"], "start": str(X),
        "start_bits": X.bit_length(), "updates": len(parity),
        "stop_reason": reason, "failure": failure,
        "target_time": target, "target_reached": selected is not None,
        "future_exhausted_by_repeat": certified,
        "all_time_certified": certified,
        "minimum_status": "all_time" if certified else "censored",
        "exact_return_observed": best_error == 0,
        "observed_error": None if best_error is None else str(best_error),
        "earliest_minimizing_time": None if best is None else best["time"],
        "first_descent_time": None if first_descent is None else first_descent["time"],
        "best_strictly_after_first_descent": (
            best is not None and first_descent is not None
            and best["time"] > first_descent["time"]),
        "later_improvement_over_constructed_prefix": (
            selected is not None and best_error < prefix_error),
        "selected_endpoint_is_observed_minimizer": (
            selected is not None and abs(selected["state"] - X) == best_error),
        "repeat": repeated,
        "complete_path_minimum": str(valley),
        "complete_path_minimum_first_time": valley_time,
        "complete_path_peak": str(peak),
        "complete_path_peak_first_time": peak_time,
        "complete_path_peak_bits": peak.bit_length(),
        "state_stream_sha256": state_digest.hexdigest(),
        "construction": construction_record(case),
        "checks": checks, "points": formatted, "raw_points": encoded_raw,
    }
    trace = {
        "label": case["label"], "start": str(X), "parity": word,
        "updates": len(word), "state_count": len(states),
        "terminal_state": str(states[-1]),
        "state_stream_sha256": state_digest.hexdigest(),
        "stop_reason": reason, "repeat": repeated,
        "all_time_certified": certified,
    }
    return report, trace, states


def write_json(path, payload):
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n",
                         encoding="utf-8")
    temporary.replace(path)


def main():
    report_path = HERE / "independent-report.json"
    trace_path = HERE / "independent-traces.json"
    log_path = HERE / "independent-run.log"
    arrays_dir = HERE / "independent-full-states"
    for path in (report_path, trace_path, log_path, arrays_dir):
        if path.exists():
            raise RuntimeError(f"Refusing to overwrite existing run evidence: {path.name}")
    registration = (HERE / "run.md").read_bytes()
    scope = registration.split(b"\n## Execution outcome", 1)[0]
    if sha256_bytes(scope) != REGISTERED_SCOPE_SHA256:
        raise RuntimeError("Preregistered domain/limits bytes changed")
    arrays_dir.mkdir()
    log_file = log_path.open("x", encoding="utf-8")

    def log(message):
        print(message, flush=True)
        log_file.write(message + "\n")
        log_file.flush()

    budget = Budget()
    report = {
        "reviewer": "QZNUM2", "implementation": "independent",
        "source_sha256": sha256_bytes(Path(__file__).read_bytes()),
        "registration_sha256_at_execution": sha256_bytes(registration),
        "registered_initial_sha256": REGISTERED_RUN_SHA256,
        "registered_scope_sha256": REGISTERED_SCOPE_SHA256,
        "registration_commit": "06a9b76e040df271d27f3faeb9fa6cb66e8d1fa8",
        "registration_blob": "7eba555d8f9474f3d8677720ec1c034794370785",
        "python": platform.python_version(),
        "limits": dict(per_case_updates=CASE_STEPS, total_updates=TOTAL_STEPS,
                       wall_seconds=WALL_SECONDS, state_bits=STATE_BITS,
                       auxiliary_bits=AUX_BITS),
        "integer_encoding": "Exact integers as decimal strings; small indices as JSON integers",
        "state_hash_encoding": "SHA256 of every decimal state followed by LF, including time zero and terminal",
        "display_values_are_proof_inputs": False,
        "case_order": [case["label"] for case in ordered_cases()],
        "cases": [], "duplicates": [], "status": "running",
    }
    traces = {"map": "odd:(3*x+1)//2; even:x//2",
              "decoder": "verify_closest.py:decode_native_trace",
              "state_hash_encoding": report["state_hash_encoding"], "cases": []}
    cache, starts_seen = {}, {}
    specs = ordered_cases()
    fatal = None
    log("QZNUM2 independent execution begins; fixed 16 starts; no primary source/output read.")
    for index, spec in enumerate(specs):
        try:
            budget.checkpoint()
            if budget.updates >= TOTAL_STEPS:
                budget.global_stop = "global_update_limit"
                raise LimitReached(budget.global_stop)
            case = construct_case(spec, cache, budget)
            if case["X"] in starts_seen:
                report["duplicates"].append({
                    "label": case["label"],
                    "same_start_as": starts_seen[case["X"]], "start": str(case["X"]),
                })
            else:
                starts_seen[case["X"]] = case["label"]
            item, trace, states = run_case(case, budget)
            report["cases"].append(item)
            traces["cases"].append(trace)
            write_json(arrays_dir / f"{case['label']}.json",
                       {"label": case["label"], "states": [str(v) for v in states]})
            write_json(report_path, report)
            write_json(trace_path, traces)
            best = item["points"].get("observed_minimizer")
            readable_Q = None if best is None else best.get("display_only", {}).get("Q")
            log(json.dumps({
                "label": case["label"], "start_bits": item["start_bits"],
                "updates": item["updates"], "stop": item["stop_reason"],
                "error": item["observed_error"], "best_time": item["earliest_minimizing_time"],
                "Q_display": readable_Q, "certified": item["all_time_certified"],
                "checks": item["checks"]["status"],
            }, sort_keys=True))
            if item["stop_reason"] in ("program_fault", "mathematical_assertion_failure"):
                fatal = item["failure"]
            if fatal is not None or budget.global_stop is not None:
                break
        except LimitReached as exc:
            fatal = None
            budget.global_stop = budget.global_stop or str(exc)
            break
        except Exception as exc:
            fatal = {"type": type(exc).__name__, "message": str(exc),
                     "case_label": spec["label"], "phase": "construction_or_preservation"}
            log("FAILURE " + json.dumps(fatal, sort_keys=True))
            break
    completed_labels = {item["label"] for item in report["cases"]}
    for spec in specs:
        if spec["label"] not in completed_labels:
            report["cases"].append({
                "label": spec["label"], "status": "not_started",
                "reason": budget.global_stop or "execution_stopped_after_failure",
            })
    report.update(
        status="failed" if fatal is not None else (
            "global_limit" if budget.global_stop is not None else "completed"),
        fatal_failure=fatal, global_stop=budget.global_stop,
        native_updates=budget.updates,
        actual_wall_seconds=time.monotonic() - budget.started,
        actual_cpu_seconds=time.process_time() - budget.cpu_started,
        maximum_auxiliary_bits=budget.max_aux_bits,
        maximum_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        all_cases_started=len(traces["cases"]) == len(specs),
        all_started_cases_certified=all(item["all_time_certified"] for item in traces["cases"]),
    )
    write_json(report_path, report)
    write_json(trace_path, traces)
    log("FINAL " + json.dumps({
        key: report[key] for key in (
            "status", "native_updates", "actual_wall_seconds", "actual_cpu_seconds",
            "maximum_auxiliary_bits", "maximum_rss_kib",
            "all_cases_started", "all_started_cases_certified", "global_stop")
    }, sort_keys=True))
    log_file.close()
    return 1 if fatal is not None else 0


if __name__ == "__main__":
    raise SystemExit(main())
