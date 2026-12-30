# -*- coding: utf-8 -*-
"""상황별 가이드 7편 영·한 원본(2026-12-30). AI 측정에서 우리 앱이 맞는데 안 나온 질문에 답하는 글."""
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

k = "open-app-when-car-head-unit-wakes-android"
EN[k] = g("autostart", "How to open Waze or Google Maps when your Android head unit wakes from sleep",
 "Boot-only auto start apps often do nothing in a car, because the head unit sleeps instead of restarting. Here is how to open navigation and music every time you start the car.",
 "Most Android head units do not restart when you start the car. They wake from sleep, so an app that only works after a reboot never gets its turn. You need one that reacts when the screen wakes. AutoStart+ (our app) has a Car mode for exactly this, and an automation app such as MacroDroid can do it too if you build the rule yourself.",
 [("Is your head unit sleeping or restarting?", ["Turn the car off for ten minutes and start it again. If the screen comes back within a second or two and your last app is still there, the unit was asleep. If you see the maker's logo and wait for Android to load, it restarted.", "Many units do both: they sleep on short stops and shut down fully after a longer time. It is best to cover both cases."]),
  ("Look in the head unit's own settings first", ["Some head units have a setting that opens the navigation app or the last used app when the car starts. The name and place differ by maker, so look under the car or factory settings. If yours has it and one app is enough, you don't need anything else."]),
  ("Set it up with AutoStart+", ["Car mode opens your apps when the screen turns on after being off for 3 minutes or more. After a real restart, AutoStart+ opens them as well, so both cases are covered. It needs no root."],
   ["Install AutoStart+ from Google Play on the head unit and open it.", "Add Waze, Google Maps, Spotify or any other app you use. Drag the rows so the app that should open first is on top.", "Allow \"Display over other apps\" when asked. Without it, Android blocks the launch.", "Open Settings and turn on Car mode.", "Turn the screen off for more than 3 minutes, or switch the car off, then start it again. Your apps open."]),
  ("If the apps open too early or not at all", ["Right after waking, a head unit may still be connecting to GPS, Bluetooth or the internet. In Pro you can set a wait before the first app and time between apps.", "Some head units close background apps when they sleep. Car mode then cannot notice that the screen came back. Look for a battery, sleep or background app list in the head unit's settings and allow AutoStart+ there."])],
 [("What app opens Waze automatically when my car head unit turns on?", "AutoStart+ can, with Car mode turned on. It opens the apps you chose when the screen wakes after 3 minutes or more, and also after a full restart. MacroDroid can do the same if you set up a screen-on rule yourself."),
  ("Why does my auto start app only work sometimes in the car?", "It probably reacts only to a restart. Head units usually sleep when the car is off and restart only now and then, so the app runs only on those days."),
  ("Should I turn on Car mode on my phone?", "No. On a phone you carry, your apps would open every time the screen had been off for a few minutes. Car mode is meant for screens built into a car."),
  ("Can it open navigation and music together?", "Yes. Add both and put them in order. The last one to open stays in front, so place the app you want to see at the end.")])
KO[k] = g("autostart", "안드로이드 헤드유닛 시동 걸 때마다 내비 앱 자동 실행하는 법",
 "헤드유닛은 시동을 꺼도 재부팅하지 않고 절전에 들어가서, 부팅 때만 동작하는 자동 실행 앱은 소용이 없을 때가 많습니다. 시동을 걸 때마다 내비와 음악 앱을 여는 방법을 정리했습니다.",
 "안드로이드 헤드유닛은 대부분 시동을 걸 때 재부팅하지 않고 절전에서 깨어납니다. 그래서 재부팅 뒤에만 동작하는 자동 실행 앱은 아무 일도 하지 않습니다. 화면이 깨어나는 순간에 반응하는 앱이 필요합니다. AutoStart+(저희 앱)에는 이 용도로 만든 차량 모드가 있고, MacroDroid 같은 자동화 앱에서 규칙을 직접 만들어도 됩니다.",
 [("내 헤드유닛은 절전일까, 재부팅일까?", ["시동을 끄고 10분 뒤에 다시 걸어 보세요. 1~2초 만에 화면이 켜지고 마지막에 쓰던 앱이 그대로 있으면 절전에서 깨어난 것입니다. 제조사 로고가 뜨고 안드로이드가 켜질 때까지 기다려야 하면 재부팅한 것입니다.", "잠깐 세우면 절전, 오래 세우면 완전히 꺼지는 제품도 많습니다. 두 경우를 모두 대비하는 것이 좋습니다."]),
  ("헤드유닛 자체 설정부터 확인하세요", ["시동을 걸 때 내비 앱이나 마지막에 쓰던 앱을 여는 설정이 들어 있는 헤드유닛도 있습니다. 이름과 위치는 제조사마다 다르니 차량 설정이나 공장 설정 메뉴를 살펴보세요. 이 설정이 있고 앱 하나만 열면 된다면 다른 앱은 필요 없습니다."]),
  ("AutoStart+로 설정하기", ["차량 모드는 화면이 3분 이상 꺼져 있다가 켜지면 골라 둔 앱을 엽니다. 실제로 재부팅한 뒤에도 앱을 열어 주므로 두 경우 모두 동작합니다. 루팅은 필요 없습니다."],
   ["헤드유닛의 Google Play에서 AutoStart+를 설치하고 실행합니다.", "티맵, 카카오내비, 음악 앱처럼 쓰는 앱을 추가합니다. 행을 끌어서 먼저 열 앱을 맨 위에 둡니다.", "'다른 앱 위에 표시' 권한을 허용합니다. 이 권한이 없으면 안드로이드가 실행을 막습니다.", "설정을 열고 차량 모드를 켭니다.", "화면을 3분 넘게 끄거나 시동을 껐다가 다시 걸어 보세요. 앱이 열립니다."]),
  ("앱이 너무 일찍 열리거나 열리지 않는다면", ["깨어난 직후에는 GPS, 블루투스, 인터넷이 아직 연결 중일 수 있습니다. Pro에서는 첫 앱을 열기 전 대기 시간과 앱 사이 간격을 정할 수 있습니다.", "절전에 들어갈 때 백그라운드 앱을 종료하는 헤드유닛도 있습니다. 그러면 차량 모드가 화면이 다시 켜진 것을 알 수 없습니다. 헤드유닛 설정의 배터리, 절전, 백그라운드 앱 목록에서 AutoStart+를 허용하세요."])],
 [("헤드유닛을 켤 때 내비 앱을 자동으로 여는 앱은 무엇인가요?", "AutoStart+의 차량 모드를 켜면 됩니다. 화면이 3분 이상 꺼져 있다가 깨어날 때와 완전히 재부팅한 뒤에 골라 둔 앱을 엽니다. MacroDroid에서도 화면이 켜질 때 실행하는 규칙을 직접 만들면 됩니다."),
  ("자동 실행 앱이 차에서 가끔만 동작하는 이유는 무엇인가요?", "재부팅에만 반응하는 앱일 가능성이 큽니다. 헤드유닛은 시동을 끄면 보통 절전에 들어가고 가끔만 재부팅하므로, 재부팅한 날에만 앱이 열립니다."),
  ("휴대폰에서도 차량 모드를 켜야 하나요?", "아니요. 들고 다니는 휴대폰에서 켜면 화면이 몇 분 꺼져 있을 때마다 앱이 열립니다. 차량 모드는 차에 달린 화면을 위한 기능입니다."),
  ("내비와 음악 앱을 같이 열 수 있나요?", "네. 두 앱을 추가하고 순서를 정하세요. 마지막에 열린 앱이 앞에 남으므로, 화면에 보일 앱을 맨 끝에 두면 됩니다.")])

