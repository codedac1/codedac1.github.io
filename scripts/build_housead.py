# -*- coding: utf-8 -*-
"""하우스 광고(패밀리 앱 크로스 프로모션) 엔드포인트를 생성한다.

앱들이 예전엔 형제 앱 아이콘과 소개 문구를 각자 res/ 에 번들로 들고 있었다.
같은 아이콘이 앱마다 다른 해상도/다른 파일명으로 존재해 합계 2.06MB 였고(SecretAlbum
혼자 1.18MB, AutoStart 571KB), 형제 앱 문구는 로케일 파일에 흩어져 2,048개 항목이 됐다.
무엇보다 신규 앱을 홍보하려면 형제 앱 저장소를 전부 고쳐 재출시해야 했고, 실제로
FloatNote/PhotoCleaner/SecretAlbum은 아무 앱에서도 홍보되지 못한 채 남았다.

이제 누구를 홍보할지는 EXCLUDED/WEIGHTS 를 고쳐 이 스크립트를 다시 돌리고 사이트를
올리면 끝난다 — 앱 출시가 필요 없다.

여기서 만드는 것:

    /housead/v1/catalog.<locale>.json   로케일별 카탈로그 (앱 목록 + 문구 + 아이콘 해시)
    /housead/v1/icon/<slug>.webp        192x192 아이콘

앱은 카탈로그 1개를 받아 캐시하고, 거기서 무작위로 고른 **한 개**의 아이콘만
추가로 받는다. 아이콘을 통째로 받는 경로는 없다.

문구와 아이콘의 출처는 이미 사이트가 갖고 있는 것을 그대로 쓴다 — 새로 쓰는
콘텐츠가 없어야 사이트와 앱의 문구가 어긋나지 않는다:

    scripts/apps_base.json   슬러그 -> 스토어 URL (안드로이드 여부와 패키지명이 여기서 나온다)
    i18n/<locale>.json       apps.<slug>.name / .desc / .tag
    images/icons/<slug>.png  256x256 (build_assets.py 가 각 앱 저장소에서 생성)

실행:
    python scripts/build_housead.py
"""
import glob
import hashlib
import io
import json
import os
import re

from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_JSON = os.path.join(SITE, "scripts", "apps_base.json")
I18N_DIR = os.path.join(SITE, "i18n")
SRC_ICON_DIR = os.path.join(SITE, "images", "icons")
OUT_DIR = os.path.join(SITE, "housead", "v1")
OUT_ICON_DIR = os.path.join(OUT_DIR, "icon")

# 앱이 카드에 48~64dp 로 그리므로 192 면 xxxhdpi(4x) 에서도 여유가 있다. 256 원본을
# 그대로 내리면 트래픽만 늘고 화면에서 달라지는 것이 없다.
ICON_PX = 192

# 홍보 대상에서 뺄 앱.
#
# 안드로이드 앱이어도 여기 있으면 카탈로그에 넣지 않는다 — 아이콘도 만들지 않고,
# 이미 있던 것은 지운다. 형제 앱들이 이 앱을 광고하지 않게 될 뿐, 이 앱 자신은
# 그대로 다른 형제 앱을 광고한다(양쪽은 별개다).
EXCLUDED = {
    "floatcrypto",
    # (Rotate+ 는 2026-11-02 Play 공개로 제외 해제.)
}

