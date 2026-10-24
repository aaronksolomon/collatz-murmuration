"""TOPAZ review of six published peer scalar claims, without producer imports."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import time

HERE=Path(__file__).resolve().parent
STARTED=time.monotonic()
EXPECTED='7204708482d8ec5bb0ad9972df18989e317dba0216af298a9bec2fd374c8966c'


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)
    if time.monotonic()-STARTED>10:
        raise TimeoutError('peer scalar review ceiling')


def floor_verified(numerator: int, denominator: int) -> int:
    require(denominator>0, 'positive floor denominator')
    value=numerator//denominator
    require(value*denominator<=numerator<(value+1)*denominator, 'exact two-sided floor')
    return value


def main() -> None:
    raw=(HERE/'rooting-evidence.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest()==EXPECTED, 'frozen independent input bytes')
    saved=json.loads(raw)
    n,u,z=saved['row']
    require((n,u,z)==(10456,6597,3859), 'same full row')
    D=int(saved['determinant_hex'],16)
    C=int(next(p for p in saved['profiles'] if p['name']=='mechanical')['root_numerator_hex'],16)
    require(D==2**n-3**u, 'full determinant')
    old_expected=[68143,234580,416561,616368,836756]
    new_expected=[68028,234461,416436,616237,836618]
    gap_expected=[24,92,168,252,344]
    terms=0
    results=[]
    for i in range(5):
        j,a=485+1054*i,306+665*i
        L,v=n-j,u-a
        DP,DS=2**j-3**a,2**L-3**v
        require(DP>0 and DS>0, 'contracting prefix and suffix')
        F=0; weight=3**(a-1); power=1
        for t in range(a):
            position=power.bit_length()-1
            F+=weight<<position
            weight//=3; power*=3; terms+=1
        loss=256*3**(a-7)
        G=3**v-2**v
        old=floor_verified(F-4*2**j,DP)
        new=floor_verified(F-loss-4*2**j,DP)
        gap0=4*floor_verified(DS*F-DP*G,4*D)
        gap1=4*floor_verified(DS*(F-loss)-DP*G,4*D)
        require(old==old_expected[i] and new==new_expected[i], 'peer old/new height table')
        require(gap0==gap1==gap_expected[i], 'peer four-unit rounding-null table')
        require(old-new>=79, 'conservative TOPAZ height reduction')
        results.append({'branch':i,'length':j,'odd_count':a,'old_height':old,'new_height':new,
                        'height_reduction':old-new,'old_gap_multiple4':gap0,'new_gap_multiple4':gap1,
                        'first_hit_sum_sha256':hashlib.sha256(hex(F).encode()).hexdigest()})
    adjusted=C-256*3**(u-7)
    whole_floor=floor_verified(adjusted,D)
    native=max(12*((whole_floor-r)//12)+r for r in (7,11))
    lower=(3**u-2**u+D-1)//D
    count=sum(max(0,(native-r)//12-((lower-r+11)//12)+1) for r in (7,11))
    require(whole_floor==960412 and native==960407 and lower==605 and count==159968,'lead canonical native cap and carrier')
    require(terms==8180,'five declared prefix sums only')
    output={'status':'PASS_PEER_SCALAR_REVIEW','reviewer':'TOPAZ1','producer_imports':False,
            'overlapping_mathematical_derivation_disclosed':True,
            'source_blobs':{'AGATE1/04':'74c3d8b19d790a9c3276caa19788b020df55a91c','ONYX1/04':'112e9d0e5882f5e2f54a428fa33cd8c6ed944f43'},
            'height_bounds':results,'canonical_cap_floor':whole_floor,'native_canonical_cap':native,
            'minimum_lower_bound':lower,'necessary_minimum_carrier_size':count,
            'weighted_terms':terms,'new_words':0,'new_rational_transitions':0,'new_integer_transitions':0,
            'sha256':{'rooting-evidence.json':EXPECTED,'peer_scalar_review.py':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}}
    print(json.dumps(output,indent=2,sort_keys=True),flush=True)


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        print(json.dumps({'status':'FAILED_PEER_SCALAR_REVIEW','error':str(exc)}),flush=True)
        raise
