#!/usr/bin/env python3
"""Restore the exact original evidence bytes from a lossless formula encoding.

This reconstitutes repeated integer fields; it does not run the experiment.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path


def restore(source: Path, destination: Path) -> None:
    if source.stat().st_size > 262144:
        raise ValueError('packed evidence exceeds the declared byte cap')
    packed = json.loads(source.read_text(encoding='utf-8'))
    if packed['encoding'] != 'OTTR10-SC-formula-pack-v1':
        raise ValueError('unsupported encoding')
    data = copy.deepcopy(packed['payload'])
    for record in data['records']:
        result = record['result']
        names = result.pop('_derived_fields', [])
        if not names:
            continue
        n, u = result['n'], result['u']
        if type(n) is not int or type(u) is not int or not 0 < u < n <= 10000:
            raise ValueError('invalid reconstruction row')
        a, b = 3**u, 1 << n
        d = b-a
        v = int(result.get('V', '0'))
        fields = {'A': str(a), 'D': str(d),
                  'envelope_num': str(2*u*b+6*v), 'envelope_den': str(3*d)}
        for name in names:
            if name not in fields or name in result:
                raise ValueError('invalid derived field')
            result[name] = fields[name]
    raw = (json.dumps(data, sort_keys=True, indent=2)+'\n').encode('utf-8')
    digest = hashlib.sha256(raw).hexdigest()
    if len(raw) != packed['original_bytes'] or digest != packed['original_sha256']:
        raise ValueError('restored bytes do not match the original evidence hash')
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    print(json.dumps({'restored_bytes': len(raw), 'sha256': digest}, sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    restore(args.source, args.destination)
