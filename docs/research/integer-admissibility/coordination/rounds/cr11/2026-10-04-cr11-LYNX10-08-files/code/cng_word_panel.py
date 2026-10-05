from itertools import combinations
from math import ceil, log
import json, sys

CSTAR = log(1.5)/log(3.0)
MAX_WORDS = 300_000

def primitive(g):
    u=len(g)
    for d in range(1,u):
        if u%d==0 and all(g[i]==g[i%d] for i in range(u)):
            return False
    return True

def factor(g,t,k):
    u=len(g)
    return tuple(g[(t+j)%u] for j in range(k))

def block_num(g,t,k):
    u=len(g)
    C=0
    pow2=1
    # C = sum 3^(k-1-j) 2^(prefix exponent)
    terms=[]
    E=0
    for j in range(k):
        terms.append((E,j))
        E += g[(t+j)%u]+1
    for E,j in terms:
        C += (3**(k-1-j))*(2**E)
    return C

def gcd(a,b):
    while b: a,b=b,a%b
    return a

out={"cstar":CSTAR,"max_words":MAX_WORDS,"rows":[],"total_candidates":0}
stop=False
for u in range(10,19):
    k=ceil(CSTAR*u)
    for z in range(1,u):
        if (1<<(u+z)) <= 3**u: continue
        row={"u":u,"z":z,"n":u+z,"k":k,"candidate":0,"primitive":0,
             "unique_factor":0,"all_H1":0,"hist":{},"first_all_H1":None}
        for ones in combinations(range(u),z):
            if out["total_candidates"]>=MAX_WORDS:
                stop=True; break
            g=[0]*u
            for i in ones:g[i]=1
            row["candidate"]+=1; out["total_candidates"]+=1
            if not primitive(g): continue
            row["primitive"]+=1
            fs=[factor(g,t,k) for t in range(u)]
            if len(set(fs))<u: continue
            row["unique_factor"]+=1
            H=[]
            for t in range(u):
                a=block_num(g,t,k)
                b=block_num(g,(t+k)%u,u-k)
                H.append(gcd(a,b))
            c=sum(h>1 for h in H)
            row["hist"][str(c)]=row["hist"].get(str(c),0)+1
            if c==0:
                row["all_H1"]+=1
                if row["first_all_H1"] is None:
                    row["first_all_H1"]={"gaps":"".join(map(str,g)),"H":H}
        if row["candidate"]:
            out["rows"].append(row)
        if stop: break
    if stop: break
print(json.dumps(out,separators=(",",":"),sort_keys=True))
