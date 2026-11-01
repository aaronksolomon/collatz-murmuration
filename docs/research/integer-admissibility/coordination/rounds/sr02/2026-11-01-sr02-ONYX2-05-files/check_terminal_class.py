"""Preregistered ONYX2/05 finite formula checks, not a root census."""
from __future__ import annotations

import bisect
import hashlib
import json
import platform
import sys
import time
from fractions import Fraction
from pathlib import Path

try:
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
except (ImportError, AttributeError, OSError, ValueError):
    pass

ROOT = Path(__file__).resolve().parent
START = time.monotonic()
TOTAL_UPDATES = 0
EXPONENT_TRIALS = 0
EVENTS = None
PATHS: list[dict] = []


def require(test: bool, message: str) -> None:
    if not test:
        raise AssertionError(message)


def check_time() -> None:
    if time.monotonic() - START > 30:
        raise TimeoutError("Registered 30-second ceiling")


def event(kind: str, **data: object) -> None:
    check_time()
    line = json.dumps({"kind": kind, **data}, sort_keys=True)
    assert EVENTS is not None
    EVENTS.write(line + "\n")
    EVENTS.flush()
    print(line, flush=True)


def step(x: int) -> int:
    global TOTAL_UPDATES
    check_time()
    require(0 < x and x.bit_length() <= 256, "Trajectory-state bound")
    require(TOTAL_UPDATES < 30000, "Combined native-update ceiling")
    TOTAL_UPDATES += 1
    y = (3*x+1)//2 if x & 1 else x//2
    require(y > 0 and y.bit_length() <= 256, "Successor-state bound")
    return y


def trace_to_repeat(x: int) -> tuple[list[int], int]:
    values = [x]
    seen = {x: 0}
    for _ in range(400):
        y = step(values[-1])
        values.append(y)
        if y in seen:
            return values, seen[y]
        seen[y] = len(values)-1
    raise TimeoutError(f"CENSORED after 400 updates, start={x}")


def nearest(values: list[int], x: int) -> tuple[int, int]:
    return min((abs(y-x), k) for k, y in enumerate(values) if k > 0)


def brackets(pairs: list[tuple[int, int]], x: int) -> list[tuple[int, int]]:
    """Input values increase strictly; output <=2 neighboring (value,time)."""
    require(bool(pairs), "Empty bracketing list")
    i = bisect.bisect_left([p[0] for p in pairs], x)
    indexes = {max(0, min(len(pairs)-1, i)),
               max(0, min(len(pairs)-1, i-1))}
    return [pairs[j] for j in sorted(indexes)]