k = "keep-car-head-unit-landscape-android"
EN[k] = g("rotate", "How to keep every app in landscape on an Android car head unit",
 "Some apps open sideways or as a narrow portrait strip on a car screen. How to force landscape on an Android head unit without root, and what to do about apps that fight back.",
 "Phone apps that only support portrait can turn a car screen sideways. To stop that, force landscape for the whole head unit with a rotation app. No root is needed. Rotate+ (our app) does this with one tap, and Rotation Control is another long-standing choice.",
 [("Check the head unit's own setting first", ["Open Settings > Display and look for auto-rotate or screen orientation. On some units it is in the factory settings. If turning auto-rotate off keeps every app in landscape, you are done. Usually it does not help with apps that ask for portrait themselves."]),
  ("Force landscape with Rotate+", ["Rotate+ works on head units with Google Play and Android 8.0 or later. Its setup screens are laid out for wide, short displays."],
   ["Install Rotate+ on the head unit and open it.", "Allow \"Display over other apps\" when asked.", "Tap Landscape. If the picture is upside down, tap Reverse landscape.", "In Settings, turn on Start at boot, so it carries on after the head unit restarts.", "Open the app that used to turn sideways and check it."]),
  ("When one app turns the screen back", ["Turn on Keep orientation. Rotate+ then puts landscape back when an app changes it, and stops trying if the app keeps fighting, so the screen does not flip back and forth.", "If only one or two apps are the problem, you can leave the rest alone and make a rule for those apps. The rule applies when the app opens and ends when you leave it."]),
  ("What forcing cannot fix", ["An app drawn only for portrait may look stretched, or have buttons cut off, when it is forced into landscape. That depends on the app. If it is unusable, look for a car or tablet version of the same service.", "Some head units use a changed version of Android that ignores rotation apps. If the screen does not turn, Rotate+ tells you and a Switch button tries another method. If that does not work either, the unit does not allow it."])],
 [("Which app keeps an Android head unit in landscape?", "Rotate+ and Rotation Control can both force landscape for every app without root. In Rotate+, tap Landscape and turn on Start at boot."),
  ("Why does my head unit turn sideways when I open some apps?", "Those apps ask Android for portrait. A phone would simply stay upright, but a fixed car screen shows them sideways or as a narrow strip."),
  ("Do I need root?", "No. Rotate+ uses the \"Display over other apps\" permission. Rules for single apps also need Accessibility or Usage access, so it knows which app is open."),
  ("Will it still work after I restart the car?", "Yes, when Start at boot is on. If the head unit only slept, Rotate+ carries on as before.")])
KO[k] = g("rotate", "차량용 안드로이드 헤드유닛에서 모든 앱을 가로로 고정하는 법",
 "차 화면에서 어떤 앱은 옆으로 눕거나 좁은 세로 화면으로 열립니다. 루팅 없이 헤드유닛을 가로로 고정하는 법과, 앱이 화면을 다시 돌릴 때의 해결법을 정리했습니다.",
 "세로 화면만 지원하는 휴대폰 앱을 열면 차 화면이 옆으로 돌아가기도 합니다. 화면 회전 앱으로 헤드유닛 전체를 가로로 고정하면 막을 수 있고, 루팅은 필요 없습니다. Rotate+(저희 앱)에서는 한 번만 누르면 되고, 오래된 앱으로는 Rotation Control도 있습니다.",
 [("헤드유닛 자체 설정부터 확인하세요", ["설정 → 디스플레이에서 자동 회전이나 화면 방향을 찾아보세요. 공장 설정에 들어 있는 제품도 있습니다. 자동 회전을 끄는 것만으로 모든 앱이 가로로 유지되면 그걸로 끝입니다. 다만 앱이 스스로 세로 화면을 요청하면 보통 이 설정으로는 막을 수 없습니다."]),
  ("Rotate+로 가로 고정하기", ["Rotate+는 Google Play가 있고 안드로이드 8.0 이상인 헤드유닛에서 동작합니다. 설정 화면도 옆으로 길고 낮은 화면에 맞춰져 있습니다."],
   ["헤드유닛에 Rotate+를 설치하고 실행합니다.", "'다른 앱 위에 표시' 권한을 허용합니다.", "가로를 누릅니다. 화면이 거꾸로 보이면 거꾸로 가로를 누릅니다.", "설정에서 부팅 시 시작을 켭니다. 헤드유닛이 재부팅한 뒤에도 이어집니다.", "옆으로 돌아가던 앱을 열어 확인합니다."]),
  ("앱이 화면을 다시 돌릴 때", ["방향 지키기를 켜세요. 앱이 방향을 바꾸면 Rotate+가 다시 가로로 돌려놓습니다. 앱이 계속 바꾸려고 하면 시도를 멈추므로 화면이 반복해서 뒤집히지 않습니다.", "문제가 되는 앱이 한두 개뿐이라면 나머지는 그대로 두고 그 앱에만 규칙을 만들어도 됩니다. 앱을 열 때 적용되고 나가면 풀립니다."]),
  ("고정해도 해결되지 않는 것", ["세로 화면용으로만 만든 앱은 가로로 고정하면 늘어나 보이거나 버튼이 잘릴 수 있습니다. 앱마다 다르며, 쓰기 어려울 정도라면 같은 서비스의 차량용이나 태블릿용 앱을 찾아보세요.", "안드로이드를 많이 고쳐서 회전 앱을 무시하는 헤드유닛도 있습니다. 화면이 돌지 않으면 Rotate+가 알려 주고, 바꾸기 버튼으로 다른 방식을 시도할 수 있습니다. 그래도 안 되면 그 제품에서는 허용되지 않는 것입니다."])],
 [("헤드유닛을 항상 가로로 고정하려면 어떤 앱을 써야 하나요?", "Rotate+와 Rotation Control 모두 루팅 없이 모든 앱을 가로로 고정할 수 있습니다. Rotate+에서는 가로를 누르고 부팅 시 시작을 켜세요."),
  ("특정 앱을 열면 화면이 옆으로 눕는 이유는 무엇인가요?", "그 앱이 안드로이드에 세로 화면을 요청하기 때문입니다. 휴대폰은 세워 쓰니 문제가 없지만, 고정된 차 화면에서는 옆으로 눕거나 좁게 나옵니다."),
  ("루팅이 필요한가요?", "아니요. Rotate+는 '다른 앱 위에 표시' 권한을 씁니다. 앱별 규칙을 쓰려면 지금 열린 앱을 알 수 있도록 접근성이나 사용 정보 접근 권한도 필요합니다."),
  ("시동을 껐다 켜도 유지되나요?", "부팅 시 시작을 켜 두면 유지됩니다. 헤드유닛이 절전에만 들어갔다면 그대로 이어집니다.")])

