# -*- coding: utf-8 -*-
"""상황별 가이드 3편(2차) 추가(2026-12-30) - 21개 언어. 한 번만 반영.
    py -X utf8 scripts/edits/situations2_20261230.py [--dry]  -> node scripts/gen_site.js"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "situations2_20261230"); sys.path[:0] = [H, D]
from readfocus_ai_20261230_io import load, save
I = os.path.join(H, "..", "..", "i18n", "guides")
en = json.load(open(D + "/en.json", encoding="utf-8")); n = 0
for f in sorted(os.listdir(I)):
    l = f[:-5]; p = os.path.join(I, f)
    d = json.load(open(f"{D}/{l}.json" if l in ("en", "ko") else f"{D}/tr/{l}.json", encoding="utf-8"))
    r = load(p); g = r[1]["guides"]
    assert list(d) == list(en) and not set(d) & set(g), l
    g.update(d); n += 1
    if "--dry" not in sys.argv: save(p, r[0], r[1])
print("언어", n)
