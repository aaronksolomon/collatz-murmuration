"""Run E: a long exact prefix of the orbit of x^6+x^5+x^4+x^2+1 under T_m, m = x^2+x+1 over F_2."""
import sys


def step(f: int) -> int:
    return (f ^ (f << 1) ^ (f << 2) ^ 1) >> 1 if f & 1 else f >> 1


def main() -> None:
    n = int(sys.argv[1])
    f = 117
    least = 10**9
    last_low = 0
    odd = 0
    returned = False
    for i in range(1, n + 1):
        odd += f & 1
        f = step(f)
        d = f.bit_length() - 1
        if d < least:
            least = d
        if d <= 9:
            last_low = i
        if f == 117:
            returned = True
            print("RETURN at step", i, "odd steps", odd)
            break
    print(f"steps {n}; returned {returned}; least degree over steps 1..N: {least}; "
          f"last step with degree <= 9: {last_low}; degree at step N: {f.bit_length() - 1}; odd steps: {odd}")


main()
