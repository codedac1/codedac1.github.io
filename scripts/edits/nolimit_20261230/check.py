"""py -X utf8 check.py <lang>..."""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));J=lambda p:json.load(open(os.path.join(H,p),encoding='utf-8'));bad=0
for l in sys.argv[1:]:
    d,t,o=J(f'todo_{l}.json'),J(f'tr/{l}.json'),[]
    if set(d)!=set(t): o.append(f'ids {set(d)^set(t)}')
    for k in set(d)&set(t):
        e,v=d[k],t[k]
        if v.strip()==e['old_tr'].strip(): o.append(k+': unchanged')
        for n in re.findall(r'\b(?:Pro|Hourglass|Binance|CoinGecko|Boot Apps|FloatTimer|FloatWeb|Rotate|AutoStart|Notezilla|Wavelet)\b',e['new_en']):
            if n not in v: o.append(f'{k}: missing {n}')
        if '30' in re.findall(r'\d+',e['old_en']) and '30' not in re.findall(r'\d+',e['new_en']) and re.search(r'(?<!\d)30(?!\d)',v): o.append(k+': 30 still there')
        if len(v)>len(e['old_tr'])*1.35+25: o.append(k+': suspiciously long')
    bad+=len(o);print(l,'OK' if not o else '\n  '.join(['']+sorted(o)))
sys.exit(bool(bad))
