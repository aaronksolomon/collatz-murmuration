"""Prepare deterministic unlicensed seed stratum manifest; NO odd iterates."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

from independent_replay import ROOT_LO, ROOT_HI, S129_J, valuation2


DOMAIN = b'FR04-BIRCH04-31-UNLICENSED-UNIFORM-v1'


def declared_seeds() -> list[dict[str, object]]:
    """32 pseudouniform odd roots and two in each necessary S129 bit class."""
    band = ROOT_HI - ROOT_LO
    n_odd = (band + 1) // 2
    rejection_limit = ((1 << 256) // n_odd) * n_odd
    seeds: list[dict[str, object]] = []
    for i in range(32):
        counter = 0
        while True:
            k = int.from_bytes(hashlib.sha256(
                DOMAIN + i.to_bytes(4,'big') + counter.to_bytes(4,'big')
            ).digest(), 'big')
            if k < rejection_limit:
                break
            counter += 1
        x = ROOT_LO + 2 * (k % n_odd)
        seeds.append({'ordinal':i, 'seed_id':f'U{i:02}',
                      'stratum':'uniform_odd_numeric_band_UNLICENSED', 'root':str(x)})
    for i, code in enumerate(sorted(S129_J)):
        for r in range(2):
            modulus=1<<(code+1)
            residue=((1<<code)-1568693)*pow(7153,-1,modulus)%modulus
            target=ROOT_LO+(band*((2*i+r)+1)//33)
            x=residue+modulus*((target-residue+modulus-1)//modulus)
            if not (ROOT_LO <= x < ROOT_HI and x % 2 == 1):
                raise ValueError('invalid stratum root')
            if valuation2(7153*x+1568693) != code:
                raise ValueError('head-necessary bit failed')
            seeds.append({'ordinal':32+2*i+r,'seed_id':f'H{code:02}-{r}',
                          'stratum':'forced_S129_first_shift_bit_UNLICENSED',
                          'root':str(x),'necessary_first_shift_bit':code})
    if len(seeds)!=64 or len({s['root'] for s in seeds})!=64:
        raise ValueError('seed manifest duplicates/missing')
    return seeds


def write_manifest(csv_path: Path, json_path: Path) -> None:
    seeds=declared_seeds()
    with csv_path.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['ordinal','seed_id','stratum','root','necessary_shift_bit'])
        for s in seeds:
            w.writerow([s['ordinal'],s['seed_id'],s['stratum'],s['root'],
                        s.get('necessary_first_shift_bit','')])
    manifest={
      'schema':'fr04_odd_probe_seeds_v1',
      'license_state':'UNLICENSED_DEVELOPMENT_ONLY',
      'runtime_execution':'BLOCKED_UNTIL_CODEX_APPROVES_SEPARATE_LICENSE_MANIFEST_OR_EXPLICIT_UNLICENSED_CONTROL',
      'selection_seed':'sha256:FR04-BIRCH04-31-UNLICENSED-UNIFORM-v1',
      'uniform_selection':'SHA256(counter4+trial4), rejection before mod N, x=LO+2*(k mod N)',
      'selected_selection':'two roots per necessary S129 bit; not a licensed head',
      'row_u':137528045312,'row_z':80448749305,
      'root_lower_inclusive':str(ROOT_LO),'root_upper_exclusive':str(ROOT_HI),
      'seed_count':64,
      'caps':{'workers':1,'attempted_seeds':64,'odd_steps_per_seed':1024,
              'total_odd_steps':65536,'bit_length_per_state':512,
              'wall_seconds':300,'flush_every_observed_steps':32},
      'seeds':seeds
    }
    json_path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description='Prepare explicit unlicensed FR04 development-control roots')
    parser.add_argument('--out-roots',type=Path,default=Path('pilot_seed_roots.csv'))
    parser.add_argument('--out-json',type=Path,default=Path('seed_manifest.json'))
    args=parser.parse_args()
    write_manifest(args.out_roots,args.out_json)
