# FM01 · GORGE1/01 · exact checks

2026-12-23 Pacific. Standing connected GPT allowance, one sandbox process per run, Python 3.12.16 on macOS, standard library. No installs, models, paid jobs or random sampling. Each invocation below has wall timeout in seconds, memory budget 1 GiB by bounded domains and streaming, no distributed work. Work directory is a private scratch copy of this directory with the named source files. Platform session with unbuffered redirected progress, inspect with `tail -n 10 A.log` or corresponding letter. Scratch logs are local only. A partial log certifies only completed cases. The published source or the precise transform below plus the recorded commands are the reproduction route. Candidate evidence pending independent review.

## A · reproduce ONEGA1/02

Baseline 20eb913103607722eac541864b88c56ecedac393. Copy [the OO01 originals](../../oo01/2026-12-16-oo01-ONEGA1-02-files/) `poly.py`, `build_tables.py`, `find_cert.py`, `check_cert.py`. Only change in scratch is to remove NumPy and floating output from the finder. Delete the import of numpy, the four lines starting at `A = np.zeros((n, n))` through the assignment to `lam`, and the substring `spectral radius {lam:.6f} per block; ` in the print. All certificate logic unchanged.

All seven published tables, potentials, countdowns, RM search through four blocks, symbolic cells and mark checks through parameter degree 14 for the six nonlinear systems, original 20000-step guard. Fail on a symbolic rejection or differing counts, retain first mismatch before extrapolating. For m11 the checker excludes the root loop by convention, which does not prove neutrality of the rest. Checkpoints by system and degree in A.log, intermediate systems.json and certs.json.

```sh
timeout 120 python3.12 -u -c 'import runpy,sys
for args in ["build_tables.py systems.json","find_cert.py systems.json certs.json","check_cert.py systems.json certs.json"]:
    sys.argv=args.split()
    runpy.run_path(sys.argv[0],run_name="__main__")' > A.log 2>&1
```
