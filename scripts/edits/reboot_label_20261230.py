# 재부팅 글의 시험 버튼 이름을 앱 표기로 (8개 언어)
import re
R={'ko':('지금 테스트해 보기','지금 시험해 보기'),'ja':('今すぐテスト','今すぐ試す'),'id':('Tes sekarang','Uji sekarang'),'hi':('अभी टेस्ट करें','अभी आज़माएँ'),'zh':('立即测试','立即试一试'),'tr':('“Şimdi test et”e','“Şimdi dene”ye'),'th':('ทดสอบเลย','ทดสอบตอนนี้'),'ar':('اختبره الآن','جرّبه الآن')}
for l,(a,b) in R.items():
    p=f'i18n/guides/{l}.json'; s=open(p,encoding='utf-8',newline='').read()
    i=s.index('"open-app-automatically-after-reboot-android": {'); m=re.search(r'\n    "[a-z0-9-]+": \{',s[i+10:]); j=i+10+m.start() if m else len(s)
    n=s[i:j].count(a); assert n,l
    s=s[:i]+s[i:j].replace(a,b)+s[j:]; open(p,'w',encoding='utf-8',newline='').write(s)
    print(l,n,'다른 글에 남은 수',s.count(a))
