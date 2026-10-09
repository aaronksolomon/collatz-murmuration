"""KITE13/10: exact finite-state circular residue/height filter.
No cycle enumeration, only DP over terminal prefix-memory agreement.
"""
from collections import defaultdict
import json
u,n,k=41,65,24
D=2**n-3**u
assert D>0
q=[t*k//u for t in range(u+1)]
c=[q[t+1]-q[t] for t in range(u)]
mech=sum((1<<(t+q[t]))*3**(u-1-t) for t in range(u))
r=0
mod=1
while mod*D<4*mech:
    mod*=3
    r+=1
assert r==8
mask=(1<<r)-1
def past_residue(bitmask):
    E=0
    rho=0
    for j in range(r):
        b=(bitmask>>(r-1-j))&1
        rho+=(1<<E)*3**(r-1-j)
        E+=1+b
    return rho*pow(2,-E,mod)%mod
R=[past_residue(bits) for bits in range(1<<r)]
allowed=[[True]*3 for _ in range(1<<r)]
for bits,rem in enumerate(R):
    least=rem if rem else mod
    for h in (0,1):
        allowed[bits][h]=least*D<(1<<(h+1))*mech
total=0
visited=0
witness=None
for start in range(1<<r):
    dp={(0,start):1}
    sample={(0,start):''}
    for t,letter in enumerate(c):
        nxt=defaultdict(int)
        samples={}
        for (h,history),ways in dp.items():
            visited+=1
            if not allowed[history][h]:
                continue
            for bit in (0,1):
                height=h+letter-bit
                if not 0<=height<=2:
                    continue
                newhist=((history<<1)&mask)|bit
                state=(height,newhist)
                nxt[state]+=ways
                if state not in samples:
                    samples[state]=sample[(h,history)]+str(bit)
        dp=nxt
        sample=samples
        if not dp:break
    count=dp.get((0,start),0)
    total+=count
    if witness is None and count:
        witness=dict(seed=start,word=sample[(0,start)],seed_count=count)
# Independent no-filter rooted legal count; checks state-machine weighting.
tails=[[0]*3 for _ in range(u+1)]
tails[u][0]=1
for t in range(u-1,-1,-1):
    for h in range(3):
        for bit in (0,1):
            h2=h+c[t]-bit
            if 0<=h2<=2:tails[t][h]+=tails[t+1][h2]
print(json.dumps(dict(n=n,u=u,k=k,D=D,M=f'{mech}/{D}',
      r=r,three_to_r=mod,
      rooted_height_2_binary_profiles=tails[0][0],
      surviving_rooted_profiles=total,visited_DP_states=visited,
      first_survivor=witness),indent=2))
