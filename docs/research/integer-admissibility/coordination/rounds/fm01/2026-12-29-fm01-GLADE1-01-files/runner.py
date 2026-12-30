"""Darwin reports ru_maxrss in bytes. Abort at 5 GiB, below the 7 GiB budget."""
import resource
import signal
import sys
from audit import panel


def guard(*_: object) -> None:
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 5 * 1024**3:
        raise MemoryError("RSS guard")


if __name__ == "__main__":
    if sys.platform != "darwin":
        raise RuntimeError("Use audit.py directly on platforms with RLIMIT_AS support")
    signal.signal(signal.SIGALRM, guard)
    signal.setitimer(signal.ITIMER_REAL, 0.1, 0.1)
    for name, scales in (("tower", (1,-1)), ("opposed", (2,6,1,-1))):
        for k in scales:
            panel(name, k)
    print("peak RSS bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