def main() -> dict:
    global EVENTS, EXPONENT_TRIALS
    with (ROOT / "events.jsonl").open("x", encoding="utf-8") as handle:
        EVENTS = handle
        event("start", python=sys.version, platform=platform.platform(),
              scope="72 fixed general-terminal parameter cases")
        terminal_data = {}
        for t in (5, 7, 11):
            path, previous = trace_to_repeat(t)
            terminal_data[t] = {"states": path, "repeat_index": previous,
                                "maximum": max(path), "minimum": min(path)}
            event("terminal", terminal=t, updates=len(path)-1,
                  maximum=max(path), repeat=path[-1])
        M = max(r["maximum"] for r in terminal_data.values())
        guarded = 0
        unguarded_differences = []
        exact_returns = []
        max_state_bits = 0
        max_core_length = 0
        max_path_length = 0
        case_index = 0
        for t in (5, 7, 11):
            for b in (1, 2, 3, 4):
                period = 2 * 3**(b-1)
                c0 = None
                for c_try in range(1, period+1):
                    EXPONENT_TRIALS += 1
                    require(EXPONENT_TRIALS <= 240, "Exponent-trial ceiling")
                    if (t * pow(2, c_try, 3**b) + 1) % (3**b) == 0:
                        c0 = c_try
                        break
                require(c0 is not None, "No exponent in the declared period")
                for c in (c0, c0+period):
                    q, rem = divmod(t*2**c+1, 3**b)
                    require(rem == 0 and q & 1, "Invalid prescribed quotient")
                    V = 2**b*q-1
                    require(V > 1, "Degenerate valley")
                    for a in (0, 1, 3):
                        case_index += 1
                        X = 2**a*V
                        N = a+b+c
                        P = t*2**c
                        path, previous = trace_to_repeat(X)
                        require(len(path) > N, "Repeat before prescribed core ends")
                        word = ''.join(str(z & 1) for z in path[:N])
                        require(word == '0'*a+'1'*b+'0'*c, "Non-native core word")
                        require(path[N] == t, "Wrong numerical terminal")
                        for i in range(a+1):
                            require(path[i] == 2**(a-i)*V, "Descent formula")
                        rising = [(3**j * 2**(b-j)*q-1, a+j)
                                  for j in range(b+1)]
                        for z, k in rising:
                            require(path[k] == z, "Rise formula")
                        falling = [(t*2**j, N-j) for j in range(c+1)]
                        for z, k in falling:
                            require(path[k] == z, "Fall formula")
                        require(min(path[:N+1]) == min(V, t), "Core minimum")
                        require(max(path[:N+1]) == max(X, P), "Core maximum")
                        require(max(path) == max(X, P, terminal_data[t]["maximum"]),
                                "Whole-path peak")
                        require(min(path) == min(V, terminal_data[t]["minimum"]),
                                "Whole-path minimum")
                        candidates = []
                        if a:
                            candidates.append((X//2, 1))
                        candidates += brackets([p for p in rising if p[1] > 0], X)
                        candidates += brackets(falling, X)
                        candidates = sorted(set(candidates), key=lambda p: p[1])
                        require(len(candidates) <= 5, "More than five candidates")
                        predicted = min((abs(z-X), k) for z, k in candidates)
                        actual_core = nearest(path[:N+1], X)
                        require(predicted == actual_core, "Core candidate mismatch")
                        actual_full = nearest(path, X)
                        guard = X > 2*M
                        if guard:
                            guarded += 1
                            require(predicted == actual_full, "Guarded global mismatch")
                            require(actual_full[0] > 0, "Unexpected exact return")
                            require(actual_full[1] <= (8*b+9)//5,
                                    "Conservative integer closest-time inequality")
                        elif predicted != actual_full:
                            unguarded_differences.append({"X": X,
                                "parameters": [a,b,c,t],
                                "core": actual_core, "all_time": actual_full})
                        if actual_full[0] == 0:
                            exact_returns.append(X)
                        product = Fraction(1)
                        for z in path[:N]:
                            if z & 1:
                                product *= Fraction(3*z+1, 3*z)
                        expected_product = Fraction(3**b*V+3**b-2**b, 3**b*V)
                        require(product == expected_product, "Core correction product")
                        kstar = actual_full[1]
                        item = {"case": case_index, "a": a, "b": b, "c": c,
                                "terminal": t, "q": q, "V": V, "X": X,
                                "core_length": N, "candidates": candidates,
                                "predicted_core": predicted, "guard": guard,
                                "E_all_time": actual_full[0], "closest_time": kstar,
                                "signed_residual": path[kstar]-X,
                                "odd_count_to_closest": sum(z & 1 for z in path[:kstar]),
                                "minimum_through_closest": min(path[:kstar+1]),
                                "minimum_all_time": min(path), "peak": max(path),
                                "peak_time": path.index(max(path)),
                                "first_repeat_time": len(path)-1,
                                "previous_repeat_index": previous,
                                "status": "ALL_TIME_CERTIFIED", "states": path}
                        PATHS.append(item)
                        event("case", case=case_index, X=X, guard=guard,
                              core=list(predicted), all_time=list(actual_full),
                              updates=len(path)-1)
                        max_state_bits = max(max_state_bits, max(z.bit_length() for z in path))
                        max_core_length = max(max_core_length, N)
                        max_path_length = max(max_path_length, len(path)-1)
        require(case_index == 72, "Incomplete registered grid")
        control = [z for z in unguarded_differences
                   if z["parameters"] == [0,1,1,7]]
        require(len(control) == 1 and control[0]["X"] == 9 and
                control[0]["core"] == (2,2) and control[0]["all_time"] == (1,8),
                "Prescribed X=9 guard-failure control")
        require(1000*2**10456 > 1001*3**6597, "Adopted row scalar")
        require(2**6597 > 2000, "Effective endpoint-drop scalar")
        paths_payload = {"terminal_futures": terminal_data, "cases": PATHS}
        raw = json.dumps(paths_payload, sort_keys=True, indent=2) + '\n'
        (ROOT / "native-paths.json").write_text(raw, encoding="utf-8")
        receipt = {
            "status": "PASS_FIXED_TERMINAL_CLASS_CHECK", "case_count": case_index,
            "guarded_cases": guarded, "unguarded_cases": case_index-guarded,
            "unguarded_global_differences": unguarded_differences,
            "common_terminal_peak": M, "terminal_peaks": {t:d["maximum"] for t,d in terminal_data.items()},
            "modular_exponent_trials": EXPONENT_TRIALS, "native_updates": TOTAL_UPDATES,
            "maximum_state_bits": max_state_bits, "maximum_core_length": max_core_length,
            "maximum_trace_updates": max_path_length, "exact_returns": exact_returns,
            "censored_cases": [], "all_core_candidate_rules": True,
            "all_guarded_global_rules": True, "all_guarded_time_bounds": True,
            "all_core_products": True, "fixed_row_scalar_flags": [True, True],
            "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "paths_sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "python": sys.version, "platform": platform.platform(),
            "elapsed_seconds": time.monotonic()-START,
            "review": "Author execution only; not independent semantic review."
        }
        (ROOT / "receipt.json").write_text(json.dumps(receipt, sort_keys=True, indent=2)+'\n',
                                           encoding="utf-8")
        event("complete", cases=case_index, guarded=guarded, updates=TOTAL_UPDATES,
              unguarded_failures=len(unguarded_differences))
        return receipt


if __name__ == "__main__":
    try:
        result = main()
        print(json.dumps(result, sort_keys=True), flush=True)
    except Exception as exc:
        failure = {"status": "FAILED_OR_CENSORED", "error": repr(exc),
                   "completed_cases": len(PATHS), "native_updates": TOTAL_UPDATES,
                   "elapsed_seconds": time.monotonic()-START}
        (ROOT / "failure.json").write_text(json.dumps(failure, indent=2)+'\n')
        (ROOT / "partial-paths.json").write_text(json.dumps(PATHS, indent=2)+'\n')
        raise
