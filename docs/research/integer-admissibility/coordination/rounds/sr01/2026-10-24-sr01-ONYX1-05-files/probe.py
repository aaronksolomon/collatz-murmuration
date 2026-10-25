#!/usr/bin/env python3
"""SR01 ONYX1/05: fixed two-root head cells, not a minimum-carrier census.

Run in a fresh directory. Python standard library only. All outputs are exclusive.
The bounded domain is declared in the repository run.md before execution.
"""
from __future__ import annotations

import hashlib
import json
import platform
import signal
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Any

N, U, HORIZON = 10456, 6597, 64
MINIMUM, CAP = 605, 960407
HEAD = '110110110101101101011'
DEPARTURES = (2, 5, 8, 10, 13, 16, 18)
BRANCHES = ((485,306,24,68028), (1539,971,92,234461),
            (2593,1636,168,416436), (3647,2301,252,616237),
            (4701,2966,344,836618))
OUT = ('cells.json', 'evidence.json', 'summary.json', 'progress.log')


def ceildiv(a: int, b: int) -> int:
    assert b > 0
    return -((-a)//b)


def prefix_info(word: str) -> dict[str, Any]:
    rho, odd = 0, 0
    positions: list[int] = []
    for j, bit in enumerate(word):
        if bit == '1':
            rho = 3*rho + (1 << j)
            odd += 1
            positions.append(j)
        else:
            assert bit == '0'
    length = len(word)
    modulus = 1 << length
    residue = (-rho * pow(pow(3, odd), -1, modulus)) % modulus
    return dict(word=word, length=length, odd=odd, rho=rho,
                positions=positions, modulus=modulus, residue=residue)


def progression(residue: int, modulus: int, d: int, lo: int, hi: int) -> dict[str, Any]:
    """Count, without enumeration, m and m+d both prime to three."""
    if lo > hi:
        return dict(count=0, first=None, last=None)
    total, first, last = 0, None, None
    period = 3*modulus
    for t in range(3):
        a = (residue+t*modulus) % period
        if a % 3 == 0 or (a+d) % 3 == 0:
            continue
        lower = a + period*ceildiv(lo-a, period)
        upper = a + period*((hi-a)//period)
        if lower <= upper:
            total += (upper-lower)//period + 1
            first = lower if first is None else min(first, lower)
            last = upper if last is None else max(last, upper)
    return dict(count=total, first=first, last=last)


def common_progression(a: dict[str, Any], b: dict[str, Any], d: int) -> tuple[int,int] | None:
    ma, mb = a['modulus'], b['modulus']
    if (b['residue'] - d - a['residue']) % min(ma, mb):
        return None
    modulus = max(ma, mb)
    residue = a['residue'] if ma >= mb else (b['residue']-d) % mb
    return residue, modulus


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length()-1


def allowed_pair(jm: int, jc: int, s: int) -> bool:
    return s >= jm+1 if jm == jc else s == min(jm, jc)


class CapFiber:
    """Full-numerator interval of one fixed-count capped formal word fiber."""
    def __init__(self, length: int, weight: int, caps: list[int], p3: list[int]) -> None:
        self.length, self.weight, self.caps, self.p3 = length, weight, caps, p3
        assert len(caps) == weight and caps[0] == 0
        assert all(caps[t] < caps[t+1] for t in range(weight-1))
        assert caps[-1] < length
        self.total = sum(p3[weight-1-t] << pos for t,pos in enumerate(caps))
        # All actual observations use at most64 bits/ones. Longer tails are not visited.
        self.tail = [self.total]
        for t in range(min(HORIZON, weight)):
            self.tail.append(self.tail[-1] - (p3[weight-1-t] << caps[t]))

    def bounds(self, length: int, odd: int, rho: int, positions: list[int]) -> tuple[int,int] | None:
        remaining = self.weight-odd
        if not 0 <= remaining <= self.length-length:
            return None
        if any(p > self.caps[t] for t,p in enumerate(positions)):
            return None
        if remaining and length > self.caps[odd]:
            return None
        past = self.p3[remaining]*rho
        low = past + ((self.p3[remaining] - (1 << remaining)) << length)
        high = past + self.tail[odd]
        assert low <= high
        return low, high


def main() -> None:
    if any(Path(p).exists() for p in OUT):
        raise FileExistsError('Use a fresh output directory; existing evidence is not overwritten.')
    if hasattr(signal, 'alarm'):
        signal.alarm(55)
    started = time.monotonic()
    log = Path('progress.log').open('x', encoding='utf-8')
    def emit(message: str) -> None:
        line = f'{time.monotonic()-started:.6f}s {message}'
        print(line, flush=True)
        log.write(line+'\n'); log.flush()
    p3 = [1]
    for _ in range(U):
        p3.append(3*p3[-1])
    D = (1 << N)-p3[U]
    assert D > 0
    bcaps = [(N*t)//U for t in range(U)]
    global_fiber = CapFiber(N, U, bcaps, p3)
    C = global_fiber.total
    F = prefix_info(HEAD)
    assert F['odd'] == 14 and F['rho'] == 16739677 and F['residue'] == 1989627
    fsmall = [p3[t].bit_length()-1 for t in range(14)]
    assert fsmall == [0,1,3,4,6,7,9,11,12,14,15,17,19,20]
    heads = {j: prefix_info(HEAD[:j]+'1') for j in DEPARTURES}
    alpha = {j: Fraction(1 << j, p3[HEAD[:j].count('1')+1]) for j in DEPARTURES}
    assert min(alpha, key=alpha.get) == 8
    for h in (1,3,5,7,9):
        assert all((N*t+h)//U == fsmall[t] == bcaps[t] for t in range(14))
    for info in heads.values():
        assert info['residue'] % 4 == 3
    term_updates = U
    branch_data = []
    for i,(cut,odd,dcap,mcap) in enumerate(BRANCHES):
        L,V = N-cut,U-odd
        h = U*cut-N*odd
        assert h == 9-2*i
        pcaps = [p3[t].bit_length()-1 for t in range(odd)]
        scaps = [min(bcaps[t], L-V-1+t) for t in range(V)]
        pf = CapFiber(cut, odd, pcaps, p3)
        sf = CapFiber(L, V, scaps, p3)
        term_updates += odd+V
        Dp,Ds = (1 << cut)-p3[odd], (1 << L)-p3[V]
        assert Dp > 0 and Ds > 0
        p_bounds = {j: pf.bounds(heads[j]['length'], heads[j]['odd'], heads[j]['rho'], heads[j]['positions']) for j in DEPARTURES}
        s_bounds = {j: sf.bounds(heads[j]['length'], heads[j]['odd'], heads[j]['rho'], heads[j]['positions']) for j in DEPARTURES}
        assert all(x is not None for x in [*p_bounds.values(),*s_bounds.values()])
        branch_data.append(dict(i=i,cut=cut,odd=odd,L=L,V=V,dcap=dcap,mcap=mcap,
                                pf=pf,sf=sf,Dp=Dp,Ds=Ds,p_bounds=p_bounds,s_bounds=s_bounds))
    assert term_updates == 39582
    emit('Fixed heads, transported caps and39582 weighted cap terms verified')

    gap_records, selected = [], []
    cells_total=compatible=coarse_nonempty=joint_nonempty=whole_loss_active=0
    coarse_population=joint_population=0
    for b in branch_data:
        for d in range(4,b['dcap']+1,4):
            s=v2(d)
            theoretical_pair = {2:(8,2),3:(2,2),4:(2,2),5:(8,5),6:(5,5),7:(5,5),8:(8,16)}[s]
            tjm,tjc=theoretical_pair
            theoretical_loss = p3[U]*alpha[tjc].numerator//alpha[tjc].denominator + ((p3[b['odd']]*alpha[tjm].numerator//alpha[tjm].denominator) << b['L'])
            matrix=[]; viable=[]
            for jm in DEPARTURES:
                for jc in DEPARTURES:
                    cells_total += 1
                    congr = common_progression(heads[jm],heads[jc],d)
                    assert (congr is not None) == allowed_pair(jm,jc,s)
                    if congr is None:
                        matrix.append(None); continue
                    compatible += 1
                    residue,modulus = congr
                    base_hi=min(b['mcap'],CAP-d)
                    coarse=progression(residue,modulus,d,MINIMUM,base_hi)
                    if coarse['count']: coarse_nonempty += 1
                    coarse_population += coarse['count']
                    pl,ph=b['p_bounds'][jm]; sl,sh=b['s_bounds'][jc]
                    lo=max(MINIMUM,ceildiv(pl-(d << b['cut']),b['Dp']),
                           ceildiv(sl+p3[b['V']]*d,b['Ds']))
                    hi=min(base_hi,(ph-(d << b['cut']))//b['Dp'],
                           (sh+p3[b['V']]*d)//b['Ds'])
                    loss_c=p3[U]*alpha[jc].numerator//alpha[jc].denominator
                    loss_m=(p3[b['odd']]*alpha[jm].numerator//alpha[jm].denominator) << b['L']
                    assert loss_c+loss_m >= theoretical_loss
                    cap_pair=(C-loss_c-loss_m)//D-d
                    before=progression(residue,modulus,d,lo,hi)
                    hi=min(hi,cap_pair)
                    joint=progression(residue,modulus,d,lo,hi)
                    if joint['count'] < before['count']: whole_loss_active += 1
                    if joint['count']:
                        joint_nonempty += 1
                        viable.append(dict(jm=jm,jc=jc,loss=loss_c+loss_m,**joint))
                    joint_population += joint['count']
                    matrix.append([coarse['count'],lo,hi,joint['count']])
            gap_records.append(dict(branch=b['i'],gap=d,valuation=s,cells=matrix,
                                    compatible=sum(x is not None for x in matrix),
                                    nonempty=sum(x is not None and x[3]>0 for x in matrix),
                                    population=sum(x[3] for x in matrix if x is not None),
                                    least_loss_attained=bool(viable and min(x['loss'] for x in viable)==theoretical_loss),
                                    theoretical_minimum_head_pair=list(theoretical_pair)))
            if d & (d-1) == 0 and viable:
                best=min(viable,key=lambda x:(x['loss'],x['jm'],x['jc']))
                for m in sorted({best['first'],best['last']}):
                    selected.append(dict(branch=b['i'],cut=b['cut'],gap=d,valuation=s,
                                         jm=best['jm'],jc=best['jc'],m=m,c=m+d,
                                         selection='endpoint of minimum-loss nonempty paired-head cell'))
        emit(f"branch{b['i']}: completed{b['dcap']//4} gap labels")
    assert cells_total == 10780 and len(gap_records) == 220
    assert len(selected) <= 54
    zero_controls=[]
    for j in DEPARTURES:
        hh=heads[j]
        pp=progression(hh['residue'],hh['modulus'],0,MINIMUM,CAP)
        for m in sorted({x for x in (pp['first'],pp['last']) if x is not None}):
            zero_controls.append(dict(branch='zero',cut=0,gap=0,jm=j,jc=j,m=m,c=m,
                                      selection='endpoint of one departure cylinder'))
    starts=sorted({x for rec in selected+zero_controls for x in (rec['m'],rec['c'])})
    assert len(starts) <= 122
    traces={}
    for x0 in starts:
        states=[x0]
        for _ in range(HORIZON):
            x=states[-1]
            states.append((x+(2*x+1)*(x % 2))//2)
        traces[x0]=states
    for rec in selected+zero_controls:
        for root,jdep in ((rec['m'],rec['jm']),(rec['c'],rec['jc'])):
            observed=''.join(str(x%2) for x in traces[root][:-1])
            assert observed.startswith(heads[jdep]['word'])
            assert all(x>=root for x in traces[root][:heads[jdep]['length']+1])
    generated=len(starts)*HORIZON
    assert generated <= 7808
    emit(f'Generated{generated} ordinary transitions for{len(starts)} unique starts; no longer orbit')

    def inspect(rec: dict[str,Any]) -> dict[str,Any]:
        m,c=rec['m'],rec['c']
        xs,ys=traces[m],traces[c]
        pair=rec['branch'] != 'zero'
        b=branch_data[rec['branch']] if pair else None
        first={name:None for name in ('minimum_m','minimum_c','coefficient_m','canonical_c',
                                      'connector','return_suffix','cross_meeting')}
        a=bt=rho_x=rho_y=0
        px=[];py=[]
        for k in range(HORIZON+1):
            if xs[k]<m and first['minimum_m'] is None: first['minimum_m']=dict(k=k,state=xs[k])
            if ys[k]<m and first['minimum_c'] is None: first['minimum_c']=dict(k=k,state=ys[k])
            if k and (1 << k)>p3[a] and first['coefficient_m'] is None:
                first['coefficient_m']=dict(k=k,odd=a)
            if U*k-N*bt>0 and first['canonical_c'] is None:
                first['canonical_c']=dict(k=k,odd=bt,height=U*k-N*bt)
            if pair:
                xbounds=b['pf'].bounds(k,a,rho_x,px)
                ybounds=b['sf'].bounds(k,bt,rho_y,py)
                pval=b['Dp']*m+(rec['gap'] << b['cut'])
                sval=b['Ds']*m-p3[b['V']]*rec['gap']
                for name,bb,value in (('connector',xbounds,pval),('return_suffix',ybounds,sval)):
                    if first[name] is None:
                        if bb is None:
                            first[name]=dict(k=k,reason='formal prefix geometry')
                        elif value<bb[0] or value>bb[1]:
                            first[name]=dict(k=k,reason='lower' if value<bb[0] else 'upper',
                                             observed_odd=a if name=='connector' else bt,
                                             observed_state=xs[k] if name=='connector' else ys[k])
            else:
                bb=global_fiber.bounds(k,a,rho_x,px)
                if first['return_suffix'] is None:
                    if bb is None: first['return_suffix']=dict(k=k,reason='formal prefix geometry')
                    elif D*m<bb[0] or D*m>bb[1]:
                        first['return_suffix']=dict(k=k,reason='lower' if D*m<bb[0] else 'upper',
                                                    observed_odd=a,observed_state=xs[k])
            if k<HORIZON:
                if xs[k] % 2:
                    rho_x=3*rho_x+(1 << k);px.append(k);a+=1
                if ys[k] % 2:
                    rho_y=3*rho_y+(1 << k);py.append(k);bt+=1
        if pair:
            meetings=[(max(aa,bb),aa+bb,aa,bb,value) for aa,value in enumerate(xs)
                      for bb,yvalue in enumerate(ys) if value==yvalue and (rec['cut']+bb-aa) % N]
            if meetings:
                _,_,aa,bb,value=min(meetings)
                first['cross_meeting']=dict(k=max(aa,bb),m_step=aa,c_step=bb,value=value,
                                            phase_difference=(rec['cut']+bb-aa) % N)
        baseline=min((v['k'] for k,v in first.items() if k!='cross_meeting' and v is not None),default=None)
        local=min((first[k]['k'] for k in ('minimum_m','minimum_c','coefficient_m','canonical_c') if first[k]),default=None)
        collision=first['cross_meeting']
        return dict(**rec,first=first,baseline_first=baseline,local_first=local,
                    collision_earlier=bool(collision and (baseline is None or collision['k']<baseline)))

    pair_results=[inspect(r) for r in selected]
    zero_results=[inspect(r) for r in zero_controls]
    summary=dict(status='AUTHOR_CHECKED_CANDIDATE',python=platform.python_version(),
        row=[N,U],head=HEAD,departure_positions=list(DEPARTURES),weighted_cap_terms=term_updates,
        scalar_cells=cells_total,compatible_cells=compatible,coarse_nonempty_cells=coarse_nonempty,
        joint_nonempty_cells=joint_nonempty,coarse_labeled_population=coarse_population,
        joint_labeled_population=joint_population,labels=220,
        surviving_labels=sum(r['nonempty']>0 for r in gap_records),
        labels_attaining_theoretical_pair_loss=sum(r['least_loss_attained'] for r in gap_records),
        excluded_labels=[[r['branch'],r['gap']] for r in gap_records if not r['nonempty']],
        additional_whole_loss_active_cells=whole_loss_active,
        paired_samples=len(pair_results),zero_samples=len(zero_results),unique_starts=len(starts),
        generated_transitions=generated,horizon=HORIZON,
        pair_survivors_64=[{k:r[k] for k in ('branch','gap','m','c')} for r in pair_results if r['baseline_first'] is None and r['first']['cross_meeting'] is None],
        zero_survivors_64=[r['m'] for r in zero_results if r['baseline_first'] is None],
        collision_gains=[{k:r[k] for k in ('branch','gap','m','c','first')} for r in pair_results if r['collision_earlier']],
        interval_gains=[{k:r[k] for k in ('branch','gap','m','c','local_first','baseline_first','first')} for r in pair_results if r['baseline_first'] is not None and (r['local_first'] is None or r['baseline_first']<r['local_first'])],
        latest_pair_rejection=max((min([v['k'] for v in r['first'].values() if v is not None]) for r in pair_results),default=None),
        latest_zero_rejection=max((r['baseline_first'] for r in zero_results if r['baseline_first'] is not None),default=None),
        no_full_carrier_iteration=True,no_rational_trajectory=True,independent_noncoauthor_review=False,
        elapsed_seconds=time.monotonic()-started)
    evidence=dict(heads={str(j):dict(**heads[j],alpha=[alpha[j].numerator,alpha[j].denominator]) for j in DEPARTURES},
                  branches=[list(x) for x in BRANCHES],pairs=pair_results,zero_controls=zero_results,
                  traces={str(k):v for k,v in traces.items()},summary=summary)
    for name,obj in (('cells.json',gap_records),('evidence.json',evidence)):
        with Path(name).open('x',encoding='utf-8') as f: json.dump(obj,f,separators=(',',':'));f.write('\n')
    summary['sha256']={name:hashlib.sha256(Path(name).read_bytes()).hexdigest() for name in ('probe.py','cells.json','evidence.json')}
    with Path('summary.json').open('x',encoding='utf-8') as f: json.dump(summary,f,indent=2);f.write('\n')
    size=sum(Path(name).stat().st_size for name in OUT)
    assert size <= 2*1024*1024, size
    emit(f"COMPLETE labels{summary['surviving_labels']}/220; paired samples{len(pair_results)}; collision gains{len(summary['collision_gains'])}; interval gains{len(summary['interval_gains'])}; output bytes{size}")
    log.close()
    if hasattr(signal,'alarm'): signal.alarm(0)
    print(json.dumps({k:v for k,v in summary.items() if k not in ('collision_gains','interval_gains')},indent=2),flush=True)


if __name__ == '__main__':
    main()
