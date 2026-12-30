# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다.
edit 는 i18n/guides/{en,ko}.json 의 지금 글을 읽어(읽기만) 틀린 곳만 바꾼 sections·faq 전체를 낸다. 단락·항목 수는 그대로다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); G=os.path.join(H,"..","..","..","i18n","guides")
A="compare-floating-browsers-android"; W="compare-always-on-top-browsers-windows"; S="floating-browser-over-other-apps-android"
D="2026-12-30"
en={"new":{A:{"app":"floatweb","updated":D,
"title":"Floating browsers for Android compared: 7 apps and what your phone already does",
"desc":"Floating Apps, Overlays, Float Browser, Overlay Web, FloatWeb+, Orbit and Floating Browser compared, plus Samsung pop-up view and Android 17 bubbles: windows, ads and paid versions.",
"intro":"If you only need a web page over another app now and then, try what your phone already has: pop-up view on Samsung Galaxy, or bubbles on Android 17. If you open the same sites again and again and want each one back in its own place and size, FloatWeb+ fits. If you mostly tap links in chats and want to read them later, look at Orbit. If you also want a floating calculator, notes or widgets, Floating Apps or Overlays does more than a browser.",
"sections":[
{"h":"Who wrote this","p":["We make FloatWeb+, one of the apps below. The facts about the other apps come from their Google Play listings, and those about Samsung and Android from Samsung's and Google's own pages, all checked on December 30, 2026. \"Not stated\" means the listing does not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Several pages at once","Folds away to","See-through window","Ads","Paid version"],"rows":[
["Floating Apps","10M+","Yes, several floating windows","Minimized, form not stated","Yes","Yes","Yes, also as a separate paid app"],
["Overlays","1M+","Yes, several floating windows","Bubble","Yes","Yes","Pro"],
["Float Browser","500K+","Not stated","The left or right screen edge","Not stated","Yes","None shown"],
["Overlay Web","100K+","Not stated","Not stated","Not stated","Yes","In-app purchases"],
["FloatWeb+ (ours)","1K+","One window in the free version, more with Pro","Icon or title chip","Yes","Yes, but never in the floating window","Pro"],
["Orbit","1K+","Yes, several links in one bubble","Bubble","Not stated","Yes","Premium and Pro"],
["Floating Browser - Multitask","500+","Yes, several bubbles","Bubble","Yes, 50% to 100%","Yes","None shown"]]}},
{"h":"Which one fits you","p":[
"The same few sites every day: FloatWeb+. Each saved site reopens where you left it, and you can put a site on the home screen with its own icon.",
"A game wiki, map or guide over a game: FloatWeb+ or Floating Browser - Multitask. Both fold the page away when you need the whole screen.",
"Links from chats to read later: Orbit. It can open links quietly in a bubble while you stay in the chat. Its listing says it hands logins, payments and downloads over to your main browser.",
"More than a browser: Floating Apps comes with more than 41 small apps, such as notes, a calculator and a PDF viewer. Overlays adds floating widgets, shortcuts and automatic triggers.",
"Taps that go through the window to the app below: Overlays (click through) or FloatWeb+ (Touch pass-through).",
"The same site list on a Windows PC: FloatWeb+ has a Windows version. Syncing the list is a Pro feature.",
"Nothing to install: Samsung pop-up view, split screen or Android 17 bubbles, described below."]},
{"h":"Where FloatWeb+ is weaker","p":["The free version keeps one floating window open and saves up to 5 sites. There are no tabs inside a window and no reader mode, and it is not meant to replace your main browser. The app's own screens show ads in the free version; Pro removes them. It has far fewer downloads than Floating Apps or Overlays. There is no iPhone version."]},
{"h":"What your phone can do without an app","p":[
"Samsung Galaxy: open Recents, tap the icon of your browser and choose \"Open in pop-up view\". You can move and resize the window, or minimize it to a floating icon. Samsung says it does not work on the front screen of the Galaxy Z Fold and Z Flip.",
"Split screen: two apps share the screen, so nothing floats and each gets only a part. On Pixel phones, open the recent apps, tap the app's icon and choose \"Split screen\". Not every app supports it.",
"Android 17 bubbles: long-press an app icon and choose the bubble option. The app opens in a floating window, and you can have up to five. When you tap outside it, it shrinks to an icon, so the page does not stay open while you use the app below. Google says this came to Pixel first, with other phones following during 2026.",
"In all three, the whole browser goes into the window, with its address bar and buttons. A floating browser leaves more room for the page and remembers your sites."]},
{"h":"How to start with FloatWeb+","p":[],"steps":["Install FloatWeb+ from Google Play and tap \"Add site\" to enter a web address.","Tap the site and allow \"Display over other apps\" when asked. The site opens in a floating window.","Drag the title bar to move it and the corner to resize it. Tap ⌄ to hide the title bar or to minimize the window to an icon or a title chip."]}],
"faq":[
{"q":"What is the best floating browser for Android?","a":"It depends on what you open. For sites you return to every day, FloatWeb+ keeps a list and remembers each window. For links you want to read later, Orbit collects them in a bubble. For a set of floating tools with a browser among them, look at Floating Apps or Overlays."},
{"q":"How can I keep a website open on top of other apps on Android?","a":"Use a floating browser such as FloatWeb+, or on a Samsung Galaxy open your browser in pop-up view from Recents. A floating browser needs the \"Display over other apps\" permission. Android 17 bubbles also float an app, but they fold up when you tap outside them."},
{"q":"Is there a floating browser that works on both Android and Windows?","a":"FloatWeb+ has an Android app and a Windows app. With Pro, your saved sites sync between them through your own Google Drive. Sign-ins and window positions stay on each device."},
{"q":"Why does my floating browser not appear over other apps?","a":"Usually the \"Display over other apps\" permission is off. Turn it on for the app in your phone's Settings. Some low-memory Android Go phones do not allow it at all, and floating browsers do not work there."}]},
W:{"app":"floatwebwin","updated":D,
"title":"How to keep a web page always on top in Windows: 7 ways compared",
"desc":"PowerToys, browser picture-in-picture, FloatWeb+, Flōt, Overlay Browser, Transparent Browser and WindowTop compared: what stays on top, opacity, click-through and cost.",
"intro":"If you want to keep the browser you already use on top, install Microsoft PowerToys and press Win+Ctrl+T. It is free. If you only want to watch a video, your browser's picture-in-picture button is enough and needs nothing installed. If you want certain sites in small windows of their own, see-through or with clicks passing through, choose FloatWeb+. For a wiki over a game, Overlay Browser is made for that.",
"sections":[
{"h":"Who wrote this","p":["We make FloatWeb+, one of the tools below. The facts about the others come from Microsoft's help pages, the Microsoft Store listings and each tool's own website or GitHub page, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is alphabetical."]},
{"h":"At a glance","p":[],"table":{"head":["Tool","What stays on top","See-through","Clicks pass through","Cost"],"rows":[
["Browser picture-in-picture (Chrome, Edge, Firefox, Opera)","Only the video","Not stated","Not stated","Free, already in the browser"],
["FloatWeb+ (ours)","Any website in its own window, when you turn on Always on top","Yes, down to 30%","Yes","Free version, and a paid Pro"],
["Flōt","A website","Yes","Yes","Open source"],
["Overlay Browser","Websites in tabs, listed for each game","Yes","Not stated","Free, open source"],
["PowerToys Always On Top","Any window, including your own browser","Not stated","Not stated","Free, from Microsoft"],
["Transparent Browser","Websites in tabs","Yes, down to 10%","Not stated","Free with ads, and a paid Pro"],
["WindowTop","Any window, including your own browser","Yes","Yes","Free for personal use from its website, and a paid Pro"]]}},
{"h":"Which one fits you","p":[
"Your usual browser with its tabs, passwords and extensions: PowerToys, or WindowTop if you also want the window see-through.",
"One video while you work: picture-in-picture. In Edge, hover over the video and click the icon. In Chrome, click the media control icon at the top right and choose \"Enter picture-in-picture\".",
"Several sites, each in its own small window: FloatWeb+. Each one reopens with its last position, size and opacity, and can be folded into an icon or a title chip. Having more than one open at once needs Pro.",
"A page laid over your document while you type: FloatWeb+, Flōt or WindowTop. All three can be see-through and let clicks through.",
"A wiki or map over a game: Overlay Browser shows and hides with a key and keeps a separate list of sites for each game.",
"The same site list on your phone: FloatWeb+ also has an Android app. Syncing the list is a Pro feature."]},
{"h":"Where FloatWeb+ is weaker","p":["It keeps only websites on top, not other programs. It is a separate browser, so you sign in to sites again, and your usual browser's bookmarks, saved passwords and extensions are not there. A window has no tabs. The free version keeps one window open and saves up to 5 sites. There is no Mac version."]},
{"h":"Two things to know first","p":[
"Full-screen games can cover everything. Overlay Browser's own listing says that games in exclusive full-screen mode may hide any window, and suggests setting the game to borderless windowed mode.",
"Older guides often suggest Glass Browser, a free see-through browser on GitHub. The newest change listed there is from July 2018. Flōt's author asks people not to type passwords in it or use it for banking, because it turns off some web protections. For sites where you sign in, use another tool."]},
{"h":"How to start with FloatWeb+","p":[],"steps":["Install FloatWeb+ from the Microsoft Store, type a website address and click Add.","Click the site. It opens in its own window.","Click ⋮ and choose \"Always on top\". Opacity and Click-through are in the same menu, and ⌄ hides the title bar or folds the window."]}],
"faq":[
{"q":"How do I keep a browser window always on top in Windows 11?","a":"Install Microsoft PowerToys, click the browser window and press Win+Ctrl+T. Press it again to unpin the window. If you want a single site in a small window instead of the whole browser, use a floating browser such as FloatWeb+."},
{"q":"Is there a transparent browser for Windows that I can click through?","a":"FloatWeb+ and Flōt both offer a see-through web window with a click-through mode. WindowTop does the same for the browser you already use. In FloatWeb+, you turn click-through off from the window's title bar or the system tray."},
{"q":"How can I keep an AI chat or a dashboard visible while I work?","a":"Picture-in-picture is made for videos, so use a tool that keeps the whole page on top. PowerToys pins your browser window. FloatWeb+ opens the page in a small window of its own and brings it back in the same place next time."},
{"q":"Can I show a website over a full-screen game?","a":"Often, if the game runs in borderless windowed mode. In exclusive full-screen mode the game may cover every other window. Overlay Browser is made for games, and it has the same limit. Its listing suggests borderless windowed mode."}]}},
"edit":{}}
ko={"new":{A:{"app":"floatweb","updated":D,
"title":"안드로이드 플로팅 브라우저 앱 7가지 비교: 휴대폰 기본 기능까지",
"desc":"Floating Apps, Overlays, Float Browser, Overlay Web, FloatWeb+, Orbit, Floating Browser와 갤럭시 팝업 화면, Android 17 버블을 비교했습니다. 창 개수, 광고, 유료판을 확인하세요.",
"intro":"가끔 다른 앱 위에 웹 페이지를 띄우는 정도라면 휴대폰에 이미 있는 기능부터 써 보세요. 갤럭시에는 팝업 화면이, Android 17에는 버블이 있습니다. 같은 사이트를 자주 열고, 사이트마다 두었던 자리와 크기 그대로 다시 열고 싶다면 FloatWeb+가 맞습니다. 채팅에서 받은 링크를 모아 두었다가 나중에 읽고 싶다면 Orbit을 보세요. 계산기, 메모, 위젯까지 띄우고 싶다면 브라우저보다 많은 일을 하는 Floating Apps나 Overlays가 있습니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 FloatWeb+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서, 삼성과 Android 기능은 삼성과 Google의 공식 페이지에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 소개 글에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","여러 페이지 함께 열기","접은 모습","비치는 창","광고","유료판"],"rows":[
["Floating Apps","1000만+","됨, 떠 있는 창 여러 개","최소화됨, 모양은 표시 없음","됨","있음","있음, 별도 유료 앱도 있음"],
["Overlays","100만+","됨, 떠 있는 창 여러 개","버블","됨","있음","Pro"],
["Float Browser","50만+","표시 없음","화면 왼쪽이나 오른쪽 가장자리","표시 없음","있음","표시 없음"],
["Overlay Web","10만+","표시 없음","표시 없음","표시 없음","있음","앱 내 구매"],
["FloatWeb+ (저희 앱)","1000+","무료판은 창 1개, Pro는 여러 개","아이콘 또는 제목 칩","됨","있음, 떠 있는 창에는 없음","Pro"],
["Orbit","1000+","됨, 버블 하나에 링크 여러 개","버블","표시 없음","있음","Premium과 Pro"],
["Floating Browser - Multitask","500+","됨, 버블 여러 개","버블","됨, 50~100%","있음","표시 없음"]]}},
{"h":"나에게 맞는 앱은","p":[
"매일 같은 사이트 몇 개를 본다면: FloatWeb+. 저장한 사이트마다 두었던 자리에 다시 열리고, 사이트를 전용 아이콘으로 홈 화면에 둘 수 있습니다.",
"게임 위에 공략, 지도, 위키를 띄운다면: FloatWeb+ 또는 Floating Browser - Multitask. 둘 다 화면 전체가 필요할 때 페이지를 접어 둘 수 있습니다.",
"채팅에서 받은 링크를 나중에 읽는다면: Orbit. 채팅을 계속하는 동안 링크를 버블 안에 조용히 열어 둘 수 있습니다. 소개 글에 따르면 로그인, 결제, 다운로드는 주로 쓰는 브라우저로 넘깁니다.",
"브라우저 말고도 필요하다면: Floating Apps에는 메모, 계산기, PDF 뷰어 등 작은 앱이 41개 넘게 들어 있습니다. Overlays에는 떠 있는 위젯과 바로가기, 자동 실행 조건이 있습니다.",
"터치가 창을 지나 아래 앱에 전달되어야 한다면: Overlays(click through) 또는 FloatWeb+(터치 통과).",
"윈도우 PC에서도 같은 사이트 목록을 쓰고 싶다면: FloatWeb+는 윈도우 버전이 있습니다. 목록 동기화는 Pro 기능입니다.",
"아무것도 설치하고 싶지 않다면: 아래에 설명한 갤럭시 팝업 화면, 분할 화면, Android 17 버블."]},
{"h":"FloatWeb+가 부족한 점","p":["무료판은 떠 있는 창을 1개까지 열고 사이트를 5개까지 저장합니다. 창 안에 탭이 없고 읽기용 화면도 없으며, 주로 쓰는 브라우저를 대신하는 앱은 아닙니다. 무료판은 앱 화면에 광고가 있고, Pro에서는 없어집니다. 다운로드 수는 Floating Apps나 Overlays보다 훨씬 적습니다. 아이폰 버전은 없습니다."]},
{"h":"앱을 설치하지 않고 할 수 있는 일","p":[
"삼성 갤럭시: 최근 앱 화면에서 브라우저 아이콘을 누르고 '팝업 화면으로 열기'를 고릅니다. 창을 옮기고 크기를 바꾸거나, 떠 있는 아이콘으로 최소화할 수 있습니다. 삼성 안내에 따르면 갤럭시 Z 폴드와 Z 플립의 바깥 화면에서는 되지 않습니다.",
"분할 화면: 두 앱이 화면을 나눠 씁니다. 떠 있는 창이 아니라서 앱마다 화면의 일부만 쓰게 됩니다. Pixel에서는 최근 앱 화면에서 앱 아이콘을 누르고 분할 화면을 고릅니다. 지원하지 않는 앱도 있습니다.",
"Android 17 버블: 앱 아이콘을 길게 누르고 버블로 여는 항목을 고릅니다. 앱이 떠 있는 창으로 열리고 5개까지 만들 수 있습니다. 창 바깥을 누르면 아이콘으로 줄어들기 때문에, 아래 앱을 쓰는 동안 페이지가 계속 펼쳐져 있지는 않습니다. Google은 Pixel에 먼저 배포하고 다른 휴대폰은 2026년 중에 차례로 적용한다고 안내했습니다.",
"세 가지 모두 주소창과 버튼까지 브라우저 전체가 창에 들어갑니다. 플로팅 브라우저는 페이지가 보이는 자리가 더 넓고 사이트를 기억합니다."]},
{"h":"FloatWeb+ 시작하기","p":[],"steps":["Google Play에서 FloatWeb+를 설치하고 '사이트 추가'를 눌러 웹 주소를 입력합니다.","사이트를 누르고, 안내가 나오면 '다른 앱 위에 표시'를 허용합니다. 사이트가 떠 있는 창으로 열립니다.","제목줄을 끌어 옮기고 모서리를 끌어 크기를 바꿉니다. ⌄를 누르면 제목줄을 숨기거나 창을 아이콘이나 제목 칩으로 접을 수 있습니다."]}],
"faq":[
{"q":"안드로이드 플로팅 브라우저는 무엇이 좋나요?","a":"무엇을 여는지에 따라 다릅니다. 매일 다시 여는 사이트라면 목록을 두고 창마다 자리를 기억하는 FloatWeb+가 맞습니다. 나중에 읽을 링크라면 버블에 모아 두는 Orbit이 있습니다. 브라우저를 포함해 여러 도구를 띄우고 싶다면 Floating Apps나 Overlays를 보세요."},
{"q":"안드로이드에서 웹사이트를 다른 앱 위에 계속 띄워 두려면 어떻게 하나요?","a":"FloatWeb+ 같은 플로팅 브라우저를 쓰거나, 갤럭시라면 최근 앱 화면에서 브라우저를 팝업 화면으로 여세요. 플로팅 브라우저에는 '다른 앱 위에 표시' 권한이 필요합니다. Android 17 버블도 앱을 띄우지만 창 바깥을 누르면 접힙니다."},
{"q":"안드로이드와 윈도우에서 모두 쓸 수 있는 플로팅 브라우저가 있나요?","a":"FloatWeb+는 안드로이드 앱과 윈도우 앱이 있습니다. Pro에서는 저장한 사이트가 본인의 Google Drive를 통해 동기화됩니다. 로그인과 창 위치는 기기마다 따로 남습니다."},
{"q":"플로팅 브라우저가 다른 앱 위에 나타나지 않는 이유는 무엇인가요?","a":"대부분 '다른 앱 위에 표시' 권한이 꺼져 있기 때문입니다. 휴대폰 설정에서 그 앱의 권한을 켜세요. 메모리가 적은 일부 Android Go 폰은 이 권한을 아예 허용하지 않아 플로팅 브라우저를 쓸 수 없습니다."}]},
W:{"app":"floatwebwin","updated":D,
"title":"윈도우에서 웹 페이지를 항상 위에 띄우는 방법 7가지 비교",
"desc":"PowerToys, 브라우저 PIP, FloatWeb+, Flōt, Overlay Browser, Transparent Browser, WindowTop을 비교했습니다. 무엇이 위에 뜨는지, 불투명도, 클릭 통과, 비용을 확인하세요.",
"intro":"지금 쓰는 브라우저를 그대로 맨 위에 두고 싶다면 Microsoft PowerToys를 설치하고 Win+Ctrl+T를 누르세요. 무료입니다. 영상만 보면 된다면 브라우저에 있는 PIP(화면 속 화면) 버튼으로 충분하고, 설치할 것도 없습니다. 특정 사이트를 작은 창으로 따로 띄우고, 비치게 하거나 클릭을 통과시키고 싶다면 FloatWeb+가 맞습니다. 게임 위에 위키를 띄우는 용도라면 그 목적으로 만든 Overlay Browser가 있습니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 도구 가운데 FloatWeb+는 저희가 만든 앱입니다. 다른 도구에 관한 내용은 Microsoft 도움말, Microsoft Store 소개 글, 각 도구의 공식 사이트나 GitHub 페이지에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 영어 이름의 알파벳순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["도구","맨 위에 뜨는 것","비치게 하기","클릭 통과","비용"],"rows":[
["브라우저 PIP (Chrome, Edge, Firefox, Opera)","영상만","표시 없음","표시 없음","무료, 브라우저에 들어 있음"],
["FloatWeb+ (저희 앱)","모든 웹사이트를 각각의 창으로, '항상 위에 표시'를 켰을 때","됨, 30%까지","됨","무료판과 유료 Pro"],
["Flōt","웹사이트","됨","됨","오픈 소스"],
["Overlay Browser","게임별 목록에 있는 웹사이트, 탭으로","됨","표시 없음","무료, 오픈 소스"],
["PowerToys 항상 위(Always On Top)","쓰던 브라우저를 포함한 모든 창","표시 없음","표시 없음","무료, Microsoft 제공"],
["Transparent Browser","웹사이트, 탭으로","됨, 10%까지","표시 없음","광고 있는 무료판과 유료 Pro"],
["WindowTop","쓰던 브라우저를 포함한 모든 창","됨","됨","공식 사이트판은 개인 사용 무료, 유료 Pro"]]}},
{"h":"나에게 맞는 방법은","p":[
"탭, 비밀번호, 확장 프로그램이 있는 평소 브라우저를 그대로 쓴다면: PowerToys. 창을 비치게도 하고 싶다면 WindowTop.",
"일하면서 영상 하나를 본다면: PIP. Edge에서는 영상에 마우스를 올리고 아이콘을 누릅니다. Chrome에서는 오른쪽 위의 미디어 제어 아이콘을 누르고 PIP 모드를 시작합니다.",
"사이트 여러 개를 각각 작은 창으로 둔다면: FloatWeb+. 사이트마다 마지막 위치, 크기, 불투명도로 다시 열리고, 아이콘이나 제목 칩으로 접을 수 있습니다. 창을 2개 이상 함께 열려면 Pro가 필요합니다.",
"문서 위에 페이지를 겹쳐 놓고 글을 쓴다면: FloatWeb+, Flōt, WindowTop. 셋 다 비치게 할 수 있고 클릭이 통과됩니다.",
"게임 위에 위키나 지도를 띄운다면: Overlay Browser. 키를 눌러 띄우고 숨기며, 게임마다 사이트 목록을 따로 둡니다.",
"휴대폰에서도 같은 사이트 목록을 쓰고 싶다면: FloatWeb+는 안드로이드 앱도 있습니다. 목록 동기화는 Pro 기능입니다."]},
{"h":"FloatWeb+가 부족한 점","p":["웹사이트만 맨 위에 둘 수 있고 다른 프로그램은 고정하지 못합니다. 평소 브라우저와 별개라서 사이트에 다시 로그인해야 하고, 평소 브라우저의 북마크, 저장된 비밀번호, 확장 프로그램은 쓸 수 없습니다. 창 안에 탭이 없습니다. 무료판은 창을 1개까지 열고 사이트를 5개까지 저장합니다. 맥 버전은 없습니다."]},
{"h":"먼저 알아 둘 두 가지","p":[
"전체 화면 게임은 다른 창을 모두 덮을 수 있습니다. Overlay Browser 소개 글에서도 독점 전체 화면으로 실행한 게임은 어떤 창이든 가릴 수 있다며, 게임을 테두리 없는 창 모드로 바꾸라고 안내합니다.",
"오래된 안내 글에서는 GitHub에 있는 무료 투명 브라우저 Glass Browser를 자주 권합니다. 그 페이지에 올라온 가장 최근 변경은 2018년 7월입니다. Flōt는 일부 웹 보안 기능을 끄기 때문에, 만든 사람이 비밀번호를 입력하거나 은행 업무에 쓰지 말라고 안내합니다. 로그인하는 사이트에는 다른 도구를 쓰세요."]},
{"h":"FloatWeb+ 시작하기","p":[],"steps":["Microsoft Store에서 FloatWeb+를 설치하고, 웹사이트 주소를 입력한 뒤 추가를 누릅니다.","사이트를 누르면 별도 창으로 열립니다.","⋮를 누르고 '항상 위에 표시'를 고릅니다. 불투명도와 클릭 통과도 같은 메뉴에 있고, ⌄로 제목줄을 숨기거나 창을 접을 수 있습니다."]}],
"faq":[
{"q":"윈도우 11에서 브라우저 창을 항상 위에 두려면 어떻게 하나요?","a":"Microsoft PowerToys를 설치하고 브라우저 창을 누른 뒤 Win+Ctrl+T를 누르세요. 다시 누르면 고정이 풀립니다. 브라우저 전체가 아니라 사이트 하나만 작은 창으로 띄우고 싶다면 FloatWeb+ 같은 플로팅 브라우저를 쓰세요."},
{"q":"클릭이 통과되는 윈도우용 투명 브라우저가 있나요?","a":"FloatWeb+와 Flōt는 비치는 웹 창과 클릭 통과 모드를 제공합니다. WindowTop은 지금 쓰는 브라우저 창에 같은 일을 합니다. FloatWeb+에서는 창의 제목줄이나 시스템 트레이에서 클릭 통과를 끌 수 있습니다."},
{"q":"일하는 동안 AI 채팅이나 대시보드를 계속 보이게 하려면 어떻게 하나요?","a":"PIP는 영상용이므로 페이지 전체를 위에 두는 도구를 쓰세요. PowerToys는 브라우저 창을 고정합니다. FloatWeb+는 그 페이지를 작은 창으로 따로 열고, 다음에도 같은 자리에 다시 엽니다."},
{"q":"전체 화면 게임 위에 웹사이트를 띄울 수 있나요?","a":"게임이 테두리 없는 창 모드로 실행되면 대체로 됩니다. 독점 전체 화면에서는 게임이 다른 창을 모두 덮을 수 있습니다. Overlay Browser는 게임용으로 만든 도구이고, 같은 제약이 있어 소개 글에서 테두리 없는 창 모드를 권합니다."}]}},
"edit":{}}