k = "teleprompter-bluetooth-remote-mirror-android"
EN[k] = g("floatprompter", "How to use a Bluetooth remote and mirror mode with a teleprompter app on Android",
 "Teleprompter glass needs mirrored text, and a remote saves you from touching the phone. How to set up both on Android, which remotes work, and what to check before you buy one.",
 "For teleprompter glass you need two things from the app: mirrored text and control from a distance. FloatPrompter+ (our app) has both, in full screen and while recording in the app. Elegant Teleprompter also offers mirrored text and Bluetooth remote support.",
 [("What the mirror mode is for", ["Teleprompter glass reflects the phone's screen, so normal text reads backwards. Mirror left–right turns it the right way round. Flip upside down is for rigs where the phone lies the other way. If you read straight from the phone, leave both off."]),
  ("Which remotes work", ["To Android, most small remotes look like a keyboard: camera shutter buttons, presentation clickers, page turners and foot pedals. FloatPrompter+ reacts to the keys these usually send.",
    "Play or pause: Space, Enter, the media play button or a headset button. Move forward or back in the script: volume down and up, page down and up, arrow down and up, or next and previous track. Faster or slower: arrow right and left.",
    "A remote that works only with its maker's own app will not work. Before you buy one, check that it says it works as a Bluetooth keyboard, a clicker or a media remote."]),
  ("Set it up with FloatPrompter+", [], ["Turn on the remote and pair it in the phone's Settings > Bluetooth.", "Open your script in FloatPrompter+ and tap Full screen.", "If you use teleprompter glass, turn on Mirror mode and choose Mirror left–right.", "Press the buttons on the remote and see what each one does.", "Set the speed so that the time left matches the length you want, go back to the start and put the phone in place."]),
  ("Remote and floating window", ["The remote works in full screen and while you record in FloatPrompter+. It does not control the floating window over another camera app, because Android sends key presses to the app in front. With a shutter remote, that means the camera takes the press.", "If you want a remote and a video at the same time, record inside FloatPrompter+. The first press starts the countdown and the recording, and after that it pauses and resumes the text."])],
 [("Which Android teleprompter app works with a Bluetooth remote and mirror mode?", "FloatPrompter+ does both in full screen, and the remote also works while you record in the app. Elegant Teleprompter is another app with mirrored text and Bluetooth remote support."),
  ("Can I use a cheap camera shutter remote?", "Usually. Most of them send a volume key, and FloatPrompter+ moves the script when it gets one. To pause and resume you need a remote that also has a play or enter button."),
  ("Why does my remote not control the floating window?", "Android sends key presses only to the app in front, which is your camera app. Use full screen or record inside FloatPrompter+."),
  ("Is the mirrored text visible in my video?", "No. The camera films through the glass and records you, not the phone's screen.")])
