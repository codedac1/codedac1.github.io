# -*- coding: utf-8 -*-
"""상황별 가이드 1편(4차) 영·한 원본(2026-12-30). AI 측정에서 우리 앱이 맞는데 안 나온 질문에 답하는 글."""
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

k = "reopen-dashboard-app-after-power-cut-android-tablet"
EN[k] = g("autostart", "How to reopen a dashboard app on a wall-mounted Android tablet after a power cut",
 "The tablet on the wall shows the home screen instead of your dashboard after a power cut. What to use for a web dashboard, what to use for an app, and how to get a tablet that switches itself back on.",
 "It depends on what your dashboard is. If it is a web page, use Fully Kiosk Browser: it can start by itself and reload the page when the network comes back. If it is a separate Android app, such as a smart home, camera or calendar app, an auto-start app like AutoStart+ (our app) can open it after a restart. Neither can switch on a tablet that has turned itself off.",
 [("What happens in a power cut", ["Short cut: the tablet keeps running on its battery and your dashboard stays open. Only the Wi-Fi is gone for a while, so the dashboard may show an error until it reconnects. Nothing has to be started again.",
    "Long cut: the battery runs empty and the tablet turns off. When the power returns, it has to switch on first, then start the dashboard. These are two separate problems."]),
  ("Will the tablet switch itself on?", ["Many tablets only charge when power returns and wait for someone to press the power button. Some models, mostly those made for shops and offices, have a setting that turns them on when they get power. Look for it in the tablet's settings or manual before you mount it.",
    "If yours cannot do this, no app can change it. A small backup battery (UPS) for the tablet's charger and the router gets you through most cuts."]),
  ("Dashboard is a separate app: AutoStart+", [],
   ["Install AutoStart+ and choose your dashboard app.", "Allow \"Display over other apps\" when asked. Without it, Android blocks the launch.", "Set the tablet's screen lock to None, because apps can open only after the first unlock. Do this only where it is safe for anyone nearby to use the tablet.", "In App info for AutoStart+, set Battery to Unrestricted.", "Tap Test it now, then restart the tablet once and check that the dashboard opens."]),
  ("Dashboard is a web page, or the tablet must stay locked", ["Fully Kiosk Browser is the better choice for a web page. It also keeps the screen on and can lock the tablet to the page. Its sister app, Fully Single App Kiosk, locks a tablet to one app of your choice.",
    "AutoStart+ opens your app once after a restart. It does not lock the tablet, and it does not open the app again if someone closes it or it crashes."]),
  ("If the dashboard opens but shows an error", ["The router often needs longer to start than the tablet, so the app opens before there is a connection. In AutoStart+ you can set Wait before opening (part of Pro) to give the router time. Also check whether the dashboard app has its own setting for reconnecting.",
    "To keep the screen from going dark, use the dashboard app's own setting, or turn on Stay awake in Android's developer options, which keeps the screen on while the tablet charges."])],
 [("What is a good app to start a dashboard app on a wall-mounted Android tablet after a power cut?", "For a web dashboard, Fully Kiosk Browser. For a dashboard that is its own Android app, AutoStart+ opens it after the restart. If the tablet must be locked to that app, use a kiosk app such as Fully Single App Kiosk."),
  ("Can an app turn on my tablet when the power comes back?", "No. While the tablet is off, no app runs. Only the tablet's own settings can do this, and not every model has one."),
  ("Why does the dashboard open only after I unlock the tablet?", "After a restart, Android lets apps open others only once the tablet has been unlocked. With the screen lock set to None, there is nothing to unlock."),
  ("Does AutoStart+ reopen the dashboard if it crashes?", "No. It opens the app after a restart. For a tablet that must always return to the dashboard, use a kiosk app.")])
