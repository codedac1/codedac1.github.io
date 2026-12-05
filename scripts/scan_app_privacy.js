// =====================================================================
//  앱별 개인정보 처리 현황 스캔 → scripts/app_privacy.json 캐시
//  개인정보처리방침의 '앱별 정보 처리 현황' 표가 이 파일로 만들어진다. 방침 문장을 손으로
//  고치다 보면 실제 앱과 어긋나기 쉬워서(예전 방침은 어느 앱에도 없는 마이크 권한을 예로 들었다),
//  표만큼은 앱 코드에서 직접 뽑는다.
//
//  - data (외부 연결): 광고 SDK · 결제 · Google Drive 범위 · 외부 API 호스트 · ML Kit · Microsoft Store
//    · CodeDAC 구매 기록 서버(msstore-report, Windows 앱이 PRO 구매 완료 시 보고 — 방침 6항)
//  - perms (주요 권한): 소스 AndroidManifest 에 앱이 직접 선언한 권한(사용자에게 의미 있는 것만)
//    + 광고 ID 는 라이브러리가 붙이므로 빌드된 merged manifest 에서 확인한다.
//    (merged manifest 의 다른 권한은 WorkManager 등 라이브러리가 붙인 것이라 표에는 싣지 않는다.)
//  - 모르는 외부 호스트가 새로 보이면 경고한다 — 방침 4항에 적어야 할지 확인하라는 신호다.
//  사용: node scripts/scan_app_privacy.js     (앱 소스가 있는 개발 PC 에서만)
// =====================================================================
const fs = require('fs');
const path = require('path');

const APPS_ROOT = process.env.CODEDAC_ROOT || path.resolve(__dirname, '..', '..');
const OUT = path.join(__dirname, 'app_privacy.json');

const ANDROID_PROJECT = {
  clipboard: 'Clipboard', autostart: 'AutoStart', floatcalc: 'FloatCalc',
  floatcrypto: 'FloatCrypto', floattimer: 'FloatTimer', volumebooster: 'VolumeBooster',
  photocleaner: 'PhotoCleaner', readfocus: 'ReadFocus', floatnote: 'FloatNote',
  rotate: 'Rotate', floatprompter: 'FloatPrompter',
  floatweb: 'FloatWeb',
};
const WINDOWS_PROJECT = {
  clipboardwin: 'ClipboardWin', readfocuswin: 'ReadFocusWin',
  floatnotewin: 'FloatNoteWin', floattimerwin: 'FloatTimerWin',
  photocleanerwin: 'PhotoCleanerWin',
  floatcryptowin: 'FloatCryptoWin',
  floatwebwin: 'FloatWebWin',
};