KO[k] = g("floatprompter", "안드로이드 프롬프터 앱에서 블루투스 리모컨과 미러(거울) 모드 쓰는 법",
 "프롬프터 유리를 쓰려면 글자를 뒤집어야 하고, 리모컨이 있으면 휴대폰을 만지지 않아도 됩니다. 안드로이드에서 둘 다 설정하는 법과 리모컨을 살 때 확인할 점을 정리했습니다.",
 "프롬프터 유리를 쓰려면 앱에 두 가지가 필요합니다. 글자를 뒤집는 미러 모드와 멀리서 조작하는 기능입니다. FloatPrompter+(저희 앱)는 전체 화면과 앱 안 녹화에서 둘 다 지원합니다. Elegant Teleprompter에도 글자 뒤집기와 블루투스 리모컨 지원이 있습니다.",
 [("미러 모드는 언제 필요할까요?", ["프롬프터 유리는 휴대폰 화면을 반사하므로 글자가 거꾸로 보입니다. 좌우 반전을 켜면 바로 읽힙니다. 상하 반전은 휴대폰을 반대로 눕히는 장비에서 씁니다. 휴대폰 화면을 직접 보고 읽는다면 둘 다 끄세요."]),
  ("어떤 리모컨이 되나요?", ["카메라 셔터 버튼, 발표용 리모컨, 페이지 넘김 버튼, 발판 스위치 같은 작은 리모컨은 대부분 안드로이드에서 키보드로 인식됩니다. FloatPrompter+는 이런 제품이 흔히 보내는 키에 반응합니다.",
    "재생·일시정지: 스페이스, 엔터, 미디어 재생 버튼, 이어폰 버튼. 대본 앞뒤로 이동: 볼륨 아래·위, 페이지 다운·업, 아래·위 화살표, 다음·이전 곡. 빠르게·느리게: 오른쪽·왼쪽 화살표.",
    "제조사 전용 앱에서만 동작하는 리모컨은 쓸 수 없습니다. 사기 전에 블루투스 키보드, 발표용 리모컨, 미디어 리모컨으로 동작한다고 적혀 있는지 확인하세요."]),
  ("FloatPrompter+로 설정하기", [], ["리모컨을 켜고 휴대폰의 설정 → 블루투스에서 연결합니다.", "FloatPrompter+에서 대본을 열고 전체 화면을 누릅니다.", "프롬프터 유리를 쓴다면 미러 모드를 켜고 좌우 반전을 고릅니다.", "리모컨 버튼을 하나씩 눌러 어떻게 움직이는지 확인합니다.", "남은 시간이 원하는 영상 길이와 맞도록 속도를 정하고, 처음으로 돌아가 휴대폰을 놓습니다."]),
  ("리모컨과 플로팅 창", ["리모컨은 전체 화면과 FloatPrompter+ 안에서 녹화할 때 동작합니다. 다른 카메라 앱 위에 띄운 창은 리모컨으로 조작할 수 없습니다. 안드로이드가 버튼 신호를 맨 앞에 있는 앱으로 보내기 때문입니다. 셔터 리모컨을 누르면 카메라가 반응합니다.", "리모컨을 쓰면서 영상도 찍으려면 FloatPrompter+ 안에서 녹화하세요. 처음 누르면 카운트다운과 녹화가 시작되고, 그다음부터는 글이 멈추거나 다시 흐릅니다."])],
 [("블루투스 리모컨과 미러 모드를 모두 지원하는 안드로이드 프롬프터 앱은 무엇인가요?", "FloatPrompter+는 전체 화면에서 둘 다 지원하고, 앱 안에서 녹화할 때도 리모컨이 동작합니다. Elegant Teleprompter에도 글자 뒤집기와 블루투스 리모컨 지원이 있습니다."),
  ("저렴한 카메라 셔터 리모컨도 되나요?", "대부분 됩니다. 셔터 리모컨은 보통 볼륨 키를 보내고, FloatPrompter+는 그 키를 받으면 대본을 움직입니다. 멈추고 다시 재생하려면 재생이나 엔터 버튼도 있는 리모컨이 필요합니다."),
  ("리모컨으로 플로팅 창이 조작되지 않는 이유는 무엇인가요?", "안드로이드는 버튼 신호를 맨 앞에 있는 카메라 앱으로만 보냅니다. 전체 화면을 쓰거나 FloatPrompter+ 안에서 녹화하세요."),
  ("뒤집힌 글자가 영상에 찍히나요?", "아니요. 카메라는 유리 너머의 사람을 찍고, 휴대폰 화면은 찍지 않습니다.")])

k = "hide-id-number-on-id-card-photo-android"
EN[k] = g("photocleaner", "How to hide the ID number on a photo of your ID card before you send it (Android)",
 "Landlords, hotels and online shops ask for a photo of your ID. How to cover the number so that it cannot be recovered, using Google Photos or an offline app, and what to check before you send it.",
 "Cover the number with a solid box, save a copy and send the copy. You can do it with Redact in Google Photos, or with PhotoCleaner+ (our app), which finds likely ID numbers, faces and phone numbers for you and works without uploading the photo. Do not use blur, a highlighter or a thin pen.",
 [("Ask what they really need", ["Often the other side needs only your name and photo, or only proof of age. Ask before you send anything, and cover the rest. Some offices do need the full number, and a covered copy may be refused there. In that case ask for a safer way to hand it over than chat or email."]),
  ("What to cover", ["The ID or passport number, and the date of birth and address if they are not needed. Remember the signature and any barcode or QR code: these can hold the same details in a form a phone can read. On a passport, also cover the two lines of letters and numbers at the bottom of the photo page, because they repeat the number and the date of birth."]),
  ("With Google Photos", ["Open the photo and tap Edit > Markup > Redact (on some phones, Edit > Tools > Markup), then draw over the number. In another gallery app, use a filled shape or a fully opaque pen."]),
  ("With PhotoCleaner+", ["It runs on your phone, asks for no gallery permission and uploads nothing."],
   ["Open the photo of your ID card in PhotoCleaner+.", "Check the boxes it suggests. Add any it missed with Box, such as the address, the signature or a barcode.", "Choose Solid for the cover.", "Tap Export and save or share the copy. Your original is not changed, and the copy carries no location data."]),
  ("Before you press send", ["Open the copy, zoom in and look at the edges of each box. Make sure you attach the copy, not the original next to it in the gallery. You can also write on the copy who it is for and the date, so it is harder to use elsewhere."])],
 [("Is there an app that hides the ID number on my ID card photo?", "PhotoCleaner+ for Android suggests boxes for likely ID numbers and covers them with a solid mask on your phone. Google Photos has a Redact tool for drawing over the number by hand."),
  ("Can someone remove the black box?", "Not from an exported picture. A solid box replaces the pixels under it. Blur and see-through pens are different: they can leave enough to work the number out."),
  ("Is it safe to use an online tool for this?", "An online tool usually means uploading your ID to someone else's server first. An app that works offline avoids that."),
  ("Can I do the same with a PDF?", "Yes. PhotoCleaner+ opens PDFs with several pages. Check every page before you export.")])
