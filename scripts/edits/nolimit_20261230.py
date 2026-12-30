# -*- coding: utf-8 -*-
"""가이드에서 우리 앱 무료판의 개수·범위 제한 문구 제거(2026-12-30) — 21개 언어. 한 번만 반영.
prep: todo_<lang>.json 생성 · dry/apply: 적용"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
from readfocus_ai_20261230_io import load, save
I = os.path.join(H, "..", "..", "i18n", "guides"); W = os.path.join(H, "nolimit_20261230")
S = "sections/"
# (글, 자리, [(영어 옛, 새)], [(한국어 옛, 새)])
R = [
("open-app-automatically-after-reboot-android", S+"2/p/0", [("The free version opens one app; Pro opens as many as you like.", "With Pro it opens as many apps as you like.")], [("무료판은 앱 하나를 열고, Pro는 원하는 만큼 엽니다.", "Pro에서는 앱을 원하는 만큼 엽니다.")]),
("floating-timer-over-other-apps-android", S+"2/p/0", [("The free version floats one at a time over other apps; Pro floats several at once.", "With Pro, several can float over other apps at once.")], [("다른 앱 위에 띄우는 것은 무료판에서 한 번에 하나이고, Pro에서는 여러 개를 동시에 띄울 수 있습니다.", "Pro에서는 다른 앱 위에 여러 개를 동시에 띄울 수 있습니다.")]),
("timer-always-on-top-windows", S+"2/p/0", [("The free version floats one card at a time; Pro floats several at once and adds repeating timers and custom alerts.", "Pro floats several cards at once and adds repeating timers and custom alerts.")], [("카드는 무료판에서 한 번에 하나를 띄우고, Pro에서는 여러 개를 동시에 띄우며", "Pro에서는 카드 여러 개를 동시에 띄우고")]),
("crypto-price-ticker-over-other-apps-android", S+"1/p/0", [("They are updated every 30 seconds in the free version and every 10 seconds in Pro.", "They are updated at regular intervals, every 10 seconds in Pro.")], [("무료판은 30초마다, Pro는 10초마다 갱신합니다.", "일정한 간격으로 갱신하며, Pro에서는 10초마다 갱신합니다.")]),
("crypto-price-ticker-over-other-apps-android", S+"1/p/1", [("The free version follows up to 5 items and has 1 price alert and the 1-day chart. Pro follows up to 10 items and adds unlimited alerts, 7-day and 30-day charts and no ads.", "You can set price alerts and open a chart for each item. Pro follows up to 10 items, with unlimited alerts, 7-day and 30-day charts and no ads.")], [("무료판은 5개까지 담을 수 있고 가격 알림 1개와 1일 차트를 쓸 수 있습니다. Pro는 10개까지 담을 수 있고 알림 무제한, 7일·30일 차트, 광고 없음이 더해집니다.", "가격 알림을 걸고 종목별 차트를 볼 수 있습니다. Pro에서는 10개까지 담을 수 있고, 알림은 무제한이며 7일·30일 차트를 볼 수 있고 광고가 없습니다.")]),
("crypto-price-ticker-over-other-apps-android", "faq/1/a", [("They are updated every 30 seconds in the free version and every 10 seconds in Pro, and are for information only.", "They are updated at regular intervals, every 10 seconds in Pro, and are for information only.")], [("무료판은 30초마다, Pro는 10초마다 갱신하며 참고용입니다.", "일정한 간격으로 갱신하고(Pro에서는 10초마다) 참고용입니다.")]),
("make-android-phone-louder", S+"2/p/0", [("The full range is part of Pro; the free version stops lower.", "The full range is part of Pro.")], [("전체 범위는 Pro에 들어 있고, 무료판의 최대치는 그보다 낮습니다.", "전체 범위는 Pro에 들어 있습니다.")]),
("crypto-price-ticker-on-top-windows", S+"1/p/0", [("and are updated every 30 seconds in the free version and every 10 seconds in Pro.", "and are updated at regular intervals, every 10 seconds in Pro.")], [("무료판은 30초마다, Pro는 10초마다 갱신합니다.", "일정한 간격으로 갱신하며, Pro에서는 10초마다 갱신합니다.")]),
("crypto-price-ticker-on-top-windows", S+"1/p/1", [("The free version follows up to 5 items and has 1 price alert and the 1-day chart. Pro follows up to 10 items and adds unlimited alerts and 7-day and 30-day charts.", "You can set price alerts and open a chart for each item. Pro follows up to 10 items, with unlimited alerts and 7-day and 30-day charts.")], [("무료판은 5개까지 담을 수 있고 가격 알림 1개와 1일 차트를 쓸 수 있습니다. Pro는 10개까지 담을 수 있고 알림 무제한과 7일·30일 차트가 더해집니다.", "가격 알림을 걸고 종목별 차트를 볼 수 있습니다. Pro에서는 10개까지 담을 수 있고, 알림은 무제한이며 7일·30일 차트를 볼 수 있습니다.")]),
("floating-stopwatch-windows", "faq/2/a", [("The free version floats one at a time while the others keep running; Pro floats several at once.", "They all keep running, and Pro floats several at once.")], [("무료판은 한 번에 하나를 띄우고 나머지는 계속 돌아가며, Pro에서는 여러 개를 동시에 띄울 수 있습니다.", "모두 계속 돌아가고, Pro에서는 여러 개를 동시에 띄울 수 있습니다.")]),
("force-screen-rotation-per-app-android", S+"2/p/0", [("The free version includes one app rule; Pro has no limit.", "With Pro you can make as many app rules as you like.")], [("무료판에는 앱별 규칙 1개가 들어 있고, Pro에는 개수 제한이 없습니다.", "Pro에서는 앱별 규칙을 원하는 만큼 만들 수 있습니다.")]),
("floating-browser-over-other-apps-android", S+"5/p/1", [("With Pro you can also open several sites in separate windows; the free version keeps one window open.", "With Pro you can also open several sites in separate windows.")], [(" 무료판은 창을 1개까지 엽니다.", "")]),
("teleprompter-over-camera-app-android", S+"4/p/0", [("Recordings in the free version carry a watermark. Pro removes it, can put captions in the video and saves a caption file (.srt).", "Pro removes the watermark from recordings, can put captions in the video and saves a caption file (.srt).")], [("무료판으로 녹화한 영상에는 워터마크가 들어갑니다. Pro에서는 워터마크가 없고,", "Pro에서는 녹화 영상에 워터마크가 없고,")]),
("sticky-notes-sync-android-windows", S+"3/p/0", [("The free version floats one note at a time, and the Android app shows ads. Sync on the phone is a Pro feature.", "The Android app shows ads, which Pro removes. Floating several notes at once and sync on the phone are Pro features.")], [("무료판은 메모를 한 번에 하나만 띄울 수 있고, 안드로이드 앱에는 광고가 나옵니다. 폰에서 동기화를 쓰려면 Pro가 필요합니다.", "안드로이드 앱에는 광고가 나오고, Pro에서는 없어집니다. 메모 여러 개를 동시에 띄우기와 폰 동기화는 Pro 기능입니다.")]),
("compare-floating-notes-apps-android", S+"1/table/rows/3/3", [("1", "Several in Pro")], [("1개", "Pro는 여러 개")]),
("compare-floating-notes-apps-android", S+"3/p/0", [("The free version shows ads, floats one note at a time and keeps one reminder. Attaching images and syncing are Pro features.", "The free version shows ads. Floating several notes at once, setting several reminders, attaching images and syncing are Pro features.")], [("무료판에는 광고가 나오고, 메모는 한 번에 하나만 띄울 수 있으며 알림도 하나까지입니다. 이미지 첨부와 동기화는 Pro 기능입니다.", "무료판에는 광고가 나옵니다. 메모 여러 개를 동시에 띄우기, 알림 여러 개, 이미지 첨부, 동기화는 Pro 기능입니다.")]),
("compare-clipboard-managers-android", S+"1/table/rows/3/3", [("Yes; the floating panel and widget show the latest 16 clips", "Yes")], [("가능, 떠 있는 패널과 위젯은 최근 16개까지", "가능")]),
("compare-clipboard-managers-android", S+"3/p/0", [(" Its floating panel and widget show only the latest 16 clips; the full history is in the app. PC sync, PDF export and Google Drive backup are Pro features.", " The full history in the floating panel and widget, PC sync, PDF export and Google Drive backup are Pro features.")], [("무료판의 떠 있는 패널과 위젯에는 최근 16개만 나오고, 전체 기록은 앱에서 봅니다. PC 동기화, PDF 저장, 구글 드라이브 백업은 Pro 기능입니다.", "떠 있는 패널과 위젯에서 전체 기록 보기, PC 동기화, PDF 저장, 구글 드라이브 백업은 Pro 기능입니다.")]),
("compare-floating-timer-apps-android", "intro", [("Its free version floats one panel at a time.", "Floating several panels at once is part of Pro.")], [("FloatTimer+ 무료판은 한 번에 하나만 띄웁니다.", "여러 개를 동시에 띄우는 것은 Pro 기능입니다.")]),
("compare-floating-timer-apps-android", S+"1/table/rows/5/3", [("One; several in Pro", "Several in Pro")], [("1개, Pro는 여러 개", "Pro는 여러 개")]),
("compare-floating-timer-apps-android", S+"3/p/0", [("The free version floats only one panel at a time. You can still create and run as many timers as you like; the others keep counting in the app. Full-screen alerts, your own alert sound and automatic repeat are Pro features.", "Floating several panels at once, full-screen alerts, your own alert sound and automatic repeat are Pro features. You can create and run as many timers as you like in the app.")], [("무료판은 패널을 한 번에 하나만 띄웁니다. 타이머는 원하는 만큼 만들어 돌릴 수 있고, 나머지는 앱 안에서 계속 시간을 잽니다. 전체 화면 알림, 내 알림음, 자동 반복은 Pro 기능입니다.", "패널 여러 개를 동시에 띄우기, 전체 화면 알림, 내 알림음, 자동 반복은 Pro 기능입니다. 앱 안에서는 타이머를 원하는 만큼 만들어 돌릴 수 있습니다.")]),
("compare-floating-timer-apps-android", "faq/1/a", [("FloatTimer+ floats several with Pro; in the free version one is on screen while the others keep running in the app.", "FloatTimer+ floats several at once with Pro.")], [("FloatTimer+는 Pro에서 여러 개를 띄우고, 무료판에서는 하나가 화면에 보이는 동안 나머지는 앱 안에서 계속 돌아갑니다.", "FloatTimer+는 Pro에서 여러 개를 동시에 띄웁니다.")]),
("compare-always-on-top-timers-windows", "intro", [("Its free version floats one card at a time.", "Floating several cards at once is part of Pro.")], [("FloatTimer+ 무료판은 카드를 한 번에 하나만 띄웁니다.", "카드 여러 개를 동시에 띄우는 것은 Pro 기능입니다.")]),
("compare-always-on-top-timers-windows", S+"1/table/rows/0/2", [("One; several in Pro", "Several in Pro")], [("1개, Pro는 여러 개", "Pro는 여러 개")]),
("compare-always-on-top-timers-windows", S+"4/p/0", [("The free version floats only one card at a time, while Hourglass shows several for free. You can still create and run as many timers as you like in the app. Automatic repeat, full-screen alerts and your own alert sound are Pro features.", "Floating several cards at once needs Pro, while Hourglass shows several for free. You can create and run as many timers as you like in the app. Automatic repeat, full-screen alerts and your own alert sound are also Pro features.")], [("무료판은 카드를 한 번에 하나만 띄웁니다. Hourglass는 여러 개를 무료로 보여 줍니다.", "카드 여러 개를 동시에 띄우려면 Pro가 필요합니다. Hourglass는 여러 개를 무료로 보여 줍니다."), ("자동 반복, 전체 화면 알림, 내 알림음은 Pro 기능입니다.", "자동 반복, 전체 화면 알림, 내 알림음도 Pro 기능입니다.")]),
("compare-crypto-ticker-apps-android", S+"3/p/0", [("Prices are checked at intervals, every 30 seconds in the free version and every 10 seconds in Pro, so", "Prices are checked at intervals, every 10 seconds in Pro, so"), ("It follows up to 5 items in the free version and up to 10 in Pro. The free version has 1 price alert and shows ads.", "Pro follows up to 10 items and has unlimited price alerts. The free version shows ads.")], [("시세는 무료판에서 30초마다, Pro에서 10초마다 갱신하므로", "시세는 일정한 간격으로(Pro에서는 10초마다) 갱신하므로"), ("무료판은 5개까지, Pro는 10개까지 담을 수 있습니다. 무료판은 가격 알림이 1개이고 광고가 있습니다.", "Pro에서는 10개까지 담을 수 있고 가격 알림은 무제한입니다. 무료판에는 광고가 있습니다.")]),
("compare-crypto-tickers-windows", S+"3/p/0", [("Prices are checked every 30 seconds in the free version and every 10 seconds in Pro. It follows up to 5 items in the free version and up to 10 in Pro, and the free version has 1 price alert and the 1-day chart.", "Prices are checked at intervals, every 10 seconds in Pro. Pro follows up to 10 items, with unlimited price alerts and 7-day and 30-day charts.")], [("시세는 무료판에서 30초마다, Pro에서 10초마다 갱신합니다. 무료판은 5개까지, Pro는 10개까지 담을 수 있고, 무료판은 가격 알림이 1개이며 차트는 1일만 볼 수 있습니다.", "시세는 일정한 간격으로 갱신하며, Pro에서는 10초마다 갱신합니다. Pro에서는 10개까지 담을 수 있고, 가격 알림은 무제한이며 7일·30일 차트를 볼 수 있습니다.")]),
("compare-floating-browsers-android", S+"1/table/rows/4/2", [("One window in the free version, more with Pro", "Yes, with Pro")], [("무료판은 창 1개, Pro는 여러 개", "Pro는 여러 개")]),
("compare-floating-browsers-android", S+"3/p/0", [("The free version keeps one floating window open and saves up to 5 sites.", "Keeping several windows open at once is part of Pro.")], [("무료판은 떠 있는 창을 1개까지 열고 사이트를 5개까지 저장합니다.", "창 여러 개를 동시에 여는 것은 Pro 기능입니다.")]),
("compare-always-on-top-browsers-windows", S+"3/p/0", [("The free version keeps one window open and saves up to 5 sites.", "Keeping several windows open at once is part of Pro.")], [("무료판은 창을 1개까지 열고 사이트를 5개까지 저장합니다.", "창 여러 개를 동시에 여는 것은 Pro 기능입니다.")]),
("compare-autostart-apps-android", S+"1/table/rows/5/5", [("Free version for 1 app, and a paid Pro", "Free version, and a paid Pro")], [("무료판은 앱 1개, 유료 Pro", "무료판과 유료 Pro")]),
("compare-autostart-apps-android", S+"3/p/0", [("The free version opens one app after a restart, while AutoStart App Manager and Boot Apps open several for free. Launch delay and the launch banner need Pro.", "Opening several apps after a restart needs Pro, while AutoStart App Manager and Boot Apps open several for free. Launch delay and the launch banner are also part of Pro.")], [("무료판은 재부팅 후 앱 하나만 엽니다. AutoStart App Manager와 Boot Apps는 여러 개를 무료로 엽니다. 열기 전 대기와 실행 배너는 Pro가 필요합니다.", "재부팅 후 앱을 여러 개 열려면 Pro가 필요합니다. AutoStart App Manager와 Boot Apps는 여러 개를 무료로 엽니다. 열기 전 대기와 실행 배너도 Pro 기능입니다.")]),
("compare-screen-rotation-apps-android", S+"1/table/rows/5/4", [("Free version with ads and 1 app rule, and a paid Pro", "Free version with ads, and a paid Pro")], [("광고와 앱별 규칙 1개가 있는 무료판, 유료 Pro", "광고가 있는 무료판, 유료 Pro")]),
("compare-screen-rotation-apps-android", S+"3/p/0", [("The free version has one app rule. More rules, category rules,", "Rules for several apps, category rules,")], [("무료판의 앱별 규칙은 1개입니다. 더 많은 규칙, 카테고리 규칙,", "여러 앱에 규칙 만들기, 카테고리 규칙,")]),
("compare-screen-rotation-apps-android", "faq/2/a", [("Rotate+ is free for one app rule and needs Pro for more.", "Rotate+ needs Pro for rules on several apps.")], [("Rotate+는 앱별 규칙 1개까지 무료이고, 더 만들려면 Pro가 필요합니다.", "Rotate+에서 여러 앱에 규칙을 만들려면 Pro가 필요합니다.")]),
("compare-teleprompter-apps-android", S+"4/p/0", [("Videos recorded in the free version carry a watermark.", "Removing the watermark from recorded videos is also part of Pro.")], [("무료판으로 녹화한 영상에는 워터마크가 들어갑니다.", "녹화 영상의 워터마크를 없애는 것도 Pro 기능입니다.")]),
]
LANGS = sorted(f[:-5] for f in os.listdir(I) if f.endswith(".json"))
def at(o, p):
    ks = [int(k) if k.isdigit() else k for k in p.split("/")]
    for k in ks[:-1]: o = o[k]
    return o, ks[-1]
def new(t, rs, tag):
    for a, b in rs:
        assert t.count(a) == 1 and (len(a) > 3 or t == a), (tag, a); t = t.replace(a, b)
    return t
if __name__ == "__main__":
    mode = sys.argv[1]; P = {l: os.path.join(I, l + ".json") for l in LANGS}; D = {l: load(P[l]) for l in LANGS}
    EN = []
    for n, (s, p, en, ko) in enumerate(R):
        o, k = at(D["en"][1]["guides"][s], p); EN.append((o[k], new(o[k], en, (s, p))))
    if mode == "prep":
        for l in LANGS:
            if l in ("en", "ko"): continue
            t = {}
            for n, (s, p, *_) in enumerate(R):
                o, k = at(D[l][1]["guides"][s], p); t[f"{n:02d}"] = {"old_en": EN[n][0], "new_en": EN[n][1], "old_tr": o[k]}
            json.dump(t, open(os.path.join(W, f"todo_{l}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(len(R)); sys.exit()
    for l in LANGS:
        T = None if l in ("en", "ko") else json.load(open(os.path.join(W, "tr", l + ".json"), encoding="utf-8"))
        assert T is None or len(T) == len(R), l
        for n, (s, p, en, ko) in enumerate(R):
            g = D[l][1]["guides"][s]; o, k = at(g, p)
            v = EN[n][1] if l == "en" else new(o[k], ko, (s, p)) if l == "ko" else T[f"{n:02d}"].strip()
            assert v and v != o[k], (l, n); o[k] = v; g["updated"] = "2026-12-30"
    if mode == "apply":
        for l in LANGS: save(P[l], *D[l])
    print(mode, len(LANGS), len(R))
