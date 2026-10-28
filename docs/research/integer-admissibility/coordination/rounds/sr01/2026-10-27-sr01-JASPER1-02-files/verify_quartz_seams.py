#!/usr/bin/env python3
"""JASPER1/02: independent bounded re-derivation of QUARTZ/05 A/B seam table.

This reviewer uses only the pinned 70 E64 integers, the ten literal 64-bit
heads and six published fingerprints as data, not QUARTZ's checking algorithms.
No reconstruction of E64 cover and no trajectory beyond existing 64-step heads.
"""
import hashlib
import itertools
import json

N, U, P, Q, H = 10456, 6597, 1054, 665, 64
E = [703,1055,1583,2111,4255,4591,6383,7279,7963,8959,10087,11291,12703,13439,14695,15055,15131,17023,17647,18599,19055,20327,22559,24091,25535,26471,26623,27103,27367,28783,31343,31847,31903,32027,33019,34279,37147,38303,40655,40703,41407,41791,42463,42703,43007,43175,45055,45127,45307,47015,47771,47855,50815,50971,51071,51359,54271,54511,56095,56255,57115,57343,60415,61055,62687,63695,64255,64511,64763,67583]
WORDS = {"31847":"1110111101110111111010001001101111111111001101010001110111110010","31903":"1111101111010101001110110111011010110010111110101101101001011110","40655":"1111001111111100010010110111111011010110111111100010001011001110","40703":"1111111101111111000110011000111101101111011011101101100111100010","45055":"1111111111110100101011010110111110101011001100101011111111001010","45127":"1110101101111111101001011111011111101011011010110010101101011010","47771":"1101111011101111110100010011011111111110011010100011101111100100","47855":"1111011110101010011101101110110101100101111101011011010010111100","50971":"1101111111111111001010001010110111110011111100111111001011011000","51071":"1111111001011111010010101010111101110001101101011111001101111100"}
EXPECTED_MISSES = [{"m":31847,"y":31903,"k":3,"r":7230,"v":4560,"x64":189256,"head_odds":42,"negative_margin_bits":7232,"sha256_decimal":"e6b1332fdbef1128ea435f186a26afc4f7746509567bfded89f385583ebb80ce"},{"m":31847,"y":31903,"k":4,"r":6176,"v":3895,"x64":189256,"head_odds":42,"negative_margin_bits":6177,"sha256_decimal":"dd2b66e97bb4fd2d4d6ce80635e6e150b4b7928442d10859efbb5b0ba3c14276"},{"m":47771,"y":47855,"k":3,"r":7230,"v":4561,"x64":94628,"head_odds":41,"negative_margin_bits":7232,"sha256_decimal":"92a64a790e9ad79e49c4014c553acaddd5893074b60c276df964a80eae382759"},{"m":47771,"y":47855,"k":4,"r":6176,"v":3896,"x64":94628,"head_odds":41,"negative_margin_bits":6177,"sha256_decimal":"e4d4078cc0c24720bafac252bf211e0916933969d2895c9f73bdbc45f6182191"},{"m":50971,"y":51071,"k":8,"r":1960,"v":1235,"x64":302960,"head_odds":42,"negative_margin_bits":1962,"sha256_decimal":"43d2580f9862f38642455e511ba04e7d6a53f1be72112c9de5c108f8969e6c4e"},{"m":50971,"y":51071,"k":9,"r":906,"v":570,"x64":302960,"head_odds":42,"negative_margin_bits":905,"sha256_decimal":"6825a88bf56d9196b8ebe903f987296974adff27fe3dd6fccb4a7a27eede8c2b"}]
EXPECTED_PAIR_SUMMARY = [{"m":31847,"y":31903,"k_tested":[3,4,5,6,7,8,9],"k_rejected":[3,4],"k_retained":[5,6,7,8,9]},{"m":40655,"y":40703,"k_tested":[1,2,3,4,5,6,7,8,9],"k_rejected":[],"k_retained":[1,2,3,4,5,6,7,8,9]},{"m":45055,"y":45127,"k_tested":[1,2,3,4,5,6,7,8,9],"k_rejected":[],"k_retained":[1,2,3,4,5,6,7,8,9]},{"m":47771,"y":47855,"k_tested":[3,4,5,6,7,8,9],"k_rejected":[3,4],"k_retained":[5,6,7,8,9]},{"m":50971,"y":51071,"k_tested":[8,9],"k_rejected":[8,9],"k_retained":[]}]

def sha_decimal(x: int) -> str:
    return hashlib.sha256(str(x).encode("ascii")).hexdigest()

assert len(E) == 70 and E == sorted(set(E)) and E[-1] == 67583
assert all(605 <= x <= 68052 and x % 4 == 3 and x % 3 != 0 for x in E)
assert P * U - Q * N == -2  # d_n = 665*n -1054*u = 2
assert Q * N - P * U == 2

# Independent exact ratio comparison, no float or preselected five pair output.
numerator, denominator = 2 ** 970, 3 ** 612
assert numerator > denominator and numerator * E[-1] < denominator * 68052
pairs = [(m, y) for m, y in itertools.combinations(E, 2)
         if denominator * y < numerator * m]
cluster_max = max(sum(denominator * y < numerator * m
                      for y in E if y >= m) for m in E)