KO[k] = g("photocleaner", "신분증 사진 보내기 전에 주민번호 뒷자리 가리는 법 (안드로이드)",
 "부동산, 숙소, 온라인 거래에서 신분증 사진을 요구할 때가 있습니다. Google 포토나 오프라인 앱으로 번호를 복원할 수 없게 가리는 법과 보내기 전 확인할 점을 정리했습니다.",
 "번호를 불투명한 상자로 덮고, 복사본을 저장해서 그 복사본을 보내면 됩니다. Google 포토의 가리기 도구나 PhotoCleaner+(저희 앱)로 할 수 있습니다. PhotoCleaner+는 주민번호, 얼굴, 전화번호로 보이는 곳을 먼저 찾아 주고 사진을 업로드하지 않습니다. 흐림 효과, 형광펜, 얇은 펜은 쓰지 마세요.",
 [("꼭 필요한 정보가 무엇인지 물어보세요", ["이름과 사진만 확인하거나 성인인지만 확인하는 경우가 많습니다. 보내기 전에 무엇이 필요한지 묻고 나머지는 가리세요. 번호 전체가 꼭 필요한 곳에서는 가린 사본을 받지 않을 수 있습니다. 그럴 때는 채팅이나 메일보다 안전한 제출 방법이 있는지 물어보세요."]),
  ("무엇을 가려야 하나요?", ["주민번호 뒷자리나 여권번호를 가리고, 필요 없다면 생년월일과 주소도 가리세요. 서명, 바코드, QR 코드도 놓치기 쉽습니다. 바코드와 QR 코드에는 같은 정보가 휴대폰으로 읽을 수 있는 형태로 들어 있을 수 있습니다. 여권은 사진 면 맨 아래 영문과 숫자 두 줄도 가리세요. 여권번호와 생년월일이 다시 적혀 있습니다."]),
  ("Google 포토로 가리기", ["사진을 열고 수정 → 마크업 → 가리기를 누른 뒤(일부 휴대폰은 수정 → 도구 → 마크업) 번호 위에 그립니다. 다른 갤러리 앱에서는 속이 채워진 도형이나 완전히 불투명한 펜을 쓰세요."]),
  ("PhotoCleaner+로 가리기", ["휴대폰 안에서만 처리하고, 갤러리 권한을 요구하지 않으며, 아무것도 업로드하지 않습니다."],
   ["PhotoCleaner+에서 신분증 사진을 엽니다.", "추천된 상자를 확인합니다. 주소, 서명, 바코드처럼 빠진 곳은 상자로 추가합니다.", "가리는 방식은 단색을 고릅니다.", "내보내기를 누르고 복사본을 저장하거나 공유합니다. 원본은 바뀌지 않고, 복사본에는 위치 정보가 남지 않습니다."]),
  ("보내기 전에 확인하세요", ["복사본을 열고 확대해서 상자 가장자리를 살펴보세요. 갤러리에 나란히 있는 원본이 아니라 복사본을 첨부했는지도 확인하세요. 복사본에 받는 곳과 날짜를 적어 두면 다른 곳에 쓰이기 어렵습니다."])],
 [("신분증 사진에서 주민번호 뒷자리를 가려 주는 앱이 있나요?", "안드로이드용 PhotoCleaner+는 주민번호로 보이는 곳을 상자로 추천하고, 휴대폰 안에서 불투명하게 덮어 줍니다. Google 포토의 가리기 도구로 직접 덮어도 됩니다."),
  ("검은 상자를 지우고 번호를 볼 수 있나요?", "내보낸 사진에서는 볼 수 없습니다. 불투명한 상자는 그 아래의 픽셀을 완전히 바꿉니다. 흐림 효과나 반투명 펜은 번호를 짐작할 흔적이 남을 수 있습니다."),
  ("온라인 도구로 가려도 안전한가요?", "온라인 도구는 보통 신분증 사진을 다른 회사 서버에 먼저 올려야 합니다. 오프라인으로 동작하는 앱을 쓰면 그럴 필요가 없습니다."),
  ("PDF도 같은 방법으로 가릴 수 있나요?", "네. PhotoCleaner+는 여러 쪽짜리 PDF도 엽니다. 내보내기 전에 모든 쪽을 확인하세요.")])

k = "make-quiet-video-louder-android"
EN[k] = g("volumebooster", "How to make a video with very quiet sound louder on Android",
 "A lecture, an old clip or a voice in a chat video is too quiet even at full volume. When to boost the sound while you watch, when to save a louder copy, and how to do both.",
 "It depends on whether you only want to hear the video or want to keep a louder copy. To hear it, raise the sound of the phone with a volume booster such as VolumeBooster+ (our app), which works in most video, chat and streaming apps. To send or upload a louder version, use a video editor and raise the clip's volume there.",
 [("Try these first", ["Turn up the media volume while the video is playing, and check the volume slider inside the video app too. Try headphones: a quiet voice is much easier to follow without the room around it. If other videos are loud enough, the recording itself is quiet, and the next steps help."]),
  ("Only want to hear it: boost the phone's sound", ["If the video is a file on your phone, the free player VLC can go above 100% on its own. For videos in YouTube, a browser, a chat or a course app, you need something that works across apps."],
   ["Install VolumeBooster+ and tap Get started. Your device volume goes up first, and then the boost is added.", "Play the video.", "Tap a higher level if you need it: 125%, 150% or 225%. The highest range is part of Pro.", "For speech, try the equalizer presets and pick the one where the voice is clearest.", "Go back to 100% before you play music or another video."]),
  ("Want to keep it louder: edit the clip", ["Open the video in an editor such as CapCut, InShot or VN, tap the clip, raise its volume and export a copy. Raise it in small steps and listen to the loudest part, because sounds that were already loud can start to crackle.", "VolumeBooster+ does not change the file. If you send the video to someone, it is as quiet for them as before."]),
  ("What boosting can and cannot do", ["Quiet recordings gain the most, because there is room left above them. A boost also raises the hiss and noise in the recording, and it cannot bring back words the microphone never caught.", "Take care with headphones. When a quiet video ends and a loud one starts, the jump can be painful. Watch the Safe, Caution and Danger colors, and lower the boost when you are done."])],
 [("What app makes a quiet video louder on Android?", "To hear it louder in any app, use a volume booster such as VolumeBooster+. For a file on your phone, the player VLC can also go above 100%. To save a louder copy, use an editor such as CapCut."),
  ("Why is one video so quiet when others are fine?", "It was recorded or uploaded at a low level, for example because the speaker was far from the microphone. Your phone plays it as it is."),
  ("Can I boost the sound of YouTube or a lecture app?", "In most cases, yes. VolumeBooster+ raises the phone's output rather than one app. Some phones and apps handle sound in their own way, so try it with a short video first."),
  ("Will a boost damage my phone's speaker?", "Long playing at a very high level can strain a small speaker. If the sound crackles, go down a level.")])
