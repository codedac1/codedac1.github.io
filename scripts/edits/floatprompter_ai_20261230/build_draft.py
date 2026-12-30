# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-teleprompter-apps-android"; S="teleprompter-over-camera-app-android"
D="2026-12-30"
en={"new":{A:{"app":"floatprompter","updated":D,
"title":"Teleprompter apps for Android compared: 8 apps, floating windows, recording and voice scroll",
"desc":"Elegant Teleprompter, BIGVU, Teleprompter for Video, Nano, Floaty, FloatPrompter+ and more compared: which float over your camera app, which record video, and which scroll by voice.",
"intro":"First decide which camera you will use. To keep your phone's own camera app, TikTok or a live-streaming app, you need a teleprompter that floats: Elegant Teleprompter, Teleprompter: Vlog & Scripts, Nano Teleprompter, Floaty and FloatPrompter+ all do. If you want to record, caption and edit in one place, BIGVU or Teleprompter for Video fits better. For text that scrolls as you speak, look at Teleprompter.com, Teleprompter: Vlog & Scripts or FloatPrompter+, and read the note on the microphone below first.",
"sections":[
{"h":"Who wrote this","p":["We make FloatPrompter+, one of the apps below. The facts about the other apps come from their Google Play listings and, for Teleprompter.com, its website, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Floats over other apps","Records video","Scrolls by voice","Ads","Paid version"],"rows":[
["Elegant Teleprompter","5M+","Yes","Not stated","Not stated","Yes","Separate pro app"],
["BIGVU","5M+","\"Floating teleprompter\", other apps not mentioned","Yes, with captions and editing","Named, no details","No","In-app purchases"],
["Teleprompter for Video","1M+","Yes, in Premium","Yes, with captions and editing","Not stated","No","Subscription"],
["Teleprompter: Vlog & Scripts","1M+","Yes","Yes, full HD","Yes, starts and stops as you speak","No","In-app purchases"],
["Teleprompter.com","500K+","Not stated","Yes","Yes","No","Pro subscription"],
["Nano Teleprompter","50K+","Yes","Uses your own camera app","Not stated","No","One-time, no free version"],
["Floaty","1K+","Yes","Uses your own camera app","Not stated","No","Subscription or one-time"],
["FloatPrompter+ (ours)","500+","Yes","Yes, 1080p","Yes, in Pro, on Android 13 or later","Yes, but not on the prompter or recording screen","Pro, by subscription or one-time"]]}},
{"h":"Which one fits you","p":[
"Your own camera app with all its settings: Nano Teleprompter, Floaty, FloatPrompter+ or Elegant Teleprompter. Float the script and record as usual.",
"Live streaming: any of the apps that float. Place the window over the streaming app just below the lens.",
"Captions and editing after the recording: BIGVU or Teleprompter for Video. FloatPrompter+ can add captions to its own recordings in Pro, but it has no editor.",
"Scripts written on a PC: Nano Teleprompter syncs both ways with Google Drive. Teleprompter: Vlog & Scripts and Teleprompter.com sync between your devices.",
"PDF, Word or PowerPoint notes: FloatPrompter+ imports all three. Elegant Teleprompter opens only .txt files in its free version.",
"Long scripts without paying: check the limit first. Teleprompter for Video is free for scripts up to 750 characters and Floaty up to 1,001. FloatPrompter+ has no script length limit in the free version.",
"Teleprompter glass: Elegant Teleprompter, Teleprompter for Video, Teleprompter: Vlog & Scripts, Teleprompter.com, Nano Teleprompter and FloatPrompter+ can all mirror the text."]},
{"h":"Why voice scroll can stop over another camera app","p":[
"Android does not let two ordinary apps use the microphone at the same time, and an app that is recording video has priority. While your camera app records, a teleprompter floating over it usually hears only silence. This is a rule of Android, not a fault of one app.",
"If you want the text to follow your voice, record inside the teleprompter app. If you want to keep your own camera app, use a steady scroll speed. Whatever a store page promises, make a short test recording with your own phone before an important take."]},
{"h":"Where FloatPrompter+ is weaker","p":["It has the fewest downloads of the apps here. Voice follow is part of Pro and works in full screen and in-app recording, not over other camera apps. Videos recorded in the free version carry a watermark. In-app recording stops at 1080p, and there is no video editor and no sync between devices, only a backup file. Old .doc files and scanned PDFs cannot be imported. There is no iPhone version."]},
{"h":"How to start with FloatPrompter+","p":[],"steps":["Install FloatPrompter+ from Google Play and allow \"Display over other apps\".","Write or paste your script, or import a PDF, Word, PowerPoint or text file.","Tap Float, open your camera app, drag the window just below the lens and press play."]}],
"faq":[
{"q":"What is the best teleprompter app for Android that works over the camera app?","a":"Among these eight, Elegant Teleprompter, Teleprompter: Vlog & Scripts, Nano Teleprompter, Floaty and FloatPrompter+ float over other apps, and Teleprompter for Video does so in Premium. Choose Nano for Google Drive sync, Floaty for a small app without ads, and FloatPrompter+ for file import and a choice between floating and recording in the app."},
{"q":"Is there a teleprompter app that scrolls as I speak?","a":"Yes. Teleprompter.com, Teleprompter: Vlog & Scripts and FloatPrompter+ offer it. In FloatPrompter+ it is called voice follow. It needs Android 13 or later and works in full screen or when you record inside the app."},
{"q":"Can I use a teleprompter while I live stream on TikTok or Instagram?","a":"Yes, with an app that floats over other apps. Viewers see what the camera sees, not the window on your screen. That is different if you share or record the screen itself."},
{"q":"Is there a free teleprompter app for long scripts?","a":"FloatPrompter+ has no length limit in its free version, which shows ads outside the prompter. Elegant Teleprompter is also free with ads, and its listing mentions no length limit. Teleprompter for Video and Floaty limit the length of free scripts."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"Why the camera app alone is not enough","p":[
"Android camera apps have no place for a script, and switching apps mid-take stops the recording. A sheet of paper or a second screen sits away from the lens, so your eyes look off to the side.",
"What you need is a window that stays on top of the camera app, sits just under the lens, and scrolls by itself while you talk."]},
{"h":"Set it up with FloatPrompter+","p":["FloatPrompter+ (our app) is a teleprompter that floats over any app, including the camera and live-streaming apps."],
"steps":["Install FloatPrompter+ from Google Play, open it and allow \"Display over other apps\" when asked.","Write or paste your script. You can also import a PDF, a Word file (.docx), PowerPoint speaker notes (.pptx) or a text file, or share text to the app from another app.","Tap Float, then open your camera app.","Drag the window just below the lens and resize it from the corner, then press play. A countdown runs before the text starts to move."]},
{"h":"Keep eye contact while you read","p":[
"Put the window as close to the lens as you can and keep it narrow, so your eyes barely move. A reading line marker shows which line to read, and a lower background opacity lets you see the camera preview through the window.",
"Use a slightly larger text size than feels necessary: you read from further away than usual when the phone is on a tripod."]},
{"h":"Get the speed right","p":[
"Under the speed number, FloatPrompter+ shows how long the rest of the script takes at the current speed. Set it so that time matches the length you want for your video.",
"Tap the text to pause and drag it to go back or skip ahead. When you do not need the window, tap ⌄ to fold it into a small icon or a title chip, or to hide only the title bar."]},
{"h":"Record in the app, or let it follow your voice","p":[
"You can also record inside FloatPrompter+ with the script on screen: front or back camera, 1080p in portrait or landscape, tap to focus and adjust the brightness. Videos are saved to Movies/FloatPrompter and appear in your gallery. Recordings in the free version carry a watermark. Pro removes it, can put captions in the video and saves a caption file (.srt).",
"In full screen and in in-app recording, voice follow scrolls the script as you speak (part of Pro; Android 13 or later, using your phone's speech recognition). Over another camera app it is not available, because Android gives the microphone only to the app that is recording. Use the speed control there."]},
{"h":"Using teleprompter glass or a remote","p":["If you put the phone under teleprompter glass, use full screen with mirror mode, left–right or upside down. In full screen and while recording in the app, a Bluetooth remote or keyboard can play, pause, move through the script and change the speed, so you do not have to touch the phone."]}]}}}
ko={"new":{A:{"app":"floatprompter","updated":D,
"title":"안드로이드 텔레프롬프터 앱 8가지 비교: 카메라 위에 띄우기, 녹화, 음성 스크롤",
"desc":"Elegant Teleprompter, BIGVU, Teleprompter for Video, Nano, Floaty, FloatPrompter+ 등을 비교했습니다. 카메라 앱 위에 뜨는지, 녹화가 되는지, 말하는 대로 넘어가는지 확인하세요.",
"intro":"먼저 어떤 카메라로 찍을지 정하세요. 휴대폰 기본 카메라나 TikTok, 라이브 방송 앱을 그대로 쓰려면 다른 앱 위에 뜨는 프롬프터가 필요합니다. Elegant Teleprompter, Teleprompter: Vlog & Scripts, Nano Teleprompter, Floaty, FloatPrompter+가 그렇습니다. 녹화, 자막, 편집을 한곳에서 끝내고 싶다면 BIGVU나 Teleprompter for Video가 더 맞습니다. 말하는 대로 대본이 넘어가길 원한다면 Teleprompter.com, Teleprompter: Vlog & Scripts, FloatPrompter+를 보되, 아래 마이크 설명을 먼저 읽어 보세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 FloatPrompter+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서, Teleprompter.com은 공식 사이트에서도 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","다른 앱 위에 띄우기","영상 녹화","음성 스크롤","광고","유료판"],"rows":[
["Elegant Teleprompter","500만+","됨","표시 없음","표시 없음","있음","별도의 프로 앱"],
["BIGVU","500만+","\"플로팅 텔레프롬프터\"라고만 하고 다른 앱 위인지는 안 나옴","됨, 자막과 편집 포함","이름만 있고 설명 없음","없음","인앱 구매"],
["Teleprompter for Video","100만+","Premium에서 됨","됨, 자막과 편집 포함","표시 없음","없음","구독"],
["Teleprompter: Vlog & Scripts","100만+","됨","됨, Full HD","됨, 말하면 움직이고 멈추면 섬","없음","인앱 구매"],
["Teleprompter.com","50만+","표시 없음","됨","됨","없음","Pro 구독"],
["Nano Teleprompter","5만+","됨","쓰던 카메라 앱으로 녹화","표시 없음","없음","한 번 결제, 무료판 없음"],
["Floaty","1000+","됨","쓰던 카메라 앱으로 녹화","표시 없음","없음","구독 또는 한 번 결제"],
["FloatPrompter+ (저희 앱)","500+","됨","됨, 1080p","Pro에서 됨, Android 13 이상","있음, 프롬프터·녹화 화면에는 없음","Pro, 구독 또는 한 번 결제"]]}},
{"h":"나에게 맞는 앱은","p":[
"쓰던 카메라 앱의 기능을 그대로 쓰고 싶다면: Nano Teleprompter, Floaty, FloatPrompter+, Elegant Teleprompter. 대본을 띄우고 평소처럼 녹화하면 됩니다.",
"라이브 방송을 한다면: 다른 앱 위에 뜨는 앱이면 됩니다. 방송 앱 위, 렌즈 바로 아래에 창을 두세요.",
"녹화한 뒤 자막을 넣고 편집하고 싶다면: BIGVU 또는 Teleprompter for Video. FloatPrompter+는 Pro에서 직접 녹화한 영상에 자막을 넣을 수 있지만 편집 기능은 없습니다.",
"PC에서 대본을 쓴다면: Nano Teleprompter가 Google Drive와 양방향으로 동기화됩니다. Teleprompter: Vlog & Scripts와 Teleprompter.com은 기기끼리 동기화됩니다.",
"PDF, Word, PowerPoint 노트가 있다면: FloatPrompter+는 세 가지를 모두 가져옵니다. Elegant Teleprompter 무료판은 .txt 파일만 엽니다.",
"돈을 내지 않고 긴 대본을 쓰고 싶다면: 글자 수 제한부터 확인하세요. Teleprompter for Video는 750자, Floaty는 1,001자까지 무료입니다. FloatPrompter+는 무료판에도 대본 길이 제한이 없습니다.",
"프롬프터 유리를 쓴다면: Elegant Teleprompter, Teleprompter for Video, Teleprompter: Vlog & Scripts, Teleprompter.com, Nano Teleprompter, FloatPrompter+ 모두 글을 반전할 수 있습니다."]},
{"h":"다른 카메라 앱 위에서 음성 스크롤이 멈추는 이유","p":[
"안드로이드에서는 일반 앱 두 개가 마이크를 동시에 쓸 수 없고, 영상을 녹화하는 앱이 우선입니다. 카메라 앱이 녹화하는 동안 그 위에 떠 있는 프롬프터에는 보통 아무 소리도 들어오지 않습니다. 특정 앱의 문제가 아니라 안드로이드의 규칙입니다.",
"대본이 목소리를 따라가게 하려면 프롬프터 앱 안에서 녹화하세요. 쓰던 카메라 앱으로 찍으려면 일정한 속도로 흐르게 하세요. 스토어 설명이 어떻든, 중요한 촬영 전에는 내 휴대폰으로 짧게 시험 녹화를 해 보는 것이 좋습니다."]},
{"h":"FloatPrompter+가 부족한 점","p":["여기 있는 앱 가운데 다운로드 수가 가장 적습니다. 음성 따라가기는 Pro 기능이고 전체 화면과 앱 안 녹화에서만 됩니다. 다른 카메라 앱 위에서는 쓸 수 없습니다. 무료판으로 녹화한 영상에는 워터마크가 들어갑니다. 앱 안 녹화는 1080p까지이고, 영상 편집과 기기 간 동기화는 없으며 백업 파일만 만들 수 있습니다. 옛 .doc 파일과 스캔한 PDF는 가져오지 못합니다. 아이폰 버전은 없습니다."]},
{"h":"FloatPrompter+ 시작하기","p":[],"steps":["Google Play에서 FloatPrompter+를 설치하고 '다른 앱 위에 표시'를 허용합니다.","대본을 쓰거나 붙여 넣습니다. PDF, Word, PowerPoint, 텍스트 파일을 가져와도 됩니다.","'띄우기'를 누르고 카메라 앱을 연 뒤, 창을 렌즈 바로 아래로 끌어다 놓고 재생을 누릅니다."]}],
"faq":[
{"q":"카메라 앱 위에 뜨는 안드로이드 텔레프롬프터 앱은 무엇이 좋나요?","a":"이 여덟 가지 가운데 Elegant Teleprompter, Teleprompter: Vlog & Scripts, Nano Teleprompter, Floaty, FloatPrompter+가 다른 앱 위에 뜨고, Teleprompter for Video는 Premium에서 됩니다. Google Drive 동기화가 필요하면 Nano, 광고 없는 작은 앱을 원하면 Floaty, 파일 가져오기가 필요하고 띄우기와 앱 안 녹화를 골라 쓰고 싶다면 FloatPrompter+를 고르세요."},
{"q":"말하는 대로 대본이 넘어가는 앱이 있나요?","a":"있습니다. Teleprompter.com, Teleprompter: Vlog & Scripts, FloatPrompter+에 있습니다. FloatPrompter+에서는 '음성 따라가기'라고 합니다. Android 13 이상이 필요하고, 전체 화면이나 앱 안에서 녹화할 때 됩니다."},
{"q":"TikTok이나 Instagram 라이브 방송 중에도 프롬프터를 쓸 수 있나요?","a":"네. 다른 앱 위에 뜨는 앱을 쓰면 됩니다. 시청자에게는 카메라에 비친 모습만 보이고 화면에 띄운 창은 보이지 않습니다. 화면 자체를 공유하거나 녹화할 때는 창도 보입니다."},
{"q":"긴 대본을 무료로 쓸 수 있는 텔레프롬프터 앱이 있나요?","a":"FloatPrompter+는 무료판에 길이 제한이 없고, 광고는 프롬프터 밖의 화면에만 나옵니다. Elegant Teleprompter도 광고가 있는 무료 앱이고 소개 글에 길이 제한은 나와 있지 않습니다. Teleprompter for Video와 Floaty는 무료 대본의 길이를 제한합니다."}]}},
"edit":{S:{"updated":D,
"sections":[
{"h":"카메라 앱만으로는 안 되는 이유","p":[
"안드로이드 카메라 앱에는 대본을 둘 자리가 없고, 찍다가 다른 앱으로 넘어가면 녹화가 멈춥니다. 종이나 다른 화면은 렌즈에서 떨어져 있어서 눈이 옆을 보게 됩니다.",
"필요한 것은 카메라 앱 위에 계속 떠 있고, 렌즈 바로 아래에 둘 수 있고, 말하는 동안 저절로 흐르는 창입니다."]},
{"h":"FloatPrompter+로 설정하기","p":["FloatPrompter+(저희 앱)는 카메라·라이브 방송 앱을 포함해 어떤 앱 위에도 떠 있는 프롬프터입니다."],
"steps":["Google Play에서 FloatPrompter+를 설치하고 열어, 요청이 뜨면 '다른 앱 위에 표시'를 허용합니다.","대본을 쓰거나 붙여 넣습니다. PDF, Word 파일(.docx), PowerPoint 발표자 노트(.pptx), 텍스트 파일을 가져오거나 다른 앱에서 글을 공유해도 됩니다.","'띄우기'를 누른 뒤 카메라 앱을 엽니다.","창을 렌즈 바로 아래로 끌어다 놓고 모서리로 크기를 맞춘 뒤 재생을 누릅니다. 글이 움직이기 전에 카운트다운이 나옵니다."]},
{"h":"읽으면서 눈맞춤 유지하기","p":[
"창은 렌즈에 최대한 가깝게, 폭은 좁게 두면 눈이 거의 움직이지 않습니다. 읽는 줄 표시가 지금 읽을 줄을 알려 주고, 배경 불투명도를 낮추면 창 너머로 카메라 화면이 보입니다.",
"글자는 생각보다 조금 크게 하세요. 휴대폰을 삼각대에 올리면 평소보다 멀리서 읽게 됩니다."]},
{"h":"속도 맞추기","p":[
"FloatPrompter+는 속도 숫자 아래에 지금 속도로 남은 대본을 읽는 데 걸리는 시간을 보여 줍니다. 이 시간이 만들려는 영상 길이와 맞도록 속도를 정하세요.",
"글을 누르면 멈추고, 끌면 앞이나 뒤로 옮겨 갑니다. 창이 필요 없을 때는 ⌄를 눌러 작은 아이콘이나 제목 칩으로 접거나 제목줄만 숨기세요."]},
{"h":"앱 안에서 녹화하거나 목소리를 따라가게 하기","p":[
"대본을 띄운 채 FloatPrompter+ 안에서 바로 녹화할 수도 있습니다. 전면·후면 카메라, 세로·가로 1080p, 눌러서 초점 맞추기와 밝기 조절을 지원합니다. 동영상은 Movies/FloatPrompter 폴더에 저장되어 갤러리에서 볼 수 있습니다. 무료판으로 녹화한 영상에는 워터마크가 들어갑니다. Pro에서는 워터마크가 없고, 영상에 자막을 넣거나 자막 파일(.srt)을 함께 저장할 수 있습니다.",
"전체 화면과 앱 안 녹화에서는 음성 따라가기가 말하는 대로 대본을 넘겨 줍니다(Pro 기능, Android 13 이상, 휴대폰의 음성 인식 사용). 다른 카메라 앱 위에서는 쓸 수 없습니다. Android가 녹화 중인 앱에만 마이크를 주기 때문이니, 그때는 속도 조절을 쓰세요."]},
{"h":"프롬프터 유리나 리모컨으로 쓰기","p":["휴대폰을 프롬프터 유리 아래에 둔다면 전체 화면에서 미러 모드(좌우 반전·상하 반전)를 켜세요. 전체 화면과 앱 안 녹화 중에는 블루투스 리모컨이나 키보드로 재생·일시정지, 대본 앞뒤 이동, 속도 변경을 할 수 있어 휴대폰을 만질 필요가 없습니다."]}]}}}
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
