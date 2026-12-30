"""py -X utf8 check.py <lang>..."""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));J=lambda p:json.load(open(os.path.join(H,p),encoding='utf-8'))
NAMES="FloatTimer+ FloatCrypto+ PhotoCleaner+ FloatWeb+ AutoStart+ Rotate+ VolumeBooster+ FloatCalc+ FloatPrompter+ Floty|Hourglass|SnapTimer|MultiTimer|CoinMarketCap|OKX|FloatDot|TrenchHQ|BitTab|Finance Toolbar|PrivacyBlur|Redactify|Mask Shot|Greenshot|PDF24|PDFgear|ShareX|Snagit|PowerToys|WindowTop|Flōt|Overlay Browser|MacroDroid|Tasker|Boot Apps|OnStartApps|Wavelet|GOODEV|BIGVU|Floaty|Nano Teleprompter|Elegant Teleprompter|Google Play|Microsoft Store|Android|Windows|Samsung|YouTube|Bluetooth|PDF"
NAMES=sum((x.split(' ') if i==0 else [x] for i,x in enumerate([NAMES.split('+ Floty')[0]+'+']+['Floty']+NAMES.split('|')[1:])),[])
DIG=str.maketrans('٠١٢٣٤٥٦٧٨٩०१२३४५६७८९','01234567890123456789')
nums=lambda s:sorted(re.sub(r'\D','',x) for x in re.findall(r'\d[\d.,\u00a0\u202f]*',s.translate(DIG)))
bad=0
for l in sys.argv[1:]:
    o=[]
    for a,d in J(f'todo_{l}.json').items():
        f=f'tr/{l}_{a}.json'
        if not os.path.exists(os.path.join(H,f)): o.append(f'{a}: no file');continue
        try:t=J(f)
        except Exception as e:o.append(f'{a}: bad JSON {e}');continue
        if set(t)!=set(d): o.append(f'{a}: missing {sorted(set(d)-set(t))} extra {sorted(set(t)-set(d))}')
        for k in set(d)&set(t):
            e,v=d[k]['en'],t[k]
            if not isinstance(v,str) or not v.strip(): o.append(f'{a} {k}: empty');continue
            for n in NAMES:
                if n in e and n not in v: o.append(f'{a} {k}: missing {n}')
            x,y=nums(e),nums(v)
            if x!=y and not re.search(r'\d[KMB]\+|December|\bAM\b|\bPM\b',e): o.append(f'{a} {k}: numbers {x} / {y}')
            if v==e and len(e)>45: o.append(f'{a} {k}: same as English')
            if len(e)>60 and len(v)<len(e)*(.28 if l in('zh','ja') else .55): o.append(f'{a} {k}: suspiciously short')
            if re.search(r'[가-힣]',v): o.append(f'{a} {k}: Korean text')
    bad+=len(o);print(l,'OK' if not o else '\n  '.join(['']+sorted(o)))
sys.exit(bool(bad))