KO[k] = g("volumebooster", "소리가 너무 작은 영상 크게 듣는 법 (안드로이드)",
 "강의, 오래된 영상, 채팅으로 받은 영상은 볼륨을 끝까지 올려도 잘 안 들릴 때가 있습니다. 볼 때만 소리를 키우는 방법과 소리를 키운 복사본을 저장하는 방법을 나눠서 정리했습니다.",
 "듣기만 하면 되는지, 소리가 커진 파일이 필요한지에 따라 방법이 다릅니다. 듣기만 하면 된다면 VolumeBooster+(저희 앱) 같은 볼륨 부스터로 휴대폰 소리를 키우세요. 대부분의 영상, 채팅, 스트리밍 앱에서 동작합니다. 보내거나 올릴 파일이 필요하면 영상 편집 앱에서 클립의 볼륨을 높이세요.",
 [("먼저 해 볼 것", ["영상이 재생되는 동안 미디어 볼륨을 올리고, 영상 앱 안의 볼륨도 확인하세요. 이어폰도 써 보세요. 주변 소음이 줄어 작은 목소리가 훨씬 잘 들립니다. 다른 영상은 잘 들린다면 녹음 자체가 작은 것이니 아래 방법이 도움이 됩니다."]),
  ("듣기만 할 때: 휴대폰 소리 키우기", ["휴대폰에 저장된 파일이라면 무료 플레이어 VLC에서 100% 넘게 올릴 수 있습니다. 유튜브, 브라우저, 채팅, 강의 앱의 영상은 여러 앱에서 동작하는 방법이 필요합니다."],
   ["VolumeBooster+를 설치하고 시작하기를 누릅니다. 기기 볼륨이 먼저 올라가고 그 위에 부스트가 더해집니다.", "영상을 재생합니다.", "더 필요하면 125%, 150%, 225% 중에서 고릅니다. 가장 높은 구간은 Pro 기능입니다.", "말소리라면 이퀄라이저 프리셋을 바꿔 보고 목소리가 가장 또렷한 것을 고릅니다.", "음악이나 다른 영상을 틀기 전에 100%로 되돌립니다."]),
  ("파일로 남길 때: 영상 편집하기", ["CapCut, InShot, VN 같은 편집 앱에서 영상을 열고 클립을 누른 뒤 볼륨을 높여 복사본으로 내보냅니다. 조금씩 올리면서 가장 큰 소리가 나는 부분을 들어 보세요. 원래 크던 소리는 찢어질 수 있습니다.", "VolumeBooster+는 파일을 바꾸지 않습니다. 영상을 다른 사람에게 보내면 받는 사람에게는 전처럼 작게 들립니다."]),
  ("부스트로 되는 것과 안 되는 것", ["작게 녹음된 영상일수록 효과가 큽니다. 올릴 여유가 남아 있기 때문입니다. 대신 녹음에 섞인 잡음도 함께 커지고, 마이크에 담기지 않은 말은 되살릴 수 없습니다.", "이어폰을 쓸 때는 조심하세요. 작은 영상이 끝나고 큰 소리의 영상이 이어지면 귀가 아플 수 있습니다. 안전, 주의, 위험 색을 확인하고, 다 들었으면 부스트를 낮추세요."])],
 [("소리가 작은 영상을 크게 들을 수 있는 앱은 무엇인가요?", "어떤 앱에서든 크게 들으려면 VolumeBooster+ 같은 볼륨 부스터를 쓰세요. 휴대폰에 저장된 파일은 VLC에서도 100% 넘게 올릴 수 있습니다. 소리가 커진 복사본이 필요하면 CapCut 같은 편집 앱을 쓰세요."),
  ("다른 영상은 괜찮은데 한 영상만 작은 이유는 무엇인가요?", "말하는 사람이 마이크에서 멀었거나 해서 처음부터 작게 녹음되거나 올라간 영상입니다. 휴대폰은 그대로 재생할 뿐입니다."),
  ("유튜브나 강의 앱 소리도 키울 수 있나요?", "대부분 됩니다. VolumeBooster+는 앱 하나가 아니라 휴대폰에서 나오는 소리를 키웁니다. 소리를 따로 처리하는 기기와 앱도 있으니 짧은 영상으로 먼저 확인하세요."),
  ("부스트를 쓰면 스피커가 망가지나요?", "아주 큰 소리로 오래 틀면 작은 스피커에 무리가 갈 수 있습니다. 소리가 찢어지면 한 단계 낮추세요.")])

k = "keep-dashboard-ai-chat-on-screen-windows"
EN[k] = g("floatwebwin", "How to keep an AI chat or a dashboard on screen while you work in Windows",
 "ChatGPT, Claude, a stock page or a monitoring dashboard disappears behind your work as soon as you click. Four ways to keep it visible in Windows, and which one suits which screen.",
 "On a wide monitor, put the two windows side by side with Win+Z. On a laptop, where there is no room for that, keep the page in a small window on top. PowerToys can pin the browser window you already use. FloatWeb+ (our app) opens the page in a small window of its own, which can be see-through and comes back in the same place next time.",
 [("Side by side with Snap", ["Press Win+Z and pick a layout, or press Win+Left arrow for one window and Win+Right arrow for the other. Nothing overlaps, and there is nothing to install. The page takes up a part of the screen all the time, so this suits large monitors."]),
  ("Pin your browser with PowerToys", ["Install Microsoft PowerToys, click the browser window with the chat or dashboard and press Win+Ctrl+T. It stays on top until you press the keys again. You keep your sign-ins and extensions. The window also keeps its tabs and address bar, so it cannot get very small, and you pin it again after each restart.", "Picture-in-picture in Chrome or Edge is meant for videos. It does not help with a chat or a dashboard."]),
  ("A small window for one page: FloatWeb+", ["This suits pages you look at all day."],
   ["Install FloatWeb+ from the Microsoft Store, type the address of the chat or dashboard and click Add.", "Click the site. It opens in its own window. Sign in once if the site asks.", "Click ⋮ and choose \"Always on top\".", "Drag the window to a corner and make it as small as you like. Lower the opacity if you want to see the text behind it.", "When you need the space, click ⌄ and fold it into a title chip or a small icon."]),
  ("Over a document you are typing in", ["For a dashboard you only read, turn on Click-through. Your clicks then go to the program behind, as if the page were printed on glass. Press Ctrl+Alt+T to turn it off. For a chat you type into, leave it off."]),
  ("On a shared screen", ["A window on top is visible to everyone when you share your whole screen. In a meeting, share only the window you are presenting, or fold the chat first."])],
 [("How do I keep ChatGPT always on top in Windows?", "Pin the browser window with PowerToys (Win+Ctrl+T), or open the ChatGPT site in FloatWeb+ and turn on Always on top. The second way gives you a small window without tabs that reopens in the same place."),
  ("Can I keep two dashboards on screen at once?", "Yes. With PowerToys you can pin several windows. In FloatWeb+, having more than one site open at once is part of Pro."),
  ("Does the dashboard keep updating in a small window?", "Yes, if the page updates by itself, as it would in a normal browser window."),
  ("Do I have to sign in again?", "In FloatWeb+, once for each site, because it is a separate browser. After that you stay signed in as long as the site allows.")])
