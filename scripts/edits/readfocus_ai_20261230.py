# -*- coding: utf-8 -*-
"""ReadFocus+ 비교 글 2편 추가 + 윈도우 읽기 자 가이드 수정(2026-12-30) — 21개 언어. 한 번만 반영.

    python scripts/edits/readfocus_ai_20261230.py   → node scripts/gen_site.js
"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "readfocus_ai_20261230"); I = os.path.join(H, "..", "..", "i18n", "guides")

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

S = "reading-ruler-windows"
langs = sorted(f[:-5] for f in os.listdir(I) if f.endswith(".json"))
assert len(langs) == 21
data = {l: load(os.path.join(SRC, l + ".json"))[1] for l in langs}
for l in langs:
    x = data[l]; p = os.path.join(I, l + ".json"); raw, d = load(p); g = d["guides"]
    assert not set(x["new"]) & set(g), l
    w = x["edit"][S]; t = g[S]
    t["updated"], t["desc"] = "2026-12-30", w["desc"]
    assert len(t["sections"]) == 3 and len(t["sections"][1]["steps"]) == 4, l
    t["sections"][0] = w["option1"]; t["sections"][1]["steps"] = w["steps"]; t["sections"][2]["p"] = [w["get"]]
    t["faq"][0]["a"] = w["faq0"]
    g.update(x["new"]); save(p, raw, d)
print("updated", len(langs))
