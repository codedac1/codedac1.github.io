# -*- coding: utf-8 -*-
"""안드로이드 읽기 자 가이드를 2.8.0 에 맞춤(세 모드·앱의 모드 이름·높이 20–300dp) — 21개 언어. 한 번만 반영.
    python scripts/edits/readfocus_android_guide_20261230.py   → node scripts/gen_site.js"""
import json, os, re
from readfocus_ai_20261230_io import load, save
H = os.path.dirname(os.path.abspath(__file__)); I = os.path.join(H, "..", "..", "i18n", "guides"); SRC = os.path.join(H, "readfocus_ai_20261230")
S, C = "reading-ruler-dyslexia-adhd-android", "compare-reading-ruler-apps-android"
# (모드 설명이 시작되는 말, 새 설명)
T = {
"en": ("Choose Line", "Highlight lights up the line you are reading, Mask dims everything except your reading zone, and Ruler covers only the lines below, like a paper ruler."),
"ko": ("줄 하이라이트를", "하이라이트는 읽는 줄을 밝혀 주고, 마스크는 읽는 영역만 남기고 나머지를 어둡게 하며, 읽기 자는 종이 자를 댄 것처럼 아랫줄만 가립니다."),
"ja": ("読んでいる行を明るく", "「ハイライト」は読んでいる行を明るく照らし、「マスク」は読む範囲以外を暗くし、「定規」は紙の定規を当てたように下の行だけを隠します。"),
"es": ("Elige «", "Resaltado ilumina la línea que lees, Máscara atenúa todo excepto tu zona de lectura y Regla tapa solo las líneas de abajo, como una regla de papel."),
"pt": ("Escolha “", "Destaque ilumina a linha que você está lendo, Máscara escurece tudo, exceto sua zona de leitura, e Régua cobre só as linhas de baixo, como uma régua de papel."),
"de": ("Wähle die", "„Hervorheben“ hebt die Zeile hervor, die du gerade liest, „Maske“ dunkelt alles außer deinem Lesebereich ab, und „Lineal“ verdeckt nur die Zeilen darunter, wie ein Papierlineal."),
"fr": ("Choisissez le", "Surlignage éclaire la ligne que vous lisez, Masque assombrit tout sauf votre zone de lecture et Règle ne cache que les lignes du dessous, comme une règle en papier."),
"id": ("Pilih Sorotan", "Sorotan menerangi baris yang sedang Anda baca, Masker meredupkan semuanya kecuali zona baca Anda, dan Penggaris hanya menutup baris di bawahnya, seperti penggaris kertas."),
"hi": ("जिस लाइन को", "“हाइलाइट” आपकी पढ़ी जा रही लाइन को रोशन करता है, “मास्क” पढ़ने के क्षेत्र को छोड़कर बाकी सब मंद करता है, और “रूलर” कागज़ के रूलर की तरह सिर्फ़ नीचे की लाइनें ढकता है।"),
"vi": ("Chọn Đánh", "Tô sáng làm sáng dòng bạn đang đọc, Mặt nạ làm tối mọi thứ trừ vùng đọc, còn Thước chỉ che các dòng bên dưới, giống như đặt một cây thước giấy."),
"zh": ("选择“行", "“高亮”照亮你正在读的那一行，“遮罩”把阅读区以外的部分变暗，“阅读尺”只遮住下面的几行，就像垫了一把纸尺。"),
"ru": ("Выберите «", "«Подсветка» выделяет читаемую строку, «Маска» затемняет всё, кроме зоны чтения, а «Линейка» закрывает только строки ниже, как бумажная линейка."),
"tr": ("Okuduğunuz satırı", "“Vurgulama” okuduğunuz satırı aydınlatır, “Maske” okuma bölgeniz dışındaki her şeyi karartır, “Cetvel” ise kâğıt cetvel gibi yalnızca alttaki satırları kapatır."),
"it": ("Scegli l'", "Evidenziazione illumina la riga che stai leggendo, Maschera attenua tutto tranne la tua zona di lettura e Righello copre solo le righe sotto, come un righello di carta."),
"pl": ("Wybierz „", "„Podświetlenie” rozjaśnia czytany wiersz, „Maska” przyciemnia wszystko poza strefą czytania, a „Linijka” zasłania tylko wiersze poniżej, jak papierowa linijka."),
"th": ("เลือก “", "“ไฮไลต์” ส่องบรรทัดที่คุณกำลังอ่าน “มาสก์” หรี่ทุกอย่างยกเว้นบริเวณที่อ่าน และ “ไม้บรรทัด” บังเฉพาะบรรทัดด้านล่าง เหมือนวางไม้บรรทัดกระดาษไว้"),
"fil": ("Piliin ang", "Pinaliliwanag ng Highlight ang linyang binabasa mo, pinadidilim ng Mask ang lahat maliban sa reading zone mo, at tinatakpan ng Ruler ang mga linya lang sa ibaba, parang rulerng papel."),
"ar": ("اختر «", "يضيء «تمييز» السطر الذي تقرؤه، ويعتّم «قناع» كل شيء عدا منطقة قراءتك، وتغطي «مسطرة» الأسطر التي تحته فقط، مثل مسطرة ورقية."),
"nl": ("Kies Regel", "Markering laat de regel die je leest oplichten, Masker dimt alles behalve je leeszone en Liniaal bedekt alleen de regels eronder, zoals een papieren liniaal."),
"uk": ("Виберіть «", "«Підсвічування» виділяє рядок, який ви читаєте, «Маска» затемнює все, крім зони читання, а «Лінійка» закриває лише рядки нижче, як паперова лінійка."),
"ms": ("Pilih Sorotan", "Sorotan menerangi baris yang sedang anda baca, Topeng memalapkan semuanya kecuali zon bacaan anda, dan Pembaris hanya menutup baris di bawahnya, seperti pembaris kertas."),
}
T["fil"] = (T["fil"][0], T["fil"][1].replace("rulerng papel", "papel na ruler"))
# 띠 이름을 앱 표기와 맞춤
N = {"zh": ("聚焦条", "专注条"), "nl": ("focusstrip", "focusstrook"), "id": ("strip fokus", "Pita Fokus"), "fr": ("bande de focalisation", "bande de focus"), "ru": ("фокус-полосу", "полосу фокуса"), "vi": ("dải tiêu điểm", "dải tập trung"), "it": ("striscia di messa a fuoco", "striscia di focus")}
langs = sorted(f[:-5] for f in os.listdir(I) if f.endswith(".json")); assert set(langs) == set(T)
out = []
for l in langs:
    p = os.path.join(I, l + ".json"); raw, d = load(p); g = d["guides"]; t = g[S]; s = t["sections"][1]
    a, b = T[l]; x = s["p"][0]; i = x.index(a); s["p"][0] = x[:i] + b
    if l in N: assert N[l][0] in s["p"][0], l; s["p"][0] = s["p"][0].replace(*N[l])
    n = g[C]["sections"][5]["steps"]; s["steps"][1], s["steps"][2] = n[1], n[2]
    assert len(re.findall(r"(?<!\d)50(?!\d)", s["steps"][3])) == 1, l
    s["steps"][3] = re.sub(r"(?<!\d)50(?!\d)", "20", s["steps"][3])
    t["sections"][2]["p"] = [load(os.path.join(SRC, l + ".json"))[1]["edit"]["reading-ruler-windows"]["get"]]
    t["updated"] = "2026-12-30"; out.append((p, raw, d, l, s, t["sections"][2]["p"][0]))
for p, raw, d, l, s, w in out:
    save(p, raw, d); print("##", l, s["p"][0], "|", s["steps"][3], "|", w)