// 표에 싣는 권한 → 코드 (i18n/privacy/<lang>.json 의 perms 키)
const PERM_CODE = {
  'android.permission.SYSTEM_ALERT_WINDOW': 'overlay',
  'android.permission.POST_NOTIFICATIONS': 'notifications',
  'android.permission.FOREGROUND_SERVICE': 'foreground',
  'android.permission.RECEIVE_BOOT_COMPLETED': 'boot',
  'android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS': 'battery',
  'android.permission.MODIFY_AUDIO_SETTINGS': 'audio',
  // Rotate+ (2026-10-01). 접근성은 uses-permission 이 아니라 서비스의 BIND 권한으로 잡는다(아래 scanAndroid).
  'android.permission.PACKAGE_USAGE_STATS': 'usage',
  'android.permission.WRITE_SETTINGS': 'writeSettings',
  'android.permission.BLUETOOTH_CONNECT': 'bluetooth',
  // 전화 상태·연락처: 지금 요청하는 앱은 없다(방침 7항에도 없음). 어느 앱이든 새로 요청하면 앱별 표에 잡히도록 남겨 둔다.
  // 통화 걸러내기 역할·알림 접근은 uses-permission 이 아니라 서비스의 BIND 권한으로 잡는다(아래 SERVICE_PERM_CODE).
  'android.permission.READ_PHONE_STATE': 'phoneState',
  'android.permission.READ_CONTACTS': 'contacts',
  // FloatPrompter+ (2026-10-18): 앱 안 녹화·음성 따라가기. 저장공간은 maxSdkVersion=28(Android 9 이하 녹화 저장)뿐 — 방침 7항.
  'android.permission.CAMERA': 'camera',
  'android.permission.RECORD_AUDIO': 'microphone',
  'android.permission.WRITE_EXTERNAL_STORAGE': 'storage',
  // FloatWeb+ (2026-11-03): 창에 연 웹 페이지가 요청하고 창 안 질문에서 '허용'을 눌렀을 때만 묻는다 — 방침 7항.
  // CAMERA·RECORD_AUDIO 는 위 코드를 같이 쓴다.
  'android.permission.ACCESS_FINE_LOCATION': 'location',
  'android.permission.ACCESS_COARSE_LOCATION': 'location',
};
// 서비스의 android:permission(BIND_*) → 코드. 사용자가 시스템 설정에서 켜 주는 특별 접근이라 uses-permission 에 나오지 않는다.
// 주석에 이름만 적힌 경우를 잡지 않도록 속성 형태로만 찾는다.
const SERVICE_PERM_CODE = {
  'android.permission.BIND_ACCESSIBILITY_SERVICE': 'accessibility',
  'android.permission.BIND_SCREENING_SERVICE': 'callScreening',
  'android.permission.BIND_NOTIFICATION_LISTENER_SERVICE': 'notificationAccess',
};
const PERM_ORDER = ['callScreening', 'notificationAccess', 'accessibility', 'usage', 'overlay', 'phoneState', 'contacts', 'location', 'camera', 'microphone', 'storage', 'writeSettings', 'notifications', 'foreground', 'boot', 'battery', 'audio', 'bluetooth', 'adId'];
const DATA_ORDER = ['ads', 'billing', 'store', 'usageStats', 'purchaseReport', 'proLink', 'driveSync', 'driveBackup', 'fx', 'crypto', 'mlkit'];
// 자사 서버 경로 → 코드. 따옴표 안의 경로만 본다(주석의 <c>/entitle/ms</c> 같은 언급은 무시).
//   purchaseReport: Windows 구매 기록(…/msstore)   proLink: 폰·PC Pro 함께 쓰기(/entitle/check·play·ms)
const ENDPOINT_CODE = [
  [/msstore-report-[a-z0-9.-]+\/msstore["']/, 'purchaseReport'],
  [/["']\/entitle\/(check|play|ms)["']/, 'proLink'],
];

// 소스에 나오는 외부 호스트 → 코드. 문서·정책 링크처럼 앱이 데이터를 주고받지 않는 주소는 IGNORE.
const HOST_CODE = {
  'api.frankfurter.app': 'fx',
  'api.coingecko.com': 'crypto',
  'api.binance.com': 'crypto', 'api1.binance.com': 'crypto', 'api2.binance.com': 'crypto',
  'api3.binance.com': 'crypto', 'api4.binance.com': 'crypto',
  'www.googleapis.com': null, // Google Drive — 범위(scope)로 따로 판정
  // 자사 구매 기록 서버(Data/notify, Cloud Run). **방침 1·6항이 이 전송을 예외로 적고 있다** — 다른 앱에 붙이면 방침도 고칠 것.
  // 같은 서버가 폰·PC Pro 함께 쓰기(/entitle/*, 2026-11-26 Clipboard+·FloatNote+)도 받으므로 호스트로는 정하지 않고
  // 경로로 나눈다(ENDPOINT_CODE). **방침 1·3·6항이 proLink 를 적고 있다.**
  'msstore-report-847105046915.asia-northeast3.run.app': null,
  // 익명 사용 통계 서버(Data/events, 2026-11-11). **방침 1·7항이 이 전송을 적고 있다.**
  'codedac-events-847105046915.asia-northeast1.run.app': 'usageStats',
};
// openxmlformats.org: Office 파일(xlsx·docx·pptx)의 XML 네임스페이스 — 접속하는 주소가 아니다.
// youtube.com·wikipedia.org: FloatWeb+ 추천 사이트 목록(사용자가 고르면 창에서 직접 연다, 방침 4항) — 앱이 데이터를 주고받는 API 가 아니다.
// youtu.be: FloatWeb+ Windows '영상만 보기'가 사용자가 연 영상 주소를 알아보는 접두사 — 접속하는 API 가 아니다.
const HOST_IGNORE = /(^|\.)(android\.com|google\.com|youtube\.com|youtu\.be|wikipedia\.org|googleusercontent\.com|microsoft\.com|codedac\.com|github\.com|apache\.org|w3\.org|openxmlformats\.org|schemas\.|example\.|play\.google\.com)$/;

function walk(dir, test, acc = []) {
  let entries;
  try { entries = fs.readdirSync(dir, { withFileTypes: true }); } catch { return acc; }
  for (const e of entries) {
    if (['.git', '.gradle', '.idea', 'node_modules', 'bin', 'obj'].includes(e.name)) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) walk(full, test, acc);
    else if (test(full, e.name)) acc.push(full);
  }
  return acc;
}
const read = (f) => fs.readFileSync(f, 'utf8');
// 빌드 산출물과 테스트 코드는 앱이 실제로 하는 일이 아니므로 뺀다(테스트의 example.com 같은 주소가 섞인다).
const notBuild = (f) => !/[\\/](build|test|androidTest)[\\/]/.test(f);
const sortBy = (list, order) => [...new Set(list)].sort((a, b) => order.indexOf(a) - order.indexOf(b));

function scanAndroid(project) {
  const root = path.join(APPS_ROOT, project);
  const data = [];
  const perms = [];
  const warnings = [];

  for (const f of walk(root, (p, n) => n === 'AndroidManifest.xml' && notBuild(p) && /[\\/]src[\\/]main[\\/]/.test(p))) {
    for (const m of read(f).matchAll(/<uses-permission[^>]*android:name="([^"]+)"/g)) {
      if (PERM_CODE[m[1]]) perms.push(PERM_CODE[m[1]]);
    }
    for (const m of read(f).matchAll(/android:permission="([^"]+)"/g)) {
      if (SERVICE_PERM_CODE[m[1]]) perms.push(SERVICE_PERM_CODE[m[1]]);
    }
  }
  const merged = walk(root, (p, n) => n === 'AndroidManifest.xml' && /merged_manifest/.test(p));
  const mergedRelease = merged.filter((p) => /release/i.test(p));
  const mergedFile = (mergedRelease[0] || merged[0]) || null;
  if (mergedFile) {
    const src = read(mergedFile);
    if (/com\.google\.android\.gms\.permission\.AD_ID/.test(src) && !/AD_ID"[^>]*tools:node="remove"/.test(src)) perms.push('adId');
  }

  const gradle = walk(root, (p, n) => notBuild(p) && /^(build\.gradle(\.kts)?|libs\.versions\.toml)$/.test(n)).map(read).join('\n');
  if (/play-services-ads/.test(gradle)) {
    data.push('ads');
    if (!mergedFile) { perms.push('adId'); warnings.push('merged manifest 없음 — 광고 SDK 가 있으므로 광고 ID 를 있다고 간주'); }
  }
  if (/com\.android\.billingclient|[:"']billing(-ktx)?[:"']/.test(gradle)) data.push('billing');
  if (/com\.google\.mlkit/.test(gradle)) data.push('mlkit');

  for (const f of walk(root, (p, n) => notBuild(p) && /\.(kt|java)$/.test(n))) {
    const src = read(f);
    for (const [re, code] of ENDPOINT_CODE) if (re.test(src)) data.push(code);
    if (/drive\.appdata|DRIVE_APPDATA/.test(src)) data.push('driveSync');
    if (/auth\/drive\.file|DRIVE_FILE/.test(src)) data.push('driveBackup');
    for (const m of src.matchAll(/https?:\/\/([a-zA-Z0-9.-]+\.[a-z]{2,})/g)) {
      const host = m[1].toLowerCase();
      if (host in HOST_CODE) { if (HOST_CODE[host]) data.push(HOST_CODE[host]); }
      else if (!HOST_IGNORE.test(host)) warnings.push(`모르는 외부 호스트 ${host} (${path.basename(f)}) — HOST_CODE 에 분류하고 방침 4항 확인`);
    }
  }
  return { platform: 'android', data: sortBy(data, DATA_ORDER), perms: sortBy(perms, PERM_ORDER), mergedManifest: mergedFile ? fs.statSync(mergedFile).mtime.toISOString().slice(0, 10) : null, warnings: [...new Set(warnings)] };
}

function scanWindows(project) {
  const root = path.join(APPS_ROOT, project);
  const data = [];
  const warnings = [];
  const csproj = walk(root, (p, n) => n.endsWith('.csproj')).map(read).join('\n');
  if (/PackageReference\s+Include="Google\.Apis\.Drive/.test(csproj)) data.push('driveSync');
  for (const f of walk(root, (p, n) => n.endsWith('.cs'))) {
    const src = read(f);
    for (const [re, code] of ENDPOINT_CODE) if (re.test(src)) data.push(code);
    if (/\bStoreContext\b/.test(src)) data.push('store');
    for (const m of src.matchAll(/https?:\/\/([a-zA-Z0-9.-]+\.[a-z]{2,})/g)) {
      const host = m[1].toLowerCase();
      if (host in HOST_CODE) { if (HOST_CODE[host]) data.push(HOST_CODE[host]); }
      else if (!HOST_IGNORE.test(host)) warnings.push(`모르는 외부 호스트 ${host} (${path.basename(f)})`);
    }
  }
  return { platform: 'windows', data: sortBy(data, DATA_ORDER), perms: [], warnings: [...new Set(warnings)] };
}

const out = {};
for (const [slug, project] of Object.entries(ANDROID_PROJECT)) out[slug] = scanAndroid(project);
for (const [slug, project] of Object.entries(WINDOWS_PROJECT)) out[slug] = scanWindows(project);

for (const [slug, r] of Object.entries(out)) {
  console.log(`${slug.padEnd(14)} data: ${r.data.join(', ') || '-'} | perms: ${r.perms.join(', ') || '-'}${r.mergedManifest ? ` | merged ${r.mergedManifest}` : ''}`);
  for (const w of r.warnings) console.warn(`   ! ${w}`);
  delete r.warnings;
}
fs.writeFileSync(OUT, JSON.stringify(out, null, 2) + '\n');
console.log(`\n저장: scripts/app_privacy.json (${Object.keys(out).length}개 앱)`);
