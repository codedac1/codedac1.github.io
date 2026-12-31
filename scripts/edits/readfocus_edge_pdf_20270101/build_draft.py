# -*- coding: utf-8 -*-
"""ReadFocus+ 윈도우 새 글 2편 초안(영어·한국어) → en.json·ko.json·draft.md. 승인 전에는 사이트에 반영하지 않는다.

근거(2027-01-01 확인):
 Edge 읽기 모드 도움말 support.microsoft.com/topic/78a7a17d-…, explore.microsoft.com/en-us/edge/features/reading-mode(149 이상) — 줄 포커스 없음, F9, 글꼴·크기·열 너비·테마.
 신고 글 techcommunity.microsoft.com/…/cant-see-line-focus-option/4533764 (2026-07-05, Edge 150, Microsoft 직원 답 없음). 삭제 공식 발표는 못 찾음.
 Word 몰입형 리더 support.microsoft.com/…a857949f-… (데스크톱·웹 줄 포커스 1·3·5줄, Mac·iPad 에는 없음).
 Word 로 PDF 열기 support.microsoft.com/…1d1d2acc-… (복사본으로 변환). Acrobat Ctrl+4 리플로우(태그 PDF)는 Adobe 단축키 문서 검색 발췌로만 확인(본문 403).
 Helperbird helperbird.com/features/reading-guide (무료, Edge, 커서 따라감; PDF 는 표시 없음).
"""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); D="2027-01-01"
E="edge-line-focus-missing-windows"; P="keep-your-place-reading-pdf-windows"
en={E:{"app":"readfocuswin","updated":D,
"title":"Line focus missing in Microsoft Edge? What to use instead",
"desc":"Edge's Reading mode no longer lists Line focus. Here is what Microsoft's help says now, where Line focus still works, and how to get a reading band over any web page.",
"intro":"If you press F9 in Microsoft Edge and cannot find Line focus, you are not doing anything wrong. Microsoft's current help for Reading mode does not list it. You can still use Line focus in Word, or put a reading band over Edge with an extension or a small Windows app.",
"sections":[
{"h":"What changed in Edge","p":[
"Edge's Immersive Reader is now called Reading mode. Microsoft's help page lists font, font size, column width and themes as its appearance settings. Line focus is not on that page.",
"In July 2026, people using Edge 150 wrote in Microsoft's community forum that they could not find the option. Nobody from Microsoft had answered there when we checked on January 1, 2027, and we found no official announcement that it was removed."]},
{"h":"Option 1: Line Focus in Word","p":[
"Word still has it, both on the web and in the Windows desktop app. Open View > Immersive Reader and choose Line Focus to see one, three or five lines at a time. For a long article, you can paste the text into a Word document first. Microsoft's help does not list Line Focus for Word on Mac or iPad."]},
{"h":"Option 2: a browser extension","p":[
"If you only read web pages, an extension may be enough. Helperbird, for example, has a free reading guide for Edge that follows your cursor, and a focus ruler that dims the page around your line. Its page does not say whether the reading guide works on PDFs."]},
{"h":"Option 3: a reading band over every program","p":[
"ReadFocus+ for Windows (our app) lays a focus strip across the screen, on top of any window, so it works on any page in Edge, including pages that Reading mode cannot open, and in other programs too. Mask mode is the closest to Line focus: it keeps a clear band and dims everything above and below it. Clicks and scrolling go through to the page."],
"steps":["Install ReadFocus+ from the Microsoft Store.","Choose Mask and press Ctrl+Alt+R to show the strip.","Click ⋮ on the handle and set the height to one line, or to a few lines.","Leave the strip where it is and scroll the page through it, or move it with Ctrl+Alt+↑/↓."]},
{"h":"How it differs from Line focus","p":[
"Line focus knew where the lines of text were. ReadFocus+ does not: it is a band on the screen, so you set its height and line it up yourself. It does not follow the mouse either. If you want a band that follows the mouse, see our comparison of reading rulers for Windows."]}],
"faq":[
{"q":"Did Microsoft remove Line focus from Edge?","a":"Microsoft's current Reading mode help does not list it, and people have reported that it is missing. We found no official statement about it."},
{"q":"How do I open Reading mode in Edge?","a":"Press F9 or click the Reading mode icon in the address bar. It works on supported web pages, not on every page."},
{"q":"Is there a Line focus for PDFs opened in Edge?","a":"A screen overlay such as ReadFocus+ works over PDFs as well as web pages, because it sits on top of the window."}]},
P:{"app":"readfocuswin","updated":D,
"title":"How to keep your place when reading a long PDF on Windows",
"desc":"Losing your line in a long PDF? Try a one-column view, Line Focus in Word, or a reading ruler over your PDF program. What each one is good for, step by step.",
"intro":"PDF pages are laid out for paper, so on a monitor the lines are often long and small, and it is easy to read the same line twice or skip one. Start with the view settings you already have. If you still lose your line, put a reading ruler over the PDF.",
"sections":[
{"h":"First: make the lines shorter or larger","p":[
"Zoom in until the text fills the width of the window. In Adobe Acrobat and Acrobat Reader, Ctrl+4 turns on Reflow, which shows a tagged PDF as one column that fits the window. Press it again to go back. Not every PDF is tagged, so it does not work on all files."]},
{"h":"For mostly plain text: open it in Word and use Line Focus","p":[
"Word can open a PDF. It makes a converted copy and leaves the original as it is. Then open View > Immersive Reader and choose Line Focus to see one, three or five lines at a time.",
"Microsoft says this works best with files that are mostly text. Pages full of charts may turn into pictures, and tables, footnotes and comments may not come across well."]},
{"h":"For any PDF: a reading ruler over the page","p":[
"ReadFocus+ for Windows (our app) puts a focus strip on top of whatever program you read in, so the PDF keeps its layout. It works on scanned pages too, because it does not need to read the text. You can keep scrolling, selecting and clicking in the PDF underneath."],
"steps":["Open the PDF in the program you normally use and zoom to a comfortable size.","In ReadFocus+, choose a mode and press Ctrl+Alt+R. Ruler covers the lines below yours, Mask dims above and below, and Highlight tints your line.","Drag the handle to the line you are on. Click ⋮ on the handle to set the height to one or two lines.","Scroll the PDF so that the text moves through the strip. When you reach the end of the page, move the strip with Ctrl+Alt+↑/↓."]},
{"h":"Which mode for which PDF","p":[
"Textbooks and papers: Ruler, so you do not look ahead but can still see what you just read.",
"Dense contracts and forms: Mask with a low height, to see only one or two lines.",
"Tables: Highlight, to follow one row from left to right."]},
{"h":"What it cannot do","p":[
"The strip runs across the screen, so on a page with two columns it covers both. It does not move by itself as you read, and it does not remember which page you were on. For that, use a bookmark or your PDF program's own setting."]}],
"faq":[
{"q":"Does Adobe Acrobat have a reading ruler?","a":"Not that we know of. The rulers and guides in Acrobat are for measuring and lining things up on the page, not for following lines of text."},
{"q":"Does a reading ruler work on scanned PDFs?","a":"A screen overlay such as ReadFocus+ does, because it is drawn over the page. Reflow and Word depend on the text in the file, so they work less well on scans."},
{"q":"Does a reading ruler help with dyslexia or ADHD?","a":"Many people with dyslexia or ADHD use one to keep their place. It is a reading aid, not a treatment, so try it and see whether it helps you."}]}}
ko={E:{"app":"readfocuswin","updated":D,
"title":"Microsoft Edge에서 줄 포커스가 안 보일 때 대신 쓰는 방법",
"desc":"Edge 읽기 모드의 도움말에는 이제 줄 포커스가 없습니다. 지금 Microsoft 안내 내용, 줄 포커스가 아직 되는 곳, 모든 웹 페이지 위에 읽기 띠를 띄우는 방법을 정리했습니다.",
"intro":"Microsoft Edge에서 F9를 눌러도 줄 포커스가 보이지 않는다면 잘못 누른 것이 아닙니다. Microsoft의 현재 읽기 모드 도움말에 이 기능이 없습니다. Word에서는 지금도 줄 포커스를 쓸 수 있고, 확장 프로그램이나 작은 윈도우 앱으로 Edge 위에 읽기 띠를 띄울 수도 있습니다.",
"sections":[
{"h":"Edge에서 달라진 점","p":[
"Edge의 몰입형 리더는 이제 읽기 모드라고 부릅니다. Microsoft 도움말에 나오는 모양 설정은 글꼴, 글꼴 크기, 열 너비, 테마입니다. 줄 포커스는 그 페이지에 없습니다.",
"2026년 7월, Edge 150을 쓰는 사람들이 이 기능을 찾을 수 없다는 글을 Microsoft 커뮤니티 포럼에 올렸습니다. 2027년 1월 1일에 확인했을 때 Microsoft 직원의 답은 없었고, 기능을 없앴다는 공식 발표도 찾지 못했습니다."]},
{"h":"방법 1: Word의 줄 포커스","p":[
"Word에는 웹용과 윈도우 데스크톱 앱 모두에 줄 포커스가 있습니다. 보기 > 몰입형 리더를 열고 줄 포커스를 고르면 한 번에 1줄, 3줄, 5줄만 볼 수 있습니다. 긴 기사는 글을 Word 문서에 붙여넣고 읽으면 됩니다. Mac과 iPad용 Word 도움말에는 줄 포커스가 나오지 않습니다."]},
{"h":"방법 2: 브라우저 확장 프로그램","p":[
"웹 페이지만 읽는다면 확장 프로그램으로도 충분할 수 있습니다. 예를 들어 Helperbird에는 커서를 따라오는 무료 읽기 가이드와, 읽는 줄 주변을 어둡게 하는 포커스 자가 있고 Edge에서도 됩니다. 읽기 가이드가 PDF에서도 되는지는 소개 페이지에 나와 있지 않습니다."]},
{"h":"방법 3: 모든 프로그램 위에 띄우는 읽기 띠","p":[
"Windows용 ReadFocus+(저희 앱)는 화면 위에 집중 띠를 띄웁니다. 그래서 읽기 모드로 열리지 않는 페이지를 포함해 Edge의 모든 페이지에서 되고, 다른 프로그램에서도 됩니다. 줄 포커스와 가장 비슷한 것은 마스크 모드입니다. 띠 하나만 선명하게 남기고 그 위아래를 어둡게 합니다. 클릭과 스크롤은 아래 페이지에 그대로 전달됩니다."],
"steps":["Microsoft Store에서 ReadFocus+를 설치합니다.","마스크를 고르고 Ctrl+Alt+R을 눌러 띠를 띄웁니다.","손잡이의 ⋮를 눌러 높이를 한 줄이나 몇 줄에 맞춥니다.","띠는 그대로 두고 페이지를 스크롤하며 읽거나, Ctrl+Alt+↑/↓로 띠를 옮깁니다."]},
{"h":"줄 포커스와 다른 점","p":[
"줄 포커스는 글줄이 어디 있는지 알고 있었습니다. ReadFocus+는 화면 위에 놓는 띠라서 글줄을 찾지 못하므로, 높이와 자리를 직접 맞춰야 합니다. 마우스를 따라오지도 않습니다. 마우스를 따라오는 띠를 원하면 윈도우 읽기 자 비교 글을 보세요."]}],
"faq":[
{"q":"Microsoft가 Edge에서 줄 포커스를 없앴나요?","a":"현재 읽기 모드 도움말에는 이 기능이 없고, 보이지 않는다는 글도 올라와 있습니다. 공식 발표는 찾지 못했습니다."},
{"q":"Edge에서 읽기 모드는 어떻게 여나요?","a":"F9를 누르거나 주소 표시줄의 읽기 모드 아이콘을 누르세요. 모든 페이지가 아니라 지원되는 웹 페이지에서만 됩니다."},
{"q":"Edge에서 연 PDF에도 줄 포커스 같은 기능을 쓸 수 있나요?","a":"ReadFocus+ 같은 화면 오버레이는 창 위에 떠 있어서 웹 페이지뿐 아니라 PDF에서도 됩니다."}]},
P:{"app":"readfocuswin","updated":D,
"title":"윈도우에서 긴 PDF를 읽을 때 줄을 놓치지 않는 방법",
"desc":"긴 PDF를 읽다가 자꾸 줄을 놓치나요? 한 단으로 보기, Word의 줄 포커스, PDF 위에 띄우는 읽기 자를 언제 어떻게 쓰면 좋은지 정리했습니다.",
"intro":"PDF는 종이에 맞춰 만든 문서라 모니터에서는 줄이 길고 글자가 작아 보일 때가 많습니다. 그래서 같은 줄을 두 번 읽거나 한 줄을 건너뛰기 쉽습니다. 먼저 지금 쓰는 프로그램의 보기 설정을 바꿔 보고, 그래도 줄을 놓치면 PDF 위에 읽기 자를 띄우세요.",
"sections":[
{"h":"먼저: 줄을 짧게, 글자를 크게","p":[
"글이 창 너비에 꽉 찰 때까지 확대하세요. Adobe Acrobat과 Acrobat Reader에서는 Ctrl+4를 누르면 태그가 있는 PDF를 창에 맞는 한 단으로 보여 줍니다(리플로우). 다시 누르면 원래대로 돌아갑니다. 모든 PDF에 태그가 있는 것은 아니어서 안 되는 파일도 있습니다."]},
{"h":"글이 대부분인 PDF: Word로 열어 줄 포커스 쓰기","p":[
"Word로 PDF를 열 수 있습니다. 변환한 복사본을 만들고 원본은 그대로 둡니다. 그다음 보기 > 몰입형 리더를 열고 줄 포커스를 고르면 한 번에 1줄, 3줄, 5줄만 볼 수 있습니다.",
"Microsoft는 글이 대부분인 파일에서 가장 잘 된다고 안내합니다. 차트가 많은 쪽은 그림으로 바뀔 수 있고, 표·각주·메모는 제대로 옮겨지지 않을 수 있습니다."]},
{"h":"어떤 PDF든: 페이지 위에 읽기 자 띄우기","p":[
"Windows용 ReadFocus+(저희 앱)는 지금 읽는 프로그램 위에 집중 띠를 띄우므로 PDF 모양이 그대로 유지됩니다. 글자를 인식할 필요가 없어서 스캔한 문서에서도 됩니다. 띠 아래의 PDF는 평소처럼 스크롤하고, 글을 선택하고, 클릭할 수 있습니다."],
"steps":["평소 쓰는 프로그램으로 PDF를 열고 읽기 편한 크기로 확대합니다.","ReadFocus+에서 모드를 고르고 Ctrl+Alt+R을 누릅니다. 읽기 자는 읽는 줄 아래를 가리고, 마스크는 위아래를 어둡게 하고, 하이라이트는 읽는 줄에 색을 입힙니다.","손잡이를 읽는 줄로 끕니다. 손잡이의 ⋮를 누르면 높이를 한두 줄에 맞출 수 있습니다.","글이 띠를 지나가도록 PDF를 스크롤합니다. 마지막 부분에서는 Ctrl+Alt+↑/↓로 띠를 옮깁니다."]},
{"h":"PDF에 맞는 모드","p":[
"교재와 논문: 읽기 자. 뒤의 내용은 가려지고 방금 읽은 줄은 계속 보입니다.",
"빽빽한 계약서와 서식: 높이를 낮춘 마스크. 한두 줄만 보입니다.",
"표: 하이라이트. 한 행을 왼쪽에서 오른쪽으로 따라가기 좋습니다."]},
{"h":"안 되는 것","p":[
"띠는 화면을 가로지르므로 두 단으로 된 쪽에서는 두 단을 모두 덮습니다. 읽는 속도에 맞춰 저절로 움직이지 않고, 몇 쪽까지 읽었는지도 기억하지 않습니다. 읽던 쪽은 책갈피나 PDF 프로그램의 설정으로 남겨 두세요."]}],
"faq":[
{"q":"Adobe Acrobat에 읽기 자가 있나요?","a":"저희가 아는 한 없습니다. Acrobat의 눈금자와 안내선은 길이를 재거나 위치를 맞추는 도구이지, 글줄을 따라가는 도구가 아닙니다."},
{"q":"스캔한 PDF에서도 읽기 자가 되나요?","a":"ReadFocus+ 같은 화면 오버레이는 페이지 위에 그려지므로 됩니다. 리플로우와 Word는 파일 안의 글자를 쓰기 때문에 스캔한 문서에서는 잘 안 될 수 있습니다."},
{"q":"읽기 자가 난독증이나 ADHD에 도움이 되나요?","a":"난독증이나 ADHD가 있는 분들 가운데 읽던 줄을 놓치지 않으려고 읽기 자를 쓰는 분이 많습니다. 치료가 아니라 읽기를 돕는 도구이니, 써 보고 도움이 되는지 확인하세요."}]}}
def shape(x): return {k:shape(v) for k,v in x.items()} if isinstance(x,dict) else [shape(v) for v in x] if isinstance(x,list) else 0
assert shape(en)==shape(ko)
def md(g):
    o=[]
    for s,a in g.items():
        o+=[f"## {a['title']}",f"`{s}`","",f"*{a['desc']}*","",a["intro"],""]
        for x in a["sections"]:
            o+=[f"### {x['h']}",""]+[y for p in x["p"] for y in (p,"")]+[f"{i}. {t}" for i,t in enumerate(x.get("steps",[]),1)]+([""] if x.get("steps") else [])
        o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in a["faq"]]
    return "\n".join(o)
for n,g in(("en",en),("ko",ko)): json.dump({"new":g},open(os.path.join(H,n+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n---\n\n# English\n\n"+md(en))
for s in en: print(s,len(en[s]["title"]),len(en[s]["desc"]),len(ko[s]["title"]),len(ko[s]["desc"]))