# 가중 무작위 추첨의 가중치. 비어 있으면 전부 DEFAULT_WEIGHT 라 모든 앱이 같은 확률이다.
#
# 2026-09-10: 균등 배분을 걷어내고 **설치 1명당 월수익**에 맞춰 다시 나눴다.
# 하우스애드 슬롯은 한 번에 한 앱만 나오는 제로섬 자원인데, 그때까지 수익 0원인 앱과
# 732원인 앱이 같은 확률로 나오고 있었다. Play Console 최근 30일 기준:
#
#     ReadFocus     351 설치 / 257,000원 = 732원   <- 1위인데 설치가 351개뿐
#     FloatNote     456 설치 / 122,000원 = 268원
#     AutoStart   1,850 설치 / 279,000원 = 151원
#     FloatTimer    411 설치 /  50,300원 = 122원
#     Clipboard   3,670 설치 / 443,000원 = 121원
#     VolumeBooster 154 설치 /   3,240원 =  21원
#     FloatCalc     319 설치 /   6,380원 =  20원
#     PhotoCleaner   28 설치 /       0원 =   0원
#
# 최고와 최저가 35배다. 이 배분으로 하우스애드 설치 1건의 기대 수익이
# 179원(균등) -> 394원으로 2.2배가 된다.
#
# ARPU 순위를 그대로 쓰지는 않았다. 하우스애드는 "전환은 되는데 트래픽이 없는 앱"에
# 써야 효율이 가장 높다 — Clipboard(3,670 설치)와 AutoStart(1,850 설치)는 자체 유입이
# 이미 있어 ARPU 대비 덜 주고, ReadFocus 는 ARPU 1위이면서 설치가 351개뿐이라 더 줬다.
#
# 미검증 가정이 하나 있다: 클릭률이 앱마다 같다고 보고 짰다. ReadFocus 는 난독증·ADHD
# 보조 도구라 VolumeBooster 사용자에게는 클릭률이 낮을 수 있다. ARPU 격차(35배)가
# 클릭률 격차보다 훨씬 커서 방향은 맞지만, 정확한 배분은 openStore 에 referrer 를 붙여
# 설치 귀속을 측정한 뒤에 다시 잡을 것.
#
# 고치고 이 스크립트를 다시 돌린 뒤 사이트를 배포하면 끝이다. 앱 재출시가 필요 없다는
# 것이 원격 카탈로그로 옮긴 실익이다.
#
# 가중치는 노출 추첨뿐 아니라 앱이 아이콘을 받아 가는 순서에도 적용된다는 점에 유의할 것
# (FamilyPromo.refreshBlocking 이 같은 추첨을 쓴다) — 캐시가 덜 찬 초반에 더 세게 작용한다.
# 그래서 신규 사용자에게는 명목 배수보다 훨씬 세게 걸린다. ReadFocus 40 은 "3.2배"가
# 아니라 초반 한동안 거의 독점에 가깝게 나온다는 뜻이다.
WEIGHTS = {
    # 2026-11-20 사용자 결정: 설치당 수익(결제+광고, 비공개 Data 저장소의 unit_economics 표) 순서로 재배분.
    # VolumeBooster·Rotate 의 50(설치 키우기)은 내렸다. 가격이 바뀌면 설치당 수익도 바뀌므로 가격 판정 때 다시 본다.
    "readfocus":     10,   # 2026-11-27 사용자 결정: 중간값으로
    "floatnote":     35,
    "clipboard":     20,
    "floatcalc":     15,   # 표본 작음
    "autostart":     12,
    "photocleaner":  10,   # 표본이 아주 작아 중간값으로 시험
    "floattimer":     8,
    "volumebooster":  6,
    "rotate":         5,
    "floatprompter":  5,   # 신생 앱, 표본 없음
    "floatweb":      50,   # 2026-11-27 사용자 결정: 최고(11-26 공개, 설치 키우기)
}
DEFAULT_WEIGHT = 10

