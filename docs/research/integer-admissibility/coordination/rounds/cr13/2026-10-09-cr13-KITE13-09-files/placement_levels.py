"""KITE13/09: separately test all three true TRA low-height factor-injection gates.
Same seed and sample scope as placement_probe.py. No independent root search.
"""
from placement_probe import ROWS,SEED,count_tails,sample,depth,residue
from random import Random
import json

def main():
    rng=Random(SEED)
    out=[]
    for u,n,limit in ROWS:
        k=n-u
        q=[t*k//u for t in range(u+1)]
        c=[q[t+1]-q[t] for t in range(u)]
        D=2**n-3**u
        mech=sum((1<<(t+q[t]))*3**(u-1-t) for t in range(u))
        depths={h:depth(1<<(h+1),mech,D)[0] for h in range(3)}
        r,mod=depth(4,mech,D)
        tails=count_tails(c)
        max_pass=0
        packet_pass=0
        rejected=0
        survived=0
        h0_fail=h1_fail=0
        first_max_only=None
        first_packet_reject=None
        first_survivor=None
        for trial in range(limit):
            H=sample(c,tails,rng)
            b=[c[t]+H[t]-H[t+1] for t in range(u)]
            word=''.join(map(str,b))
            def key(t,s):
                return ''.join(word[(t-s+j)%u] for j in range(s))
            if len({key(t,depths[2]) for t in range(u)})!=u:
                continue
            max_pass+=1
            failed=[]
            for h in (0,1):
                phases=[t for t in range(u) if H[t]<=h]
                if len({key(t,depths[h]) for t in phases})!=len(phases):
                    failed.append(h)
            if failed:
                h0_fail+=int(0 in failed)
                h1_fail+=int(1 in failed)
                if first_max_only is None:
                    first_max_only=dict(trial=trial,word=word,fails_heights=failed)
                continue
            packet_pass+=1
            e=[z+1 for z in b]
            bad=[]
            for t in range(u):
                if H[t]>1: continue
                rem=residue(t,e,r,mod)
                least=rem if rem else mod
                if least*D >= (1<<(H[t]+1))*mech:
                    bad.append([t,H[t],least,(1<<(H[t]+1))*mech,D])
            if bad:
                rejected+=1
                if first_packet_reject is None:
                    first_packet_reject=dict(trial=trial,word=word,
                        height=max(H),low_phase_counts={
                            str(h):sum(H[t]<=h for t in range(u)) for h in (0,1,2)},
                        violating_phases=len(bad),first_bad=bad[0])
            else:
                survived+=1
                if first_survivor is None:
                    first_survivor=dict(trial=trial,word=word,height=max(H))
        out.append(dict(u=u,n=n,depths=depths,ternary_r=r,
            total_draws=limit,max_depth_factor_distinct=max_pass,
            h0_failed_among_max=h0_fail,h1_failed_among_max=h1_fail,
            fully_qualified_R4_packet=packet_pass,
            qualified_rejected_by_residue=rejected,
            qualified_surviving_residue=survived,
            first_max_only=first_max_only,
            first_packet_rejection=first_packet_reject,
            first_survivor=first_survivor))
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
