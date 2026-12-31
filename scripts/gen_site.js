// =====================================================================
//  CodeDAC 다국어 사이트 생성기 (single source of truth)
//  - 데이터: scripts/apps_base.json (앱 기본정보) + i18n/<code>.json (언어별 문구)
//  - 출력:
//      /                         홈 (en = ROOT_LANG, 루트)
//      /apps/<slug>.html         앱 상세 (en)
//      /<code>/                  홈 (en 외 나머지 언어. LANGS 참고)
//      /<code>/apps/<slug>.html  앱 상세
//      /en/…                     루트로 보내는 리다이렉트 껍데기 (예전 영어 URL)
//      sitemap.xml               (hreflang 대체 링크 포함)
//  - 모든 페이지에 hreflang 대체 링크가 들어가 시장별 SEO를 지원한다.
//  사용: node scripts/gen_site.js
// =====================================================================
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const QRCode = require('qrcode');

const ROOT = path.join(__dirname, '..');
const BASE = 'https://codedac.com';
// 공개 연락처. 개인정보처리방침(i18n/privacy/*.json)에도 같은 주소가 있으니 바꿀 땐 함께.
const EMAIL = 'contact@codedac.com';
const V = '150'; // 자산 캐시 버전 (css/js/아이콘). 자산 변경 시 올릴 것.
const TODAY = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10); // 이 PC 날짜(indexnow.py --changed 와 같게)

// ---------------------------------------------------------------------
//  sitemap 의 <lastmod> — 페이지별 '실제로 바뀐 날'
//
//  빌드할 때마다 전 URL 을 오늘로 찍으면 안 된다. 구글은 lastmod 가 일관되고
//  검증 가능하게 정확할 때만 사용하고, 어긋나면 그 사이트의 lastmod 를 아예
//  믿지 않는다. 오타 하나 고친 빌드가 270개 페이지를 전부 "오늘 갱신"으로
//  둔갑시키면 신호가 무의미해진다.
//
//  그래서 렌더된 HTML 의 해시를 페이지마다 캐시(scripts/page_lastmod.json)에
//  담아 커밋해 두고, 해시가 달라진 페이지만 날짜를 오늘로 올린다.
//  자산 캐시 버전(?v=NN)은 본문 변경이 아니므로 해시 계산에서 지운다.
// ---------------------------------------------------------------------
const LASTMOD_FILE = path.join(__dirname, 'page_lastmod.json');
let LASTMOD_CACHE = {};
try { LASTMOD_CACHE = JSON.parse(fs.readFileSync(LASTMOD_FILE, 'utf8')); } catch { /* 최초 실행 */ }
const LASTMOD_NEXT = {};
const LASTMOD_BY_URL = {};
let lastmodChanged = 0;

const contentHash = (html) => crypto.createHash('sha1')
  // 꼬리말 연도는 해가 바뀌면 전 페이지가 바뀌므로 비교에서 뺀다(2026 으로 고정 — 옛 해시와 이어지게).
  .update(html.replace(/\?v=\d+/g, '').replace(/(<span id="year">)\d{4}/g, (_, y) => `${y}2026`))
  .digest('hex')
  .slice(0, 16);

// 페이지를 쓰기 직전에 호출한다. 반환값은 쓰지 않고 부수효과로 날짜를 기록한다.
function trackLastmod(url, html) {
  const h = contentHash(html);
  const prev = LASTMOD_CACHE[url];
  const date = (prev && prev.h === h) ? prev.d : TODAY;
  if (!prev || prev.h !== h) lastmodChanged++;
  LASTMOD_NEXT[url] = { h, d: date };
  LASTMOD_BY_URL[url] = date;
}

// 조직 구조화 데이터의 sameAs — 사이트 밖의 공식 채널. 채널이 늘면 여기에 추가한다.
// (Google Play 개발자 ID 는 google-play-scraper 의 developerId 로 확인한 값)
const SAME_AS = [
  'https://play.google.com/store/apps/dev?id=7664967150833158704',
  'https://www.youtube.com/@CodeDAC',
  // 2026-10-01 추가: Microsoft Store 게시자(PublisherName CodeDAC), 인스타·스레드 공식 계정.
  // "codedac" 브랜드 검색에서 사이트가 평균 3위·클릭 0 이라 공식 채널 묶음을 넓혔다.
  'https://apps.microsoft.com/search/publisher?name=CodeDAC',
  'https://www.instagram.com/codedac1/',
  'https://www.threads.com/@codedac1',
];

// GA4 측정 ID. 빈 문자열로 두면 모든 페이지에서 분석 스크립트가 빠진다.
const GA_ID = 'G-RVR49V8M2Z';

// 언어 정의 (표시 순서 = 스위처 순서). code=폴더/파일, hreflang=검색엔진용
// ogLocale: og:locale 값. Open Graph 는 언어만이 아니라 '언어_지역' 형태를 요구하므로
//           hreflang 에서 유도하지 않고 언어마다 명시한다. 페이스북이 인식하지 못하는
//           값은 무시되고 en_US 로 취급된다(필리핀어는 fil_PH 가 아니라 tl_PH 가 목록에 있다).
// dir: 쓰기 방향. 생략하면 'ltr'. css/style.css 가 논리 속성으로 반전을 처리한다.
const LANGS = [
  { code: 'ko', hreflang: 'ko', htmlLang: 'ko', ogLocale: 'ko_KR', native: '한국어' },
  { code: 'en', hreflang: 'en', htmlLang: 'en', ogLocale: 'en_US', native: 'English' },
  { code: 'ja', hreflang: 'ja', htmlLang: 'ja', ogLocale: 'ja_JP', native: '日本語' },
  { code: 'es', hreflang: 'es', htmlLang: 'es', ogLocale: 'es_ES', native: 'Español' },
  { code: 'pt', hreflang: 'pt-BR', htmlLang: 'pt-BR', ogLocale: 'pt_BR', native: 'Português' },
  { code: 'de', hreflang: 'de', htmlLang: 'de', ogLocale: 'de_DE', native: 'Deutsch' },
  { code: 'fr', hreflang: 'fr', htmlLang: 'fr', ogLocale: 'fr_FR', native: 'Français' },
  { code: 'id', hreflang: 'id', htmlLang: 'id', ogLocale: 'id_ID', native: 'Bahasa Indonesia' },
  { code: 'hi', hreflang: 'hi', htmlLang: 'hi', ogLocale: 'hi_IN', native: 'हिन्दी' },
  { code: 'vi', hreflang: 'vi', htmlLang: 'vi', ogLocale: 'vi_VN', native: 'Tiếng Việt' },
  // 앱은 간체(values-zh)만 제공하므로 hreflang에도 Hans 스크립트를 명시한다.
  { code: 'zh', hreflang: 'zh-Hans', htmlLang: 'zh-Hans', ogLocale: 'zh_CN', native: '简体中文' },
  { code: 'ru', hreflang: 'ru', htmlLang: 'ru', ogLocale: 'ru_RU', native: 'Русский' },
  { code: 'tr', hreflang: 'tr', htmlLang: 'tr', ogLocale: 'tr_TR', native: 'Türkçe' },
  { code: 'it', hreflang: 'it', htmlLang: 'it', ogLocale: 'it_IT', native: 'Italiano' },
  { code: 'pl', hreflang: 'pl', htmlLang: 'pl', ogLocale: 'pl_PL', native: 'Polski' },
  { code: 'th', hreflang: 'th', htmlLang: 'th', ogLocale: 'th_TH', native: 'ไทย' },
  // hreflang은 ISO 639-1만 받으므로 'fil'이 아니라 타갈로그의 'tl'을 쓴다.
  { code: 'fil', hreflang: 'tl', htmlLang: 'fil', ogLocale: 'tl_PH', native: 'Filipino' },
  { code: 'ar', hreflang: 'ar', htmlLang: 'ar', ogLocale: 'ar_AR', dir: 'rtl', native: 'العربية' },
  { code: 'nl', hreflang: 'nl', htmlLang: 'nl', ogLocale: 'nl_NL', native: 'Nederlands' },
  { code: 'uk', hreflang: 'uk', htmlLang: 'uk', ogLocale: 'uk_UA', native: 'Українська' },
  // 말레이어는 인도네시아어(id)와 별개 언어다. 앱도 values-ms 를 따로 갖고 있다.
  { code: 'ms', hreflang: 'ms', htmlLang: 'ms', ogLocale: 'ms_MY', native: 'Bahasa Melayu' },
];
// 루트(/)에 놓이는 언어. 나머지는 /<code>/ 아래로 간다.
// 국제 사이트의 x-default 는 루트여야 자연스러우므로 ROOT_LANG 과 XDEFAULT 는 같은 값을 쓴다.
const ROOT_LANG = 'en';
const XDEFAULT = 'en';

// 루트로 승격되기 전에 이 언어가 살던 폴더. 예전 URL(/en/…)이 이미 색인돼 있으므로
// 삭제하지 않고 0초 meta refresh 리다이렉트 껍데기를 남겨 신호를 루트로 넘긴다.
// GitHub Pages 는 정적 호스팅이라 301 을 낼 수 없고, 구글은 서버 리다이렉트가
// 불가능할 때 즉시 meta refresh 를 영구 리다이렉트로 해석한다.
const LEGACY_ROOT_DIR = 'en';

// 브라우저가 보내는 기본 언어 코드 → 사이트 폴더 코드.
// 안드로이드/iOS는 필리핀어를 'tl-PH'로도 'fil-PH'로도 보고한다.
const LANG_ALIAS = { tl: 'fil' };

// schema.org applicationCategory (slug 기준)
const APP_SCHEMA_CAT = {};
const schemaCat = (slug) => APP_SCHEMA_CAT[slug] || 'UtilitiesApplication';

// --- 데이터 로드 ---
const APPS = require('./apps_base.json');

// 홈 화면 앱 순서 = 하우스 광고 가중치 순(2026-11-27 사용자 결정 "하우스 앱 광고 가중치와 연동").
// 가중치의 정본은 build_housead.py 의 WEIGHTS/WIN_WEIGHTS 이고, 여기서는 그 산출물(카탈로그 JSON)을 읽는다.
// 그래서 가중치를 바꾸면 build_housead.py → gen_site.js 순서로 둘 다 돌려야 홈 순서도 따라온다.
// 카탈로그에 없는 앱(제외 앱 FloatCrypto+ 등)은 뒤로, 같은 가중치끼리는 apps_base.json 순서(안정 정렬).
const HOUSEAD_W = (() => {
  const w = {};
  const read = (rel) => { try { return JSON.parse(fs.readFileSync(path.join(__dirname, '..', rel), 'utf8')).apps || []; } catch { return []; } };
  const bySlugPkg = Object.fromEntries(APPS.filter((a) => a.store).map((a) => [((a.store.match(/[?&]id=([\w.]+)/) || [])[1] || ''), a.slug]));
  for (const e of read('housead/v1/catalog.en.json')) if (bySlugPkg[e.pkg]) w[bySlugPkg[e.pkg]] = e.w;
  for (const e of read('housead/win1/catalog.en.json')) w[e.id] = e.w;
  return w;
})();
const byHouseadWeight = (a, b) => (HOUSEAD_W[b.slug] ?? -1) - (HOUSEAD_W[a.slug] ?? -1);

// Google Play 지표 (fetch_store_stats.js 산출물). 없으면 지표/평점 렌더를 생략한다.
let STATS = { aggregate: {}, apps: {} };
try {
  STATS = require('./store_stats.json');
} catch {
  console.warn('(경고) scripts/store_stats.json 없음 — 지표·평점 배지 생략. `npm run fetch-stats` 로 생성하세요.');
}
// 누적 다운로드 표기 (최소 설치수 합계를 1,000 단위로 내림 → "12,000+")
const DL_TOTAL = STATS.aggregate && STATS.aggregate.totalMinInstalls || 0;
const DL_DISPLAY = DL_TOTAL >= 1000 ? (Math.floor(DL_TOTAL / 1000) * 1000).toLocaleString('en-US') + '+' : (DL_TOTAL ? DL_TOTAL + '+' : null);

// 사용 국가 수 (site_facts.json, 손으로 갱신 — Play 설치 통계의 활성 기기 1대 이상인 나라). 없으면 칸 생략.
let SITE_FACTS = {};
try { SITE_FACTS = require('./site_facts.json'); } catch { /* 없으면 국가 칸 생략 */ }
const COUNTRIES_DISPLAY = SITE_FACTS.countries ? String(SITE_FACTS.countries) : null;

// 앱별 지원 언어 수 (scan_app_langs.js 산출물). 없으면 언어 배지 생략.
let APP_LANGS = {};
try {
  APP_LANGS = require('./app_langs.json');
} catch {
  console.warn('(경고) scripts/app_langs.json 없음 — 앱 언어 배지 생략. `node scripts/scan_app_langs.js` 로 생성하세요.');
}
const langCountOf = (slug) => (APP_LANGS[slug] && APP_LANGS[slug].count) || 0;

// 앱별 개인정보 처리 현황 (scan_app_privacy.js 산출물). 개인정보처리방침의 앱별 표에 쓰인다.
let APP_PRIVACY = {};
try {
  APP_PRIVACY = require('./app_privacy.json');
} catch {
  console.warn('(경고) scripts/app_privacy.json 없음 — 개인정보처리방침의 앱별 표가 비어 보입니다. `node scripts/scan_app_privacy.js` 로 생성하세요.');
}

// 앱별 유튜브 쇼츠 (build_videos.py 산출물) — slug → {ko|en: {id, title, uploadDate}}.
// 없으면 상세 페이지의 영상 칸을 생략한다. 한국어 페이지는 ko, 나머지는 en.
let APP_VIDEOS = {};
try {
  APP_VIDEOS = require('./app_videos.json');
} catch {
  console.warn('(경고) scripts/app_videos.json 없음 — 영상 칸 생략. `py scripts/build_videos.py` 로 생성하세요.');
}
// 스크린샷 경로 — 영어는 images/shots/<slug>-N.jpg, 나머지 언어는 images/shots/<lang>/<slug>-N.jpg
// (build_assets.py 가 앱 폴더의 언어별 스토어 스크린샷으로 만든다). 그 언어 파일이 없으면 영어로 돌아간다.
const shotPath = (slug, code, n) => {
  const rel = `images/shots/${code}/${slug}-${n}.jpg`;
  return code !== 'en' && fs.existsSync(path.join(ROOT, rel)) ? `/${rel}` : `/images/shots/${slug}-${n}.jpg`;
};
const videoOf = (slug, code) => (APP_VIDEOS[slug] || {})[code === 'ko' ? 'ko' : 'en'] || null;

// 앱별 최소 OS 버전 (scan_app_reqs.js 산출물). 없으면 상세 페이지의 요구 사항 칩을 생략한다.
let APP_REQS = {};
try {
  APP_REQS = require('./app_reqs.json');
} catch {
  console.warn('(경고) scripts/app_reqs.json 없음 — 최소 OS 칩 생략. `node scripts/scan_app_reqs.js` 로 생성하세요.');
}

// 사용자 후기 (reviews.json — 손수 큐레이션한 5★ Google Play 리뷰). 없으면 섹션 생략.
let REVIEWS_BY_APP = {};
try {
  REVIEWS_BY_APP = require('./reviews.json').byApp || {};
} catch {
  console.warn('(경고) scripts/reviews.json 없음 — 후기 섹션 생략.');
}
const reviewsFor = (slug) => (REVIEWS_BY_APP[slug] || []).map((r) => ({ ...r, slug }));
const HAS_REVIEWS = Object.values(REVIEWS_BY_APP).some((a) => a && a.length);
// 홈 후기: 앱별로 번갈아 뽑되 같은 리뷰어는 한 번만, 최대 6개
function featuredReviews() {
  const lists = APPS.map((app) => reviewsFor(app.slug)).filter((l) => l.length);
  const out = [];
  const seen = new Set();
  for (let i = 0; out.length < 6 && lists.some((l) => l[i]); i++) {
    for (const l of lists) {
      const r = l[i];
      if (!r || seen.has(r.name) || out.length >= 6) continue;
      seen.add(r.name); out.push(r);
    }
  }
  return out;
}

// 앱들이 통틀어 지원하는 언어 수(합집합). 지표 스트립용.
// 예전엔 10 단위로 내려 "20+" 로 적었는데, 바로 아래 앱 카드마다 "21개 언어" 가 붙어 있어
// 숫자가 서로 어긋나 보였고 실제보다 적게 읽혔다. 정확한 수를 그대로 쓴다.
const APP_LANG_UNION = new Set();
for (const v of Object.values(APP_LANGS)) (v.codes || []).forEach((c) => APP_LANG_UNION.add(c));
const APP_LANG_DISPLAY = APP_LANG_UNION.size ? String(APP_LANG_UNION.size) : null;