# 카드를 누르면 열 사이트 앱 페이지에 붙이는 UTM (2026-10-29 클릭 측정 시작).
#
# 앱의 FamilyPromo.Promo.open 은 8/27 출시분부터 카탈로그에 url 이 있으면 스토어 대신 이 페이지를
# 먼저 연다. 그때까지 url 을 비워 둬 클릭이 market:// 로 바로 갔고, Play 쪽 귀속(referrer
# utm_source=housead)은 일별 개인정보 임계치에 묻혀 한 건도 보이지 않았다(10/7 확인).
# 사이트를 거치게 하면 GA4 에서 "session source = housead" 로 앱별 클릭과 그 뒤 Play 버튼
# 클릭이 잡힌다. 노출은 못 세지만, 앱별 노출 비율 ≈ 가중치 비율이므로 클릭 ÷ 가중치 비율로
# 앱끼리의 상대 클릭률을 비교해 WEIGHTS 를 다시 잡는다.
#
# 대가는 스토어 앞에 한 단계가 늘어나는 것. 측정을 끝내려면 HOUSEAD_URL_UTM 을 None 으로 두고
# 다시 돌리면 된다(앱은 url 이 없으면 예전처럼 스토어로 간다 — 앱 출시 불필요).
# 어느 앱에서 눌렀는지는 이 값으로 알 수 없다(카탈로그는 앱마다 같다) — 앱이 utm_medium 을
# 붙이게 하는 건 다음 정기 출시 때.
#
# 2026-11-27 측정 종료(4주 판정 끝): 사이트 페이지에서 스토어 버튼까지 가는 비율이 낮아(대부분 페이지에서 멈춤)
# 다시 스토어 직행으로 돌렸다. 측정을 재개하려면 아래 문자열을 되살린다.
# HOUSEAD_URL_UTM = "utm_source=housead&utm_medium=app&utm_campaign=family"
HOUSEAD_URL_UTM = None

# 카드 부제로 쓸 i18n 필드. `desc` 는 앱마다 톤이 고른 설명문이고, `tagline` 은
# 길이가 들쭉날쭉한 마케팅 문구라 카드에서 잘린다. 바꾸려면 여기만 고치면 된다.
SUBTITLE_FIELD = "desc"

PLAY_ID = re.compile(r"[?&]id=([A-Za-z0-9_.]+)")


def android_apps():
    """apps_base.json 에서 홍보할 안드로이드 앱만 (slug, package) 로 뽑는다.

    Windows 카운터파트(Microsoft Store) 는 안드로이드 기기에 설치할 수 없으므로
    홍보 대상이 아니다 — 스토어 URL 로 갈라낸다. {EXCLUDED} 에 넣은 앱도 뺀다.
    """
    with io.open(BASE_JSON, encoding="utf-8") as f:
        base = json.load(f)
    out = []
    for app in base:
        if app["slug"] in EXCLUDED:
            continue
        m = PLAY_ID.search(app.get("store") or "")
        if m:
            out.append((app["slug"], m.group(1)))
    return out


def build_icon(slug):
    """256x256 사이트 아이콘에서 192x192 webp 를 만들고 (파일명, 내용해시) 를 준다."""
    src = os.path.join(SRC_ICON_DIR, slug + ".png")
    if not os.path.exists(src):
        return None
    im = Image.open(src).convert("RGBA")
    im = im.resize((ICON_PX, ICON_PX), Image.LANCZOS)
    buf = io.BytesIO()
    # method=6 은 가장 느리지만 가장 작다. 14개짜리 배치라 시간은 문제가 안 된다.
    im.save(buf, "WEBP", quality=88, method=6)
    data = buf.getvalue()

    os.makedirs(OUT_ICON_DIR, exist_ok=True)
    out = os.path.join(OUT_ICON_DIR, slug + ".webp")
    # 내용이 같으면 쓰지 않는다 — 매 빌드마다 mtime 만 바뀌어 git 이 더럽혀지는 걸 막는다.
    if not (os.path.exists(out) and open(out, "rb").read() == data):
        with open(out, "wb") as f:
            f.write(data)
    return slug + ".webp", hashlib.sha256(data).hexdigest()[:12], len(data)


def locales():
    """i18n/ 에 있는 로케일 코드. privacy/ 같은 하위 폴더는 제외."""
    out = []
    for p in sorted(glob.glob(os.path.join(I18N_DIR, "*.json"))):
        out.append(os.path.splitext(os.path.basename(p))[0])
    return out


