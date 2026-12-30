import re,html,glob,json,os
B="D:/CodeDAC/"
def resx(p): return {k:html.unescape(v) for k,v in re.findall(r'<data name="([^"]+)"[^>]*>\s*<value>(.*?)</value>',open(p,encoding='utf-8').read(),re.S)}
def xml(p): return {k:html.unescape(v).replace("\\'","'").replace('\\"','"') for k,v in re.findall(r'<string name="([^"]+)"[^>]*>(.*?)</string>',open(p,encoding='utf-8').read(),re.S)}
A={"Rotate+":("Rotate/Rotate",["section_conditions","cond_pick_title","cond_charging","cond_bluetooth","cond_car_dock","cond_desk_dock","mode_landscape","health_bluetooth"]),
"VolumeBooster+":("VolumeBooster/VolumeBooster",["onboarding_done"]),
"FloatCalc+":("FloatCalc/FloatCalc",["process_text_label"])}
W={}
import sys
L="ar de es fil fr hi id it ja ms nl pl pt ru th tr uk vi zh".split()
for l in L:
    o={}
    for n,(p,ks) in A.items():
        e=xml(f"{B}{p}/app/src/main/res/values/strings.xml"); d=f"{B}{p}/app/src/main/res/values-{'in' if l=='id' else l}/strings.xml"
        if not os.path.exists(d): print("없음",l,n); continue
        t=xml(d); o[n]={e[k]:t.get(k) for k in ks}
    for n,(p,ks) in W.items():
        e=resx(B+p+".resx"); c=[x for x in glob.glob(f"{B}{p}.*.resx") if re.search(rf"\.{l}(-[\w]+)?\.resx$",x)]
        t=resx(c[0]) if c else {}; o[n]={e[k]:t.get(k) for k in ks}
        if not c: print("없음",l,n)
    json.dump(o,open(f"gloss_{l}.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
    m=[(n,k) for n,d in o.items() for k,v in d.items() if not v]
    if m: print(l,m)
