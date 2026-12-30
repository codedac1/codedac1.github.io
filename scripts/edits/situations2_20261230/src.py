# -*- coding: utf-8 -*-
"""상황별 가이드 3편(2차) 영·한 원본(2026-12-30). AI 측정에서 우리 앱이 맞는데 안 나온 질문에 답하는 글."""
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

k = "rotate-screen-when-charging-or-docked-android"
EN[k] = g("rotate", "How to rotate the screen automatically when you dock or charge your Android phone",
 "Landscape on the car mount or the charging stand, portrait in your hand. How to make Android switch by itself, and why the dock setting often does nothing.",
 "Android has no setting that ties the screen direction to charging or a dock. A rotation app with conditions can do it: Rotate+ (our app) and Rotation: Orientation Manager both offer this. On a Samsung Galaxy phone, try the built-in Modes and Routines first.",
 [("Is it really a dock?", ["Android notices a dock only when the dock reports itself to the phone. Most car mounts and charging stands do not. To the phone, they are just a holder or a charger, so a rule for docks never starts.",
    "Pick the signal your phone does get: charging, if the phone is plugged in or charges wirelessly on the stand, or the Bluetooth connection to your car. In a car, Bluetooth is usually the better choice, because a charging rule would also turn the screen at your desk."]),
  ("On a Samsung Galaxy phone", ["Open Settings > Modes and Routines > Routines and add one. Choose the charging status or a Bluetooth device as the condition and the screen orientation as the action. Names differ by software version. If your phone offers both, you may not need another app."]),
  ("Set it up with Rotate+", ["Conditions are part of Pro."],
   ["Install Rotate+ and allow \"Display over other apps\" when asked.", "Under Conditions, tap Add a condition.", "Choose While charging, Bluetooth device, In a car dock or In a desk dock. For Bluetooth, allow Nearby devices and pick your car or speaker.", "Set the mode, for example Landscape.", "Plug in the phone or connect to the car and check that the screen turns. When the condition ends, the screen goes back to what you had before."]),
  ("Only for some apps, or several conditions", ["A condition can apply only in certain apps, for example landscape for navigation while the rest stays as it is.", "Conditions come before the rules for single apps. If two conditions are true at once, the one higher in the list wins, so drag the more important one up. Other conditions are headphones, calls, times of day, and folding or unfolding the phone."])],
 [("Is there an Android app that changes the screen orientation in a car dock or while charging?", "Yes. Rotate+ has conditions for charging, car and desk docks and a chosen Bluetooth device. Rotation: Orientation Manager is another app with charging and dock settings."),
  ("Why does nothing happen when I put my phone in the car mount?", "The mount probably does not tell the phone that it is a dock. Use charging or your car's Bluetooth as the condition instead."),
  ("Will the screen go back to portrait when I unplug it?", "In Rotate+, yes. The condition ends and your usual mode applies again."),
  ("Can I use landscape only at night on the charging stand?", "Conditions are checked one at a time, so charging and a time of day cannot be combined into one. You can limit the charging condition to a clock app, which gives nearly the same result.")])
