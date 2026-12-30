# -*- coding: utf-8 -*-
"""9개 앱 비교 글 13편 추가 + 기존 가이드 13편 수정(2026-12-30) — 21개 언어. 한 번만 반영.

    py -X utf8 scripts/edits/multi_ai_20261230.py [--dry]   → node scripts/gen_site.js
"""
import copy, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "multi_ai_20261230")]
from readfocus_ai_20261230_io import load, save
import prep
DRY = "--dry" in sys.argv; DAY = "2026-12-30"
LE = load(os.path.join(prep.I, "en.json"))[1]["guides"]
src = {l: {a: prep.J(f"{H}/{a}_ai_20261230/{l}.json") for a in prep.APPS} for l in ("en", "ko")}

def shape(o):
    if isinstance(o, dict): return {k: shape(v) for k, v in o.items()}
    if isinstance(o, list): return [shape(v) for v in o]
    return 0

def put(o, p, v):
    for k in p[:-1]: o = o[k]
    o[p[-1]] = v

# 한 표 안에서 다운로드 수 표기가 섞이지 않게
CNT = {
 "ar": {"1K+": "أكثر من 1000", "5K+": "أكثر من 5000", "1M+": "أكثر من مليون"},
 "hi": {"1K+": "1 हज़ार+", "5K+": "5 हज़ार+", "1M+": "10 लाख+"},
 "id": {"1K+": "1 rb+", "5K+": "5 rb+", "1M+": "1 jt+"},
 "it": {"5M+": "5 Mln+", "50M+": "50 Mln+", "100M+": "100 Mln+", "10B+": "10 Mrd+", "50K+": "50.000+", "500K+": "500.000+"},
 "ja": {"5M+": "500万以上", "50M+": "5000万以上", "100M+": "1億以上", "10B+": "100億以上", "50K+": "5万以上", "500K+": "50万以上"},
 "ms": {"1K+": "1 ribu+", "5K+": "5 ribu+", "1M+": "1 juta+"},
 "nl": {"1K+": "1.000+", "5K+": "5.000+", "50K+": "50.000+", "500K+": "500.000+", "5M+": "5 mln+", "50M+": "50 mln+", "100M+": "100 mln+", "10B+": "10 mld+"},
 "vi": {"5M+": "Hơn 5 triệu", "10M+": "Hơn 10 triệu", "50M+": "Hơn 50 triệu", "100M+": "Hơn 100 triệu", "10B+": "Hơn 10 tỷ", "10K+": "Hơn 10.000", "50K+": "Hơn 50.000", "100K+": "Hơn 100.000", "500K+": "Hơn 500.000"},
}

def build(l, LX):
    if l in src: return src[l]
    todo, auto = prep.plan(l, LE, LX); T = {}
    for a, d in prep.J(f"{prep.H}/todo_{l}.json").items():
        t = prep.J(f"{prep.H}/tr/{l}_{a}.json")
        assert set(t) == set(d), (l, a)
        for k, e in d.items(): T[e["en"]] = t[k].strip()
    out = copy.deepcopy(src["en"])
    for key, v, _ in todo: put(out, key, T[v])
    for key, v in auto.items(): put(out, key, v)
    for p, v in list(prep.walk(src["en"])):
        if v in CNT.get(l, {}): put(out, p, CNT[l][v])
    return out

# 앱의 실제 단추 이름으로: Rotate once → Rotate this app, Start → Get started
FIX = {
 "en": [("Rotate once turns", "Rotate this app turns"), ("tap Start", "tap Get started")],
 "ar": [("«تدوير مرة واحدة»", "«تدوير هذا التطبيق»")], "de": [("„Einmal drehen“", "„Diese App drehen“")],
 "es": [("«Girar una vez»", "«Girar esta app»")], "fil": [("“Ikot nang isang beses”", "“Iikot ang app na ito”")],
 "fr": [("« Pivoter une fois »", "« Pivoter cette appli »"), ("touchez Démarrer", "touchez « Commencer »")],
 "hi": [("“एक बार घुमाएँ”", "“यह ऐप घुमाएँ”")], "id": [("“Putar sekali”", "“Putar aplikasi ini”")],
 "it": [("«Ruota una volta»", "«Ruota questa app»")], "ms": [("Putar sekali memutar", "“Putar apl ini” memutar")],
 "nl": [("draait Eén keer draaien alleen", "draait ‘Deze app draaien’ alleen")],
 "pl": [("Obróć raz obraca", "„Obróć tę aplikację” obraca"), ("dotknij „Start”", "dotknij „Rozpocznij”"), ("dotknij Start", "dotknij „Rozpocznij”")],
 "pt": [("Girar uma vez gira", "“Girar este app” gira"), ("toque em Iniciar", "toque em “Começar”")],
 "ru": [("«Повернуть один раз»", "«Повернуть это приложение»")], "tr": [("“Bir kez döndür”", "“Bu uygulamayı döndür”")],
 "th": [("“หมุนครั้งเดียว”", "“หมุนแอปนี้”")],
 "uk": [("«Повернути один раз»", "«Повернути цей застосунок»")], "vi": [("“Xoay một lần”", "“Xoay ứng dụng này”")],
}
used = {}
def fix(l, o):
    if isinstance(o, dict): return {k: fix(l, v) for k, v in o.items()}
    if isinstance(o, list): return [fix(l, v) for v in o]
    for a, b in FIX.get(l, []):
        n = o.replace(a.replace(" ", "\u00a0") if a not in o else a, b)
        if n != o: used[l, a] = used.get((l, a), 0) + 1
        o = n
    return o

work = {}
want = shape(src["en"])
for l in ["en", "ko"] + prep.LANGS:
    p = os.path.join(prep.I, l + ".json"); raw, d = load(p); g = d["guides"]
    if DRY and l not in src and not all(os.path.exists(f"{prep.H}/tr/{l}_{a}.json") for a in prep.APPS): print("skip", l); continue
    x = {a: fix(l, v) for a, v in build(l, g).items()}; assert shape(x) == want, l
    for a in prep.APPS:
        for s, n in x[a]["new"].items():
            assert s not in g, (l, s); g[s] = n
        for s, e in x[a]["edit"].items():
            for k, v in e.items():
                old = {kk for i in g[s][k] if isinstance(i, dict) for kk in i} if isinstance(g[s][k], list) else set()
                new = {kk for i in v if isinstance(i, dict) for kk in i} if isinstance(v, list) else set()
                if old - new: print("lost keys", l, s, k, old - new)
                g[s][k] = v
            g[s]["updated"] = DAY
    work[l] = (p, raw, d)
if not DRY:
    assert len(work) == 21
    for p, raw, d in work.values(): save(p, raw, d)
print("unused fixes", [(l, a) for l in FIX for a, _ in FIX[l] if (l, a) not in used])
print("dry" if DRY else "updated", len(work))
