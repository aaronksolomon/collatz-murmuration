"""Faithful source-body assembly for the maintainer-authorized promotions.

Run once; independent semantic review is required before publication. Historical
sources are never edited. Exact source derivations accompany all selected exports.
"""
from pathlib import Path
import os
import re

ROOT=Path(__file__).resolve().parents[7]
# Locate by repository marker rather than relying on a fragile fixed depth.
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').exists() and (p/'collatz').is_dir())
COORD=ROOT/'docs/research/integer-admissibility/coordination/rounds'


def links(text,src,dest):
    def repl(m):
        url=m[1]
        if '://' in url or url.startswith('#') or url.startswith('/'):
            return m[0]
        path,sep,fragment=url.partition('#')
        absolute=(src.parent/path).resolve()
        return ']('+os.path.relpath(absolute,dest.parent)+(sep+fragment if sep else '')+')'
    return re.sub(r'\]\(([^)]+)\)',repl,text)


def between(text,start,end=None):
    a=text.index(start)
    return text[a:text.index(end,a+len(start)) if end else len(text)].strip()+'\n'


def body(src,end=None,start=None):
    s=src.read_text();a=s.index(start) if start else s.index('\n## ')+1
    return s[a:s.index(end,a) if end else len(s)].strip()+'\n'


def appendix(src,dest,end=None,start=None,title=None):
    b=body(src,end,start)
    # Source labels are local proof labels; preserve formulas and hypotheses.
    return '\n### Complete source derivation: '+(title or src.stem)+'\n\n'+'Source definitions and labels apply locally to this derivation; the adopted statement and corrections above govern its imported scope.\n\n'+links(b,src,dest)


def clean(s):
    s=re.sub(r'Recommend[^\n]*\n','',s)
    s=s.replace('**Proof route and retained fixes.**','**Proof and retained fixes.**').replace('**Proof route.**','**Proof.**')
    return s


cr=COORD/'cr14/2026-10-12-cr14-OTTER14-19-prop.md'
s=cr.read_text()
context=between(s,'## 2. Common context','## A.')
context=context.replace('## 2. Common context and three noninterchangeable source populations','## CR14 common result context — arbitrary assignments override cyclic-orbit defaults')
crcodes={'A':'AOP-R55','B':'AOP-R56','C':'IAHS-R5','D':'IAHS-R6','E':'IAHS-R7','F':'AOP-R57','G':'IAHS-R8','H':'AOP-R58'}


def translate_cr(t):
    for k,v in crcodes.items():
        t=re.sub(r'19\.'+k+r'([0-9]+)',lambda m:v+'.'+m[1],t)
    t=re.sub(r'19\.([123])(?![0-9])',lambda m:'CR14-C'+m[1],t)
    return t


def cr_section(letter,dest):
    i='ABCDEFGH'.index(letter)
    b=between(s,'## '+letter+'.','## '+('ABCDEFGH'[i+1]+'.' if i<7 else '3.'))
    b=re.sub(r'^## '+letter+r'\. (.+)',r'## '+crcodes[letter]+r' — \1',b,count=1)
    status='Proved conditional' if letter in 'CDEG' else 'Proved'
    b=b.split('\n',1)[0]+'\n\n**Status: '+status+'.** Source/assembly reviews are retained in the adoption receipt.\n\n'+b.split('\n',1)[1]
    b=translate_cr(clean(b))
    for old,new in [('A\'s ', 'AOP-R55\'s '),('B\'s ', 'AOP-R56\'s '),('C\'s ', 'IAHS-R5\'s '),('D\'s ', 'IAHS-R6\'s '),('E\'s ', 'IAHS-R7\'s '),('A\'s','AOP-R55\'s')]: b=b.replace(old,new)
    return links(b,cr,dest)