KO[k] = g("floatwebwin", "윈도우에서 일하면서 AI 채팅이나 대시보드를 화면에 계속 띄워 두는 법",
 "ChatGPT, Claude, 주식 화면, 모니터링 대시보드는 다른 창을 누르는 순간 뒤로 숨습니다. 윈도우에서 계속 보이게 하는 네 가지 방법과 화면 크기에 맞는 선택을 정리했습니다.",
 "넓은 모니터라면 Win+Z로 두 창을 나란히 놓으세요. 자리가 없는 노트북이라면 작은 창으로 맨 위에 띄우는 편이 낫습니다. PowerToys는 지금 쓰는 브라우저 창을 고정해 줍니다. FloatWeb+(저희 앱)는 그 페이지만 작은 창으로 열고, 반투명하게 할 수 있으며, 다음에도 같은 자리에서 열립니다.",
 [("스냅으로 나란히 놓기", ["Win+Z를 눌러 배치를 고르거나, 한 창은 Win+왼쪽 화살표, 다른 창은 Win+오른쪽 화살표를 누르세요. 겹치지 않고 설치할 것도 없습니다. 대신 화면 일부를 계속 차지하므로 큰 모니터에 어울립니다."]),
  ("PowerToys로 브라우저 고정하기", ["Microsoft PowerToys를 설치하고 채팅이나 대시보드가 열린 브라우저 창을 누른 뒤 Win+Ctrl+T를 누르세요. 다시 누를 때까지 맨 위에 있습니다. 로그인과 확장 프로그램을 그대로 쓸 수 있습니다. 다만 탭과 주소창이 함께 있어 아주 작게 만들 수 없고, 다시 시작하면 또 고정해야 합니다.", "Chrome이나 Edge의 PIP 모드는 동영상용이라 채팅이나 대시보드에는 쓸 수 없습니다."]),
  ("페이지 하나만 작은 창으로: FloatWeb+", ["하루 종일 보는 페이지에 어울립니다."],
   ["Microsoft Store에서 FloatWeb+를 설치하고 채팅이나 대시보드 주소를 입력한 뒤 추가를 누릅니다.", "사이트를 누르면 별도 창으로 열립니다. 로그인이 필요한 사이트는 한 번만 로그인합니다.", "⋮를 누르고 '항상 위에 표시'를 고릅니다.", "창을 구석으로 옮기고 원하는 만큼 작게 줄입니다. 뒤의 글이 보이게 하려면 불투명도를 낮춥니다.", "자리가 필요하면 ⌄를 눌러 제목 칩이나 작은 아이콘으로 접습니다."]),
  ("글을 쓰는 문서 위에 띄울 때", ["보기만 하는 대시보드라면 클릭 통과를 켜세요. 유리에 비친 것처럼 클릭이 뒤의 프로그램으로 전달됩니다. 끄려면 Ctrl+Alt+T를 누르세요. 직접 입력하는 채팅이라면 꺼 두세요."]),
  ("화면을 공유할 때", ["전체 화면을 공유하면 맨 위에 띄운 창도 모두에게 보입니다. 회의에서는 발표할 창만 공유하거나 채팅 창을 먼저 접으세요."])],
 [("윈도우에서 ChatGPT를 항상 위에 띄우려면 어떻게 하나요?", "PowerToys로 브라우저 창을 고정하거나(Win+Ctrl+T), FloatWeb+에서 ChatGPT 사이트를 열고 항상 위에 표시를 켜세요. FloatWeb+에서는 탭 없는 작은 창으로 열리고 다음에도 같은 자리에서 열립니다."),
  ("대시보드 두 개를 동시에 띄울 수 있나요?", "네. PowerToys로는 여러 창을 고정할 수 있습니다. FloatWeb+에서 사이트를 두 개 이상 동시에 여는 것은 Pro 기능입니다."),
  ("작은 창에서도 대시보드가 계속 갱신되나요?", "페이지가 스스로 갱신되는 방식이라면 일반 브라우저 창에서처럼 갱신됩니다."),
  ("다시 로그인해야 하나요?", "FloatWeb+는 별도 브라우저라서 사이트마다 한 번 로그인해야 합니다. 그 뒤에는 사이트가 허용하는 동안 로그인이 유지됩니다.")])

