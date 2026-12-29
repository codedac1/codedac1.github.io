"""번역 검사: py check.py <lang>... — 구조·숫자·이름이 en.json 과 같은지."""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));L=lambda l:json.load(open(os.path.join(H,l+'.json'),encoding='utf-8'))
en=L('en')
def walk(a,b,p,out):
    if type(a)!=type(b): out.append(f'{p}: type'); return
    if isinstance(a,dict):
        if list(a)!=list(b): out.append(f'{p}: keys {set(a)^set(b)}')
        for k in a:
            if k in b: walk(a[k],b[k],p+'/'+k,out)
    elif isinstance(a,list):
        if len(a)!=len(b): out.append(f'{p}: len {len(a)}!={len(b)}')
        for i,(x,y) in enumerate(zip(a,b)): walk(x,y,f'{p}/{i}',out)
    else:
        if not b.strip(): out.append(p+': empty')
        if p.endswith(('/app','/updated')) and a!=b: out.append(p+': changed')
        for n in ('FloatNote+','StickyHover','Side Notes','Nivo','Notezilla','Ferry','Memoit','OneNote','PowerToys','Win+Ctrl+T','Google Drive','Samsung Notes'):
            if n in a and n not in b: out.append(f'{p}: missing {n}')
        if a==b and len(a)>25 and not p.endswith(('/app','/updated')) and 'FloatNote' not in a[:9] and '424 APPS' not in a: out.append(p+': same as English')
bad=0
for l in sys.argv[1:]:
    o=[]; walk(en,L(l),'',o); bad+=len(o); print(l,'OK' if not o else '\n  '.join(['']+o))
sys.exit(bool(bad))
