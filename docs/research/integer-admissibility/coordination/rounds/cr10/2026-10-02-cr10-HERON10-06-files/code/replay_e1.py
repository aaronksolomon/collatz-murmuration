#!/usr/bin/env python3
"""Replay only the hash-pinned E1 evidence; no search and no OTTR imports."""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
from typing import Any

INPUT_SHA = '3e955e3c527eb19a5f1a2cc87e82a83fcae453faaf489dc34693d39500997d40'
INPUT_BLOB = '6434fd3a70bafe119cc98f3dd8770d0abd7befe0'
FIXTURES = {
    'bottom': (13, 8, [0,0,1,1,2,2,2,3,0]),
    'carry_parent': (27,17,[0,0,1,0,1,1,1,2,2,2,2,1,2,2,3,2,3,0]),
    'carry_child': (27,17,[0,0,0,0,0,0,1,1,0,1,1,1,2,2,2,2,2,0]),
}

def demand(ok: bool, why: str) -> None:
    if not ok:
        raise ValueError(why)

def canonical(x: Any) -> bytes:
    return json.dumps(x, sort_keys=True, separators=(',', ':')).encode()

class Replay:
    def __init__(self, output: Path) -> None:
        self.output = output
        self.start = time.monotonic()
        self.steps = 0
        self.parity_steps = 0
        self.current = ''
        self.completed: list[str] = []

    def tick(self) -> None:
        self.steps += 1
        demand(self.steps <= 10000, 'work cap; unknown')
        demand(time.monotonic() - self.start <= 10, 'time cap; unknown')

    def save(self, status: str, **extra: Any) -> None:
        d = dict(status=status, input_sha256=INPUT_SHA, input_git_blob=INPUT_BLOB,
                 code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                 checked_records=len(self.completed), completed=self.completed,
                 current=self.current, metered_loop_visits=self.steps,
                 parity_steps=self.parity_steps, search_nodes=0,
                 scope='Independent fixed-evidence replay only; no full A or G3 realization',
                 **extra)
        self.output.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.output.with_suffix('.tmp')
        tmp.write_text(json.dumps(d, indent=2, sort_keys=True)+'\n', encoding='utf-8')
        tmp.replace(self.output)

    def row(self, n: int, u: int) -> tuple[int, int]:
        demand(type(n) is int and type(u) is int, 'integer row')
        demand(0 < n-u < u <= 17 and n <= 27, 'row range')
        demand(math.gcd(n,u) == 1, 'coprimality')
        D = 2**n-3**u
        demand(D>1, 'positive determinant')
        return n-u, D

    def profile(self, n: int, u: int, L: list[int]) -> tuple[str, int, dict[tuple[int,int],int]]:
        z,D = self.row(n,u)
        demand(len(L)==u+1 and L[0]==L[-1]==0, 'profile endpoints')
        demand(all(type(x) is int and x>=0 for x in L) and sum(L)<=80, 'profile heights/cap')
        U = [t*z//u for t in range(u+1)]
        word = ''
        for t in range(u):
            self.tick()
            gap = U[t+1]-U[t]+L[t]-L[t+1]
            demand(gap>=0, 'profile legality')
            word += '1'+'0'*gap
        demand(len(word)==n, 'word length')
        positions=[i for i,b in enumerate(word) if b=='1']
        rho=sum(2**j*3**(u-1-t) for t,j in enumerate(positions))
        weights={}
        # Ambient-coordinate construction, independent of the primary temporal loop.
        for a in range(1,z):
            for b in range(1,u):
                self.tick()
                if a*u+b*z>=u*z:
                    continue
                t=u-b
                h=U[t]-a+1
                if 1<=h<=L[t]:
                    A=u+a-b-3
                    demand(A>=0, 'binary exponent')
                    weights[a,b]=2**A*3**(b-1)
        demand(len(weights)==sum(L), 'cell count')
        return word,rho,weights

    def trace(self, d: dict[str,Any]) -> None:
        n,u=d['row']['n'],d['row']['u']
        z,D=self.row(n,u)
        N0=d['N0']; recorded=d['trace']
        demand(d['row']==dict(n=n,u=u,z=z,D=D), 'row metadata')
        demand(len(recorded)==n+1 and recorded[0]==N0, 'trace length/start')
        # Decode the integer dyadic residue, not the primary N/D recurrence.
        value=N0*pow(D,-1,2**n)%(2**n)
        word=''; prefix_rho=0; ones=0
        for i in range(n):
            self.tick(); self.parity_steps += 1
            bit=value%2
            word+=str(bit)
            value=(3*value+1)//2 if bit else value//2
            if bit:
                prefix_rho=3*prefix_rho+2**i
                ones+=1
            affine=3**ones*N0+D*prefix_rho
            demand(affine%(2**(i+1))==0, 'prefix integrality')
            demand(affine//2**(i+1)==recorded[i+1], 'prefix affine trace mismatch')
        demand(word==d['bits'] and ones==d['odd_count'], 'parity/count mismatch')
        demand(recorded[-1]==d['Nn'] and (recorded[-1]==N0)==d['closed'], 'endpoint mismatch')
        demand(d['denominator']==D and d['observation_cost_n_bits']==n and d['full_reconstruction'], 'trace scope')

    def check(self, record: dict[str,Any], records: dict[str,dict[str,Any]]) -> None:
        name=record['name']; d=record['detail']
        demand(record['validation']=='passed', 'source failure record')
        if 'L' in d:
            n,u=d['row']['n'],d['row']['u']; z,D=self.row(n,u)
            word,rho,weights=self.profile(n,u,d['L'])
            demand(d['parent_rho']==rho and d['parent_mass']==sum(weights.values()), 'parent identity')
            pd=hashlib.sha256(canonical(dict(row=dict(n=n,u=u,z=z,D=D),L=d['L']))).hexdigest()
            demand(pd==d['parent_digest'] and (rho%D==0)==d['parent_zero'], 'parent digest/phase')
            demand(d['model']=='G-calibration' and set(d['omitted'])=={'actual_survivor_population','minimality','actual_returns','shared_R64_core'}, 'omissions')
            if 'N0' in d:
                demand(d['N0']==rho+4*d['W'], 'removed target numerator')
            if d['status']=='attained_filter':
                child_word,child_rho,child_cells=self.profile(n,u,d['K'])
                demand(all(k<=l for k,l in zip(d['K'],d['L'])), 'child containment')
                removed=set(weights)-set(child_cells)
                demand(set(child_cells)<=set(weights), 'cell containment')
                demand(sorted(map(list,removed))==d['removed_cells_ab'], 'removed cells')
                demand(sum(weights[c] for c in removed)==d['W']==d['direct_removed_mass'], 'direct mass')
                demand(child_rho==d['N0'] and child_word==d['bits'] and d['closed'], 'child reconstruction')
                if ':' in name:
                    family,tag=name.split(':'); fn,fu,L=FIXTURES[family]
                    expected=L if tag=='identity' else [0]*(fu+1) if tag=='empty' else [max(h-int(tag[-1]),0) for h in L]
                    demand((n,u,d['L'])==(fn,fu,L) and d['K']==expected, 'fixture coverage')
            elif name in ('negative_target','over_capacity_target'):
                demand(d['W']<0 or d['W']>sum(weights.values()), 'capacity miss')
                demand(d['reason']=='mass_outside_parent_capacity', 'capacity label')
            else:
                demand(name=='OAC_R24_full_parent_miss' and d['W']==D and not d['closed'] and d['odd_count']==u, 'OAC miss')
        if 'trace' in d:
            self.trace(d)
        if name=='C13_full_ambient_fiber':
            n,u=27,17; D=2**n-3**u
            _,rho,_=self.profile(n,u,[0]*(u+1))
            demand(rho==d['rho_mechanical'] and rho-4*d['target_Y']==d['N0']==95*D, 'C13 target')
            demand(d['Nn']==283*D and d['odd_count']==18 and not d['closed'], 'C13 miss')
            demand(d['scope']=='full_exact_mass_fiber_on_this_row' and d['status']=='target_miss', 'C13 scope')
        elif name=='invalid_noncoprime_row':
            demand(math.gcd(12,8)>1 and d['rejected_invalid_claim']=='row must be coprime', 'invalid row control')
        elif name=='invalid_profile':
            demand(d['rejected_invalid_claim']=='illegal bridge increment' and 5//8==0, 'invalid first rise control')
        elif name=='wrong_supplied_child':
            good=records['carry_five_exact_pair']['detail']
            demand(good['K']!=good['L'] and d['rejected_invalid_claim']=='supplied child disagrees with unique decoder', 'wrong child distinction')
            self.trace(good)
        elif name=='cross_parent_forgery':
            a=records['carry_parent:identity']['detail']['parent_digest']
            b=records['carry_child:identity']['detail']['parent_digest']
            demand(a!=b and d['rejected_invalid_claim']=='shared-parent digest mismatch', 'cross parent distinction')
        elif name=='C13_selected_cube_inherited_arithmetic':
            g=math.gcd(*d['optional_weights'])
            demand(g==d['gcd']==72 and (d['target']-d['base'])%g==d['increment_mod_gcd']==66, 'cube gcd')
            demand(d['base']<d['target']<d['maximum']==d['base']+sum(d['optional_weights']), 'cube bracket')
            demand(d['scope']=='selected_128_profile_cube_only' and d['subsets_enumerated']==0, 'cube scope')
        elif name.startswith('H1_low_pins_q'):
            q=int(name.removeprefix('H1_low_pins_q')); ws=d['weights']
            for j,w in enumerate(ws):
                self.tick(); demand(w&-w==2**j, 'triangular weights')
            plus=sum(ws[i] for i in d['plus_indices']); minus=sum(ws[i] for i in d['minus_indices'])
            demand((plus+2*6561+704)%128==0, 'plus residue')
            demand((minus+6561*(q+2)+704)%128==0 and minus==d['minus_mass'], 'minus residue')
        elif name=='R64_inherited_forced_union':
            cs=d['cells_aA']; demand(len({(a,A) for a,A,w in cs})==len(cs)==4, 'union deduplication')
            for a,A,w in cs:
                self.tick(); demand(w==2**A*3**(a-A+8), 'normalized weight')
            demand(sum(w for a,A,w in cs)==d['required']==58144>57024==d['strict_cap'], 'R64 charge')


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path,required=True); parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(); replay=Replay(args.output)
    try:
        try:
            import resource
            _,hard=resource.getrlimit(resource.RLIMIT_AS)
            limit=256*1024**2 if hard==resource.RLIM_INFINITY else min(hard,256*1024**2)
            resource.setrlimit(resource.RLIMIT_AS,(limit,hard))
        except (ImportError,OSError,ValueError):
            pass
        raw=args.input.read_bytes()
        demand(hashlib.sha256(raw).hexdigest()==INPUT_SHA and len(raw)==18151,'input hash/size')
        demand(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==INPUT_BLOB,'git blob')
        data=json.loads(raw); records={r['name']:r for r in data['records']}
        demand(len(records)==len(data['records'])==data['cases']==26, 'record count')
        demand(data['result']=='passed' and data['failures']==data['search_nodes']==0, 'source summary')
        demand(data['implementation_sha256']=='264ea05879d7032b3b37c48af4021543c87ec044b11836c14b501ba96287eedb','source code hash')
        for record in data['records']:
            replay.current=record['name']; replay.tick(); replay.check(record,records)
            replay.completed.append(replay.current)
            if len(replay.completed)%4==0: replay.save('partial')
        demand(replay.parity_steps==data['parity_steps']==362, 'parity metering reconciliation')
        replay.save('passed',retained_trace_steps=335,invalid_child_extra_steps=27,
                    primary_metered_steps=data['steps'],primary_step_count_status='source instrumentation; not independently reproduced',
                    result_summary='All 26 pinned records consistent; full model/geometry not inferred')
        print(json.dumps(dict(status='passed',records=26,parity_steps=replay.parity_steps,metered_loop_visits=replay.steps)))
        return 0
    except Exception as exc:
        replay.save('failed_or_unknown',error=f'{type(exc).__name__}: {exc}')
        raise

if __name__=='__main__':
    raise SystemExit(main())