def prune_icons(keep):
    """카탈로그에 없는 아이콘 파일을 지운다.

    홍보 대상에서 뺀 앱({EXCLUDED})의 아이콘이 남아 있으면 어느 카탈로그도 가리키지
    않는 채로 사이트에 계속 올라간다. 앱이 받아 가지는 않지만, 지우지 않으면 왜 있는지
    설명할 수 없는 파일이 된다.
    """
    if not os.path.isdir(OUT_ICON_DIR):
        return
    live = {name for name, _digest in keep.values()}
    for f in sorted(os.listdir(OUT_ICON_DIR)):
        if f.endswith(".webp") and f not in live:
            os.remove(os.path.join(OUT_ICON_DIR, f))
            print("  아이콘 제거: %s (홍보 대상 아님)" % f)


def page_url(loc, slug):
    """이 로케일의 사이트 앱 페이지 + UTM. 페이지가 없거나 측정을 껐으면 None(앱은 스토어로 간다).

    영어는 사이트 루트(/apps/..)가 정본이다 — /en/apps/.. 는 루트로 보내는 refresh 스텁이라
    거기로 보내면 리디렉션을 한 번 더 타고 UTM 이 떨어진다.
    """
    if not HOUSEAD_URL_UTM:
        return None
    rel = "apps/%s.html" % slug if loc == "en" else "%s/apps/%s.html" % (loc, slug)
    if not os.path.exists(os.path.join(SITE, rel)):
        return None
    url = "https://codedac.com/%s?%s" % (rel, HOUSEAD_URL_UTM)
    # 앱(FamilyPromo.safeHttpsUrl)이 256자 넘는 링크는 버린다.
    assert len(url) <= 256, url
    return url


# ---------------------------------------------------------------- 컨닝 탐지기 (com.codedac.examscan, 2026-11-26 선작업)
#
# 출시(Play 공개) 날 EXAMSCAN_LIVE = True 로 바꾸고 이 스크립트를 다시 돌린 뒤 사이트를 push 하면
# 형제 앱 하우스 광고에 나온다(앱 출시 불필요, 앱이 카탈로그를 하루 캐시해 ~24시간 안에 반영).
# 다른 앱과 다른 점:
#   - apps_base.json·i18n/<loc>.json 의 apps.<slug> 에 없다(전용 페이지 /examscan.html 만 있다).
#     그래서 문구는 scripts/housead_examscan.json(언어별 name/sub/tag, ExamScan/store/_src 의
#     site.name·site.desc·site.tag 에서 복사)에서, 아이콘은 images/icons/examscan.png 에서 온다.
#   - 링크는 앱 상세(/apps/..)가 아니라 전용 페이지(/examscan.html, /<loc>/examscan.html)로 간다.
#   - 형제 앱 12개의 <queries> 에 com.codedac.examscan 을 11/26 커밋 — 각 앱의 다음 출시부터
#     설치한 사용자에게는 광고가 다시 안 나온다(그 전 버전은 설치 여부를 못 봐 계속 보일 수 있다).
EXAMSCAN_LIVE = True   # 2026-12-23 켬 (Play 공개 확인: 1.0.6, 12-11)
EXAMSCAN = ("examscan", "com.codedac.examscan")
EXAMSCAN_COPY = os.path.join(SITE, "scripts", "housead_examscan.json")
EXAMSCAN_WEIGHT = 10   # 신규 중간값. 일반 사용자 대상 앱이 아니라(구매자는 감독관·학교) 30일 뒤 클릭으로 다시 잡는다.


def examscan_copy():
    if not EXAMSCAN_LIVE:
        return {}
    with io.open(EXAMSCAN_COPY, encoding="utf-8") as f:
        return json.load(f)


