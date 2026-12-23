# -*- coding: utf-8 -*-
"""Clipboard+ 10.24.4 · Windows 1.0.54 — 패널 제목으로 그룹 보기, 검색 강조를 기능 줄에 덧붙임(Play 등록정보와 같은 날)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); I18N = os.path.join(HERE, "..", "..", "i18n")
# 언어: (패널 줄 뒤, 검색 줄 뒤 — 안드로이드·윈도우 공통)
T = {
 "en": (" — tap its title to show just one group", " — matching words are highlighted"),
 "ko": (" — 제목을 누르면 그룹 하나만 골라 보기", " — 일치하는 글자는 강조 표시"),
 "ja": ("。タイトルをタップすれば1つのグループだけを表示", "。一致した語句はハイライト表示"),
 "zh": ("，点按标题即可只显示一个分组", "，匹配的文字会高亮显示"),
 "de": (" – Tippen auf den Titel zeigt nur eine Gruppe", " – Treffer werden hervorgehoben"),
 "es": (": toca el título para ver solo un grupo", "; las coincidencias aparecen resaltadas"),
 "fr": (" ; touchez son titre pour n’afficher qu’un seul groupe", " ; les mots trouvés sont surlignés"),
 "it": (": tocca il titolo per vedere un solo gruppo", "; le parole trovate sono evidenziate"),
 "pt": (" — toque no título para ver só um grupo", " — as palavras encontradas ficam destacadas"),
 "nl": (" – tik op de titel om maar één groep te tonen", " – treffers worden gemarkeerd"),
 "pl": (" – dotknij tytułu, aby pokazać tylko jedną grupę", " – pasujące słowa są wyróżnione"),
 "ru": (" — нажмите на заголовок, чтобы показать только одну группу", " — совпадения выделяются"),
 "uk": (" — торкніться заголовка, щоб показати лише одну групу", " — збіги виділяються"),
 "tr": (" — yalnızca bir grubu göstermek için başlığa dokunun", " — eşleşen kelimeler vurgulanır"),
 "id": (" — ketuk judulnya untuk menampilkan satu grup saja", " — kata yang cocok disorot"),
 "ms": (" — ketik tajuknya untuk memaparkan satu kumpulan sahaja", " — perkataan sepadan diserlahkan"),
 "vi": (" — chạm vào tiêu đề để chỉ hiện một nhóm", " — từ khớp được làm nổi bật"),
 "th": (" — แตะที่ชื่อเพื่อแสดงเฉพาะกลุ่มเดียว", " — คำที่ตรงกันจะถูกไฮไลต์"),
 "hi": (" — सिर्फ़ एक समूह देखने के लिए शीर्षक पर टैप करें", " — मिलते शब्द हाइलाइट होते हैं"),
 "ar": ("، واضغط على العنوان لعرض مجموعة واحدة فقط", "، مع تمييز الكلمات المطابقة"),
 "fil": (" — i-tap ang pamagat para isang grupo lang ang ipakita", " — naka-highlight ang mga tugmang salita"),
}
assert len(T) == 21
for lang, (panel, search) in T.items():
    p = os.path.join(I18N, lang + ".json")
    d = json.load(open(p, encoding="utf-8")); a = d["apps"]
    for slug, i, s in (("clipboard", 1, panel), ("clipboard", 3, search), ("clipboardwin", 2, search)):
        f = a[slug]["features"]
        if not f[i].endswith(s): f[i] += s
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("21개 언어 갱신")
