"""Single local process group, with durable checkpoints in an exclusive log."""

import resource
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    name = sys.argv[1]
    if name not in ("E", "F"):
        raise ValueError(name)
    directory = Path("working_data/tahoe")
    directory.mkdir(exist_ok=True, parents=True)
    with (directory / f"{name}.log").open("x") as stream:
        try:
            resource.setrlimit(resource.RLIMIT_AS, (2 << 30, 2 << 30))
            print(
                "RLIMIT_AS",
                resource.getrlimit(resource.RLIMIT_AS),
                file=stream,
                flush=True,
            )
        except (OSError, ValueError) as exc:
            print("RLIMIT_AS unsupported", exc, file=stream, flush=True)
        child = subprocess.Popen(
            ["timeout", "-k", "5", "300", "python3.12", "-u", name + ".py"],
            stdout=stream,
            stderr=subprocess.STDOUT,
            start_new_session=True,
            stdin=subprocess.DEVNULL,
        )
        print("detached process group", child.pid, flush=True)
        code = child.wait()
        print(
            "maxrss",
            resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
            file=stream,
        )
        print("exit", code, file=stream, flush=True)
        sys.exit(code)
