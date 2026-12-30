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
        for n in ('ReadFocus+','Readstrip','Dyslexia Reader','Moon+ Reader','Dismantle','FocusBand','ReadEase','Reading Mask','Sensory Ruler','Tint and Track','Ctrl+Alt+R','Ctrl+Alt+↑/↓','Kindle','Google Play','Microsoft Store','EPUB','PDF','Edge','⋮'):
            if n in a and n not in b and not (n=='Reading Mask' and 'rulers-windows' not in p): out.append(f'{p}: missing {n}')
        if sorted(re.findall(r'(?<!\d)(80|12|15|14|2026)(?!\d)',a))!=sorted(re.findall(r'(?<!\d)(80|12|15|14|2026)(?!\d)',b)): out.append(f'{p}: numbers {a[:50]!r} / {b[:50]!r}')
        if a==b and len(a)>25 and not p.endswith(('/app','/updated')): out.append(p+': same as English')
bad=0
for l in sys.argv[1:]:
    o=[]; walk(en,L(l),'',o); bad+=len(o); print(l,'OK' if not o else '\n  '.join(['']+o))
sys.exit(bool(bad))
