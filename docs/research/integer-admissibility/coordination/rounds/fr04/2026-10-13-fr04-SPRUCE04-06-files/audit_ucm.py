#!/usr/bin/env python3
"""SPRUCE04/06 independent P0112 -> ASPEN-UCM1 cylinder audit.
Preregistered finite exact arithmetic only. Standard Python 3 library.
"""
import json
from fractions import Fraction as F
from hashlib import sha256

UROW = 137528045312
ZROW = 80448749305
U = lambda t: t*ZROW//UROW
BASE = [1,2,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1,1,1,1,2,1,1,1,1,3,1,4,2,2,1,2,1,1,2,1,1,2,2,1,1,3,1,1,1,1,3,1,1,1,1,1,1,1,3,2,1,2,1,2,3,2,1,1,1,1,2,1,1,1,2,1,1,1,2,1,2,2,2,2,2,1,2,1,1,2,1,2,3,1,2,1,2,1,2,1,1,1,3,3,1,1,1,1,1,7,1,1,3,1,1,1,1,3,1,2,1,1,1,3,3,3,1,4]
assert len(BASE) == 124
NEW = BASE[:62]+[1,1,2,2]+BASE[62:123]
T = len(NEW)
B = [0]
C = [0]
for e in NEW:
    C.append(3*C[-1]+(1 << B[-1]))
    B.append(B[-1]+e)
E=B[-1]
assert T==127 and E==199
M=1<<(E+1)
xstar=((1<<E)-C[-1])*pow(3**T,-1,M)%M
assert xstar == 1035306022795508742192591277165349390227890548874353626209275
assert xstar.bit_length()==200 and xstar>(1<<75) and xstar%2 and xstar%3==2
assert (3**T*xstar+C[-1])%M == (1<<E)
heights=[j+U(j)-B[j] for j in range(T+1)]
assert min(heights)>=0
assert heights[58]==heights[120]==4
assert heights[62]==3 and heights[66]>=0
assert B[62]==95 and B[66]==101

def trace(root):
    values=[root]
    for e in NEW:
        n=3*values[-1]+1
        assert n%(1<<e)==0
        nx=n//(1<<e)
        assert nx%2 and nx>0
        values.append(nx)
    assert min(values)>=(1<<71)
    return values

roots=[xstar,xstar+M,xstar+3*M]
paths=[trace(root) for root in roots]
assert NEW[58:62]==[1,2,3,2]
assert NEW[62:66]==[1,1,2,2]
assert NEW[120:126]==[1,1,1,3,3,3]
assert NEW[66:120]==BASE[62:116]
assert NEW[62]==1 and NEW[66]==1 and NEW[120]==1 and NEW[126]==1

# Independently derive primitive complete reset block intervals,
# not by trusting a reported packet count.
reset=[j for j in range(62,121) if NEW[j]==1 and (j==0 or NEW[j-1]>=2)]
assert reset[0]==62 and reset[-1]==120
packets=[]
for a,b in zip(reset,reset[1:]):
    word=NEW[a:b]
    r=0
    while r<len(word) and word[r]==1: r+=1
    ell=len(word)-r
    assert r>=1 and ell>=1 and all(e>=2 for e in word[r:])
    q=sum(e-2 for e in word[r:])
    h=heights[a]
    assert 0<=h<=9 and 2*ell+5*q<=3*r+29
    packets.append({"source":a,"next_reset":b,"r":r,"ell":ell,"Q":q,"height":h})
assert len(packets)==16
assert all(p["ell"] in (1,2,5) for p in packets)
assert packets[0]=={"source":62,"next_reset":66,"r":2,"ell":2,"Q":0,"height":3}

# Exact additive plus-one defect is independent of root lift:
# (X_66+1) - (81/64)(X_62+1) = 7/8.
A62=F(3**62,2**B[62])
A66=F(3**66,2**B[66])
repl=F(7,8)/A66
assert repl==F(7*(2**98),3**66)
for vals in paths:
    assert F(vals[66]+1)-F(81,64)*(vals[62]+1)==F(7,8)
    assert F(vals[66]+1)/A66 - F(vals[62]+1)/A62==repl
for j in range(T+1):
    assert paths[1][j]-paths[0][j] == 3**j*2**(200-B[j])
    assert paths[2][j]-paths[0][j] == 3**j*2**(200-B[j])*3

report={"status":"PASS","observed_domain":"fixed 127-letter word and q=0,1,3 root lifts",
 "parent_seed":"P0112","parent_witness_blob":"c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d",
 "new_T":T,"E":E,"root_residue":str(xstar),"root_bits":xstar.bit_length(),
 "root_modulus_bits":E+1,"root_band_empty":xstar>(1<<75),
 "start_packet":{"source":58,"next_reset":62,"height":heights[58]},
 "second_packet":{"source":120,"next_reset":126,"height":heights[120]},
 "true_uncovered_gap":[62,66],"gap_word":[1,1,2,2],"defect":"7/8",
 "exact_replenishment_num":str(repl.numerator),
 "exact_replenishment_den":str(repl.denominator),
 "omitted_block_count":len(packets),"omitted_blocks":packets,
 "all_127_edges_exact":True,"all_heights_nonnegative":True,
 "min_height":min(heights),"same_mod3_initial_lifts":[paths[0][0]%3,paths[2][0]%3],
 "original_exp_sha256":sha256(bytes(BASE)).hexdigest()}
print(json.dumps(report,indent=2))