// 출시된 앱 수(스토어 링크가 있는 앱). 지표 스트립과 홈 설명문(meta.desc 의 {n})이 같은 값을 쓴다.
// 설명문에 숫자를 박아 두면 앱을 추가할 때 21개 언어 파일이 한꺼번에 틀린 수를 말하게 된다.
const PUBLISHED_APPS = APPS.filter((a) => a.store).length;
const homeDesc = (ui) => String(ui['meta.desc']).replace('{n}', PUBLISHED_APPS).replace(/<[^>]+>/g, '');
const L = {};
for (const lang of LANGS) {
  const p = path.join(ROOT, 'i18n', `${lang.code}.json`);
  if (!fs.existsSync(p)) { console.warn(`(경고) i18n/${lang.code}.json 없음 — 이 언어는 건너뜀`); continue; }
  L[lang.code] = require(p);
}
const ACTIVE = LANGS.filter((l) => L[l.code]);

// 개인정보처리방침 (언어별 별도 파일)
const PRIV = {};
for (const lang of LANGS) {
  const p = path.join(ROOT, 'i18n', 'privacy', `${lang.code}.json`);
  if (fs.existsSync(p)) PRIV[lang.code] = require(p);
}
for (const code of Object.keys(PRIV)) {
  if (!Array.isArray(PRIV[code].sections)) {
    console.warn(`(경고) i18n/privacy/${code}.json 이 옛 구조(bodyHtml) — 이 언어의 개인정보처리방침은 건너뜀`);
    delete PRIV[code];
  }
}
const PRIV_ACTIVE = ACTIVE.filter((l) => PRIV[l.code]);

// 가이드(i18n/guides/<lang>.json) — "안드로이드 클립보드 기록 보는 법" 같은 '방법' 질문에 답하는 글.
// 앱 페이지는 제품 이름으로만 찾히지만, 사람과 AI 도우미는 문제로 묻는다(2026-10-14: AI 유입은 세션의
// 63% 가 주요 이벤트로 이어지는데 SNS 는 0). 언어마다 있는 글만 만든다 — 번역이 없는 언어로는 hreflang·
// 언어 메뉴·저장 언어 이동이 가지 않게 langSet 을 좁힌다.
const GUIDES = {};
for (const lang of ACTIVE) {
  const p = path.join(ROOT, 'i18n', 'guides', `${lang.code}.json`);
  if (fs.existsSync(p)) GUIDES[lang.code] = require(p);
}
const GUIDE_SLUGS = [...new Set(Object.values(GUIDES).flatMap((g) => Object.keys(g.guides)))];
const guideLangs = (slug) => ACTIVE.filter((l) => GUIDES[l.code] && GUIDES[l.code].guides[slug]);
const guidesForApp = (code, appSlug) => GUIDES[code]
  ? Object.entries(GUIDES[code].guides).filter(([, g]) => g.app === appSlug) : [];
// 가이드 모음(/guides/) — 홈에서 가이드로 가는 링크가 없어 315개가 10/19 기준 전부 '발견됨-미색인'이었다
// (2026-10-26). 머리글·바닥글에서 모든 페이지가 이곳을 가리키게 해 크롤 깊이를 줄인다.
const GUIDE_INDEX_LANGS = ACTIVE.filter((l) => GUIDES[l.code]);

