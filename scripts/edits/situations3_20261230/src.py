# -*- coding: utf-8 -*-
"""상황별 가이드 1편(3차) 영·한 원본(2026-12-30). AI 측정에서 우리 앱이 맞는데 안 나온 질문에 답하는 글."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
def g(app, title, desc, intro, secs, faq):
    S = []
    for s in secs:
        d = {"h": s[0], "p": s[1]}
        if len(s) > 2: d["steps"] = s[2]
        S.append(d)
    return {"app": app, "updated": "2026-12-30", "title": title, "desc": desc, "intro": intro, "sections": S, "faq": [{"q": q, "a": a} for q, a in faq]}
EN, KO = {}, {}

k = "teleprompter-for-live-stream-android"
EN[k] = g("floatprompter", "How to use a teleprompter during a live stream on your Android phone",
 "Read your notes while you are live on TikTok, Instagram, Facebook or YouTube. What viewers can see, where to put the script, and how to test it before you go live.",
 "Use a teleprompter app that floats over other apps, so the script stays on top of the app you stream with. FloatPrompter+ (our app), Elegant Teleprompter, Nano Teleprompter and Floaty can do this on Android. If you stream with your camera, viewers do not see the script. If you share your screen, they do.",
 [("Can viewers see the script?", ["Camera stream: no. The app sends what the camera films, and the floating window is only on your screen.",
    "Screen sharing, for example a mobile game: yes. Everything on the screen goes out, including the script. Put the script on a second phone or tablet next to you instead."]),
  ("Set it up with FloatPrompter+", [],
   ["Install FloatPrompter+ and allow \"Display over other apps\" when asked.", "Tap New script and write or paste your notes.", "Tap Float and open your streaming app, but do not start the stream yet.", "Drag the window close to the front camera and resize it from the corner. Keep the comments and the button that ends the stream free, because taps on the window do not reach the app below.", "Press play, check the speed, then go live."]),
  ("Write for a live stream, not for a video", ["A live stream rarely follows a script word for word. Someone asks a question and you lose your place. Short notes work better: the opening line, the points in order, names and numbers you must get right, and the closing line.",
    "Tap the text to pause while you answer comments, and tap again to go on. Drag the text to go back or skip ahead. If you need the whole screen for a moment, tap ⌄ and fold the window into an icon."]),
  ("Why the text can't follow your voice", ["During a live stream, the streaming app uses the microphone, and Android does not let a second ordinary app listen at the same time. Voice follow in FloatPrompter+ (part of Pro) therefore works in full screen and in its own recording, but not over a streaming app. Use a steady speed and pause by hand."]),
  ("Test it before you go live", ["If your service has a practice mode or a private stream, use it and watch the result on another device. If not, record a minute with your normal camera app and the script on top.",
    "Look at your eyes in the recording. If they wander, make the window narrower and move it closer to the lens. If the window disappears in one app only, that app may be hiding floating windows. In that case, a second device with the script in full screen is the safe choice."])],
 [("What teleprompter app can I use during a live stream on my phone?", "On Android, one that floats over other apps, such as FloatPrompter+, Elegant Teleprompter, Nano Teleprompter or Floaty. You open the script first, then the streaming app, and the script stays on top."),
  ("Will my viewers see the teleprompter on TikTok or Instagram Live?", "Not when you stream with the camera. They see it only if you share your screen."),
  ("Can I read comments and the script at the same time?", "Yes, if you place them apart. Comments are usually in the lower part of the screen, so keep the script at the top, near the front camera."),
  ("Does FloatPrompter+ work on iPhone?", "No, it is for Android only.")])
KO[k] = g("floatprompter", "휴대폰 라이브 방송 중에 대본 띄우는 법 (안드로이드 프롬프터)",
 "틱톡, 인스타그램, 페이스북, 유튜브 라이브를 하면서 대본을 보는 방법입니다. 시청자에게 대본이 보이는지, 어디에 두면 좋은지, 방송 전에 어떻게 시험하는지 정리했습니다.",
 "다른 앱 위에 뜨는 프롬프터 앱을 쓰면 방송 앱 위에 대본을 계속 띄워 둘 수 있습니다. 안드로이드에서는 FloatPrompter+(저희 앱), Elegant Teleprompter, Nano Teleprompter, Floaty가 됩니다. 카메라로 방송하면 시청자에게 대본이 보이지 않습니다. 화면을 공유하는 방송이라면 보입니다.",
 [("시청자에게 대본이 보이나요?", ["카메라 방송이라면 보이지 않습니다. 방송 앱은 카메라가 찍은 영상만 내보내고, 떠 있는 창은 내 화면에만 있습니다.",
    "모바일 게임처럼 화면을 공유하는 방송이라면 보입니다. 화면에 있는 것이 대본까지 모두 나갑니다. 이때는 옆에 둔 다른 휴대폰이나 태블릿에 대본을 띄우세요."]),
  ("FloatPrompter+로 준비하기", [],
   ["FloatPrompter+를 설치하고 '다른 앱 위에 표시' 권한을 허용합니다.", "새 대본을 누르고 내용을 쓰거나 붙여넣습니다.", "'띄우기'를 누르고 방송 앱을 엽니다. 방송은 아직 시작하지 마세요.", "창을 전면 카메라 가까이로 끌고 모서리에서 크기를 줄입니다. 창 위를 누르면 아래 앱에는 전달되지 않으니 댓글과 방송 종료 버튼은 가리지 마세요.", "재생을 눌러 속도를 확인한 뒤 방송을 시작합니다."]),
  ("라이브용 대본은 짧게 쓰기", ["라이브는 대본대로 흘러가는 일이 드뭅니다. 질문에 답하다 보면 읽던 곳을 놓칩니다. 첫인사, 말할 순서, 틀리면 안 되는 이름과 숫자, 마무리 인사만 짧게 적어 두는 편이 낫습니다.",
    "댓글에 답할 때는 글자를 눌러 멈추고, 다시 눌러 이어 가세요. 글자를 끌면 앞뒤로 옮길 수 있습니다. 잠깐 화면 전체가 필요하면 ⌄를 눌러 창을 아이콘으로 접으세요."]),
  ("대본이 목소리를 따라오지 못하는 이유", ["라이브 중에는 방송 앱이 마이크를 쓰고, 안드로이드는 일반 앱 두 개가 동시에 마이크를 쓰지 못하게 합니다. 그래서 FloatPrompter+의 음성 따라가기(Pro 기능)는 전체 화면과 앱 안 녹화에서만 되고, 방송 앱 위에서는 되지 않습니다. 일정한 속도로 흐르게 두고 필요할 때 손으로 멈추세요."]),
  ("방송 전에 시험하기", ["쓰는 서비스에 연습 모드나 비공개 방송이 있으면 그것으로 시험하고 다른 기기에서 확인하세요. 없으면 평소 쓰는 카메라 앱 위에 대본을 띄우고 1분만 찍어 보세요.",
    "녹화한 영상에서 눈을 보세요. 시선이 흔들리면 창을 더 좁히고 렌즈 가까이로 옮기세요. 특정 앱에서만 창이 사라진다면 그 앱이 떠 있는 창을 숨기는 것일 수 있습니다. 이때는 다른 기기에 전체 화면으로 대본을 띄우는 편이 안전합니다."])],
 [("휴대폰으로 라이브 방송할 때 쓸 수 있는 프롬프터 앱은 무엇인가요?", "안드로이드에서는 다른 앱 위에 뜨는 앱을 쓰세요. FloatPrompter+, Elegant Teleprompter, Nano Teleprompter, Floaty가 있습니다. 대본을 먼저 띄우고 방송 앱을 열면 대본이 위에 남아 있습니다."),
  ("틱톡이나 인스타그램 라이브에서 시청자에게 프롬프터가 보이나요?", "카메라로 방송하면 보이지 않습니다. 화면을 공유할 때만 보입니다."),
  ("댓글과 대본을 함께 볼 수 있나요?", "서로 떨어뜨려 두면 됩니다. 댓글은 보통 화면 아래쪽에 나오므로 대본은 전면 카메라가 있는 위쪽에 두세요."),
  ("FloatPrompter+를 아이폰에서도 쓸 수 있나요?", "아니요. 안드로이드 전용입니다.")])

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return 0
assert shape(EN) == shape(KO)
if __name__ == "__main__":
    for l, d in (("en", EN), ("ko", KO)): json.dump(d, open(f"{H}/{l}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({l: sum(len(json.dumps(v, ensure_ascii=False)) for v in d.values()) for l, d in (("en", EN), ("ko", KO))})
