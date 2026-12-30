# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다.
edit 는 기존 가이드(i18n/guides)를 읽어 틀린 문장만 바꾼 sections·faq 전체를 낸다(이미 반영된 뒤 다시 돌려도 같다)."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,"..","..","..","i18n","guides")
A="compare-floating-timer-apps-android"; W="compare-always-on-top-timers-windows"
E1="floating-timer-over-other-apps-android"; E2="timer-always-on-top-windows"; E3="floating-stopwatch-windows"
D="2026-12-30"
en={"new":{A:{"app":"floattimer","updated":D,
"title":"Floating timer apps for Android compared: 7 apps, how many at once and ads",
"desc":"Floating Stopwatch Timer, Floating Timer, Floty, Floating Multi Timer, Floating Clock & Timer Overlay, FloatTimer+ and Over Timer compared: what floats, how many at once, and what is free.",
"intro":"First decide how many timers you need on screen at the same time. For several at once without paying, look at Floating Multi Timer Stopwatch, which floats up to 10 and shows ads. For one simple timer or stopwatch with no ads, Floating Timer or Over Timer is enough. Choose FloatTimer+ if you want taps to go through the timer to the game or video underneath, a tally counter next to your timers, or the same timers on a Windows PC. Its free version floats one panel at a time.",
"sections":[
{"h":"Who wrote this","p":["We make FloatTimer+, one of the apps below. The facts about the other apps come from their Google Play listings, checked on December 30, 2026. \"Not stated\" means the listing does not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","What it floats","How many at once","Ads","Paid version"],"rows":[
["Floating Stopwatch Timer","1M+","Stopwatches, countdowns","Several; free limit not stated","Yes","In-app purchases"],
["Floating Timer","100K+","Countdowns, stopwatch","Up to 2; more in Premium","No","Premium"],
["Floty","100K+","Timer, stopwatch, clock, Pomodoro","A timer, a stopwatch and a clock; unlimited in Pro","Yes, removed in Pro","Pro"],
["Floating Clock & Timer Overlay","10K+","Clock, timer, stopwatch, Pomodoro","Several in Premium","Yes","Premium"],
["Floating Multi Timer Stopwatch","10K+","Timers, stopwatches, clocks, counters","Up to 10","Yes","One-time, removes ads"],
["FloatTimer+ (ours)","1K+","Timers, stopwatches, counters, clocks","One; several in Pro","Yes, removed in Pro","Pro"],
["Over Timer","1K+","Timers and a stopwatch in one bubble","Several run; tap the edge of the bubble to switch","No","None"]]}},
{"h":"Which one fits you","p":[
"Several timers on screen for free: Floating Multi Timer Stopwatch.",
"One timer without ads: Over Timer, or Floating Timer, which is also open source.",
"A timer over a game or video that must not block your taps: FloatTimer+. With Touch pass-through on, taps reach the app underneath. It works for timers, stopwatches, counters and clocks.",
"A timer that ignores accidental taps: Floty. Its Safe Mode, part of Pro, asks for a long press before it pauses.",
"Lap times: Over Timer, Floating Multi Timer Stopwatch or Floating Clock & Timer Overlay.",
"Pomodoro with focus and break times: Floty or Floating Clock & Timer Overlay.",
"Counting reps or scores: FloatTimer+ or Floating Multi Timer Stopwatch.",
"The same timers on a Windows PC: FloatTimer+. Pro bought on one works on the other with the same Google account, and Pro also syncs your timers between them."]},
{"h":"Where FloatTimer+ is weaker","p":["The free version floats only one panel at a time. You can still create and run as many timers as you like; the others keep counting in the app. Full-screen alerts, your own alert sound and automatic repeat are Pro features. The stopwatch does not record laps, and there is no Pomodoro mode that switches between focus and break by itself. The free version shows ads. It has far fewer downloads than Floating Stopwatch Timer, and there is no iPhone version."]},
{"h":"What every floating timer needs from Android","p":["Any app that floats over others needs the \"Display over other apps\" permission. If the timer does not appear, check that permission first, in Settings > Apps.","Letting taps through has a limit too. On Android 12 and later, taps reach the app underneath only if the panel is slightly see-through, at about 80% opacity or less. So a pass-through timer always looks a little faded."]},
{"h":"How to start with FloatTimer+","p":[],"steps":["Install FloatTimer+ from Google Play and allow \"Display over other apps\".","Add a timer, pick a preset such as 5 or 25 minutes, and tap Save and start.","Open the app you want to use and drag the panel where you like. Tap ⌄ on the panel to hide the title bar or minimize it to an icon."]}],
"faq":[
{"q":"What is the best floating timer app for Android?","a":"It depends on how many you need on screen. Floating Multi Timer Stopwatch floats up to 10 with ads. Over Timer and Floating Timer have no ads and suit one timer at a time. FloatTimer+ fits if you want taps to pass through the timer, a counter as well, or a Windows version."},
{"q":"How can I run several timers at once on my Android screen while using other apps?","a":"Floating Multi Timer Stopwatch floats up to 10. Floating Timer shows up to 2, and more with Premium. FloatTimer+ floats several with Pro; in the free version one is on screen while the others keep running in the app."},
{"q":"Is there a floating timer for Android games that does not block my taps?","a":"Yes. FloatTimer+ has Touch pass-through, which sends taps to the game under the timer. To move the timer, drag the small handle at its top. If you only want to avoid pausing it by accident, Floty has a Safe Mode in its Pro version."},
{"q":"Is there a timer app that works on both Android and Windows?","a":"FloatTimer+ has an Android app and a Windows app. Pro works on both with the same Google account and can sync your timers. You can also move them with a backup file."}]},
W:{"app":"floattimerwin","updated":D,
"title":"Always-on-top timers for Windows compared: 7 tools, from the Clock app to floating cards",
"desc":"Windows Clock, Hourglass, SnapTimer, MultiTimer, Hot Alarm Clock, Timing = Everything and FloatTimer+ compared: what stays on top, how many at once, and what is free.",
"intro":"Try the Clock app that comes with Windows first. Its Keep on top button puts one timer or the stopwatch in a small window above everything else, and it costs nothing. If you want several countdowns on screen for free, choose Hourglass. If you want timers, stopwatches, counters and clocks as small cards that do not take focus and can let clicks through, choose FloatTimer+. Its free version floats one card at a time.",
"sections":[
{"h":"Who wrote this","p":["We make FloatTimer+, one of the tools below. The facts about the others come from their Microsoft Store or Steam pages and their own websites, checked on December 30, 2026. The Microsoft help pages we read do not mention Keep on top, so for that button we used a Windows Central guide. The order is alphabetical."]},
{"h":"At a glance","p":[],"table":{"head":["Tool","What stays on top","How many at once","Cost"],"rows":[
["FloatTimer+ (ours)","Timers, stopwatches, counters and clocks as cards","One; several in Pro","Free version, and a paid Pro"],
["Hot Alarm Clock","Timers, stopwatches and clocks in floating windows","Several","Paid, with a 30-day trial"],
["Hourglass","Countdown timers","Several, each in its own window","Free"],
["MultiTimer","A mini view of your active and finished timers","All in one small window","Free to download"],
["SnapTimer","A countdown, or a stopwatch","One; its site advises turning off on-top for more","Free"],
["Timing = Everything","Stopwatches and countdowns","As many as you need","Paid, on Steam"],
["Windows Clock","A timer or the stopwatch","One small window","Free, part of Windows"]]}},
{"h":"Which one fits you","p":[
"One timer now, without installing anything: Windows Clock.",
"Several countdowns for free: Hourglass. Type \"5 minutes\" or a time of day and press Enter.",
"You are typing or presenting and the timer must not take focus: FloatTimer+. Clicking a card leaves your cursor where it was, and Click-through sends clicks to the window underneath.",
"Several stopwatches during a game, each with its own key: Timing = Everything.",
"Steps that start one after another: MultiTimer.",
"Alarms, reminders and a to-do list as well: Hot Alarm Clock.",
"A tool that runs from a USB drive: SnapTimer, or the portable version of Hourglass.",
"The same timers on an Android phone: FloatTimer+ also has an Android app. Pro bought on one works on the other with the same Google account and syncs your timers."]},
{"h":"What Windows can already do","p":[
"In the Clock app, open Timer or Stopwatch, start it, and click Keep on top. Click Back to full view to return. This is enough for one meeting or one exam.",
"You can also pin a timer that has no on-top option of its own. Microsoft's free PowerToys has Always On Top: click the timer window and press Win+Ctrl+T. The same keys unpin it.",
"No timer window can cover a game in exclusive full-screen mode. Switch the game to borderless or windowed mode and the timer shows again."]},
{"h":"Where FloatTimer+ is weaker","p":["The free version floats only one card at a time, while Hourglass shows several for free. You can still create and run as many timers as you like in the app. Automatic repeat, full-screen alerts and your own alert sound are Pro features. The stopwatch does not record laps. It has no single timer that fills the screen for a classroom; Hourglass and SnapTimer are simpler if a countdown is all you need. There is no Mac version."]},
{"h":"How to start with FloatTimer+","p":[],"steps":["Install FloatTimer+ from the Microsoft Store. It stays in the system tray.","Add a timer, stopwatch, counter or clock, and float it.","Drag the card where you want it. Press Ctrl+Alt+P to start or pause, and Ctrl+Alt+K to hide the cards."]}],
"faq":[
{"q":"Is there a timer for Windows that always stays on top of other windows?","a":"Yes. The Clock app in Windows has a Keep on top button for one timer or the stopwatch. Hourglass, SnapTimer, Hot Alarm Clock and FloatTimer+ can also stay on top of other windows."},
{"q":"What is a good always-on-top stopwatch for a Windows PC?","a":"For one stopwatch, use the Stopwatch in Windows Clock with Keep on top. For several with their own keys, look at Timing = Everything. FloatTimer+ floats a stopwatch as a small card that does not take focus from the program you are using."},
{"q":"How do I keep a countdown visible on my PC during a presentation or exam?","a":"If only you need to see it, use Windows Clock with Keep on top, or a FloatTimer+ card in a corner of the screen. If the whole room should see it, use a timer that fills the screen. Hourglass and Hot Alarm Clock have a full-screen mode."},
{"q":"Can clicks go through a timer that stays on top?","a":"In FloatTimer+, yes. Turn on Click-through in the card's ⋮ menu and clicks reach the window underneath. To turn it off, use the ⋮ or ⌄ menu on the card's title bar or top handle. Hot Alarm Clock can do this only for its transparent analog clock, when you lock it. We did not find the option on the pages of the other five tools."}]}},
"edit":{}}
ko={"new":{A:{"app":"floattimer","updated":D,
"title":"안드로이드 플로팅 타이머 앱 7가지 비교: 동시에 몇 개, 광고, 유료판",
"desc":"Floating Stopwatch Timer, 플로팅 타이머, Floty, Floating Multi Timer, Floating Clock & Timer Overlay, FloatTimer+, Over Timer를 비교했습니다. 무엇을 띄우는지, 동시에 몇 개까지 되는지, 무엇이 무료인지 확인하세요.",
"intro":"먼저 화면에 타이머가 동시에 몇 개 필요한지 정하세요. 돈을 내지 않고 여러 개를 띄우려면 Floating Multi Timer Stopwatch를 보세요. 광고가 있는 대신 10개까지 띄웁니다. 광고 없이 간단한 타이머나 스톱워치 하나면 되는 경우에는 Floating Timer나 Over Timer로 충분합니다. 타이머를 눌러도 아래 게임이나 영상으로 터치가 지나가야 하거나, 타이머 옆에 카운터도 필요하거나, 같은 타이머를 윈도우 PC에서도 쓰고 싶다면 FloatTimer+가 맞습니다. FloatTimer+ 무료판은 한 번에 하나만 띄웁니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 FloatTimer+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 소개 글에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","띄우는 것","동시에 몇 개","광고","유료판"],"rows":[
["Floating Stopwatch Timer","100만+","스톱워치, 카운트다운","여러 개, 무료 한도는 표시 없음","있음","앱 내 구매"],
["Floating Timer (플로팅 타이머)","10만+","카운트다운, 스톱워치","2개까지, 더 띄우려면 Premium","없음","Premium"],
["Floty","10만+","타이머, 스톱워치, 시계, 뽀모도로","타이머·스톱워치·시계 하나씩, Pro는 제한 없음","있음, Pro에서 없어짐","Pro"],
["Floating Clock & Timer Overlay","1만+","시계, 타이머, 스톱워치, 뽀모도로","여러 개는 Premium","있음","Premium"],
["Floating Multi Timer Stopwatch","1만+","타이머, 스톱워치, 시계, 카운터","10개까지","있음","한 번 결제, 광고 제거"],
["FloatTimer+ (저희 앱)","1000+","타이머, 스톱워치, 카운터, 시계","1개, Pro는 여러 개","있음, Pro에서 없어짐","Pro"],
["Over Timer","1000+","타이머와 스톱워치를 버블 하나에","여러 개 실행, 버블 가장자리를 눌러 전환","없음","없음"]]}},
{"h":"나에게 맞는 앱은","p":[
"무료로 타이머 여러 개를 화면에 띄운다면: Floating Multi Timer Stopwatch.",
"광고 없이 타이머 하나만 쓴다면: Over Timer, 또는 오픈 소스이기도 한 Floating Timer.",
"게임이나 영상 위에 띄우면서 터치를 막지 않아야 한다면: FloatTimer+. 터치 통과를 켜면 터치가 아래 앱으로 갑니다. 타이머, 스톱워치, 카운터, 시계 모두 됩니다.",
"실수로 눌러도 멈추지 않아야 한다면: Floty. Pro에 있는 안전 모드(Safe Mode)를 켜면 길게 눌러야 멈춥니다.",
"랩 타임이 필요하다면: Over Timer, Floating Multi Timer Stopwatch, Floating Clock & Timer Overlay.",
"집중 시간과 쉬는 시간이 있는 뽀모도로라면: Floty 또는 Floating Clock & Timer Overlay.",
"횟수나 점수를 센다면: FloatTimer+ 또는 Floating Multi Timer Stopwatch.",
"윈도우 PC에서도 같은 타이머를 쓴다면: FloatTimer+. 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 쓰고, Pro에서는 타이머도 동기화됩니다."]},
{"h":"FloatTimer+가 부족한 점","p":["무료판은 패널을 한 번에 하나만 띄웁니다. 타이머는 원하는 만큼 만들어 돌릴 수 있고, 나머지는 앱 안에서 계속 시간을 잽니다. 전체 화면 알림, 내 알림음, 자동 반복은 Pro 기능입니다. 스톱워치에 랩 기록이 없고, 집중과 휴식을 알아서 바꿔 주는 뽀모도로 모드도 없습니다. 무료판에는 광고가 있습니다. 다운로드 수는 Floating Stopwatch Timer보다 훨씬 적고, 아이폰 버전은 없습니다."]},
{"h":"모든 플로팅 타이머에 필요한 안드로이드 설정","p":["다른 앱 위에 뜨는 앱은 모두 \"다른 앱 위에 표시\" 권한이 필요합니다. 타이머가 보이지 않으면 설정 > 애플리케이션에서 이 권한부터 확인하세요.","터치를 통과시키는 데에도 제한이 있습니다. Android 12부터는 패널이 조금 비쳐야, 즉 불투명도가 약 80% 이하여야 터치가 아래 앱에 전달됩니다. 그래서 터치가 통과되는 타이머는 늘 조금 흐리게 보입니다."]},
{"h":"FloatTimer+ 시작하기","p":[],"steps":["Google Play에서 FloatTimer+를 설치하고 \"다른 앱 위에 표시\"를 허용합니다.","타이머를 추가하고 5분이나 25분 같은 빠른 선택을 고른 뒤 저장하고 시작을 누릅니다.","쓰려는 앱을 열고 패널을 원하는 자리로 끌어 옮깁니다. 패널의 ⌄를 누르면 제목줄을 숨기거나 아이콘으로 접을 수 있습니다."]}],
"faq":[
{"q":"다른 앱 위에 떠 있는 안드로이드 타이머 앱은 무엇이 좋나요?","a":"화면에 몇 개가 필요한지에 따라 다릅니다. Floating Multi Timer Stopwatch는 광고가 있고 10개까지 띄웁니다. Over Timer와 Floating Timer는 광고가 없고 타이머 하나를 쓸 때 알맞습니다. 터치가 타이머를 통과해야 하거나 카운터, 윈도우 버전이 필요하면 FloatTimer+가 맞습니다."},
{"q":"안드로이드에서 다른 앱을 쓰면서 타이머 여러 개를 한꺼번에 보려면 어떻게 하나요?","a":"Floating Multi Timer Stopwatch는 10개까지 띄웁니다. Floating Timer는 2개까지, Premium에서는 더 띄웁니다. FloatTimer+는 Pro에서 여러 개를 띄우고, 무료판에서는 하나가 화면에 보이는 동안 나머지는 앱 안에서 계속 돌아갑니다."},
{"q":"게임할 때 터치를 막지 않는 플로팅 타이머가 있나요?","a":"있습니다. FloatTimer+의 터치 통과를 켜면 타이머를 눌러도 아래 게임으로 터치가 갑니다. 타이머를 옮길 때는 위쪽의 작은 손잡이를 끕니다. 실수로 멈추는 것만 막고 싶다면 Floty의 Pro에 안전 모드가 있습니다."},
{"q":"안드로이드와 윈도우에서 모두 되는 타이머 앱이 있나요?","a":"FloatTimer+는 안드로이드 앱과 윈도우 앱이 모두 있습니다. 같은 Google 계정이면 Pro를 양쪽에서 쓰고 타이머도 동기화할 수 있습니다. 백업 파일로 옮기는 방법도 있습니다."}]},
W:{"app":"floattimerwin","updated":D,
"title":"윈도우 항상 위 타이머 7가지 비교: 시계 앱부터 떠 있는 카드까지",
"desc":"Windows 시계, Hourglass, SnapTimer, MultiTimer, Hot Alarm Clock, Timing = Everything, FloatTimer+를 비교했습니다. 무엇이 항상 위에 뜨는지, 동시에 몇 개까지 되는지, 무엇이 무료인지 확인하세요.",
"intro":"윈도우에 들어 있는 시계 앱부터 써 보세요. '항상 위에 유지' 버튼을 누르면 타이머 하나나 스톱워치가 다른 창 위의 작은 창으로 뜨고, 비용도 들지 않습니다. 카운트다운 여러 개를 무료로 띄우려면 Hourglass가 맞습니다. 타이머, 스톱워치, 카운터, 시계를 작은 카드로 띄우되 포커스를 빼앗지 않고 클릭도 통과시키고 싶다면 FloatTimer+를 고르세요. FloatTimer+ 무료판은 카드를 한 번에 하나만 띄웁니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 도구 가운데 FloatTimer+는 저희가 만든 앱입니다. 다른 도구에 관한 내용은 Microsoft Store나 Steam 소개 글과 각 공식 사이트에서 2026년 12월 30일에 확인했습니다. 저희가 읽은 Microsoft 도움말에는 '항상 위에 유지'가 나오지 않아서, 이 버튼은 Windows Central의 안내 글을 참고했습니다. 순서는 알파벳순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["도구","항상 위에 뜨는 것","동시에 몇 개","비용"],"rows":[
["FloatTimer+ (저희 앱)","타이머, 스톱워치, 카운터, 시계 카드","1개, Pro는 여러 개","무료판과 유료 Pro"],
["Hot Alarm Clock","타이머, 스톱워치, 시계 플로팅 창","여러 개","유료, 30일 체험"],
["Hourglass","카운트다운 타이머","여러 개, 타이머마다 창 하나","무료"],
["MultiTimer","실행 중이거나 끝난 타이머를 모은 미니 창","작은 창 하나에 모두","무료 다운로드"],
["SnapTimer","카운트다운 또는 스톱워치","1개, 여러 개면 항상 위를 끄라고 안내","무료"],
["Timing = Everything","스톱워치와 카운트다운","필요한 만큼","유료, Steam"],
["Windows 시계","타이머 또는 스톱워치","작은 창 하나","무료, 윈도우에 포함"]]}},
{"h":"나에게 맞는 도구는","p":[
"설치 없이 지금 타이머 하나만 쓴다면: Windows 시계.",
"무료로 카운트다운 여러 개를 띄운다면: Hourglass. \"5 minutes\"나 시각을 입력하고 Enter를 누르면 됩니다.",
"글을 쓰거나 발표하는 중이라 포커스를 빼앗기면 안 된다면: FloatTimer+. 카드를 눌러도 커서가 있던 자리에 그대로 있고, 클릭 통과를 켜면 클릭이 아래 창으로 갑니다.",
"게임하면서 스톱워치 여러 개를 각각 다른 키로 다룬다면: Timing = Everything.",
"단계가 차례로 이어져야 한다면: MultiTimer.",
"알람, 알림, 할 일 목록까지 필요하다면: Hot Alarm Clock.",
"USB에 넣어 다니며 쓴다면: SnapTimer 또는 Hourglass 휴대용 버전.",
"안드로이드 폰에서도 같은 타이머를 쓴다면: FloatTimer+는 안드로이드 앱도 있습니다. 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 쓰고, 타이머도 동기화됩니다."]},
{"h":"윈도우만으로 할 수 있는 것","p":[
"시계 앱에서 타이머나 스톱워치를 열어 시작한 뒤 '항상 위에 유지'를 누르세요. 원래 화면으로 돌아가는 버튼도 작은 창에 있습니다. 회의 한 번, 시험 한 번이라면 이것으로 충분합니다.",
"항상 위 기능이 없는 타이머도 고정할 수 있습니다. Microsoft의 무료 도구 PowerToys에 있는 '항상 위' 기능을 쓰면 됩니다. 타이머 창을 누르고 Win+Ctrl+T를 누르세요. 같은 키를 다시 누르면 풀립니다.",
"전용 전체 화면 모드로 실행 중인 게임은 어떤 타이머 창도 덮을 수 없습니다. 게임을 테두리 없는 창이나 창 모드로 바꾸면 타이머가 다시 보입니다."]},
{"h":"FloatTimer+가 부족한 점","p":["무료판은 카드를 한 번에 하나만 띄웁니다. Hourglass는 여러 개를 무료로 보여 줍니다. 타이머를 만들고 앱 안에서 돌리는 개수에는 제한이 없습니다. 자동 반복, 전체 화면 알림, 내 알림음은 Pro 기능입니다. 스톱워치에 랩 기록이 없습니다. 교실에서 쓰도록 타이머 하나를 화면 가득 띄우는 기능도 없습니다. 카운트다운만 필요하다면 Hourglass나 SnapTimer가 더 간단합니다. 맥 버전은 없습니다."]},
{"h":"FloatTimer+ 시작하기","p":[],"steps":["Microsoft Store에서 FloatTimer+를 설치합니다. 시스템 트레이에 상주합니다.","타이머, 스톱워치, 카운터, 시계 가운데 하나를 추가하고 띄웁니다.","카드를 원하는 자리로 끌어 옮깁니다. Ctrl+Alt+P로 시작하거나 멈추고, Ctrl+Alt+K로 카드를 숨깁니다."]}],
"faq":[
{"q":"윈도우에서 항상 다른 창 위에 떠 있는 타이머가 있나요?","a":"있습니다. 윈도우 시계 앱의 '항상 위에 유지'가 타이머 하나나 스톱워치를 다른 창 위에 띄웁니다. Hourglass, SnapTimer, Hot Alarm Clock, FloatTimer+도 다른 창 위에 머물 수 있습니다."},
{"q":"윈도우 PC에서 항상 위에 띄울 스톱워치는 무엇이 좋나요?","a":"하나만 쓴다면 Windows 시계의 스톱워치에서 '항상 위에 유지'를 누르세요. 여러 개를 각각 다른 키로 다루려면 Timing = Everything을 보세요. FloatTimer+는 쓰고 있는 프로그램의 포커스를 빼앗지 않는 작은 카드로 스톱워치를 띄웁니다."},
{"q":"발표나 시험 중에 PC 화면에 남은 시간을 계속 보이게 하려면 어떻게 하나요?","a":"혼자만 보면 되는 경우에는 Windows 시계의 '항상 위에 유지'를 쓰거나 FloatTimer+ 카드를 화면 구석에 두세요. 모두가 봐야 한다면 화면을 가득 채우는 타이머가 필요합니다. Hourglass와 Hot Alarm Clock에 전체 화면 모드가 있습니다."},
{"q":"항상 위에 뜬 타이머를 클릭이 통과할 수 있나요?","a":"FloatTimer+에서는 됩니다. 카드의 ⋮ 메뉴에서 클릭 통과를 켜면 클릭이 아래 창으로 갑니다. 끌 때는 카드 제목줄이나 위쪽 손잡이의 ⋮ 또는 ⌄ 메뉴를 쓰세요. Hot Alarm Clock은 투명한 아날로그 시계를 고정했을 때만 클릭이 통과됩니다. 나머지 다섯 가지 도구의 페이지에서는 이 기능을 찾지 못했습니다."}]}},
"edit":{}}
# 기존 가이드: "원하는 만큼 동시에 띄운다" → 무료판은 한 번에 1개(ProGate.FreeOverlayMax / SettingsManager.FREE_OVERLAY_MAX = 1)
FIX={"en":{E1:[("You can make as many timers, counters and stopwatches as you like, float as many as you want at once, and they all keep running.",
 "You can make as many timers, counters and stopwatches as you like, and they all keep running. The free version floats one at a time over other apps; Pro floats several at once.")],
E2:[("You can make as many timers, counters and stopwatches as you like and float as many cards as you want at once, with repeating timers and custom alerts.",
 "You can make as many timers, counters and stopwatches as you like. The free version floats one card at a time; Pro floats several at once and adds repeating timers and custom alerts.")],
E3:[("With FloatTimer+ you can make as many as you like, each timed separately, and float them all at once.",
 "With FloatTimer+ you can make as many as you like, each timed separately. The free version floats one at a time while the others keep running; Pro floats several at once.")]},
"ko":{E1:[("타이머·카운터·스톱워치는 원하는 만큼 만들고 원하는 만큼 동시에 띄울 수 있으며, 모두 계속 돌아갑니다.",
 "타이머·카운터·스톱워치는 원하는 만큼 만들 수 있고, 모두 계속 돌아갑니다. 다른 앱 위에 띄우는 것은 무료판에서 한 번에 하나이고, Pro에서는 여러 개를 동시에 띄울 수 있습니다.")],
E2:[("타이머·카운터·스톱워치는 원하는 만큼 만들고 카드도 원하는 만큼 동시에 띄울 수 있으며, 반복 타이머와 맞춤 알림도 있습니다.",
 "타이머·카운터·스톱워치는 원하는 만큼 만들 수 있습니다. 카드는 무료판에서 한 번에 하나를 띄우고, Pro에서는 여러 개를 동시에 띄우며 반복 타이머와 맞춤 알림도 쓸 수 있습니다.")],
E3:[("FloatTimer+에서는 원하는 만큼 만들 수 있고, 각각 따로 시간을 재며, 모두 한꺼번에 띄울 수 있습니다.",
 "FloatTimer+에서는 원하는 만큼 만들 수 있고, 각각 따로 시간을 잽니다. 무료판은 한 번에 하나를 띄우고 나머지는 계속 돌아가며, Pro에서는 여러 개를 동시에 띄울 수 있습니다.")]}}
