# -*- coding: utf-8 -*-
"""ReadFocus+ 윈도우 새 글 2편(Edge 줄 포커스 대안·긴 PDF) + 기존 글 2편에 데스크톱 Word 줄 포커스 반영(2027-01-01) - 21개 언어. 한 번만 반영.
    py -X utf8 scripts/edits/readfocus_edge_pdf_20270101.py [--dry]  -> node scripts/gen_site.js"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from readfocus_ai_20261230_io import load, save
T = os.path.join(H, "readfocus_edge_pdf_20270101", "tr"); I = os.path.join(H, "..", "..", "i18n", "guides"); n = 0
for f in sorted(os.listdir(I)):
    p = os.path.join(I, f); r = load(p); g = r[1]["guides"]; d = load(os.path.join(T, f))[1]; e = d.pop("edit")
    assert len(d) == 2 and len(e) == 6 and not set(d) & set(g), f
    for k, v in e.items():
        *a, z = k.split("/"); x = g
        for s in a: x = x[int(s)] if isinstance(x, list) else x[s]
        z = int(z) if isinstance(x, list) else z
        assert isinstance(x[z], str) and v.strip(), (f, k)
        x[z] = v; g[a[0] if a else k]["updated"] = "2027-01-01"
    g.update(d); n += 1
    if "--dry" not in sys.argv: save(p, r[0], r[1])
print("언어", n)
