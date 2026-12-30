# -*- coding: utf-8 -*-
"""9개 앱 비교 글 번역 준비: todo_<lang>.json(번역할 문장+기존 번역 참고), gloss_<lang>.json(앱 화면 용어)."""
import json,os,re,glob,html
import xml.etree.ElementTree as ET
H=os.path.dirname(os.path.abspath(__file__));E=os.path.dirname(H);R=os.path.abspath(os.path.join(E,'..','..','..'));I=os.path.join(E,'..','..','i18n','guides')
APPS=dict(floattimer='FloatTimer',floatcrypto='FloatCrypto',photocleaner='PhotoCleaner',floatweb='FloatWeb',autostart='AutoStart',rotate='Rotate',volumebooster='VolumeBooster',floatcalc='FloatCalc',floatprompter='FloatPrompter')
LANGS='ar de es fil fr hi id it ja ms nl pl pt ru th tr uk vi zh'.split()
J=lambda p:json.load(open(p,encoding='utf-8'))
def walk(o,p=()):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+(i,))
    else: yield p,o
def get(o,p):
    try:
        for k in p:o=o[k]
        return o if isinstance(o,str) else None
    except (KeyError,IndexError,TypeError): return None
def res(repo,lang):
    out={}
    d='values' if lang=='en' else 'values-'+{'id':'in'}.get(lang,lang)
    for f in glob.glob(f'{R}/{repo}/**/src/main/res/{d}/strings*.xml',recursive=True):
        for s in ET.parse(f).getroot().iter('string'):
            out['a:'+s.get('name')]=''.join(s.itertext()).replace("\\'","'").replace('\\"','"').strip()
    suf='' if lang=='en' else '.'+{'zh':'zh-Hans'}.get(lang,lang)
    for f in glob.glob(f'{R}/{repo}Win/src/*/Resources/AppStrings{suf}.resx'):
        for s in ET.parse(f).getroot().iter('data'):
            out['w:'+s.get('name')]=(s.findtext('value') or '').strip()
    return out
def plan(lang,LE,LX):
    """(app, path, en) 목록과 자동으로 채워지는 값"""
    todo,auto=[],{}
    common={}
    for sl in LE:
        if sl.startswith('compare-') and sl in LX:
            for p,v in walk(LE[sl]):
                t=get(LX[sl],p)
                if t and len(v)<40: common.setdefault(v,t)
    for a in APPS:
        d=J(f'{E}/{a}_ai_20261230/en.json')
        for sec in('new','edit'):
            for sl,x in d[sec].items():
                m={v:p for p,v in walk(LE[sl])} if sec=='edit' else {}
                for p,v in walk(x):
                    key=(a,sec,sl)+p
                    if p[-1] in('app','updated') or not re.search('[A-Za-z]',v): auto[key]=v;continue
                    if v in m:
                        t=get(LX[sl],m[v])
                        if t: auto[key]=t;continue
                    if v in common: auto[key]=common[v];continue
                    old=get(LE[sl],p) if sec=='edit' else None
                    todo.append((key,v,(old,get(LX[sl],p)) if old else None))
    return todo,auto
if __name__=='__main__':
    LE=J(f'{I}/en.json')['guides']; RE={a:res(r,'en') for a,r in APPS.items()}
    for l in LANGS:
        LX=J(f'{I}/{l}.json')['guides']; todo,auto=plan(l,LE,LX)
        out,seen={},{}
        n=0
        for key,v,old in todo:
            a=key[0]
            if v in seen: continue
            n+=1; seen[v]=1
            e={'en':v}
            if old and old[1]: e['old_en'],e['old_tr']=old
            out.setdefault(a,{})[f'{n:03d}']=e
        json.dump(out,open(f'{H}/todo_{l}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
        g={}
        for a,r in APPS.items():
            txt='\n'.join(v for k,v,_ in todo if k[0]==a); T=res(r,l); gg={}
            for k,v in RE[a].items():
                if 3<=len(v)<=45 and v[0].isupper() and k in T and re.search(r'(?<!\w)'+re.escape(v)+r'(?!\w)',txt):
                    gg.setdefault(v,[]); 
                    if T[k] not in gg[v]: gg[v].append(T[k])
            g[a]={k:' | '.join(v) for k,v in gg.items()}
        json.dump(g,open(f'{H}/gloss_{l}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
        print(l,n,sum(len(x['en']) for y in out.values() for x in y.values()),sum(map(len,g.values())))