LOG={}
for l,d in (("en",en),("ko",ko)):
    g=json.load(open(os.path.join(G,l+".json"),encoding="utf-8"))["guides"]
    for slug,pairs in FIX[l].items():
        part={"sections":g[slug]["sections"],"faq":g[slug]["faq"]}
        s=json.dumps(part,ensure_ascii=False)
        for a,b in pairs:
            assert s.count(a)==1 or s.count(b)==1,(l,slug)
            s=s.replace(a,b)
        new=json.loads(s); key="faq" if slug==E3 else "sections"
        d["edit"][slug]={"updated":D,key:new[key]}; LOG.setdefault(l,[]).append((slug,pairs))
def md(d,l):
    o=[]
    for k,g in d["new"].items():
        o+=[f"## {g['title']}",f"`{k}`","",g["desc"],"",g["intro"],""]
        for s in g["sections"]:
            o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>3 else x+"\n" for x in s["p"]]
            if "table" in s:
                t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
            o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
        o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    for slug,pairs in LOG[l]:
        o+=[f"## (edit) `{slug}`",""]
        for a,b in pairs: o+=[f"- ~~{a}~~",f"- {b}",""]
    return "\n".join(o)
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko,"ko")+"\n\n---\n\n# English\n\n"+md(en,"en"))
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko); print("ok")
