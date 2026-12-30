# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다.
edit 는 기존 가이드의 바꿀 필드(desc·intro·sections·faq)를 통째로 담는다. ko 의 blog 필드는 그대로 둘 것."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-photo-redaction-apps-android"; W="compare-redaction-tools-windows"
EA="hide-personal-info-in-screenshots"; EW="hide-personal-info-in-screenshots-windows"
D="2026-12-30"
en={"new":{A:{"app":"photocleaner","updated":D,
"title":"Apps to hide personal info in photos on Android compared: 7 options",
"desc":"Google Photos, Blur Face, PrivacyBlur, Pixelate, Redactify, PhotoCleaner+ and Mask Shot compared: what each one finds by itself, how it hides it, and which open PDFs.",
"intro":"For one or two items in a screenshot, start with the Redact tool in Google Photos, which many phones already have. For faces only, Blur Face or PrivacyBlur is simpler than a redaction app. If you send ID cards, bank statements or PDFs and want the numbers found for you, look at PhotoCleaner+ or Redactify. For text and numbers, choose a solid cover rather than a blur, whichever app you use.",
"sections":[
{"h":"Who wrote this","p":["We make PhotoCleaner+, one of the apps below. The facts about the other apps come from their Google Play listings and Google's own help page, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Finds by itself","Ways to hide","PDF","Ads","Paid version"],"rows":[
["Google Photos","10B+","Not stated","Redact tool in Markup, to blur or remove","Not stated","No","Not stated"],
["Blur Face (Double Ape)","1M+","Faces","Blur, pixelate, emoji","Not stated","Yes","In-app purchases"],
["PrivacyBlur","1M+","Faces","Blur, pixelate","Not stated","No","In-app purchases"],
["Pixelate","50K+","Faces, blocks of text","Pixelate, blur, blackout and other filters","Not stated","Yes, removed in Pro","Pro, one-time"],
["Redactify","1K+","Faces, text such as card and phone numbers","Black bars, blur, pixelate","Yes, several pages","No","In-app purchases"],
["PhotoCleaner+ (ours)","100+","ID, card, account and phone numbers, emails, faces, QR codes","Solid cover in any color, pixelate, blur","Yes, several pages; saving as a PDF is in Pro","Yes, in the free version","Pro"],
["Mask Shot","50+","Emails, links, card numbers, API keys and tokens","Blur, pixelate, black out","Not stated","No","Premium"]]}},
{"h":"Which one fits you","p":[
"One screenshot, right now: Google Photos. Open the photo, tap Edit > Markup > Redact. On some phones it is under Edit > Tools > Markup.",
"Faces in a group photo: Blur Face finds every face, can cover them with emoji, and edits several photos at once. PrivacyBlur does the same basic job without ads.",
"An ID card, a bank statement or a chat with numbers in it: PhotoCleaner+ or Redactify. Both suggest what to cover, and you check the result.",
"A PDF with several pages: Redactify or PhotoCleaner+. They are the two in this list that say they open PDFs.",
"A screenshot of code or a developer tool: Mask Shot, which looks for API keys and access tokens.",
"Location data as well: PhotoCleaner+ and Redactify say that saved copies leave out GPS and camera details. PhotoCleaner+ can also remove only that information, without covering anything.",
"A phone and a PC: PhotoCleaner+ has a Windows version, and Pro bought on one works on the other with the same Google account."]},
{"h":"Why a solid cover is safer than a blur for text","p":[
"Blurring and pixelating mix the colors of the letters, so the result still depends on what was written. The security company Bishop Fox published a free tool called Unredacter that guesses one letter at a time, pixelates the guess and compares it with the picture. Its advice is to use black bars over the whole text and nothing else. This does not mean every blurred photo can be read, but a solid cover does not give anyone that chance.",
"A highlighter or marker can also be see-through even when it looks black. 9to5Mac showed this with the marker on the iPhone: lightening the picture brought the text back. If you cover something by hand, use a fully opaque pen or a filled shape.",
"PhotoCleaner+ has pixelate and blur too, and they are set strong, but the same rule applies: keep Solid, the default, for text and ID numbers."]},
{"h":"Where PhotoCleaner+ is weaker","p":["It is a new app with far fewer downloads than most of the others. The free version shows ads, and saving as a PDF, printing and the list of words to always hide are in Pro. It does not find everything: street addresses, for example, are best covered by hand. You mask one photo or one PDF at a time, there are no emoji covers, and it does not edit video. Text in a saved PDF can no longer be selected or searched, because each page becomes a picture. There is no iPhone version."]},
{"h":"How to start with PhotoCleaner+","p":[],"steps":["Install PhotoCleaner+ from Google Play and tap Open a file, or share a photo or PDF to it from your gallery.","Check the suggested masks. Move, resize or delete them, and draw over anything that was missed with Box or Pen.","Tap Export, look at the result, then save or share the copy. Your original stays as it is."]}],
"faq":[
{"q":"What is the best app to black out personal information in a photo on Android?","a":"For a quick one, use Redact in Google Photos. If you want card, ID and phone numbers found for you, or need to cover a PDF, use PhotoCleaner+ or Redactify. Choose a solid cover, not a blur, for text."},
{"q":"Can someone remove the blur from my screenshot?","a":"Sometimes, for text. Bishop Fox has shown that pixelated letters can be worked out when the font and size are known. It is not easy with every picture, but a solid cover avoids the risk. Google says that when you share a photo redacted in Google Photos, other people cannot undo the edit or uncover the hidden pixels."},
{"q":"Which apps hide personal info without uploading my photos?","a":"PhotoCleaner+, Redactify, Mask Shot and Blur Face say in their listings that photos are processed on the phone and not uploaded. PrivacyBlur says this about its face detection. If you back up to Google Photos, the original may still be in your account, so check which copy you share."},
{"q":"How do I hide the number on my ID card before I send a photo of it?","a":"Open the photo in a redaction app, put a solid box over the number, zoom in to check the edges, and send the new copy instead of the original. PhotoCleaner+ suggests a box for the ID number, and you can add your own over your face or address. Ask first which parts the other side needs to see."}]},
W:{"app":"photocleanerwin","updated":D,
"title":"Tools to redact screenshots and PDFs on Windows compared: 7 options",
"desc":"Greenshot, PDF24 Creator, PDFgear, PhotoCleaner+, ShareX, Snagit and Snipping Tool compared: what each one finds by itself, whether it handles PDFs, and what it costs.",
"intro":"For emails and phone numbers in a screenshot, Snipping Tool already does the job with Quick redact. If you take screenshots all day, use a capture program: ShareX or Greenshot is free, and Snagit finds sensitive data by itself. For PDFs where the rest of the text must stay searchable, start with PDFgear. If you have photos, scans and PDFs together and want numbers, faces and QR codes found on your PC, PhotoCleaner+ fits.",
"sections":[
{"h":"Who wrote this","p":["We make PhotoCleaner+, one of the tools below. The facts about the others come from their official websites and help pages, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is alphabetical. Adobe Acrobat Pro is often recommended for PDFs too. It is not in the table because we could not open Adobe's help page to check it."]},
{"h":"At a glance","p":[],"table":{"head":["Tool","Works on","Finds by itself","Ways to hide","Cost"],"rows":[
["Greenshot","Screenshots","Not stated","Blur, pixelize","Free, open source"],
["PDF24 Creator","PDFs","Every match of a word you search for","Boxes; the page is turned into a picture","Free"],
["PDFgear","PDFs","Words you search for","Black or another color; the content is removed","Free"],
["PhotoCleaner+ (ours)","Photos, screenshots, PDFs","ID, card, account and phone numbers, emails, faces, QR codes","Solid cover in any color, pixelate, blur","Free version, and a paid Pro"],
["ShareX","Screenshots","Not stated","Blur, pixelate, smart eraser, filled shapes","Free, open source"],
["Snagit","Screenshots, images","Emails, phone and card numbers, faces, addresses, dates and more","Solid shapes, blur, pixelate","Subscription, with a 15-day trial"],
["Snipping Tool","Screenshots","Emails and phone numbers","Quick redact; you can also draw shapes","Built into Windows"]]}},
{"h":"Which one fits you","p":[
"A quick screenshot with an email or phone number: Snipping Tool. Choose Text actions > Quick redact, then cover the rest yourself.",
"Many screenshots for guides or support work: Snagit if you want data found for you, ShareX or Greenshot if you want a free tool.",
"A PDF you want to keep as a real document: PDFgear. It says it deletes the marked text or images from the file instead of only covering them.",
"One word that appears many times in a PDF: PDF24 Creator or PDFgear, which can search for it.",
"ID cards, scans, photos and PDFs in one place: PhotoCleaner+. You can also right-click a file in File Explorer and choose Clean with PhotoCleaner+.",
"A phone as well: PhotoCleaner+ has an Android app, and Pro bought on one works on the other with the same Google account. PDFgear also has an Android app."]},
{"h":"Two ways hidden text comes back","p":[
"A black shape drawn over text in a PDF can leave the text in the file. Anyone may be able to select it, copy it or search for it. Use a real redaction tool, then test the saved file: search for the hidden word, and copy the area into Notepad.",
"Blurred or pixelated text can sometimes be worked out. The security company Bishop Fox published a free tool, Unredacter, that guesses pixelated letters one by one, and it recommends black bars only. TechSmith, the maker of Snagit, also warns that some tools can reverse blur and pixelation, and recommends its solid shapes. In ShareX, a filled rectangle is the solid choice."]},
{"h":"Where PhotoCleaner+ is weaker","p":["It does not take screenshots. You capture with another tool and paste with Ctrl+V. Saving as a PDF, printing and the list of words to always hide are in Pro; the free version saves pages as images. Text in a saved PDF can no longer be selected or searched, because each page becomes a picture. It cannot open password-protected PDFs. It reads text with the languages installed in Windows, so a missing language means missed text, and it does not find everything. There is no Mac version."]},
{"h":"How to start with PhotoCleaner+","p":[],"steps":["Install PhotoCleaner+ from the Microsoft Store and open a photo or PDF, drop it on the window, or paste a screenshot with Ctrl+V.","Check the suggested masks. Click one to turn it on or off, and draw over anything that was missed.","Click Export, look at the result, then save, copy or share the copy. Your original is not changed."]}],
"faq":[
{"q":"How do I black out text in a screenshot on Windows?","a":"In Snipping Tool, open the screenshot and choose Text actions > Quick redact to hide emails and phone numbers. For names, card numbers or faces, cover them with a filled shape in ShareX, or use Snagit or PhotoCleaner+, which look for them. Zoom in before you share."},
{"q":"What is a free way to redact a PDF offline on Windows?","a":"PDFgear and PDF24 Creator are both free and say that files stay on your PC. PDFgear removes the marked content. PDF24 turns the redacted pages into pictures. The PDF24 website works differently: there, a server in Germany creates the finished file."},
{"q":"Can Snipping Tool redact everything?","a":"No. Microsoft says Quick redact hides email addresses and phone numbers. Names, addresses, card numbers and faces need to be covered by hand, or with a tool that looks for them. No tool finds everything, so always check the picture yourself."},
{"q":"Is there a redaction tool that works on both Windows and Android?","a":"PhotoCleaner+ is made for hiding personal info on both, in photos, screenshots and PDFs. Pro bought on one works on the other with the same Google account."}]}},
"edit":{EA:{
"desc":"Blur, a light pen or a highlighter can leave text readable. Here is how to cover phone numbers, card numbers and faces properly on your phone, without uploading anything.",
"sections":[
{"h":"What to avoid","p":["A semi-transparent highlighter or thin pen strokes can leave text readable once someone changes the brightness or contrast, and pixelated or blurred text can sometimes be worked out. Use a solid, opaque box over anything private, and share a copy rather than the original."]},
{"h":"Option 1: Google Photos or your phone's photo editor","p":["In Google Photos, open the photo and tap Edit > Markup > Redact (on some phones, Edit > Tools > Markup). Google says that people you share the redacted photo with cannot undo the edit or uncover the hidden pixels. In another gallery app, pick a filled shape or a fully opaque pen, cover each item completely, and zoom in to check the edges before you save."]},
{"h":"Option 2: PhotoCleaner+","p":["PhotoCleaner+ (our app) is made for this job. It suggests likely personal information, you review each box, and it exports a copy with solid masks. Pixelate and blur are there too, but Solid is safest for text and ID numbers. Everything runs on your phone, nothing is uploaded."],
"steps":["Open a photo, screenshot or PDF in PhotoCleaner+.","Check the suggested boxes (ID, card, account and phone numbers, emails, faces, QR codes) and add your own with Box or Pen. Cover street addresses by hand.","Move, resize or delete boxes until everything private is covered.","Tap Export, then save or share the masked copy. Your original is not changed, and saved copies carry no EXIF or GPS data."]}],
"faq":[
{"q":"Is blurring enough to hide a phone number?","a":"Not always. Blurred or pixelated text can sometimes be read or worked out. A solid, opaque mask is the safe choice."},
{"q":"Does PhotoCleaner+ upload my photos?","a":"No. Detection and masking run on your phone, and your photos and documents are never uploaded."},
{"q":"Can I remove only the location from a photo?","a":"Yes. In PhotoCleaner+, tap Remove location & camera info and choose your photos. It saves clean copies without GPS location, date taken or camera model, and your originals stay as they are."}]},
EW:{
"desc":"Before you share a screenshot or a scanned document from your PC, cover phone numbers, card numbers, IDs and faces with solid masks, without uploading anything.",
"sections":[
{"h":"Option 1: Snipping Tool","p":["Open the screenshot in Snipping Tool and choose Text actions > Quick redact. It hides email addresses and phone numbers, and the text is read on your PC. Cover anything else yourself with a shape or a solid pen. Avoid the highlighter for this, because it is semi-transparent."]},
{"h":"Option 2: PhotoCleaner+ for Windows","p":["PhotoCleaner+ for Windows (our app) finds likely personal info in photos, screenshots and PDFs: ID, passport, card and bank account numbers, phone numbers, emails, faces and QR codes. It then exports a copy with solid masks. Text is read with the languages installed in Windows, so Korean IDs, names and addresses need the Korean language installed. Everything runs on your PC; nothing is uploaded."],
"steps":["Open a file, paste it with Ctrl+V, drag it onto the window, or right-click it in File Explorer and choose Clean with PhotoCleaner+.","Review the boxes: click to turn one on or off, drag to move or resize, and draw your own over anything that was missed.","Click Export, then save, copy or share the masked copy. Your original is never changed, and saved copies carry no EXIF, GPS or camera details."]},
{"h":"What you get","p":["There is a free version and a paid Pro. Finding personal info, masking in any color, the pen, and the pixelate and blur styles are in the free version. Save PDF, Print and the list of words to always hide are in Pro. Exports carry no watermark."]}],
"faq":[
{"q":"Will it find every piece of personal info?","a":"No tool can promise that. Detection is a starting point. Always check the boxes before you export and draw over anything that was missed."},
{"q":"Are my files uploaded?","a":"No. Detection, masking and export run on your PC, nothing is uploaded, and you do not need an account."}]}}}
ko={"new":{A:{"app":"photocleaner","updated":D,
"title":"안드로이드 사진 개인정보 가리기 앱 7가지 비교",
"desc":"Google 포토, Blur Face, PrivacyBlur, Pixelate, Redactify, PhotoCleaner+, Mask Shot을 비교했습니다. 무엇을 스스로 찾는지, 어떻게 가리는지, PDF도 되는지 확인하세요.",
"intro":"캡처 화면에서 한두 곳만 가린다면 많은 휴대폰에 이미 있는 Google 포토의 가리기 도구부터 써 보세요. 얼굴만 가린다면 Blur Face나 PrivacyBlur가 더 간단합니다. 신분증, 은행 거래 내역, PDF를 자주 보내고 번호를 알아서 찾아 주기를 바란다면 PhotoCleaner+나 Redactify가 맞습니다. 어떤 앱을 쓰든 글자와 번호는 흐림 대신 단색으로 덮으세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 PhotoCleaner+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글과 Google 공식 도움말에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","스스로 찾는 것","가리는 방법","PDF","광고","유료판"],"rows":[
["Google 포토","100억+","표시 없음","마크업의 수정(가리기), 흐리게 하거나 지움","표시 없음","없음","표시 없음"],
["Blur Face (Double Ape)","100만+","얼굴","흐림, 모자이크, 이모지","표시 없음","있음","인앱 구매"],
["PrivacyBlur","100만+","얼굴","흐림, 모자이크","표시 없음","없음","인앱 구매"],
["Pixelate","5만+","얼굴, 글자 묶음","모자이크, 흐림, 검게 덮기 등 여러 필터","표시 없음","있음, Pro에서 없어짐","Pro, 한 번 결제"],
["Redactify","1000+","얼굴, 카드번호·전화번호 같은 글자","검은 막대, 흐림, 모자이크","됨, 여러 쪽","없음","인앱 구매"],
["PhotoCleaner+ (저희 앱)","100+","신분증·카드·계좌·전화번호, 이메일, 얼굴, QR 코드","원하는 색의 단색, 모자이크, 흐림","됨, 여러 쪽. PDF로 저장은 Pro","무료판에 있음","Pro"],
["Mask Shot","50+","이메일, 링크, 카드번호, API 키와 토큰","흐림, 모자이크, 검게 덮기","표시 없음","없음","Premium"]]}},
{"h":"나에게 맞는 앱은","p":[
"지금 캡처 한 장만 가린다면: Google 포토. 사진을 열고 수정 > 마크업 > 수정(가리기)을 누릅니다. 휴대폰에 따라 수정 > 도구 > 마크업에 있습니다.",
"단체 사진의 얼굴을 가린다면: Blur Face는 얼굴을 모두 찾고, 이모지로 덮을 수 있고, 여러 장을 한꺼번에 편집합니다. PrivacyBlur는 같은 기본 기능을 광고 없이 씁니다.",
"신분증, 은행 거래 내역, 번호가 있는 대화 화면이라면: PhotoCleaner+ 또는 Redactify. 둘 다 가릴 곳을 제안하고, 결과는 직접 확인합니다.",
"여러 쪽짜리 PDF라면: Redactify 또는 PhotoCleaner+. 이 가운데 PDF를 연다고 밝힌 앱은 이 둘입니다.",
"코드나 개발 도구 화면이라면: API 키와 접근 토큰을 찾는 Mask Shot.",
"위치 정보도 지우고 싶다면: PhotoCleaner+와 Redactify는 저장한 사본에 GPS와 카메라 정보를 남기지 않는다고 밝힙니다. PhotoCleaner+는 아무것도 가리지 않고 그 정보만 지울 수도 있습니다.",
"휴대폰과 PC에서 같이 쓴다면: PhotoCleaner+는 윈도우 버전이 있고, 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다."]},
{"h":"글자는 왜 흐림보다 단색이 안전한가요","p":[
"흐림과 모자이크는 글자의 색을 섞는 방식이라, 결과에 원래 글자의 흔적이 남습니다. 보안 회사 Bishop Fox는 Unredacter라는 무료 도구를 공개했습니다. 글자를 하나씩 추측해 모자이크로 만든 다음 사진과 비교하는 도구입니다. 이 회사는 글자 전체를 검은 막대로 덮고 다른 방법은 쓰지 말라고 권합니다. 흐린 사진을 모두 읽을 수 있다는 뜻은 아니지만, 단색으로 덮으면 그럴 여지가 없습니다.",
"형광펜이나 마커는 까맣게 보여도 비칠 수 있습니다. 9to5Mac은 아이폰 마커로 덮은 글자가 사진을 밝게 하자 다시 보이는 것을 보여 주었습니다. 손으로 덮을 때는 완전히 불투명한 펜이나 속이 채워진 도형을 쓰세요.",
"PhotoCleaner+에도 모자이크와 흐림이 있고 강하게 맞춰 두었지만, 원칙은 같습니다. 글자와 신분증 번호에는 기본값인 단색을 그대로 쓰세요."]},
{"h":"PhotoCleaner+가 부족한 점","p":["나온 지 얼마 안 된 앱이라 다운로드 수가 다른 앱 대부분보다 훨씬 적습니다. 무료판에는 광고가 있고, PDF로 저장, 인쇄, 항상 가릴 단어는 Pro에 있습니다. 모든 것을 찾아내지는 못합니다. 예를 들어 주소는 직접 가리는 편이 좋습니다. 가리기는 사진 한 장이나 PDF 하나씩 하고, 이모지로 덮는 기능은 없으며, 동영상은 편집하지 못합니다. 저장한 PDF는 각 쪽이 그림이 되므로 글자를 선택하거나 검색할 수 없습니다. 아이폰 버전은 없습니다."]},
{"h":"PhotoCleaner+ 시작하기","p":[],"steps":["Google Play에서 PhotoCleaner+를 설치하고 파일 열기를 누르거나, 갤러리에서 사진이나 PDF를 이 앱으로 공유합니다.","제안된 가림 상자를 확인합니다. 옮기거나 크기를 바꾸거나 지우고, 빠진 곳은 상자나 펜으로 덮습니다.","내보내기를 눌러 결과를 확인한 뒤 사본을 저장하거나 공유합니다. 원본은 그대로 남습니다."]}],
"faq":[
{"q":"안드로이드에서 사진 속 개인정보를 가리는 앱은 무엇이 좋나요?","a":"빨리 한 장만 가린다면 Google 포토의 가리기 도구를 쓰세요. 카드번호, 신분증 번호, 전화번호를 알아서 찾아 주기를 바라거나 PDF를 가려야 한다면 PhotoCleaner+나 Redactify가 맞습니다. 글자는 흐림이 아니라 단색으로 덮으세요."},
{"q":"캡처에 넣은 모자이크를 다른 사람이 풀 수 있나요?","a":"글자라면 풀릴 때가 있습니다. Bishop Fox는 글꼴과 크기를 알면 모자이크한 글자를 알아낼 수 있다는 것을 보여 주었습니다. 모든 사진에서 쉬운 일은 아니지만, 단색으로 덮으면 그 위험을 피할 수 있습니다. Google은 Google 포토에서 가린 사진을 공유하면 다른 사람이 편집을 되돌리거나 가려진 부분을 볼 수 없다고 안내합니다."},
{"q":"사진을 업로드하지 않고 개인정보를 가리는 앱은 어떤 것이 있나요?","a":"PhotoCleaner+, Redactify, Mask Shot, Blur Face는 사진을 휴대폰 안에서 처리하고 업로드하지 않는다고 소개 글에 밝힙니다. PrivacyBlur는 얼굴 찾기에 대해 그렇게 밝힙니다. Google 포토에 백업하고 있다면 원본이 계정에 남아 있을 수 있으니, 어떤 사본을 공유하는지 확인하세요."},
{"q":"신분증 사진을 보내기 전에 주민등록번호를 어떻게 가리나요?","a":"가리기 앱에서 사진을 열고 번호 위에 단색 상자를 덮은 다음, 확대해서 가장자리를 확인하고 원본 대신 새 사본을 보내세요. PhotoCleaner+는 신분증 번호에 상자를 제안하고, 얼굴이나 주소에는 직접 더할 수 있습니다. 상대가 어느 부분을 봐야 하는지 먼저 물어보세요."}]},
W:{"app":"photocleanerwin","updated":D,
"title":"윈도우에서 캡처·PDF 개인정보 가리는 도구 7가지 비교",
"desc":"Greenshot, PDF24 Creator, PDFgear, PhotoCleaner+, ShareX, Snagit, 캡처 도구를 비교했습니다. 무엇을 스스로 찾는지, PDF도 되는지, 비용은 어떤지 확인하세요.",
"intro":"캡처 화면의 이메일과 전화번호라면 윈도우에 있는 캡처 도구의 빠른 수정으로 충분합니다. 캡처를 하루 종일 한다면 캡처 프로그램을 쓰세요. ShareX와 Greenshot은 무료이고, Snagit은 민감한 정보를 스스로 찾습니다. 나머지 글자를 검색할 수 있어야 하는 PDF라면 PDFgear부터 보세요. 사진, 스캔, PDF가 섞여 있고 번호, 얼굴, QR 코드를 PC 안에서 찾아 주기를 바란다면 PhotoCleaner+가 맞습니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 도구 가운데 PhotoCleaner+는 저희가 만든 앱입니다. 다른 도구에 관한 내용은 각 공식 사이트와 도움말에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 영어 이름의 알파벳순입니다. PDF에는 Adobe Acrobat Pro도 자주 추천됩니다. Adobe 도움말 페이지를 열어 확인하지 못해서 표에는 넣지 않았습니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["도구","대상","스스로 찾는 것","가리는 방법","비용"],"rows":[
["Greenshot","캡처","표시 없음","흐림, 모자이크","무료, 오픈 소스"],
["PDF24 Creator","PDF","검색한 단어가 나오는 모든 곳","상자로 덮고 그 쪽을 그림으로 바꿈","무료"],
["PDFgear","PDF","검색한 단어","검은색이나 다른 색으로 덮고 내용을 지움","무료"],
["PhotoCleaner+ (저희 앱)","사진, 캡처, PDF","신분증·카드·계좌·전화번호, 이메일, 얼굴, QR 코드","원하는 색의 단색, 모자이크, 흐림","무료판과 유료 Pro"],
["ShareX","캡처","표시 없음","흐림, 모자이크, 스마트 지우개, 채운 도형","무료, 오픈 소스"],
["Snagit","캡처, 이미지","이메일, 전화·카드번호, 얼굴, 주소, 날짜 등","단색 도형, 흐림, 모자이크","구독, 15일 체험"],
["캡처 도구 (Snipping Tool)","캡처","이메일, 전화번호","빠른 수정, 도형을 직접 그릴 수도 있음","윈도우에 포함"]]}},
{"h":"나에게 맞는 도구는","p":[
"이메일이나 전화번호가 있는 캡처 한 장이라면: 캡처 도구. 텍스트 작업 > 빠른 수정을 고르고 나머지는 직접 덮습니다.",
"설명서나 고객 지원용 캡처가 많다면: 정보를 찾아 주는 쪽은 Snagit, 무료를 찾는다면 ShareX나 Greenshot.",
"문서 형태를 그대로 유지할 PDF라면: PDFgear. 표시한 글자나 이미지를 덮기만 하지 않고 파일에서 지운다고 밝힙니다.",
"PDF에 같은 단어가 여러 번 나온다면: 단어를 검색할 수 있는 PDF24 Creator나 PDFgear.",
"신분증, 스캔, 사진, PDF를 한곳에서 가린다면: PhotoCleaner+. 파일 탐색기에서 파일을 마우스 오른쪽 버튼으로 누르고 'PhotoCleaner+로 가리기'를 골라도 됩니다.",
"휴대폰에서도 쓴다면: PhotoCleaner+는 안드로이드 앱이 있고, 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다. PDFgear도 안드로이드 앱이 있습니다."]},
{"h":"가린 글자가 다시 보이는 두 가지 경우","p":[
"PDF의 글자 위에 검은 도형만 그리면 글자가 파일에 남아 있을 수 있습니다. 그러면 선택하거나 복사하거나 검색해서 볼 수 있습니다. 실제로 내용을 지우는 도구를 쓰고, 저장한 파일을 시험해 보세요. 가린 단어를 검색하고, 가린 부분을 복사해 메모장에 붙여 넣어 보면 됩니다.",
"흐림이나 모자이크로 가린 글자는 알아낼 수 있을 때가 있습니다. 보안 회사 Bishop Fox는 모자이크한 글자를 하나씩 추측하는 무료 도구 Unredacter를 공개했고, 검은 막대만 쓰라고 권합니다. Snagit을 만든 TechSmith도 흐림과 모자이크를 되돌리는 도구가 있다고 알리며 단색 도형을 권합니다. ShareX에서는 속을 채운 사각형을 쓰면 됩니다."]},
{"h":"PhotoCleaner+가 부족한 점","p":["화면을 캡처하는 기능은 없습니다. 다른 도구로 캡처한 뒤 Ctrl+V로 붙여 넣습니다. PDF로 저장, 인쇄, 항상 가릴 단어는 Pro에 있고, 무료판은 각 쪽을 이미지로 저장합니다. 저장한 PDF는 각 쪽이 그림이 되므로 글자를 선택하거나 검색할 수 없습니다. 암호가 걸린 PDF는 열지 못합니다. 글자는 윈도우에 설치된 언어로 읽기 때문에 언어가 없으면 그 글자를 놓치고, 모든 것을 찾아내지도 못합니다. 맥 버전은 없습니다."]},
{"h":"PhotoCleaner+ 시작하기","p":[],"steps":["Microsoft Store에서 PhotoCleaner+를 설치하고 사진이나 PDF를 엽니다. 창에 끌어 놓거나 캡처를 Ctrl+V로 붙여 넣어도 됩니다.","제안된 가림 상자를 확인합니다. 클릭하면 켜고 끌 수 있고, 빠진 곳은 직접 그려 덮습니다.","내보내기를 눌러 결과를 확인한 뒤 사본을 저장, 복사, 공유합니다. 원본은 바뀌지 않습니다."]}],
"faq":[
{"q":"윈도우에서 캡처 화면의 글자를 어떻게 가리나요?","a":"캡처 도구에서 캡처를 열고 텍스트 작업 > 빠른 수정을 고르면 이메일과 전화번호가 가려집니다. 이름, 카드번호, 얼굴은 ShareX에서 속을 채운 도형으로 덮거나, 이런 정보를 찾아 주는 Snagit이나 PhotoCleaner+를 쓰세요. 공유하기 전에 확대해서 확인하세요."},
{"q":"윈도우에서 PDF를 업로드하지 않고 무료로 가리는 방법이 있나요?","a":"PDFgear와 PDF24 Creator는 둘 다 무료이고 파일이 PC에 남는다고 밝힙니다. PDFgear는 표시한 내용을 지우고, PDF24는 가린 쪽을 그림으로 바꿉니다. PDF24 웹사이트는 방식이 다릅니다. 완성된 파일을 독일에 있는 서버에서 만듭니다."},
{"q":"캡처 도구로 개인정보를 모두 가릴 수 있나요?","a":"아닙니다. Microsoft는 빠른 수정이 이메일 주소와 전화번호를 숨긴다고 안내합니다. 이름, 주소, 카드번호, 얼굴은 직접 덮거나 이런 정보를 찾는 도구를 써야 합니다. 모든 것을 찾는 도구는 없으니 항상 눈으로 확인하세요."},
{"q":"윈도우와 안드로이드에서 모두 되는 개인정보 가리기 프로그램이 있나요?","a":"PhotoCleaner+는 두 곳 모두에서 사진, 캡처, PDF의 개인정보를 가리는 앱입니다. 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다."}]}},
"edit":{EA:{
"desc":"흐림·연한 펜·형광펜은 글자가 다시 보일 수 있습니다. 전화번호·카드번호·얼굴을 제대로 가리는 법을, 업로드 없이 폰 안에서 하는 방법으로 정리했습니다.",
"sections":[
{"h":"피해야 할 방법","p":["반투명 형광펜이나 얇은 펜 선은 밝기나 대비를 바꾸면 글자가 다시 읽힐 수 있고, 모자이크나 흐림으로 가린 글자는 알아낼 수 있을 때가 있습니다. 개인정보 위에는 불투명한 단색 상자를 덮고, 원본이 아니라 사본을 공유하세요."]},
{"h":"방법 1: Google 포토나 폰의 사진 편집기","p":["Google 포토에서 사진을 열고 수정 > 마크업 > 수정(가리기)을 누릅니다(폰에 따라 수정 > 도구 > 마크업). Google은 가린 사진을 공유받은 사람이 편집을 되돌리거나 가려진 부분을 볼 수 없다고 안내합니다. 다른 갤러리 앱을 쓴다면 속을 채운 도형이나 완전히 불투명한 펜으로 항목마다 빈틈없이 덮고, 저장하기 전에 확대해서 가장자리를 확인하세요."]},
{"h":"방법 2: PhotoCleaner+","p":["PhotoCleaner+(저희 앱)는 이 일을 위해 만든 앱입니다. 개인정보로 보이는 부분을 제안하면 사용자가 상자를 하나씩 확인하고, 불투명한 단색으로 가린 사본을 내보냅니다. 모자이크와 흐림도 있지만 글자와 번호는 단색이 가장 안전합니다. 모든 처리는 폰 안에서 이뤄지며 업로드하지 않습니다."],
"steps":["PhotoCleaner+에서 사진·캡처·PDF를 엽니다.","제안된 상자(신분증·카드·계좌·전화번호, 이메일, 얼굴, QR 코드)를 확인하고, 상자나 펜으로 직접 더합니다. 주소는 직접 가리세요.","개인정보가 모두 덮일 때까지 상자를 옮기고, 크기를 조절하거나 지웁니다.","내보내기를 누르고 가린 사본을 저장하거나 공유합니다. 원본은 그대로이고, 저장한 사본에는 EXIF·GPS 정보가 남지 않습니다."]}],
"faq":[
{"q":"흐림 처리만으로 전화번호를 가릴 수 있나요?","a":"항상 그렇지는 않습니다. 흐림이나 모자이크로 가린 글자는 읽히거나 알아낼 수 있을 때가 있어, 불투명한 단색 가리기가 안전합니다."},
{"q":"PhotoCleaner+가 사진을 업로드하나요?","a":"아니요. 탐지와 가리기는 폰 안에서 처리되고, 사진과 문서는 업로드되지 않습니다."},
{"q":"사진에서 위치 정보만 지울 수 있나요?","a":"네. PhotoCleaner+에서 '위치·카메라 정보만 지우기'를 누르고 사진을 고르세요. GPS 위치, 촬영 날짜, 카메라 모델이 없는 깨끗한 사본을 저장하고, 원본은 그대로 둡니다."}]},
EW:{
"desc":"PC에서 캡처나 스캔한 서류를 공유하기 전에, 전화번호·카드번호·신분증 번호·얼굴을 업로드 없이 불투명하게 가리는 법을 정리했습니다.",
"sections":[
{"h":"방법 1: 캡처 도구","p":["캡처 도구에서 캡처를 열고 텍스트 작업 > 빠른 수정을 고릅니다. 이메일 주소와 전화번호를 숨겨 주고, 글자는 PC 안에서 읽습니다. 나머지는 도형이나 진한 펜으로 직접 덮으세요. 이때 형광펜은 반투명이라 피하세요."]},
{"h":"방법 2: Windows용 PhotoCleaner+","p":["Windows용 PhotoCleaner+(저희 앱)는 사진·캡처·PDF에서 신분증·여권·카드·계좌번호, 전화번호, 이메일, 얼굴, QR 코드 같은 개인정보를 찾아, 불투명하게 가린 사본을 내보냅니다. 글자는 윈도우에 설치된 언어로 읽으므로, 한국 신분증 번호·이름·주소를 찾으려면 한국어가 설치돼 있어야 합니다. 모든 처리는 PC 안에서 이뤄지고 업로드하지 않습니다."],
"steps":["파일을 열거나, Ctrl+V로 붙여넣거나, 창으로 끌어 놓거나, 파일 탐색기에서 마우스 오른쪽 버튼을 눌러 'PhotoCleaner+로 가리기'를 고릅니다.","상자를 확인하세요. 누르면 켜고 끄며, 끌어서 옮기거나 크기를 바꾸고, 빠진 곳은 직접 그려 덮습니다.","내보내기를 누르고 가린 사본을 저장·복사·공유합니다. 원본은 바뀌지 않으며, 저장한 사본에는 EXIF·GPS·카메라 정보가 남지 않습니다."]},
{"h":"주요 기능","p":["무료판과 유료 Pro가 있습니다. 개인정보 찾기, 원하는 색으로 가리기, 펜, 모자이크와 흐림은 무료판에 있습니다. PDF 저장, 인쇄, 항상 가릴 단어는 Pro에 있습니다. 내보낸 파일에 워터마크는 없습니다."]}],
"faq":[
{"q":"개인정보를 빠짐없이 찾아 주나요?","a":"어떤 도구도 그걸 약속할 수는 없습니다. 탐지는 출발점이니 내보내기 전에 꼭 상자를 확인하고, 빠진 곳은 직접 그려 덮으세요."},
{"q":"파일이 업로드되나요?","a":"아니요. 탐지·가리기·내보내기 모두 PC 안에서 처리되고 아무것도 업로드하지 않으며, 계정이 없어도 됩니다."}]}}}
def body(g):
    o=[]
    for s in g["sections"]:
        o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>3 else x+"\n" for x in s["p"]]
        if "table" in s:
            t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
        o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
    return o+["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
def md(d):
    o=[]
    for k,g in d["new"].items(): o+=[f"## {g['title']}",f"`{k}`","",g["desc"],"",g["intro"],""]+body(g)
    for k,g in d["edit"].items(): o+=[f"## (edit) `{k}`","",g["desc"],""]+body(g)
    return "\n".join(o)
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko)
for d in (en,ko):
    for g in d["new"].values():
        for s in g["sections"]:
            if "table" in s: assert all(len(r)==len(s["table"]["head"]) for r in s["table"]["rows"])
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
print("ok")