// --- 유틸 ---
const escText = (s) => String(s)
  .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const escAttr = (s) => escText(s).replace(/"/g, '&quot;');

// 앱 이름은 'VolumeBooster+' 처럼 '+' 로 끝난다. RTL 문서에서 이 '+' 는 앞뒤 어느 쪽도
// 강한 방향성을 주지 않아 중립 문자로 해석되고, 문단 방향(RTL)을 따라 이름 왼쪽으로
// 밀려나 '+VolumeBooster' 로 보인다. <bdi> 로 감싸 방향을 격리한다.
// bdi 는 LTR 문서에서는 아무 효과가 없으므로 언어별 분기가 필요 없다.
const bdiName = (s) => `<bdi>${escText(s)}</bdi>`;

// 내부 링크(루트 절대경로) — 사용자 사이트(codedac1.github.io)라 / 로 시작 가능
function pathFor(code, kind, slug) {
  const dir = code === ROOT_LANG ? '/' : `/${code}/`;
  if (kind === 'home') return dir;
  if (kind === 'privacy') return `${dir}privacy.html`;
  if (kind === 'examscan') return `${dir}examscan.html`;
  if (kind === 'guide') return `${dir}guides/${slug}.html`;
  if (kind === 'guides') return `${dir}guides/`;
  return `${dir}apps/${slug}.html`;
}
// 절대 URL (canonical/hreflang/OG)
function urlFor(code, kind, slug) {
  return BASE + pathFor(code, kind, slug);
}
// 출력 파일 경로
function fileFor(code, kind, slug) {
  const dir = code === ROOT_LANG ? '' : `${code}/`;
  if (kind === 'home') return `${dir}index.html`;
  if (kind === 'privacy') return `${dir}privacy.html`;
  if (kind === 'examscan') return `${dir}examscan.html`;
  if (kind === 'guide') return `${dir}guides/${slug}.html`;
  if (kind === 'guides') return `${dir}guides/index.html`;
  return `${dir}apps/${slug}.html`;
}

// hreflang 대체 링크 블록 (langSet: 이 페이지가 존재하는 언어들)
function hreflangLinks(kind, slug, langSet) {
  const set = langSet || ACTIVE;
  const links = set.map((l) =>
    `  <link rel="alternate" hreflang="${l.hreflang}" href="${urlFor(l.code, kind, slug)}" />`
  );
  const xd = set.find((l) => l.code === XDEFAULT) || set[0];
  links.push(`  <link rel="alternate" hreflang="x-default" href="${urlFor(xd.code, kind, slug)}" />`);
  return links.join('\n');
}

// 언어 스위처 (드롭다운)
function langSwitcher(curCode, kind, slug, langSet) {
  const cur = LANGS.find((l) => l.code === curCode);
  const items = (langSet || ACTIVE).map((l) => {
    const active = l.code === curCode ? ' is-active' : '';
    // data-lang 은 폴더 코드. hreflang 에서 코드를 되짚으면 안 된다 —
    // 필리핀어의 hreflang 은 'tl' 이고 zh 는 'zh-Hans' 라, 폴더명과 어긋난다.
    return `        <a class="lang-item${active}" data-lang="${l.code}" href="${pathFor(l.code, kind, slug)}" hreflang="${l.hreflang}" lang="${l.htmlLang}">${l.native}</a>`;
  }).join('\n');
  return `<div class="lang-switch">
        <button type="button" class="lang-btn" id="langBtn" aria-haspopup="true" aria-expanded="false" aria-label="${cur.native}"><span class="lang-name">${cur.native}</span><span class="lang-code" aria-hidden="true">${cur.code.toUpperCase()}</span> <span class="caret" aria-hidden="true">▾</span></button>
        <div class="lang-menu" id="langMenu" role="menu">
${items}
        </div>
      </div>`;
}

// 파비콘 파일은 저장소 루트/images 에 둔다(원본: ReadFocus/Resource/marketing/youtube-profile-cd.png).
// 헤더·푸터 워드마크 앞의 CD 마크(파비콘과 같은 그림). 글자 로고와 나란히 읽히므로 alt 는 비운다.
const LOGO_MARK = '<img class="logo-mark" src="/images/icon-192.png" alt="" width="30" height="30" />';

// 언어별 웹폰트. 모든 언어에 Noto Sans KR 하나를 쓰면 일본어·중국어 한자가 한국식 자형으로 그려지고,
// 태국어·힌디어·아랍어는 KR 에 글자가 없어 시스템 폰트로 대체돼 한 화면 안에서 글꼴이 섞인다.
// 라틴 글자는 어느 언어에서나 같은 모양이 되도록 KR(또는 같은 계열의 JP·SC)을 앞에 두고,
// 그 뒤에 문자 전용 폰트를 둔다. 목록 순서는 css/style.css 의 :root[lang] --font-body 와 짝이다.
// Google Fonts 는 unicode-range 로 잘게 쪼개 주므로 페이지에 실제로 쓰인 글자 조각만 내려받는다.
const FONT_BY_LANG = {
  ja: ['Noto Sans JP'],
  zh: ['Noto Sans SC'],
  th: ['Noto Sans KR', 'Noto Sans Thai'],
  hi: ['Noto Sans KR', 'Noto Sans Devanagari'],
  ar: ['Noto Sans KR', 'Noto Sans Arabic'],
};
// style.css 가 쓰는 굵기(400·500·700·800·900). 800 은 예전엔 받지 않아 900 으로 대신 그려졌다.
const FONT_WEIGHTS = '400;500;700;800;900';
const fontHref = (code) => 'https://fonts.googleapis.com/css2?'
  + (FONT_BY_LANG[code] || ['Noto Sans KR']).map((f) => `family=${f.replace(/ /g, '+')}:wght@${FONT_WEIGHTS}`).join('&')
  + '&display=swap';

const FAVICON_LINKS = `<link rel="icon" href="/favicon.ico" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />`;

// 저장된 언어 선택에 따른 리다이렉트 (루트 페이지에만 삽입).
//
// 브라우저 언어만 보고 첫 방문자를 옮기지 않는다. 구글은 추정 언어에 기반한 자동
// 리다이렉트를 피하라고 권고하는데, Googlebot 은 JS 를 실행하므로 그렇게 하면
// 루트의 본문이 크롤러에게 한 번도 보이지 않을 수 있다.
// 대신 처음 온 방문자에게는 배너로 다른 언어를 제안한다(langBanner, js/site.js).
//
// 여기서 옮기는 대상은 '이전에 스스로 언어를 고른' 방문자뿐이다. 이 규칙은 사람과
// 크롤러에 똑같이 적용된다 — User-Agent 를 보지 않으므로 클로킹이 아니다.
// 크롤러는 localStorage 가 늘 비어 있어 자연히 루트 언어의 본문을 받는다.
//
// 저장값은 반드시 지원 목록과 대조한다. 언어를 빼거나 코드를 바꾸면 그 언어를
// 골라둔 사용자의 저장값이 없는 경로를 가리키게 되고, 그대로 이동하면 매 방문마다
// 404 로 보내진다. 별칭도 함께 태워, 예전 코드로 저장된 값을 현재 폴더로 옮긴다.
//
// rest: 목적지 언어에서의 동일 페이지 경로 접미사(home='' · privacy='privacy.html' · detail='apps/<slug>.html')
function storedLangRedirect(code, kind, slug, langSet) {
  if (code !== ROOT_LANG) return '';
  const rest = kind === 'home' ? '' : kind === 'privacy' ? 'privacy.html' : kind === 'examscan' ? 'examscan.html'
    : kind === 'guide' ? `guides/${slug}.html` : kind === 'guides' ? 'guides/' : `apps/${slug}.html`;
  const codes = (langSet || ACTIVE).filter((l) => l.code !== ROOT_LANG).map((l) => l.code);
  const map = Object.fromEntries(codes.map((c) => [c, c]));
  for (const [from, to] of Object.entries(LANG_ALIAS)) if (codes.includes(to)) map[from] = to;
  const supObj = JSON.stringify(map);
  // g(): 지원 목록 조회. typeof 검사로 'constructor' 같은 프로토타입 키가 걸리지 않게 한다.
  return `
  <script>(function(){try{var s=localStorage.getItem('lang'),sup=${supObj},g=function(k){return typeof sup[k]==='string'?sup[k]:0;},p=g(s);if(p)location.replace('/'+p+'/'+${JSON.stringify(rest)});}catch(e){}})();</script>`;
}

// 언어 제안 배너용 데이터. 이 페이지가 존재하는 언어들의 (문구, 경로)를 인라인으로 넘긴다.
// 배너는 방문자가 읽을 수 있는 언어, 즉 '이동할 대상 언어'로 표시되므로
// 현재 페이지 언어가 아니라 모든 언어의 문구가 필요하다.
//
// 현재 언어(cur)도 반드시 목록에 넣는다. 빼면 브라우저 1순위 언어가 이 페이지의 언어일 때
// 조회에 실패해 2순위(대개 영어)로 밀려나, 일본어 사용자가 일본어 페이지에서
// 영어 배너를 보게 된다. 목록에 넣어두고 cur 와 같으면 배너를 띄우지 않는다.
function bannerData(code, kind, slug, langSet) {
  const set = langSet || ACTIVE;
  if (set.length < 2) return '';
  const langs = {};
  for (const l of set) {
    const ui = L[l.code].ui;
    langs[l.code] = { t: ui['banner.text'], c: ui['banner.cta'], d: ui['banner.dismiss'], u: pathFor(l.code, kind, slug), r: l.dir || 'ltr' };
  }
  const payload = JSON.stringify({ cur: code, alias: LANG_ALIAS, langs });
  // </script> 가 문자열 안에서 조기 종료를 일으키지 않도록 '<' 를 이스케이프한다.
  return `  <script>window.__LANG_BANNER=${payload.replace(/</g, '\\u003c')};</script>\n`;
}

// GDPR/UK GDPR/nFADP 적용 지역. 이 지역에서만 분석 쿠키를 기본 거부한다.
// EU 27개국 + EEA(IS·LI·NO) + 영국(GB) + 스위스(CH).
const CONSENT_DENY_REGIONS = [
  'AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE',
  'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE',
  'IS', 'LI', 'NO', 'GB', 'CH',
];

// Google Analytics 4 + Consent Mode v2.
//
// 동의 배너 없이 운영하므로 gtag('consent','default')로만 권한을 선언한다.
//  - CONSENT_DENY_REGIONS: analytics_storage 거부 → 쿠키 없는 익명 핑만 전송.
//  - 그 외 지역: analytics_storage 허용 → 정상적인 사용자·세션 집계.
// region이 붙은 선언이 더 구체적이므로 전역 선언보다 우선한다(둘 다 'default').
//
// 광고 신호(ad_*)는 웹사이트에 광고가 없으므로 전 지역에서 거부한다.
//
// 주의: 전 지역을 denied로 두면 GA4는 쿠키리스 핑을 '행동 모델링' 재료로만 쓰는데,
// 모델링은 analytics_storage='granted' 사용자가 하루 1,000명 이상이어야 학습된다.
// 따라서 전역 denied 상태에서는 보고서가 영구히 비어 있게 된다.
//
// gtag('consent','default')는 반드시 gtag.js 로더보다 먼저 실행되어야 한다.
// storedLangRedirect() 뒤에 두어, 리디렉션되는 루트 페이지에서 중복 조회가 잡히지 않게 한다.
function gaSnippet() {
  if (!GA_ID) return '';
  const denied = "ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'";
  const regions = JSON.stringify(CONSENT_DENY_REGIONS).replace(/"/g, "'");
  return `
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('consent','default',{${denied},analytics_storage:'denied',functionality_storage:'denied',personalization_storage:'denied',security_storage:'granted',region:${regions}});gtag('consent','default',{${denied},analytics_storage:'granted',functionality_storage:'granted',personalization_storage:'granted',security_storage:'granted'});gtag('js',new Date());gtag('config',${JSON.stringify(GA_ID)});</script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(GA_ID)}"></script>`;
}

function headCommon(lang, { title, desc, canonical, ogImage, kind, slug, langSet }) {
  return `  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />${storedLangRedirect(lang.code, kind, slug, langSet)}${gaSnippet()}
  <script>(function(){try{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>
  <meta name="google-site-verification" content="EEOUsUwfv3SoTVMdi2dL1EePYJ9cLNKexZgbojtycc0" />
  <meta name="naver-site-verification" content="109d8df332a90f3aa9a8623c76a0876131746416" />
  <title>${escText(title)}</title>
  <meta name="description" content="${escAttr(desc)}" />
  <meta name="author" content="CodeDAC" />
  <meta name="robots" content="index, follow" />
  <meta name="theme-color" content="#2F3B59" />
  <link rel="canonical" href="${canonical}" />
${hreflangLinks(kind, slug, langSet)}

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="CodeDAC" />
  <meta property="og:locale" content="${lang.ogLocale}" />
  <meta property="og:title" content="${escAttr(title)}" />
  <meta property="og:description" content="${escAttr(desc)}" />
  <meta property="og:url" content="${canonical}" />
  <meta property="og:image" content="${ogImage}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="${escAttr(title)}" />
  <meta name="twitter:description" content="${escAttr(desc)}" />
  <meta name="twitter:image" content="${ogImage}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="${escAttr(fontHref(lang.code))}" rel="stylesheet" />
  ${FAVICON_LINKS}
  <link rel="stylesheet" href="/css/style.css?v=${V}" />`;
}

function header(code, kind, slug, ui, langSet) {
  return `  <header class="site-header" id="top">
    <div class="container nav-wrap">
      <a href="${pathFor(code, 'home')}" class="logo">${LOGO_MARK}<span class="logo-text">Code<span>DAC</span></span></a>
      <nav class="nav" id="nav">
        ${EXS[code] ? `<a class="nav-exs" href="${pathFor(code, 'examscan')}">${escText(EXS[code].nav)}</a>
        ` : ''}<a href="${pathFor(code, 'home')}#apps">${escText(ui['nav.apps'])}</a>${HAS_REVIEWS ? `
        <a href="${pathFor(code, 'home')}#reviews">${escText(ui['nav.reviews'])}</a>` : ''}
        ${GUIDES[code] ? `<a href="${pathFor(code, 'guides')}">${escText(GUIDES[code].ui.guides)}</a>
        ` : ''}<a href="${pathFor(code, 'home')}#about">${escText(ui['nav.about'])}</a>
        <a href="${pathFor(code, 'home')}#contact">${escText(ui['nav.work'])}</a>
      </nav>
      <div class="nav-right">
        <button type="button" class="theme-toggle" id="themeToggle" aria-label="${escAttr(ui['theme.toggle'])}" title="${escAttr(ui['theme.toggle'])}">
          <span class="ti-dark" aria-hidden="true">🌙</span><span class="ti-light" aria-hidden="true">☀️</span>
        </button>
      ${langSwitcher(code, kind, slug, langSet)}
        <button class="nav-toggle" id="navToggle" aria-label="menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>`;
}

function footer(code, ui) {
  return `  <footer class="site-footer">
    <div class="container footer-inner">
      <div class="footer-brand">
        <span class="logo small">${LOGO_MARK}<span class="logo-text">Code<span>DAC</span></span></span>
        <span class="footer-based">${escText(ui['footer.based'])}</span>
      </div>
      <div class="footer-right">
        <a class="footer-email" href="mailto:${EMAIL}">${EMAIL}</a>
        ${GUIDES[code] ? `<a class="footer-email" href="${pathFor(code, 'guides')}">${escText(GUIDES[code].ui.guides)}</a>
        ` : ''}${GUIDES[code] && GUIDES[code].ui.blogUrl ? `<a class="footer-email" href="${escAttr(GUIDES[code].ui.blogUrl)}" target="_blank" rel="noopener">${escText(GUIDES[code].ui.blogName)}</a>
        ` : ''}<a class="footer-email" href="${pathFor(code, 'privacy')}">${escText(ui['footer.privacy'])}</a>
        <p>&copy; <span id="year">${new Date().getFullYear()}</span> CodeDAC. All rights reserved.</p>
      </div>
    </div>
  </footer>`;
}


// 히어로 지표 스트립 (출시 앱 수 · 누적 다운로드 · 지원 언어 수 · 사용 국가 수)
// '출시 앱' 이므로 스토어 링크가 있는 앱만 센다 — 출시 준비 중인 앱(store: "")은
// 상세 페이지에 '출시 준비 중' 배지를 달고 목록에는 나오지만, 아직 출시된 앱이 아니다.
function statStrip(ui) {
  const items = [
    { num: String(PUBLISHED_APPS), label: ui['stats.apps'] },
    DL_DISPLAY ? { num: DL_DISPLAY, label: ui['stats.downloads'] } : null,
    { num: APP_LANG_DISPLAY || String(ACTIVE.length), label: ui['stats.languages'] },
    COUNTRIES_DISPLAY && ui['stats.countries'] ? { num: COUNTRIES_DISPLAY, label: ui['stats.countries'] } : null,
  ].filter(Boolean);
  // 숫자는 어느 언어에서나 왼쪽에서 오른쪽으로 읽는다. RTL 문서에서 dir 을 명시하지 않으면
  // "12,000+" 의 후행 '+' 가 중립 문자로 취급돼 숫자 왼쪽으로 밀려 "+12,000" 이 된다.
  return `      <ul class="hero-stats">
${items.map((it) => `        <li class="hstat"><span class="hstat-num" dir="ltr">${escText(it.num)}</span><span class="hstat-label">${escText(it.label)}</span></li>`).join('\n')}
      </ul>`;
}

// 후기 카드 1장 (showApp: 어느 앱 리뷰인지 표기 — 홈처럼 여러 앱이 섞일 때 true)
function reviewCard(r, code, showApp) {
  const d = L[code];
  const appName = (d.apps[r.slug] && d.apps[r.slug].name) || r.slug;
  const stars = '★'.repeat(Math.max(1, Math.min(5, r.score || 5)));
  const source = showApp ? `${bdiName(appName)} · Google Play` : 'Google Play';
  return `        <figure class="review-card">
          <div class="review-stars" aria-label="${r.score || 5} / 5">${stars}</div>
          <blockquote class="review-text">${escText(r.text)}</blockquote>
          <figcaption class="review-meta"><span class="review-name">${escText(r.name)}</span><span class="review-app">${source}</span></figcaption>
        </figure>`;
}

// 후기 섹션 (홈=여러 앱 섞음 / 상세=해당 앱만). 목록이 비면 렌더 안 함.
function reviewsSection(code, ui, list, { alt = true, showApp = true } = {}) {
  if (!list.length) return '';
  const cards = list.map((r) => reviewCard(r, code, showApp)).join('\n');
  return `
  <section class="section${alt ? ' section-alt' : ''}" id="reviews">
    <div class="container">
      <p class="section-label">REVIEWS</p>
      <h2 class="section-title">${escText(ui['reviews.title'])}</h2>
      <p class="section-lead">${escText(ui['reviews.lead'])}</p>
      <div class="reviews-grid">
${cards}
      </div>
    </div>
  </section>
`;
}

// 앱 카드 지원 언어 배지 ("🌐 51개 언어") — 언어 데이터가 있는 앱만
function langBadge(slug, ui) {
  const n = langCountOf(slug);
  if (!n) return '';
  const label = String(ui['app.langs']).replace('{n}', n);
  return `<span class="app-langs" aria-label="${escAttr(label)}"><span class="globe" aria-hidden="true">🌐</span>${escText(label)}</span>`;
}

// 스토어 버튼 문구는 배포처를 따라간다 — Windows 앱은 Microsoft Store, 나머지는 Google Play.
const storeLabel = (app, ui) => (app.platform === 'windows' ? ui['store.ms'] : ui['store']);

// 스토어 링크에 유입 계측을 붙인다. referrer 없이 열면 Play Console 에서 유입이 전부
// '탐색/기타'로 뭉개져, 사이트가 설치를 만들고 있는지조차 알 수 없다.
//   · Google Play    — install referrer 는 `&referrer=<URL 인코딩한 utm 문자열>`.
//   · Microsoft Store — utm 을 받지 않고 캠페인 ID 하나(`cid`)만 Partner Center 에 넘긴다.
// placement 는 같은 페이지 안의 어느 버튼이었는지, campaign 은 어느 로케일 페이지였는지.
const storeUrl = (app, code, placement) => {
  if (!app.store) return '';
  const sep = app.store.includes('?') ? '&' : '?';
  if (app.platform === 'windows') return `${app.store}${sep}cid=site-${placement}-${code}`;
  const ref = `utm_source=codedac_site&utm_medium=${placement}&utm_campaign=${code}`;
  return `${app.store}${sep}referrer=${encodeURIComponent(ref)}`;
};

// 데스크톱 방문자용 QR. PC 에서 Play 버튼을 누르면 Play 웹 페이지에서 멈춰 설치로 거의 이어지지 않는다.
// 휴대폰 카메라로 바로 열 수 있게 QR 을 함께 둔다. 빌드 때 인라인 SVG 로 굽는다 — 외부 스크립트·
// QR 웹 API·추적 없음. 보이는 건 CSS 가 마우스를 쓰는 넓은 화면(hover·pointer·min-width)으로만 한정한다.
// referrer 는 placement 'qr-desktop' 으로 Play 버튼(detail-hero)과 갈라 QR 로 들어온 설치를 따로 센다.
// 바탕은 테마와 무관하게 흰색 — 어두운 바탕에 밝은 모듈이면 인식 못 하는 카메라가 많다.
function qrSvg(text, label) {
  const qr = QRCode.create(text, { errorCorrectionLevel: 'M' });
  const n = qr.modules.size;
  const q = 2; // 여백(모듈 수). 나머지 여백은 흰 타일의 패딩이 맡는다.
  let d = '';
  for (let y = 0; y < n; y++) {
    // 가로로 이어진 검은 모듈은 사각형 하나로 묶는다(페이지마다 들어가니 크기를 줄인다).
    for (let x = 0; x < n; x++) {
      if (!qr.modules.get(y, x)) continue;
      let run = 1;
      while (x + run < n && qr.modules.get(y, x + run)) run++;
      d += `M${x + q} ${y + q}h${run}v1h-${run}z`;
      x += run - 1;
    }
  }
  const w = n + q * 2;
  return `<svg class="app-qr-code" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${w}" width="140" height="140" shape-rendering="crispEdges" role="img" aria-label="${escAttr(label)}"><rect width="${w}" height="${w}" fill="#fff"/><path fill="#141b2d" d="${d}"/></svg>`;
}
const qrBlock = (app, code, ui) => {
  if (app.platform === 'windows' || !app.store) return '';
  const label = ui['qr.scan'];
  return `<div class="app-qr">${qrSvg(storeUrl(app, code, 'qr-desktop'), label)}<span class="app-qr-cap">${escText(label)}</span></div>`;
};

// 플랫폼 이름. 고유명사라 번역하지 않고 모든 언어에서 그대로 쓴다(홈의 앱 그룹 제목과 같은 규칙).
const platformOf = (app) => (app.platform === 'windows' ? 'Windows' : 'Android');

// "저장하는 법" 카드의 그림. 순서는 i18n apps.<slug>.howto.steps 와 같다:
// 텍스트 선택 메뉴 → 플로팅 버블 → 위젯 저장 버튼 → 앱 열기·알림. 색은 CSS(.ha-*)가 테마별로 칠한다.
// 앱 온보딩·도움말의 같은 카드(2026-10-19 시안)를 옮긴 것이라, 그림 안의 글자는 브랜드 이름뿐이다.
const HOWTO_ART = [
  `<rect class="ha-surface" x="10" y="32" width="84" height="34" rx="6"/><rect class="ha-bar" x="18" y="39" width="68" height="5" rx="2.5"/><rect class="ha-bar" x="18" y="52" width="20" height="5" rx="2.5"/><rect class="ha-hl" x="41" y="49" width="36" height="11" rx="2"/><rect class="ha-tb" x="9" y="9" width="86" height="18" rx="9"/><rect class="ha-tb-bar" x="17" y="16" width="12" height="4" rx="2"/><rect class="ha-tb-bar" x="33" y="16" width="12" height="4" rx="2"/><text class="ha-tb-accent" x="50" y="21" font-size="8" font-weight="700">Clipboard+</text>`,
  `<rect class="ha-surface ha-edge" x="22" y="8" width="54" height="60" rx="8"/><rect class="ha-bar" x="29" y="17" width="38" height="4" rx="2"/><rect class="ha-bar" x="29" y="26" width="28" height="4" rx="2"/><rect class="ha-bar" x="29" y="35" width="34" height="4" rx="2"/><circle class="ha-ring" cx="78" cy="37" r="17"/><circle class="ha-brand" cx="78" cy="37" r="12"/><path class="ha-glyph" d="M74.5 33h7v9.5h-7z M76 31.5h4v2.5h-4z"/>`,
  `<rect class="ha-surface ha-edge" x="12" y="10" width="80" height="56" rx="10"/><path class="ha-whead" d="M22 10h60a10 10 0 0 1 10 10v6H12v-6a10 10 0 0 1 10-10z"/><rect class="ha-glyph-bar" x="19" y="16" width="26" height="4" rx="2"/><g transform="translate(70 18) scale(0.667) rotate(180) translate(-12 -12)"><path d="M4.2 19.8L13.6 10.4" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round"/><path class="ha-glyph" d="M17.1 1.9Q18.56 5.64 22.3 7.1Q18.56 8.56 17.1 12.3Q15.64 8.56 11.9 7.1Q15.64 5.64 17.1 1.9z"/></g><rect class="ha-bar" x="20" y="35" width="62" height="4" rx="2"/><rect class="ha-bar" x="20" y="45" width="46" height="4" rx="2"/><rect class="ha-bar" x="20" y="55" width="54" height="4" rx="2"/><circle class="ha-ring" cx="70" cy="18" r="11"/>`,
  `<rect class="ha-surface ha-faded" x="7" y="9" width="90" height="24" rx="8"/><rect class="ha-surface ha-edge" x="7" y="38" width="90" height="30" rx="9"/><circle class="ha-brand" cx="20" cy="53" r="7"/><text class="ha-ink" x="32" y="50" font-size="7" font-weight="700">Clipboard+</text><rect class="ha-bar" x="32" y="56" width="52" height="4" rx="2"/><circle class="ha-ring" cx="70" cy="53" r="17"/>`,
];

// 앱 상세 "저장하는 법" 섹션. i18n 에 howto 가 있는 앱(Clipboard+)만 렌더한다.
// 안드로이드 10+ 는 백그라운드에서 클립보드를 못 읽게 해, "복사한 게 다 저장되지 않는다"는 문의가
// 끊이지 않았다(2026-04 · 06 · 10). 첫 방법(텍스트 선택 메뉴)이 앱 전환 없이 언제나 저장되므로 강조한다.
function howtoSection(a) {
  const h = a.howto;
  if (!h || !Array.isArray(h.steps)) return null;
  return {
    id: 'howto', title: h.title, lead: h.lead,
    body: `<ol class="howto-grid">
${h.steps.map((st, i) => `          <li class="howto-card${i === 0 ? ' is-best' : ''}">
            <svg class="howto-art" viewBox="0 0 104 76" aria-hidden="true" focusable="false">${HOWTO_ART[i] || ''}</svg>
            <span class="howto-text">
              ${i === 0 ? `<span class="howto-best">${escText(h.best)}</span>` : ''}<span class="howto-head"><span class="howto-n" aria-hidden="true">${i + 1}</span><span class="howto-t">${escText(st.t)}</span></span>
              <span class="howto-d">${escText(st.d)}</span>
            </span>
          </li>`).join('\n')}
        </ol>`,
  };
}

// 같은 앱의 다른 플랫폼 버전으로 가는 상호 링크 (Clipboard+ ↔ Clipboard+ for Windows).
// apps_base.json 의 counterpart 가 가리키는 앱이 실제로 있을 때만 렌더한다.
//
// 링크 문구는 상대 앱의 이름과 desc — 이미 언어별로 있는 문장이라 따로 번역할 게 없고,
// 앵커 텍스트에 상대 페이지의 실제 제목이 들어가 검색엔진에도 두 페이지의 관계가 드러난다.
function counterpartSection(code, app, ui) {
  const other = APPS.find((x) => x.slug === app.counterpart);
  if (!other) return null;
  const o = L[code].apps[other.slug];
  if (!o) return null;
  return {
    title: String(ui['counterpart.title']).replace('{platform}', platformOf(other)),
    body: `<a class="counterpart" href="${pathFor(code, 'detail', other.slug)}">
        <img class="app-icon" src="/images/icons/${other.slug}.png?v=${V}" alt="${escAttr(o.name)} icon" loading="lazy" width="56" height="56" />
        <span class="cp-text">
          <span class="cp-name">${bdiName(o.name)}</span>
          <span class="cp-desc">${escText(o.desc)}</span>
        </span>
        <span class="cp-go" aria-hidden="true">&#8250;</span>
      </a>`,
  };
}

// ---------- 홈 섹션 조각 ----------

// 선 아이콘(24px 격자, stroke=currentColor). 예전엔 카드마다 이모지를 썼는데, 이모지는
// OS·브라우저마다 그림체가 달라 같은 페이지 안에서도 인상이 제각각이었다.
const ICON_PATHS = {
  phone: '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M11 18h2"/>',
  web: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/>',
  compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
  wrench: '<path d="M14.7 6.3a4 4 0 0 0-5.1 5.1L3.5 17.5l3 3 6.1-6.1a4 4 0 0 0 5.1-5.1l-2.6 2.6-2.4-.6-.6-2.4z"/>',
  bolt: '<path d="M13 2.5 4.5 13.5H11l-1 8 8.5-11H12z"/>',
  bulb: '<path d="M9.5 18h5M10.5 21h3"/><path d="M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/>',
  route: '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h7.5a3.5 3.5 0 0 0 0-7h-7a3.5 3.5 0 0 1 0-7H16"/>',
  target: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/>',
  shield: '<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.6 7.5 9.5 4.3-.9 7.5-4.9 7.5-9.5V6z"/><path d="m9 12 2 2 4-4"/>',
  loop: '<path d="M20 12a8 8 0 0 1-14.3 4.9M4 12a8 8 0 0 1 14.3-4.9"/><path d="M18.5 3.5v3.8h-3.8M5.5 20.5v-3.8h3.8"/>',
  briefcase: '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8.5 7V5.5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2V7M3 12.5h18"/>',
  spark: '<path d="M12 3.5c.6 4.2 2.3 5.9 6.5 6.5-4.2.6-5.9 2.3-6.5 6.5-.6-4.2-2.3-5.9-6.5-6.5 4.2-.6 5.9-2.3 6.5-6.5z"/><path d="M18.5 16v4M16.5 18h4"/>',
  arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  check: '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
};
const icon = (name, cls = 'ic') => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON_PATHS[name]}</svg>`;

// 플랫폼 로고(면). 앱 목록을 '어디서 받는 앱인가'로 가르는 표식이라 이름 옆에 늘 붙는다.
const PLATFORM_LOGO = {
  android: '<svg class="pl-logo" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.6 9.48 19.44 6.3a.38.38 0 1 0-.66-.38l-1.86 3.22A11.43 11.43 0 0 0 12 8.1c-1.77 0-3.43.4-4.92 1.04L5.22 5.92a.38.38 0 1 0-.66.38L6.4 9.48A10.78 10.78 0 0 0 1 18h22a10.78 10.78 0 0 0-5.4-8.52zM7 15.25a1.25 1.25 0 1 1 0-2.5 1.25 1.25 0 0 1 0 2.5zm10 0a1.25 1.25 0 1 1 0-2.5 1.25 1.25 0 0 1 0 2.5z"/></svg>',
  windows: '<svg class="pl-logo" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.4 10.2 4.4v6.9H3zM11.1 4.3 21 2.9v8.4h-9.9zM3 12.2h7.2v6.9L3 18.1zM11.1 12.2H21v8.4l-9.9-1.4z"/></svg>',
};
// 플랫폼 이름은 고유명사라 번역하지 않고 모든 언어에서 그대로 쓴다.
const PLATFORMS = [
  { key: 'android', label: 'Android', desc: 'apps.android.desc' },
  { key: 'windows', label: 'Windows', desc: 'apps.windows.desc' },
];
const platformKey = (app) => app.platform || 'android';

// 히어로 제목. 문구의 <br /> 는 예전 가운데 정렬 히어로에서 두 줄로 끊던 자리다. 지금은 워드마크 아래
// 한 줄 태그라인이라 강제 줄바꿈을 빼고 폭에 맞춰 넘기게 한다. CSS 로 <br> 만 숨기면 앞뒤 낱말이
// 붙어 버리므로("daysmarter") 문자열에서 바꾼다 — 띄어쓰기를 하지 않는 일본어·중국어는 그냥 지운다.
const NO_SPACE_LANGS = ['ja', 'zh'];
const heroTitle = (code, ui) => String(ui['hero.title']).replace(/\s*<br\s*\/?>\s*/gi, NO_SPACE_LANGS.includes(code) ? '' : ' ');

// 히어로 아이콘. 예전엔 브랜드 배너(D:\CodeDAC\Data\CodeDAC 배경2_4096.png)와 같은 순서였다.
function heroIcons(code, ui) {
  const d = L[code];
  // (2026-11-27) 하우스 광고 가중치 순 — 아래 앱 목록과 같은 순서.
  const list = APPS.filter((app) => platformKey(app) === 'android' && app.store && d.apps[app.slug])
    .sort(byHouseadWeight);
  if (!list.length) return '';
  // ExamScan 은 맨 앞(2026-11-25 사용자 요청) — 아직 Play 공개 전이라 위 목록(store 있는 앱)에 없고, 앱 상세가 아니라 전용 페이지로 간다.
  // 아이콘 images/icons/examscan.png 은 ExamScan/Resource/icon_512.png 을 256 으로 줄인 것.
  const exs = EXS[code] ? `        <li><a href="${pathFor(code, 'examscan')}" title="${escAttr(EXS[code].nav)}"><img src="/images/icons/examscan.png?v=${V}" alt="${escAttr(EXS[code].nav)}" width="84" height="84" /></a></li>
` : '';
  return `      <ul class="hero-icons" aria-label="${escAttr(ui['apps.title'])}">
${exs}${list.map((app) => {
    const name = d.apps[app.slug].name;
    return `        <li><a href="${pathFor(code, 'detail', app.slug)}" title="${escAttr(name)}"><img src="/images/icons/${app.slug}.png?v=${V}" alt="${escAttr(name)}" width="84" height="84" /></a></li>`;
  }).join('\n')}
      </ul>`;
}

// 회사 소개. 왼쪽은 한 줄 선언 + 이름 풀이 + 소개문, 오른쪽은 일하는 원칙 세 가지.
function aboutSection(ui) {
  const principles = [['target', 'c1'], ['shield', 'c2'], ['loop', 'c3']].map(([ic, k], i) => `        <li class="principle">
          <span class="pr-icon">${icon(ic)}</span>
          <div class="pr-text"><h3><span class="pr-num" aria-hidden="true">0${i + 1}</span>${escText(ui[`about.${k}.t`])}</h3><p>${escText(ui[`about.${k}.d`])}</p></div>
        </li>`).join('\n');
  return `
  <section class="section" id="about">
    <div class="container about-wrap">
      <div class="about-copy">
        <p class="section-label">ABOUT</p>
        <h2 class="section-title">${escText(ui['about.title'])}</h2>
        <p class="name-meaning">
          <span class="nm-brand">Code<span>DAC</span></span>
          <span class="nm-eq">=</span>
          <span class="nm-expand">${ui['about.meaning']}</span>
        </p>
        <p class="about-lead">${escText(ui['about.lead'])}</p>
      </div>
      <ol class="principles">
${principles}
      </ol>
    </div>
  </section>
`;
}

// 함께 만들기 섹션 (홈 전용) — 유료 프로젝트 의뢰와 무료 아이디어 제보를 나란히 둔다.
// 입구는 둘 다 '메일 한 통'이지만 비용과 결과물의 주인이 정반대라, 떨어져 있으면 방문자가
// 자기 경우가 어느 쪽인지 비교할 수 없었다. 배지가 그 차이를 한 단어로 먼저 보여 주고,
// 카드 부제(services.note / ideas.note)가 한 줄로 풀어 쓴다.
// 예전 앵커(#services · #ideas)로 들어오는 링크가 있으므로 두 카드에 그 id 를 남긴다.
//
// 정적 사이트라 받아 줄 서버가 없어 둘 다 mailto: 로 받는다 — 빈 메일창이 열리면 대개 그냥
// 닫으므로 제목과 항목 서식을 방문자 언어로 채워 둔다(본문 줄바꿈은 encodeURIComponent 가 %0A 로).
// '제보가 실제로 반영된다'는 증거 카드는 reviews.json 에서 proof:true 인 리뷰를 그대로 쓴다.
// 새 문구를 짓지 않는 것이 핵심이다 — 홈 후기에 이미 떠 있는 진짜 리뷰여야 근거가 된다.
const PROOF_REVIEW = (() => {
  for (const [slug, list] of Object.entries(REVIEWS_BY_APP)) {
    const hit = (list || []).find((r) => r.proof);
    if (hit) return { ...hit, slug };
  }
  return null;
})();

// 입력 폼 (2026-10-15). 버튼은 그대로 mailto: 링크라 JS 가 없으면 예전처럼 메일 앱이 열리고,
// JS 가 있으면 js/site.js 가 가로채 아래 <dialog> 를 띄운다. 받는 쪽은 Cloud Run site-contact
// (Data/site-contact/main.py) — 칸 이름·선택 값·예산 구간이 서버의 FIELDS/CHOICES/LABELS 와 같아야 한다.
// 자동 답장은 보내지 않는다(남의 주소로 메일을 쏘는 통로가 된다). 저장·보관은 개인정보처리방침 9항.
const CONTACT_URL = 'https://site-contact-847105046915.asia-northeast3.run.app/contact';

function workForms(code, ui, projectMail, ideaMail) {
  const t = (k) => escText(ui[`form.${k}`]);
  let n = 0;
  const id = (name) => `wf-${name}-${++n}`;
  // req: 서버 REQUIRED(Data/site-contact/main.py)와 짝. 묶음(fieldset)·선택(select)은 data-req 로 표시하고
  // js/site.js 가 [data-req] 를 한꺼번에 검사한다(라디오·체크박스 묶음은 required 속성으로 '하나 이상'을 못 건다).
  const star = (req) => (req ? ' <span class="wf-req" aria-hidden="true">*</span>' : '');
  const reqAttr = (req) => (req ? ' required aria-required="true"' : '');
  const area = (kind, name, label, rows, max, req) => {
    const i = id(name);
    return `            <div class="wf-field"${req ? ' data-req' : ''}><label for="${i}">${t(label)}${star(req)}</label><textarea id="${i}" name="${name}" rows="${rows}" maxlength="${max}"${reqAttr(req)}></textarea></div>`;
  };
  const line = (name, label, max, extra = '', req = false) => {
    const i = id(name);
    return `            <div class="wf-field"${req ? ' data-req' : ''}><label for="${i}">${t(label)}${star(req)}</label><input id="${i}" name="${name}" type="text" maxlength="${max}"${extra}${reqAttr(req)} /></div>`;
  };
  const group = (name, label, type, opts, req = false) => `            <fieldset class="wf-field wf-group"${req ? ' data-req aria-required="true"' : ''}><legend>${t(label)}${star(req)}</legend><div class="wf-opts">${opts.map(([v, txt]) => `<label class="wf-opt"><input type="${type}" name="${name}" value="${v}" /><span>${escText(txt)}</span></label>`).join('')}</div></fieldset>`;
  const select = (name, label, opts, req = false) => {
    const i = id(name);
    return `            <div class="wf-field"${req ? ' data-req' : ''}><label for="${i}">${t(label)}${star(req)}</label><select id="${i}" name="${name}"${reqAttr(req)}><option value="">${t('pick')}</option>${opts.map(([v, k]) => `<option value="${v}">${t(k)}</option>`).join('')}</select></div>`;
  };
  const common = (kind) => {
    const e = id('email'), c = id('consent');
    const priv = `<a href="${pathFor(code, 'privacy')}#email" target="_blank" rel="noopener">${t('privacy')}</a>`;
    return `${line('country', 'country', 80, ' autocomplete="country-name"', kind === 'idea')}
            <div class="wf-field"><label for="${e}">${t('email')} <span class="wf-req" aria-hidden="true">*</span></label><input id="${e}" name="email" type="email" maxlength="254" autocomplete="email" required dir="ltr" aria-describedby="${e}-h" /><p class="wf-hint" id="${e}-h">${t('email.hint')}</p></div>
            <div class="wf-hp" aria-hidden="true"><label>Website <input name="website" type="text" tabindex="-1" autocomplete="off" /></label></div>
            <label class="wf-consent" for="${c}"><input id="${c}" name="consent" type="checkbox" required /><span>${t('consent')} ${priv}</span></label>`;
  };
  // 안내(wf-status)는 버튼 **아래**. 위에 두면 안내가 뜨는 순간 버튼이 밀려 다시 누르려던 손이 빈 곳을 누른다(10/15 실측).
  const foot = (mail, btnClass) => `            <div class="wf-actions"><button type="submit" class="btn ${btnClass}">${t('send')}</button><a class="wf-mail" href="${escAttr(mail)}">${t('mail')}</a></div>
            <p class="wf-status" role="status" aria-live="polite" hidden></p>`;
  const dialog = (kind, title, badge, note, body, mail, btnClass) => `      <dialog class="work-dialog work-dialog-${kind}" id="wf-${kind}" aria-labelledby="wf-${kind}-title">
        <form class="work-form" data-kind="${kind}" data-lang="${code}" data-endpoint="${CONTACT_URL}" novalidate
              data-sending="${escAttr(ui['form.sending'])}" data-sent="${escAttr(ui['form.sent'])}" data-err="${escAttr(ui['form.err'])}"
              data-err-email="${escAttr(ui['form.err.email'])}" data-err-required="${escAttr(ui['form.err.required'])}" data-err-rate="${escAttr(ui['form.err.rate'])}" data-mailto="${EMAIL}">
          <div class="wf-head"><span class="work-badge">${escText(badge)}</span><h3 class="wf-title" id="wf-${kind}-title">${escText(title)}</h3><button type="button" class="wf-close" aria-label="${t('close')}">×</button></div>
          <p class="wf-note">${t(kind === 'project' ? 'p.note' : 'i.note')}</p>
          <p class="wf-reqnote">${t('req')}</p>
          <div class="wf-body">
${body}
${common(kind)}
          </div>
${foot(mail, btnClass)}
        </form>
      </dialog>`;
  const project = [
    area('project', 'what', 'what', 4, 3000, true),
    group('audience', 'audience', 'radio', [['me', ui['form.aud.me']], ['business', ui['form.aud.business']], ['public', ui['form.aud.public']]], true),
    area('project', 'features', 'features', 3, 2000, false),
    group('platforms', 'platforms', 'checkbox', [['android', 'Android'], ['ios', 'iOS'], ['windows', 'Windows'], ['web', ui['form.web']]], true),
    select('budget', 'budget', [['lt1k', 'b0'], ['1to3k', 'b1'], ['3to10k', 'b2'], ['gt10k', 'b3'], ['unsure', 'unsure']], true),
    line('timeline', 'timeline', 300),
    area('project', 'refs', 'refs', 2, 2000, false),
  ].join('\n');
  const idea = [
    area('idea', 'problem', 'problem', 4, 3000, true),
    area('idea', 'app', 'app', 3, 2000, false),
    area('idea', 'today', 'today', 2, 2000, false),
    group('devices', 'devices', 'checkbox', [['android', 'Android'], ['windows', 'Windows']], true),
    `            <label class="wf-consent wf-beta"><input name="beta" type="checkbox" value="yes" /><span>${t('beta')}</span></label>`,
  ].join('\n');
  return [
    dialog('project', ui['work.a.title'], ui['work.a.badge'], 'p.note', project, projectMail, 'btn-navy'),
    dialog('idea', ui['work.b.title'], ui['work.b.badge'], 'i.note', idea, ideaMail, 'btn-primary'),
  ].join('\n');
}

function workSection(code, ui) {
  const projectMail = `mailto:${EMAIL}?subject=%5BCodeDAC%5D%20Project%20inquiry&body=${encodeURIComponent(ui['services.mail.body'])}`;
  const ideaMail = `mailto:${EMAIL}`
    + '?subject=' + encodeURIComponent(ui['ideas.mail.subject'])
    + '&body=' + encodeURIComponent(ui['ideas.mail.body']);
  const item = (ic, t, desc) => `            <li><span class="wl-icon">${icon(ic)}</span><span class="wl-text"><strong>${escText(t)}</strong><span>${escText(desc)}</span></span></li>`;
  const services = [['phone', 's1'], ['web', 's2'], ['compass', 's3'], ['wrench', 's4']]
    .map(([ic, k]) => item(ic, ui[`services.${k}.t`], ui[`services.${k}.d`])).join('\n');
  const hints = [['bolt', 'c1'], ['bulb', 'c2'], ['route', 'c3']]
    .map(([ic, k]) => item(ic, ui[`ideas.${k}.t`], ui[`ideas.${k}.d`])).join('\n');
  let proof = '';
  if (PROOF_REVIEW) {
    const r = PROOF_REVIEW;
    const appName = (L[code].apps[r.slug] && L[code].apps[r.slug].name) || r.slug;
    const score = Math.max(1, Math.min(5, r.score || 5));
    proof = `
          <figure class="work-proof">
            <figcaption class="work-proof-label">${escText(ui['ideas.proof'])}</figcaption>
            <blockquote>${escText(r.text)}</blockquote>
            <p class="work-proof-meta"><span class="review-stars" aria-label="${score} / 5">${'★'.repeat(score)}</span><span>${escText(r.name)} · ${bdiName(appName)}</span></p>
          </figure>`;
  }
  return `
  <section class="section section-alt" id="contact">
    <div class="container">
      <div class="section-head-center">
        <p class="section-label">BUILD WITH US</p>
        <h2 class="section-title">${escText(ui['work.title'])}</h2>
        <p class="section-lead">${escText(ui['work.lead'])}</p>
        <p class="work-pick">${escText(ui['work.pick'])}</p>
      </div>
      <div class="work-grid">
        <article class="work-card work-project" id="services">
          <div class="work-top"><span class="work-icon">${icon('briefcase')}</span><span class="work-badge">${escText(ui['work.a.badge'])}</span></div>
          <h3 class="work-title">${escText(ui['work.a.title'])}</h3>
          <p class="work-desc">${escText(ui['services.note'])}</p>
          <p class="work-list-label">${escText(ui['work.a.list'])}</p>
          <ul class="work-list">
${services}
          </ul>
          <a href="${escAttr(projectMail)}" class="btn btn-navy work-btn" data-form="wf-project" aria-haspopup="dialog">${escText(ui['services.cta'])}${icon('arrow', 'ic ic-flip')}</a>
        </article>
        <article class="work-card work-idea" id="ideas">
          <div class="work-top"><span class="work-icon">${icon('spark')}</span><span class="work-badge">${escText(ui['work.b.badge'])}</span></div>
          <h3 class="work-title">${escText(ui['work.b.title'])}</h3>
          <p class="work-desc">${escText(ui['ideas.note'])}</p>
          <p class="work-list-label">${escText(ui['work.b.list'])}</p>
          <ul class="work-list">
${hints}
          </ul>${proof}
          <a href="${escAttr(ideaMail)}" class="btn btn-primary work-btn" data-form="wf-idea" aria-haspopup="dialog">${escText(ui['ideas.cta'])}${icon('arrow', 'ic ic-flip')}</a>
        </article>
      </div>
${workForms(code, ui, projectMail, ideaMail)}
      <!-- 폼이 안 될 때(서버 장애·차단 등)도 떠나지 않도록 주소를 한 번에 복사할 수 있게 둔다(js/site.js). -->
      <p class="work-mail">${escText(ui['work.mail.hint2'])}
        <button type="button" class="copy-mail" data-copy="${EMAIL}" data-copied="${escAttr(ui['work.mail.copied'])}"><span class="cm-addr" dir="ltr">${EMAIL}</span><span class="cm-label" aria-live="polite">${escText(ui['work.mail.copy'])}</span></button>
      </p>
    </div>
  </section>
`;
}

// ---------- ExamScan (2026-11-25 사용자 요청: 다른 앱과 다른 섹션으로 주목) ----------
// 개인 앱 목록(카드)과 섞지 않는다 — 고객이 학교·기관이라 읽는 사람과 목적(도입 문의)이 다르다.
// 홈 히어로 바로 아래 어두운 띠(examscanBand) + 전용 페이지(/examscan.html, 21개 언어) + 기관 문의 폼(kind=org).
// 문구: i18n/examscan/<lang>.json. Play 버튼은 히어로·개인 요금 칸(2026-12-23, 12-11 공개 뒤 추가).
// 특허는 출원번호까지만(청구항·세부 방식은 쓰지 않는다). 탐지율 숫자는 실측 보고서 전까지 넣지 않는다.
const EXS_APP = { store: 'https://play.google.com/store/apps/details?id=com.codedac.examscan' };
const EXS = {};
for (const lang of ACTIVE) {
  const p = path.join(ROOT, 'i18n', 'examscan', `${lang.code}.json`);
  if (fs.existsSync(p)) EXS[lang.code] = require(p);
}
const EXS_ACTIVE = ACTIVE.filter((l) => EXS[l.code]);
const EXS_SHOTS = [1, 2, 4, 7]; // 스토어 스크린샷 중 한눈에·경고·찾기·기록(8 한계 화면은 11/25 사용자 결정으로 뺌)(ExamScan/store/screenshots, scripts/build_examscan_assets.py)
const exsShot = (code, n) => {
  const own = path.join(ROOT, 'images', 'examscan', code, `${n}.webp`);
  return `/images/examscan/${fs.existsSync(own) ? code : 'en'}/${n}.webp`;
};

function examscanBand(code) {
  const x = EXS[code];
  if (!x) return '';
  const t = (k) => escText(x[k]);
  return `
  <section class="exs-band" id="examscan" aria-labelledby="exs-band-title">
    <div class="container exs-band-inner">
      <div class="exs-band-copy">
        <p class="exs-badge"><span class="exs-dot" aria-hidden="true"></span>${t('band.badge')}</p>
        <h2 class="exs-band-title" id="exs-band-title">${t('band.title')}</h2>
        <p class="exs-band-desc">${t('band.desc')}</p>
        <ul class="exs-facts">${['facts.1', 'facts.2', 'facts.3', 'facts.4'].map((k) => `<li>${icon('check')}${t(k)}</li>`).join('')}</ul>
        <div class="exs-actions">
          <a class="btn exs-btn-main" href="${pathFor(code, 'examscan')}#inquiry">${t('band.cta')}${icon('arrow', 'ic ic-flip')}</a>
          <a class="btn exs-btn-ghost" href="${pathFor(code, 'examscan')}">${t('band.more')}</a>
        </div>
      </div>
      <a class="exs-band-art" href="${pathFor(code, 'examscan')}" tabindex="-1" aria-hidden="true">
        <img src="${exsShot(code, 1)}?v=${V}" alt="" loading="lazy" width="270" height="480" />
        <img src="${exsShot(code, 2)}?v=${V}" alt="" loading="lazy" width="270" height="480" />
      </a>
    </div>
  </section>`;
}

// 기관 문의 폼 — 서버 kind "org"(Data/site-contact/main.py FIELDS/REQUIRED/CHOICES 와 칸 이름·값이 같아야 한다).
// 공통 칸(이메일·동의·함정 칸·안내)은 work 폼과 같은 모양이라 js/site.js 의 같은 처리를 탄다.
function orgForm(code, ui, x) {
  const t = (k) => escText(ui[`form.${k}`]);
  const xt = (k) => escText(x[k]);
  const mail = `mailto:${EMAIL}?subject=${encodeURIComponent(`[${x.nav}] Institution inquiry`)}`;
  let n = 0;
  const id = (name) => `of-${name}-${++n}`;
  const star = ' <span class="wf-req" aria-hidden="true">*</span>';
  const line = (name, label, max, req, extra = '') => {
    const i = id(name);
    return `            <div class="wf-field"${req ? ' data-req' : ''}><label for="${i}">${escText(label)}${req ? star : ''}</label><input id="${i}" name="${name}" type="text" maxlength="${max}"${extra}${req ? ' required aria-required="true"' : ''} /></div>`;
  };
  const select = (name, label, opts) => {
    const i = id(name);
    return `            <div class="wf-field" data-req><label for="${i}">${escText(label)}${star}</label><select id="${i}" name="${name}" required aria-required="true"><option value="">${t('pick')}</option>${opts.map(([v, k]) => `<option value="${v}">${xt(k)}</option>`).join('')}</select></div>`;
  };
  const msg = id('message'), e = id('email'), c = id('consent');
  const priv = `<a href="${pathFor(code, 'privacy')}#email" target="_blank" rel="noopener">${t('privacy')}</a>`;
  return `      <dialog class="work-dialog work-dialog-org" id="wf-org" aria-labelledby="wf-org-title">
        <form class="work-form" data-kind="org" data-lang="${code}" data-endpoint="${CONTACT_URL}" novalidate
              data-sending="${escAttr(ui['form.sending'])}" data-sent="${escAttr(ui['form.sent'])}" data-err="${escAttr(ui['form.err'])}"
              data-err-email="${escAttr(ui['form.err.email'])}" data-err-required="${escAttr(ui['form.err.required'])}" data-err-rate="${escAttr(ui['form.err.rate'])}" data-mailto="${EMAIL}">
          <div class="wf-head"><span class="work-badge">${xt('form.badge')}</span><h3 class="wf-title" id="wf-org-title">${xt('form.title')}</h3><button type="button" class="wf-close" aria-label="${t('close')}">×</button></div>
          <p class="wf-note">${xt('form.note')}</p>
          <p class="wf-reqnote">${t('req')}</p>
          <div class="wf-body">
${line('org', x['form.org'], 200, true, ' autocomplete="organization"')}
${select('orgtype', x['form.orgtype'], [['school', 'form.type.school'], ['office', 'form.type.office'], ['univ', 'form.type.univ'], ['cert', 'form.type.cert'], ['academy', 'form.type.academy'], ['other', 'form.type.other']])}
${select('count', x['form.count'], [['1to4', 'form.count.c1'], ['5to9', 'form.count.c2'], ['10to29', 'form.count.c3'], ['30plus', 'form.count.c4'], ['unsure', 'form.count.c5']])}
${line('schedule', x['form.schedule'], 300, false)}
            <div class="wf-field"><label for="${msg}">${xt('form.message')}</label><textarea id="${msg}" name="message" rows="3" maxlength="3000"></textarea></div>
${line('name', x['form.name'], 100, false, ' autocomplete="name"')}
${line('phone', x['form.phone'], 40, false, ' autocomplete="tel" inputmode="tel" dir="ltr"')}
${line('country', ui['form.country'], 80, false, ' autocomplete="country-name"')}
            <div class="wf-field"><label for="${e}">${t('email')}${star}</label><input id="${e}" name="email" type="email" maxlength="254" autocomplete="email" required dir="ltr" aria-describedby="${e}-h" /><p class="wf-hint" id="${e}-h">${t('email.hint')}</p></div>
            <div class="wf-hp" aria-hidden="true"><label>Website <input name="website" type="text" tabindex="-1" autocomplete="off" /></label></div>
            <label class="wf-consent" for="${c}"><input id="${c}" name="consent" type="checkbox" required /><span>${t('consent')} ${priv}</span></label>
          </div>
            <div class="wf-actions"><button type="submit" class="btn btn-navy">${t('send')}</button><a class="wf-mail" href="${escAttr(mail)}">${t('mail')}</a></div>
            <p class="wf-status" role="status" aria-live="polite" hidden></p>
        </form>
      </dialog>`;
}

// '잡기 어렵거나 못 잡는 것' 칸은 뺐다(2026-11-25 사용자 결정) — 살필 수 있는 것만 보인다(FAQ 의 한계 항목도 같은 날 뺐다).
// i18n 의 detect.no.* · detect.title(옛 제목)은 되살릴 때 쓰려고 남겨 둔다.
function buildExamScan(lang) {
  const code = lang.code;
  const ui = L[code].ui;
  const x = EXS[code];
  const t = (k) => escText(x[k]);
  const canonical = urlFor(code, 'examscan');
  const mail = `mailto:${EMAIL}?subject=${encodeURIComponent(`[${x.nav}] Institution inquiry`)}`;
  const cta = (cls, k) => `<a class="btn ${cls}" href="${escAttr(mail)}" data-form="wf-org" aria-haspopup="dialog">${t(k)}${icon('arrow', 'ic ic-flip')}</a>`;
  const play = (cls, placement) => `<a class="btn ${cls}" href="${escAttr(storeUrl(EXS_APP, code, placement))}" target="_blank" rel="noopener">${escText(storeLabel(EXS_APP, ui))}</a>`;
  const card = (ic, a, b) => `          <article class="exs-card"><span class="exs-card-ic">${icon(ic)}</span><h3>${t(a)}</h3><p>${t(b)}</p></article>`;
  const step = (i) => `          <li class="exs-step"><span class="exs-step-n" dir="ltr">${i}</span><div><h3>${t(`how.s${i}.t`)}</h3><p>${t(`how.s${i}.d`)}</p></div></li>`;
  const li = (k, ic) => `<li>${icon(ic)}<span>${t(k)}</span></li>`;
  const faqs = [1, 2, 4].filter((i) => x[`faq.${i}.q`]); // faq.3('100% 잡을 수 있나요?')은 뺐다(2026-11-25 사용자 결정, 문구는 i18n 에 남김)
  const faqLd = {
    '@context': 'https://schema.org', '@type': 'FAQPage',
    mainEntity: faqs.map((i) => ({ '@type': 'Question', name: x[`faq.${i}.q`], acceptedAnswer: { '@type': 'Answer', text: x[`faq.${i}.a`] } })),
  };
  const appLd = {
    '@context': 'https://schema.org', '@type': 'SoftwareApplication',
    name: x.nav, operatingSystem: 'Android', applicationCategory: 'EducationalApplication',
    description: x['meta.desc'], url: canonical, publisher: { '@type': 'Organization', name: 'CodeDAC', url: `${BASE}/` },
  };
  const ogImage = fs.existsSync(path.join(ROOT, 'images', 'og', 'examscan.png')) ? `${BASE}/images/og/examscan.png` : `${BASE}${exsShot(code, 1)}`;
  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title: x['meta.title'], desc: x['meta.desc'], canonical, ogImage, kind: 'examscan', langSet: EXS_ACTIVE })}
  <script type="application/ld+json">
${JSON.stringify(appLd, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(faqLd, null, 2)}
  </script>
</head>
<body class="exs-page">
${header(code, 'examscan', undefined, ui, EXS_ACTIVE)}

  <section class="exs-hero">
    <div class="container exs-hero-inner">
      <div class="exs-hero-copy">
        <p class="exs-badge"><span class="exs-dot" aria-hidden="true"></span>${t('hero.badge')}</p>
        <h1>${x['hero.title'].split('\n').map(escText).join('<br />')}</h1>
        <p class="exs-hero-sub">${t('hero.sub')}</p>
        <div class="exs-actions">
          ${cta('exs-btn-main', 'hero.cta1')}
          ${play('exs-btn-ghost', 'examscan-hero')}
          <a class="btn exs-btn-ghost" href="#how">${t('hero.cta2')}</a>
        </div>
        <p class="exs-hero-note">${t('hero.note')}</p>
        <ul class="exs-facts">${['facts.1', 'facts.2', 'facts.3', 'facts.4'].map((k) => `<li>${icon('check')}${t(k)}</li>`).join('')}</ul>
      </div>
      <div class="exs-hero-art" aria-hidden="true">
        <img src="${exsShot(code, 1)}?v=${V}" alt="" width="270" height="480" />
        <img src="${exsShot(code, 2)}?v=${V}" alt="" width="270" height="480" />
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <p class="section-label">${t('problem.label')}</p>
      <h2 class="section-title">${t('problem.title')}</h2>
      <p class="section-lead">${t('problem.lead')}</p>
      <div class="exs-cards">
${card('target', 'problem.c1.t', 'problem.c1.d')}
${card('briefcase', 'problem.c2.t', 'problem.c2.d')}
${card('route', 'problem.c3.t', 'problem.c3.d')}
      </div>
    </div>
  </section>

  <section class="section section-alt" id="how">
    <div class="container">
      <p class="section-label">${t('how.label')}</p>
      <h2 class="section-title">${t('how.title')}</h2>
      <ol class="exs-steps">
${[1, 2, 3].map(step).join('\n')}
      </ol>
      <h3 class="exs-sub">${t('shots.title')}</h3>
      <div class="exs-shots">
${EXS_SHOTS.map((n, i) => `        <img class="shot" src="${exsShot(code, n)}?v=${V}" alt="${escAttr(x['shot.alt'])} ${i + 1}" loading="lazy" width="270" height="480" data-idx="${i}" />`).join('\n')}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <p class="section-label">WHAT IT WATCHES</p>
      <h2 class="section-title">${t('detect.yes.title')}</h2>
      <p class="section-lead">${t('detect.lead')}</p>
      <div class="exs-detect exs-detect-one">
        <div class="exs-detect-col exs-yes"><ul>${[1, 2, 3, 4, 5].map((i) => li(`detect.yes.${i}`, 'check')).join('')}</ul></div>
      </div>
    </div>
  </section>

  <section class="section section-alt">
    <div class="container">
      <p class="section-label">${t('record.label')}</p>
      <h2 class="section-title">${t('record.title')}</h2>
      <div class="exs-cards exs-cards-4">
${card('shield', 'record.1.t', 'record.1.d')}
${card('compass', 'record.2.t', 'record.2.d')}
${card('phone', 'record.3.t', 'record.3.d')}
${card('spark', 'record.4.t', 'record.4.d')}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="exs-patent">
        <span class="exs-patent-ic">${icon('shield')}</span>
        <div>
          <p class="section-label">${t('patent.label')}</p>
          <h2 class="exs-patent-title">${t('patent.title')}</h2>
          <p>${t('patent.desc')}</p>
          <p class="exs-patent-no" dir="auto">${t('patent.no')}</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-alt" id="inquiry">
    <div class="container">
      <p class="section-label">${t('price.label')}</p>
      <h2 class="section-title">${t('price.title')}</h2>
      <div class="exs-prices">
        <article class="exs-price"><h3>${t('price.personal.t')}</h3><p class="exs-price-v">${t('price.personal.price')}</p><p>${t('price.personal.d')}</p>${play('exs-btn-main', 'examscan-price')}</article>
        <article class="exs-price exs-price-org"><h3>${t('price.org.t')}</h3><p class="exs-price-v">${t('price.org.price')}</p><p>${t('price.org.d')}</p>${cta('exs-btn-main', 'price.org.cta')}</article>
      </div>
${orgForm(code, ui, x)}
      <p class="work-mail">${escText(ui['work.mail.hint2'])}
        <button type="button" class="copy-mail" data-copy="${EMAIL}" data-copied="${escAttr(ui['work.mail.copied'])}"><span class="cm-addr" dir="ltr">${EMAIL}</span><span class="cm-label" aria-live="polite">${escText(ui['work.mail.copy'])}</span></button>
      </p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <h2 class="section-title">${t('faq.title')}</h2>
      <div class="faq-list">
${faqs.map((i) => `        <div class="faq-item"><p class="faq-q">${t(`faq.${i}.q`)}</p><p class="faq-a">${t(`faq.${i}.a`)}</p></div>`).join('\n')}
      </div>
    </div>
  </section>
${footer(code, ui)}

  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lb-close" id="lbClose" aria-label="close">&times;</button>
    <button class="lb-nav lb-prev" id="lbPrev" aria-label="previous">&#8249;</button>
    <img class="lb-img" id="lbImg" alt="" />
    <button class="lb-nav lb-next" id="lbNext" aria-label="next">&#8250;</button>
  </div>

${bannerData(code, 'examscan', null, EXS_ACTIVE)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// ---------- 홈 페이지 ----------
function buildHome(lang) {
  const code = lang.code;
  const d = L[code];
  const ui = d.ui;
  const canonical = urlFor(code, 'home');

  const cardHtml = (app) => {
    const a = d.apps[app.slug];
    const cardShots = Math.min(app.shots, 3); // 홈 카드는 3장까지만(상세 페이지는 전량)
    const shotsHtml = cardShots ? `
          <div class="app-shots">
${Array.from({ length: cardShots }, (_, i) =>
      `            <img class="shot" src="${shotPath(app.slug, code, i + 1)}?v=${V}" alt="${escAttr(a.name)} ${escAttr(ui['screenshots'])} ${i + 1}" loading="lazy" data-idx="${i}" />`).join('\n')}
          </div>` : '';
    const store = app.store
      ? `<a class="app-link" href="${escAttr(storeUrl(app, code, 'home-card'))}" target="_blank" rel="noopener">${escText(storeLabel(app, ui))}</a>`
      : '';
    // 같은 앱의 다른 플랫폼 버전이 있으면 카드에서 바로 건너갈 수 있게 한다.
    // 문구는 상세 페이지의 상호 링크 제목(counterpart.title)을 그대로 쓴다.
    const other = app.counterpart && APPS.find((x) => x.slug === app.counterpart);
    const also = other && d.apps[other.slug] ? `
          <a class="app-also app-also-${platformKey(other)}" href="${pathFor(code, 'detail', other.slug)}">${PLATFORM_LOGO[platformKey(other)]}<span>${escText(String(ui['counterpart.title']).replace('{platform}', platformOf(other)))}</span></a>` : '';
    return `          <article class="app-card">
            <div class="app-head">
              <img class="app-icon" src="/images/icons/${app.slug}.png?v=${V}" alt="${escAttr(a.name)} icon" loading="lazy" width="56" height="56" />
              <div class="app-meta"><h4><a href="${pathFor(code, 'detail', app.slug)}">${bdiName(a.name)}</a></h4><span class="app-meta-row"><span class="app-tag">${escText(a.tag)}</span>${langBadge(app.slug, ui)}</span></div>
            </div>
            <p class="app-desc">${escText(a.desc)}</p>${also}${shotsHtml}
            <div class="app-links"><a class="app-more" href="${pathFor(code, 'detail', app.slug)}">${escText(ui['card.detail'])}</a>${store}</div>
          </article>`;
  };

  // 폰 앱과 데스크톱 앱은 설치처도 쓰는 환경도 달라, 한 목록에 섞으면 읽는 사람이 헷갈린다.
  // 플랫폼마다 로고·설치처·앱 수를 단 머리와 옅은 플랫폼 색 패널로 묶어 경계를 분명히 한다.
  // 그룹이 하나뿐이면 머리와 패널을 빼고 카드만 둔다 — 앱이 한 종류뿐일 땐 구분이 군더더기다.
  const groups = PLATFORMS
    .map((p) => ({ ...p, list: APPS.filter((app) => platformKey(app) === p.key).sort(byHouseadWeight) }))
    .filter((g) => g.list.length);
  const multi = groups.length > 1;
  const platformJump = multi ? `
        <nav class="platform-jump" aria-label="${escAttr(ui['apps.title'])}">
${groups.map((g) => `          <a class="pj pj-${g.key}" href="#apps-${g.key}">${PLATFORM_LOGO[g.key]}<span>${g.label}</span><span class="pj-n" dir="ltr">${g.list.length}</span></a>`).join('\n')}
        </nav>` : '';
  const appGroups = multi
    ? groups.map((g) => `      <div class="platform platform-${g.key}" id="apps-${g.key}">
        <div class="platform-head">
          <span class="platform-logo">${PLATFORM_LOGO[g.key]}</span>
          <div class="platform-text"><h3 class="platform-name">${g.label}</h3><p class="platform-desc">${escText(ui[g.desc])}</p></div>
          <span class="platform-count">${escText(String(ui['apps.count']).replace('{n}', g.list.length))}</span>
        </div>
        <div class="app-grid">
${g.list.map(cardHtml).join('\n')}
        </div>
      </div>`).join('\n')
    : `      <div class="app-grid">
${groups.flatMap((g) => g.list).map(cardHtml).join('\n')}
      </div>`;

  const orgLd = {
    '@context': 'https://schema.org', '@type': 'Organization',
    name: 'CodeDAC', alternateName: '코드댁', url: `${BASE}/`,
    // 로고는 정사각형이어야 한다 — 가로 배너(og-image)를 넣으면 검색 결과의 로고 자리에서 잘린다.
    logo: `${BASE}/images/logo-512.png`, image: `${BASE}/images/og-image.png`,
    // 같은 회사의 공식 채널. 검색엔진이 사이트와 스토어 개발자 페이지를 한 조직으로 묶는다.
    sameAs: SAME_AS,
    email: EMAIL, slogan: 'Code-based Development And Consulting',
    description: homeDesc(ui),
    contactPoint: { '@type': 'ContactPoint', email: EMAIL, contactType: 'customer support' },
  };
  // 검색 결과의 사이트 이름을 "CodeDAC" 으로 고정한다(Google 은 홈의 WebSite.name 을 쓴다).
  const siteLd = {
    '@context': 'https://schema.org', '@type': 'WebSite',
    name: 'CodeDAC', alternateName: ['코드댁', 'codedac.com'], url: `${BASE}/`,
    inLanguage: lang.htmlLang,
  };


  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title: ui['meta.title'], desc: homeDesc(ui), canonical, ogImage: `${BASE}/images/og-image.png`, kind: 'home' })}
  <script type="application/ld+json">
${JSON.stringify(orgLd, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(siteLd, null, 2)}
  </script>
</head>
<body>
${header(code, 'home', undefined, ui)}

  <section class="hero">
    <div class="hero-rings" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
    <div class="container hero-inner">
      <div class="hero-copy">
        <p class="hero-brand" dir="ltr">Code<span>DAC</span></p>
        <h1>${heroTitle(code, ui)}</h1>
        <p class="hero-sub">${ui['hero.sub']}</p>
        <div class="hero-actions">
          <a href="#apps" class="btn btn-primary">${escText(ui['hero.cta1'])}</a>
          <a href="#contact" class="btn btn-glass">${escText(ui['hero.cta2'])}</a>
        </div>
      </div>
${heroIcons(code, ui)}
    </div>
    <div class="container">
${statStrip(ui)}
    </div>
  </section>
${examscanBand(code)}
  <section class="section" id="apps">
    <div class="container">
      <div class="apps-head">
        <div>
          <p class="section-label">OUR APPS</p>
          <h2 class="section-title">${escText(ui['apps.title'])}</h2>
          <p class="section-lead">${escText(ui['apps.lead'])}</p>
        </div>${platformJump}
      </div>
${appGroups}
    </div>
  </section>
${reviewsSection(code, ui, featuredReviews(), { alt: true, showApp: true })}
${aboutSection(ui)}
${workSection(code, ui)}
${footer(code, ui)}

  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lb-close" id="lbClose" aria-label="close">&times;</button>
    <button class="lb-nav lb-prev" id="lbPrev" aria-label="previous">&#8249;</button>
    <img class="lb-img" id="lbImg" alt="" />
    <button class="lb-nav lb-next" id="lbNext" aria-label="next">&#8250;</button>
  </div>

${bannerData(code, 'home', null, ACTIVE)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// 앱 상세 공유 이미지. scripts/make_og.py 가 만든 가로형(1200x630) 카드가 있으면 그것을 쓴다.
// 없으면 첫 스크린샷으로 돌아가는데, 세로 이미지라 가로 미리보기 카드에서 가운데만 잘린다.
const detailOgImage = (app, fallback) =>
  (fs.existsSync(path.join(ROOT, 'images', 'og', `${app.slug}.png`)) ? `${BASE}/images/og/${app.slug}.png` : fallback);

// ---------- 앱 상세 페이지 ----------

// 스토어 이름. 고유명사라 번역하지 않는다(모바일 하단 설치 막대의 버튼 글자로도 쓴다).
const STORE_NAME = { android: 'Google Play', windows: 'Microsoft Store' };

// 최소 OS (scan_app_reqs.js 산출물). 'Android 12+' 처럼 고유명사와 숫자뿐이라 모든 언어에서 그대로 쓴다.
const reqLabel = (slug) => (APP_REQS[slug] && APP_REQS[slug].label) || '';

// 앱별 다운로드 수는 상세 페이지에 표시하지 않는다(2026-12-23 사용자 결정). 홈의 전체 합계만 남긴다.

// 개요(long)를 2~3 문단으로 나눈다. 원문은 문단 구분 없이 한 문자열이라 580자가 한 덩어리로 보였다.
// 끊는 자리는 문장 끝(. ! ? । 다음 공백, 또는 。！？)이고, 전체를 고르게 나누는 위치에 가장 가까운 곳을 고른다.
// 문장 부호로 끝을 표시하지 않는 태국어처럼 끊을 자리가 부족하면 나누지 않고 그대로 둔다.
function paragraphsOf(text) {
  const s = String(text);
  const cuts = [];
  for (let i = 0; i < s.length - 1; i++) {
    const ch = s[i];
    if ('。！？'.includes(ch)) cuts.push(i + 1);
    else if ('.!?।'.includes(ch) && /\s/.test(s[i + 1])) cuts.push(i + 1);
  }
  if (cuts.length < 3) return [s];
  const parts = Math.min(3, Math.max(2, Math.round(s.length / 280)));
  const out = [];
  let start = 0;
  for (let p = 1; p < parts; p++) {
    const target = (s.length * p) / parts;
    const cut = cuts.filter((c) => c > start + 40 && c < s.length - 40)
      .reduce((best, c) => (Math.abs(c - target) < Math.abs(best - target) ? c : best), Infinity);
    if (!Number.isFinite(cut)) break;
    out.push(s.slice(start, cut).trim());
    start = cut;
  }
  out.push(s.slice(start).trim());
  return out.filter(Boolean);
}

// 페이지 끝의 '다른 앱' 카드. 같은 플랫폼 앱을 먼저, 이 앱의 다음 순서부터 돌려 가며 고른다 —
// 늘 목록 맨 앞의 앱만 뽑으면 13개 페이지가 같은 네 앱으로만 링크를 몰아준다.
// 상대 플랫폼 버전은 바로 위 상호 링크 카드에 이미 있으므로 뺀다.
function relatedApps(app, n = 4) {
  const pool = APPS.filter((x) => x.store && x.slug !== app.slug && x.slug !== app.counterpart);
  const at = APPS.indexOf(app);
  const rotate = (list) => {
    const i = list.findIndex((x) => APPS.indexOf(x) > at);
    return i <= 0 ? list : [...list.slice(i), ...list.slice(0, i)];
  };
  const same = rotate(pool.filter((x) => platformKey(x) === platformKey(app)));
  const other = pool.filter((x) => platformKey(x) !== platformKey(app));
  return [...same, ...other].slice(0, n);
}

function buildDetail(lang, app) {
  const code = lang.code;
  const d = L[code];
  const ui = d.ui;
  const a = d.apps[app.slug];
  const canonical = urlFor(code, 'detail', app.slug);
  const iconAbs = `${BASE}/images/icons/${app.slug}.png`;
  const os = platformOf(app);
  const plat = platformKey(app);

  const shotAbs = [];
  for (let i = 1; i <= app.shots; i++) shotAbs.push(`${BASE}${shotPath(app.slug, code, i)}`);

  // 별점(aggregateRating)은 넣지 않는다. 구글은 페이지에 보이지 않는 평점 마크업을 금지하는데,
  // 이 페이지는 스토어 평점을 화면에 띄우지 않는다(표본이 적은 3점대 평점은 설치를 망설이게 한다).
  const ldApp = {
    '@context': 'https://schema.org', '@type': 'SoftwareApplication',
    name: a.name, operatingSystem: os, applicationCategory: schemaCat(app.slug),
    description: a.long, image: iconAbs, url: canonical,
    inLanguage: lang.hreflang,
    author: { '@type': 'Organization', name: 'CodeDAC', url: `${BASE}/` },
    publisher: { '@type': 'Organization', name: 'CodeDAC', url: `${BASE}/` },
    offers: { '@type': 'Offer', price: '0', priceCurrency: 'USD' },
  };
  if (reqLabel(app.slug)) ldApp.softwareRequirements = reqLabel(app.slug);
  if (shotAbs.length) ldApp.screenshot = shotAbs;
  if (app.store) ldApp.installUrl = app.store;

  const ldBreadcrumb = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'CodeDAC', item: urlFor(code, 'home') },
      { '@type': 'ListItem', position: 2, name: ui['bc.apps'], item: `${urlFor(code, 'home')}#apps` },
      { '@type': 'ListItem', position: 3, name: a.name, item: canonical },
    ],
  };
  // 쇼츠가 있으면 VideoObject 를 붙인다 — 검색 결과의 동영상 칸에 이 페이지가 나올 수 있다.
  // 썸네일은 사이트에 둔 포스터(build_videos.py), 재생은 유튜브 임베드.
  const video = videoOf(app.slug, code);
  const ldVideo = video ? {
    '@context': 'https://schema.org', '@type': 'VideoObject',
    name: video.title, description: a.desc,
    thumbnailUrl: `${BASE}/images/videos/${video.id}.webp`,
    uploadDate: video.uploadDate,
    contentUrl: `https://www.youtube.com/shorts/${video.id}`,
    embedUrl: `https://www.youtube.com/embed/${video.id}`,
  } : null;

  const ldFaq = {
    '@context': 'https://schema.org', '@type': 'FAQPage',
    mainEntity: a.faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
  };

  // 쇼츠 칸: 처음엔 사이트에 둔 포스터와 재생 표시만 그린다. 누르면 js/site.js 가 그 자리를
  // youtube-nocookie 임베드로 바꾼다 — 누르기 전에는 유튜브 스크립트도 쿠키도 없다.
  const videoTile = (v) => `<button type="button" class="shot-video" data-yt="${escAttr(v.id)}" aria-label="${escAttr(v.title)}"><img src="/images/videos/${escAttr(v.id)}.webp?v=${V}" alt="" loading="lazy" width="214" height="380" /><span class="sv-play" aria-hidden="true"></span></button>`;
  const shotImg = (i, lazy) => `<img class="shot" src="${shotPath(app.slug, code, i + 1)}?v=${V}" alt="${escAttr(a.name)} ${escAttr(ui['screenshots'])} ${i + 1}"${lazy ? ' loading="lazy"' : ''} data-idx="${i}" />`;

  // --- 상단: 브랜드 그라디언트 위에 앱 정보(왼쪽)와 대표 스크린샷(오른쪽) ---
  // 예전엔 흰 바탕에 아이콘·이름·버튼뿐이라, 스크린샷이 1,300px 아래에서야 나왔다.
  // 폰 앱은 세로 스크린샷 세 장을 부채꼴로, Windows 앱은 가로 스크린샷 두 장을 겹쳐 둔다.
  const heroShotCount = Math.min(app.shots, plat === 'windows' ? 2 : 3);
  const heroShots = heroShotCount ? `
        <div class="app-hero-shots app-hero-shots-${plat}">
${Array.from({ length: heroShotCount }, (_, i) => `          ${shotImg(i, false)}`).join('\n')}
        </div>` : '';

  const req = reqLabel(app.slug);
  const facts = [
    `<li class="fact-${plat}">${PLATFORM_LOGO[plat]}<span dir="ltr">${os} · ${STORE_NAME[plat]}</span></li>`,
    req ? `<li><span dir="ltr">${escText(req)}</span></li>` : '',
  ].filter(Boolean).map((x) => `            ${x}`).join('\n');

  // 미출시 앱에만 '출시 준비 중'을 붙인다.
  const noteHtml = !app.store
    ? `<span class="app-platform-note">${escText(ui['platform.soon'])}</span>`
    : '';
  const storeBtn = app.store
    ? `<a href="${escAttr(storeUrl(app, code, 'detail-hero'))}" class="btn btn-primary" target="_blank" rel="noopener">${escText(storeLabel(app, ui))}</a>`
    : '';
  // 앱 상세의 문의는 그 앱에 대한 질문·버그 신고다. 빈 메일창 대신 제목에 앱 이름을 넣고,
  // 답하는 데 필요한 것(증상·기기/OS·앱 버전)을 방문자 언어로 채워 둔다.
  const supportMail = `mailto:${EMAIL}`
    + '?subject=' + encodeURIComponent(`[${a.name}] ${ui['support.cta']}`)
    + '&body=' + encodeURIComponent(ui['support.mail.body']);
  const supportBtn = `<a href="${escAttr(supportMail)}" class="btn btn-glass">${escText(ui['support.cta'])}</a>`;
  // 중국 본토에서는 Google Play 가 막혀 있고 Microsoft Store 는 열린다. zh 안드로이드 페이지에
  // Windows 판이 있으면 상단에 Microsoft Store 버튼과 한 줄 안내를 함께 둔다.
  // (2026-10-01: 중국 방문 참여율 57%로 상위권인데 Play 버튼뿐이라 설치로 이어질 길이 없었다.)
  const cnWin = code === 'zh' && plat === 'android' && app.counterpart
    ? APPS.find((x) => x.slug === app.counterpart && x.platform === 'windows' && x.store)
    : null;
  const cnBtn = cnWin
    ? `<a href="${escAttr(storeUrl(cnWin, code, 'detail-hero-cn'))}" class="btn btn-glass" target="_blank" rel="noopener">Windows · ${escText(ui['store.ms'])}</a>`
    : '';
  const cnNote = cnWin ? `<span class="app-platform-note cn-note">无法打开 Google Play？Windows 版可在 Microsoft Store 获取。</span>` : '';
  const heroAction = [storeBtn, cnBtn, supportBtn, noteHtml, cnNote, qrBlock(app, code, ui)].filter(Boolean).join('\n            ');

  // --- 본문 섹션: 훑어보기(기능·스크린샷) → 자세히(개요) → 믿음(후기) → 궁금증(FAQ) → 다음 행선지 ---
  // 바탕은 흰색·옅은 회색을 번갈아 둔다. 빠지는 섹션(스크린샷·후기 없음 등)이 있어도 줄무늬가 어긋나지 않게
  // 목록을 먼저 만들고 순번으로 칠한다.
  const reviews = reviewsFor(app.slug);
  const cp = counterpartSection(code, app, ui);
  const related = relatedApps(app);
  const sections = [
    {
      title: ui['features'],
      body: `<ul class="feature-grid">
${a.features.map((f) => `          <li><span class="fg-icon">${icon('check')}</span><span>${escText(f)}</span></li>`).join('\n')}
        </ul>`,
    },
    howtoSection(a),
    app.shots ? {
      title: ui['screenshots'], lead: ui['shotsHint'],
      body: `<div class="detail-shots" id="d-shots">${video ? `
          ${videoTile(video)}` : ''}
${Array.from({ length: app.shots }, (_, i) => `          ${shotImg(i, true)}`).join('\n')}
        </div>`,
    } : null,
    {
      title: ui['overview'],
      body: `<div class="detail-long">
${paragraphsOf(a.long).map((p) => `          <p>${escText(p)}</p>`).join('\n')}
        </div>`,
    },
    guidesForApp(code, app.slug).length ? {
      title: GUIDES[code].ui.appGuides,
      body: `<ul class="guide-links">
${guidesForApp(code, app.slug).map(([gs, g]) => `          <li><a href="${pathFor(code, 'guide', gs)}">${escText(g.title)}</a></li>`).join('\n')}
        </ul>`,
    } : null,
    reviews.length ? {
      id: 'reviews', title: ui['reviews.title'], lead: ui['reviews.lead'],
      body: `<div class="reviews-grid">
${reviews.map((r) => reviewCard(r, code, false)).join('\n')}
        </div>`,
    } : null,
    {
      title: ui['faq'],
      body: `<div class="faq-list">
${a.faq.map((f) => `          <div class="faq-item"><p class="faq-q">${escText(f.q)}</p><p class="faq-a">${escText(f.a)}</p></div>`).join('\n')}
        </div>`,
    },
    cp,
    related.length ? {
      title: ui['otherApps'],
      body: `<div class="related-grid">
${related.map((x) => {
        const o = d.apps[x.slug];
        const k = platformKey(x);
        return `          <a class="related-card" href="${pathFor(code, 'detail', x.slug)}">
            <img class="app-icon" src="/images/icons/${x.slug}.png?v=${V}" alt="${escAttr(o.name)} icon" loading="lazy" width="48" height="48" />
            <span class="rc-text"><span class="rc-name">${bdiName(o.name)}</span><span class="rc-desc">${escText(o.desc)}</span></span>
            <span class="rc-plat rc-plat-${k}" title="${platformOf(x)}">${PLATFORM_LOGO[k]}</span>
          </a>`;
      }).join('\n')}
        </div>`,
    } : null,
  ].filter(Boolean);

  const sectionsHtml = sections.map((s, i) => `
  <section class="detail-section${i % 2 ? ' is-alt' : ''}"${s.id ? ` id="${s.id}"` : ''}>
    <div class="container">
      <h2 class="detail-title">${escText(s.title)}</h2>${s.lead ? `
      <p class="detail-lead">${escText(s.lead)}</p>` : ''}
      ${s.body}
    </div>
  </section>`).join('\n');

  // 모바일 하단 설치 막대. 상단 버튼이 화면 밖으로 나가면 js/site.js 가 올려 보인다.
  // 숨어 있는 동안 링크에 초점이 가지 않도록 inert 로 시작한다.
  const installBar = app.store ? `
  <div class="install-bar" id="installBar" inert>
    <img class="ib-icon" src="/images/icons/${app.slug}.png?v=${V}" alt="" width="40" height="40" loading="lazy" />
    <span class="ib-name">${bdiName(a.name)}</span>
    <a class="btn btn-primary ib-btn" href="${escAttr(storeUrl(app, code, 'detail-sticky'))}" target="_blank" rel="noopener">${STORE_NAME[plat]}</a>
  </div>` : '';

  const lightbox = app.shots ? `
  <div class="lightbox" id="lightbox" aria-hidden="true">
    <button class="lb-close" id="lbClose" aria-label="close">&times;</button>
    <button class="lb-nav lb-prev" id="lbPrev" aria-label="previous">&#8249;</button>
    <img class="lb-img" id="lbImg" alt="" />
    <button class="lb-nav lb-next" id="lbNext" aria-label="next">&#8250;</button>
  </div>` : '';

  // title 에는 tag(화면의 카테고리 칩)가 아니라 seo(그 언어의 실제 검색어구)를 쓴다.
  // tag 는 'Floating' 같은 명사 하나라, 아무도 그렇게 검색하지 않는다.
  const title = `${a.name} — ${a.seo} | CodeDAC`;
  const metaDesc = `${a.tagline} — CodeDAC ${a.name}.`;

  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title, desc: metaDesc, canonical, ogImage: detailOgImage(app, shotAbs[0] || iconAbs), kind: 'detail', slug: app.slug })}
  <script type="application/ld+json">
