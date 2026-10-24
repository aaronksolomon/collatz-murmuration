"""One saved 64-bit head: exact cylinder admission, no trajectory generation."""
from __future__ import annotations
import base64
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import zlib

HERE=Path(__file__).resolve().parent
STARTED=time.monotonic()
# Exact previously certified enclosure from CPR1/01 parameters.json.
CERT_LO=Fraction('3813709738266142020043234170377857531145912542617672098264608753015466777212332454336250727106083191811155686327163174625939804723426493771566279276320792316025910980334625833789677820723197133918445358566620715633854919159897933113558438733/2406182945357324425839876652280085684097817437268005515224910668538787709140840338844144839916044502842720367215428422412221836205441060243232056097064427379431208412283306453474469279684317881354688629867040030544762357264644980505304891392')
CERT_HI=Fraction('635618289711023670007205695062976255190985423769612016377434794557580761489983566070846773180074863730118678391896479721028385828750155149925356631939208848045359169043954498234849780881277674680281772337769453367808399835620893275605431643/401030490892887404306646108713347614016302906211334252537485111423131284856806723140690806652674075679447575644393836854150111417631218596011056004973159005357835528838028094413350728638927566452444371165634325806638345063059127542829023232')


def require(ok: bool, label: str) -> None:
    if not ok:
        raise ValueError(label)
    if time.monotonic()-STARTED>10:
        raise TimeoutError('fixed head wall ceiling')


def main() -> None:
    lo,hi=Fraction('1.5849625'),Fraction('1.58496251')
    require(lo<CERT_LO<CERT_HI<hi,'coarse rational enclosure from certified source')
    bounds=[]
    for k in range(10):
        n,u=485+1054*k,306+665*k
        elo,ehi=n-u*hi,n-u*lo
        require(Fraction('0.00084959')<=elo<ehi<=Fraction('0.001475'),'subblock detuning bounds')
        bounds.append({'k':k,'length':n,'odd_count':u,'epsilon_lower':str(elo),'epsilon_upper':str(ehi)})
    require(Fraction('0.001475')<2*Fraction('0.00084959'),'uniform detuning ratio below two')
    raw=(HERE/'rooting-evidence.json').read_bytes()
    require(hashlib.sha256(raw).hexdigest()=='7204708482d8ec5bb0ad9972df18989e317dba0216af298a9bec2fd374c8966c','saved evidence hash')
    saved=json.loads(raw)
    record=next(x for x in saved['profiles'] if x['name']=='mechanical')
    head=zlib.decompress(base64.b85decode(record['word_b85_zlib'])).decode()[:64]
    positions=[(3**t).bit_length()-1 for t in range(42)]
    require(head==''.join('1' if j in positions else '0' for j in range(64)),'same first-hit head')
    for k in range(5):
        n,u=485+1054*k,306+665*k
        require([n*t//u for t in range(42)]==positions,'five head floor identities')
    height=saved['canonical_mechanical_root_floor']
    constant,odds,residue=0,0,0
    addresses=[]
    for length,bit in enumerate(head,1):
        if bit=='1':
            constant=3*constant+(1<<(length-1))
            odds+=1
        modulus=1<<length
        direct=(-constant*pow(3**odds,-1,modulus))%modulus
        lifts=[r for r in (residue,residue+(modulus//2)) if (3**odds*r+constant)%modulus==0]
        require(lifts==[direct],'two-lift versus modular-inverse residue')
        residue=direct
        positive=residue or modulus
        addresses.append({'length':length,'odd_count':odds,'constant':constant,
                          'residue':residue,'least_positive':positive,'cap_pass':positive<=height})
    failure=next((r for r in addresses if not r['cap_pass']),None)
    output={'status':'COMPLETE_AUTHOR_CHECK','head64':head,'head_floor_positions':positions,
            'height_cap':height,'addresses':addresses,'first_cap_failure':failure,
            'coarse_log_enclosure':['1.5849625','1.58496251'],'subblock_detuning_bounds':bounds,
            'scope':{'full_word_generation':0,'trajectory_generation':0,'shared_prefix_lengths':64,'dyadic_lift_checks':128,'subblock_position_checks':210},
            'sha256':{'rooting-evidence.json':hashlib.sha256(raw).hexdigest(),'shared_prefix.py':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
            'independent_noncoauthor_review':False}
    print(json.dumps(output,indent=2,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
