"""Assemble proof-bearing RP01 groups from reviewed source derivations."""
from pathlib import Path
import re
import os
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').exists() and (p/'collatz').is_dir())
RP=ROOT/'docs/research/integer-admissibility/coordination/rounds/rp01'
DEST=ROOT/'docs/research/integer-admissibility/results/IA-temporal-information-results.md'


def source(name,start,end):
    p=RP/name;s=p.read_text();a=s.index(start);s=s[a:s.index(end,a) if end else len(s)]
    def link(m):
        url=m[1]
        if '://' in url or url.startswith('#') or url.startswith('/'):return m[0]
        path,sep,frag=url.partition('#')
        return ']('+os.path.relpath((p.parent/path).resolve(),DEST.parent)+(sep+frag if sep else '')+')'
    s=re.sub(r'\]\(([^)]+)\)',link,s)
    s=re.sub(r'\$\$(.*?)\$\$',lambda m:'\n```math\n'+m[1].strip()+'\n```\n',s,flags=re.S)
    s=re.sub(r'\\\[(.*?)\\\]',lambda m:'\n```math\n'+m[1].strip()+'\n```\n',s,flags=re.S)
    s=re.sub(r'\\\((.*?)\\\)',lambda m:'$'+m[1]+'$',s,flags=re.S)
    return s

specs=[
('Temporal edits and local integer-cylinder capacity',[
('2026-10-10-rp01-EIGER01-05-work.md','## 1.','## 4.'),
('2026-10-12-rp01-EIGER01-06-work.md','## 1.','## 4.'),
('2026-10-12-rp01-EIGER01-08-work.md','## EIGER-W6','## Comparison')]),
('Same-coordinate Hamming capacity and finite-effective displacement',[
('2026-10-12-rp01-EIGER01-12-work.md','## 1.','## 3.')]),
('Eventual Wu–Wang row bound and scoped entropy exclusion',[
('2026-10-12-rp01-EIGER01-14-work.md','## 1.','## 4.'),
('2026-10-12-rp01-EIGER01-15-work.md','## 1.','## 4.')]),
('Universal support footprint under distinguished integer attainment',[
('2026-10-12-rp01-FUJI01-11-rev.md','## 4.','## 5.')]),
('Distinct temporal-sheet and rank-parity-sheet method limits',[
('2026-10-12-rp01-DENALI01-15-work.md','## 1.','## 6.'),
('2026-10-12-rp01-EIGER01-17-work.md','## 1.','## 3.')]),
('Legal isolated Knight-rank geometry and ordered positive costs',[
('2026-10-12-rp01-DENALI01-22-work.md','## 1.','## 3.')])]

text=r'''# IA temporal information and distinguished integer attainment

Date:2026-10-12. Status: reviewed integration candidate.

This file follows [results-file-standard.md](../../results-file-standard.md).
The result groups consolidate the independently source-reviewed RP01 mathematics
selected in DENALI01/31 and independently assembled-join reviewed by HERON14/21.
Source-native lemma labels below are legacy aliases within the named group.
All full-D, primitive, coprime and row-family qualifications are retained.

## Common Result Context

Fix integers $n=u+z$, $0<z<u$, $\gcd(n,u)=1$, $D=2^n-3^u>1$,
and one original maximum-root legal bridge $L_0=L_u=0$, $L_t\ge0$,
$a_t=\lfloor(t+1)z/u\rfloor-\lfloor tz/u\rfloor$,
$g_t=a_t+L_t-L_{t+1}\ge0$. Its physical parity word is
$w(L)=\prod_t1\,0^{g_t}$; all Hamming comparisons use its original alignment.
Write $M=\max L_t$ and $\Lambda=2^n/3^u$.

Imported [IA-R1.7](ia-canonical-results.md#ia-r17--cyclic-obstruction-and-canonical-carry-class)
supplies a positive integer orbit only under the distinguished condition
$D\mid\rho(L)$. Coprimality gives a primitive word. Without that condition,
legal word/rational data supply no integer phase-cylinder injectivity.
Imported IA-R2.0/27/28/36 supply the original Green/lift bounds and the finite
mechanical cap $m_{\rm mech}<0.211n^{14.3}$; the eventual Wu–Wang refinement
below never replaces that finite bound with an unevaluated numerical onset.
Source definitions repeated inside proofs refine this common context.

'''
alltags={}
parts=[]
for i,(title,entries) in enumerate(specs,1):
    group=f'IATI-R{i}'
    part=f'## {group} — {title}\n\n**Status: Proved conditional.** Legal combinatorial clauses do not assume full-D; every integer occupancy clause explicitly does. External Wu–Wang theorem is imported proved, with local consequences derived below.\n\n**Bound Result.** The displayed quantified bounds and named family exclusions below are the adopted statements; proofs follow in the same source-derived sections.\n\n'
    for name,start,end in entries:
        s=source(name,start,end)
        for tag in re.findall(r'\\tag\{([^}]+)\}',s):
            alltags.setdefault(tag,group+'.'+tag)
        s=re.sub(r'^## ', '### ',s,flags=re.M)
        part+='\n'+s+'\n'
    parts.append(part)
text+='\n'.join(parts)
tag_pattern='|'.join(re.escape(k) for k in sorted(alltags,key=len,reverse=True))
text=re.sub(r'(?<![A-Za-z0-9.])(?:'+tag_pattern+r')(?![0-9])',lambda m:alltags[m[0]],text)
text=text.replace('FUJI-SUP1 is **new author-derived mathematics pending uninvolved peer semantic review**; it is not independently accepted merely because the premises are.', 'FUJI-SUP1 is independently accepted in DENALI01/30 and the HERON14/21 assembled review; its stated full-D and eventual qualifications remain required.')
text=text.replace('(B1)', '(IATI-R2.E12.4)')
text=text.replace('capacity; candidate proof', 'capacity; independently reviewed proof')
text=text.replace('**candidate conditional import**','**conditional imported consequence**')
text+=r'''
## Open boundary

No generic positive-cycle exclusion or distinguished full-D integer witness is
established. WW onset is unknown numerically. ENT's higher-density corridor is
nonactivation of a necessary test, not an integer survivor. RS2 excludes its
specific regular greedy rank-token path, not arbitrary irregular subsets.
Rank/cost geometry is legal/rational geometry, not repayment equality. All
finite-prefix controls, unselected refinements and isolated finite checks remain
supporting evidence in their source records.

## Source map and independent review

The exact primary statements, strongest-prior comparisons and receipts are in
[DENALI01/31](../coordination/rounds/rp01/2026-10-12-rp01-DENALI01-31-prop.md).
Its unchanged joined scope is independently accepted/restricted in
[HERON14/21](../coordination/rounds/cr14/2026-10-12-cr14-HERON14-21-rev.md).
The printed imported theorem is [Wu and Wang, JNT142 (2014), Theorem1](https://doi.org/10.1016/j.jnt.2014.03.007).
The frozen nine-family canonical baseline retains its own theorem identities;
these new temporal-information groups are distinct source-qualified extensions.
'''
if DEST.exists():
    raise RuntimeError('Do not overwrite the adopted result; this is preserved assembly evidence.')
DEST.write_text(text)
print('Assembled IATI-R1–R6 with full selected source derivations')
