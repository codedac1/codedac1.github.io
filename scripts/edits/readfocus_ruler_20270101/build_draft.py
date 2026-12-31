# -*- coding: utf-8 -*-
"""읽기 자 모드 글 초안(영·한) → en.json·ko.json·draft.md. 승인 전 미반영.
근거: 앱 = ReadFocusWin CLAUDE.md Reading Ruler mode(아래만 가림, 읽는 줄은 옅은 색 고정, 불투명도 = 아래 덮개), Android 2.8.0 같은 모드.
연구 = Digital Reading Rulers, CHI 2023 (난독증 91명·아닌 86명, 자 4종, 읽기 속도 향상, 모두가 고른 한 가지는 없음). '아래만 가리기'를 시험했다는 말은 없음."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); S="cover-lines-below-while-reading-windows"
en={"app":"readfocuswin","updated":"2027-01-01",
"title":"How to cover the lines below while you read on a PC",
"desc":"On paper you slide a ruler under the line so you do not read ahead. Here is how to do the same on a Windows screen, in PDFs, web pages and documents.",
"intro":"With a paper book, many people hold a ruler or a card under the line they are reading. It hides what comes next and leaves what they have already read in view. You can do the same on a Windows screen with the Ruler mode in ReadFocus+ (our app).",
"sections":[
{"h":"Why cover only the lines below","p":[
"If your eyes jump ahead, the text below is what pulls them. Covering it keeps you on the line. The lines above stay visible, so you can look back at the start of a long sentence without moving anything. That is the difference from a mask, which hides both sides."]},
{"h":"Set up the ruler on your screen","p":[
"The ruler lies over whatever is on the screen, so it works in your browser, PDF program, Word or e-book app. You can still scroll and click underneath it."],
"steps":["Install ReadFocus+ from the Microsoft Store.","Choose Ruler and press Ctrl+Alt+R. The screen below the strip is covered, and the strip has a light tint.","Drag the handle to the line you are reading. Click ⋮ on the handle and set the height to one line, or to two or three if one feels too tight.","Raise the opacity to hide the lines below completely, or lower it if you want to see a hint of what comes next.","Read on by scrolling the page, or move the ruler down with Ctrl+Alt+↓."]},
{"h":"Ruler, Mask or Highlight?","p":[
"Ruler: you read ahead or lose the end of the line, but want to look back.",
"Mask: everything around the line distracts you, above and below.",
"Highlight: you only need to see where you are, for example in a table or in code.",
"You can switch between them with Ctrl+Alt+M while you read."]},
{"h":"What research says","p":[
"A 2023 study co-authored by Adobe researchers tested four on-screen ruler designs with 91 readers with dyslexia and 86 without. Reading speed improved in both groups, most of all for readers with dyslexia, and there was no single style that everyone preferred. The study is about digital rulers in general, not about our app, so try the modes and keep the one that suits you."]},
{"h":"What it does not do","p":[
"The ruler does not move by itself or follow the mouse. It covers the full width of the screen, so on a page with two columns it also hides the lower part of the column next to yours. If covering the text makes you stop at the end of every line, try Highlight instead."]}],
"faq":[
{"q":"Can I cover the lines above instead?","a":"Not on their own. Ruler covers the lines below, and Mask covers both above and below."},
{"q":"Is there the same mode on Android?","a":"Yes. ReadFocus+ for Android has the same three modes: Highlight, Mask and Ruler."},
{"q":"Can I change the color of the line?","a":"Yes. Choose one of the ten color themes or pick your own color. In Ruler mode the line gets a light tint of that color."}]}
ko={"app":"readfocuswin","updated":"2027-01-01",
"title":"PC에서 글을 읽을 때 아랫줄을 가리는 방법",
"desc":"종이책을 읽을 때는 줄 아래에 자를 대고 다음 줄을 가립니다. 윈도우 화면의 PDF, 웹 페이지, 문서에서도 똑같이 하는 방법을 정리했습니다.",
"intro":"종이책을 읽을 때 읽는 줄 아래에 자나 카드를 대는 사람이 많습니다. 다음 내용은 가려지고 이미 읽은 부분은 계속 보입니다. ReadFocus+(저희 앱)의 읽기 자 모드를 쓰면 윈도우 화면에서도 똑같이 할 수 있습니다.",
"sections":[
{"h":"왜 아랫줄만 가리나요","p":[
"눈이 자꾸 앞서간다면 아래에 있는 글이 시선을 끌기 때문입니다. 아래를 가리면 지금 읽는 줄에 머물기 쉽습니다. 윗줄은 그대로 보이므로 긴 문장의 앞부분을 바로 다시 볼 수 있습니다. 위아래를 모두 가리는 마스크와 다른 점입니다."]},
{"h":"화면에 읽기 자 띄우기","p":[
"읽기 자는 화면에 보이는 것 위에 놓입니다. 그래서 브라우저, PDF 프로그램, Word, 전자책 앱 어디에서나 됩니다. 그 아래에서 스크롤과 클릭도 평소처럼 할 수 있습니다."],
"steps":["Microsoft Store에서 ReadFocus+를 설치합니다.","읽기 자를 고르고 Ctrl+Alt+R을 누릅니다. 띠 아래쪽 화면이 가려지고, 띠에는 옅은 색이 입혀집니다.","손잡이를 읽는 줄로 끕니다. 손잡이의 ⋮를 눌러 높이를 한 줄에 맞추고, 답답하면 두세 줄로 늘립니다.","아랫줄을 완전히 가리려면 불투명도를 높이고, 다음 내용이 살짝 비치게 하려면 낮춥니다.","페이지를 스크롤하며 읽거나, Ctrl+Alt+↓로 읽기 자를 내립니다."]},
{"h":"읽기 자, 마스크, 하이라이트 중 무엇을 쓸까요","p":[
"읽기 자: 자꾸 다음 줄을 먼저 보거나 줄 끝을 놓치지만, 앞 내용은 다시 보고 싶을 때.",
"마스크: 위아래 글이 모두 신경 쓰일 때.",
"하이라이트: 표나 코드처럼 지금 어디를 보는지만 알면 될 때.",
"읽는 중에도 Ctrl+Alt+M으로 모드를 바꿀 수 있습니다."]},
{"h":"연구 결과는 어떤가요","p":[
"Adobe 연구진이 참여한 2023년 연구에서 난독증이 있는 사람 91명과 없는 사람 86명이 화면용 읽기 자 네 가지를 써 보았습니다. 두 집단 모두 읽는 속도가 빨라졌고, 난독증이 있는 사람들의 효과가 가장 컸습니다. 모두가 좋아한 한 가지 모양은 없었습니다. 저희 앱이 아니라 디지털 읽기 자 전반에 관한 연구이니, 모드를 하나씩 써 보고 맞는 것을 고르세요."]},
{"h":"안 되는 것","p":[
"읽기 자는 저절로 움직이거나 마우스를 따라오지 않습니다. 화면 너비 전체를 가리므로, 두 단으로 된 쪽에서는 옆 단의 아래쪽도 함께 가려집니다. 아래를 가렸더니 줄 끝마다 멈추게 된다면 하이라이트를 써 보세요."]}],
"faq":[
{"q":"반대로 윗줄만 가릴 수도 있나요?","a":"윗줄만 가리는 모드는 없습니다. 읽기 자는 아래를, 마스크는 위아래를 모두 가립니다."},
{"q":"안드로이드에도 같은 모드가 있나요?","a":"네. 안드로이드용 ReadFocus+에도 하이라이트, 마스크, 읽기 자 세 가지 모드가 똑같이 있습니다."},
{"q":"읽는 줄의 색을 바꿀 수 있나요?","a":"네. 색 테마 10가지 가운데 고르거나 원하는 색을 직접 고르세요. 읽기 자 모드에서는 읽는 줄에 그 색이 옅게 입혀집니다."}]}
def shape(x): return {k:shape(v) for k,v in x.items()} if isinstance(x,dict) else [shape(v) for v in x] if isinstance(x,list) else 0
assert shape(en)==shape(ko)
def md(a):
    o=[f"## {a['title']}",f"`{S}`","",f"*{a['desc']}*","",a["intro"],""]
    for x in a["sections"]: o+=[f"### {x['h']}",""]+[y for p in x["p"] for y in (p,"")]+[f"{i}. {t}" for i,t in enumerate(x.get("steps",[]),1)]+([""] if x.get("steps") else [])
    return "\n".join(o+["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in a["faq"]])
for n,g in(("en",en),("ko",ko)): json.dump({S:g},open(f"{H}/{n}.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(H+"/draft.md","w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n---\n\n# English\n\n"+md(en))
print(len(en["title"]),len(en["desc"]))
