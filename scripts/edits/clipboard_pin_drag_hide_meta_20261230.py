# -*- coding: utf-8 -*-
"""Clipboard+ 10.24.5 · Windows 1.0.55 — 압정 끌어 순서 바꾸기, 복사 시각·글자 수 숨기기를 정리 기능 줄에 덧붙임."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); I18N = os.path.join(HERE, "..", "..", "i18n")
T = {
 "en": " — drag pinned items by their pin to reorder them, and hide the copy time and character count if you like",
 "ko": " — 고정한 항목은 압정을 끌어 순서 바꾸기, 목록의 복사 시각과 글자 수는 설정에서 숨기기",
 "ja": "。固定した項目はピンをドラッグして並べ替え、一覧のコピー時刻と文字数は設定で非表示に",
 "zh": "；拖动图钉即可调整已置顶项目的顺序，还可在设置中隐藏列表里的复制时间和字数",
 "de": " – angeheftete Einträge an der Pinnnadel ziehen und neu ordnen, Kopierzeit und Zeichenanzahl auf Wunsch ausblenden",
 "es": "; arrastra los elementos fijados por su chincheta para reordenarlos y oculta, si quieres, la hora de copia y el número de caracteres",
 "fr": " ; faites glisser les éléments épinglés par leur punaise pour les réorganiser, et masquez si vous le souhaitez l’heure de copie et le nombre de caractères",
 "it": "; trascina gli elementi fissati dalla puntina per riordinarli e, se vuoi, nascondi ora di copia e numero di caratteri",
 "pt": " — arraste os itens fixados pelo alfinete para reordená-los e, se quiser, oculte o horário da cópia e o número de caracteres",
 "nl": " – versleep vastgemaakte items aan hun punaise om ze te ordenen en verberg desgewenst kopieertijd en aantal tekens",
 "pl": " – przeciągaj przypięte pozycje za pinezkę, aby zmienić ich kolejność, i w razie potrzeby ukryj czas skopiowania i liczbę znaków",
 "ru": " — закреплённые позиции можно менять местами, перетаскивая за булавку, а время копирования и число символов — скрыть в настройках",
 "uk": " — закріплені позиції можна впорядковувати, перетягуючи за шпильку, а час копіювання та кількість символів — приховати в налаштуваннях",
 "tr": " — sabitlenen öğeleri raptiyesinden sürükleyerek yeniden sıralayın, isterseniz kopyalama saatini ve karakter sayısını gizleyin",
 "id": " — seret item yang disematkan lewat ikon pinnya untuk mengubah urutan, dan sembunyikan waktu penyalinan serta jumlah karakter bila perlu",
 "ms": " — seret item yang dipin melalui ikon pinnya untuk menyusun semula, dan sembunyikan masa salinan serta bilangan aksara jika mahu",
 "vi": " — kéo biểu tượng ghim để sắp xếp lại các mục đã ghim, và có thể ẩn thời gian sao chép cùng số ký tự",
 "th": " — ลากหมุดของรายการที่ปักหมุดไว้เพื่อจัดลำดับใหม่ และซ่อนเวลาที่คัดลอกกับจำนวนตัวอักษรได้จากการตั้งค่า",
 "hi": " — पिन किए गए आइटम को पिन से खींचकर क्रम बदलें, और चाहें तो कॉपी का समय और अक्षरों की संख्या छिपाएँ",
 "ar": "، مع سحب العناصر المثبّتة من الدبوس لإعادة ترتيبها، وإمكانية إخفاء وقت النسخ وعدد الأحرف من الإعدادات",
 "fil": " — i-drag ang mga naka-pin na item sa kanilang pin para ayusin ang pagkakasunod-sunod, at itago ang oras ng pagkopya at bilang ng karakter kung gusto mo",
}
assert len(T) == 21
for lang, s in T.items():
    p = os.path.join(I18N, lang + ".json")
    d = json.load(open(p, encoding="utf-8"))
    for slug, i in (("clipboard", 2), ("clipboardwin", 3)):
        f = d["apps"][slug]["features"]
        if not f[i].endswith(s): f[i] += s
    open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("21개 언어 갱신")
