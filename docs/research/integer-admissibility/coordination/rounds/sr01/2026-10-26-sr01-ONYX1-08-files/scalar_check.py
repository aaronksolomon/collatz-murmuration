#!/usr/bin/env python3
"""Exact ONYX O8.3 algebra and noncoauthor scalar check of AGATE R07.
Reads only the accepted terminal leaf set; does not reconstruct its cover.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
import gzip
import hashlib
import json
from pathlib import Path
import resource
import signal
import sys
import time

LEAF_HASH = '5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'
OPS = 0

def tick(n=1):
    global OPS
    OPS += n
    assert OPS <= 5000

def frac(q):
    return [q.numerator, q.denominator]

def add(p, q):
    tick(2)
    return p[0]+q[0], p[1]+q[1]

def sub(p, q):
    tick(2)
    return p[0]-q[0], p[1]-q[1]

def evaluate(p, x):
    tick(2)
    return p[0]+x*p[1]

def guard(qnum, qden, rnum, rden, maximum, high):
    tick(6)
    return qnum*rden < qden*rnum and qnum*maximum < qden*high

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--inputs',type=Path,required=True); ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args(); started=time.monotonic(); signal.alarm(30)
    resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2)); args.out.mkdir(exist_ok=False)
    alpha,A,B,C=F(256,2187),F(4,27),F(20,81),F(4,9)
    heads={7:'11101',15:'11110',27:'11011',31:'11111'}
    raw_loss={}
    for r,w in heads.items():
        positions=[j for j,b in enumerate(w) if b=='1']
        raw_loss[r]=sum((F((1<<((3**t).bit_length()-1))-(1<<p),3**(t+1)) for t,p in enumerate(positions)),F())
        tick(10*len(positions))
    assert raw_loss=={7:A,15:B,27:F(0),31:C}
    loss={r:max(v,alpha) for r,v in raw_loss.items()}
    K={4:(C,alpha),8:(B,A),12:(A,alpha),16:(C,B),20:(alpha,A),24:(A,B)}
    old={4:(A,alpha),8:(A,A),12:(A,alpha),16:(A,A),20:(A,alpha),24:(A,A)}
    gains={4:(F(8,27),F(0)),8:(F(8,81),F(0)),12:(F(0),F(0)),16:(F(8,27),F(8,81)),20:(-F(68,2187),F(68,2187)),24:(F(0),F(8,81))}
    rows=[]
    for d, chosen in K.items():
        options=[]
        for r in heads:
            rp=(r+d)%32
            if rp not in heads: continue
            candidate=(loss[rp],loss[r])
            diff=sub(candidate,chosen)
            assert evaluate(diff,F(1))>=0 and evaluate(diff,F(2))>=0
            options.append(dict(ordered_residues=[r,rp],cost=[frac(v) for v in candidate]))
        gain=sub(chosen,old[d]); assert gain==gains[d]
        assert evaluate(gain,F(1))>=0 and evaluate(gain,F(2))>=0
        if d!=12: assert evaluate(gain,F(3,2))>0
        rows.append(dict(gap=d,chosen=[frac(v) for v in chosen],options=options,gain=[frac(v) for v in gain]))
    raw=gzip.decompress((args.inputs/'expansion-leaves.jsonl.gz').read_bytes())
    assert hashlib.sha256(raw).hexdigest()==LEAF_HASH
    leaves=[json.loads(line) for line in raw.splitlines()]
    survivors=[]
    for leaf in leaves:
        tick()
        if leaf['action']=='survive': survivors.append(leaf['x'])
    survivors.sort(); assert len(survivors)==len(set(survivors))==70
    adjacent=[]
    for a,b in zip(survivors,survivors[1:]):
        tick(4); adjacent.append((F(b,a),a,b))
    ratio,lower,upper=min(adjacent)
    assert (ratio,lower,upper)==(F(40703,40655),40655,40703)
    maximum=max(survivors); assert maximum==67583
    qnum,qden=1<<485,3**306
    assert guard(qnum,qden,ratio.numerator,ratio.denominator,maximum,68052)
    assert not guard(qnum,qden,1,1,maximum,68052)
    assert not guard(qnum,qden,ratio.numerator,ratio.denominator,maximum,maximum)
    peer=dict(status='PASS_NONCOAUTHOR_R07_SCALARS',reviewed_author='AGATE1',verifier_author='ONYX1',
              reviewed_blob='555b0ff9686462d088623411232f59f6f14200ac',survivors=70,adjacent_ratios_checked=69,
              minimum_ratio=frac(ratio),attaining_pair=[lower,upper],maximum=maximum,
              Q_numerator=qnum,Q_denominator=qden,Q_less_than_ratio=True,Q_maximum_less_than_68052=True,
              wrong_ratio_rejected=True,wrong_top_guard_rejected=True,
              mathematical_scope='Proper-first-hit low-minimum sector only; same-cycle proof reviewed separately.',
              prior_source_disclosure='ONYX authored the old set and decomposition; their independent AGATE/QUARTZ reviews are reused, not self-certified here.')
    result=dict(status='PASS_SMALL_EXACT_CHECKS',local_loss_raw={r:frac(v) for r,v in raw_loss.items()},gap_bounds=rows,
                author_verification_of_own_O8_3=True,peer_R07=peer,new_native_edges=0,new_prefix_nodes=0,
                input_leaf_sha256=LEAF_HASH,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                counted_actions=OPS,combined_Phase_A_and_B_actions=936956+OPS,
                elapsed_seconds=time.monotonic()-started,peak_resident_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                python=sys.version)
    assert result['combined_Phase_A_and_B_actions']<1000000 and result['peak_resident_kib']<262144
    with (args.out/'scalar-receipt.json').open('x') as f: json.dump(result,f,indent=2,sort_keys=True); f.write('\n')
    assert (args.out/'scalar-receipt.json').stat().st_size<128*1024
    print(json.dumps(result,indent=2,sort_keys=True)); signal.alarm(0)
if __name__=='__main__': main()
