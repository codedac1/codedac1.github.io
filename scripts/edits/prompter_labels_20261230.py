# 옛 프롬프터 글의 메뉴 이름을 앱 표기로 (fr·nl 권한, th 전체 화면)
import re
R=[('fr','Superposition sur d’autres applis','Afficher par-dessus les autres applis'),('nl','Display over other apps','Weergeven over andere apps'),('th','เต็มจอ','เต็มหน้าจอ')]
for l,a,b in R:
    p=f'i18n/guides/{l}.json'; s=open(p,encoding='utf-8',newline='').read(); n=0
    for k in ('teleprompter-over-camera-app-android','compare-teleprompter-apps-android'):
        i=s.index(f'"{k}": {{'); m=re.search(r'\n    "[a-z0-9-]+": \{',s[i+10:]); j=i+10+m.start() if m else len(s)
        c=s[i:j].count(a); n+=c; s=s[:i]+s[i:j].replace(a,b)+s[j:]
    assert n,l; open(p,'w',encoding='utf-8',newline='').write(s); print(l,n)