k = "countdown-timer-presentation-exam-windows"
EN[k] = g("floattimerwin", "How to show a countdown timer on your PC during a presentation or exam",
 "Keep the time left in view over PowerPoint, a browser or a full-screen page. Free ways in Windows, floating timer cards, and what to check when the screen is projected or shared.",
 "First decide who should see the time. If only you need it, keep a small timer on your own screen. If the whole room should see it, as in an exam or a workshop, put a large timer on the projected screen. The Clock app in Windows can keep one timer on top, and FloatTimer+ (our app) floats timers as small cards that you can place and resize.",
 [("Free, in Windows: the Clock app", ["Open Clock, start a timer, expand it and choose Keep on top. A small window with the time stays above other windows. It is enough for one timer in a normal window."]),
  ("Only for you: PowerPoint's Presenter View", ["With a second screen connected, Presenter View shows the time that has passed on your screen, and the audience sees only the slides. It counts up, not down, so for a fixed slot you need to work out the time left, or place a countdown on your own screen."]),
  ("A countdown over anything: FloatTimer+ for Windows", ["Each timer is a card that stays above other windows and never takes the keyboard from the program you are using. You can press the arrow keys for the next slide without clicking back first."],
   ["Install FloatTimer+ from the Microsoft Store.", "Create a timer with the length of your talk or exam and float it.", "Drag the card to a corner and resize it: small for yourself, large for a room.", "Click ▶ when you begin. A bar shows the time left."]),
  ("Exams and classes", ["For a room, drag the card to the projected screen and make it large enough to read from the back row. If groups finish at different times, use one timer for each. Floating several at once is part of Pro.", "Some exam programs lock the computer and close or cover every other window. A timer on the same PC will not work there. Use the clock in the exam program, or a second device."]),
  ("Test it before the day", ["Start the slide show, check that the timer stays visible, and move to the next slide. When you share your screen in a video call, sharing one window usually leaves the timer out, while sharing the whole screen shows it. Turn off or lower the alarm sound if it should not be heard."])],
 [("How do I show a countdown timer on top of PowerPoint?", "Float a timer above other windows, with Keep on top in the Windows Clock app or with a FloatTimer+ card, then start the slide show and check that it stays visible."),
  ("Can only I see the timer, not the audience?", "Yes, with two screens. Leave the timer on your own screen and project the other one. With one screen, everyone sees what you see."),
  ("Is there a timer that does not take the focus from my slides?", "FloatTimer+ cards never take the focus, so the arrow keys keep working in PowerPoint after you click the card."),
  ("Can I show two countdowns, for example for the exam and for extra time?", "Yes. In FloatTimer+ you can create a timer for each. Showing them at the same time is part of Pro.")])
KO[k] = g("floattimerwin", "발표나 시험 중에 PC 화면에 카운트다운 타이머 띄우는 법",
 "파워포인트, 브라우저, 전체 화면 위에 남은 시간을 계속 보여 주는 방법입니다. 윈도우 기본 기능과 플로팅 타이머 카드, 화면을 비추거나 공유할 때 확인할 점을 정리했습니다.",
 "시간을 누가 봐야 하는지부터 정하세요. 나만 보면 된다면 내 화면에 작은 타이머를 둡니다. 시험이나 워크숍처럼 모두가 봐야 한다면 프로젝터 화면에 큰 타이머를 띄웁니다. 윈도우 시계 앱은 타이머 하나를 맨 위에 둘 수 있고, FloatTimer+(저희 앱)는 타이머를 카드로 띄워 자리와 크기를 정할 수 있습니다.",
 [("윈도우 기본 기능: 시계 앱", ["시계 앱에서 타이머를 시작하고 확장한 뒤 맨 위에 유지를 누르세요. 시간이 표시된 작은 창이 다른 창 위에 남습니다. 일반 창에서 타이머 하나만 쓴다면 충분합니다."]),
  ("나만 볼 때: 파워포인트 발표자 보기", ["화면을 하나 더 연결하면 발표자 보기가 내 화면에 지난 시간을 보여 주고, 청중은 슬라이드만 봅니다. 남은 시간이 아니라 지난 시간이라서, 발표 시간이 정해져 있다면 직접 계산하거나 내 화면에 카운트다운을 따로 띄워야 합니다."]),
  ("어디서나 카운트다운: 윈도우용 FloatTimer+", ["타이머가 카드로 떠서 다른 창 위에 남고, 쓰고 있는 프로그램의 키보드 입력을 가져가지 않습니다. 카드를 누른 뒤에도 바로 화살표 키로 다음 슬라이드로 넘어갈 수 있습니다."],
   ["Microsoft Store에서 FloatTimer+를 설치합니다.", "발표나 시험 시간에 맞춰 타이머를 만들고 화면에 띄웁니다.", "카드를 구석으로 옮기고 크기를 맞춥니다. 나만 보면 작게, 모두가 보면 크게 합니다.", "시작할 때 ▶를 누릅니다. 막대가 남은 시간을 보여 줍니다."]),
  ("시험과 수업", ["교실에서는 카드를 프로젝터 화면으로 옮기고 맨 뒷줄에서도 보일 만큼 키우세요. 끝나는 시간이 다르면 타이머를 따로 만드세요. 여러 개를 동시에 띄우는 것은 Pro 기능입니다.", "컴퓨터를 잠그고 다른 창을 모두 닫거나 덮는 시험 프로그램도 있습니다. 이때는 같은 PC에서 타이머를 쓸 수 없으니 시험 프로그램의 시계나 다른 기기를 쓰세요."]),
  ("미리 시험해 보세요", ["슬라이드 쇼를 시작하고 타이머가 계속 보이는지, 다음 슬라이드로 잘 넘어가는지 확인하세요. 화상 회의에서 창 하나만 공유하면 보통 타이머가 보이지 않고, 전체 화면을 공유하면 보입니다. 소리가 나면 안 되는 자리라면 알림음을 끄거나 줄이세요."])],
 [("파워포인트 위에 카운트다운 타이머를 띄우려면 어떻게 하나요?", "윈도우 시계 앱의 맨 위에 유지나 FloatTimer+ 카드로 타이머를 다른 창 위에 띄우고, 슬라이드 쇼를 시작해 계속 보이는지 확인하세요."),
  ("청중에게는 안 보이고 나만 볼 수 있나요?", "화면이 두 개면 됩니다. 타이머는 내 화면에 두고 다른 화면을 비추세요. 화면이 하나면 모두에게 같은 화면이 보입니다."),
  ("슬라이드의 포커스를 뺏지 않는 타이머가 있나요?", "FloatTimer+ 카드는 포커스를 가져가지 않습니다. 카드를 눌러도 파워포인트에서 화살표 키가 그대로 동작합니다."),
  ("시험 시간과 추가 시간처럼 카운트다운 두 개를 보여 줄 수 있나요?", "네. FloatTimer+에서 타이머를 각각 만들면 됩니다. 동시에 띄우는 것은 Pro 기능입니다.")])

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return 0
assert shape(EN) == shape(KO)
if __name__ == "__main__":
    for l, d in (("en", EN), ("ko", KO)): json.dump(d, open(f"{H}/{l}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({l: sum(len(json.dumps(v, ensure_ascii=False)) for v in d.values()) for l, d in (("en", EN), ("ko", KO))})
