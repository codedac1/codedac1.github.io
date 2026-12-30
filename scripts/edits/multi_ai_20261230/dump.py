"""전체 결과를 메모리에서 만들어 내려받기 표기·짧은 칸을 본다"""
import sys;sys.path[:0]=['.','multi_ai_20261230']
import prep,re
LE=prep.J(f'{prep.I}/en.json')['guides']
for l in prep.LANGS:
    LX=prep.J(f'{prep.I}/{l}.json')['guides']; todo,auto=prep.plan(l,LE,LX);T={}
    try:
        for a,d in prep.J(f'multi_ai_20261230/todo_{l}.json').items():
            t=prep.J(f'multi_ai_20261230/tr/{l}_{a}.json')
            for k,e in d.items():T[e['en']]=t[k]
    except FileNotFoundError: continue
    m={}
    for k,v,_ in todo: m[v]=T[v]
    for a in prep.APPS:
        for p,v in prep.walk(prep.J(f'{a}_ai_20261230/en.json')):
            if (a,)+p in auto: m.setdefault(v,auto[(a,)+p])
    print(l,{k:m[k] for k in sorted(m) if re.fullmatch(r'\d+[KMB]?\+|\d+,\d+\+',k)}, m.get('Yes'),m.get('No'),m.get('Free'),m.get('Not stated'),m.get('App'))
