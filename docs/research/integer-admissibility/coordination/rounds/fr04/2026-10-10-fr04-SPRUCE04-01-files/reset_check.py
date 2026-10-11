#!/usr/bin/env python3
"""Prerecorded finite exact checks; does not search for cycles or integer gaps."""
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import sys
import time
import traceback

U_PERIOD = 137528045312
Z_SLOPE = 80448749305
ROOT = 2**71 + 3
B_STAR = F(21218888209, 10)
OUT = Path(__file__).resolve().parent
COUNTS = {"kernel_cases": 0, "histories": 0, "exact_edges": 0,
          "gap_paths": 0, "gap_edges": 0}
ACTIVE = {}
START = time.monotonic()
EVENTS = (OUT / "events.jsonl").open("x", encoding="utf-8")
LOG = (OUT / "run.log").open("x", encoding="utf-8")


def emit(kind, **fields):
    row = {"kind": kind, **fields}
    EVENTS.write(json.dumps(row, sort_keys=True) + "\n")
    EVENTS.flush()
    if kind in {"start", "progress", "failure", "complete"}:
        line = json.dumps(row, sort_keys=True)
        print(line, flush=True)
        LOG.write(line + "\n")
        LOG.flush()


def limits():
    assert COUNTS["histories"] <= 500
    assert COUNTS["exact_edges"] <= 30000
    assert COUNTS["gap_paths"] <= 16
    assert COUNTS["gap_edges"] <= 40000
    assert EVENTS.tell() + LOG.tell() < 5 * 1024 * 1024


def timed_out(_signum, _frame):
    raise TimeoutError("Prerecorded 45-second wall limit")


def U(t):
    return t * Z_SLOPE // U_PERIOD


def a(t):
    return U(t + 1) - U(t)


def source_scale(t, h=0):
    return F(3**t, 2**(t + U(t) - h))


