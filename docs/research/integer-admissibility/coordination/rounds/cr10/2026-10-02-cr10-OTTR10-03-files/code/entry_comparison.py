#!/usr/bin/env python3
"""One-parent finite-entry comparison; no positive zero is assumed."""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource

N, U, Y_CAP = 65, 41, 2047
MAX_CASES, MAX_SYMBOLS, MAX_STEPS = 512, 35000, 100000
MAX_BYTES = 262144
A, B = 3**U, 2**N
D = B-A
FLOORS = [t*(N-U)//U for t in range(U+1)]
PARENT = FLOORS[:-1]+[0]
J0 = [t+FLOORS[t] for t in range(U)]
RHO0 = sum(2**j*3**(U-1-t) for t, j in enumerate(J0))
RHOL = 3**U-2**U


def horizon(num: int) -> tuple[int, int]:
    den = 3*D
    h = max(1, num.bit_length()-den.bit_length())
    if den*2**h < num:
        h += 1
    assert den*2**h >= num and (h == 1 or den*2**(h-1) < num)
    return h, (h*U+N-1)//N


def cell_mass(t: int, height: int) -> int:
    exponent = t+FLOORS[t]-height-2
    assert exponent >= 0
    return 2**exponent*3**(U-1-t)


def main(output: Path) -> None:
    resource.setrlimit(resource.RLIMIT_CPU, (20, 25))
    resource.setrlimit(resource.RLIMIT_AS, (256*1024*1024, 256*1024*1024))
    cap = min(Y_CAP, RHO0//D)
    denominator = 3*D
    new_num = 2*U*B
    new_h, new_k = horizon(new_num)
    records: list[dict] = []
    counters = {'candidates':0, 'physical_symbols':0, 'metered_steps':0,
                'downward_legal':0, 'strict_h_gain':0, 'strict_k_gain':0}
    witness = None
    first_legal = None

    def save(status: str, reason: str) -> None:
        result = {'schema':'OTTR10-entry-comparison-R0-v1', 'status':status,
                  'stop_reason':reason, 'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  'n':N, 'u':U, 'D':str(D), 'rho_mechanical':str(RHO0), 'parent':PARENT,
                  'rho_parent':str(RHOL), 'parent_zero':RHOL%D == 0,
                  'entry_cap':cap, 'next_entry':3+4*counters['candidates'],
                  'new_num':str(new_num), 'denominator':str(denominator),
                  'new_h':new_h, 'new_k':new_k, 'counters':counters,
                  'records':records, 'witness':witness, 'first_downward_legal':first_legal,
                  'omissions':['parent integer closure', 'RR actual survivor population',
                               'same-root source/return multipliers', 'WOLF contiguous-chain incidence',
                               'HL asymptotic zero-parent hypotheses']}
        raw = (json.dumps(result, sort_keys=True, indent=2)+'\n').encode()
        if len(raw)>MAX_BYTES:
            raise RuntimeError('output resource cap; last complete checkpoint retained')
        output.parent.mkdir(parents=True, exist_ok=True)
        tmp=output.with_suffix('.tmp')
        tmp.write_bytes(raw)
        tmp.replace(output)

    assert 0 < N-U < U and D > 1
    for y in range(3,cap+1,4):
        counters['candidates'] += 1
        if counters['candidates'] > MAX_CASES:
            raise RuntimeError('candidate cap')
        states=[y]
        bits=[]
        v=y
        for _ in range(N):
            bit=v&1
            bits.append(bit)
            v=(3*v+1)//2 if bit else v//2
            states.append(v)
            counters['physical_symbols'] += 1
            counters['metered_steps'] += 1
        if counters['physical_symbols']>MAX_SYMBOLS:
            raise RuntimeError('symbol cap')
        record={'source':y,'endpoint':v,'odd_count':sum(bits)}
        counters['metered_steps'] += 1
        if sum(bits)!=U:
            record['verdict']='wrong_odd_count'
        elif not (2<v<y and v%2==1):
            record['verdict']='outside_downward_terminal_scope'
        else:
            positions=[i for i,b in enumerate(bits) if b]
            heights=[J0[t]-positions[t] for t in range(U)]+[0]
            legal=(heights[0]==0 and all(0<=heights[t]<=PARENT[t] for t in range(U+1))
                   and all(heights[t+1]<=heights[t]+FLOORS[t+1]-FLOORS[t] for t in range(U)))
            counters['metered_steps'] += 2*U+2
            if not legal or not any(heights):
                record['verdict']='outside_nonzero_legal_child'
            else:
                counters['downward_legal'] += 1
                rho=sum(2**j*3**(U-1-t) for t,j in enumerate(positions))
                counters['metered_steps'] += U
                assert B*v == A*y+rho and D*y-rho > 0
                V=D*y-rho
                old_num=new_num+6*V
                old_h,old_k=horizon(old_num)
                record.update(verdict='downward_legal_nonfiring',old_h=old_h,old_k=old_k,V=str(V))
                counters['strict_h_gain'] += int(old_h>new_h)
                counters['strict_k_gain'] += int(old_k>new_k)
                sigma=sum(h>0 for h in heights)
                assert U <= (2*new_k+2)*sigma+2*new_k
                # Keep a complete certificate for the first admissible path, and any first horizon gain.
                if first_legal is None or old_k>new_k:
                    removed=[(t,h) for t in range(1,U) for h in range(heights[t]+1,PARENT[t]+1)]
                    mass=sum(cell_mass(t,h) for t,h in removed)
                    counters['metered_steps'] += len(removed)
                    assert 4*mass == rho-RHOL
                    zero_states=[states[positions[t]] for t in range(U) if heights[t]==0]+[v]
                    assert max(zero_states)*denominator < new_num
                    certificate={'source':y,'endpoint':v,'child':heights,'positions':positions,
                                 'states':states,'rho_child':str(rho),'removed_mass':str(mass),
                                 'removed_cells':removed,'zero_states':zero_states,
                                 'sigma':sigma,'V':str(V),'old_num':str(old_num),
                                 'old_h':old_h,'old_k':old_k,'new_h':new_h,'new_k':new_k}
                    if first_legal is None:
                        first_legal=certificate
                    if old_k>new_k:
                        witness=certificate
                        record['verdict']='strict_horizon_gain'
        records.append(record)
        if counters['metered_steps']>MAX_STEPS:
            raise RuntimeError('step cap')
        save('in_progress','fixed entries in increasing order')
        if witness is not None:
            save('complete','first strict horizon-gain witness found; no minimality beyond preceding declared entries')
            break
    else:
        save('complete','declared entry interval exhausted; no strict horizon-gain witness in this interval')
    print(json.dumps(counters,sort_keys=True))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    main(parser.parse_args().output)