KO[k] = g("rotate", "휴대폰을 거치대에 꽂거나 충전할 때 화면 자동으로 가로로 돌리는 법 (안드로이드)",
 "차량 거치대나 충전 스탠드에서는 가로, 손에 들면 세로로 바뀌게 하는 방법입니다. 거치대 조건을 켜도 아무 반응이 없는 이유도 정리했습니다.",
 "안드로이드에는 충전이나 거치대에 맞춰 화면 방향을 바꾸는 설정이 없습니다. 조건을 정할 수 있는 회전 앱을 쓰면 됩니다. Rotate+(저희 앱)와 Rotation: Orientation Manager가 이 기능을 제공합니다. 삼성 갤럭시라면 기본 기능인 모드 및 루틴부터 확인해 보세요.",
 [("그 거치대를 휴대폰이 알아볼까요?", ["안드로이드는 거치대가 스스로 신호를 보낼 때만 거치대로 인식합니다. 차량 거치대와 충전 스탠드는 대부분 신호를 보내지 않습니다. 휴대폰에게는 그냥 받침대나 충전기라서 거치대 조건이 시작되지 않습니다.",
    "휴대폰이 확실히 알 수 있는 신호를 고르세요. 스탠드에서 유선이나 무선으로 충전한다면 충전, 차에서 쓴다면 차량 블루투스 연결입니다. 차에서는 보통 블루투스가 낫습니다. 충전을 조건으로 하면 책상에서 충전할 때도 화면이 돌아갑니다."]),
  ("삼성 갤럭시라면", ["설정 → 모드 및 루틴 → 루틴에서 새 루틴을 만드세요. 조건으로 충전 상태나 블루투스 기기를, 동작으로 화면 방향을 고릅니다. 이름은 소프트웨어 버전에 따라 다릅니다. 두 항목이 모두 있으면 다른 앱이 필요 없을 수 있습니다."]),
  ("Rotate+로 설정하기", ["조건은 Pro 기능입니다."],
   ["Rotate+를 설치하고 '다른 앱 위에 표시' 권한을 허용합니다.", "조건에서 조건 추가를 누릅니다.", "충전 중, 블루투스 기기, 차량 거치대, 탁상 거치대 중에서 고릅니다. 블루투스는 근처 기기 권한을 허용하고 차나 스피커를 고릅니다.", "가로처럼 원하는 모드를 정합니다.", "충전기를 꽂거나 차에 연결해 화면이 돌아가는지 확인합니다. 조건이 끝나면 원래 쓰던 방향으로 돌아갑니다."]),
  ("일부 앱에서만 쓰거나 조건이 여러 개일 때", ["특정 앱에서만 조건을 적용할 수도 있습니다. 예를 들어 내비 앱만 가로로 돌리고 나머지는 그대로 둡니다.", "조건은 앱별 규칙보다 먼저 적용됩니다. 두 조건이 동시에 맞으면 목록에서 위에 있는 것이 적용되므로, 더 중요한 조건을 위로 끌어 두세요. 이어폰 연결, 통화, 시간대, 폴더블을 접거나 펼 때도 조건으로 쓸 수 있습니다."])],
 [("차량 거치대에 꽂거나 충전할 때 화면 방향을 바꿔 주는 안드로이드 앱이 있나요?", "네. Rotate+에는 충전 중, 차량·탁상 거치대, 지정한 블루투스 기기 조건이 있습니다. Rotation: Orientation Manager에도 충전과 거치대 설정이 있습니다."),
  ("차량 거치대에 꽂아도 아무 반응이 없는 이유는 무엇인가요?", "거치대가 휴대폰에 신호를 보내지 않는 제품일 가능성이 큽니다. 충전이나 차량 블루투스를 조건으로 쓰세요."),
  ("충전기를 빼면 다시 세로로 돌아오나요?", "Rotate+에서는 돌아옵니다. 조건이 끝나면 평소에 쓰던 모드가 다시 적용됩니다."),
  ("밤에 충전 스탠드에 둘 때만 가로로 할 수 있나요?", "조건은 하나씩 확인하므로 충전과 시간대를 하나로 묶을 수는 없습니다. 충전 조건을 시계 앱에서만 적용하면 거의 같은 효과를 볼 수 있습니다.")])

