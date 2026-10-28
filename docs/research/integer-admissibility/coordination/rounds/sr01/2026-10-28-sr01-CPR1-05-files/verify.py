"""Replay three fixed, published SR01 certificates; no expanded domain."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[7]
ROUND = ROOT / 'docs/research/integer-admissibility/coordination/rounds/sr01'
OUT = ROOT / 'working_data/sr01-integration-20261028'
OUT.mkdir(parents=True, exist_ok=True)
if len(sys.argv) > 1 and sys.argv[1] == 'gap':
    path = ROUND / '2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py'
    source = path.read_text()
    old = "require(rss<=262144,'RSS ceiling')"
    new = "require(rss/(1024 if __import__('sys').platform=='darwin' else 1)<=262144,'RSS ceiling')"
    if source.count(old) != 1:
        raise ValueError('Portability patch source mismatch')
    sys.argv = [str(path), '--out', str(OUT / 'gap')]
    exec(compile(source.replace(old, new), str(path), 'exec'), {'__name__': '__main__', '__file__': str(path)})
    raise SystemExit()
jobs = [
    ('gap', [str(Path(__file__).resolve()), 'gap'], ROUND / '2026-10-24-sr01-AGATE1-06-files/verify_gap_independent.py'),
    ('h1', [str(ROUND / '2026-10-24-sr01-AGATE1-05-files/verify_h1.py'), '--output', str(OUT / 'h1.json')], ROUND / '2026-10-24-sr01-AGATE1-05-files/verify_h1.py'),
    ('ratio', [str(ROUND / '2026-10-26-sr01-QUARTZ1-04-files/verify_ratio.py')], ROUND / '2026-10-26-sr01-QUARTZ1-04-files/verify_ratio.py'),
]
results = []
for name, args, source in jobs:
    print('Verifying', name, flush=True)
    with (OUT / (name + '.log')).open('x') as stream:
        result = subprocess.run([sys.executable, '-I', '-S', '-u', *args], stdout=stream, stderr=subprocess.STDOUT, timeout=45)
    results.append({'check': name, 'exit_code': result.returncode, 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest()})
    print(results[-1], flush=True)
(Path(__file__).parent / 'verification.json').write_text(json.dumps({'python': sys.version, 'platform': sys.platform, 'checks': results}, indent=2) + '\n')
if any(r['exit_code'] for r in results):
    raise SystemExit(1)
