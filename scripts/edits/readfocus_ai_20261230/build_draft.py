# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-reading-ruler-apps-android"; W="compare-reading-rulers-windows"; S="reading-ruler-windows"
D="2026-12-30"
en={"new":{A:{"app":"readfocus","updated":D,
"title":"Reading ruler apps for Android compared: 5 apps, overlays, ads and paid versions",
"desc":"ReadFocus+, Readstrip, Dyslexia Reader, Moon+ Reader and Google's Reading mode compared: which work over any app, which only open their own books, and what is free.",
"intro":"First decide where you read. To keep a ruler over the apps you already use, such as a browser, Kindle or a PDF viewer, choose ReadFocus+ or Readstrip. If you read your own EPUB files, a book reader with a ruler inside is simpler: Moon+ Reader, or Dyslexia Reader if you also want dyslexia fonts. If larger text and read-aloud help you more than a ruler, start with Google's free Reading mode.",
"sections":[
{"h":"Who wrote this","p":["We make ReadFocus+, one of the apps below. The facts about the other apps come from their Google Play listings, checked on December 30, 2026. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Works over other apps","Reading ruler","Ads","Paid version"],"rows":[
["Moon+ Reader","10M+","No, opens your book files","Yes, 6 styles","Yes, removed in Pro","Pro version"],
["Reading mode (Google)","1M+","Shows the text of the page you are on in its own view","None in the listing","No","None"],
["ReadFocus+ (ours)","1K+","Yes","Line highlight, mask, or a ruler that covers the lines below","Yes, in the free version","Pro"],
["Readstrip","10+","Yes","Mask with buttons to move line by line","Yes, but not while you read","One-time"],
["Dyslexia Reader","10+","No, opens your book files","Dims every line except yours","Not shown in the listing","Pro"]]}},
{"h":"Which one fits you","p":[
"One ruler for every app: ReadFocus+ or Readstrip. ReadFocus+ has three modes and 10 color themes, and there is a Windows version. Readstrip moves one line at a time with buttons and can remember a separate strip for each app in its paid version.",
"A colored tint on the line: ReadFocus+. You can pick any color and set how strong it is.",
"The rest of the screen fully dark: Readstrip. It has an optional full cover mode that uses the Accessibility permission.",
"Dyslexia fonts and wider spacing: Dyslexia Reader for your own books. An overlay cannot change the font inside another app.",
"A large library in many formats: Moon+ Reader.",
"Listening while you read: Reading mode reads web pages and app text aloud."]},
{"h":"Where ReadFocus+ is weaker","p":["You move the strip yourself by dragging its tab. It does not follow your eyes or scroll with the text, and it has no line-by-line buttons like Readstrip. It cannot change fonts or spacing, and it does not read aloud. The free version shows ads; Pro removes them. It has far fewer downloads than Moon+ Reader. There is no iPhone version."]},
{"h":"What no overlay can do on Android 12 and later","p":["Android limits how dark an overlay can be, to about 80%, if your taps are to reach the app underneath. That is why the dimmed part is usually not fully black. An app can go darker only with an extra permission such as Accessibility. Before you allow it, read what the app says it uses the permission for."]},
{"h":"How to start with ReadFocus+","p":[],"steps":["Install ReadFocus+ from Google Play and allow \"Display over other apps\".","Choose Highlight, Mask or Ruler, and turn on the focus strip.","Open what you want to read and drag the tab to your line. Tap ⋮ on the tab to change the height or opacity."]}],
"faq":[
{"q":"What is the best reading ruler app for Android that works over any app?","a":"Among these five, only ReadFocus+ and Readstrip put a ruler over other apps. Choose ReadFocus+ for a colored highlight, a choice of three modes or a Windows version, and Readstrip for line-by-line buttons."},
{"q":"Is there a colored overlay for Kindle and Chrome on Android?","a":"Yes. ReadFocus+ lays a colored strip over the app you are reading in, including Kindle and Chrome. It colors the line you are on, not the whole screen. For a tint over the whole screen, look for a screen filter app, or the color filter in the Accessibility settings of some phones."},
{"q":"How do I stop losing my line in a long PDF on Android?","a":"Keep your PDF app and put a ruler over it with ReadFocus+ or Readstrip. If the problem is that the app forgets your page, you need a reader that saves your place, such as Moon+ Reader."},
{"q":"Does a reading ruler treat dyslexia or ADHD?","a":"No. It is a reading aid, not a treatment. Many people find it easier to keep their place with one, so try it and keep the settings that feel comfortable."}]},
W:{"app":"readfocuswin","updated":D,
"title":"Reading rulers for Windows compared: 7 tools that work over any program",
"desc":"Dismantle, FocusBand, ReadEase, ReadFocus+, Reading Mask, Sensory Ruler and Tint and Track compared: how each one moves, whether clicks pass through, and what is free.",
"intro":"All seven tools put a reading band over any program, so they work in PDFs, Word and browsers. The main difference is how the band moves. If you want it to follow the mouse, look at ReadEase, FocusBand, Reading Mask or Tint and Track. If you want it to stay where you put it and move with keys, choose ReadFocus+. If you want the exact line or sentence under the pointer lit up, try Dismantle.",
"sections":[
{"h":"Who wrote this","p":["We make ReadFocus+, one of the tools below. The facts about the others come from their Microsoft Store listings and their own websites, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is alphabetical."]},
{"h":"At a glance","p":[],"table":{"head":["Tool","How the band moves","Clicks pass through","Cost"],"rows":[
["Dismantle","Lights the line, sentence or paragraph under the mouse; keys also move it","Yes","Free for personal use"],
["FocusBand","Follows the mouse; can be locked","Yes","Paid"],
["ReadEase","Follows the mouse or the text cursor","Yes","One-time, with a short trial"],
["ReadFocus+ (ours)","Stays in place; drag the handle or use shortcuts","Yes","Free version, and a paid Pro"],
["Reading Mask","Follows the mouse, or stays locked and moves with the arrow keys","Not stated","Free"],
["Sensory Ruler","Moves as you press the cursor keys in a document","Not stated","One-time, with a 15-day trial"],
["Tint and Track","Follows the mouse; can be locked","Yes","Paid, with a 14-day trial"]]}},
{"h":"Which one fits you","p":[
"The band should follow the mouse: ReadEase, FocusBand, Reading Mask or Tint and Track.",
"The band should stay still while you scroll the text through it: ReadFocus+, or one of the tools that can be locked.",
"You type while you read: ReadEase, which can follow the text cursor.",
"A tint over the whole screen as well: ReadEase or Tint and Track.",
"Free: Reading Mask, or Dismantle for personal use.",
"The same reading ruler on your phone: ReadFocus+ also has an Android app, and Pro bought on one works on the other with the same Google account.",
"A Mac: Tint and Track and Sensory Ruler have Mac versions."]},
{"h":"What happened to Line focus in Edge","p":[
"Many guides, including an earlier one of ours, suggest Line focus in Microsoft Edge. People have reported in Microsoft's own forum since 2026 that the option is gone, and Microsoft's current help page for Reading mode in Edge does not mention it. We found no official announcement.",
"Microsoft still describes Line focus for Word, Outlook and OneNote on the web. Open View > Immersive Reader and turn on Lines focus to see one, three or five lines at a time. It works only on text inside Immersive Reader."]},
{"h":"Where ReadFocus+ is weaker","p":["The strip does not follow the mouse or the text cursor. You drag its handle, turn the mouse wheel over the handle, or press Ctrl+Alt+↑/↓. It does not tint the whole screen, and it cannot find lines of text by itself as Dismantle does. There is no Mac version."]},
{"h":"How to start with ReadFocus+","p":[],"steps":["Install ReadFocus+ from the Microsoft Store.","Choose Mask, Highlight or Ruler, and press Ctrl+Alt+R to show the strip.","Drag the handle to your line, or press Ctrl+Alt+↑/↓ to move it as you read."]}],
"faq":[
{"q":"How can I dim everything except the line I am reading on Windows?","a":"Use a reading mask that works over any program. ReadFocus+ in Mask mode, FocusBand, ReadEase and Reading Mask all leave a clear band and dim the screen above and below it."},
{"q":"What can I use instead of Line focus in Microsoft Edge?","a":"An overlay such as ReadFocus+, ReadEase, FocusBand or Reading Mask. They work over web pages in Edge and also over PDFs and desktop programs. For documents on Word for the web, Immersive Reader still offers Line focus."},
{"q":"Is there a free reading ruler for Windows?","a":"Reading Mask is free in the Microsoft Store, and Dismantle is free for personal use. ReadFocus+ has a free version and a paid Pro."}]}},
"edit":{S:{"desc":"A click-through focus strip keeps your eyes on the line in PDFs, documents, web pages and every other app. Word on the web also has Line focus. Here is how to use both.",
"option1":{"h":"Option 1: Line focus in Word on the web","p":["In Word, Outlook and OneNote on the web, open View > Immersive Reader and turn on Lines focus to see one, three or five lines at a time. It works only on text inside Immersive Reader. Microsoft Edge used to have the same option, but Microsoft's current help page for Reading mode in Edge no longer mentions it."]},
"steps":["Install ReadFocus+ from the Microsoft Store.","Choose Mask, Highlight or Ruler, and press Ctrl+Alt+R to show the strip.","Drag the handle to your line, or press Ctrl+Alt+↑/↓ to move it as you read.","Click ⋮ on the handle to hide the strip or change its height and opacity. Drag the handle to another monitor to move the strip there."],
"get":"Three modes (Mask, Highlight and Ruler), strip height and opacity settings, ten color themes or any color you pick, and keep-screen-on.",
"faq0":"Windows itself has no reading ruler that works in every program. Word, Outlook and OneNote on the web have Line focus in Immersive Reader. For PDFs, desktop programs and other web pages, you need a screen overlay such as ReadFocus+ for Windows."}}}
ko={"new":{A:{"app":"readfocus","updated":D,
"title":"안드로이드 읽기 자 앱 5가지 비교: 다른 앱 위 표시, 광고, 유료판",
"desc":"ReadFocus+, Readstrip, Dyslexia Reader, Moon+ Reader, Google 읽기 모드를 비교했습니다. 어떤 앱 위에서나 되는지, 자기 책만 여는지, 무료로 어디까지 되는지 확인하세요.",
"intro":"먼저 어디서 읽는지부터 정하세요. 브라우저, Kindle, PDF 뷰어처럼 이미 쓰는 앱 위에 자를 띄우고 싶다면 ReadFocus+나 Readstrip이 맞습니다. 가지고 있는 EPUB 파일을 읽는다면 자가 들어 있는 전자책 앱이 더 간단합니다. Moon+ Reader가 있고, 난독증용 글꼴도 필요하면 Dyslexia Reader가 있습니다. 자보다 큰 글자와 소리 내어 읽기가 더 도움이 된다면 무료인 Google 읽기 모드부터 써 보세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 ReadFocus+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서 2026년 12월 30일에 확인했습니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","다른 앱 위에서","읽기 자","광고","유료판"],"rows":[
["Moon+ Reader","1000만+","안 됨, 책 파일을 엶","있음, 6가지 모양","있음, Pro에서 없어짐","Pro 버전"],
["읽기 모드 (Google)","100만+","보고 있는 화면의 글을 자체 화면으로 보여 줌","소개 글에 없음","없음","없음"],
["ReadFocus+ (저희 앱)","1000+","됨","줄 강조, 마스크, 아랫줄을 가리는 자","무료판에 있음","Pro"],
["Readstrip","10+","됨","마스크, 버튼으로 한 줄씩 이동","있음, 읽는 동안에는 안 나옴","한 번 결제"],
["Dyslexia Reader","10+","안 됨, 책 파일을 엶","읽는 줄만 남기고 어둡게","소개 글에 표시 없음","Pro"]]}},
{"h":"나에게 맞는 앱은","p":[
"모든 앱에서 자 하나로 읽는다면: ReadFocus+ 또는 Readstrip. ReadFocus+는 세 가지 모드와 색 테마 10가지가 있고 윈도우 버전도 있습니다. Readstrip은 버튼으로 한 줄씩 움직이고, 유료판에서는 앱마다 띠 설정을 따로 기억합니다.",
"읽는 줄에 색을 입히고 싶다면: ReadFocus+. 원하는 색을 고르고 진하기를 정할 수 있습니다.",
"나머지 화면을 완전히 어둡게 하고 싶다면: Readstrip. 접근성 권한을 쓰는 전체 가림 모드를 선택할 수 있습니다.",
"난독증용 글꼴과 넓은 자간이 필요하다면: 가지고 있는 책은 Dyslexia Reader. 화면 위에 띄우는 앱은 다른 앱 안의 글꼴을 바꿀 수 없습니다.",
"여러 형식의 책이 많다면: Moon+ Reader.",
"들으면서 읽고 싶다면: 읽기 모드가 웹 페이지와 앱의 글을 소리 내어 읽어 줍니다."]},
{"h":"ReadFocus+가 부족한 점","p":["띠는 탭을 끌어서 직접 옮겨야 합니다. 시선을 따라가거나 글과 함께 스크롤되지 않고, Readstrip처럼 한 줄씩 옮기는 버튼도 없습니다. 글꼴이나 자간을 바꾸지 못하고 소리 내어 읽어 주지도 않습니다. 무료판에는 광고가 있고, Pro에서는 없어집니다. 다운로드 수는 Moon+ Reader보다 훨씬 적습니다. 아이폰 버전은 없습니다."]},
{"h":"Android 12부터 화면 위에 띄우는 앱이 할 수 없는 일","p":["터치가 아래 앱에 전달되게 하려면 화면을 덮는 진하기가 약 80%로 제한됩니다. 그래서 어두운 부분이 보통 완전히 까맣지는 않습니다. 더 어둡게 하려면 접근성 같은 권한이 따로 필요합니다. 허용하기 전에 앱이 그 권한을 어디에 쓴다고 하는지 읽어 보세요."]},
{"h":"ReadFocus+ 시작하기","p":[],"steps":["Google Play에서 ReadFocus+를 설치하고 \"다른 앱 위에 표시\"를 허용합니다.","하이라이트, 마스크, 읽기 자 가운데 하나를 고르고 집중 띠를 켭니다.","읽을 글을 열고 탭을 읽는 줄로 끌어 옮깁니다. 탭의 ⋮를 누르면 높이와 불투명도를 바꿀 수 있습니다."]}],
"faq":[
{"q":"어떤 앱 위에서나 되는 안드로이드 읽기 자 앱은 무엇이 좋나요?","a":"이 다섯 가지 가운데 다른 앱 위에 자를 띄우는 것은 ReadFocus+와 Readstrip뿐입니다. 색 강조, 세 가지 모드, 윈도우 버전이 필요하면 ReadFocus+, 한 줄씩 옮기는 버튼이 필요하면 Readstrip을 고르세요."},
{"q":"Kindle이나 Chrome 위에 색을 입히는 안드로이드 앱이 있나요?","a":"있습니다. ReadFocus+는 Kindle과 Chrome을 비롯해 읽고 있는 앱 위에 색 띠를 놓습니다. 화면 전체가 아니라 읽는 줄에 색을 입힙니다. 화면 전체에 색을 입히려면 화면 필터 앱을 쓰거나, 일부 휴대폰의 접근성 설정에 있는 색상 필터를 쓰세요."},
{"q":"안드로이드에서 긴 PDF를 읽을 때 줄을 놓치지 않으려면 어떻게 하나요?","a":"쓰던 PDF 앱을 그대로 두고 그 위에 ReadFocus+나 Readstrip으로 자를 띄우세요. 앱이 읽던 쪽을 잊어버리는 것이 문제라면 Moon+ Reader처럼 읽던 위치를 저장하는 앱이 필요합니다."},
{"q":"읽기 자가 난독증이나 ADHD를 치료하나요?","a":"아닙니다. 치료가 아니라 읽기를 돕는 도구입니다. 자가 있으면 읽던 곳을 놓치지 않기 쉽다는 사람이 많으니, 써 보고 편한 설정으로 맞추세요."}]},
W:{"app":"readfocuswin","updated":D,
"title":"윈도우 읽기 자 7가지 비교: 모든 프로그램 위에서 쓰는 도구",
"desc":"Dismantle, FocusBand, ReadEase, ReadFocus+, Reading Mask, Sensory Ruler, Tint and Track을 비교했습니다. 띠가 어떻게 움직이는지, 클릭이 통과되는지, 무엇이 무료인지 확인하세요.",
"intro":"일곱 가지 모두 어떤 프로그램 위에나 읽기 띠를 띄우므로 PDF, 워드, 브라우저에서 쓸 수 있습니다. 가장 큰 차이는 띠가 움직이는 방식입니다. 마우스를 따라오게 하려면 ReadEase, FocusBand, Reading Mask, Tint and Track을 보세요. 놓은 자리에 머물고 단축키로 옮기는 쪽이 좋다면 ReadFocus+가 맞습니다. 마우스가 가리키는 줄이나 문장만 정확히 밝히고 싶다면 Dismantle을 써 보세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 도구 가운데 ReadFocus+는 저희가 만든 앱입니다. 다른 도구에 관한 내용은 Microsoft Store 소개 글과 각 공식 사이트에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 알파벳순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["도구","띠가 움직이는 방식","클릭 통과","비용"],"rows":[
["Dismantle","마우스가 가리키는 줄·문장·문단을 밝힘, 키로도 이동","됨","개인 사용 무료"],
["FocusBand","마우스를 따라감, 고정 가능","됨","유료"],
["ReadEase","마우스나 글자 커서를 따라감","됨","한 번 결제, 짧은 체험 있음"],
["ReadFocus+ (저희 앱)","놓은 자리에 머묾, 손잡이를 끌거나 단축키로 이동","됨","무료판과 유료 Pro"],
["Reading Mask","마우스를 따라가거나, 고정하고 화살표 키로 이동","표시 없음","무료"],
["Sensory Ruler","문서에서 커서 키를 누르면 따라 움직임","표시 없음","한 번 결제, 15일 체험"],
["Tint and Track","마우스를 따라감, 고정 가능","됨","유료, 14일 체험"]]}},
{"h":"나에게 맞는 도구는","p":[
"띠가 마우스를 따라와야 한다면: ReadEase, FocusBand, Reading Mask, Tint and Track.",
"띠는 가만히 두고 글을 스크롤하며 읽는다면: ReadFocus+, 또는 고정할 수 있는 도구.",
"읽으면서 글도 쓴다면: 글자 커서를 따라갈 수 있는 ReadEase.",
"화면 전체에도 색을 입히고 싶다면: ReadEase 또는 Tint and Track.",
"무료를 찾는다면: Reading Mask, 개인 사용이라면 Dismantle.",
"휴대폰에서도 같은 읽기 자를 쓰고 싶다면: ReadFocus+는 안드로이드 앱도 있고, 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다.",
"맥을 쓴다면: Tint and Track과 Sensory Ruler에 맥 버전이 있습니다."]},
{"h":"Edge의 줄 포커스는 어떻게 됐나요","p":[
"저희의 이전 글을 포함해 많은 안내 글이 Microsoft Edge의 줄 포커스를 권합니다. 그런데 2026년 들어 이 기능이 사라졌다는 글이 Microsoft 포럼에 올라왔고, Edge 읽기 모드의 현재 도움말에도 이 기능이 나오지 않습니다. 공식 발표는 찾지 못했습니다.",
"웹용 Word, Outlook, OneNote에 대해서는 Microsoft가 지금도 줄 포커스를 안내합니다. 보기 > 몰입형 리더를 열고 줄 포커스를 켜면 한 번에 1줄, 3줄, 5줄만 볼 수 있습니다. 몰입형 리더 안의 글에서만 됩니다."]},
{"h":"ReadFocus+가 부족한 점","p":["띠가 마우스나 글자 커서를 따라가지 않습니다. 손잡이를 끌거나, 손잡이 위에서 마우스 휠을 돌리거나, Ctrl+Alt+↑/↓를 눌러 옮깁니다. 화면 전체에 색을 입히지 못하고, Dismantle처럼 글줄을 스스로 찾지도 못합니다. 맥 버전은 없습니다."]},
{"h":"ReadFocus+ 시작하기","p":[],"steps":["Microsoft Store에서 ReadFocus+를 설치합니다.","마스크, 하이라이트, 읽기 자 가운데 하나를 고르고 Ctrl+Alt+R을 눌러 띠를 띄웁니다.","손잡이를 읽는 줄로 끌거나, 읽으면서 Ctrl+Alt+↑/↓로 옮깁니다."]}],
"faq":[
{"q":"윈도우에서 읽는 줄만 빼고 어둡게 하려면 어떻게 하나요?","a":"모든 프로그램 위에서 되는 읽기 마스크를 쓰세요. ReadFocus+의 마스크 모드, FocusBand, ReadEase, Reading Mask는 모두 띠 하나만 선명하게 남기고 그 위아래를 어둡게 합니다."},
{"q":"Microsoft Edge의 줄 포커스 대신 무엇을 쓰면 되나요?","a":"ReadFocus+, ReadEase, FocusBand, Reading Mask 같은 화면 오버레이를 쓰세요. Edge의 웹 페이지는 물론 PDF와 데스크톱 프로그램 위에서도 됩니다. 웹용 Word 문서라면 몰입형 리더의 줄 포커스를 쓸 수 있습니다."},
{"q":"윈도우용 무료 읽기 자가 있나요?","a":"Reading Mask는 Microsoft Store에서 무료이고, Dismantle은 개인 사용이 무료입니다. ReadFocus+는 무료판과 유료 Pro가 있습니다."}]}},
"edit":{S:{"desc":"클릭이 통과되는 집중 띠를 쓰면 PDF·문서·웹 페이지 등 모든 앱에서 읽던 줄을 놓치지 않습니다. 웹용 Word에는 줄 포커스도 있습니다. 두 방법을 정리했습니다.",
"option1":{"h":"방법 1: 웹용 Word의 줄 포커스","p":["웹용 Word, Outlook, OneNote에서 보기 > 몰입형 리더를 열고 줄 포커스를 켜면 한 번에 1줄, 3줄, 5줄만 볼 수 있습니다. 몰입형 리더 안의 글에서만 됩니다. Microsoft Edge에도 같은 기능이 있었지만, Edge 읽기 모드의 현재 도움말에는 더 이상 나오지 않습니다."]},
"steps":["Microsoft Store에서 ReadFocus+를 설치합니다.","마스크, 하이라이트, 읽기 자 가운데 하나를 고르고 Ctrl+Alt+R을 눌러 띠를 띄웁니다.","손잡이를 읽는 줄로 끌거나, 읽으면서 Ctrl+Alt+↑/↓로 옮깁니다.","손잡이의 ⋮를 누르면 띠를 숨기거나 높이와 불투명도를 바꿀 수 있습니다. 손잡이를 다른 모니터로 끌면 띠도 옮겨 갑니다."],
"get":"세 가지 모드(마스크·하이라이트·읽기 자)와 띠 높이·불투명도 설정, 색 테마 10가지와 원하는 색, 화면 켜짐 유지를 쓸 수 있습니다.",
"faq0":"윈도우 자체에는 모든 프로그램에서 되는 읽기 자가 없습니다. 웹용 Word, Outlook, OneNote의 몰입형 리더에는 줄 포커스가 있습니다. PDF, 데스크톱 프로그램, 다른 웹 페이지에서는 Windows용 ReadFocus+ 같은 화면 오버레이가 필요합니다."}}}
def md(d):
    o=[]
    for k,g in d["new"].items():
        o+=[f"## {g['title']}",f"`{k}`","",g["intro"],""]
        for s in g["sections"]:
            o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
            if "table" in s:
                t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
            o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
        o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    e=d["edit"][S]; o+=[f"## (edit) `{S}`","",e["desc"],"",f"**{e['option1']['h']}**  \n{e['option1']['p'][0]}",""]+[f"{i}. {x}" for i,x in enumerate(e["steps"],1)]+["",e["get"],"",e["faq0"],""]
    return "\n".join(o)
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko); print("ok")
