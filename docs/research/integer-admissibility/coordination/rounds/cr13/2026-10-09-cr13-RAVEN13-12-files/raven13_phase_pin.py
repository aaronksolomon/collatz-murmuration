"""RAVEN13/12: preregistered exact 3-adic past-state pinning panel.
Rows 41/24, 306/179; 300 seeded uniform block-path draws each + H=0.
Only Python 3 stdlib; complete raw experiment retained in run.md.
"""
import json, math, random, time


def nxt(h, c):
    return [v for v in ((h,h+1) if c else (h,h-1)) if 0<=v<=2]


def make_blocks(c):
    u=len(c); cnt=max(1,round(u/22))
    sizes=[u//cnt+(i<u%cnt) for i in range(cnt)]
    assert 10<=min(sizes) and max(sizes)<=35
    blocks=[]; start=0
    for size in sizes:
        sub=c[start:start+size]; dp=[[0]*3 for _ in range(size+1)]; dp[size][0]=1
        for j in range(size-1,-1,-1):
            for h in range(3): dp[j][h]=sum(dp[j+1][v] for v in nxt(h,sub[j]))
        blocks.append((sub,dp));start+=size
    assert start==u
    return blocks


def sample(blocks,rng):
    H=[0]
    for c,dp in blocks:
        h=0
        for j,letter in enumerate(c):
            choices=nxt(h,letter); z=rng.randrange(sum(dp[j+1][v] for v in choices))
            for v in choices:
                if z<dp[j+1][v]:h=v;break
                z-=dp[j+1][v]
            H.append(h)
        assert h==0
    return H


def residue(e,t,s):
    mod=3**s; a=0; rho=0;u=len(e)
    for j in range(s):
        rho+=(1<<a)*3**(s-1-j)
        a+=e[(t-s+j)%u]
    return (rho*pow(2,-a,mod))%mod


def full_rho(e):
    u=len(e); p=0; rho=0
    for j,v in enumerate(e):
        rho+=(1<<p)*3**(u-1-j);p+=v
    return rho


def run(u,k,rng):
    n=u+k;D=2**n-3**u;assert D>0 and math.gcd(u,k)==1
    c=[((t+1)*k//u)-(t*k//u) for t in range(u)]
    blocks=make_blocks(c)
    R=sum(2**(t*n//u)*3**(u-1-t) for t in range(u))
    ss=[]
    for h in range(3):
        s=1
        while D*3**s<2**(h+1)*R:s+=1
        assert s<u;ss.append(s)
    totals={'samples':301,'global_unique_at_max_s':0,'full_R4_shell':0,
            'whole_A':0,'whole_B':0,'whole_AB':0,'R4_and_A':0,
            'R4_and_B':0,'R4_and_AB':0,'endpoints':0}
    failA=[];failB=[];failC=[];first_strict=None;best=None
    for j in range(301):
        H=[0]*(u+1) if j==0 else sample(blocks,rng)
        b=[c[t]+H[t]-H[t+1] for t in range(u)]
        assert H[0]==H[u]==0 and all(0<=h<=2 for h in H)
        assert all(x in (0,1) for x in b) and sum(b)==k
        e=[1+x for x in b]
        unique=len({tuple(b[(t+x)%u] for x in range(ss[-1])) for t in range(u)})==u
        shell=[];ranges=[]
        for h,s in enumerate(ss):
            phases=[t for t in range(u) if H[t]<=h]
            shell.append(len({tuple(b[(t-s+x)%u] for x in range(s)) for t in phases}))
            ranges.append(len(phases))
        r4=shell==ranges
        reps=[];a_fail=b_fail=0;first=None
        for t in range(u):
            s=ss[H[t]];r=residue(e,t,s);reps.append(r)
            goodA=1<=r and D*r<2**(H[t]+1)*R
            goodB=(r%2==1)
            a_fail+=not goodA;b_fail+=not goodB
            if first is None and not(goodA and goodB):
                first={'phase':t,'height':H[t],'s':s,'r':r,'modulus':3**s,
                       'cap_floor':(2**(H[t]+1)*R-1)//D,'A':goodA,'B':goodB,
                       'past_e':[e[(t-s+x)%u] for x in range(s)]}
        c_fail=sum(2**e[t]*reps[(t+1)%u] !=3*reps[t]+1 for t in range(u))
        if full_rho(e)%D==0:
            totals['endpoints']+=1
            assert a_fail==b_fail==c_fail==0
        totals['global_unique_at_max_s']+=unique
        totals['full_R4_shell']+=r4
        totals['whole_A']+=(a_fail==0);totals['whole_B']+=(b_fail==0)
        totals['whole_AB']+=(a_fail==0 and b_fail==0)
        totals['R4_and_A']+=(r4 and a_fail==0)
        totals['R4_and_B']+=(r4 and b_fail==0)
        totals['R4_and_AB']+=(r4 and a_fail==0 and b_fail==0)
        failA.append(a_fail);failB.append(b_fail);failC.append(c_fail)
        if r4 and (a_fail or b_fail) and first_strict is None:
            first_strict={'sample':j,'H':''.join(map(str,H)),
                          'b':''.join(map(str,b)),'R4_shell_unique':shell,
                          'R4_shell_population':ranges,'fail_A':a_fail,
                          'fail_B':b_fail,'fail_C':c_fail,'first':first}
        if best is None or (sum(shell),-a_fail-b_fail)>(best[0],best[1]):
            best=(sum(shell),-a_fail-b_fail,j)
    return dict(u=u,k=k,D=str(D),rho_mech=str(R),M_floor=R//D,
                depths=ss,**totals,mean_fail_A=sum(failA)/301,
                mean_fail_B=sum(failB)/301,mean_fail_C=sum(failC)/301,
                min_fail_A=min(failA),min_fail_B=min(failB),
                first_R4_pass_rejected=first_strict,best_shell_sample=best)


def main():
    start=time.monotonic(); rng=random.Random(13131)
    rows=[run(u,k,rng) for u,k in ((41,24),(306,179))]
    elapsed=time.monotonic()-start
    assert elapsed<60
    print(json.dumps({'seed':13131,'seconds':round(elapsed,3),'rows':rows},indent=2))


if __name__=='__main__':main()
