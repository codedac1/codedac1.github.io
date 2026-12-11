# -*- coding: utf-8 -*-
"""PhotoCleaner+ 12-16 출시(안드로이드 1.4.3 · 윈도우 1.0.11) 사이트 문구 — apps.photocleaner·apps.photocleanerwin, 21개 언어
(2026-12-11 사용자 승인 문안, 미반영 초안).

왜: 두 앱에 펜(굵기 3단계)·가림 방식 단색(기본)/모자이크/흐림(글자를 읽을 수 없는 강도)이 생겨 "흐림·모자이크가 아니다" 문구가 사실과 달라진다.
바꾸는 곳(바뀌는 문장·항목만):
  photocleaner     long  둘째 문장 "(not a blur or mosaic, so covered areas can't be recovered)" → 기본은 단색 + 승인 문안 두 문장
                   features[0] "Solid opaque mask that can't be recovered (not a blur or mosaic)" → "Solid opaque masks by default, plus pixelate and blur styles"
                   features[1] 그리기 줄에 펜(굵기 3단계)
                   faq[0].a    "No. Masking uses one style only…" → "By default, no. …" + 승인 문안 (질문은 그대로)
  photocleanerwin  long  내보내기 문장 "— not a blur —" → 기본은 단색 + 승인 문안
                   features[1] 검토 줄에 펜(굵기 3단계)
                   features[3] "Solid, opaque masks — not a blur — …" → 기본 단색 + 모자이크·흐림
  기능은 사이트 틀대로 6개 유지(모든 앱 6개, README) — 승인 기능 줄 둘(가림 방식·펜)은 새 항목 대신 기존 항목에 합쳤다.
  양쪽 Pro("PHONE & PC")는 넣지 않는다 — MS Store 목록 전용 지시. 안드로이드 페이지에 Windows 구매 권유 없음.
  가이드 hide-personal-info-in-screenshots 는 그대로 — "약한 흐림은 읽힐 수 있다·단색이 안전" 은 일반 조언이고 앱 기본값(단색)·
  앱 안내(style_hint "글자·번호는 단색이 가장 안전")와 맞는다.
  desc·tagline 은 그대로라 하우스 광고 카탈로그(build_housead.py)는 다시 만들 필요 없다.
안전장치: 바꾸기 전 값이 photocleaner_1216_old.json(12-11 스냅숏)과 글자 하나까지 같을 때만 바꾼다. JSON 은 읽은 그대로 다시 쓴
  결과가 원본과 같은지(왕복) 먼저 확인한다(들여쓰기 2·CRLF 유지).

    python scripts/edits/photocleaner_1216.py           # 미리 보기(기본): 바뀌는 값 전/후, 쓰기 없음
    python scripts/edits/photocleaner_1216.py --apply   # i18n/<lang>.json 21개 기록 → 그다음 사이트 평소 흐름:
                                                        #   node scripts/gen_site.js  (페이지·sitemap·llms-full.txt·page_lastmod.json 재생성)
                                                        #   → 눈으로 확인 → 커밋·push 는 출시 날 사용자 확인 뒤
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
SITE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = "ar de en es fil fr hi id it ja ko ms nl pl pt ru th tr uk vi zh".split()
OLD = json.load(open(os.path.join(HERE, "photocleaner_1216_old.json"), encoding="utf-8"))

# photocleaner long 둘째 문장 → 새 문장들
A_LONG = {
 "en": "It covers sensitive areas with a solid, opaque mask by default and exports a clean copy. Solid masks leave nothing underneath to recover. Pixelate and blur styles are also available, set strong enough that text can't be read.",
 "ar": "يغطّي المناطق الحساسة افتراضيًا بقناع صلب معتم ويصدّر نسخة نظيفة. لا يترك القناع الصلب تحته شيئًا يمكن استرجاعه. وتتوفر أيضًا أنماط الفسيفساء والتمويه، مضبوطة بقوة كافية بحيث لا يمكن قراءة النص.",
 "de": "Es überdeckt sensible Bereiche standardmäßig mit einer deckenden, undurchsichtigen Maske und exportiert eine saubere Kopie. Eine deckende Maske lässt nichts übrig, was sich wiederherstellen ließe. Verpixeln und Unschärfe gibt es ebenfalls – so stark eingestellt, dass sich Text nicht lesen lässt.",
 "es": "Cubre las zonas sensibles con una máscara sólida y opaca de forma predeterminada y exporta una copia limpia. Una máscara sólida no deja debajo nada que se pueda recuperar. También hay estilos pixelado y desenfoque, ajustados con la fuerza suficiente para que el texto no se pueda leer.",
 "fil": "Bilang default, tinatakpan nito ang mga sensitibong bahagi ng isang solido at opaque na mask at nag-e-export ng malinis na kopya. Walang naiiwang puwedeng mabawi sa ilalim ng solidong mask. Mayroon ding mosaic at blur na istilo, nakatakda nang sapat na malakas para hindi mabasa ang teksto.",
 "fr": "Par défaut, il recouvre les zones sensibles d'un cache opaque et uni et exporte une copie propre. Un cache uni ne laisse rien de récupérable dessous. Des styles pixellisé et flou sont aussi proposés, réglés assez fort pour que le texte soit illisible.",
 "hi": "यह डिफ़ॉल्ट रूप से संवेदनशील हिस्सों को एक ठोस, अपारदर्शी मास्क से ढकता है और एक साफ़ कॉपी एक्सपोर्ट करता है। ठोस मास्क के नीचे ऐसा कुछ नहीं बचता जिसे वापस पाया जा सके। पिक्सेलेट और धुंधला तरीके भी हैं, जो इतने तेज़ रखे गए हैं कि टेक्स्ट पढ़ा न जा सके।",
 "id": "Secara bawaan, aplikasi menutup area sensitif dengan masker padat yang tidak tembus pandang dan mengekspor salinan yang bersih. Masker padat tidak menyisakan apa pun di bawahnya untuk dipulihkan. Tersedia juga gaya mosaik dan buram, diatur cukup kuat sehingga teks tidak bisa dibaca.",
 "it": "Per impostazione predefinita copre le aree sensibili con una maschera piena e opaca ed esporta una copia pulita. Una maschera piena non lascia sotto nulla da recuperare. Sono disponibili anche gli stili pixelato e sfocato, impostati abbastanza forti da rendere il testo illeggibile.",
 "ja": "標準では機密部分を不透明な単色マスクで覆い、きれいな複製として書き出します。単色マスクは、下に復元できるものを残しません。モザイク・ぼかしの隠し方もあり、文字が読めないほど強く設定されています。",
 "ko": "기본은 민감한 부분을 불투명한 단색으로 덮어 깨끗한 사본으로 내보냅니다. 단색 마스크는 아래에 복구할 것을 남기지 않습니다. 모자이크·흐림 방식도 있으며, 글자를 읽을 수 없을 만큼 강하게 설정되어 있습니다.",
 "ms": "Secara lalai, ia menutup kawasan sensitif dengan topeng padat yang legap dan mengeksport salinan yang bersih. Topeng padat tidak meninggalkan apa-apa di bawahnya untuk dipulihkan. Gaya mozek dan kabur juga tersedia, ditetapkan cukup kuat sehingga teks tidak dapat dibaca.",
 "nl": "Standaard bedekt het gevoelige delen met een dekkend, ondoorzichtig masker en exporteert het een schone kopie. Een dekkend masker laat niets achter dat te herstellen is. Er zijn ook de stijlen pixelen en vervagen, zo sterk ingesteld dat tekst niet te lezen is.",
 "pl": "Domyślnie zakrywa wrażliwe obszary solidną, nieprzezroczystą maską i eksportuje czystą kopię. Solidna maska nie zostawia pod spodem niczego, co dałoby się odzyskać. Dostępne są też style pikselizacja i rozmycie, ustawione tak mocno, że tekstu nie da się odczytać.",
 "pt": "Por padrão, ele cobre áreas sensíveis com uma máscara sólida e opaca e exporta uma cópia limpa. Uma máscara sólida não deixa nada por baixo que possa ser recuperado. Também há os estilos pixelizado e desfoque, ajustados fortes o bastante para que o texto não possa ser lido.",
 "ru": "По умолчанию он закрывает конфиденциальные области сплошной непрозрачной маской и экспортирует чистую копию. Под сплошной маской не остаётся ничего, что можно восстановить. Есть и способы «Пикселизация» и «Размытие» — они настроены настолько сильно, что текст не прочитать.",
 "th": "โดยค่าเริ่มต้น มันปิดบริเวณที่ละเอียดอ่อนด้วยมาสก์ทึบแสง แล้วส่งออกเป็นสำเนาที่สะอาด มาสก์ทึบไม่เหลืออะไรข้างใต้ให้กู้คืน มีแบบโมเสกและเบลอให้เลือกด้วย โดยตั้งค่าให้แรงพอจนอ่านข้อความไม่ออก",
 "tr": "Varsayılan olarak hassas alanları düz, opak bir maskeyle örter ve temiz bir kopya olarak dışa aktarır. Düz maske, altında geri getirilebilecek hiçbir şey bırakmaz. Mozaik ve bulanık stilleri de vardır; metin okunamayacak kadar güçlü ayarlanmıştır.",
 "uk": "За замовчуванням він закриває конфіденційні ділянки суцільною непрозорою маскою та експортує чисту копію. Під суцільною маскою не лишається нічого, що можна відновити. Є й способи «Пікселізація» та «Розмиття» — вони налаштовані настільки сильно, що текст не прочитати.",
 "vi": "Theo mặc định, ứng dụng phủ các vùng nhạy cảm bằng lớp che đặc, không trong suốt và xuất ra một bản sao sạch. Lớp che đặc không để lại gì bên dưới để khôi phục. Cũng có kiểu khảm và làm mờ, được đặt đủ mạnh để không đọc được chữ.",
 "zh": "它默认用不透明的实色遮罩覆盖敏感区域，并导出一份干净的副本。实色遮罩下面不会留下任何可还原的内容。也可选择马赛克或模糊方式，强度足以让文字无法辨认。",
}

A_F0 = {
 "en": "Solid opaque masks by default, plus pixelate and blur styles",
 "ar": "أقنعة صلبة معتمة افتراضيًا، إضافةً إلى نمطَي الفسيفساء والتمويه",
 "de": "Standardmäßig deckende, undurchsichtige Masken, dazu Verpixeln und Unschärfe",
 "es": "Máscaras sólidas y opacas por defecto, además de los estilos pixelado y desenfoque",
 "fil": "Solido at opaque na mask bilang default, at may mosaic at blur na istilo",
 "fr": "Caches opaques et unis par défaut, plus les styles pixellisé et flou",
 "hi": "डिफ़ॉल्ट रूप से ठोस अपारदर्शी मास्क, साथ में पिक्सेलेट और धुंधला तरीके",
 "id": "Masker padat tak tembus pandang secara bawaan, plus gaya mosaik dan buram",
 "it": "Maschere piene e opache predefinite, più gli stili pixelato e sfocato",
 "ja": "標準は不透明な単色マスク、モザイク・ぼかしも選べます",
 "ko": "기본은 불투명한 단색 가리기, 모자이크·흐림 방식도 지원",
 "ms": "Topeng padat legap secara lalai, serta gaya mozek dan kabur",
 "nl": "Standaard dekkende, ondoorzichtige maskers, plus pixelen en vervagen",
 "pl": "Domyślnie solidne, nieprzezroczyste maski, a także pikselizacja i rozmycie",
 "pt": "Máscaras sólidas e opacas por padrão, além dos estilos pixelizado e desfoque",
 "ru": "По умолчанию сплошные непрозрачные маски, а также пикселизация и размытие",
 "th": "มาสก์ทึบแสงเป็นค่าเริ่มต้น พร้อมแบบโมเสกและเบลอ",
 "tr": "Varsayılan olarak düz opak maske; ayrıca mozaik ve bulanık stiller",
 "uk": "За замовчуванням суцільні непрозорі маски, а також пікселізація й розмиття",
 "vi": "Lớp che đặc, không trong suốt theo mặc định, cùng kiểu khảm và làm mờ",
 "zh": "默认不透明实色遮罩，另有马赛克和模糊方式",
}

A_F1 = {
 "en": "Draw masks by hand or with the pen tool in three sizes, then move, resize or delete them, with zoom for precision",
 "ar": "ارسم الأقنعة يدويًا أو بأداة القلم بثلاثة أحجام، ثم حرّكها أو غيّر حجمها أو احذفها، مع تكبير للدقة",
 "de": "Masken von Hand oder mit dem Stift in drei Stärken zeichnen und dann verschieben, skalieren oder löschen, mit Zoom für Präzision",
 "es": "Dibuja máscaras a mano o con el lápiz en tres grosores y luego muévelas, redimensiónalas o elimínalas, con zoom para mayor precisión",
 "fil": "Gumuhit ng mga mask nang manu-mano o gamit ang panulat sa tatlong laki, pagkatapos ay ilipat, baguhin ang laki o tanggalin ang mga ito, na may zoom para sa katumpakan",
 "fr": "Dessinez les caches à la main ou au stylo en trois épaisseurs, puis déplacez-les, redimensionnez-les ou supprimez-les, avec zoom pour plus de précision",
 "hi": "हाथ से या तीन मोटाई वाले पेन टूल से मास्क बनाएं, फिर उन्हें हिलाएं, रीसाइज़ करें या हटाएं, सटीकता के लिए ज़ूम के साथ",
 "id": "Gambar masker secara manual atau dengan pena tiga ukuran, lalu pindahkan, ubah ukuran, atau hapus, dengan zoom untuk presisi",
 "it": "Disegna le maschere a mano o con la penna in tre spessori, poi spostale, ridimensionale o eliminale, con lo zoom per la precisione",
 "ja": "手動またはペン（太さ3段階）でマスクを描き、移動・サイズ変更・削除、ズームで精密に調整",
 "ko": "직접 손으로 또는 펜(굵기 3단계)으로 가림 영역을 그리고 이동·크기 조절·삭제, 확대해 정밀 조정",
 "ms": "Lukis topeng secara manual atau dengan pen tiga saiz, kemudian gerak, ubah saiz atau padamkannya, dengan zum untuk ketepatan",
 "nl": "Maskers met de hand of met de pen in drie diktes tekenen en ze daarna verplaatsen, schalen of verwijderen, met zoom voor precisie",
 "pl": "Rysuj maski ręcznie lub piórem w trzech grubościach, a następnie przesuwaj je, zmieniaj ich rozmiar lub usuwaj, z powiększeniem dla precyzji",
 "pt": "Desenhe máscaras à mão ou com a caneta em três espessuras e, depois, mova, redimensione ou exclua-as, com zoom para precisão",
 "ru": "Рисуйте маски вручную или пером трёх толщин, затем перемещайте, меняйте размер или удаляйте их, с зумом для точности",
 "th": "วาดมาสก์เองหรือใช้ปากกา 3 ขนาด แล้วย้าย ปรับขนาด หรือลบได้ พร้อมซูมเพื่อความแม่นยำ",
 "tr": "Maskeleri elle veya üç kalınlıktaki kalemle çizin, ardından taşıyın, yeniden boyutlandırın veya silin; hassasiyet için yakınlaştırın",
 "uk": "Малюйте маски вручну або пером трьох товщин, а потім переміщуйте, змінюйте розмір або видаляйте їх, із масштабуванням для точності",
 "vi": "Vẽ lớp che bằng tay hoặc bằng bút với ba cỡ nét, rồi di chuyển, chỉnh kích thước hoặc xóa, có phóng to để chính xác",
 "zh": "亲手或用画笔（3 种粗细）绘制遮罩，可移动、缩放或删除，并支持放大以精确操作",
}

A_FAQ0_A = {
 "en": "By default, no. Masking is a solid opaque fill, which leaves nothing underneath to recover. Pixelate and blur styles are also available, set strong enough that text can't be read. You can pick any mask color.",
 "ar": "افتراضيًا لا. الحجب تعبئة صلبة معتمة لا تترك تحتها شيئًا يمكن استرجاعه. وتتوفر أيضًا أنماط الفسيفساء والتمويه، مضبوطة بقوة كافية بحيث لا يمكن قراءة النص. ويمكنك اختيار أي لون للقناع.",
 "de": "Standardmäßig nicht. Das Maskieren ist eine deckende, undurchsichtige Füllung, die nichts übrig lässt, was sich wiederherstellen ließe. Verpixeln und Unschärfe gibt es ebenfalls – so stark eingestellt, dass sich Text nicht lesen lässt. Du kannst jede beliebige Maskenfarbe wählen.",
 "es": "Por defecto, no. El enmascarado es un relleno sólido y opaco que no deja debajo nada que se pueda recuperar. También hay estilos pixelado y desenfoque, ajustados con la fuerza suficiente para que el texto no se pueda leer. Puedes elegir cualquier color de máscara.",
 "fil": "Bilang default, hindi. Ang masking ay solido at opaque na fill na walang iniiwang puwedeng mabawi sa ilalim. Mayroon ding mosaic at blur na istilo, nakatakda nang sapat na malakas para hindi mabasa ang teksto. Maaari kang pumili ng anumang kulay ng mask.",
 "fr": "Par défaut, non. Le masquage est un remplissage opaque et uni qui ne laisse rien de récupérable dessous. Des styles pixellisé et flou sont aussi proposés, réglés assez fort pour que le texte soit illisible. Vous pouvez choisir n'importe quelle couleur de cache.",
 "hi": "डिफ़ॉल्ट रूप से नहीं। मास्किंग एक ठोस अपारदर्शी भराव है, जिसके नीचे वापस पाने लायक कुछ नहीं बचता। पिक्सेलेट और धुंधला तरीके भी हैं, जो इतने तेज़ रखे गए हैं कि टेक्स्ट पढ़ा न जा सके। आप कोई भी मास्क रंग चुन सकते हैं।",
 "id": "Secara bawaan, bukan. Masking berupa isian padat tak tembus pandang yang tidak menyisakan apa pun di bawahnya untuk dipulihkan. Tersedia juga gaya mosaik dan buram, diatur cukup kuat sehingga teks tidak bisa dibaca. Anda bisa memilih warna masker apa pun.",
 "it": "Per impostazione predefinita no. La maschera è un riempimento pieno e opaco che non lascia sotto nulla da recuperare. Sono disponibili anche gli stili pixelato e sfocato, impostati abbastanza forti da rendere il testo illeggibile. Puoi scegliere qualsiasi colore per la maschera.",
 "ja": "標準ではいいえ。マスクは不透明な単色の塗りつぶしで、下に復元できるものを残しません。モザイク・ぼかしの隠し方もあり、文字が読めないほど強く設定されています。マスクの色は自由に選べます。",
 "ko": "기본은 아닙니다. 가리기는 불투명한 단색 채우기이며, 단색 마스크는 아래에 복구할 것을 남기지 않습니다. 모자이크·흐림 방식도 있으며, 글자를 읽을 수 없을 만큼 강하게 설정되어 있습니다. 가리기 색은 원하는 대로 바꿀 수 있습니다.",
 "ms": "Secara lalai, bukan. Pentopengan ialah isian padat legap yang tidak meninggalkan apa-apa di bawahnya untuk dipulihkan. Gaya mozek dan kabur juga tersedia, ditetapkan cukup kuat sehingga teks tidak dapat dibaca. Anda boleh memilih sebarang warna topeng.",
 "nl": "Standaard niet. Het maskeren is een dekkende, ondoorzichtige vulling die niets achterlaat dat te herstellen is. Er zijn ook de stijlen pixelen en vervagen, zo sterk ingesteld dat tekst niet te lezen is. Je kunt elke maskerkleur kiezen.",
 "pl": "Domyślnie nie. Maskowanie to solidne, nieprzezroczyste wypełnienie, które nie zostawia pod spodem niczego, co dałoby się odzyskać. Dostępne są też style pikselizacja i rozmycie, ustawione tak mocno, że tekstu nie da się odczytać. Możesz wybrać dowolny kolor maski.",
 "pt": "Por padrão, não. A ocultação é um preenchimento sólido e opaco que não deixa nada por baixo que possa ser recuperado. Também há os estilos pixelizado e desfoque, ajustados fortes o bastante para que o texto não possa ser lido. Você pode escolher qualquer cor de máscara.",
 "ru": "По умолчанию нет. Маскирование — это сплошная непрозрачная заливка, под которой не остаётся ничего, что можно восстановить. Есть и способы «Пикселизация» и «Размытие» — они настроены настолько сильно, что текст не прочитать. Можно выбрать любой цвет маски.",
 "th": "โดยค่าเริ่มต้นไม่ใช่ การปิดบังคือการเติมสีทึบแสงที่ไม่เหลืออะไรข้างใต้ให้กู้คืน มีแบบโมเสกและเบลอให้เลือกด้วย โดยตั้งค่าให้แรงพอจนอ่านข้อความไม่ออก คุณเลือกสีมาสก์ได้ตามใจ",
 "tr": "Varsayılan olarak hayır. Maskeleme, altında geri getirilebilecek hiçbir şey bırakmayan düz opak bir dolgudur. Mozaik ve bulanık stilleri de vardır; metin okunamayacak kadar güçlü ayarlanmıştır. İstediğiniz maske rengini seçebilirsiniz.",
 "uk": "За замовчуванням ні. Маскування — це суцільна непрозора заливка, під якою не лишається нічого, що можна відновити. Є й способи «Пікселізація» та «Розмиття» — вони налаштовані настільки сильно, що текст не прочитати. Можна вибрати будь-який колір маски.",
 "vi": "Mặc định thì không. Việc che là tô đặc, không trong suốt, không để lại gì bên dưới để khôi phục. Cũng có kiểu khảm và làm mờ, được đặt đủ mạnh để không đọc được chữ. Bạn có thể chọn màu che tùy ý.",
 "zh": "默认不是。遮罩是不透明的实色填充，下面不会留下任何可还原的内容。也可选择马赛克或模糊方式，强度足以让文字无法辨认。遮罩颜色可任意选择。",
}

# photocleanerwin long 내보내기 문장 → 새 문장들
W_LONG = {
 "en": "Export covers every box with a solid, opaque mask by default, which leaves nothing underneath to recover; pixelate and blur styles are also available, set strong enough that text can't be read. The result screen lets you Save as JPEG or PNG, Copy, Share, Save PDF or Print.",
 "ar": "عند التصدير يُغطّى كل مربع افتراضيًا بقناع مصمت غير شفاف لا يترك تحته شيئًا يمكن استرجاعه، وتتوفر أيضًا أنماط الفسيفساء والتمويه، مضبوطة بقوة كافية بحيث لا يمكن قراءة النص. وفي شاشة النتيجة يمكنك الحفظ (JPEG أو PNG) والنسخ والمشاركة وحفظ PDF والطباعة.",
 "de": "Beim Export wird jedes Feld standardmäßig deckend und undurchsichtig maskiert, sodass nichts übrig bleibt, was sich wiederherstellen ließe; Verpixeln und Unschärfe gibt es ebenfalls – so stark eingestellt, dass sich Text nicht lesen lässt. Im Ergebnis kannst du Speichern (JPEG oder PNG), Kopieren, Teilen, PDF speichern oder Drucken.",
 "es": "Al exportar, cada recuadro se cubre por defecto con una máscara sólida y opaca que no deja debajo nada que se pueda recuperar; también hay estilos pixelado y desenfoque, ajustados con la fuerza suficiente para que el texto no se pueda leer. En el resultado puedes Guardar (JPEG o PNG), Copiar, Compartir, Guardar PDF o Imprimir.",
 "fil": "Sa pag-export, bilang default ay tinatakpan ang bawat kahon ng solido at hindi tinatagusang mask na walang iniiwang puwedeng mabawi sa ilalim; mayroon ding mosaic at blur na istilo, nakatakda nang sapat na malakas para hindi mabasa ang teksto. Sa screen ng resulta ay maaari kang I-save (JPEG o PNG), Kopyahin, Ibahagi, I-save ang PDF o I-print.",
 "fr": "À l'export, chaque cadre est couvert par défaut d'un masque uni et opaque qui ne laisse rien de récupérable dessous ; des styles pixellisé et flou sont aussi proposés, réglés assez fort pour que le texte soit illisible. L'écran de résultat permet d'Enregistrer (JPEG ou PNG), Copier, Partager, Enregistrer en PDF ou Imprimer.",
 "hi": "निर्यात करने पर हर बॉक्स डिफ़ॉल्ट रूप से ठोस अपारदर्शी मास्क से ढकता है, जिसके नीचे वापस पाने लायक कुछ नहीं बचता; पिक्सेलेट और धुंधला तरीके भी हैं, जो इतने तेज़ रखे गए हैं कि टेक्स्ट पढ़ा न जा सके। नतीजे की स्क्रीन पर आप सहेजें (JPEG या PNG), कॉपी करें, साझा करें, PDF सहेजें या प्रिंट करें चुन सकते हैं।",
 "id": "Saat diekspor, setiap kotak secara bawaan ditutup masker solid yang tidak tembus dan tidak menyisakan apa pun di bawahnya untuk dipulihkan; tersedia juga gaya mosaik dan buram, diatur cukup kuat sehingga teks tidak bisa dibaca. Di layar hasil Anda bisa Simpan (JPEG atau PNG), Salin, Bagikan, Simpan PDF, atau Cetak.",
 "it": "All’esportazione ogni riquadro viene coperto per impostazione predefinita da una maschera piena e opaca che non lascia sotto nulla da recuperare; sono disponibili anche gli stili pixelato e sfocato, impostati abbastanza forti da rendere il testo illeggibile. Nel risultato puoi scegliere Salva (JPEG o PNG), Copia, Condividi, Salva PDF o Stampa.",
 "ja": "書き出しでは標準で不透明な塗りつぶしで隠し、下に復元できるものを残しません。モザイク・ぼかしの隠し方もあり、文字が読めないほど強く設定されています。結果画面から保存（JPEG・PNG）、コピー、共有、PDFを保存、印刷ができます。",
 "ko": "내보내기를 누르면 기본으로 불투명한 단색으로 가리며, 단색 마스크는 아래에 복구할 것을 남기지 않습니다. 모자이크·흐림 방식도 있으며, 글자를 읽을 수 없을 만큼 강하게 설정되어 있습니다. 결과 화면에서 저장(JPEG·PNG), 복사, 공유, PDF 저장, 인쇄를 할 수 있습니다.",
 "ms": "Semasa eksport, setiap kotak ditutup secara lalai dengan topeng pekat dan legap yang tidak meninggalkan apa-apa di bawahnya untuk dipulihkan; gaya mozek dan kabur juga tersedia, ditetapkan cukup kuat sehingga teks tidak dapat dibaca. Skrin hasil membolehkan anda Simpan (JPEG atau PNG), Salin, Kongsi, Simpan PDF atau Cetak.",
 "nl": "Bij het exporteren krijgt elk vak standaard een volle, ondoorzichtige maskering die niets achterlaat dat te herstellen is; er zijn ook de stijlen pixelen en vervagen, zo sterk ingesteld dat tekst niet te lezen is. In het resultaat kies je Opslaan (JPEG of PNG), Kopiëren, Delen, PDF opslaan of Afdrukken.",
 "pl": "Przy eksporcie każda ramka zostaje domyślnie zakryta jednolitą, nieprzezroczystą maską, która nie zostawia pod spodem niczego, co dałoby się odzyskać; dostępne są też style pikselizacja i rozmycie, ustawione tak mocno, że tekstu nie da się odczytać. W wyniku wybierasz Zapisz (JPEG lub PNG), Kopiuj, Udostępnij, Zapisz PDF lub Drukuj.",
 "pt": "Ao exportar, cada caixa recebe por padrão uma máscara sólida e opaca que não deixa nada por baixo que possa ser recuperado; também há os estilos pixelizado e desfoque, ajustados fortes o bastante para que o texto não possa ser lido. No resultado você pode Salvar (JPEG ou PNG), Copiar, Compartilhar, Salvar PDF ou Imprimir.",
 "ru": "При экспорте каждая рамка по умолчанию закрывается сплошной непрозрачной маской, под которой не остаётся ничего, что можно восстановить; есть и способы «Пикселизация» и «Размытие» — они настроены настолько сильно, что текст не прочитать. На экране результата доступны «Сохранить» (JPEG или PNG), «Копировать», «Отправить», «Сохранить PDF» и «Печать».",
 "th": "เมื่อส่งออก ทุกกล่องจะถูกปิดด้วยมาสก์สีทึบไม่โปร่งแสงเป็นค่าเริ่มต้น ซึ่งไม่เหลืออะไรข้างใต้ให้กู้คืน มีแบบโมเสกและเบลอให้เลือกด้วย โดยตั้งค่าให้แรงพอจนอ่านข้อความไม่ออก และในหน้าผลลัพธ์คุณเลือกบันทึก (JPEG หรือ PNG) คัดลอก แชร์ บันทึก PDF หรือพิมพ์ได้",
 "tr": "Dışa aktarırken her kutu varsayılan olarak, altında geri getirilebilecek hiçbir şey bırakmayan yekpare ve opak bir maskeyle kapatılır; mozaik ve bulanık stilleri de vardır, metin okunamayacak kadar güçlü ayarlanmıştır. Sonuç ekranında Kaydet (JPEG veya PNG), Kopyala, Paylaş, PDF kaydet ve Yazdır seçenekleri vardır.",
 "uk": "Під час експорту кожна рамка за замовчуванням закривається суцільною непрозорою маскою, під якою не лишається нічого, що можна відновити; є й способи «Пікселізація» та «Розмиття» — вони налаштовані настільки сильно, що текст не прочитати. На екрані результату можна «Зберегти» (JPEG або PNG), «Копіювати», «Поділитися», «Зберегти PDF» чи «Друк».",
 "vi": "Khi xuất, mọi ô được phủ lớp màu đặc, không xuyên thấu theo mặc định, không để lại gì bên dưới để khôi phục; cũng có kiểu khảm và làm mờ, được đặt đủ mạnh để không đọc được chữ. Màn hình kết quả cho phép Lưu (JPEG hoặc PNG), Sao chép, Chia sẻ, Lưu PDF hoặc In.",
 "zh": "导出时默认用不透明的实心遮盖，下面不会留下任何可还原的内容；也可选择马赛克或模糊方式，强度足以让文字无法辨认。可在结果界面保存（JPEG/PNG）、复制、分享、保存 PDF 或打印。",
}

W_F1 = {
 "en": "Review every box before export: click to toggle, drag to move, drag an edge to resize, draw your own or use the pen in three sizes, Undo any step",
 "ar": "راجع كل مربع قبل التصدير: انقر للتشغيل أو الإيقاف، اسحب للنقل، الحافة لتغيير الحجم، ارسم بنفسك أو استخدم القلم بثلاثة أحجام، وتراجع عن أي خطوة",
 "de": "Jedes Feld vor dem Export prüfen: klicken zum Umschalten, ziehen zum Verschieben, an der Kante skalieren, eigene Masken ziehen oder den Stift in drei Stärken nutzen, Rückgängig",
 "es": "Revisa cada recuadro antes de exportar: clic para activar, arrastrar para mover, borde para redimensionar, tus propias máscaras o el lápiz en tres grosores, y Deshacer",
 "fil": "Suriin ang bawat kahon bago i-export: i-click para i-on/off, i-drag para ilipat, i-drag ang gilid para sa laki, gumuhit ng sarili o gamitin ang panulat sa tatlong laki, I-undo ang anumang hakbang",
 "fr": "Vérifiez chaque cadre avant l'export : clic pour activer, glisser pour déplacer, bord pour redimensionner, masques dessinés à la main ou au stylo en trois épaisseurs, Annuler",
 "hi": "निर्यात से पहले हर बॉक्स जांचें: क्लिक से चालू/बंद, खींचकर हिलाएं, किनारे से आकार बदलें, खुद मास्क बनाएं या तीन मोटाई वाला पेन चलाएं, पूर्ववत करें",
 "id": "Periksa setiap kotak sebelum ekspor: klik untuk aktif/nonaktif, seret untuk pindah, seret tepi untuk ukuran, gambar sendiri atau pakai pena tiga ukuran, Urungkan langkah apa pun",
 "it": "Controlla ogni riquadro prima di esportare: clic per attivare, trascina per spostare, bordo per ridimensionare, disegna le tue maschere o usa la penna in tre spessori, Annulla",
 "ja": "書き出す前にすべてのボックスを確認：クリックでオン・オフ、ドラッグで移動、端でサイズ変更、自分で塗りつぶし・ペン（太さ3段階）、元に戻す",
 "ko": "내보내기 전에 모든 박스 확인: 클릭으로 켜고 끄기, 끌어서 이동, 가장자리로 크기 조절, 직접 그리기·펜(굵기 3단계), 실행취소",
 "ms": "Semak setiap kotak sebelum eksport: klik untuk hidup/mati, seret untuk alih, seret tepi untuk saiz, lukis sendiri atau guna pen tiga saiz, Buat asal mana-mana langkah",
 "nl": "Controleer elk vak vóór export: klikken om te schakelen, slepen om te verplaatsen, rand om te schalen, zelf maskers tekenen of de pen in drie diktes gebruiken, Ongedaan maken",
 "pl": "Sprawdź każdą ramkę przed eksportem: kliknij, aby przełączyć, przeciągnij, zmień rozmiar za krawędź, rysuj własne maski lub piórem w trzech grubościach, Cofnij",
 "pt": "Confira cada caixa antes de exportar: clique para ativar, arraste para mover, borda para redimensionar, desenhe suas máscaras ou use a caneta em três espessuras, Desfazer",
 "ru": "Проверьте каждую рамку перед экспортом: щелчок включает и выключает, перетаскивание перемещает, край меняет размер, свои маски или перо трёх толщин, отмена",
 "th": "ตรวจทุกกล่องก่อนส่งออก: คลิกเปิดปิด ลากย้าย ลากขอบปรับขนาด ลากปิดเองหรือใช้ปากกา 3 ขนาด และเลิกทำ",
 "tr": "Dışa aktarmadan önce her kutuyu kontrol edin: tıklayıp açın/kapatın, sürükleyip taşıyın, kenarından boyutlandırın, kendiniz çizin veya üç kalınlıkta kalemi kullanın, geri alın",
 "uk": "Перевірте кожну рамку перед експортом: клацання вмикає й вимикає, перетягування переміщує, край змінює розмір, власні маски або перо трьох товщин, скасування",
 "vi": "Kiểm tra từng ô trước khi xuất: nhấp để bật tắt, kéo để di chuyển, kéo cạnh để đổi cỡ, tự kéo che hoặc dùng bút ba cỡ nét, Hoàn tác bất kỳ bước nào",
 "zh": "导出前逐一检查方框：单击开关遮罩、拖动移动、拖动边缘调整大小、自己涂抹遮盖或用画笔（3 种粗细）、撤销",
}

W_F3 = {
 "en": "Solid opaque masks by default, plus pixelate and blur styles, and no watermark; Save as JPEG or PNG, Copy, Share, Save PDF and Print",
 "ar": "أقنعة مصمتة غير شفافة افتراضيًا، إضافةً إلى الفسيفساء والتمويه، وبلا علامة مائية؛ حفظ (JPEG/PNG)، نسخ، مشاركة، حفظ PDF، طباعة",
 "de": "Standardmäßig deckende, undurchsichtige Masken, dazu Verpixeln und Unschärfe, kein Wasserzeichen — Speichern (JPEG/PNG), Kopieren, Teilen, PDF speichern, Drucken",
 "es": "Máscaras sólidas y opacas por defecto, además de pixelado y desenfoque, y sin marca de agua: Guardar (JPEG/PNG), Copiar, Compartir, Guardar PDF e Imprimir",
 "fil": "Solido at hindi tinatagusang mask bilang default, may mosaic at blur na istilo, at walang watermark; I-save (JPEG/PNG), Kopyahin, Ibahagi, I-save ang PDF, I-print",
 "fr": "Masques unis et opaques par défaut, plus les styles pixellisé et flou, sans filigrane — Enregistrer (JPEG/PNG), Copier, Partager, Enregistrer en PDF, Imprimer",
 "hi": "डिफ़ॉल्ट रूप से ठोस अपारदर्शी मास्क, साथ में पिक्सेलेट और धुंधला तरीके, और कोई वॉटरमार्क नहीं; सहेजें (JPEG/PNG), कॉपी करें, साझा करें, PDF सहेजें, प्रिंट करें",
 "id": "Masker solid tidak tembus secara bawaan, plus gaya mosaik dan buram, dan tanpa watermark; Simpan (JPEG/PNG), Salin, Bagikan, Simpan PDF, Cetak",
 "it": "Maschere piene e opache predefinite, più gli stili pixelato e sfocato, e nessuna filigrana; Salva (JPEG/PNG), Copia, Condividi, Salva PDF, Stampa",
 "ja": "標準は不透明な塗りつぶし、モザイク・ぼかしも選択可、透かしなし — 保存（JPEG・PNG）・コピー・共有・PDFを保存・印刷",
 "ko": "기본은 불투명한 단색 마스킹, 모자이크·흐림 방식도 지원, 워터마크 없음 — 저장(JPEG·PNG)·복사·공유·PDF 저장·인쇄",
 "ms": "Topeng pekat dan legap secara lalai, serta gaya mozek dan kabur, dan tiada tera air; Simpan (JPEG/PNG), Salin, Kongsi, Simpan PDF, Cetak",
 "nl": "Standaard volle, ondoorzichtige maskers, plus pixelen en vervagen, geen watermerk; Opslaan (JPEG/PNG), Kopiëren, Delen, PDF opslaan, Afdrukken",
 "pl": "Domyślnie jednolite, nieprzezroczyste maski, a także pikselizacja i rozmycie, bez znaku wodnego; Zapisz (JPEG/PNG), Kopiuj, Udostępnij, Zapisz PDF, Drukuj",
 "pt": "Máscaras sólidas e opacas por padrão, além de pixelizado e desfoque, e sem marca d'água; Salvar (JPEG/PNG), Copiar, Compartilhar, Salvar PDF, Imprimir",
 "ru": "По умолчанию сплошные непрозрачные маски, а также пикселизация и размытие, без водяного знака; «Сохранить» (JPEG/PNG), «Копировать», «Отправить», «Сохранить PDF», «Печать»",
 "th": "มาสก์สีทึบไม่โปร่งแสงเป็นค่าเริ่มต้น พร้อมแบบโมเสกและเบลอ ไม่มีลายน้ำ — บันทึก (JPEG/PNG) คัดลอก แชร์ บันทึก PDF พิมพ์",
 "tr": "Varsayılan olarak yekpare opak maskeler, ayrıca mozaik ve bulanık stiller, filigran yok; Kaydet (JPEG/PNG), Kopyala, Paylaş, PDF kaydet, Yazdır",
 "uk": "За замовчуванням суцільні непрозорі маски, а також пікселізація й розмиття, без водяного знака; «Зберегти» (JPEG/PNG), «Копіювати», «Поділитися», «Зберегти PDF», «Друк»",
 "vi": "Lớp che màu đặc, không xuyên thấu theo mặc định, cùng kiểu khảm và làm mờ, và không hình mờ; Lưu (JPEG/PNG), Sao chép, Chia sẻ, Lưu PDF, In",
 "zh": "默认不透明实心遮盖，另有马赛克和模糊方式；无水印 —— 保存（JPEG/PNG）、复制、分享、保存 PDF、打印",
}

# 새 문구에 있으면 안 되는 것 — 시간 제한·Free Pass·가격·Windows 구매 권유(안드로이드 페이지)
BANNED = ["Free Pass", "$", "₩", "€", "24h", "3h", "hour", "시간", "時間", "小时", "Microsoft Store", "Pro"]


def load(p):
    raw = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    data = json.loads(raw)
    assert dump(data, nl) == raw, f"{p}: JSON 왕복이 원본과 다르다 — 쓰기 형식 확인(중단)"
    return data, nl


def dump(data, nl):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").replace("\n", nl)


def main():
    apply_ = "--apply" in sys.argv
    for name, d in (("A_LONG", A_LONG), ("A_F0", A_F0), ("A_F1", A_F1), ("A_FAQ0_A", A_FAQ0_A), ("W_LONG", W_LONG), ("W_F1", W_F1), ("W_F3", W_F3)):
        assert sorted(d) == sorted(LANGS) == sorted(OLD), name
        for l, s in d.items():
            hit = [b for b in BANNED if b in s]
            assert not hit, (name, l, hit)
    n_files = 0
    for l in LANGS:
        p = os.path.join(SITE, "i18n", f"{l}.json")
        data, nl = load(p)
        a, w, o = data["apps"]["photocleaner"], data["apps"]["photocleanerwin"], OLD[l]
        assert len(a["features"]) == 6 and len(w["features"]) == 6 and len(a["faq"]) == 3, l
        ch = []

        def setv(label, cur, old, new):
            assert cur == old, f"{l} {label}: 지금 값이 12-11 스냅숏과 다르다 — 누가 먼저 고쳤는지 확인"
            ch.append((label, old, new))
            return new

        assert a["long"].count(o["A_long_sentence"]) == 1 and w["long"].count(o["W_long_sentence"]) == 1, l
        ch.append(("photocleaner.long (문장)", o["A_long_sentence"], A_LONG[l]))
        a["long"] = a["long"].replace(o["A_long_sentence"], A_LONG[l])
        a["features"][0] = setv("photocleaner.features[0]", a["features"][0], o["A_f0"], A_F0[l])
        a["features"][1] = setv("photocleaner.features[1]", a["features"][1], o["A_f1"], A_F1[l])
        assert a["faq"][0]["q"] == o["A_faq0_q"], l
        a["faq"][0]["a"] = setv("photocleaner.faq[0].a", a["faq"][0]["a"], o["A_faq0_a"], A_FAQ0_A[l])
        ch.append(("photocleanerwin.long (문장)", o["W_long_sentence"], W_LONG[l]))
        w["long"] = w["long"].replace(o["W_long_sentence"], W_LONG[l])
        w["features"][1] = setv("photocleanerwin.features[1]", w["features"][1], o["W_f1"], W_F1[l])
        w["features"][3] = setv("photocleanerwin.features[3]", w["features"][3], o["W_f3"], W_F3[l])

        print(f"\n===== {l}  (photocleaner.long {len(a['long'])}자 · photocleanerwin.long {len(w['long'])}자)")
        for label, old, new in ch:
            print(f"[{label}]\n  - {old}\n  + {new}")
        if apply_:
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(dump(data, nl))
            n_files += 1
    if apply_:
        print(f"\n{n_files}개 언어 i18n 기록. 다음: node scripts/gen_site.js → 확인 → 커밋·push(출시 날, 사용자 확인 뒤)")
    else:
        print("\n미리 보기만 했습니다(파일 변경 없음). 반영: python scripts/edits/photocleaner_1216.py --apply")


if __name__ == "__main__":
    main()
