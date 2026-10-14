#!/usr/bin/env python3
"""SPRUCE04/05 preregistered exact local terminal-excess and CPR1 bridge audit.

Python standard library only; no search, samples, new root enumeration or Lean.
The compact P0112 exponent witness is reproduced from CPR1/14 witnesses.json,
Git blob c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d.
"""
from fractions import Fraction as F
from hashlib import sha256
import json

u, z = 137528045312, 80448749305
U = lambda t: (t*z)//u
x = 2**72 + 3
s, h = 900, 7
B = s + U(s) - h
A = F(3**s, 2**B)
assert U(904)-U(900) == 2
assert A > 127

def P(t, X, B_t):
    return F(X * 2**B_t, 3**t) - x

def odd_step(X, e):
    m = 3*X+1
    assert m % (2**e) == 0 and (m//(2**e))%2 == 1
    return m//(2**e)

local = []
for Q in range(3, 8):
    word = [1, 1, 1, 2+Q]
    E = sum(word)
    modulus = 2**(E+2)
    residue = ((3*2**E - 65) * pow(81, -1, modulus)) % modulus
    lo = (A*(x+31)).numerator // (A*(x+31)).denominator + 1
    hi = (A*(x+1000000)).numerator // (A*(x+1000000)).denominator - 1
    X = residue + ((lo-residue+modulus-1)//modulus)*modulus
    while X % 3 == 0:
        X += modulus
    assert X < hi and X % 16 == 15 and X % 3 != 0
    states = [X]
    for e in word:
        states.append(odd_step(states[-1], e))
    assert states[-1]%4 == 3 and min(states) >= 2**71
    bt = B
    heights = []
    for j in range(5):
        t=s+j
        heights.append(t+U(t)-bt)
        if j<4:
            bt += word[j]
    assert heights == [7, 8, 8, 9, 8-Q]
    p_s = P(s, X, B)
    p_v = P(s+4, states[-1], B+E)
    assert F(31) < p_s < F(1000000) and p_v-p_s == F(65,81)/A
    assert p_v < 1000001
    # Attach 54 literal earlier prime-to-three positive odd states via FR03-R9.
    cur, bcur, t = X, B, s
    prior_letters = []
    for _ in range(54):
        options = [2,4,6] if cur%3==1 else [3,5,7]
        candidates = [(e, (2**e*cur-1)//3) for e in options
                      if (2**e*cur-1)%3 == 0]
        choices = [(e,prev) for e,prev in candidates if prev%3 != 0]
        assert len(choices) == 2
        e, prev = choices[0]
        assert odd_step(prev,e) == cur and prev > cur
        t-=1; bcur-=e
        height=t+U(t)-bcur
        assert 0 <= height <= U(t) and prev >= 2**71
        assert P(t,prev,bcur) > 30
        prior_letters.append(e)
        cur=prev
    assert t==846 and all(e>=2 for e in prior_letters)
    assert p_s-P(846,cur,bcur) < F(1,1)/A
    local.append({"Q":Q, "E":E, "outgoing_surplus":1+Q,
                  "exit_height":heights[-1], "source":str(X),
                  "exit":str(states[-1]),"input_modulus":modulus,
                  "clock_coefficient":"65/81", "incoming54_excess":sum(e-1 for e in prior_letters),
                  "incoming54_verified":True})

P0112_EXP = (
"1,2,1,2,1,2,2,1,2,1,2,2,1,2,1,2,1,1,1,1,2,1,1,1,1,3,1,4,2,2,1,2,1,1,2,1,1,2,2,1,1,3,1,1,1,1,3,1,1,1,1,1,1,1,3,2,1,2,1,2,3,2,1,1,1,1,2,1,1,1,2,1,1,1,2,1,2,2,2,2,2,1,2,1,1,2,1,2,3,1,2,1,2,1,2,1,1,1,3,3,1,1,1,1,1,7,1,1,3,1,1,1,1,3,1,2,1,1,1,3,3,3,1,4")
exp = list(map(int, P0112_EXP.split(',')))
assert len(exp)==124
root = 28086369906650861427707
path = [root]
Blist = [0]
for e in exp:
    path.append(odd_step(path[-1], e))
    Blist.append(Blist[-1]+e)
H = [t+U(t)-Blist[t] for t in range(len(path))]
assert min(H[:124]) >= 0 and H[124] == -1
assert min(path[:124]) >= 2**71
j0,j1=62,116
bridge_word=exp[j0:j1]
assert len(bridge_word)==54 and sum(e-1 for e in bridge_word)==31
assert U(j1)-U(j0)==31 and H[j0]==H[j1]
assert P(j1,path[j1],Blist[j1])-P(j0,path[j0],Blist[j0]) == sum(
    (F(2**Blist[t],3**(t+1)) for t in range(j0,j1)),F(0))
assert exp[58] == 1 and exp[62] == 1 and exp[116] == 1
replay = {"fixture":"P0112", "source_blob":"c5e3bbc5a82c7084521b7fdcd2211f48fbfee98d",
          "root":str(root), "prefix_len":len(exp), "bridge":"62..116",
          "bridge_len":54, "bridge_surplus":31, "mechanical_increment":31,
          "source_height_62":H[62],"source_height_116":H[116],
          "source_58":str(path[58]),"reset_62":str(path[62]),"source_116":str(path[116]),
          "incoming54_second_equals_bridge":True,
          "prefix_exponent_sha256":sha256(P0112_EXP.encode()).hexdigest(),
          "first_negative_height_phase":124}
print(json.dumps({"status":"PASS", "scope":"local integer packets, not actual ARR selected cycle",
                  "local_Q_cases":local,"CPR1_exact_bridge":replay},indent=2))
