# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
C="compare-autostart-apps-android"; S="open-app-automatically-after-reboot-android"
D="2026-12-30"
en={"new":{C:{"app":"autostart","updated":D,
"title":"Apps that open other apps at startup on Android: 7 compared for phones, car screens and kiosks",
"desc":"AutoStart App Manager, AutoStart+, Boot Apps, Fully Kiosk, MacroDroid, OnStartApps and Tasker compared: opening apps after a reboot or when the screen wakes, kiosk use, ads and cost.",
"intro":"If you want several apps to open after every restart without paying, start with AutoStart App Manager: its listing says startup launches are free with no limit on the number of apps. For a car head unit that sleeps instead of restarting, choose AutoStart+, which has a Car mode for exactly that. For a wall tablet that should show one app and nothing else, use Fully Kiosk Browser. If opening an app is only one step of a longer routine, use MacroDroid or Tasker.",
"sections":[
{"h":"Who wrote this","p":["We make AutoStart+, one of the apps below. The facts about the other apps come from their Google Play listings and their own help pages, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is by downloads, not by our preference, and alphabetical where the download figures are the same."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","What can open the apps","Several apps in order","Ads","Cost"],"rows":[
["MacroDroid","10M+","Startup, screen on, Bluetooth, time and many other triggers","Yes, you build the steps","Yes, removed in Pro","Free for up to 5 macros, one-time Pro"],
["Tasker","1M+","Startup and many other events","Yes, you build the steps","No","Paid, with a 7-day trial"],
["Fully Kiosk Browser","500K+","Startup","One main app in Single App Mode; more is experimental","No","Free, with a paid PLUS license for kiosk features"],
["AutoStart App Manager","100K+","Startup, first unlock, set time, charging, Wi-Fi","Yes","Yes, removed in Premium","Startup is free; other triggers need Premium"],
["Boot Apps","100K+","Startup","Yes","Yes","Free"],
["AutoStart+ (ours)","10K+","Startup; screen wake with Car mode","Yes, in Pro","Yes, in the free version","Free version for 1 app, and a paid Pro"],
["OnStartApps","10K+","Startup, screen on, unlock","Not stated","No","Free"]]}},
{"h":"Which one fits you","p":[
"A phone or tablet, many apps, no payment: AutoStart App Manager or Boot Apps. Both show ads.",
"A car head unit that sleeps when you turn off the engine: AutoStart+. Car mode opens your apps when the screen wakes after being off for 3 minutes or more, so a short screen-off does not start them again. OnStartApps can also open apps when the screen turns on.",
"A slow device that needs time after starting: AutoStart App Manager can wait between apps. AutoStart+ can do that too in Pro, and MacroDroid and Tasker have a wait step.",
"A home dashboard or a shop tablet that must stay on one app: Fully Kiosk Browser. It can become the Home app and lock the screen to one app with a PIN.",
"An Android TV box: AutoStart App Manager or OnStartApps. Both listings name Android TV. AutoStart+ is made for phones, tablets and car head units.",
"Open an app when Bluetooth connects or when you arrive somewhere: MacroDroid or Tasker."]},
{"h":"Where AutoStart+ is weaker","p":["The free version opens one app after a restart, while AutoStart App Manager and Boot Apps open several for free. Launch delay and the launch banner need Pro. AutoStart+ has no triggers for a set time, charging, Wi-Fi or Bluetooth. It does not lock a tablet to one app, and it is not made for Android TV. The free version shows ads; Pro removes them."]},
{"h":"What Android allows, whichever app you choose","p":[
"Since Android 10, an app in the background may not open a screen on its own. \"Display over other apps\" is one of the exceptions, which is why most startup apps ask for it. OnStartApps uses the Accessibility service instead.",
"On a device with a PIN, pattern or password, apps like these start their work after the first unlock, not on the lock screen. For a dashboard or kiosk tablet, setting the screen lock to None removes that wait. Do this only where it is safe for anyone to use the tablet.",
"Some brands add their own block. On Xiaomi, OPPO, vivo and HUAWEI phones you may also have to allow the startup app on the phone's Autostart screen. No app can promise the same result on every device, so restart once and check.",
"The Home app is different: the system opens it by itself. That is why kiosk apps ask to become the Home app, and it is the better method when a tablet must always come back to the same screen."]},
{"h":"How to start with AutoStart+","p":[],"steps":["Install AutoStart+ from Google Play and choose the app you want to open.","Allow \"Display over other apps\". On a car head unit that sleeps, also turn on Car mode.","Tap Test it now to try it without restarting. Then restart once and unlock the device to check the real result."]}],
"faq":[
{"q":"What is the best app to automatically open apps after a reboot on Android?","a":"It depends on the device. For several apps on a phone for free, try AutoStart App Manager. For a car head unit that sleeps instead of restarting, AutoStart+ has a Car mode. For a tablet locked to one app, use Fully Kiosk Browser."},
{"q":"Can Android open an app at startup without installing anything?","a":"Android has no general setting for it. Some car units have their own autostart list, so look in the unit's settings first. Otherwise you need a startup app, or a launcher or kiosk app that you set as the Home app."},
{"q":"Why doesn't my navigation app open when I start the car?","a":"Your head unit may be waking from sleep instead of restarting, and an app that only reacts to startup then does nothing. Use one that reacts to the screen turning on, such as AutoStart+ with Car mode or OnStartApps."},
{"q":"How do I make a wall tablet open my dashboard after a power cut?","a":"The tablet has to turn on by itself first, and that depends on the device. After that, Fully Kiosk Browser can start with the tablet and show a web dashboard. If your dashboard is a normal app, use Fully's Single App Mode or a startup app, and set the screen lock to None if it is safe to do so."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"Why it doesn't happen on its own","p":["Since Android 10, apps are not allowed to open screens from the background on their own. An app that should open others after a reboot therefore needs the \"Display over other apps\" permission, and it can only start them once the phone has been unlocked for the first time."]},
{"h":"Before you start: what is restarting your phone?","p":[
"If your apps are closed every morning, the cause may be the auto restart on Samsung Galaxy phones, which restarts the phone while you are not using it. Turning it off can be all you need: go to Settings > Device care > Auto optimization > Auto restart and turn off \"Restart when needed\" and \"Restart on schedule\". Menu names vary by model and software version. Samsung says the phone may still restart sometimes with both off, and restarting does help keep the phone running smoothly, so turning it off isn't always the right call.",
"If you need navigation or music in the car, first check whether your car supports Android Auto: connect the phone and they appear on the car's screen. If the car doesn't support it, or you keep the phone in a mount, an auto-start app is the way to go."]},
{"h":"Set it up with AutoStart+","p":["AutoStart+ (our app) opens the apps you pick after every restart, as soon as you unlock the phone. It needs no root. The free version opens one app; Pro opens as many as you like."],
"steps":["Install AutoStart+ from Google Play and open it.","Choose the apps you want to open after a reboot. You can add more later with the + button. Drag the rows to set which one opens first.","Allow \"Display over other apps\" when asked — without it Android blocks the launch.","Tap Test it now to see what will happen, without restarting the phone.","Restart the phone and unlock it: your apps open in the order you set."]},
{"h":"Car head units and devices that sleep","p":["Many Android head units don't really reboot — they go to sleep when the car is off. Turn on Car mode in AutoStart+ and your apps open again when the screen wakes after being off for 3 minutes or more. Leave it off on a phone you carry."]}],
"faq":[
{"q":"Do I need root to auto start apps on Android?","a":"No. AutoStart+ works without root; it needs the \"Display over other apps\" permission. On Xiaomi, OPPO, vivo and HUAWEI phones, also allow it on the phone's Autostart screen. AutoStart+ takes you there."},
{"q":"Why don't my apps open before I unlock the phone?","a":"Android does not let apps open others until the phone has been unlocked once after a reboot. Your apps open right after you unlock."},
{"q":"Why are my apps closed every morning on my Galaxy phone?","a":"Samsung's auto restart may be restarting the phone while you sleep. You can turn it off in Settings > Device care > Auto optimization > Auto restart, or keep it and let AutoStart+ open your apps again after each restart."}]}}}
ko={"new":{C:{"app":"autostart","updated":D,
"title":"안드로이드를 켤 때 앱을 자동으로 여는 앱 7가지 비교: 휴대폰, 차량 화면, 키오스크",
"desc":"AutoStart App Manager, AutoStart+, Boot Apps, Fully Kiosk, MacroDroid, OnStartApps, Tasker를 비교했습니다. 재부팅 후나 화면이 켜질 때 앱 열기, 키오스크 사용, 광고와 비용을 확인하세요.",
"intro":"재부팅할 때마다 앱 여러 개를 돈을 내지 않고 열고 싶다면 AutoStart App Manager부터 써 보세요. 소개 글에 따르면 부팅 때 여는 기능은 무료이고 앱 개수 제한도 없습니다. 재부팅하지 않고 잠드는 차량 헤드유닛이라면 AutoStart+가 맞습니다. 바로 그런 기기를 위한 차량 모드가 있습니다. 벽에 건 태블릿에 앱 하나만 보여야 한다면 Fully Kiosk Browser를 쓰세요. 앱 열기가 긴 자동화의 한 단계일 뿐이라면 MacroDroid나 Tasker가 맞습니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 AutoStart+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글과 각 공식 도움말에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순이고, 다운로드 구간이 같으면 알파벳순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","앱을 여는 때","여러 앱을 순서대로","광고","비용"],"rows":[
["MacroDroid","1000만+","부팅, 화면 켜짐, 블루투스, 시간 등 많은 조건","됨, 단계를 직접 만듦","있음, Pro에서 없어짐","매크로 5개까지 무료, Pro는 한 번 결제"],
["Tasker","100만+","부팅과 그 밖의 많은 이벤트","됨, 단계를 직접 만듦","없음","유료, 7일 체험"],
["Fully Kiosk Browser","50만+","부팅","단일 앱 모드로 주로 앱 하나, 여러 개는 실험 기능","없음","무료, 키오스크 기능은 유료 PLUS 라이선스"],
["AutoStart App Manager","10만+","부팅, 첫 잠금 해제, 정한 시간, 충전, Wi-Fi","됨","있음, Premium에서 없어짐","부팅은 무료, 다른 조건은 Premium"],
["Boot Apps","10만+","부팅","됨","있음","무료"],
["AutoStart+ (저희 앱)","1만+","부팅, 차량 모드에서는 화면이 깨어날 때","됨, Pro에서","무료판에 있음","무료판은 앱 1개, 유료 Pro"],
["OnStartApps","1만+","부팅, 화면 켜짐, 잠금 해제","표시 없음","없음","무료"]]}},
{"h":"나에게 맞는 앱은","p":[
"휴대폰이나 태블릿에서 앱 여러 개를 무료로 열고 싶다면: AutoStart App Manager 또는 Boot Apps. 둘 다 광고가 있습니다.",
"시동을 끄면 잠드는 차량 헤드유닛이라면: AutoStart+. 차량 모드는 화면이 3분 이상 꺼져 있다가 깨어날 때 앱을 열기 때문에, 화면을 잠깐 껐다 켤 때는 다시 열지 않습니다. OnStartApps도 화면이 켜질 때 앱을 열 수 있습니다.",
"켜진 뒤 시간이 필요한 느린 기기라면: AutoStart App Manager는 앱 사이에 기다리는 시간을 둘 수 있습니다. AutoStart+도 Pro에서 되고, MacroDroid와 Tasker에는 기다리는 단계가 있습니다.",
"앱 하나만 계속 보여야 하는 집 안 대시보드나 매장 태블릿이라면: Fully Kiosk Browser. 홈 앱이 되어 화면을 앱 하나로 잠그고 PIN으로만 풀 수 있습니다.",
"안드로이드 TV 박스라면: AutoStart App Manager 또는 OnStartApps. 두 소개 글 모두 안드로이드 TV를 지원한다고 합니다. AutoStart+는 휴대폰, 태블릿, 차량 헤드유닛용입니다.",
"블루투스가 연결되거나 어떤 장소에 도착할 때 앱을 열고 싶다면: MacroDroid 또는 Tasker."]},
{"h":"AutoStart+가 부족한 점","p":["무료판은 재부팅 후 앱 하나만 엽니다. AutoStart App Manager와 Boot Apps는 여러 개를 무료로 엽니다. 열기 전 대기와 실행 배너는 Pro가 필요합니다. 정한 시간, 충전, Wi-Fi, 블루투스에 맞춰 앱을 여는 기능은 없습니다. 태블릿을 앱 하나로 잠그지 못하고, 안드로이드 TV용으로 만든 앱도 아닙니다. 무료판에는 광고가 있고, Pro에서는 없어집니다."]},
{"h":"어떤 앱을 골라도 같은 안드로이드의 제한","p":[
"안드로이드 10부터 백그라운드에 있는 앱은 스스로 화면을 열 수 없습니다. '다른 앱 위에 표시' 권한이 있으면 예외가 되기 때문에 자동 실행 앱은 대부분 이 권한을 요청합니다. OnStartApps는 대신 접근성 서비스를 씁니다.",
"PIN, 패턴, 비밀번호가 있는 기기에서는 이런 앱이 잠금 화면에서가 아니라 처음 잠금을 푼 뒤에 일을 시작합니다. 대시보드나 키오스크 태블릿이라면 화면 잠금을 '없음'으로 바꾸면 기다릴 필요가 없습니다. 누가 만져도 괜찮은 곳에서만 그렇게 하세요.",
"제조사가 따로 막는 경우도 있습니다. Xiaomi, OPPO, vivo, HUAWEI 휴대폰에서는 휴대폰의 자동 실행 화면에서도 자동 실행 앱을 허용해야 할 수 있습니다. 모든 기기에서 똑같이 된다고 약속할 수 있는 앱은 없으니 한 번 재부팅해서 확인하세요.",
"홈 앱은 다릅니다. 시스템이 직접 엽니다. 그래서 키오스크 앱은 홈 앱으로 지정해 달라고 합니다. 태블릿이 언제나 같은 화면으로 돌아와야 한다면 이 방법이 더 낫습니다."]},
{"h":"AutoStart+ 시작하기","p":[],"steps":["Google Play에서 AutoStart+를 설치하고 열고 싶은 앱을 고릅니다.","'다른 앱 위에 표시'를 허용합니다. 잠드는 차량 헤드유닛이라면 차량 모드도 켭니다.","[지금 테스트해 보기]를 눌러 재부팅하지 않고 확인합니다. 그다음 한 번 재부팅하고 잠금을 풀어 실제로 열리는지 봅니다."]}],
"faq":[
{"q":"안드로이드에서 재부팅 후 앱을 자동으로 열어 주는 앱은 무엇이 좋나요?","a":"기기에 따라 다릅니다. 휴대폰에서 여러 앱을 무료로 열고 싶다면 AutoStart App Manager를 써 보세요. 재부팅하지 않고 잠드는 차량 헤드유닛이라면 차량 모드가 있는 AutoStart+가 맞습니다. 앱 하나로 잠그는 태블릿이라면 Fully Kiosk Browser를 쓰세요."},
{"q":"아무것도 설치하지 않고 안드로이드를 켤 때 앱을 열 수 있나요?","a":"안드로이드에는 그런 공통 설정이 없습니다. 일부 차량 기기에는 자체 자동 실행 목록이 있으니 기기 설정부터 찾아보세요. 없다면 자동 실행 앱을 쓰거나, 런처나 키오스크 앱을 홈 앱으로 지정해야 합니다."},
{"q":"시동을 걸어도 내비게이션 앱이 열리지 않는 이유는 무엇인가요?","a":"헤드유닛이 재부팅하지 않고 잠에서 깨어나는 것일 수 있습니다. 부팅에만 반응하는 앱은 이때 아무 일도 하지 않습니다. 차량 모드를 켠 AutoStart+나 OnStartApps처럼 화면이 켜질 때 반응하는 앱을 쓰세요."},
{"q":"정전 뒤에 벽걸이 태블릿이 대시보드를 자동으로 열게 하려면 어떻게 하나요?","a":"먼저 태블릿이 저절로 켜져야 하는데, 이것은 기기에 따라 다릅니다. 켜진 다음에는 Fully Kiosk Browser가 태블릿과 함께 시작해 웹 대시보드를 보여 줄 수 있습니다. 대시보드가 일반 앱이라면 Fully의 단일 앱 모드나 자동 실행 앱을 쓰고, 안전한 곳이라면 화면 잠금을 '없음'으로 바꾸세요."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"왜 저절로 열리지 않을까요?","p":["안드로이드 10부터는 앱이 백그라운드에서 마음대로 화면을 열 수 없습니다. 그래서 재부팅 후 다른 앱을 열어 주는 앱은 '다른 앱 위에 표시' 권한이 필요하고, 재부팅 뒤 처음 잠금을 푼 다음에야 앱을 열 수 있습니다."]},
{"h":"먼저 확인: 무엇이 폰을 다시 시작하나요?","p":[
"아침마다 앱이 꺼져 있다면, 갤럭시가 쓰지 않는 동안 알아서 재부팅하는 기능 때문일 수 있습니다. 이 기능을 끄는 것만으로 해결되기도 합니다. 설정 → 디바이스 케어 → 자동 최적화 → 자동으로 다시 시작에서 [필요 시 자동 다시 시작]과 [다시 시작 예약]을 끄세요. 메뉴 이름은 모델과 소프트웨어 버전에 따라 조금 다릅니다. 삼성 안내에 따르면 둘 다 꺼도 가끔 다시 시작될 수 있습니다. 재부팅은 폰을 가볍게 해 주는 효과도 있어서 끄는 게 늘 정답은 아닙니다.",
"차에서 내비나 음악을 쓰는 거라면, 먼저 차량이 Android Auto를 지원하는지 확인해 보세요. 폰을 연결하면 차 화면에 바로 뜹니다. 차량이 지원하지 않거나 폰을 거치대에 꽂아 쓴다면 자동 실행 앱이 필요합니다."]},
{"h":"AutoStart+로 설정하기","p":["AutoStart+(저희 앱)는 재부팅 후 잠금을 풀면 골라 둔 앱을 자동으로 열어 줍니다. 루팅이 필요 없습니다. 무료판은 앱 하나를 열고, Pro는 원하는 만큼 엽니다."],
"steps":["Google Play에서 AutoStart+를 설치하고 실행합니다.","재부팅 후 열 앱을 고릅니다. 나중에 + 버튼으로 더 추가할 수 있습니다. 행을 끌어서 먼저 열릴 순서를 정합니다.","'다른 앱 위에 표시' 권한을 허용합니다. 이 권한이 없으면 안드로이드가 실행을 막습니다.","[지금 테스트해 보기]를 누르면 재부팅하지 않고도 어떻게 열리는지 바로 확인할 수 있습니다.","폰을 다시 켜고 잠금을 풀면 정한 순서대로 앱이 열립니다."]},
{"h":"차량 헤드유닛처럼 절전만 하는 기기","p":["안드로이드 헤드유닛은 시동을 꺼도 재부팅하지 않고 절전에 들어가는 경우가 많습니다. AutoStart+의 차량 모드를 켜면 화면이 3분 이상 꺼져 있다가 깨어날 때 앱을 다시 열어 줍니다. 들고 다니는 휴대폰에서는 꺼 두세요."]}],
"faq":[
{"q":"안드로이드에서 앱 자동 실행에 루팅이 필요한가요?","a":"아니요. AutoStart+는 루팅 없이 동작하고 '다른 앱 위에 표시' 권한이 필요합니다. Xiaomi, OPPO, vivo, HUAWEI 휴대폰에서는 휴대폰의 자동 실행 화면에서도 허용해야 합니다. AutoStart+가 그 화면으로 안내합니다."},
{"q":"왜 잠금을 풀기 전에는 앱이 열리지 않나요?","a":"안드로이드는 재부팅 후 한 번 잠금을 풀기 전까지 앱이 다른 앱을 열지 못하게 합니다. 잠금을 풀면 바로 열립니다."},
{"q":"갤럭시에서 아침마다 앱이 꺼져 있는 이유는 뭔가요?","a":"갤럭시의 자동 다시 시작이 자는 동안 폰을 재부팅하고 있을 수 있습니다. 설정 → 디바이스 케어 → 자동 최적화 → 자동으로 다시 시작에서 끌 수 있고, 켜 둔 채로 AutoStart+가 재부팅할 때마다 앱을 다시 열게 해도 됩니다."}]}}}
def md(d):
    o=[]
    for k,g in list(d["new"].items())+list(d["edit"].items()):
        o+=[f"## {'' if 'title' in g else '(edit) '}{g.get('title',k)}",f"`{k}`",""]
        if "intro" in g: o+=[g["intro"],""]
        for s in g["sections"]:
            o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
            if "table" in s:
                t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
            o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
        o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    return "\n".join(o)
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko)
for d in (en,ko):
    for g in d["new"].values():
        for s in g["sections"]:
            if "table" in s: assert all(len(r)==len(s["table"]["head"]) for r in s["table"]["rows"])
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
print("ok")