KO[k] = g("autostart", "정전 뒤 벽걸이 태블릿에서 대시보드 앱 자동으로 다시 여는 법 (안드로이드)",
 "정전이 지나면 벽에 건 태블릿이 대시보드 대신 홈 화면에 멈춰 있나요? 웹페이지일 때와 앱일 때 쓸 방법, 태블릿이 스스로 켜지는지 확인하는 법을 정리했습니다.",
 "대시보드가 무엇인지에 따라 다릅니다. 웹페이지라면 Fully Kiosk Browser를 쓰세요. 스스로 시작하고, 네트워크가 돌아오면 페이지를 새로 고칠 수 있습니다. 스마트홈, 카메라, 캘린더처럼 별도의 안드로이드 앱이라면 AutoStart+(저희 앱) 같은 자동 실행 앱이 재부팅 뒤에 열어 줍니다. 다만 꺼진 태블릿을 켜 주지는 못합니다.",
 [("정전되면 태블릿은 어떻게 되나요?", ["짧은 정전: 태블릿은 배터리로 계속 켜져 있고 대시보드도 그대로 있습니다. 와이파이만 잠시 끊겨서 다시 연결될 때까지 오류가 보일 수 있습니다. 앱을 새로 실행할 필요는 없습니다.",
    "긴 정전: 배터리가 다 닳아 태블릿이 꺼집니다. 전기가 돌아오면 먼저 태블릿이 켜져야 하고, 그다음에 대시보드가 열려야 합니다. 서로 다른 두 가지 문제입니다."]),
  ("태블릿이 스스로 켜지나요?", ["전기가 돌아와도 충전만 하면서 전원 버튼을 누를 때까지 기다리는 태블릿이 많습니다. 매장이나 사무실용으로 나온 일부 모델에는 전원이 들어오면 켜지는 설정이 있습니다. 벽에 걸기 전에 태블릿 설정이나 설명서에서 확인하세요.",
    "이 설정이 없는 태블릿은 어떤 앱으로도 해결할 수 없습니다. 태블릿 충전기와 공유기에 작은 보조 전원(UPS)을 연결하면 웬만한 정전은 넘길 수 있습니다."]),
  ("대시보드가 별도 앱이라면: AutoStart+", [],
   ["AutoStart+를 설치하고 대시보드 앱을 고릅니다.", "'다른 앱 위에 표시' 권한을 허용합니다. 이 권한이 없으면 안드로이드가 실행을 막습니다.", "태블릿의 화면 잠금을 '없음'으로 바꿉니다. 재부팅 뒤 처음 잠금을 풀어야 앱이 열리기 때문입니다. 누가 태블릿을 만져도 괜찮은 곳에서만 이렇게 하세요.", "AutoStart+의 앱 정보에서 배터리를 '제한 없음'으로 바꿉니다.", "'지금 시험해 보기'를 눌러 보고, 태블릿을 한 번 재부팅해 대시보드가 열리는지 확인합니다."]),
  ("대시보드가 웹페이지이거나 태블릿을 잠가야 한다면", ["웹페이지라면 Fully Kiosk Browser가 더 잘 맞습니다. 화면을 계속 켜 두고, 태블릿을 그 페이지에 고정할 수도 있습니다. 같은 회사의 Fully Single App Kiosk는 원하는 앱 하나에 태블릿을 고정합니다.",
    "AutoStart+는 재부팅 뒤에 앱을 한 번 열어 줍니다. 태블릿을 잠그지 않으며, 누가 앱을 닫거나 앱이 멈췄을 때 다시 열어 주지는 않습니다."]),
  ("대시보드는 열리는데 오류가 보인다면", ["공유기가 태블릿보다 늦게 켜져서, 인터넷이 연결되기 전에 앱이 열렸을 때가 많습니다. AutoStart+의 '열기 전 대기'(Pro 기능)를 쓰면 공유기가 켜질 시간을 줄 수 있습니다. 대시보드 앱에 다시 연결하는 설정이 있는지도 확인하세요.",
    "화면이 꺼지지 않게 하려면 대시보드 앱의 설정을 쓰거나, 안드로이드 개발자 옵션에서 '화면 켜짐 상태 유지'를 켜세요. 충전하는 동안 화면이 꺼지지 않습니다."])],
 [("정전 뒤 벽걸이 태블릿에서 대시보드 앱을 자동으로 시작하려면 어떤 앱이 좋나요?", "웹 대시보드라면 Fully Kiosk Browser가 좋습니다. 대시보드가 별도의 안드로이드 앱이라면 AutoStart+가 재부팅 뒤에 열어 줍니다. 그 앱만 쓰게 잠가야 한다면 Fully Single App Kiosk 같은 키오스크 앱을 쓰세요."),
  ("전기가 돌아오면 앱이 태블릿을 켜 줄 수 있나요?", "아니요. 태블릿이 꺼져 있으면 어떤 앱도 실행되지 않습니다. 태블릿 자체 설정으로만 가능하고, 모든 모델에 있는 것은 아닙니다."),
  ("잠금을 풀어야만 대시보드가 열리는 이유는 무엇인가요?", "재부팅한 뒤 처음 잠금을 풀어야 안드로이드가 다른 앱을 여는 것을 허용합니다. 화면 잠금을 '없음'으로 두면 풀 필요가 없습니다."),
  ("대시보드 앱이 멈추면 AutoStart+가 다시 열어 주나요?", "아니요. 재부팅 뒤에만 엽니다. 늘 대시보드로 돌아와야 하는 태블릿이라면 키오스크 앱을 쓰세요.")])

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return 0
assert shape(EN) == shape(KO)
if __name__ == "__main__":
    for l, d in (("en", EN), ("ko", KO)): json.dump(d, open(f"{H}/{l}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({l: sum(len(json.dumps(v, ensure_ascii=False)) for v in d.values()) for l, d in (("en", EN), ("ko", KO))})
