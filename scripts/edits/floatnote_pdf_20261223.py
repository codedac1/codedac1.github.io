# -*- coding: utf-8 -*-
"""FloatNote+ 1.14.0 · Windows 1.0.59 — 메모를 PDF로 내보내기를 기능 줄에 덧붙임(Play 등록정보와 같은 날)."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); I18N = os.path.join(HERE, "..", "..", "i18n")
T = {
 "en": ". Export any note to PDF", "ko": ". 메모를 PDF로 내보내기", "ja": "。メモのPDF書き出し", "zh": "。可将便签导出为 PDF",
 "de": ". Notizen als PDF exportieren", "es": ". Exporta una nota a PDF", "fr": ". Export d’une note en PDF", "it": ". Esportazione di una nota in PDF",
 "pt": ". Exporte uma nota para PDF", "nl": ". Exporteer een notitie als PDF", "pl": ". Eksport notatki do PDF", "ru": ". Экспорт заметки в PDF",
 "uk": ". Експорт нотатки в PDF", "tr": ". Notu PDF olarak dışa aktarma", "id": ". Ekspor catatan ke PDF", "ms": ". Eksport nota ke PDF",
 "vi": ". Xuất ghi chú ra PDF", "th": " ส่งออกโน้ตเป็น PDF", "hi": "। नोट को PDF में एक्सपोर्ट करें", "ar": ". تصدير الملاحظة إلى PDF", "fil": ". I-export ang nota sa PDF",
}
assert len(T) == 21
for lang, s in T.items():
    p = os.path.join(I18N, lang + ".json")
    d = json.load(open(p, encoding="utf-8")); a = d["apps"]
    for slug, i in (("floatnote", 2), ("floatnotewin", 5)):
        f = a[slug]["features"]
        if "PDF" not in f[i]: f[i] = f[i].rstrip(" .。।") + s
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
    print(lang, a["floatnote"]["features"][2], "|", a["floatnotewin"]["features"][5][-60:])
