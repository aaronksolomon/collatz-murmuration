"""GROVE1 run 2. Only finite positive segments through an integer peak."""
import json
import resource
import signal
import time


def emit(kind, **data):
    print(json.dumps(dict(kind=kind, **data), separators=(",", ":")), flush=True)


def guard(sig, frame):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss > 2_000_000_000:
        raise MemoryError


def verify(q, r, n, t, modulus):
    z = t << n
    assert 0 < t < modulus and ((q-2)*z+1) % modulus == 0
    a = z
    for _ in range(r):
        a, rem = divmod(2*a-1, q)
        assert not rem and a > 0 and a % 2 == 1
    assert modulus*((q-2)*a+1) == (((q-2)*z+1) << r)
    assert (z >> n) == t and z % (1 << n) == 0


def inspect(q, size):
    best = [None, None]
    fails = count = 0
    modulus = 1
    for r in range(1, size+1):
        modulus *= q
        t = (-pow(q-2, -1, modulus)) % modulus
        winners = [None, None]
        for n in range(1, size+1):
            t = (t+(t % 2)*modulus)//2
            count += 1
            weighted = (1+r+n)**3*t
            if weighted < modulus:
                if not fails:
                    emit("first_failure", q=q, r=r, n=n, t=t)
                fails += 1
            for i, num in enumerate((weighted, t)):
                if winners[i] is None or num < winners[i][0]:
                    winners[i] = num, n, t
        for i, (num, n, t) in enumerate(winners):
            verify(q, r, n, t, modulus)
            if best[i] is None or num*best[i]["den"] < best[i]["num"]*modulus:
                best[i] = dict(r=r, n=n, t=t, num=num, den=modulus)
        if r % 256 == 0:
            emit("block", q=q, r=r, cases=count, failures=fails)
    emit("result", q=q, cases=count, failures=fails, weighted=best[0], raw=best[1])


if __name__ == "__main__":
    assert __debug__
    signal.signal(signal.SIGALRM, guard)
    signal.setitimer(signal.ITIMER_REAL, 0.5, 0.5)
    start = time.monotonic()
    for q in (3, 5, 7):
        inspect(q, 1024)
    emit("usage", seconds=int(time.monotonic()-start),
         rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
