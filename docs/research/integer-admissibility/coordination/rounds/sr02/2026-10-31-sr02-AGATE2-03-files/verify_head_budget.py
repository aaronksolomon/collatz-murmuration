"""Fixed saved-head lower-envelope test; no Collatz trajectory is executed."""
from __future__ import annotations
import hashlib, json, platform, resource, signal, sys, time
from pathlib import Path
P=Path(__file__).resolve().parent

def main() -> None:
    started=time.monotonic()
    signal.alarm(20)
    resource.setrlimit(resource.RLIMIT_CPU,(20,20))
    resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
    inp=(P/'e64-input.json').read_bytes()
    assert hashlib.sha1(f'blob {len(inp)}\0'.encode()+inp).hexdigest()=='1ad48fd8f215bde3d521776d5ebf199e9cf26394'
    old=json.loads((P/'connected-receipt.json').read_text())
    hist_raw=(P/'native-histories.json').read_bytes()
    assert hashlib.sha256(hist_raw).hexdigest()==old['native_history_sha256']
    histories=json.loads(hist_raw)
    E=json.loads(inp)['survivors']; assert len(E)==70
    n,u,h=10456,6597,64
    D=2**n-3**u
    output=[]
    for m in E:
        s=histories[str(m)]
        assert len(s)==65 and s[0]==m
        a=sum(x&1 for x in s[:-1]); v=u-a
        rho=2**h*s[-1]-3**a*m
        assert 41<=a<=64 and rho>0 and v>0
        positions=[j for j,x in enumerate(s[:-1]) if x&1]
        # A second exact expression validates the saved-head numerator only.
        assert rho==sum(3**(a-1-t)*2**j for t,j in enumerate(positions))
        required=D*m
        prefix=3**v*rho
        lower=prefix+2**h*(3**v-2**v)
        margin=required-lower
        output.append({'m':m,'a':a,'endpoint64':s[-1],'rho_head_hex':hex(rho),'required_minus_lower_hex':hex(margin),'margin_sign':(margin>0)-(margin<0),'lower_root_ceiling':(lower+D-1)//D,'prefix_already_exceeds_budget':prefix>=required})
    result={'status':'COMPLETE_FIXED_SAVED_HEAD_BUDGET','row':[n,u],'head_length':h,'root_count':70,'new_native_transitions':0,'excluded_roots':[r['m'] for r in output if r['margin_sign']<0], 'passing_roots':[r['m'] for r in output if r['margin_sign']>=0], 'prefix_only_rejections':[r['m'] for r in output if r['prefix_already_exceeds_budget']], 'records':output,'input_sha256':hashlib.sha256(inp).hexdigest(),'history_sha256':hashlib.sha256(hist_raw).hexdigest(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-started,'python':sys.version,'platform':platform.platform(),'scope':'Author-run saved-data arithmetic; exact lower envelope only; passage is not native middle attainment.'}
    (P/'head-budget-receipt.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ['status','excluded_roots','prefix_only_rejections','elapsed_seconds']},sort_keys=True),flush=True)
    print(json.dumps([{'m':r['m'],'a':r['a'],'lower_ceiling':r['lower_root_ceiling'],'sign':r['margin_sign']} for r in output[:12]],sort_keys=True),flush=True)
if __name__=='__main__': main()
