# py -X utf8 check.py [언어...] : 구조·빈 값·영어 그대로·금지어 검사
import json,sys,os,re
H=os.path.dirname(os.path.abspath(__file__)); E=json.load(open(H+"/en.json",encoding="utf-8"))
def walk(o,p=()):
    if isinstance(o,dict):
        for k,v in o.items(): yield from walk(v,p+(k,))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from walk(v,p+(i,))
    else: yield p,o
e=dict(walk(E)); bad=0
for l in sys.argv[1:] or "ar de es fil fr hi id it ja ms nl pl pt ru th tr uk vi zh".split():
    f=f"{H}/tr/{l}.json"
    if not os.path.exists(f): print(l,"파일 없음"); bad+=1; continue
    t=dict(walk(json.load(open(f,encoding="utf-8"))))
    if set(t)!=set(e): print(l,"구조 다름",list(set(e)^set(t))[:5]); bad+=1; continue
    G=json.load(open(f"{H}/gloss_{l}.json",encoding="utf-8")); txt=" ".join(t.values())
    for p,v in e.items():
        w=t[p]
        if p[-1] in("app","updated"):
            if w!=v: print(l,p,"바꾸면 안 됨"); bad+=1
        elif not w.strip() or w==v: print(l,p,"번역 안 됨"); bad+=1
        else:
            for tok in re.findall(r"\b(?:FloatCalc\+|AutoStart\+|Rotate\+|Fully Kiosk Browser|Fully Single App Kiosk|FloatPrompter\+|PhotoCleaner\+|VolumeBooster\+|FloatWeb\+|FloatTimer\+|MacroDroid|PowerToys|Win\+Ctrl\+T|Ctrl\+Alt\+T|AutoEQ|225|Pro)(?![\w])",v):
                if tok not in w and not (tok=="225" and l in("ar","hi")): print(l,p,"빠짐:",tok); bad+=1
        if "—" in w: print(l,p,"em dash"); bad+=1
    for n,d in G.items():
        for k,v in d.items():
            if v and k not in("Settings","Minimize to title chip","Time between apps","Wait before opening") and v.lower() not in txt.lower(): print(l,n,"용어 안 쓰임:",k,"→",v)
print("문제",bad)
