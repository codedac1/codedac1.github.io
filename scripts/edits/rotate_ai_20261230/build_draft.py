# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
C="compare-screen-rotation-apps-android"; S="force-screen-rotation-per-app-android"
D="2026-12-30"
en={"new":{C:{"app":"rotate","updated":D,
"title":"Screen rotation apps for Android compared: 6 apps, per-app rules and Android 16 tablets",
"desc":"Rotate+, Rotation, Rotation Control, Screen Orientation Control and Screen Orientation & Rotation compared: which set an orientation per app, which work on Android 16 tablets, and what is free.",
"intro":"If you want rules for many apps without paying, choose Screen Orientation & Rotation: it is free with ads and has no paid version. For an Android 16 tablet or an unfolded foldable, pick an app that says how it works there: Rotate+ or Screen Orientation & Rotation. Choose Rotate+ if you also want one rule for a whole category such as games, or a different orientation at set times or when a foldable is folded. On a Samsung Galaxy phone, look at the built-in Routines before you install anything.",
"sections":[
{"h":"Who wrote this","p":["We make Rotate+, one of the apps below. The facts about the other apps come from their Google Play listings, checked on December 30, 2026. \"Not stated\" means the listing does not say. The order is by downloads, not by our preference, and alphabetical where the download figures are the same. Two of the apps have almost the same name, so we add the maker."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Orientation per app","Android 16 tablets","Cost"],"rows":[
["Rotation Control (org.crape)","10M+","None in the listing","Not stated; last updated in October 2023","Free"],
["Rotation Control: Auto Rotate (snowlife01)","1M+","Yes, and by category","Not stated","2-day trial, then one-time"],
["Rotation: Orientation Manager","1M+","Yes","Not stated","Free with ads, and a paid Premium"],
["Screen Orientation Control","1M+","Yes","Its settings may not apply on some of them","Free with ads"],
["Screen Orientation & Rotation","100K+","Yes","The four lock modes work, through the system setting","Free with ads"],
["Rotate+ (ours)","5K+","Yes, and by category in Pro","Works, through the system setting","Free version with ads and 1 app rule, and a paid Pro"]]}},
{"h":"Which one fits you","p":[
"Different orientations for many apps, for free: Screen Orientation & Rotation or Screen Orientation Control.",
"A tablet or foldable with Android 16 or later: Rotate+ or Screen Orientation & Rotation.",
"One rule for all games or all video apps, including ones you install later: Rotate+ in Pro, or Rotation Control: Auto Rotate.",
"No accessibility permission: Screen Orientation & Rotation does not use it. Rotate+ can use Usage access instead.",
"The lock screen too: Rotation Control: Auto Rotate and Rotation can set it with the accessibility permission. Rotate+ has it as an option.",
"Reading in bed: every app in the table can lock portrait. All except Rotation Control (org.crape) and Rotation also list modes made for lying on your side.",
"Rotation as one step of a bigger routine: MacroDroid has a Force Screen Rotation action and can run it when an app opens."]},
{"h":"Where Rotate+ is weaker","p":["The free version has one app rule. More rules, category rules, conditions, the floating button, and the Quick Settings tiles, widgets and app shortcuts are part of Pro. Screen Orientation & Rotation offers per-app rules, a tile, a widget and a floating control without a paid version. Rotate+ is also newer and has far fewer downloads than the others. The free version shows ads; Pro removes them."]},
{"h":"What no rotation app can promise","p":[
"Most of these apps work by placing a tiny invisible window that asks Android for an orientation. An app made only for portrait can then look stretched, cut off or hard to use in landscape. That comes from the app, not from the rotation app.",
"On Android 16 and later, displays at least 600dp wide on their shorter side, which means most tablets and unfolded foldables, ignore orientation requests from apps updated for Android 16. A rotation app has to change the system rotation setting there instead. Most phones are not affected.",
"This also has a good side. On those tablets, updated apps that used to stay in portrait now fill the screen in landscape by themselves, so auto-rotate may be all you need. Games are an exception and can still keep their own orientation. App makers can also opt out for now.",
"Some system screens keep their own orientation whatever you choose."]},
{"h":"Try these built-in options first","p":[
"Quick Settings: turn off auto-rotate and turn the phone. On many phones a small rotate button appears, and one tap turns the screen just that once.",
"Samsung Galaxy: in Modes and Routines, create a routine with App opened as the condition and Display > Screen orientation as the action. Guides from BGR and Android Police describe it. We have not checked whether it can turn an app made only for portrait.",
"Tablets and foldables with an app aspect ratio menu: some devices with Android 14 or later let you set an app to full screen in the settings. It changes the shape of the app, not the direction of the screen, but it can remove the black bars at the sides."]},
{"h":"How to start with Rotate+","p":[],"steps":["Install Rotate+ from Google Play and allow \"Display over other apps\".","Tap Landscape, Portrait or another mode. It applies to the whole phone right away.","For one app only, add a rule under App rules, allow Usage access or Accessibility when asked, and open that app to check it."]}],
"faq":[
{"q":"How can I force landscape in an app that only works in portrait?","a":"Use a rotation app that overrides the app's own orientation, such as Rotate+, Screen Orientation Control or Screen Orientation & Rotation, and set that app to landscape. It works with most apps, but the layout may look wrong because the app was not made for it."},
{"q":"Why did my rotation app stop working on my tablet after Android 16?","a":"Large screens with Android 16 or later ignore the request most rotation apps use. Check whether your app has a mode that uses the system rotation setting. Rotate+ switches to it by itself, and Screen Orientation & Rotation says its four lock modes work that way."},
{"q":"What is the best free app to set screen rotation for each app?","a":"For many apps at no cost, try Screen Orientation & Rotation or Screen Orientation Control. Both are free with ads. Rotate+ is free for one app rule and needs Pro for more."},
{"q":"Can I keep a car head unit in landscape?","a":"Usually, yes. Set landscape for the whole device with a rotation app and let it start when the unit starts. If one app still opens sideways, add a rule for that app. Head units differ a lot, so test it with the apps you use while parked."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"What Android can do on its own","p":[
"Auto-rotate in Quick Settings turns the screen with the phone, for every app at once. With it off, the screen stays put; on many phones a small rotate button then appears in the navigation bar when you turn the phone, so you can rotate just that once.",
"Android itself has no setting that remembers a different orientation for each app. On Samsung Galaxy phones, a routine in Modes and Routines can change the screen orientation when an app opens. On phones, an app made for portrait only stays in portrait even with auto-rotate on."]},
{"h":"Android 16 tablets and large screens","p":["On Android 16 and later, large screens such as tablets and unfolded foldables ignore the usual app rotation request — the same request a rotation app normally uses to force an orientation. Rotate+ detects this and switches to the system rotation setting automatically, so it keeps working there. Many apps that used to stay in portrait now turn by themselves on these screens, but games can still keep their own orientation."]},
{"h":"Set it up with Rotate+","p":["Rotate+ (our app) forces the screen orientation for the whole phone or for each app, with one tap and no root. The free version includes one app rule; Pro has no limit."],
"steps":["Install Rotate+ from Google Play, open it and allow \"Display over other apps\" when asked.","Tap a mode — Auto, Portrait, Landscape, Upside down, Reverse landscape or Lock current. It applies right away to the whole phone.","For per-app rules, allow Accessibility (or Usage access) when asked, then pick an app and its orientation — for example, landscape for a video app and portrait for chat.","Open that app: the rule is applied when it opens and released when you leave."]},
{"h":"When an app turns the screen back","p":[
"Some apps set their own orientation again. Keep orientation puts your choice back, and stops trying if an app keeps fighting, so nothing loops. If the screen does not turn at all on your device, Rotate+ tells you and a Switch button changes the rotation method.",
"For a one-off, Rotate once turns just the current app to the other orientation and releases by itself when you switch apps or turn the screen off. In Pro, two Quick Settings tiles, home screen widgets and app shortcuts keep the controls one tap away."]},
{"h":"Conditions and a floating button","p":["Pro also adds as many per-app rules as you need, category rules for all games or video apps, conditions that change the orientation automatically (while charging, with headphones, a Bluetooth device, a car or desk dock, during a call, at set times, or when a foldable is folded or unfolded), and a floating rotate button over other apps."]}],
"faq":[
{"q":"Can I force landscape in an app that only supports portrait?","a":"Usually, yes — that is what Rotate+ is for. It holds your chosen orientation with an invisible 1-pixel window, without root. The app may look stretched or cut off if it was made only for portrait. If the app turns the screen back, Keep orientation puts your choice back; if it keeps fighting, Rotate+ stops trying so the screen does not loop."},
{"q":"Do I need root?","a":"No. Rotate+ works without root. On Android 16 large screens, which ignore the usual app rotation request, it switches to the system rotation setting automatically."},
{"q":"Why does Rotate+ ask for Accessibility?","a":"Only to know which app is on screen, for per-app rules, and to hold your chosen orientation with an invisible 1-pixel window. Rotate+ never reads screen content, text or passwords. You can use Usage access instead."},
{"q":"Does it work on every screen?","a":"Not quite. A few system screens, such as some settings pages on Samsung phones, may not follow the orientation you chose. It comes back as soon as you leave them."}]}}}
ko={"new":{C:{"app":"rotate","updated":D,
"title":"안드로이드 화면 회전 앱 6가지 비교: 앱별 규칙과 안드로이드 16 태블릿",
"desc":"Rotate+, Rotation, Rotation Control, Screen Orientation Control, Screen Orientation & Rotation을 비교했습니다. 앱마다 방향을 정할 수 있는지, 안드로이드 16 태블릿에서 되는지, 무엇이 무료인지 확인하세요.",
"intro":"돈을 내지 않고 여러 앱에 규칙을 만들고 싶다면 Screen Orientation & Rotation을 고르세요. 광고가 있는 무료 앱이고 유료판이 없습니다. 안드로이드 16 태블릿이나 펼친 폴더블이라면 그 화면에서 어떻게 되는지 밝힌 앱, 곧 Rotate+나 Screen Orientation & Rotation을 고르세요. 게임 전체처럼 카테고리에 규칙 하나를 쓰거나, 정한 시간대나 폴더블을 접을 때 방향을 바꾸고 싶다면 Rotate+가 맞습니다. 삼성 갤럭시라면 앱을 설치하기 전에 기본 기능인 루틴부터 살펴보세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 Rotate+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 소개 글에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순이고, 다운로드 구간이 같으면 알파벳순입니다. 이름이 거의 같은 앱이 두 개 있어 만든 곳을 함께 적었습니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","앱마다 방향","안드로이드 16 태블릿","비용"],"rows":[
["Rotation Control (org.crape)","1000만+","소개 글에 없음","표시 없음, 마지막 업데이트 2023년 10월","무료"],
["Rotation Control: Auto Rotate (snowlife01)","100만+","됨, 카테고리별로도 됨","표시 없음","2일 체험 뒤 한 번 결제"],
["Rotation: Orientation Manager","100만+","됨","표시 없음","광고 있는 무료, 유료 Premium"],
["Screen Orientation Control","100만+","됨","일부 기기에서는 설정이 적용되지 않을 수 있음","광고 있는 무료"],
["Screen Orientation & Rotation","10만+","됨","고정 모드 네 가지가 시스템 설정 방식으로 됨","광고 있는 무료"],
["Rotate+ (저희 앱)","5000+","됨, Pro에서는 카테고리별로도 됨","시스템 설정 방식으로 됨","광고와 앱별 규칙 1개가 있는 무료판, 유료 Pro"]]}},
{"h":"나에게 맞는 앱은","p":[
"여러 앱의 방향을 무료로 따로 정하고 싶다면: Screen Orientation & Rotation 또는 Screen Orientation Control.",
"안드로이드 16 이상 태블릿이나 폴더블이라면: Rotate+ 또는 Screen Orientation & Rotation.",
"나중에 설치할 앱까지 게임 전체, 동영상 앱 전체에 규칙 하나를 쓰고 싶다면: Pro를 쓰는 Rotate+ 또는 Rotation Control: Auto Rotate.",
"접근성 권한을 주고 싶지 않다면: Screen Orientation & Rotation은 이 권한을 쓰지 않습니다. Rotate+는 사용 기록 접근으로 대신할 수 있습니다.",
"잠금 화면 방향도 바꾸고 싶다면: Rotation Control: Auto Rotate와 Rotation은 접근성 권한으로 바꿀 수 있습니다. Rotate+에도 선택 기능으로 있습니다.",
"누워서 읽는다면: 표의 앱 모두 세로로 고정할 수 있습니다. Rotation Control (org.crape)과 Rotation을 뺀 앱은 옆으로 누웠을 때 쓰는 모드도 소개 글에 있습니다.",
"회전이 긴 자동화의 한 단계라면: MacroDroid에는 화면 회전을 강제하는 동작이 있고, 앱이 열릴 때 실행할 수 있습니다."]},
{"h":"Rotate+가 부족한 점","p":["무료판의 앱별 규칙은 1개입니다. 더 많은 규칙, 카테고리 규칙, 조건, 플로팅 버튼, 그리고 빠른 설정 타일, 위젯, 앱 바로가기는 Pro에 들어 있습니다. Screen Orientation & Rotation은 앱별 규칙, 타일, 위젯, 플로팅 컨트롤을 유료판 없이 제공합니다. Rotate+는 더 최근에 나온 앱이고 다운로드 수도 다른 앱보다 훨씬 적습니다. 무료판에는 광고가 있고, Pro에서는 없어집니다."]},
{"h":"어떤 회전 앱도 약속할 수 없는 것","p":[
"이런 앱은 대부분 보이지 않는 아주 작은 창을 띄워 안드로이드에 방향을 요청합니다. 그래서 세로 전용으로 만든 앱은 가로에서 늘어나거나 잘려 보이고 쓰기 불편할 수 있습니다. 회전 앱이 아니라 그 앱의 화면 구성 때문입니다.",
"안드로이드 16부터 짧은 쪽이 600dp 이상인 화면, 곧 대부분의 태블릿과 펼친 폴더블은 안드로이드 16에 맞춰 업데이트된 앱의 방향 요청을 무시합니다. 이런 화면에서는 회전 앱이 시스템 회전 설정을 대신 바꿔야 합니다. 대부분의 휴대폰은 해당하지 않습니다.",
"좋은 점도 있습니다. 이런 태블릿에서는 세로로만 있던 앱도 업데이트되었다면 가로에서 저절로 화면을 채우므로, 자동 회전만 켜도 충분할 수 있습니다. 게임은 예외라서 자기 방향을 그대로 지킬 수 있습니다. 앱 개발사가 당분간 이 변경에서 빠질 수도 있습니다.",
"일부 시스템 화면은 무엇을 골라도 자기 방향을 지킵니다."]},
{"h":"먼저 써 볼 기본 기능","p":[
"빠른 설정: 자동 회전을 끄고 휴대폰을 돌려 보세요. 많은 휴대폰에서 작은 회전 버튼이 나타나고, 한 번 누르면 그때만 화면이 돌아갑니다.",
"삼성 갤럭시: 모드 및 루틴에서 앱이 열릴 때를 조건으로, 디스플레이의 화면 방향을 동작으로 하는 루틴을 만듭니다. BGR과 Android Police의 안내 글에 방법이 나와 있습니다. 세로 전용 앱까지 돌릴 수 있는지는 저희가 확인하지 못했습니다.",
"앱 화면 비율 메뉴가 있는 태블릿과 폴더블: 안드로이드 14 이상의 일부 기기는 설정에서 앱을 전체 화면으로 바꿀 수 있습니다. 화면 방향이 아니라 앱의 모양을 바꾸는 기능이지만, 양옆의 검은 여백을 없앨 수 있습니다."]},
{"h":"Rotate+ 시작하기","p":[],"steps":["Google Play에서 Rotate+를 설치하고 '다른 앱 위에 표시'를 허용합니다.","가로, 세로 등 모드를 하나 누릅니다. 휴대폰 전체에 바로 적용됩니다.","앱 하나에만 쓰려면 앱별 규칙에서 규칙을 추가하고, 요청이 나오면 사용 기록 접근이나 접근성을 허용한 뒤 그 앱을 열어 확인합니다."]}],
"faq":[
{"q":"세로로만 되는 앱을 가로로 강제하려면 어떻게 하나요?","a":"Rotate+, Screen Orientation Control, Screen Orientation & Rotation처럼 앱이 정한 방향을 덮어쓰는 회전 앱에서 그 앱을 가로로 정하세요. 대부분의 앱에서 되지만, 가로용으로 만든 앱이 아니라서 화면이 어색해 보일 수 있습니다."},
{"q":"안드로이드 16으로 올린 뒤 태블릿에서 회전 앱이 안 되는 이유는 무엇인가요?","a":"안드로이드 16 이상의 큰 화면은 회전 앱이 보통 쓰는 요청을 무시합니다. 쓰는 앱에 시스템 회전 설정을 쓰는 방식이 있는지 확인하세요. Rotate+는 알아서 그 방식으로 바꾸고, Screen Orientation & Rotation은 고정 모드 네 가지가 그렇게 된다고 밝히고 있습니다."},
{"q":"앱마다 화면 회전을 따로 정하는 무료 앱은 무엇이 좋나요?","a":"여러 앱에 무료로 쓰려면 Screen Orientation & Rotation이나 Screen Orientation Control을 써 보세요. 둘 다 광고가 있는 무료 앱입니다. Rotate+는 앱별 규칙 1개까지 무료이고, 더 만들려면 Pro가 필요합니다."},
{"q":"차량 헤드유닛을 가로로 고정할 수 있나요?","a":"대부분 됩니다. 회전 앱에서 기기 전체를 가로로 정하고, 기기가 켜질 때 함께 시작하게 하세요. 그래도 옆으로 열리는 앱이 있으면 그 앱에 규칙을 추가합니다. 헤드유닛은 기기마다 차이가 크니 주차한 상태에서 쓰는 앱으로 확인하세요."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"안드로이드만으로 할 수 있는 것","p":[
"빠른 설정의 '자동 회전'은 휴대폰을 돌리는 대로 화면을 돌리는데, 모든 앱에 한꺼번에 적용됩니다. 끄면 화면이 그대로 있고, 많은 휴대폰에서는 이때 휴대폰을 돌리면 내비게이션 바에 작은 회전 버튼이 나타나 그 한 번만 돌릴 수 있습니다.",
"안드로이드 자체에는 앱마다 다른 방향을 기억하는 설정이 없습니다. 삼성 갤럭시에서는 모드 및 루틴의 루틴으로 앱이 열릴 때 화면 방향을 바꿀 수 있습니다. 휴대폰에서 세로 전용으로 만든 앱은 자동 회전을 켜도 세로로 남습니다."]},
{"h":"안드로이드 16 태블릿과 큰 화면","p":["안드로이드 16부터는 태블릿이나 펼친 폴더블 같은 큰 화면이 앱의 일반 회전 요청을 무시합니다. 회전 앱이 보통 방향을 강제할 때 쓰는 바로 그 요청입니다. Rotate+는 이를 감지해 시스템 회전 설정 방식으로 알아서 바꾸므로, 큰 화면에서도 계속 동작합니다. 이런 화면에서는 세로로만 있던 앱도 저절로 도는 경우가 많지만, 게임은 자기 방향을 그대로 지킬 수 있습니다."]},
{"h":"Rotate+로 설정하기","p":["Rotate+(저희 앱)는 휴대폰 전체나 앱마다 화면 방향을 한 번 눌러 고정합니다. 루팅이 필요 없습니다. 무료판에는 앱별 규칙 1개가 들어 있고, Pro에는 개수 제한이 없습니다."],
"steps":["Google Play에서 Rotate+를 설치하고 실행한 뒤, 요청이 나오면 '다른 앱 위에 표시'를 허용합니다.","모드를 하나 누릅니다. 자동, 세로, 가로, 거꾸로 세로, 거꾸로 가로, 지금 방향 고정 중에서 고르면 휴대폰 전체에 바로 적용됩니다.","앱별 규칙을 쓰려면 요청이 나올 때 접근성(또는 사용 기록 접근)을 허용한 뒤, 앱과 방향을 고릅니다. 예를 들어 동영상 앱은 가로, 채팅은 세로로 정합니다.","그 앱을 열면 규칙이 적용되고, 앱에서 나오면 풀립니다."]},
{"h":"앱이 화면을 다시 돌려 놓을 때","p":[
"어떤 앱은 자기 방향을 다시 정해 버립니다. 방향 지키기가 고른 방향으로 되돌리고, 계속 버티는 앱과는 더 싸우지 않아 화면이 반복해서 돌지 않습니다. 기기에서 화면이 아예 돌지 않으면 Rotate+가 알려 주고, [바꾸기] 버튼으로 회전 방식을 바꿀 수 있습니다.",
"잠깐만 필요할 때는 이 앱만 돌리기가 보고 있는 앱만 반대 방향으로 돌렸다가, 다른 앱으로 가거나 화면을 끄면 저절로 풀립니다. Pro에서는 빠른 설정 타일 2개, 홈 화면 위젯, 앱 바로가기로 언제든 한 번에 조작할 수 있습니다."]},
{"h":"조건과 플로팅 버튼","p":["Pro에서는 앱별 규칙을 필요한 만큼 만들 수 있고, 게임이나 동영상 앱 전체에 쓰는 카테고리 규칙, 충전 중·이어폰 연결·블루투스 기기·차량이나 책상 거치대·통화 중·정한 시간대·폴더블을 접거나 펼 때 방향을 알아서 바꾸는 조건, 다른 앱 위에 뜨는 플로팅 회전 버튼도 쓸 수 있습니다."]}],
"faq":[
{"q":"세로만 지원하는 앱도 가로로 강제할 수 있나요?","a":"대부분 됩니다. Rotate+가 바로 그걸 위한 앱입니다. 루팅 없이, 보이지 않는 1픽셀 창으로 고른 방향을 지킵니다. 세로 전용으로 만든 앱은 늘어나거나 잘려 보일 수 있습니다. 앱이 화면을 다시 돌려 놓으면 방향 지키기가 고른 방향으로 되돌리고, 계속 버티면 Rotate+가 더 시도하지 않아 화면이 반복해서 돌지 않습니다."},
{"q":"루팅이 필요한가요?","a":"아니요. Rotate+는 루팅 없이 동작합니다. 앱의 일반 회전 요청을 무시하는 안드로이드 16 큰 화면에서는 시스템 회전 설정 방식으로 알아서 바꿉니다."},
{"q":"Rotate+는 왜 접근성 권한을 요청하나요?","a":"앱별 규칙을 위해 지금 화면에 떠 있는 앱이 무엇인지 알아내고, 보이지 않는 1픽셀 창으로 고른 방향을 지키는 데만 씁니다. Rotate+는 화면 내용, 글자, 비밀번호를 절대 읽지 않습니다. 사용 기록 접근으로 대신할 수도 있습니다."},
{"q":"모든 화면에서 동작하나요?","a":"전부는 아닙니다. Samsung 휴대폰의 일부 설정 화면처럼 몇몇 시스템 화면은 고른 방향을 따르지 않을 수 있습니다. 그 화면에서 나오면 바로 돌아옵니다."}]}}}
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