${JSON.stringify(ldApp, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(ldBreadcrumb, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(ldFaq, null, 2)}
  </script>${ldVideo ? `
  <script type="application/ld+json">
${JSON.stringify(ldVideo, null, 2)}
  </script>` : ''}
</head>
<body${app.store ? ' class="has-install-bar"' : ''}>
${header(code, 'detail', app.slug, ui)}

  <section class="app-hero-d app-hero-${plat}">
    <div class="hero-rings" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
    <div class="container">
      <nav class="breadcrumb" aria-label="breadcrumb">
        <a href="${pathFor(code, 'home')}">${escText(ui['bc.home'])}</a>
        <span class="sep">/</span>
        <a href="${pathFor(code, 'home')}#apps">${escText(ui['bc.apps'])}</a>
        <span class="sep">/</span>
        <span class="current">${bdiName(a.name)}</span>
      </nav>
      <div class="app-hero-inner">
        <div class="app-hero-text">
          <div class="app-hero-id">
            <img class="app-icon-lg" src="/images/icons/${app.slug}.png?v=${V}" alt="${escAttr(a.name)} icon" width="96" height="96" />
            <div class="app-hero-name">
              <span class="app-meta-row"><span class="app-tag">${escText(a.tag)}</span>${langBadge(app.slug, ui)}</span>
              <h1>${bdiName(a.name)}</h1>
            </div>
          </div>
          <!-- 태그라인은 이 페이지에서 유일하게 일반 검색어를 담은 문장이다("Android 클립보드 관리자"…).
               h1 은 브랜드명이므로, 태그라인을 h2 로 올려 헤딩에도 검색어가 잡히게 한다. -->
          <h2 class="app-tagline">${escText(a.tagline)}</h2>
          <ul class="app-facts">
${facts}
          </ul>
          <div class="app-hero-actions">
            ${heroAction}
          </div>
        </div>${heroShots}
      </div>
    </div>
  </section>
${sectionsHtml}

${footer(code, ui)}
${installBar}
${lightbox}
${bannerData(code, 'detail', app.slug, ACTIVE)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// ---------- 가이드 ----------
// 한 질문에 답하는 글: 먼저 기본 기능으로 되는 방법을 정직하게 적고, 그다음 우리 앱이 하는 일을 적는다.
// 앱 기능 문장은 앱 페이지(i18n/<lang>.json)와 같은 사실만 쓴다 — 가이드가 앱 페이지보다 많이 약속하면 안 된다.
function buildGuide(lang, slug) {
  const code = lang.code;
  const G = GUIDES[code];
  const g = G.guides[slug];
  const gu = G.ui;
  const ui = L[code].ui;
  const app = APPS.find((x) => x.slug === g.app);
  const a = L[code].apps[g.app];
  const plat = platformKey(app);
  const langSet = guideLangs(slug);
  const canonical = urlFor(code, 'guide', slug);

  const ldArticle = {
    '@context': 'https://schema.org', '@type': 'Article',
    headline: g.title, description: g.desc, inLanguage: lang.hreflang,
    datePublished: g.updated, dateModified: g.updated,
    mainEntityOfPage: canonical, image: `${BASE}/images/icons/${app.slug}.png`,
    author: { '@type': 'Organization', name: 'CodeDAC', url: `${BASE}/` },
    publisher: { '@type': 'Organization', name: 'CodeDAC', url: `${BASE}/` },
    about: { '@type': 'SoftwareApplication', name: a.name, url: urlFor(code, 'detail', app.slug) },
  };
  const ldFaq = g.faq && g.faq.length ? {
    '@context': 'https://schema.org', '@type': 'FAQPage',
    mainEntity: g.faq.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
  } : null;
  const ldBreadcrumb = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'CodeDAC', item: urlFor(code, 'home') },
      { '@type': 'ListItem', position: 2, name: a.name, item: urlFor(code, 'detail', app.slug) },
      { '@type': 'ListItem', position: 3, name: g.title, item: canonical },
    ],
  };

  const body = g.sections.map((sec) => `
        <h2>${escText(sec.h)}</h2>
${(sec.p || []).map((p) => `        <p>${escText(p)}</p>`).join('\n')}${sec.steps ? `
        <ol class="guide-steps">
${sec.steps.map((st) => `          <li>${escText(st)}</li>`).join('\n')}
        </ol>` : ''}${sec.table ? `
        <div class="guide-table"><table>
          <thead><tr>${sec.table.head.map((c) => `<th scope="col">${escText(c)}</th>`).join('')}</tr></thead>
          <tbody>
${sec.table.rows.map((r) => `            <tr>${r.map((c, i) => (i ? `<td>${escText(c)}</td>` : `<th scope="row">${escText(c)}</th>`)).join('')}</tr>`).join('\n')}
          </tbody>
        </table></div>` : ''}`).join('\n');

  const storeBtn = app.store
    ? `<a href="${escAttr(storeUrl(app, code, 'guide'))}" class="btn btn-primary" target="_blank" rel="noopener">${escText(storeLabel(app, ui))}</a>`
    : '';
  const others = Object.entries(G.guides).filter(([s]) => s !== slug);

  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title: `${g.title} | CodeDAC`, desc: g.desc, canonical, ogImage: `${BASE}/images/icons/${app.slug}.png`, kind: 'guide', slug, langSet })}
  <script type="application/ld+json">
