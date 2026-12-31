# -*- coding: utf-8 -*-
"""ReadFocus+ 윈도우 '아랫줄 가리기'(읽기 자 모드) 글 추가(2027-01-01) - 21개 언어. 한 번만 반영.
    py -X utf8 scripts/edits/readfocus_ruler_20270101.py  -> node scripts/gen_site.js"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from readfocus_ai_20261230_io import load, save
T = os.path.join(H, "readfocus_ruler_20270101", "tr"); I = os.path.join(H, "..", "..", "i18n", "guides"); L = []
for f in sorted(os.listdir(I)):
    p = os.path.join(I, f); r = load(p); d = load(os.path.join(T, f))[1]
    assert len(d) == 1 and not set(d) & set(r[1]["guides"]), f
    r[1]["guides"].update(d); L.append((p, r))
for p, r in L: save(p, r[0], r[1])
print("언어", len(L))
