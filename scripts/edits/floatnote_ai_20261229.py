# -*- coding: utf-8 -*-
"""FloatNote+ 비교 글 2편 추가 + 기존 가이드 2편·앱 페이지 2곳 보강(2026-12-29) — 21개 언어. 한 번만 반영.

    python scripts/edits/floatnote_ai_20261229.py   → node scripts/gen_site.js
"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "floatnote_ai_20261229"); I = os.path.join(H, "..", "..", "i18n")

def load(p):
    raw = open(p, encoding="utf-8", newline="").read()
    return raw, json.loads(raw)

def save(p, raw, d):
    nl = "\r\n" if "\r\n" in raw else "\n"
    second = raw.replace("\r\n", "\n").split("\n")[1] if "\n" in raw else ""
    ind = len(second) - len(second.lstrip(" ")) or None
    out = json.dumps(d, ensure_ascii=False, indent=ind)
    if raw.endswith("\n"): out += "\n"
    open(p, "w", encoding="utf-8", newline="").write(out.replace("\n", nl))

langs = sorted(f[:-5] for f in os.listdir(os.path.join(I, "guides")) if f.endswith(".json"))
assert len(langs) == 21
data = {l: load(os.path.join(SRC, l + ".json"))[1] for l in langs}
for l in langs:
    x = data[l]; p = os.path.join(I, "guides", l + ".json"); raw, d = load(p); g = d["guides"]
    assert not set(x["new"]) & set(g), l
    w = x["patch"]["guide:sticky-notes-always-on-top-windows"]; t = g["sticky-notes-always-on-top-windows"]
    t["updated"], t["desc"], t["intro"] = w["updated"], w["desc"], w["intro"]
    t["sections"].append(w["section_first"]); t["faq"][0] = w["faq0"]   # 기존 '방법 1·2' 번호가 있어 뒤에 붙인다
    w = x["patch"]["guide:floating-notes-over-other-apps-android"]; t = g["floating-notes-over-other-apps-android"]
    t["updated"], t["intro"] = w["updated"], w["intro"]
    g.update(x["new"]); save(p, raw, d)
    p = os.path.join(I, l + ".json"); raw, d = load(p); a = d["apps"]
    a["floatnotewin"]["desc"] = x["patch"]["app:floatnotewin"]["desc"]
    a["floatnote"]["faq"].append(x["patch"]["app:floatnote"]["faq_add"]); save(p, raw, d)
print("updated", len(langs))