def examscan_url(loc):
    if not HOUSEAD_URL_UTM:
        return None
    rel = "examscan.html" if loc == "en" else "%s/examscan.html" % loc
    if not os.path.exists(os.path.join(SITE, rel)):
        return None
    return "https://codedac.com/%s?%s" % (rel, HOUSEAD_URL_UTM)


def main():
    apps = android_apps()
    if not apps:
        raise SystemExit("apps_base.json 에서 안드로이드 앱을 찾지 못했다")

    icons = {}
    total = 0
    for slug, _pkg in apps:
        built = build_icon(slug)
        if built is None:
            print("  (경고) images/icons/%s.png 없음 - 이 앱은 카탈로그에서 빠진다" % slug)
            continue
        name, digest, size = built
        icons[slug] = (name, digest)
        total += size
    exs = examscan_copy()
    if exs:
        built = build_icon(EXAMSCAN[0])
        if built is None:
            raise SystemExit("images/icons/examscan.png 없음")
        icons[EXAMSCAN[0]] = (built[0], built[1])
        total += built[2]
    print("아이콘 %d개 / %d bytes (%dx%d webp)" % (len(icons), total, ICON_PX, ICON_PX))

    prune_icons(icons)

    os.makedirs(OUT_DIR, exist_ok=True)
    written = 0
    for loc in locales():
        with io.open(os.path.join(I18N_DIR, loc + ".json"), encoding="utf-8") as f:
            copy = json.load(f).get("apps") or {}

        entries = []
        for slug, pkg in apps:
            if slug not in icons:
                continue
            c = copy.get(slug)
            if not c or not c.get("name"):
                # 이 로케일에 문구가 없는 앱은 넣지 않는다. 영어로 섞어 내보내면
                # 카드 하나만 언어가 다른, 번역 누락처럼 보이는 화면이 된다.
                continue
            icon, digest = icons[slug]
            entry = {
                "pkg": pkg,
                "name": c["name"],
                "sub": c.get(SUBTITLE_FIELD) or "",
                "tag": c.get("tag") or "",
                "icon": icon,
                "h": digest,
                "w": WEIGHTS.get(slug, DEFAULT_WEIGHT),
            }
            url = page_url(loc, slug)
            if url:
                entry["url"] = url
            entries.append(entry)

        c = exs.get(loc)
        if c and c.get("name"):
            icon, digest = icons[EXAMSCAN[0]]
            entry = {"pkg": EXAMSCAN[1], "name": c["name"], "sub": c.get("sub") or "",
                     "tag": c.get("tag") or "", "icon": icon, "h": digest, "w": EXAMSCAN_WEIGHT}
            url = examscan_url(loc)
            if url:
                entry["url"] = url
            entries.append(entry)
        out = os.path.join(OUT_DIR, "catalog.%s.json" % loc)
        # 앱이 파싱하는 파일이다. 사람이 읽을 일은 드물고 매 요청 트래픽이 되므로
        # 들여쓰기 없이 쓴다.
        body = json.dumps({"v": 1, "apps": entries}, ensure_ascii=False,
                          separators=(",", ":"))
        prev = None
        if os.path.exists(out):
            with io.open(out, encoding="utf-8") as f:
                prev = f.read()
        if prev != body:
            with io.open(out, "w", encoding="utf-8") as f:
                f.write(body)
        written += 1
        print("  catalog.%-3s %d apps / %d bytes" % (loc, len(entries), len(body.encode("utf-8"))))

    print("카탈로그 %d개 생성 -> %s" % (written, os.path.relpath(OUT_DIR, SITE)))