k = "make-bluetooth-earbuds-louder-android"
EN[k] = g("volumebooster", "How to make Bluetooth earbuds louder on Android",
 "Earbuds quiet even at full volume? Check the volume limit, the separate earbud volume and the fit first, then use a booster. What each step does, in the order worth trying.",
 "Start with the settings, because quiet earbuds are often held back by a limit and not by the earbuds themselves. Turn off the media volume limit, turn up the earbuds' own volume, and check the fit. If that is not enough, a volume booster such as VolumeBooster+ (our app) can raise the sound further.",
 [("Check these first", ["Volume limit: on Samsung phones, open Settings > Sounds and vibration > Volume > More options > Media volume limit. Other phones may have a similar setting. If a parent or a school set it, ask before you change it.",
    "The earbuds' own volume: many earbuds keep a volume of their own. Turn it up with their buttons, touch controls or app.", "Fit and dirt: a loose ear tip lets the bass out and the sound seems thin and quiet. Try another tip size and clean the mesh with a dry, soft brush.", "One quiet side: look for the left and right balance in the phone's accessibility settings and set it to the middle."]),
  ("Separate the two volumes", ["Android normally links the phone's volume to that of the earbuds. With some models, this leaves the earbuds quieter than they can be. To separate the two, turn on developer options (tap the build number in the phone's About or Software information page seven times), then turn on Disable absolute volume and reconnect the earbuds.",
    "Turn the volume down before you try this, because the sound can suddenly be much louder. If nothing improves or the earbud buttons stop changing the volume, switch it back. Not every phone has this setting."]),
  ("Boost the sound with VolumeBooster+", ["A booster raises the sound before it is sent to the earbuds, so it helps most with quiet videos, podcasts and calls recorded at a low level."],
   ["Connect the earbuds, install VolumeBooster+ and tap Get started.", "Play something you know well at a comfortable volume.", "Go up one level at a time: 125%, then 150%. The highest range, up to 225%, is part of Pro.", "Open AutoEQ and look for your model. It evens out the sound, which can make voices clearer without more volume."]),
  ("Protect your hearing", ["Earbuds sit close to the eardrum, so a boost counts for more than on a speaker. Use the lowest level that is clear, take breaks, and lower it if your ears ring. In a noisy place, earbuds with a tight fit or noise cancelling help more than extra volume. The numbers in the app are estimates, and it is not a medical device."])],
 [("Why are my Bluetooth earbuds so quiet on Android?", "The usual reasons are a media volume limit, a separate volume on the earbuds that is turned down, a loose fit or a dirty mesh. Check these before you install anything."),
  ("Is there an app that makes Bluetooth earbuds louder?", "Yes. VolumeBooster+ raises the phone's sound before it goes to the earbuds. Some earbuds have their own limit, so the gain differs by model."),
  ("What does Disable absolute volume do?", "It separates the phone's volume from the earbuds' volume, so you can turn up each one. It is in Android's developer options."),
  ("Can a volume booster damage my earbuds?", "Very loud sound for a long time can strain small speakers, and your hearing even more. If the sound crackles, go down a level.")])
KO[k] = g("volumebooster", "블루투스 이어폰 소리가 작을 때 크게 하는 법 (안드로이드)",
 "볼륨을 끝까지 올려도 이어폰 소리가 작다면 볼륨 제한, 이어폰 자체 볼륨, 착용 상태부터 확인하세요. 효과가 큰 순서대로 정리했습니다.",
 "설정부터 확인하세요. 이어폰 자체의 문제가 아니라 볼륨 제한에 걸려 있을 때가 많습니다. 최대 미디어 음량 제한을 끄고, 이어폰 쪽 볼륨을 올리고, 착용 상태를 살펴보세요. 그래도 작으면 VolumeBooster+(저희 앱) 같은 볼륨 부스터로 더 키울 수 있습니다.",
 [("먼저 확인할 것", ["볼륨 제한: 삼성 휴대폰은 설정 → 소리 및 진동 → 음량 → 더보기(점 3개) → 최대 미디어 음량 제한에 있습니다. 다른 휴대폰에도 비슷한 설정이 있을 수 있습니다. 부모님이나 학교에서 정해 둔 것이라면 바꾸기 전에 물어보세요.",
    "이어폰 자체 볼륨: 볼륨을 따로 가진 이어폰이 많습니다. 이어폰의 버튼, 터치, 전용 앱에서 올리세요.", "착용과 먼지: 이어팁이 헐거우면 저음이 빠져나가 소리가 얇고 작게 들립니다. 다른 크기의 이어팁을 써 보고, 소리가 나오는 망은 마른 부드러운 솔로 닦으세요.", "한쪽만 작을 때: 휴대폰의 접근성 설정에서 왼쪽·오른쪽 균형을 찾아 가운데로 맞추세요."]),
  ("휴대폰과 이어폰 볼륨 분리하기", ["안드로이드는 보통 휴대폰 볼륨과 이어폰 볼륨을 하나로 묶습니다. 이 때문에 낼 수 있는 소리보다 작게 나오는 이어폰도 있습니다. 둘을 분리하려면 개발자 옵션을 켜고(휴대폰 정보나 소프트웨어 정보에서 빌드번호를 일곱 번 누릅니다) 절대 볼륨 사용 안함을 켠 뒤 이어폰을 다시 연결하세요.",
    "갑자기 소리가 훨씬 커질 수 있으니 먼저 볼륨을 낮추고 해 보세요. 나아지지 않거나 이어폰 버튼으로 볼륨이 조절되지 않으면 원래대로 되돌리세요. 이 설정이 없는 휴대폰도 있습니다."]),
  ("VolumeBooster+로 더 키우기", ["부스터는 소리를 이어폰으로 보내기 전에 키웁니다. 그래서 작게 녹음된 영상, 팟캐스트, 통화 녹음에서 효과가 큽니다."],
   ["이어폰을 연결하고 VolumeBooster+를 설치한 뒤 시작하기를 누릅니다.", "잘 아는 곡이나 영상을 편안한 볼륨으로 재생합니다.", "125%, 150% 순서로 한 단계씩 올립니다. 225%까지의 가장 높은 구간은 Pro 기능입니다.", "AutoEQ를 열고 내 이어폰 모델을 찾습니다. 음색을 고르게 맞춰 주어 볼륨을 더 올리지 않아도 목소리가 또렷해질 수 있습니다."]),
  ("청력 보호하기", ["이어폰은 고막과 가까워서 스피커보다 부스트의 영향이 큽니다. 또렷하게 들리는 가장 낮은 단계를 쓰고, 중간에 쉬고, 귀가 울리면 낮추세요. 시끄러운 곳에서는 볼륨을 더 올리는 것보다 귀에 꼭 맞는 이어팁이나 노이즈 캔슬링이 낫습니다. 앱에 표시되는 수치는 추정값이고, 이 앱은 의료기기가 아닙니다."])],
 [("안드로이드에서 블루투스 이어폰 소리가 작은 이유는 무엇인가요?", "미디어 음량 제한, 낮게 맞춰진 이어폰 자체 볼륨, 헐거운 착용, 먼지가 쌓인 망이 흔한 원인입니다. 앱을 설치하기 전에 이것부터 확인하세요."),
  ("블루투스 이어폰 소리를 더 크게 하는 앱이 있나요?", "네. VolumeBooster+는 소리를 이어폰으로 보내기 전에 키워 줍니다. 자체 제한이 있는 이어폰도 있어 커지는 정도는 모델마다 다릅니다."),
  ("절대 볼륨 사용 안함은 무슨 기능인가요?", "휴대폰 볼륨과 이어폰 볼륨을 분리해 각각 올릴 수 있게 합니다. 안드로이드의 개발자 옵션에 있습니다."),
  ("볼륨 부스터를 쓰면 이어폰이 망가지나요?", "아주 큰 소리를 오래 틀면 작은 스피커에 무리가 가고, 귀에는 더 해롭습니다. 소리가 찢어지면 한 단계 낮추세요.")])

