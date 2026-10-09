#!/usr/bin/env python3
"""SPRUCE03 / 08-files: preregistered exact source-first lower-length ARR test.

Original genuine ARR necessary reset predicates, 36<=ell<=50, Q<=2.
See run.md BEFORE executing. A residue candidate is NOT a canonical
root/head/selected witness or a cycle. No network/non-standard packages.
"""
from itertools import combinations_with_replacement
import sys

U_BOUND=(1<<85)+(1<<45)
STATE_FLOOR=1<<71
CASE_CAP=1_000_000
ALL_START,ALL_END=36,50

def v2(x):
    assert x>0
    return (x&-x).bit_length()-1

def numerator(ell,positions,pow3):
    d=[0]*ell
    for a in positions:
        d[a]+=1
    prefix=0
    v=0
    for a in range(ell):
        v+=pow3[ell-1-a]<<prefix
        prefix+=2+d[a]
    return v,prefix

def reconstruct_sample(ell,r,d_positions,j,rho,E,pow3):
    source=(j<<r)-1
    state=source
    minimum=state
    # This is a LOCAL odd-integer word, not a genuine cyclic/genealogical source.
    for step in range(r):
        value=3*state+1
        obs=v2(value)
        assert obs==1, (ell,r,d_positions,j,"incoming",step,obs)
        state=value//2
        minimum=min(minimum,state)
    post_zero=state
    ds=[0]*ell
    for a in d_positions:ds[a]+=1
    for step,d in enumerate(ds):
        expected=2+d
        value=3*state+1
        obs=v2(value)
        assert obs==expected, (ell,r,d_positions,j,"positive",step,obs,expected)
        state=value>>expected
        minimum=min(minimum,state)
    assert state%4==3
    assert state==(pow3[ell]*post_zero+rho)>>E
    assert source<U_BOUND and source>0
    return dict(j=str(j),source=str(source),post_zero=str(post_zero),
                endpoint=str(state),min_state=str(minimum),
                initial_state_floor=(source>=STATE_FLOOR),
                complete_state_floor=(minimum>=STATE_FLOOR))

def main():
    cases=0
    nonempty_classes=0
    total_candidate_lifts=0
    group_data=[]
    for ell in range(ALL_START,ALL_END+1):
        p3=[pow(3,i) for i in range(ell+1)]
        for Q in (0,1,2):
            E=2*ell+Q
            mod=1<<(E+2)
            rmin=max(1,(2*ell+5*Q-29+2)//3)
            rs=range(rmin,48)
            inv={r:pow(pow(3,r+ell,mod),-1,mod) for r in rs}
            bound={r:U_BOUND>>r for r in rs}
            words=0
            tests=0
            found_class=0
            count_lifts=0
            full_floor_classes=0
            sample=None
            min_r_sample=None
            for positions in combinations_with_replacement(range(ell),Q):
                words+=1
                rho,esum=numerator(ell,positions,p3)
                assert esum==E
                rhs=(3*(1<<E)+p3[ell]-rho)%mod
                for r in rs:
                    cases+=1
                    tests+=1
                    assert cases<=CASE_CAP
                    j0=(rhs*inv[r])%mod
                    first=j0 if j0>0 else mod
                    nphys=0 if first>bound[r] else 1+(bound[r]-first)//mod
                    if nphys==0:
                        continue
                    found_class+=1
                    nonempty_classes+=1
                    count_lifts+=nphys
                    total_candidate_lifts+=nphys
                    if sample is None:
                        sample=dict(ell=ell,Q=Q,r=r,positions=list(positions),
                                    modular_residue=str(j0), modulus=str(mod),
                                    number_of_lifts=nphys,
                                    **reconstruct_sample(ell,r,positions,first,rho,E,p3))
                    # independent physical size: print one full-floor certificate when first is small
                    if min_r_sample is None and sample is not None and first<<r>STATE_FLOOR:
                        z=reconstruct_sample(ell,r,positions,first,rho,E,p3)
                        if z["complete_state_floor"]:
                            min_r_sample=dict(ell=ell,Q=Q,r=r,positions=list(positions),
                                 num_lifts=nphys,**z)
                    # Only first physical lift is checked for floor. All lifts counted.
                    if min_r_sample is not None:
                        full_floor_classes+=1  # not meaningful count; only for progress
            expected=(1 if Q==0 else ell if Q==1 else ell*(ell+1)//2)
            assert words==expected
            line=dict(ell=ell,Q=Q,rmin=rmin,words=words,tests=tests,
                      nonempty_congruence_classes=found_class,
                      total_physical_lifts=count_lifts,example=sample,
                      first_full_floor_example=min_r_sample)
            group_data.append(line)
            print("GROUP",ell,"Q",Q,"r",rmin,"..47","words",words,
                  "tests",tests,"classes",found_class,"lifts",count_lifts,
                  "example_r",sample["r"] if sample else "NONE",
                  "first_floor_example_r",min_r_sample["r"] if min_r_sample else "NONE",
                  flush=True)
            if sample:print("SAMPLE",line["example"],flush=True)
            if min_r_sample:print("FULL_FLOOR_SAMPLE",min_r_sample,flush=True)
    print("TOTAL cases",cases,"classes",nonempty_classes,"physical_j_lifts",total_candidate_lifts,
          "zero-groups",[(x["ell"],x["Q"]) for x in group_data if x["nonempty_congruence_classes"]==0],
          "python",sys.version.split()[0],flush=True)
    assert len(group_data)==45 and cases<=CASE_CAP

if __name__=="__main__":
    main()