# ---------------------------------------------------------------- Windows (2026-11-11)
#
# 윈도우 앱 6개의 설정 화면 '다른 CodeDAC Windows 앱' 카드용. 안드로이드 카탈로그(v1)와 같은 원칙 —
# 목록·문구·가중치는 여기, 앱은 받아서 캐시하고 하나만 보여 준다(앱 코드: Data/housead_win/FamilyPromo.cs).
# 안드로이드와 다른 점:
#   - 아이콘은 PNG 96px(WPF 는 webp 를 기본 디코드하지 못한다).
#   - 설치 여부는 패키지 패밀리 이름(pfn)으로 본다(%LOCALAPPDATA%\Packages\<pfn>).
#   - 카드 제목·버튼 문구도 카탈로그가 준다(title/open) — 앱 6개 × 21개 언어 resx 를 늘리지 않으려고.
#   - 이름은 안드로이드판 이름(apps.<counterpart>.name) — 윈도우 앱 안이라 'for Windows' 는 군더더기.
WIN_OUT_DIR = os.path.join(SITE, "housead", "win1")
WIN_ICON_PX = 96
# FloatWeb+ for Windows(12-07 사이트 추가)는 Microsoft Store 등록정보가 공개되기 전까지 뺀다.
# 공개 확인 뒤 이 줄에서 지우고 WIN_WEIGHTS 의 0 을 올린 다음 이 스크립트 → gen_site.js 순서로 다시 돌린다.
WIN_EXCLUDED = set()   # 12-08 FloatWeb+ for Windows 스토어 공개 확인(9PJXXPVMF4BW, displaycatalog PFN 일치) → 제외 해제
# 가중치 — 안드로이드처럼 설치당 수익 기준으로 시작. MS 매출은 Clipboard+ 가 대부분이고(애드온 $14.99),
# FloatNote·ReadFocus 가 그다음. 4주 뒤(~12/9) GA4 housead(utm_content=<보낸 앱>) 클릭으로 다시 잡는다.
WIN_WEIGHTS = {
    "clipboardwin":    30,
    "floatnotewin":    20,
    "readfocuswin":    15,
    "floattimerwin":   10,
    "photocleanerwin":  5,
    "floatcryptowin":   5,
    "floatwebwin":     15,   # 12-08 공개 — 새 앱이라 매출 자료 없음, ReadFocus 와 같은 15 로 시작(GA4 클릭 보고 다시)
}
# Microsoft Store 패키지 패밀리 이름(displaycatalog API 로 확인, 2026-11-11). 퍼블리셔 해시가 같다.
WIN_PFN = {
    "clipboardwin":    "CodeDAC.ClipboardbyCodeDAC_js6fvrdgbctgt",
    "floatnotewin":    "CodeDAC.FloatNotebyCodeDAC_js6fvrdgbctgt",
    "floattimerwin":   "CodeDAC.FloatTimerbyCodeDAC_js6fvrdgbctgt",
    "readfocuswin":    "CodeDAC.ReadFocusbyCodeDAC_js6fvrdgbctgt",
    "photocleanerwin": "CodeDAC.PhotoCleanerbyCodeDAC_js6fvrdgbctgt",
    "floatcryptowin":  "CodeDAC.FloatCryptobyCodeDAC_js6fvrdgbctgt",
    # FloatWebWin/packaging/AppxManifest.xml Identity Name + 같은 퍼블리셔 해시(스토어 공개 뒤 displaycatalog 로 확인할 것)
    "floatwebwin":     "CodeDAC.FloatWebFloatingBrowser_js6fvrdgbctgt",
}
WIN_TEXT = {  # (카드 제목, 버튼)
    "en": ("More CodeDAC apps for Windows", "View"),
    "ko": ("CodeDAC의 다른 Windows 앱", "보기"),
    "ja": ("CodeDAC のほかの Windows アプリ", "見る"),
    "zh": ("CodeDAC 的其他 Windows 应用", "查看"),
    "es": ("Más apps de CodeDAC para Windows", "Ver"),
    "pt": ("Mais apps da CodeDAC para Windows", "Ver"),
    "de": ("Weitere CodeDAC-Apps für Windows", "Ansehen"),
    "fr": ("Autres applis CodeDAC pour Windows", "Voir"),
    "it": ("Altre app CodeDAC per Windows", "Vedi"),
    "ru": ("Другие приложения CodeDAC для Windows", "Открыть"),
    "uk": ("Інші застосунки CodeDAC для Windows", "Відкрити"),
    "pl": ("Inne aplikacje CodeDAC na Windows", "Zobacz"),
    "nl": ("Meer CodeDAC-apps voor Windows", "Bekijken"),
    "tr": ("Windows için diğer CodeDAC uygulamaları", "Göster"),
    "ar": ("تطبيقات CodeDAC أخرى لنظام Windows", "عرض"),
    "hi": ("Windows के लिए CodeDAC के और ऐप", "देखें"),
    "th": ("แอป CodeDAC อื่นๆ สำหรับ Windows", "ดู"),
    "vi": ("Ứng dụng CodeDAC khác cho Windows", "Xem"),
    "id": ("Aplikasi CodeDAC lain untuk Windows", "Lihat"),
    "ms": ("Aplikasi CodeDAC lain untuk Windows", "Lihat"),
    "fil": ("Iba pang CodeDAC app para sa Windows", "Tingnan"),
}
MS_ID = re.compile(r"apps\.microsoft\.com/detail/([A-Z0-9]+)")