aop=ROOT/'docs/research/integer-admissibility/direct-exclusion/actual-orbit-packing/results/AOP-integrality-results.md'
iahs=ROOT/'docs/research/integer-admissibility/results/IA-height-two-sparse-seam-results.md'
for dest,letters in [(aop,'ABFH'),(iahs,'CDEG')]:
    new='\n\n'+links(translate_cr(context),cr,dest)
    new+='\nReviewed CR14 promotion adopted2026-10-12; this additional context does not alter preceding theorem domains. R3, upper-convergent, real, algebraic and ordinary-integer populations stay distinct.\n\n'
    for k in letters:
        new+=cr_section(k,dest)+'\n'
        if k=='C':
            for name,end,start in [('IBEX14-18-work','## 5.',None),('IBEX14-19-work','## Strongest prior',None),('IBEX14-20-work','## 3.',None),('OTTER14-14-work','## 5.','## 2.')]:
                new+=appendix(COORD/'cr14'/('2026-10-12-cr14-'+name+'.md'),dest,end,start)
        if k=='D':
            for name,end in [('BOBCAT14-22-work','## 6.'),('BOBCAT14-23-work','## Scientific')]:
                new+=appendix(COORD/'cr14'/('2026-10-12-cr14-'+name+'.md'),dest,end)
        if k=='E':
            new+=appendix(COORD/'cr14/2026-10-12-cr14-BOBCAT14-26-work.md',dest,'## 5.')
    old=dest.read_text()
    marker='## Open Boundary' if dest==aop else '## Source-falsifier and review boundary'
    if any('## '+crcodes[k]+' —' in old for k in letters): raise RuntimeError('already assembled')
    old=old.replace(marker,new+'\n'+marker,1)
    # Cross-owner references explicitly identify the adopted destination.
    old=old.replace('import A\'s','import AOP-R55\'s')
    dest.write_text(old)

frsrc=COORD/'fr04/2026-10-12-fr04-MAPLE04-09-prop.md'
frdest=COORD/'fr04/2026-10-12-fr04-CPR1-01-files/results/FR04-results.md'
frdest.parent.mkdir(parents=True,exist_ok=True)
f=frsrc.read_text()
fbody=between(f,'## 2. Common Result Context','## 11.')
fbody=fbody.replace('## 2. Common Result Context','## Common Result Context')
for i in range(1,9):
    fbody=re.sub(r'## [0-9]+\. MP'+str(i)+r' —', '## FR04-R'+str(i)+' —', fbody)
    fbody=fbody.replace('MP'+str(i)+'.','FR04-R'+str(i)+'.')
    fbody=re.sub(r'\bMP'+str(i)+r'\b','FR04-R'+str(i),fbody)
fbody=fbody.replace('MP-C','FR04-C')
fbody=clean(fbody)
# The bounded fixture observation model remains evidence; no source-summary theorem.
fbody=fbody[:fbody.index('### 10.3.')]
fbody=links(fbody,frsrc,frdest)
frdest.write_text('# FR04 — actual selected-source returns and conditional capacity interfaces\n\nDate:2026-10-12. Status: adopted, independently reviewed conditional analytic results.\n\nThis file follows [results-file-standard.md](../../../../../../results-file-standard.md). Its mathematical statements and derivations are the independently accepted MAPLE04/09 assembly, with labels renamed. Hypothetical-cycle context is a premise, not an existence assertion.\n\n'+fbody+'\n## Open boundary\n\nNo uniform occupied-return upper or selected-length/full-row exclusion is proved. Short lengths remain live. H7/H8 and five cell/height populations are nonadditive. Isolated FJ/ROOTGATE runs remain supporting source evidence.\n\n## Source map\n\n'+links('[MAPLE04/09 source](2026-10-12-fr04-MAPLE04-09-prop.md), [independent final assembly review](2026-10-12-fr04-MAPLE04-09-files/reviews/assembly-review.md). Prior source/review register remains Section12 of that frozen assembly.\n',frsrc,frdest))
print('Assembled CR14 eight units with full construction derivations, and FR04 R1–R8')