k = "calculate-selected-number-any-app-android"
EN[k] = g("floatcalc", "How to select a number in any Android app and calculate with it right away",
 "Stop memorizing prices and typing them again. How to send a selected number straight to a calculator on Android, and what to do when an app does not let you select text.",
 "Yes, you can. Touch and hold the number, then tap \"Calculate with FloatCalc+\" in the small menu that appears. FloatCalc+ (our app) opens a calculator over the app you are in, with the number already typed. The regular Calculator app does not offer this, so there you copy the number and paste it.",
 [("Set it up once", [], ["Install FloatCalc+ from Google Play and open it.", "Allow \"Display over other apps\", so that the calculator can appear over other apps.", "Open a browser or a chat and find a number."]),
  ("Select and calculate", [], ["Touch and hold the number and drag the handles until only the number is marked.", "Tap \"Calculate with FloatCalc+\". If you don't see it, tap the three dots at the end of the menu.", "Type the rest. For 30% off, type - 30% after the price. For three items, type × 3.", "Touch and hold the result to copy it, then paste it where you need it.", "Fold the calculator into an icon and carry on in your app."]),
  ("What gets carried over", ["Currency signs, spaces and letters are left out, so \"$24.99\" arrives as 24.99. You can also select a whole sum such as 12.50 + 8.90. Select only one price at a time: two numbers with only a space between them would run together.", "Decimal points and commas are read the way your phone writes them. On a page from another country, check the number before you go on."]),
  ("When you can't select the text", ["Many shopping apps show prices that cannot be selected, and pictures never can. Three ways around it: open the same page in a browser, use the phone's own text tool (Circle to Search, Google Lens, or Select in the recent apps screen on some phones), or keep the floating calculator open and type the number while you look at it."])],
 [("Can I select a number in one Android app and calculate with it right away?", "Yes, with an app that adds itself to the text menu. In FloatCalc+, select the number and tap \"Calculate with FloatCalc+\". A calculator opens over the app with the number filled in."),
  ("Why is the option missing from my menu?", "The menu shows only a few items at first, so tap the three dots. Some apps use a menu of their own and leave out other apps. In that case, copy the number and paste it into the calculator."),
  ("Does it work in Chrome?", "Yes. Touch and hold the number on the page and look in the menu, or behind the three dots."),
  ("Can FloatCalc+ read what is on my screen?", "No. It gets only the text you select and send to it.")])