# ---- 기존 글 고치기: (sections 자리, 단락 자리, 옛 문장, 새 문장) / faq 마지막 답
FIX={"en":{"p":[
(1,0,"Other Android phones may offer split screen instead, which halves the screen rather than floating a window.","Other Android phones have split screen, which divides the screen rather than floating a window. Android 17 adds bubbles, first on Pixel: long-press an app icon to open the app in a floating window. A bubble shrinks to an icon when you tap outside it."),
(2,0,"Whether this works depends on your plan and region, and it only covers YouTube videos, not websites or other video sites.","If nothing happens, check that picture-in-picture is allowed for YouTube in your phone's settings and turned on in the YouTube app. YouTube says music content needs a Premium membership. It only covers YouTube videos, not websites or other video sites."),
(5,1,"You can also open several sites in separate windows, and put a site on your home screen with its own icon to open it floating in one tap. If you do not want the window to move by accident, turn on \"Lock window\" in the ⋮ menu.","With Pro you can also open several sites in separate windows; the free version keeps one window open. You can put a site on your home screen with its own icon to open it floating in one tap. If you do not want the window to move by accident, tap the padlock in the title bar.")],
"a":"No. The app does not collect the addresses of the sites you open, and your cookies and logins stay on your phone. If you turn on sync, a Pro feature, your saved sites and their settings are kept in a private app folder in your own Google Drive. The websites you open follow their own privacy policies."},
"ko":{"p":[
(1,0,"다른 안드로이드 폰에는 대신 분할 화면이 있을 수 있는데, 창을 띄우는 것이 아니라 화면을 반으로 나눕니다.","다른 안드로이드 폰에는 분할 화면이 있는데, 창을 띄우는 것이 아니라 화면을 나눕니다. Android 17에는 버블이 새로 생겼고 Pixel부터 적용됐습니다. 앱 아이콘을 길게 눌러 떠 있는 창으로 열 수 있지만, 창 바깥을 누르면 아이콘으로 줄어듭니다."),
(2,0,"이 기능을 쓸 수 있는지는 요금제와 지역에 따라 다르고, YouTube 영상에만 해당하며 웹사이트나 다른 영상 사이트에는 쓸 수 없습니다.","아무 변화가 없다면 휴대폰 설정에서 YouTube의 화면 속 화면이 허용되어 있는지, YouTube 앱에서도 켜져 있는지 확인하세요. YouTube 안내에 따르면 음악 콘텐츠에는 Premium 멤버십이 필요합니다. YouTube 영상에만 해당하며 웹사이트나 다른 영상 사이트에는 쓸 수 없습니다."),
(5,1,"여러 사이트를 각각 다른 창으로 열 수도 있고, 사이트를 전용 아이콘으로 홈 화면에 두면 한 번 눌러 바로 띄워 열 수 있습니다. 창이 실수로 움직이지 않게 하려면 ⋮ 메뉴에서 '창 고정'을 켜세요.","Pro에서는 여러 사이트를 각각 다른 창으로 열 수도 있습니다. 무료판은 창을 1개까지 엽니다. 사이트를 전용 아이콘으로 홈 화면에 두면 한 번 눌러 바로 띄워 열 수 있습니다. 창이 실수로 움직이지 않게 하려면 제목줄의 자물쇠를 누르세요.")],
"a":"아니요. 앱은 여는 사이트의 주소를 수집하지 않으며, 쿠키와 로그인 정보는 휴대폰에만 남습니다. Pro 기능인 동기화를 켜면 저장한 사이트와 사이트 설정이 본인 Google Drive의 비공개 앱 폴더에 저장됩니다. 여는 웹사이트에는 그 사이트의 개인정보처리방침이 적용됩니다."}}
CH={}
for l,d in (("en",en),("ko",ko)):
    g=json.load(open(os.path.join(G,l+".json"),encoding="utf-8"))["guides"][S]; CH[l]=[]
    for i,j,a,b in FIX[l]["p"]:
        p=g["sections"][i]["p"]
        assert a in p[j] or b in p[j],(l,i,j)
        p[j]=p[j].replace(a,b); CH[l].append((a,b))
    CH[l].append((g["faq"][-1]["a"],FIX[l]["a"])); g["faq"][-1]["a"]=FIX[l]["a"]
    d["edit"][S]={"updated":D,"sections":g["sections"],"faq":g["faq"]}

def md(d,l):
    o=[]
    for k,g in d["new"].items():
        o+=[f"## {g['title']}",f"`{k}`","",g["desc"],"",g["intro"],""]
        for s in g["sections"]:
            o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
            if "table" in s:
                t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
            o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
        o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    o+=[f"## (edit) `{S}`",""]
    for a,b in CH[l]: o+=[f"- ~~{a}~~  \n  → {b}"]
    return "\n".join(o)+"\n"
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko,"ko")+"\n---\n\n# English\n\n"+md(en,"en"))
def shape(a): return {k:shape(v) for k,v in a.items() if k!="blog"} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko)
for d in (en,ko):
    for g in d["new"].values():
        for s in g["sections"]:
            if "table" in s: assert all(len(r)==len(s["table"]["head"]) for r in s["table"]["rows"])
print("ok")
