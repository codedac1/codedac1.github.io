# -*- coding: utf-8 -*-
"""앱 페이지 소개문 갱신(2026-12-02) — FloatWeb+(탭 삭제·PIP·영상만 보기·공유·창 고정), FloatNote+(접기 메뉴·읽기 전용),
FloatTimer+(시계·모서리 크기·접기 메뉴). 21개 언어.

원문: floatweb_page_20261202_en.json · note_timer_page_20261202_en.json, 번역: 같은 이름 폴더/<lang>.json

    python scripts/edits/app_pages_20261202.py   → node scripts/gen_site.js
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
I18N = os.path.join(HERE, "..", "..", "i18n")
LANGS = [f[:-5] for f in os.listdir(I18N) if f.endswith(".json")]


def src(name, lang):
    p = os.path.join(HERE, name + "_en.json") if lang == "en" else os.path.join(HERE, name, lang + ".json")
    return json.load(open(p, encoding="utf-8"))


n = 0
for lang in sorted(LANGS):
    p = os.path.join(I18N, lang + ".json")
    raw = open(p, encoding="utf-8").read()
    d = json.loads(raw)
    upd = {"floatweb": src("floatweb_page_20261202", lang)}
    upd.update(src("note_timer_page_20261202", lang))
    for app, vals in upd.items():
        cur = d["apps"][app]
        for k, v in vals.items():
            assert k in cur, (lang, app, k)
            if k == "features":
                assert len(v) == len(cur[k]) == 6, (lang, app)
            cur[k] = v
    indent = 2 if raw.startswith("{\n  ") else None
    out = json.dumps(d, ensure_ascii=False, indent=indent)
    if raw.endswith("\n"):
        out += "\n"
    open(p, "w", encoding="utf-8", newline="").write(out)
    n += 1
print("updated", n)
