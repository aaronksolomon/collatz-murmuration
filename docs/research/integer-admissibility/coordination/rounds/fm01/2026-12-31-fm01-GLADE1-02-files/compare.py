"""Common prefix counts. Python 3.9+, exact integer arithmetic only."""

import csv
from pathlib import Path
import signal

MAX_DEPTH = 80
LIMIT = 32768


def matches(seed, depth, control):
    """Compare shortcut 3x+1 with one other rule on the same seed."""
    x = a = seed
    b = 0
    for _ in range(depth):
        odd = x % 2
        if a % 2 != odd:
            return False
        x = (3 * x + 1 if odd else x) // 2
        if control in ("tau", "neg_tau"):
            # (1+tau)(a+b*tau)+1 with tau^2=tau-2.
            if odd:
                a, b = a - 2 * b + 1, a + 2 * b
            # Divide by tau or -tau. The numerator has even constant.
            a, b = a // 2 + b, -(a // 2)
            if control == "neg_tau":
                a, b = -a, -b
        elif not odd:
            a //= 2
        elif control == "5minus":
            a = (5 * a - 1) // 2
        elif control == "5plus":
            a = (5 * a + 1) // 2
        elif control == "7plus":
            a = (7 * a + 1) // 2
        else:
            raise ValueError(control)
    return True


def collect(control, writer, stream):
    previous = [0]
    for depth in range(1, MAX_DEPTH + 1):
        step = 1 << (depth - 1)
        survivors = []
        for residue in previous:
            for child in (residue, residue + step):
                if matches(child, depth, control):
                    survivors.append(child)
        survivors.sort()
        if depth <= 12:
            direct = [x for x in range(2 * step) if matches(x, depth, control)]
            if survivors != direct:
                raise ArithmeticError((control, depth, "direct check failed"))
        odd = [x for x in survivors if x % 2]
        count = len(survivors)
        if control not in ("tau", "neg_tau") and count - len(odd) != len(previous):
            raise ArithmeticError((control, depth, "even lift check failed"))
        cap = count >= LIMIT
        row = (control, depth, 2 * len(previous), count, len(odd),
               min(odd, default="-"), max(odd, default="-"), int(cap))
        writer.writerow(row)
        stream.flush()
        print(*row, flush=True)
        if cap:
            return
        previous = survivors


def main():
    signal.alarm(120)
    with Path("working_data/counts.csv").open("x", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("control", "depth", "tested_lifts", "agree", "odd_agree",
                         "first_odd", "last_odd", "cap"))
        for control in ("5plus", "7plus", "5minus", "tau", "neg_tau"):
            collect(control, writer, stream)
    print("completed", flush=True)


if __name__ == "__main__":
    main()