assert len(pairs) == 5 and cluster_max == 2
assert {x for pair in pairs for x in pair} == {int(x) for x in WORDS}

# Recheck the *same* 64-bit saved heads, stopping at the pinned boundary.
heads = {}
transition_count = 0
for root_text, bits in WORDS.items():
    root = int(root_text)
    assert len(bits) == H and bits[0] == "1"
    odd, x = 0, root
    for j, bit in enumerate(bits, 1):
        b = 1 if bit == "1" else 0
        assert (x & 1) == b, ("bad saved head bit", root, j)
        x = ((3*x+1)//2) if b else x//2
        odd += b
        transition_count += 1
        assert (1 << j) < 3 ** odd, ("head contraction", root, j)
    heads[root] = (odd, x, bits)
assert transition_count == 640

# Compute the original 34 candidate (m,y,k) triples using both affine
# connector and return necessary scalar tests on ONE pair, without path search.
triples = []
pair_to_k = {}
for m, y in pairs:
    allowed = []
    for k in range(1, 10):
        length, weight = P*k, Q*k
        return_length, return_weight = N-length, U-weight
        prefix_numer = (1 << length)*y - 3 ** weight * m
        suffix_numer = (1 << return_length)*m - 3 ** return_weight * y
        if prefix_numer >= 3 ** weight - (1 << weight) and suffix_numer > 0:
            allowed.append(k)
            triples.append((m, y, k))
    pair_to_k[(m, y)] = allowed
assert len(triples) == 34
assert [(m, y, pair_to_k[(m, y)]) for m, y in pairs] == [
    (d["m"], d["y"], d["k_tested"]) for d in EXPECTED_PAIR_SUMMARY]

# The f_t caps are computed as exact integer logarithms of 3^t.
p3 = [1]
for _ in range(U):
    p3.append(p3[-1] * 3)
caps = [z.bit_length()-1 for z in p3[:-1]]
assert caps[0] == 0 and len(caps) == U

def head_bound(length, weight, start, end):
    odd, x64, bits = heads[start]
    r, v = length-H, weight-odd
    assert H < length and 0 <= v <= r
    assert weight-1 < U and odd <= weight
    assert caps[weight-1] < length
    positions = [j for j, b in enumerate(bits) if b == "1"]
    assert all(j <= caps[t] for t,j in enumerate(positions))
    assert v == 0 or caps[odd] >= H
    needed = (1 << r)*end - p3[v]*x64
    lower = p3[v] - (1 << v)
    # Independent direct remaining-tail Horner, not QUARTZ's F_K-3^v*F_a.
    upper = 0
    for t in range(odd, weight):
        assert caps[t] >= H
        upper = 3*upper + (1 << (caps[t]-H))
    verdict = "LOWER_MISS" if needed < lower else (
        "UPPER_MISS" if needed > upper else "PASS_HULL")
    return {"verdict":verdict,"r":r,"v":v,"x64":x64,"head_odds":odd,
            "needed_lower_gap":needed-lower,"upper_gap":upper-needed}

remaining, misses = [], []
return_upper_fail = connector_fail = 0
for m, y, k in triples:
    conn = head_bound(P*k, Q*k, m, y)
    ret = head_bound(N-P*k, U-Q*k, y, m)
    if conn["verdict"] != "PASS_HULL":
        connector_fail += 1
    if ret["verdict"] == "UPPER_MISS":
        return_upper_fail += 1
    if conn["verdict"] == ret["verdict"] == "PASS_HULL":
        remaining.append([m, y, k])
    else:
        assert conn["verdict"] == "PASS_HULL" and ret["verdict"] == "LOWER_MISS"
        margin = ret["needed_lower_gap"]
        assert margin < 0
        misses.append({"m":m,"y":y,"k":k,"r":ret["r"],"v":ret["v"],
            "x64":ret["x64"],"head_odds":ret["head_odds"],
            "negative_margin_bits":(-margin).bit_length(),
            "sha256_decimal":sha_decimal(margin)})
assert connector_fail == return_upper_fail == 0
assert len(remaining) == 28 and len(misses) == 6
assert misses == EXPECTED_MISSES, ("different six or witness fingerprints", misses)
assert remaining == [
    [d["m"],d["y"],k] for d in EXPECTED_PAIR_SUMMARY
    for k in d["k_retained"]]

out = {"status":"PASS","row":[N,U,N-U],"E64_reused":len(E),
       "pair_comparisons":len(E)*(len(E)-1)//2,
       "maximum_cluster":cluster_max,
       "top_guard_floor":numerator*E[-1]//denominator,
       "pairs":[{"m":m,"y":y,"scalar_k":pair_to_k[(m,y)]} for m,y in pairs],
       "head_transitions_revalidated":transition_count,
       "head_endpoints":[{"root":root,"odd":a,"x64":x}
                        for root,(a,x,_) in sorted(heads.items())],
       "same_endpoint_segment_hulls":2*len(triples),
       "connector_failures":connector_fail,
       "return_upper_failures":return_upper_fail,
       "return_lower_failures":misses,
       "remaining_triples":remaining,
       "scope":"Independent exact-necessary finite evidence review; no joined integer cycle, no seam-free exclusion"}
print(json.dumps(out, separators=(",",":"), sort_keys=True))