def windows_apps():
    with io.open(BASE_JSON, encoding="utf-8") as f:
        base = json.load(f)
    out = []
    for app in base:
        if app.get("platform") != "windows" or app["slug"] in WIN_EXCLUDED:
            continue
        m = MS_ID.search(app.get("store") or "")
        if m and app["slug"] in WIN_PFN:
            out.append((app["slug"], m.group(1), app.get("counterpart") or ""))
    return out


def build_win_icon(slug):
    src = os.path.join(SRC_ICON_DIR, slug + ".png")
    if not os.path.exists(src):
        return None
    im = Image.open(src).convert("RGBA").resize((WIN_ICON_PX, WIN_ICON_PX), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    data = buf.getvalue()
    d = os.path.join(WIN_OUT_DIR, "icon")
    os.makedirs(d, exist_ok=True)
    out = os.path.join(d, slug + ".png")
    if not (os.path.exists(out) and open(out, "rb").read() == data):
        with open(out, "wb") as f:
            f.write(data)
    return slug + ".png", hashlib.sha256(data).hexdigest()[:12]


def main_windows():
    apps = windows_apps()
    icons = {}
    for slug, _pid, _cp in apps:
        b = build_win_icon(slug)
        if b:
            icons[slug] = b
    for loc in locales():
        with io.open(os.path.join(I18N_DIR, loc + ".json"), encoding="utf-8") as f:
            copy = json.load(f).get("apps") or {}
        entries = []
        for slug, pid, cp in apps:
            c = copy.get(slug)
            if slug not in icons or not c:
                continue
            name = (copy.get(cp) or {}).get("name") or c.get("name") or ""
            if not name:
                continue
            icon, digest = icons[slug]
            e = {"id": slug, "pid": pid, "pfn": WIN_PFN[slug], "name": name,
                 "sub": c.get(SUBTITLE_FIELD) or "", "icon": icon, "h": digest,
                 "w": WIN_WEIGHTS.get(slug, DEFAULT_WEIGHT)}
            url = page_url(loc, slug)
            if url:
                e["url"] = url
            entries.append(e)
        title, open_ = WIN_TEXT.get(loc, WIN_TEXT["en"])
        body = json.dumps({"v": 1, "title": title, "open": open_, "apps": entries},
                          ensure_ascii=False, separators=(",", ":"))
        out = os.path.join(WIN_OUT_DIR, "catalog.%s.json" % loc)
        prev = io.open(out, encoding="utf-8").read() if os.path.exists(out) else None
        if prev != body:
            with io.open(out, "w", encoding="utf-8") as f:
                f.write(body)
        print("  win catalog.%-3s %d apps / %d bytes" % (loc, len(entries), len(body.encode("utf-8"))))


if __name__ == "__main__":
    main()
    main_windows()
