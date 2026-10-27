#!/usr/bin/env python3
"""QUARTZ1's independent bounded replay of two published AGATE1/06 controls.
No trajectory exploration: each transition is checked against a printed path.
Run without -O. Standard library only; exact integers throughout.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

N, U, CAP = 10456, 6597, 960407
SOURCE_BLOB = '13878725464f30049ee449fa28a1b462bd232581'
DATA = [
 (623771, '110111101010110110111001100', 370505455,
  [623771,935657,1403486,701743,1052615,1578923,2368385,3552578,
   1776289,2664434,1332217,1998326,999163,1498745,2248118,1124059,
   1686089,2529134,1264567,1896851,2845277,4267916,2133958,1066979,
   1600469,2400704,1200352,600176], (1627,959223), 36506935),
 (713467, '110110111010111001111010010', 407024591,
  [713467,1070201,1605302,802651,1203977,1805966,902983,1354475,
   2031713,3047570,1523785,2285678,1142839,1714259,2571389,3857084,
   1928542,964271,1446407,2169611,3254417,4881626,2440813,3661220,
   1830610,915305,1372958,686479], (1779,959375), 40098583)
]

def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)

def numerator(bits: str) -> int:
    # Direct weighted sum, not the producer's iterative affine update.
    positions = [i for i, bit in enumerate(bits) if bit == '1']
    count = len(positions)
    return sum((1 << position) * pow(3, count - 1 - t)
               for t, position in enumerate(positions))

def digest_int(value: int) -> str:
    return hashlib.sha256(value.to_bytes((value.bit_length()+7)//8, 'big')).hexdigest()

def main() -> dict:
    started = time.monotonic()
    require(sys.flags.optimize == 0, 'Optimized Python is disallowed')
    powers = [1]
    for _ in range(U):
        powers.append(3*powers[-1])
    D = (1 << N) - powers[U]
    require(D > 0 and powers[U] > (1 << (N-1)), 'Target row first-hit length')
    caps = {
        'minimum_deadline': [N-powers[U-t].bit_length() for t in range(U)],
        'canonical_conditional': [N*t//U for t in range(U)],
        'first_hit': [powers[t].bit_length()-1 for t in range(U)],
    }
    tails = {}
    for name, c in caps.items():
        require(c[0] == 0 and all(c[t] < c[t+1] for t in range(U-1)), name)
        vals = [0]*(U+1)
        for t in range(U-1,-1,-1):
            vals[t] = vals[t+1]+(powers[U-1-t] << c[t])
        tails[name] = vals
    out = []
    evaluations = 0
    for root, bits, expected_P, path, expected_floors, expected_P21 in DATA:
        require(len(bits)==27 and len(path)==28 and path[0]==root, 'Input dimensions')
        for j, bit in enumerate(bits):
            b = int(bit)
            require(path[j] % 2 == b, f'{root}: source bit {j}')
            require(2*path[j+1] == (1+2*b)*path[j]+b, f'{root}: saved edge {j}')
        a = bits.count('1')
        P = numerator(bits)
        require(a==17 and P==expected_P, f'{root}: full affine numerator')
        require(((powers[a]*root+P) >> 27)==path[-1], 'Affine endpoint')
        modulus = 1 << 27
        address = (-pow(powers[a],-1,modulus)*P) % modulus
        require(address==root, 'Native cylinder address')
        gap = modulus-powers[a]
        require(gap==5077565 and root*gap>P, 'Whole-cylinder strict descent threshold')
        require(P//gap in (72,80), 'Threshold floor')
        for j in range(1,27):
            require(powers[bits[:j].count('1')] > (1 << j), f'{root}: proper expansion {j}')
        require(all(x>root for x in path[1:27]) and path[27]<root, 'First strict descent')
        P20 = numerator(bits[:20]); a20=bits[:20].count('1')
        residue20 = (-pow(powers[a20],-1,1<<20)*P20) % (1<<20)
        require(residue20==root and CAP < (1<<20), 'Unique bounded 20-bit entrance')
        all_hulls = {}
        for name, c in caps.items():
            records=[]
            for j in range(28):
                evaluations += 1
                head=bits[:j]
                positions=[i for i,b in enumerate(head) if b=='1']
                count=len(positions); v=U-count; r=N-j
                legal=(0<=v<=r and all(p<=c[t] for t,p in enumerate(positions))
                       and (v==0 or j<=c[count]))
                if not legal:
                    records.append({'boundary':j,'pass':False,'reason':'prefix_guard'})
                    continue
                headP=numerator(head)
                low=(powers[v]*headP)+((powers[v]-(1<<v))<<j)
                high=(powers[v]*headP)+tails[name][count]
                target=D*root
                passed=low<=target<=high
                records.append({'boundary':j,'pass':passed,'reason':'within_hull' if passed else 'interval_miss'})
                if name=='first_hit' and j==21:
                    require(count==15 and headP==expected_P21, 'Boundary21 affine data')
                    require(low < target < high, 'Strict convex inclusion')
                    require((low//D,high//D)==expected_floors, 'Boundary21 rational floors')
                    record21={'odd_count':count,'state':path[j],'prefix_numerator':headP,
                              'floor_lower':low//D,'floor_upper':high//D,
                              'strict_inclusion':True,'lower_numerator_sha256':digest_int(low),
                              'upper_numerator_sha256':digest_int(high)}
            require(all(x['pass'] for x in records[:27]) and not records[27]['pass'],
                    f'{root}: first {name} rejection')
            all_hulls[name]={'first_rejection':27,'reason':records[27]['reason'],
                             'passes_boundaries':list(range(27))}
        out.append({'root':root,'word':bits,'saved_path':path,'odd_count':a,
                    'affine_numerator':P,'address_mod_2pow27':address,
                    'descent_threshold_floor':P//gap,'first_descent_boundary':27,
                    'unique_bounded_20bit_address':residue20,'boundary21':record21,
                    'hulls':all_hulls})
    require(evaluations==168,'Bounded evaluation count')
    return {'status':'PASS_NONCOAUTHOR_N4_N5_SCALARS','source_blob':SOURCE_BLOB,
            'row':[N,U],'new_roots':0,'unknown_native_edges':0,'saved_transitions_checked':54,
            'proper_expansion_checks':52,'fixed_cap_terms':3*U,'guarded_hull_evaluations':evaluations,
            'full_P20_provenance_or_counts_reviewed':False,'E64_reconstructed':False,
            'roots':out,'python_version':sys.version.split()[0],
            'elapsed_seconds':round(time.monotonic()-started,6),
            'max_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'input_sha256':hashlib.sha256(json.dumps(DATA,separators=(',',':')).encode()).hexdigest()}

if __name__=='__main__':
    try:
        result=main()
    except Exception as exc:
        print(json.dumps({'status':'FAIL','error':str(exc)},indent=2))
        raise
    print(json.dumps(result,indent=2,sort_keys=True))