${JSON.stringify(ldArticle, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(ldBreadcrumb, null, 2)}
  </script>${ldFaq ? `
  <script type="application/ld+json">
${JSON.stringify(ldFaq, null, 2)}
  </script>` : ''}
</head>
<body>
${header(code, 'guide', slug, ui, langSet)}

  <section class="app-hero-d app-hero-${plat} guide-hero">
    <div class="container">
      <nav class="breadcrumb" aria-label="breadcrumb">
        <a href="${pathFor(code, 'home')}">${escText(ui['bc.home'])}</a>
        <span class="sep">/</span>
        <a href="${pathFor(code, 'detail', app.slug)}">${bdiName(a.name)}</a>
        <span class="sep">/</span>
        <a href="${pathFor(code, 'guides')}">${escText(gu.guides)}</a>
      </nav>
      <h1>${escText(g.title)}</h1>
      <p class="guide-meta">${escText(gu.updated)} <time datetime="${g.updated}">${g.updated}</time></p>
    </div>
  </section>

  <section class="detail-section">
    <div class="container">
      <article class="guide-body">
        <p class="guide-intro">${escText(g.intro)}</p>
${body}
      </article>
    </div>
  </section>

  <section class="detail-section is-alt">
    <div class="container">
      <h2 class="detail-title">${escText(gu.inThisGuide)}</h2>
      <div class="guide-app">
        <img class="app-icon" src="/images/icons/${app.slug}.png?v=${V}" alt="${escAttr(a.name)} icon" width="64" height="64" loading="lazy" />
        <div class="guide-app-text">
          <p class="rc-name">${bdiName(a.name)}</p>
          <p class="rc-desc">${escText(a.desc)}</p>
          <div class="guide-app-actions">
            ${storeBtn}
            <a href="${pathFor(code, 'detail', app.slug)}" class="btn btn-ghost">${escText(gu.appPage)}</a>
          </div>
        </div>
      </div>
    </div>
  </section>${g.blog && g.blog.length && gu.blogPosts ? `

  <section class="detail-section">
    <div class="container">
      <h2 class="detail-title">${escText(gu.blogPosts)}</h2>
      <ul class="guide-links">
${g.blog.map((b) => `        <li><a href="${escAttr(b.url)}" target="_blank" rel="noopener">${escText(b.title)}</a></li>`).join('\n')}
      </ul>
    </div>
  </section>` : ''}${ldFaq ? `

  <section class="detail-section">
    <div class="container">
      <h2 class="detail-title">${escText(gu.faq)}</h2>
      <div class="faq-list">
${g.faq.map((f) => `        <div class="faq-item"><p class="faq-q">${escText(f.q)}</p><p class="faq-a">${escText(f.a)}</p></div>`).join('\n')}
      </div>
    </div>
  </section>` : ''}${others.length ? `

  <section class="detail-section is-alt">
    <div class="container">
      <h2 class="detail-title">${escText(gu.moreGuides)}</h2>
      <ul class="guide-links">
${others.map(([s, o]) => `        <li><a href="${pathFor(code, 'guide', s)}">${escText(o.title)}</a></li>`).join('\n')}
      </ul>
    </div>
  </section>` : ''}

${footer(code, ui)}
${bannerData(code, 'guide', slug, langSet)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// 가이드 모음 — 플랫폼별로 나눠 글 제목·앱 이름을 나열한다. 글이 있는 언어에만 만든다.
function buildGuideIndex(lang) {
  const code = lang.code;
  const G = GUIDES[code];
  const gu = G.ui;
  const ui = L[code].ui;
  const canonical = urlFor(code, 'guides');
  const entries = Object.entries(G.guides).map(([s, g]) => ({ s, g, app: APPS.find((x) => x.slug === g.app) }))
    .filter((e) => e.app);
  const groups = PLATFORMS.map((p) => ({ p, list: entries.filter((e) => platformKey(e.app) === p.key) }))
    .filter((x) => x.list.length);
  const ldList = {
    '@context': 'https://schema.org', '@type': 'CollectionPage',
    name: gu.indexTitle, description: gu.indexDesc, inLanguage: lang.hreflang, url: canonical,
    mainEntity: {
      '@type': 'ItemList',
      itemListElement: entries.map((e, i) => ({ '@type': 'ListItem', position: i + 1, url: urlFor(code, 'guide', e.s), name: e.g.title })),
    },
  };
  const ldBreadcrumb = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList',
    itemListElement: [
      { '@type': 'ListItem', position: 1, name: 'CodeDAC', item: urlFor(code, 'home') },
      { '@type': 'ListItem', position: 2, name: gu.guides, item: canonical },
    ],
  };
  const sections = groups.map(({ p, list }, i) => `
  <section class="detail-section${i % 2 ? ' is-alt' : ''}">
    <div class="container">
      <h2 class="detail-title">${escText(p.label)}</h2>
      <p class="guide-index-sub">${escText(ui[p.desc])}</p>
      <ul class="guide-index">
${list.map((e) => `        <li><a href="${pathFor(code, 'guide', e.s)}"><img class="app-icon" src="/images/icons/${e.app.slug}.png?v=${V}" alt="" width="44" height="44" loading="lazy" /><span class="gi-text"><span class="gi-title">${escText(e.g.title)}</span><span class="gi-app">${bdiName(L[code].apps[e.app.slug].name)}</span></span></a></li>`).join('\n')}
      </ul>
    </div>
  </section>`).join('\n');

  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title: `${gu.indexTitle} | CodeDAC`, desc: gu.indexDesc, canonical, ogImage: `${BASE}/images/og-image.png`, kind: 'guides', langSet: GUIDE_INDEX_LANGS })}
  <script type="application/ld+json">