KO[k] = g("floatcalc", "다른 앱에서 숫자를 선택해 바로 계산하는 법 (안드로이드)",
 "가격을 외웠다가 계산기에 다시 입력하지 않아도 됩니다. 선택한 숫자를 계산기로 바로 보내는 법과, 글자를 선택할 수 없는 앱에서 쓰는 방법을 정리했습니다.",
 "숫자를 길게 누르고 작은 메뉴에서 'FloatCalc+로 계산'을 누르면 됩니다. FloatCalc+(저희 앱)가 지금 쓰는 앱 위에 계산기를 띄우고 그 숫자를 넣어 줍니다. 휴대폰의 기본 계산기에는 이 메뉴가 없어서 숫자를 복사해 붙여넣어야 합니다.",
 [("처음 한 번만 설정하기", [], ["Google Play에서 FloatCalc+를 설치하고 실행합니다.", "계산기가 다른 앱 위에 뜰 수 있도록 '다른 앱 위에 표시' 권한을 허용합니다.", "브라우저나 채팅을 열고 숫자를 찾습니다."]),
  ("선택하고 계산하기", [], ["숫자를 길게 누르고, 숫자만 선택되도록 양쪽 손잡이를 끕니다.", "'FloatCalc+로 계산'을 누릅니다. 보이지 않으면 메뉴 끝의 점 세 개를 누릅니다.", "나머지를 입력합니다. 30% 할인이면 가격 뒤에 - 30%, 세 개를 산다면 × 3을 입력합니다.", "결과를 길게 눌러 복사하고 필요한 곳에 붙여넣습니다.", "계산기를 아이콘으로 접고 쓰던 앱을 계속 씁니다."]),
  ("어떤 글자가 넘어가나요?", ["통화 기호, 공백, 글자는 빠집니다. '24,900원'을 선택하면 24,900만 들어갑니다. 12,500 + 8,900 같은 식을 통째로 선택해도 됩니다. 가격은 한 번에 하나만 선택하세요. 공백만 사이에 둔 두 숫자는 하나로 붙습니다.", "소수점과 쉼표는 휴대폰의 표기 방식대로 읽습니다. 표기가 다른 나라의 페이지라면 숫자가 맞게 들어갔는지 먼저 확인하세요."]),
  ("글자를 선택할 수 없을 때", ["쇼핑 앱에는 가격을 선택할 수 없는 화면이 많고, 이미지 속 숫자는 선택할 수 없습니다. 방법은 세 가지입니다. 같은 페이지를 브라우저에서 열거나, 휴대폰의 글자 인식 기능(서클 투 서치, Google 렌즈, 일부 휴대폰의 최근 앱 화면에 있는 선택)을 쓰거나, 플로팅 계산기를 띄워 두고 숫자를 보면서 입력하세요."])],
 [("안드로이드 앱에서 숫자를 선택해 바로 계산할 수 있나요?", "네. 글자 선택 메뉴에 나타나는 앱을 쓰면 됩니다. FloatCalc+는 숫자를 선택하고 'FloatCalc+로 계산'을 누르면 그 숫자가 입력된 계산기를 앱 위에 띄웁니다."),
  ("메뉴에 항목이 보이지 않는 이유는 무엇인가요?", "처음에는 일부 항목만 보이므로 점 세 개를 눌러 보세요. 자체 메뉴를 써서 다른 앱을 보여 주지 않는 앱도 있습니다. 이때는 숫자를 복사해 계산기에 붙여넣으세요."),
  ("Chrome에서도 되나요?", "네. 페이지의 숫자를 길게 누르고 메뉴나 점 세 개 안에서 찾으세요."),
  ("FloatCalc+가 화면의 내용을 읽나요?", "아니요. 선택해서 보낸 글자만 받습니다.")])

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return 0
assert shape(EN) == shape(KO)
if __name__ == "__main__":
    for l, d in (("en", EN), ("ko", KO)): json.dump(d, open(f"{H}/{l}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({l: sum(len(json.dumps(v, ensure_ascii=False)) for v in d.values()) for l, d in (("en", EN), ("ko", KO))})
