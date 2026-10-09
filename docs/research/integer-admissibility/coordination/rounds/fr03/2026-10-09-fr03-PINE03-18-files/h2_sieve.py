#!/usr/bin/env python3
"""PINE03/18: preregistered bounded H2 all residual words/same-input T94 sieve."""
import json
from collections import Counter
from hashlib import sha256

MIN_STATE=1<<71
ROOT_UPPER=(1<<85)+(1<<45)
ELL,Q=42,11
M=1<<(2*ELL+Q)  # 2^95
def fs(n,m,a,b):
    ans=0
    while True:
        if a>=m:ans+=n*(n-1)//2*(a//m);a%=m
        if b>=m:ans+=n*(b//m);b%=m
        y=a*n+b
        if y<m:return ans
        n,b,m,a=y//m,y%m,a,m

def pref(n,A,P,J,k):
    return fs(n,P,2*A,A+(J-k)*M)-fs(n,P,2*A,A+(J-k-1)*M)

def residual_words(D):
    # H=2 complete reset-to-reset words; the full language, no omitted compositions
    words=[tuple([1]*(D-1)+[3]),tuple([1]*(D-2)+[2,2])]
    for r1 in range(1,D-2):
        r2=D-2-r1
        words.append(tuple([1]*r1+[2]+[1]*r2+[2]))
    assert len(words)==D-1
    assert all(len(e)==D and sum(v-1 for v in e)==2 for e in words)
    return words

def numrho(word):
    rho=0;cum=0
    for e in word:rho=3*rho+(1<<cum);cum+=e
    return rho,cum

def v2(y):return (y&-y).bit_length()-1

def full_first(r,b):
    X=(1<<(r+1))*b-1
    if X<MIN_STATE:return ("source_floor",0,None)
    orig=X
    for j in range(r):
        if X<MIN_STATE:return ("zero_run_floor",0,None)
        y=3*X+1
        if v2(y)!=1:return ("wrong_initial_zero_run",0,None)
        X=y//2
    q=0
    for j in range(ELL):
        if X<MIN_STATE:return ("positive_floor",j,None)
        y=3*X+1;e=v2(y)
        if e<2:return ("early_zero_gap",j,None)
        q+=e-2
        if q>Q:return ("excess_too_large",j+1,None)
        X=y//(1<<e)
    if q!=Q:return ("wrong_positive_excess",ELL,None)
    if X<MIN_STATE or v2(3*X+1)!=1:return ("no_actual_next_reset",ELL,None)
    K=(3**(r+ELL)*b+M-1)//M
    if X+1!=2*K:return ("r5_image_mismatch",ELL,None)
    return ("first_block_realized",ELL,{"Xs":orig,"Xw":X})

def residual_realized(X,word):
    y=X
    for j,e in enumerate(word):
        if y<MIN_STATE:return False,None
        val=3*y+1
        if v2(val)!=e:return False,None
        y=val//(1<<e)
    return y>=MIN_STATE and v2(y+1)>=26,y

results=[]
gate_counts=Counter()
overall_word=0
raw_label_candidates=0
unique_total=0
best={"depth":-1}
total_second_blocks=0
for r in range(37,48):
    D=52-r;words=residual_words(D)
    A=3**(r+ELL)
    J=1<<(D+2+25)
    P=M*J
    nmax=(ROOT_UPPER//(1<<(r+1))+1)//2
    bycore={}
    label_digest=sha256()
    for idx,word in enumerate(words):
        rho,E=numrho(word)
        assert E==D+2
        c=3**D-rho-(1<<E)
        assert c%2==0
        k0=((c//2)*pow(3**D,-1,J))%J
        h0=(k0-1)%J
        # Detect residue-class off-by-one before large source search.
        for n in range(1,501):
            b=2*n-1
            expected=((A*b+M-1)//M)%J==k0
            assert pref(n,A,P,J,h0)-pref(n-1,A,P,J,h0)==int(expected)
        ct=pref(nmax,A,P,J,h0)
        if ct>2000:raise RuntimeError(f"predeclared per-residual-word cap exceeded r={r},idx={idx},count={ct}")
        raw_label_candidates+=ct
        overall_word+=1
        last=0
        for nth in range(1,ct+1):
            lo,hi=last+1,nmax
            while lo<hi:
                mid=(lo+hi)//2
                if pref(mid,A,P,J,h0)>=nth:hi=mid
                else:lo=mid+1
            b=2*lo-1
            K=(A*b+M-1)//M
            assert K%J==k0
            bycore.setdefault(b,[]).append(idx)
            label_digest.update(f"{idx}:{b}\n".encode())
            last=lo
    assert len(words)==D-1
    if len(bycore)>10000:raise RuntimeError("predeclared total core cap exceeded")
    cores=sorted(bycore)
    unique_total+=len(cores)
    span=1<<(78-r)
    j=0;bestcluster=[]
    for i in range(len(cores)):
        j=max(i,j)
        while j<len(cores) and cores[j]-cores[i]<span:j+=1
        if j-i>len(bestcluster):bestcluster=cores[i:j]
    row=Counter()
    realized=[]
    for b in cores:
        tag,depth,info=full_first(r,b)
        row[tag]+=1;gate_counts[tag]+=1
        if depth>best["depth"]:
            best={"r":r,"b":str(b),"X_source":str((1<<(r+1))*b-1),
                  "depth":depth,"tag":tag,"allowed_residual_word_indices":bycore[b]}
        if tag=="first_block_realized":
            for idx in bycore[b]:
                ok,partner=residual_realized(info["Xw"],words[idx])
                if ok:
                    total_second_blocks+=1
                    realized.append({"b":str(b),"r":r,"residual_word":list(words[idx]),
                                     "source":str(info["Xs"]),"first_reset":str(info["Xw"]),
                                     "later_source":str(partner)})
    results.append({
        "r":r,"D":D,"residual_word_count":len(words),
        "word_and_source_residue_pairs":sum(len(v) for v in bycore.values()),
        "unique_odd_source_cores":len(cores),
        "one_cell_span_lt":str(span),
        "max_union_cores_in_one_cell":len(bestcluster),
        "one_cell_witness_odd_cores":[str(b) for b in bestcluster],
        "candidate_label_sha256":label_digest.hexdigest(),
        "all_core_digest_sha256":sha256("".join(str(b)+"\n" for b in cores).encode()).hexdigest(),
        "forward_gate_counts":dict(row),"full_realized_two_block_witnesses":realized
    })
assert overall_word==99
assert unique_total<=10000
print(json.dumps({
    "identity":"PINE03/18","row":[217976794617,137528045312,80448749305],
    "original_selected_subcase":"ell42 Q_s11, genuine T94 same-cell inversions, later Q_t>=4/r_t>=25",
    "enumerated_residual_complete_words":overall_word,
    "word_and_source_residue_candidates":raw_label_candidates,
    "unique_integer_source_cores":unique_total,
    "max_common_cell_core_count":max(row["max_union_cores_in_one_cell"] for row in results),
    "actual_first_block_gate_counts":dict(gate_counts),
    "fully_realized_two_block_paths":total_second_blocks,
    "furthest_first_word_survivor":best,
    "cases":results,
    "missing":"genuine root/head and phase, original ARR incoming genealogy, all far returns and cyclic closure"
},indent=2))
