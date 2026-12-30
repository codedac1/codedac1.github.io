# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-floating-calculator-apps-android"; S="floating-calculator-over-other-apps-android"
D="2026-12-30"
en={"new":{A:{"app":"floatcalc","updated":D,
"title":"Floating calculator apps for Android compared: 8 apps, converters, ads and built-in options",
"desc":"FloatCalc+, MiniCalculator, QuickCalc, FloatCalculator, Floating Apps and three more compared: which convert currency, which have no ads, and when your phone's own pop-up window is enough.",
"intro":"All eight apps keep a calculator on top of the app you are using. For converting prices and units in the same window, choose FloatCalc+ or FloatCalculator. For a calculator that is completely free with no ads, choose Floating Calculator: Popup. For scientific functions, choose QuickCalc, and for designing your own keypad, MiniCalculator. If you only need this now and then, try the pop-up view on a Samsung phone or app bubbles on Android 17 first. Neither needs an extra app.",
"sections":[
{"h":"Who wrote this","p":["We make FloatCalc+, one of the apps below. The facts about the other apps come from their Google Play listings, checked on December 30, 2026. \"Not stated\" means the listing does not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","What stands out","Converters","Ads","Paid version"],"rows":[
["Floating Apps (multitasking)","10M+","A calculator among 41 floating mini apps","Not stated","Yes","Separate full version"],
["Calculator - Floating Widget","1M+","Tax, discount and memory keys, history, floating widget","Not stated","Yes","Plug-in that removes ads"],
["Floating Calculator (AptApps)","100K+","Small and simple, resizable; last updated in 2019","Not stated","No","None"],
["MiniCalculator: Floating Popup","10K+","Design your own keypad, tape mode, pinch to resize","Units, 8 categories","Yes","In-app purchases"],
["FloatCalc+ (ours)","1K+","Calculator, units and currency in one window; starts from a number you select","Units and 30+ currencies","Yes, in the free version","Pro, by subscription or one-time"],
["Floating Calculator: Popup (Ounce Works)","1K+","Compares the unit price of 2 to 4 products","Not stated","No","None, all features free"],
["QuickCalc: Floating Calculator","500+","Basic, shopping and scientific calculators, several open at once","Not stated","Yes, but not on the floating calculator","None"],
["FloatCalculator (Morrowware)","100+","Calculator with converters, history and notes","Units, currency and time zones","No","Pro, by subscription or one-time"]]}},
{"h":"Which one fits you","p":[
"Prices in another currency while you shop or book: FloatCalc+ or FloatCalculator. In FloatCalculator the free version uses preset pairs and Pro lets you choose. In FloatCalc+ some currencies and unit categories are part of Pro.",
"A number is already on the screen: FloatCalc+. Select the number in another app, tap \"Calculate with FloatCalc+\", and the calculator opens with it.",
"Which pack is cheaper: Floating Calculator: Popup compares up to four products by unit price.",
"No ads at all: Floating Calculator: Popup, FloatCalculator or the AptApps calculator.",
"Sines, logarithms and powers: QuickCalc.",
"Your own colors, photo background and key layout: MiniCalculator, or QuickCalc for the keys.",
"Notes, a browser and a PDF viewer in floating windows as well: Floating Apps."]},
{"h":"Try the built-in way first","p":[
"Samsung Galaxy: open Recents, tap the icon of the Calculator app and choose Open in pop-up view. You can move and resize the window.",
"Android 17: touch and hold the Calculator icon and choose the option to open it as a bubble. Google says the update reaches devices at different times. A bubble folds into a small icon when you tap outside it, so you open it again for each calculation.",
"A floating calculator app is worth installing when you go back and forth a lot, because its window stays open while you scroll and tap in the app underneath."]},
{"h":"Where FloatCalc+ is weaker","p":["The free version shows ads, and some currencies, unit categories, themes and the full history are part of Pro. It has no scientific functions such as sine or logarithm, no unit price comparison, and it shows one calculator at a time. Exchange rates are the European Central Bank's daily reference rates, not live market rates. There is no iPhone version."]},
{"h":"How to start with FloatCalc+","p":[],"steps":["Install FloatCalc+ from Google Play and allow \"Display over other apps\".","Turn on the floating calculator in the app, or from the Quick Settings tile or the home screen widget, and drag it where it covers nothing you need.","Tap ⌄ to fold it into an icon, or into a title chip that shows the current result, when you need the space."]}],
"faq":[
{"q":"What is the best floating calculator app for Android?","a":"Choose by what you calculate. FloatCalc+ and FloatCalculator put unit and currency converters in the same app, Floating Calculator: Popup is free without ads and compares prices, and QuickCalc has scientific functions."},
{"q":"Can I keep a calculator on top of other apps on a Samsung phone without installing anything?","a":"Yes. Open the Calculator, go to Recents, tap its icon and choose Open in pop-up view. The window can be moved and resized. Install an app only if you want converters, a history or a window that opens from the text you select."},
{"q":"Is there a floating calculator without ads?","a":"Yes. Google Play shows no ads label for Floating Calculator: Popup, FloatCalculator and the AptApps calculator. QuickCalc has ads but says none appear on the floating calculator. FloatCalc+ removes ads in Pro."},
{"q":"Why does my floating calculator not appear over an app?","a":"Check the \"Display over other apps\" permission in your phone's settings first. If it works in other apps, the app you are in may be hiding overlays. Since Android 12, an app can do this on its own screens for security, for example where you enter a payment."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"Option 1: the windows your phone already has","p":[
"Split screen: open the recent apps screen, choose split screen for one app and pick the Calculator for the other half. It works, but each app gets only half of the screen.",
"Pop-up view on Samsung Galaxy: open Recents, tap the Calculator's icon and choose Open in pop-up view.",
"App bubbles on Android 17: touch and hold the Calculator icon and choose the option to open it as a bubble. It folds into a small icon when you tap outside it."]},
{"h":"Option 2: a floating calculator","p":["FloatCalc+ (our app) is a calculator window that floats over any app and stays open while you use the app underneath. The calculator, unit converter and currency converter share one window and one keypad. Drag it anywhere, and fold it into an icon at the screen edge or a title chip that shows the result when you need the space."],
"steps":["Install FloatCalc+ from Google Play and allow \"Display over other apps\".","Open the floating calculator from the app, the Quick Settings tile or the home screen widget, and drag it where it doesn't cover what you need.","Type the expression on the keypad. The result appears as you type. To use a number from another app, select it and tap “Calculate with FloatCalc+”. Long-press the result to copy it.","Switch to the unit or currency converter in the same window. Exchange rates come from the European Central Bank, refresh daily and keep working offline."]},
{"h":"What you get","p":["Besides the calculator, FloatCalc+ converts between 30+ currencies and across length, weight, temperature, area, volume, speed and time, and comes with 8 color themes. You can choose how many decimal places results show. Some currencies, unit categories and themes and the full history are part of Pro, which also removes ads."]}]}}}
ko={"new":{A:{"app":"floatcalc","updated":D,
"title":"안드로이드 플로팅 계산기 앱 8가지 비교: 환율·단위 변환, 광고, 기본 기능",
"desc":"FloatCalc+, MiniCalculator, QuickCalc, FloatCalculator, Floating Apps 등 8가지를 비교했습니다. 환율 변환이 되는 앱, 광고가 없는 앱, 휴대폰 기본 팝업 창으로 충분한 경우를 확인하세요.",
"intro":"여덟 가지 모두 쓰던 앱 위에 계산기를 띄웁니다. 같은 창에서 가격과 단위를 변환하려면 FloatCalc+나 FloatCalculator가 맞습니다. 광고 없이 전부 무료인 계산기를 원한다면 Floating Calculator: Popup을 고르세요. 공학용 함수가 필요하면 QuickCalc, 키패드를 직접 꾸미고 싶다면 MiniCalculator가 있습니다. 가끔만 쓴다면 삼성 폰의 팝업 화면이나 Android 17의 앱 버블부터 써 보세요. 둘 다 앱을 따로 설치하지 않아도 됩니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 FloatCalc+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 소개 글에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","특징","변환기","광고","유료판"],"rows":[
["Floating Apps (multitasking)","1000만+","플로팅 미니 앱 41가지 가운데 하나가 계산기","표시 없음","있음","별도의 정식판"],
["Calculator - Floating Widget","100만+","세금·할인·메모리 키, 기록, 플로팅 위젯","표시 없음","있음","광고를 없애는 플러그인"],
["Floating Calculator (AptApps)","10만+","작고 단순함, 크기 조절 가능, 마지막 업데이트 2019년","표시 없음","없음","없음"],
["MiniCalculator: Floating Popup","1만+","키패드 직접 꾸미기, 테이프 모드, 두 손가락으로 크기 조절","단위 8개 분류","있음","인앱 구매"],
["FloatCalc+ (저희 앱)","1000+","계산기·단위·환율이 한 창에, 선택한 숫자로 바로 시작","단위와 30개 이상의 통화","무료판에 있음","Pro, 구독 또는 한 번 결제"],
["Floating Calculator: Popup (Ounce Works)","1000+","상품 2~4개의 단위 가격 비교","표시 없음","없음","없음, 모든 기능 무료"],
["QuickCalc: Floating Calculator","500+","기본·쇼핑·공학용 계산기, 여러 개 동시에 열기","표시 없음","있음, 떠 있는 계산기에는 없음","없음"],
["FloatCalculator (Morrowware)","100+","변환기와 기록, 메모가 있는 계산기","단위·통화·시간대","없음","Pro, 구독 또는 한 번 결제"]]}},
{"h":"나에게 맞는 앱은","p":[
"쇼핑이나 예약을 하면서 외국 돈 가격을 바꿔 보고 싶다면: FloatCalc+ 또는 FloatCalculator. FloatCalculator는 무료판에서 정해진 짝만 쓰고 Pro에서 직접 고릅니다. FloatCalc+는 일부 통화와 단위 분류가 Pro에 들어 있습니다.",
"화면에 이미 있는 숫자로 계산하고 싶다면: FloatCalc+. 다른 앱에서 숫자를 선택하고 \"FloatCalc+로 계산\"을 누르면 그 숫자가 들어간 계산기가 열립니다.",
"어느 묶음이 더 싼지 알고 싶다면: Floating Calculator: Popup이 상품을 네 개까지 단위 가격으로 비교합니다.",
"광고가 전혀 없는 앱을 원한다면: Floating Calculator: Popup, FloatCalculator, AptApps 계산기.",
"사인, 로그, 거듭제곱이 필요하다면: QuickCalc.",
"색, 사진 배경, 키 배치를 직접 정하고 싶다면: MiniCalculator, 키만 바꾸려면 QuickCalc도 됩니다.",
"메모, 브라우저, PDF 뷰어도 떠 있는 창으로 쓰고 싶다면: Floating Apps."]},
{"h":"기본 기능부터 써 보세요","p":[
"삼성 갤럭시: 최근 앱 화면을 열고 계산기 앱의 아이콘을 누른 뒤 '팝업 화면으로 보기'를 고르세요. 창을 옮기고 크기를 바꿀 수 있습니다.",
"Android 17: 계산기 아이콘을 길게 누르고 버블로 여는 항목을 고르세요. Google은 기기마다 업데이트 시기가 다르다고 안내합니다. 버블은 바깥을 누르면 작은 아이콘으로 접히므로 계산할 때마다 다시 열어야 합니다.",
"두 화면을 자주 오간다면 플로팅 계산기 앱을 설치할 만합니다. 아래 앱을 스크롤하고 누르는 동안에도 창이 열린 채로 있기 때문입니다."]},
{"h":"FloatCalc+가 부족한 점","p":["무료판에는 광고가 있고, 일부 통화와 단위 분류, 테마, 전체 계산 기록은 Pro에 들어 있습니다. 사인이나 로그 같은 공학용 함수와 단위 가격 비교는 없고, 계산기는 한 번에 하나만 띄웁니다. 환율은 유럽중앙은행이 하루 한 번 내는 기준 환율이며 실시간 시세가 아닙니다. 아이폰 버전은 없습니다."]},
{"h":"FloatCalc+ 시작하기","p":[],"steps":["Google Play에서 FloatCalc+를 설치하고 \"다른 앱 위에 표시\"를 허용합니다.","앱이나 빠른 설정 타일, 홈 화면 위젯에서 플로팅 계산기를 켜고, 필요한 내용을 가리지 않는 곳으로 끌어 둡니다.","자리가 필요하면 ⌄를 눌러 아이콘이나 지금 결과가 보이는 제목 칩으로 접습니다."]}],
"faq":[
{"q":"안드로이드 플로팅 계산기 앱은 무엇이 좋나요?","a":"무엇을 계산하는지에 따라 고르세요. FloatCalc+와 FloatCalculator는 단위와 환율 변환기가 같은 앱에 있습니다. Floating Calculator: Popup은 광고 없이 무료이고 가격을 비교해 줍니다. QuickCalc에는 공학용 함수가 있습니다."},
{"q":"삼성 폰에서 앱을 설치하지 않고 계산기를 다른 앱 위에 띄울 수 있나요?","a":"네. 계산기를 연 다음 최근 앱 화면에서 계산기 아이콘을 누르고 '팝업 화면으로 보기'를 고르세요. 창을 옮기고 크기를 바꿀 수 있습니다. 변환기나 계산 기록, 선택한 숫자로 바로 여는 기능이 필요할 때만 앱을 설치하면 됩니다."},
{"q":"광고 없는 플로팅 계산기가 있나요?","a":"있습니다. Floating Calculator: Popup, FloatCalculator, AptApps 계산기는 Google Play에 광고 표시가 없습니다. QuickCalc는 광고가 있지만 떠 있는 계산기에는 나오지 않는다고 적혀 있습니다. FloatCalc+는 Pro에서 광고가 없어집니다."},
{"q":"플로팅 계산기가 어떤 앱 위에서는 안 보여요. 왜 그런가요?","a":"먼저 휴대폰 설정에서 \"다른 앱 위에 표시\" 권한을 확인하세요. 다른 앱 위에서는 잘 보인다면 지금 쓰는 앱이 오버레이를 숨기고 있을 수 있습니다. Android 12부터는 결제 화면처럼 보안이 필요한 화면에서 앱이 오버레이를 숨길 수 있습니다."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"방법 1: 휴대폰에 이미 있는 창","p":[
"화면 분할: 최근 앱 화면에서 한 앱의 화면 분할을 고르고 나머지 절반에 계산기를 여세요. 되긴 하지만 각 앱이 화면의 절반밖에 쓰지 못합니다.",
"삼성 갤럭시의 팝업 화면: 최근 앱 화면에서 계산기 아이콘을 누르고 '팝업 화면으로 보기'를 고르세요.",
"Android 17의 앱 버블: 계산기 아이콘을 길게 누르고 버블로 여는 항목을 고르세요. 바깥을 누르면 작은 아이콘으로 접힙니다."]},
{"h":"방법 2: 플로팅 계산기","p":["FloatCalc+(저희 앱)는 어떤 앱 위에든 떠 있고, 아래 앱을 쓰는 동안에도 열린 채로 있는 계산기 창입니다. 계산기·단위 변환기·환율 변환기가 한 창과 한 키패드를 함께 씁니다. 원하는 곳으로 끌어 둘 수 있고, 자리가 필요하면 화면 가장자리의 아이콘이나 결과가 보이는 제목 칩으로 접을 수 있습니다."],
"steps":["Google Play에서 FloatCalc+를 설치하고 '다른 앱 위에 표시'를 허용합니다.","앱이나 빠른 설정 타일, 홈 화면 위젯에서 플로팅 계산기를 열고 필요한 내용을 가리지 않는 곳으로 끌어 둡니다.","키패드로 식을 입력하세요. 입력하는 동안 결과가 바로 나옵니다. 다른 앱의 숫자를 쓰려면 숫자를 선택하고 'FloatCalc+로 계산'을 누르세요. 결과를 길게 누르면 복사됩니다.","같은 창에서 단위·환율 변환기로 바꿉니다. 환율은 유럽중앙은행 자료로 매일 갱신되고 오프라인에서도 동작합니다."]},
{"h":"주요 기능","p":["계산기 말고도 FloatCalc+는 30개 이상의 통화와 길이·무게·온도·넓이·부피·속도·시간을 변환하고, 색 테마 8가지를 제공합니다. 결과에 보일 소수 자릿수도 정할 수 있습니다. 일부 통화·단위 분류·테마와 전체 계산 기록은 Pro에 들어 있고, Pro에서는 광고도 없어집니다."]}]}}}
#MD
def art(k,g,tag=""):
    o=[f"## {tag}{g.get('title',k)}",f"`{k}`",""]
    if "intro" in g: o+=[g["intro"],""]
    for s in g["sections"]:
        o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
        if "table" in s:
            t=s["table"]; assert all(len(r)==len(t["head"]) for r in t["rows"])
            o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
        o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
    if "faq" in g: o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    return o
def md(d): return "\n".join([x for k,g in d["new"].items() for x in art(k,g)]+[x for k,g in d["edit"].items() for x in art(k,g,"(edit) ")])
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko); print("ok")