def least_source(threshold):
    choices = []
    for residue in (91, 283):
        k = ((threshold.numerator - residue * threshold.denominator)
             // (288 * threshold.denominator)) + 1
        choices.append(residue + 288 * k)
    result = min(choices)
    assert result > threshold and result - threshold <= 192
    return result


def pairs(v):
    ans = []
    for k in range(3, 21):
        num = 2**(k + 1) * v - 5
        if num % 9 == 0 and (num // 9) % 3:
            y, z = (2**k * v - 1) // 3, num // 9
            assert 3 * z + 1 == 2 * y
            assert 3 * y + 1 == 2**k * v
            assert y % 2 == z % 2 == 1 and y % 3 and z % 3
            assert z % 4 == 3 and y > v and z > v
            ans.append((k, y, z))
    assert len(ans) == 2
    return ans


def ordinary(v):
    exponents = (2, 4, 6) if v % 3 == 1 else (3, 5, 7)
    ans = []
    for e in exponents:
        num = 2**e * v - 1
        assert num % 3 == 0
        y = num // 3
        if y % 3:
            assert y % 2 and y > v
            ans.append((e, y))
    assert len(ans) == 2
    return ans


def bits(kind, pos):
    return (0, 1, pos % 2, 1 - pos % 2)[kind]


def incoming(x, pair_count, kind, fixed_two=False):
    rev_states, rev_word = [x], []
    pos = 0
    if fixed_two:
        w = (4 * x - 1) // 3
        assert 3 * w + 1 == 4 * x and w % 3
        rev_states.append(w)
        rev_word.append(2)
    for _ in range(pair_count):
        k, y, z = pairs(rev_states[-1])[bits(kind, pos)]
        pos += 1
        rev_word.extend((k, 1))
        rev_states.extend((y, z))
    ordinary_count = 1 if fixed_two else 54 - 2 * pair_count
    for _ in range(ordinary_count):
        e, y = ordinary(rev_states[-1])[bits(kind, pos)]
        pos += 1
        rev_word.append(e)
        rev_states.append(y)
    return list(reversed(rev_states)), list(reversed(rev_word))


def verify_history(t, h, x, scale, p_clock, pair_count, kind,
                   fixed_two=False, previous_clock=None):
    global ACTIVE
    ACTIVE = {"stage": "jp" if fixed_two else "mr", "phase": t,
              "height": h, "pairs": pair_count, "pattern": kind,
              "source": str(x)}
    states, word = incoming(x, pair_count, kind, fixed_two)
    assert len(word) == 54 and len(states) == 55
    heights = [h] * 55
    ratios = [F(1)] * 55
    for j in range(53, -1, -1):
        heights[j] = heights[j + 1] + word[j] - 1 - a(t - 54 + j)
        ratios[j] = ratios[j + 1] * F(2**word[j], 3)
    for j, (v, e, nxt) in enumerate(zip(states, word, states[1:])):
        numerator = 3 * v + 1
        assert numerator == 2**e * nxt
        assert (numerator & -numerator).bit_length() - 1 == e
        assert v % 2 and v % 3 and v > ROOT
        phase = t - 54 + j
        assert 0 <= heights[j] <= U(phase)
        assert heights[j] == h + sum(q - 1 for q in word[j:]) - (U(t) - U(phase))
        assert scale * ratios[j] > 1
    assert min(states) > ROOT and all(v % 2 and v % 3 for v in states)
    changes = sum(l != r for l, r in zip(heights, heights[1:]))
    assert changes >= 22
    loss = F(x) - F(states[0]) / ratios[0]
    assert loss == sum((F(1, 3) / r for r in ratios[:-1]), F(0))
    oldest_clock = p_clock - loss / scale
    assert 0 < oldest_clock < p_clock < B_STAR
    starts = [j for j in range(1, 54) if word[j] == 1 and word[j - 1] >= 2]
    assert len(starts) == pair_count and word.count(1) == pair_count
    for ix, start in enumerate(starts):
        end = starts[ix + 1] if ix + 1 < len(starts) else 54
        block = word[start:end]
        expected_length = 3 if fixed_two and ix == len(starts) - 1 else 2
        assert len(block) == expected_length and block[0] == 1 and block[1] >= 3
        if expected_length == 3:
            assert block[2] == 2
    assert word[-1] >= 2
    if fixed_two:
        assert word[-1] == 2 and states[-2] == (4 * x - 1) // 3
        assert sum(e - 1 for e in word) <= 501 and heights[0] <= 470
        assert F(1, 4) < loss < F(11, 14)
        assert F(97, 28) < oldest_clock - previous_clock < 196
    else:
        q = 54 - 2 * pair_count
        ratio = F(9, 16)**pair_count
        bound = F(5, 7) * (1 - ratio) + ratio * (1 - F(3, 4)**q)
        assert 0 < loss <= bound < 1
        assert sum(e - 1 for e in word) <= 324 + 7 * pair_count <= 506
        assert oldest_clock > 29
    outgoing, v, hh = [], x, h
    for offset, e in enumerate((1, 2, 1)):
        numerator = 3 * v + 1
        assert (numerator & -numerator).bit_length() - 1 == e
        v = numerator // 2**e
        hh += a(t + offset) - (e - 1)
        assert v % 2 and v % 3 and v > ROOT and 0 <= hh <= U(t + offset + 1)
        outgoing.append(v)
    assert outgoing == [(3 * x + 1)//2, (9 * x + 5)//8, (27 * x + 23)//16]
    assert p_clock + F(23, 27) / scale < B_STAR
    COUNTS["histories"] += 1
    COUNTS["exact_edges"] += 57
    emit("history", **ACTIVE, oldest=str(states[0]), word=word,
         oldest_height=heights[0], min_height=min(heights), max_height=max(heights),
         height_changes=changes, loss_n=str(loss.numerator), loss_d=str(loss.denominator))
    limits()
    return states[0]


def gap_path(start, length, initial, terminal, mode):
    global ACTIVE
    ACTIVE = {"stage": "gap", "start": start, "length": length,
              "initial": initial, "terminal": terminal, "mode": mode}
    heights, word, remaining = [initial], [], terminal
    for j in range(length):
        bit = a(start + j)
        if mode == "low":
            nxt = heights[-1] + bit if j < length - 1 else terminal
        elif j == 0:
            nxt = 0
        elif j >= length - 806 and bit and remaining:
            nxt = heights[-1] + 1
            remaining -= 1
        else:
            nxt = heights[-1]
        e = 1 + bit + heights[-1] - nxt
        assert e >= 1 and 0 <= nxt <= U(start + j + 1)
        heights.append(nxt)
        word.append(e)
    assert heights[-1] == terminal
    if mode == "low":
        bound = sum((F(1, 3 * 2**h) for h in heights[:-1]), F(0))
        assert bound < F(4, 3) < F(97, 28)
    else:
        assert remaining == 0
        zeros = heights[:-1].count(0)
        assert zeros >= length - 808
        bound = F(zeros, 6)
        assert bound > 196
    COUNTS["gap_paths"] += 1
    COUNTS["gap_edges"] += length
    emit("gap", **ACTIVE, word=word, price_bound_n=str(bound.numerator),
         price_bound_d=str(bound.denominator), max_height=max(heights))
    limits()


def main():
    global ACTIVE
    signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(45)
    emit("start", python=sys.version.split()[0], root=str(ROOT), wall_limit=45)
    assert F(7, 12) < F(Z_SLOPE, U_PERIOD) < F(2, 3)
    assert 31 < F(54 * Z_SLOPE, U_PERIOD) < 32
    assert (806 * Z_SLOPE) // U_PERIOD >= 470
    for residue in range(1, 27):
        if residue % 3 == 0:
            continue
        v = residue if residue % 2 else residue + 27
        if v <= 1:
            v += 54
        ACTIVE = {"stage": "kernel", "residue": residue, "value": v}
        pp, oo = pairs(v), ordinary(v)
        COUNTS["kernel_cases"] += 1
        emit("kernel", **ACTIVE, pair_exponents=[r[0] for r in pp],
             ordinary_exponents=[r[0] for r in oo])
    for t in (900, 2048):
        for h in (0, 9):
            scale = source_scale(t, h)
            x = least_source(scale * (ROOT + 40) + F(1, 4))
            clock = F(x) / scale - ROOT
            for p in range(27):
                oldest = set()
                for kind in range(4):
                    value = verify_history(t, h, x, scale, clock, p, kind)
                    assert value not in oldest
                    oldest.add(value)
            emit("progress", completed="mr_source", phase=t, height=h, counts=COUNTS.copy())
    previous = F(0)
    for t in (2048, 4096, 6144):
        scale = source_scale(t)
        x = least_source(scale * (ROOT + previous + 4) + F(1, 4))
        clock = F(x) / scale - ROOT
        oldest = set()
        for kind in range(4):
            value = verify_history(t, 0, x, scale, clock, 26, kind, True, previous)
            assert value not in oldest
            oldest.add(value)
        previous = clock + F(23, 27) / scale
        emit("progress", completed="jp_packet", phase=t, counts=COUNTS.copy())
    for start, length, initial in ((0, 1994, 0), (2051, 1991, 1)):
        for terminal in (0, 1, 470):
            for mode in ("low", "high"):
                gap_path(start, length, initial, terminal, mode)
    assert COUNTS == {"kernel_cases": 18, "histories": 444, "exact_edges": 25308,
                      "gap_paths": 12, "gap_edges": 23910}
    signal.alarm(0)
    summary = {"status": "passed", "scope": "finite exact checks only",
               "counts": COUNTS, "elapsed_seconds": round(time.monotonic() - START, 6)}
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    emit("complete", **summary)


try:
    main()
except BaseException as exc:
    emit("failure", active=ACTIVE, error=repr(exc), traceback=traceback.format_exc(),
         counts=COUNTS.copy())
    raise
finally:
    EVENTS.close()
    LOG.close()