${JSON.stringify(ldList, null, 2)}
  </script>
  <script type="application/ld+json">
${JSON.stringify(ldBreadcrumb, null, 2)}
  </script>
</head>
<body>
${header(code, 'guides', undefined, ui, GUIDE_INDEX_LANGS)}

  <section class="app-hero-d guide-hero">
    <div class="container">
      <nav class="breadcrumb" aria-label="breadcrumb">
        <a href="${pathFor(code, 'home')}">${escText(ui['bc.home'])}</a>
        <span class="sep">/</span>
        <span class="current">${escText(gu.guides)}</span>
      </nav>
      <h1>${escText(gu.indexTitle)}</h1>
      <p class="guide-meta">${escText(gu.indexDesc)}</p>
    </div>
  </section>
${sections}

${footer(code, ui)}
${bannerData(code, 'guides', undefined, GUIDE_INDEX_LANGS)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// ---------- 개인정보처리방침 ----------
// 본문은 i18n/privacy/<lang>.json 의 구조화된 데이터다(요약 · 섹션 목록 · 표 라벨). 예전엔 언어마다 HTML 한
// 덩어리(bodyHtml)라 목차를 만들 수 없었고, 앱이 늘 때마다 같은 문단을 21개 파일에 복사하다 번호가 어긋났다.
// '앱별 정보 처리 현황' 표는 문장이 아니라 scripts/app_privacy.json(앱 코드 스캔 결과)에서 만든다.
function buildPrivacy(lang) {
  const code = lang.code;
  const d = L[code];
  const ui = d.ui;
  const pv = PRIV[code];
  const canonical = urlFor(code, 'privacy');

  const tocItems = [{ id: 'apps', title: pv.appsTitle }, ...pv.sections.map((s) => ({ id: s.id, title: s.title }))];
  const tocList = tocItems.map((t) => `          <li><a href="#${t.id}">${escText(t.title)}</a></li>`).join('\n');

  const summary = pv.summary.map((s) => `          <li><span class="ls-icon">${icon('check')}</span><span>${escText(s)}</span></li>`).join('\n');

  // 앱별 표. 앱 이름·아이콘은 상세 페이지로 가는 링크이고, 행마다 #app-<slug> 앵커가 있어
  // 스토어 등록 정보에서 'privacy.html#app-clipboard' 처럼 그 앱 부분으로 바로 보낼 수 있다.
  const chips = (codes, labels) => (codes.length
    ? `<ul class="ap-chips">${codes.map((c) => `<li class="ap-chip ap-${c}">${escText(labels[c] || c)}</li>`).join('')}</ul>`
    : `<span class="ap-none">${escText(pv.none)}</span>`);
  const rows = APPS.filter((app) => APP_PRIVACY[app.slug] && d.apps[app.slug]).map((app) => {
    const p = APP_PRIVACY[app.slug];
    const k = platformKey(app);
    const name = d.apps[app.slug].name;
    return `          <div class="ap-row" id="app-${app.slug}">
            <a class="ap-app" href="${pathFor(code, 'detail', app.slug)}"><img class="app-icon" src="/images/icons/${app.slug}.png?v=${V}" alt="" loading="lazy" width="40" height="40" /><span class="ap-name"><bdi>${escText(name)}</bdi><span class="ap-plat ap-plat-${k}">${PLATFORM_LOGO[k]}${platformOf(app)}</span></span></a>
            <div class="ap-cell"><span class="ap-label">${escText(pv.colData)}</span>${chips(p.data, pv.data)}</div>
            <div class="ap-cell"><span class="ap-label">${escText(pv.colPerms)}</span>${chips(p.perms, pv.perms)}</div>
          </div>`;
  }).join('\n');

  const sections = pv.sections.map((s) => `
        <section class="legal-sec" id="${s.id}">
          <h2>${escText(s.title)}</h2>
          ${s.html}
        </section>`).join('\n');

  return `<!DOCTYPE html>
<html lang="${lang.htmlLang}"${lang.dir ? ` dir="${lang.dir}"` : ''}>
<head>
${headCommon(lang, { title: pv.metaTitle, desc: pv.metaDesc, canonical, ogImage: `${BASE}/images/og-image.png`, kind: 'privacy', langSet: PRIV_ACTIVE })}
</head>
<body>
${header(code, 'privacy', undefined, ui)}

  <section class="legal-hero">
    <div class="hero-rings" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>
    <div class="container">
      <nav class="breadcrumb" aria-label="breadcrumb">
        <a href="${pathFor(code, 'home')}">${escText(ui['bc.home'])}</a>
        <span class="sep">/</span>
        <span class="current">${escText(pv.title)}</span>
      </nav>
      <h1>${escText(pv.title)}</h1>
      <p class="legal-dates"><span>${escText(pv.updated)}</span><span>${escText(pv.firstEffective)}</span></p>
    </div>
  </section>

  <div class="container legal-layout">
    <aside class="legal-toc" aria-label="${escAttr(pv.tocTitle)}">
      <p class="toc-title">${escText(pv.tocTitle)}</p>
      <ol>
${tocList}
      </ol>
    </aside>
    <main class="legal">
      <details class="legal-toc-m">
        <summary>${escText(pv.tocTitle)}</summary>
        <ol>
${tocList}
        </ol>
      </details>
      <div class="legal-intro">${pv.intro}</div>
      <section class="legal-summary" aria-labelledby="summary-title">
        <h2 id="summary-title">${escText(pv.summaryTitle)}</h2>
        <ul>
${summary}
        </ul>
      </section>
      <section class="legal-sec" id="apps">
        <h2>${escText(pv.appsTitle)}</h2>
        <p class="legal-lead">${escText(pv.appsLead)}</p>
        <div class="app-privacy">
          <div class="ap-row ap-head" aria-hidden="true"><span>${escText(pv.colApp)}</span><span>${escText(pv.colData)}</span><span>${escText(pv.colPerms)}</span></div>
${rows}
        </div>
      </section>
${sections}
    </main>
  </div>

${footer(code, ui)}
${bannerData(code, 'privacy', null, PRIV_ACTIVE)}  <script src="/js/site.js?v=${V}"></script>
</body>
</html>
`;
}

// 예전 영어 URL(/en/…) → 루트로 보내는 리다이렉트 껍데기.
// 즉시(0초) meta refresh 는 구글이 영구 리다이렉트로 해석하고, canonical 이 색인을
// 루트로 모은다. hreflang 은 넣지 않는다 — 이 문서는 언어 버전이 아니라 리다이렉트다.
// noindex 도 넣지 않는다. 리다이렉트 신호와 충돌해 신호가 루트로 넘어가지 못한다.
function redirectShell(kind, slug) {
  // 이동은 같은 오리진 안에서 끝나도록 루트 절대경로로 한다. 절대 URL 을 쓰면
  // github.io 프리뷰나 로컬에서 열었을 때 운영 도메인으로 튕겨 나간다.
  // 반면 canonical 은 절대 URL 이어야 한다.
  const href = pathFor(ROOT_LANG, kind, slug);
  const canonical = urlFor(ROOT_LANG, kind, slug);
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta http-equiv="refresh" content="0; url=${href}" />
  <link rel="canonical" href="${canonical}" />
  <title>CodeDAC</title>
  <script>location.replace(${JSON.stringify(href)});</script>
</head>
<body>
  <p><a href="${href}">CodeDAC</a></p>
</body>
</html>
`;
}

// 404 페이지. GitHub Pages 가 없는 경로에 대해 이 파일을 404 상태 코드와 함께 돌려준다.
// 어느 언어의 하위 경로에서도 뜨므로 루트 언어로 쓰고, sitemap·hreflang 에는 넣지 않는다.
// 색인될 이유가 없으므로 noindex — 상태 코드가 404 라 리다이렉트 신호와 충돌할 일도 없다.
function notFoundPage() {
  const ui = L[ROOT_LANG].ui;
  return `<!DOCTYPE html>
<html lang="${LANGS.find((l) => l.code === ROOT_LANG).htmlLang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex" />
  <title>Page not found | CodeDAC</title>
  <script>(function(){try{var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light');document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>
  ${FAVICON_LINKS}
  <link rel="stylesheet" href="/css/style.css?v=${V}" />
</head>
<body>
  <main class="detail-cta" style="min-height:70vh;display:grid;place-items:center">
    <div>
      <p class="eyebrow">404</p>
      <h1 class="section-title">Page not found</h1>
      <p class="section-lead">The page you are looking for does not exist or has moved.</p>
      <a class="btn btn-primary" href="/">${escText(ui['bc.home'])}</a>
    </div>
  </main>
</body>
</html>
`;
}

// --- 파일 쓰기 헬퍼 ---
function writeOut(rel, content) {
  const full = path.join(ROOT, rel);
  fs.mkdirSync(path.dirname(full), { recursive: true });
  fs.writeFileSync(full, content, 'utf8');
}

// --- 생성 ---
// 페이지를 쓰면서 sitemap 에 넣을 lastmod 도 같이 기록한다(껍데기는 sitemap 에 없으므로 제외).
let pages = 0;
function emit(lang, kind, slug, html) {
  writeOut(fileFor(lang.code, kind, slug), html);
  trackLastmod(urlFor(lang.code, kind, slug), html);
  pages++;
}
for (const lang of ACTIVE) {
  emit(lang, 'home', undefined, buildHome(lang));
  for (const app of APPS) emit(lang, 'detail', app.slug, buildDetail(lang, app));
  if (PRIV[lang.code]) emit(lang, 'privacy', undefined, buildPrivacy(lang));
  if (EXS[lang.code]) emit(lang, 'examscan', undefined, buildExamScan(lang));
  if (GUIDES[lang.code]) for (const gs of Object.keys(GUIDES[lang.code].guides)) emit(lang, 'guide', gs, buildGuide(lang, gs));
  if (GUIDES[lang.code]) emit(lang, 'guides', undefined, buildGuideIndex(lang));
}

// 예전 영어 URL 을 덮어써 리다이렉트 껍데기로 만든다. sitemap 에는 넣지 않는다.
let shells = 0;
if (ROOT_LANG === LEGACY_ROOT_DIR) {
  writeOut(`${LEGACY_ROOT_DIR}/index.html`, redirectShell('home')); shells++;
  for (const app of APPS) { writeOut(`${LEGACY_ROOT_DIR}/apps/${app.slug}.html`, redirectShell('detail', app.slug)); shells++; }
  if (PRIV[ROOT_LANG]) { writeOut(`${LEGACY_ROOT_DIR}/privacy.html`, redirectShell('privacy')); shells++; }
}

writeOut('404.html', notFoundPage());

// --- sitemap.xml (언어별 대체 링크 포함) ---
function sitemapUrl(kind, slug, langSet) {
  const set = langSet || ACTIVE;
  const alts = set.map((l) =>
    `    <xhtml:link rel="alternate" hreflang="${l.hreflang}" href="${urlFor(l.code, kind, slug)}" />`
  );
  const xd = set.find((l) => l.code === XDEFAULT) || set[0];
  alts.push(`    <xhtml:link rel="alternate" hreflang="x-default" href="${urlFor(xd.code, kind, slug)}" />`);
  const priority = kind === 'home' ? '1.0' : (kind === 'privacy' ? '0.3' : '0.7');
  const changefreq = kind === 'privacy' ? 'yearly' : 'monthly';
  // 각 언어 버전마다 <url> 하나씩, 대체 링크는 공통
  return set.map((l) => {
    const url = urlFor(l.code, kind, slug);
    return `  <url>
    <loc>${url}</loc>
${alts.join('\n')}
    <lastmod>${LASTMOD_BY_URL[url]}</lastmod>
    <changefreq>${changefreq}</changefreq>
    <priority>${priority}</priority>
  </url>`;
  }).join('\n');
}
const urls = [sitemapUrl('home')];
for (const app of APPS) urls.push(sitemapUrl('detail', app.slug));
urls.push(sitemapUrl('privacy', undefined, PRIV_ACTIVE));
urls.push(sitemapUrl('examscan', undefined, EXS_ACTIVE));
urls.push(sitemapUrl('guides', undefined, GUIDE_INDEX_LANGS));
for (const gs of GUIDE_SLUGS) urls.push(sitemapUrl('guide', gs, guideLangs(gs)));
const sitemap = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${urls.join('\n')}
</urlset>
`;
fs.writeFileSync(path.join(ROOT, 'sitemap.xml'), sitemap, 'utf8');

// --- llms.txt (llmstxt.org 형식) ---
// AI 도우미가 사이트 전체를 한 번에 파악하도록 앱마다 한 줄 설명 + 주요 기능을 모은 영어 요약.
// GA4 에서 AI 유입이 19%·참여율 48%(2026-09 기준)라 둔다. 문구는 i18n/en.json 에서 그대로 온다 —
// 여기에 따로 쓰면 페이지와 요약이 서로 다른 말을 하게 된다.
{
  const en = L.en.apps;
  const plain = (s) => String(s || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
  // 2026-11-10: 무료/Pro 답변 줄은 뺐다 — 사이트·스토어 모두 Pro 상태의 기능만 설명한다.
  const entry = (app) => {
    const a = en[app.slug];
    if (!a || !app.store) return null;
    return `- [${a.name}](${urlFor('en', 'detail', app.slug)}): ${plain(a.desc)}` +
      ` Key features: ${(a.features || []).map(plain).join('; ')}.` + ` Store: ${app.store}`;
  };
  // llms-full.txt — 앱마다 소개 전문·기능·FAQ 전부. AI 가 "헤드유닛에서 앱 자동 실행" 같은 구체적 질문에
  // 답할 근거를 한 파일에서 찾게 한다. 역시 en.json 에서만 만든다.
  const full = (app) => {
    const a = en[app.slug];
    if (!a || !app.store) return null;
    return `## ${a.name}${app.platform === 'windows' ? ' (Windows)' : ' (Android)'}

${plain(a.tagline || a.desc)}

${plain(a.long)}

Features:
${(a.features || []).map((x) => `- ${plain(x)}`).join('\n')}

FAQ:
${(a.faq || []).map((q) => `- Q: ${plain(q.q)}\n  A: ${plain(q.a)}`).join('\n')}

Page: ${urlFor('en', 'detail', app.slug)}
Store: ${app.store}
`;
  };
  const android = APPS.filter((a) => a.platform !== 'windows').map(entry).filter(Boolean);
  const windows = APPS.filter((a) => a.platform === 'windows').map(entry).filter(Boolean);
  const llms = `# CodeDAC

> CodeDAC is an independent developer of small utility apps for Android and Windows — floating tools that stay on top of other apps (notes, timers, calculator, crypto ticker, reading guide, clipboard), plus auto start, volume boost and on-device photo redaction. Pages are available in 21 languages.

## Android apps (Google Play)

${android.join('\n')}

## Windows apps (Microsoft Store)

${windows.join('\n')}

${GUIDES.en ? `## Guides

${Object.entries(GUIDES.en.guides).map(([gs, g]) => `- [${g.title}](${urlFor('en', 'guide', gs)}): ${plain(g.desc)}`).join('\n')}

` : ''}## More

- [All apps](${BASE}/): overview of every app with screenshots and reviews
- [Full details](${BASE}/llms-full.txt): every app's description, features and FAQ in one file
- [Privacy policy](${urlFor('en', 'privacy')}): what each app collects and why
`;
  fs.writeFileSync(path.join(ROOT, 'llms.txt'), llms, 'utf8');
  const llmsFull = `# CodeDAC — full app details

> Independent developer of utility apps for Android and Windows. Official site: ${BASE}/ — apps are published only on Google Play and the Microsoft Store.

${APPS.map(full).filter(Boolean).join('\n')}${GUIDES.en ? `
# Guides

${Object.entries(GUIDES.en.guides).map(([gs, g]) => `## ${g.title}

${plain(g.intro)}

${g.sections.map((sec) => `### ${sec.h}\n\n${(sec.p || []).map(plain).join('\n\n')}${sec.steps ? '\n\n' + sec.steps.map((st, i) => `${i + 1}. ${plain(st)}`).join('\n') : ''}${sec.table ? [sec.table.head, sec.table.head.map(() => '---'), ...sec.table.rows].map((r) => `| ${r.map(plain).join(' | ')} |`).join('\n') : ''}`).join('\n\n')}

${(g.faq || []).map((q) => `- Q: ${plain(q.q)}\n  A: ${plain(q.a)}`).join('\n')}

Page: ${urlFor('en', 'guide', gs)}
`).join('\n')}` : ''}`;
  fs.writeFileSync(path.join(ROOT, 'llms-full.txt'), llmsFull, 'utf8');
}

// lastmod 캐시를 갱신해 커밋한다. 사라진 URL 은 자연히 빠진다(LASTMOD_NEXT 로 통째 교체).
const sortedCache = Object.fromEntries(Object.keys(LASTMOD_NEXT).sort().map((k) => [k, LASTMOD_NEXT[k]]));
fs.writeFileSync(LASTMOD_FILE, JSON.stringify(sortedCache, null, 2) + '\n', 'utf8');

console.log(`생성 완료: ${ACTIVE.length}개 언어, ${pages}개 페이지, 리다이렉트 껍데기 ${shells}개, sitemap.xml`);
console.log(`루트(/): ${ROOT_LANG}`);
console.log(`lastmod: ${lastmodChanged}개 페이지 갱신(${TODAY}), ${pages - lastmodChanged}개 유지`);
console.log(`언어: ${ACTIVE.map((l) => l.code).join(', ')}`);
