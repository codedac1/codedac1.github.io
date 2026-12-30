# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-crypto-ticker-apps-android"; W="compare-crypto-tickers-windows"
EA="crypto-price-ticker-over-other-apps-android"; EW="crypto-price-ticker-on-top-windows"
D="2026-12-30"
en={"new":{A:{"app":"floatcrypto","updated":D,
"title":"Floating crypto price tickers for Android compared: 7 apps, overlays, widgets and alerts",
"desc":"FloatCrypto+, FloatDot, OKX, Gate, CoinMarketCap, Bitcoin Ticker Widget and Simple Crypto Widget compared: which float prices over other apps, and which need an exchange app.",
"intro":"If you already use OKX or Gate, try the floating price window inside that app first: it is free and shows that exchange's own prices. If you want a floating ticker without an exchange app or an account, choose FloatCrypto+. If seeing the price on your home screen is enough, a home-screen widget such as Simple Crypto Widget is simpler and covers nothing.",
"sections":[
{"h":"Who wrote this","p":["We make FloatCrypto+, one of the apps below. The facts about the other apps come from their Google Play listings and their own help pages, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is by downloads, not by our preference. Prices in all of these apps are for information only, and nothing here is investment advice."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Floats over other apps","What it is","Price alerts","Ads"],"rows":[
["CoinMarketCap","10M+","Has a floating price widget for your watchlist; its guide only describes using it in other parts of CoinMarketCap","Price tracker with news and portfolio","Yes","Yes"],
["Gate","10M+","Yes, turned on inside the app","Exchange app","Not stated","Not shown in the listing"],
["OKX","10M+","Yes, turned on inside the app","Exchange app","Not stated","Not shown in the listing"],
["Bitcoin Ticker Widget","1M+","Not stated; home and lock screen widgets","Price tracker with charts","Yes","Yes, removed in Pro"],
["Simple Crypto Widget","100K+","No, home screen widget","Widget only, open source","Not stated","Not shown in the listing"],
["FloatCrypto+ (ours)","500+","Yes","Price ticker, no trading","Yes","Yes, in the free version"],
["FloatDot","100+","Yes, as scrolling text on a small dot","Many small tools, crypto is one of them","For stocks, gold and silver; not stated for crypto","Not shown in the listing"]]}},
{"h":"Which one fits you","p":[
"You trade on OKX: its floating widget can show the pairs you select, and also the profit or loss of your open positions.",
"You trade on Gate: its floating window shows 3 to 8 markets per page and can switch between them by itself. You can set the font size and transparency.",
"You want no exchange app and no sign-up: FloatCrypto+. It shows several coins on one line with the price, the 24-hour change or both, and has home screen widgets too.",
"Gold, oil and US stock tokens next to your coins: FloatCrypto+. The stock prices come from tokens on Binance, not from the stock exchange itself.",
"Prices only on the home screen: Simple Crypto Widget shows the price from more than 80 exchanges. FloatCrypto+ and Bitcoin Ticker Widget also have widgets.",
"Order book, live trades and portfolio: Bitcoin Ticker Widget.",
"Weather, reminders and news in the same floating dot: FloatDot.",
"The same ticker on a PC: FloatCrypto+ also has a Windows app, and Pro bought on one works on the other with the same Google account."]},
{"h":"Where FloatCrypto+ is weaker","p":["It is a price ticker only. You cannot trade, see your positions or track a portfolio. Prices are checked at intervals, every 30 seconds in the free version and every 10 seconds in Pro, so for fast trading use your exchange's own app. It follows up to 5 items in the free version and up to 10 in Pro. The free version has 1 price alert and shows ads. A coin that is not traded on Binance may not be in the list. It has far fewer downloads than the exchange apps. There is no iPhone version."]},
{"h":"Why a floating ticker can stop or freeze on Android","p":["Every floating window needs the \"Display over other apps\" permission. Some phones call it \"Appear on top\". The app also has to keep running in the background. Both Gate and OKX say this in their help pages, and OKX suggests turning off battery optimization for the app. The same settings are worth checking for any app here if the price stops updating."]},
{"h":"How to start with FloatCrypto+","p":[],"steps":["Install FloatCrypto+ from Google Play and allow \"Display over other apps\".","Add the coins you follow and turn on \"Show coin prices on screen\".","Drag the ticker where you want it. In Settings, choose whether it shows the price, the change % or both, and set the text size and opacity."]}],
"faq":[
{"q":"What is the best app to show the Bitcoin price on top of other apps on Android?","a":"If you use OKX or Gate, their own floating window is the natural choice. If you do not want an exchange app or an account, FloatCrypto+ floats Bitcoin and other coins over any app and has price alerts."},
{"q":"Can I see crypto prices while watching YouTube or playing a game?","a":"Yes, with an app that floats over other apps, such as FloatCrypto+, OKX, Gate or FloatDot. A home screen widget is hidden as soon as you open another app."},
{"q":"Can I get a Bitcoin price alert without an exchange account?","a":"Yes. FloatCrypto+ needs no account and notifies you when a coin goes above or below your target. CoinMarketCap and Bitcoin Ticker Widget also list price alerts."},
{"q":"Are the prices in these apps real-time?","a":"Not exactly. Each app uses its own source and update interval, so the same coin can show slightly different prices. Treat them as information and check your exchange before you act on a price."}]},
W:{"app":"floatcryptowin","updated":D,
"title":"Crypto price tickers for Windows compared: 6 ways to keep prices on screen",
"desc":"BitTab, BTC Widget Pro, Coin & Stock Monitor, Finance Toolbar, FloatCrypto+ and TrenchHQ compared: where prices stay on screen, alerts, data sources and what is free.",
"intro":"For one slim line of coin prices above every window, with price alerts and charts, choose FloatCrypto+. For on-chain tokens, wallet activity and several panels, choose TrenchHQ, which is free and open source. If you want prices on the Windows 11 taskbar itself, use the Coin & Stock Monitor mod. If you mostly follow stocks and want a full-width scrolling bar, look at Finance Toolbar.",
"sections":[
{"h":"Who wrote this","p":["We make FloatCrypto+, one of the tools below. The facts about the others come from their Microsoft Store listings, official websites and published source pages, checked on December 30, 2026. \"Not stated\" means those pages do not say. The order is alphabetical. Prices in all of these tools are for information only, and nothing here is investment advice."]},
{"h":"At a glance","p":[],"table":{"head":["Tool","Where prices stay","What it follows","Price alerts","Cost"],"rows":[
["BitTab","A bar at the top or bottom of the screen, or a box you place anywhere","Coins from 60+ exchanges, NFT prices","Yes","Free version with ads and item limits, and a yearly Pro license"],
["BTC Widget Pro","A desktop widget that can become a floating window above other windows","Hundreds of crypto pairs","Yes","Paid"],
["Coin & Stock Monitor","On the left side of the Windows 11 taskbar","Up to 4 coins or stocks","Not stated","Free, open source, runs in Windhawk"],
["Finance Toolbar","A scrolling or fixed bar you can pin on top","Stocks, currencies and crypto from Yahoo Finance","Yes","Paid"],
["FloatCrypto+ (ours)","A one-line ticker above every window","Coins on Binance, gold, oil and US stock tokens","Yes","Free version, and a paid Pro"],
["TrenchHQ","Floating overlays or panels at the screen edges","Coins on 13 exchanges, on-chain pools, wallets, X feeds","Not stated","Free, open source"]]}},
{"h":"Which one fits you","p":[
"A small ticker that does not interrupt typing: FloatCrypto+. It never takes the cursor from the program you are using, and you can fold it into a small icon at the screen edge.",
"New tokens that are not on big exchanges: TrenchHQ. It follows pools on Solana, Ethereum, Base, BNB Smart Chain and Robinhood Chain. Some of these feeds need your own data provider key.",
"Nothing floating at all: Coin & Stock Monitor puts prices on the taskbar. It works only on the main monitor's horizontal taskbar.",
"Stocks first, crypto second: Finance Toolbar.",
"Profit and loss of what you hold: BitTab, or Finance Toolbar for a stock list.",
"The same watchlist on your phone: FloatCrypto+ also has an Android app. Pro keeps the watchlist and price alerts the same on both, and Pro bought on one works on the other with the same Google account.",
"A Mac: Finance Toolbar has a Mac version."]},
{"h":"Where FloatCrypto+ is weaker","p":["Prices come from Binance, with CoinGecko as a backup, so you cannot choose another exchange, and a coin that is not traded on Binance may not be in the list. It does not follow on-chain pools, wallets or NFTs, and it has no portfolio or profit calculation. Prices are checked every 30 seconds in the free version and every 10 seconds in Pro. It follows up to 5 items in the free version and up to 10 in Pro, and the free version has 1 price alert and the 1-day chart. Clicks do not pass through the ticker, so drag it to a free spot. There is no Mac version."]},
{"h":"Can Windows do this by itself?","p":["Windows has no built-in price ticker that stays above other windows. Microsoft's free PowerToys gets close: open your exchange's chart in its own small browser window and press Win+Ctrl+T, and that window stays on top. It takes more space than a ticker and has no price alerts of its own, but you see exactly the page you already use."]},
{"h":"How to start with FloatCrypto+","p":[],"steps":["Install FloatCrypto+ from the Microsoft Store and add the coins you want to follow.","Press Ctrl+Alt+B to show the ticker, then drag it where you like.","To get a price alert, open a coin's ⋮ menu in the watchlist and set a target above or below the current price."]}],
"faq":[
{"q":"How do I keep the Bitcoin price always on top in Windows?","a":"Use a ticker that stays above other windows, such as FloatCrypto+, TrenchHQ or BTC Widget Pro. In FloatCrypto+, add Bitcoin and press Ctrl+Alt+B to show or hide the ticker."},
{"q":"Can I show crypto prices on the Windows 11 taskbar?","a":"Windows has no setting for this. The Coin & Stock Monitor mod for Windhawk shows up to 4 prices on the left side of the taskbar. You can also place a FloatCrypto+ or TrenchHQ ticker just above the taskbar."},
{"q":"Is there a free crypto ticker for Windows?","a":"TrenchHQ and Coin & Stock Monitor are free and open source. FloatCrypto+ and BitTab have a free version and a paid Pro. The Windows version of FloatCrypto+ has no ads."},
{"q":"Do these tickers need my exchange account?","a":"FloatCrypto+, TrenchHQ and BitTab say they need no exchange login for prices. Never enter an exchange password or a wallet recovery phrase into a price ticker."}]}},
"edit":{EA:{"updated":D,
"desc":"Keep a crypto ticker on screen while you watch videos, read or chat, and get notified when a coin crosses your target price.",
"intro":"A home screen widget disappears as soon as you open another app, so checking the market means leaving whatever you are doing. A floating ticker keeps the prices you follow on screen over any app. Some exchange apps have one built in. This guide shows how to do it without an exchange app.",
"sections":[
{"h":"Set up a floating ticker with FloatCrypto+","p":["FloatCrypto+ (our app) floats a price ticker over every app, such as YouTube, news, a game or a chat. Drag it anywhere, change its text size and lower its opacity so it doesn't cover what you are reading. It can show the price, the 24-hour change or both."],"steps":[
"Install FloatCrypto+ from Google Play and allow \"Display over other apps\".",
"Add the coins you follow to your watchlist and drag them into your order. Gold, oil and US stock tokens are in the same list.",
"Turn on \"Show coin prices on screen\" and drag the ticker where you like.",
"Set an upper or lower price alert from a coin's ⋮ menu to be notified when the market crosses it."]},
{"h":"Good to know","p":[
"Prices come from Binance, with an automatic backup source. They are updated every 30 seconds in the free version and every 10 seconds in Pro. They are for information only, and the app does not trade or connect to an exchange account. Nothing here is investment advice.",
"The free version follows up to 5 items and has 1 price alert and the 1-day chart. Pro follows up to 10 items and adds unlimited alerts, 7-day and 30-day charts and no ads.",
"There are also two home screen widgets, one for your whole list and one for a single price. The app has a dark theme only."]}],
"faq":[
{"q":"Can I see crypto prices over YouTube or a game?","a":"Yes. The ticker floats on top of other apps once you allow \"Display over other apps\"."},
{"q":"Are the prices real-time?","a":"Not exactly. They are updated every 30 seconds in the free version and every 10 seconds in Pro, and are for information only."}]},
EW:{"updated":D,
"desc":"Watch the coins you follow while you work: a slim price ticker above every window, price alerts as desktop notifications, and 1-day to 30-day charts.",
"intro":"Keeping an exchange tab open means switching to it every time you want a price. A floating ticker keeps the coins you follow in view above every window.",
"sections":[
{"h":"Set up FloatCrypto+ for Windows","p":["FloatCrypto+ for Windows (our app) keeps a slim ticker on top of every window, showing each coin's price and 24-hour change. You can also show only one of the two. It never takes focus, so your cursor stays where you were typing."],"steps":[
"Install FloatCrypto+ from the Microsoft Store; it lives in the system tray.",
"Pick coins from the Binance pairs, or gold, oil and US stock tokens, and drag them into your order.",
"Press Ctrl+Alt+B to show the ticker and place it anywhere. Adjust its opacity and text size, or fold it into a small icon at the screen edge.",
"Set a target above or below the current price to get a desktop notification when the market crosses it. Double-click a coin in the watchlist for its chart."]},
{"h":"Good to know","p":[
"Hover the tray icon for a price table, and show or hide the ticker with Ctrl+Alt+B. You can change the shortcuts in Settings. Prices come from Binance's public market data with an automatic backup source, and are updated every 30 seconds in the free version and every 10 seconds in Pro. They are for information only; the app doesn't trade or connect to an exchange account, and nothing in it is investment advice.",
"The free version follows up to 5 items and has 1 price alert and the 1-day chart. Pro follows up to 10 items and adds unlimited alerts and 7-day and 30-day charts. The app has a dark theme only and shows no ads."]}],
"faq":[
{"q":"Does the ticker get in the way of my work?","a":"It never takes focus. If it covers something, lower its opacity, fold it into a small icon, or hide it with Ctrl+Alt+B."},
{"q":"Does it need my exchange account?","a":"No. It reads public market data only and never trades or holds funds."}]}}}
ko={"new":{A:{"app":"floatcrypto","updated":D,
"title":"안드로이드 코인 시세 띄우기 앱 7가지 비교: 플로팅 티커, 위젯, 가격 알림",
"desc":"FloatCrypto+, FloatDot, OKX, Gate, CoinMarketCap, Bitcoin Ticker Widget, Simple Crypto Widget을 비교했습니다. 다른 앱 위에 시세가 뜨는지, 거래소 앱이 필요한지 확인하세요.",
"intro":"이미 OKX나 Gate를 쓰고 있다면 그 앱 안에 있는 플로팅 시세 창부터 써 보세요. 무료이고 그 거래소의 시세를 그대로 보여 줍니다. 거래소 앱이나 가입 없이 시세를 띄우고 싶다면 FloatCrypto+가 맞습니다. 홈 화면에서만 봐도 충분하다면 Simple Crypto Widget 같은 홈 화면 위젯이 더 간단하고 화면도 가리지 않습니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 FloatCrypto+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글과 각 회사의 도움말에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다. 모든 앱의 시세는 참고용이며, 이 글은 투자 조언이 아닙니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","다른 앱 위에서","어떤 앱인가요","가격 알림","광고"],"rows":[
["CoinMarketCap","1000만+","관심 목록 시세를 띄우는 플로팅 위젯이 있음. 안내 글에는 CoinMarketCap의 다른 화면에서 쓰는 경우만 나옴","뉴스와 포트폴리오가 있는 시세 앱","있음","있음"],
["Gate","1000만+","됨, 앱 안에서 켬","거래소 앱","표시 없음","소개 글에 표시 없음"],
["OKX","1000만+","됨, 앱 안에서 켬","거래소 앱","표시 없음","소개 글에 표시 없음"],
["Bitcoin Ticker Widget","100만+","표시 없음, 홈·잠금 화면 위젯","차트가 있는 시세 앱","있음","있음, Pro에서 없어짐"],
["Simple Crypto Widget","10만+","안 됨, 홈 화면 위젯","위젯만 있음, 오픈 소스","표시 없음","소개 글에 표시 없음"],
["FloatCrypto+ (저희 앱)","500+","됨","시세 티커, 거래 기능 없음","있음","무료판에 있음"],
["FloatDot","100+","됨, 작은 점에 글자가 흐름","여러 작은 도구 모음, 코인은 그중 하나","주식·금·은은 있음, 코인은 표시 없음","소개 글에 표시 없음"]]}},
{"h":"나에게 맞는 앱은","p":[
"OKX에서 거래한다면: OKX의 플로팅 위젯은 고른 거래쌍의 시세는 물론 열려 있는 포지션의 손익도 보여 줍니다.",
"Gate에서 거래한다면: Gate의 플로팅 창은 한 쪽에 3~8개 종목을 보여 주고 자동으로 넘길 수 있습니다. 글자 크기와 투명도도 정할 수 있습니다.",
"거래소 앱도 가입도 원하지 않는다면: FloatCrypto+. 여러 코인을 한 줄로 띄우고 가격, 24시간 변동률, 또는 둘 다 보여 줍니다. 홈 화면 위젯도 있습니다.",
"금, 원유, 미국 주식 토큰을 코인과 함께 보고 싶다면: FloatCrypto+. 주식 시세는 증권거래소가 아니라 바이낸스에서 거래되는 토큰의 시세입니다.",
"홈 화면에서만 본다면: Simple Crypto Widget은 80곳이 넘는 거래소의 시세를 보여 줍니다. FloatCrypto+와 Bitcoin Ticker Widget에도 위젯이 있습니다.",
"호가창, 실시간 체결, 포트폴리오가 필요하다면: Bitcoin Ticker Widget.",
"날씨, 할 일 알림, 뉴스까지 점 하나로 보고 싶다면: FloatDot.",
"PC에서도 같은 티커를 쓰고 싶다면: FloatCrypto+는 윈도우 앱도 있고, 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다."]},
{"h":"FloatCrypto+가 부족한 점","p":["시세만 보여 주는 앱입니다. 거래를 하거나 포지션을 보거나 포트폴리오를 관리할 수 없습니다. 시세는 무료판에서 30초마다, Pro에서 10초마다 갱신하므로 빠른 매매에는 거래소 앱을 쓰세요. 무료판은 5개까지, Pro는 10개까지 담을 수 있습니다. 무료판은 가격 알림이 1개이고 광고가 있습니다. 바이낸스에서 거래되지 않는 코인은 목록에 없을 수 있습니다. 다운로드 수는 거래소 앱보다 훨씬 적습니다. 아이폰 버전은 없습니다."]},
{"h":"안드로이드에서 띄운 시세가 멈추거나 사라지는 이유","p":["화면 위에 띄우는 창은 모두 \"다른 앱 위에 표시\" 권한이 필요합니다. 휴대폰에 따라 이름이 조금 다를 수 있습니다. 앱이 백그라운드에서 계속 실행되고 있어야 하기도 합니다. Gate와 OKX 모두 도움말에서 이 점을 설명하고, OKX는 앱의 배터리 최적화를 끄라고 권합니다. 여기 나온 어떤 앱이든 시세가 멈추면 이 설정부터 확인해 보세요."]},
{"h":"FloatCrypto+ 시작하기","p":[],"steps":["Google Play에서 FloatCrypto+를 설치하고 \"다른 앱 위에 표시\"를 허용합니다.","보고 싶은 코인을 추가하고 \"코인 시세를 화면에 띄우기\"를 켭니다.","티커를 원하는 자리로 끌어 놓습니다. 설정에서 가격, 변동률, 둘 다 가운데 무엇을 보여 줄지 고르고 텍스트 크기와 불투명도를 맞춥니다."]}],
"faq":[
{"q":"안드로이드에서 비트코인 가격을 다른 앱 위에 띄우는 앱은 무엇이 좋나요?","a":"OKX나 Gate를 쓴다면 그 앱의 플로팅 창이 자연스러운 선택입니다. 거래소 앱이나 가입이 싫다면 FloatCrypto+가 비트코인과 다른 코인 시세를 어떤 앱 위에나 띄우고, 가격 알림도 있습니다."},
{"q":"유튜브를 보거나 게임을 하면서 코인 시세를 볼 수 있나요?","a":"볼 수 있습니다. FloatCrypto+, OKX, Gate, FloatDot처럼 다른 앱 위에 뜨는 앱을 쓰세요. 홈 화면 위젯은 다른 앱을 열면 바로 가려집니다."},
{"q":"거래소에 가입하지 않고 비트코인 가격 알림을 받을 수 있나요?","a":"받을 수 있습니다. FloatCrypto+는 가입 없이 코인이 목표 가격보다 오르거나 내리면 알려 줍니다. CoinMarketCap과 Bitcoin Ticker Widget의 소개 글에도 가격 알림이 있습니다."},
{"q":"이 앱들의 시세는 실시간인가요?","a":"완전한 실시간은 아닙니다. 앱마다 시세를 가져오는 곳과 갱신 간격이 달라서 같은 코인도 가격이 조금 다르게 보일 수 있습니다. 참고용으로 보고, 가격을 보고 행동하기 전에는 거래소에서 확인하세요."}]},
W:{"app":"floatcryptowin","updated":D,
"title":"윈도우 코인 시세 프로그램 6가지 비교: 화면에 시세를 계속 띄우는 방법",
"desc":"BitTab, BTC Widget Pro, Coin & Stock Monitor, Finance Toolbar, FloatCrypto+, TrenchHQ를 비교했습니다. 시세가 어디에 뜨는지, 알림이 있는지, 무엇이 무료인지 확인하세요.",
"intro":"모든 창 위에 코인 시세를 얇은 한 줄로 띄우고 가격 알림과 차트도 쓰고 싶다면 FloatCrypto+가 맞습니다. 온체인 토큰과 지갑 활동을 여러 패널로 보고 싶다면 무료 오픈 소스인 TrenchHQ를 고르세요. 윈도우 11 작업 표시줄 자체에 시세를 넣고 싶다면 Coin & Stock Monitor 모드를 쓰세요. 주로 주식을 보고 화면 너비만큼 긴 흐르는 막대를 원한다면 Finance Toolbar를 살펴보세요.",
"sections":[
{"h":"누가 썼나요","p":["아래 도구 가운데 FloatCrypto+는 저희가 만든 앱입니다. 다른 도구에 관한 내용은 Microsoft Store 소개 글, 공식 사이트, 공개된 소스 페이지에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 그 페이지에 나와 있지 않다는 뜻입니다. 순서는 알파벳순입니다. 모든 도구의 시세는 참고용이며, 이 글은 투자 조언이 아닙니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["도구","시세가 뜨는 자리","볼 수 있는 것","가격 알림","비용"],"rows":[
["BitTab","화면 위나 아래의 막대, 또는 원하는 곳에 두는 상자","60곳이 넘는 거래소의 코인, NFT 가격","있음","광고와 개수 제한이 있는 무료판과 1년짜리 Pro 라이선스"],
["BTC Widget Pro","바탕 화면 위젯, 다른 창 위에 뜨는 창으로 바꿀 수 있음","코인 거래쌍 수백 개","있음","유료"],
["Coin & Stock Monitor","윈도우 11 작업 표시줄 왼쪽","코인이나 주식 4개까지","표시 없음","무료 오픈 소스, Windhawk에서 실행"],
["Finance Toolbar","흐르거나 멈춰 있는 막대, 맨 위에 고정 가능","Yahoo Finance의 주식·통화·코인","있음","유료"],
["FloatCrypto+ (저희 앱)","모든 창 위의 한 줄 티커","바이낸스의 코인, 금, 원유, 미국 주식 토큰","있음","무료판과 유료 Pro"],
["TrenchHQ","떠 있는 창이나 화면 가장자리 패널","거래소 13곳의 코인, 온체인 풀, 지갑, X 피드","표시 없음","무료 오픈 소스"]]}},
{"h":"나에게 맞는 도구는","p":[
"타자를 방해하지 않는 작은 티커를 원한다면: FloatCrypto+. 쓰고 있는 프로그램에서 커서를 빼앗지 않고, 화면 가장자리의 작은 아이콘으로 접을 수 있습니다.",
"큰 거래소에 없는 새 토큰을 본다면: TrenchHQ. Solana, Ethereum, Base, BNB Smart Chain, Robinhood Chain의 풀을 볼 수 있습니다. 일부 시세에는 데이터 제공 업체의 키를 직접 넣어야 합니다.",
"떠 있는 창이 싫다면: Coin & Stock Monitor가 작업 표시줄에 시세를 넣어 줍니다. 주 모니터의 가로 작업 표시줄에서만 됩니다.",
"주식이 먼저이고 코인은 그다음이라면: Finance Toolbar.",
"가지고 있는 자산의 손익을 보고 싶다면: BitTab, 주식 목록이라면 Finance Toolbar.",
"휴대폰에서도 같은 관심 목록을 보고 싶다면: FloatCrypto+는 안드로이드 앱도 있습니다. Pro에서는 관심 목록과 가격 알림이 양쪽에서 똑같이 유지되고, 한쪽에서 산 Pro를 같은 Google 계정으로 다른 쪽에서도 씁니다.",
"맥을 쓴다면: Finance Toolbar에 맥 버전이 있습니다."]},
{"h":"FloatCrypto+가 부족한 점","p":["시세는 바이낸스에서 가져오고 CoinGecko를 예비로 씁니다. 다른 거래소를 고를 수 없고, 바이낸스에서 거래되지 않는 코인은 목록에 없을 수 있습니다. 온체인 풀, 지갑, NFT는 볼 수 없고 포트폴리오나 손익 계산도 없습니다. 시세는 무료판에서 30초마다, Pro에서 10초마다 갱신합니다. 무료판은 5개까지, Pro는 10개까지 담을 수 있고, 무료판은 가격 알림이 1개이며 차트는 1일만 볼 수 있습니다. 클릭이 티커를 통과하지 않으므로 빈 자리로 끌어 두어야 합니다. 맥 버전은 없습니다."]},
{"h":"윈도우 기능만으로 할 수 있나요","p":["윈도우에는 다른 창 위에 머무는 시세 표시 기능이 없습니다. Microsoft의 무료 도구인 PowerToys를 쓰면 비슷하게 할 수 있습니다. 거래소 차트를 작은 브라우저 창으로 따로 열고 Win+Ctrl+T를 누르면 그 창이 맨 위에 머뭅니다. 티커보다 자리를 많이 차지하고 자체 가격 알림은 없지만, 늘 보던 페이지를 그대로 볼 수 있습니다."]},
{"h":"FloatCrypto+ 시작하기","p":[],"steps":["Microsoft Store에서 FloatCrypto+를 설치하고 보고 싶은 코인을 추가합니다.","Ctrl+Alt+B를 눌러 티커를 띄우고 원하는 자리로 끌어 놓습니다.","가격 알림을 받으려면 관심 목록에서 코인의 ⋮ 메뉴를 열고 지금 가격보다 높거나 낮은 목표를 정합니다."]}],
"faq":[
{"q":"윈도우에서 비트코인 가격을 항상 위에 띄우려면 어떻게 하나요?","a":"FloatCrypto+, TrenchHQ, BTC Widget Pro처럼 다른 창 위에 머무는 티커를 쓰세요. FloatCrypto+에서는 비트코인을 추가하고 Ctrl+Alt+B를 누르면 티커가 나타나거나 숨겨집니다."},
{"q":"윈도우 11 작업 표시줄에 코인 시세를 표시할 수 있나요?","a":"윈도우 설정에는 이런 기능이 없습니다. Windhawk용 Coin & Stock Monitor 모드를 쓰면 작업 표시줄 왼쪽에 시세를 4개까지 표시합니다. FloatCrypto+나 TrenchHQ의 티커를 작업 표시줄 바로 위에 두는 방법도 있습니다."},
{"q":"윈도우용 무료 코인 시세 프로그램이 있나요?","a":"TrenchHQ와 Coin & Stock Monitor는 무료 오픈 소스입니다. FloatCrypto+와 BitTab은 무료판과 유료 Pro가 있습니다. FloatCrypto+ 윈도우 버전에는 광고가 없습니다."},
{"q":"이런 시세 프로그램에 거래소 계정이 필요한가요?","a":"FloatCrypto+, TrenchHQ, BitTab은 시세를 보는 데 거래소 로그인이 필요 없다고 안내합니다. 시세 프로그램에 거래소 비밀번호나 지갑 복구 문구를 절대 입력하지 마세요."}]}},
"edit":{EA:{"updated":D,
"desc":"영상을 보거나 글을 읽고 채팅하는 동안에도 코인 시세를 화면에 띄워 두고, 목표 가격을 넘으면 알림을 받는 법을 정리했습니다.",
"intro":"홈 화면 위젯은 다른 앱을 열면 바로 가려져서, 시세를 보려면 하던 일을 멈춰야 합니다. 플로팅 시세 표시줄은 보는 코인의 시세를 어떤 앱 위에든 띄워 둡니다. 이런 기능이 들어 있는 거래소 앱도 있습니다. 이 글에서는 거래소 앱 없이 하는 방법을 소개합니다.",
"sections":[
{"h":"FloatCrypto+로 시세 표시줄 띄우기","p":["FloatCrypto+(저희 앱)는 유튜브·뉴스·게임·채팅 등 모든 앱 위에 시세 표시줄을 띄웁니다. 어디로든 끌어 두고, 글자 크기를 바꾸고, 불투명도를 낮춰 읽던 내용을 가리지 않게 할 수 있습니다. 가격, 24시간 변동률, 또는 둘 다 보여 줄 수 있습니다."],"steps":[
"Google Play에서 FloatCrypto+를 설치하고 '다른 앱 위에 표시'를 허용합니다.",
"보는 코인을 관심 목록에 넣고 원하는 순서로 끌어 정렬합니다. 금, 원유, 미국 주식 토큰도 같은 목록에 넣을 수 있습니다.",
"'코인 시세를 화면에 띄우기'를 켜고 표시줄을 원하는 자리로 끌어 놓습니다.",
"코인의 ⋮ 메뉴에서 위·아래 목표 가격 알림을 걸면 시세가 그 가격을 넘을 때 알려 줍니다."]},
{"h":"알아 둘 점","p":[
"시세는 바이낸스 자료이며, 받지 못하면 예비 자료로 자동 전환됩니다. 무료판은 30초마다, Pro는 10초마다 갱신합니다. 시세는 참고용이며 앱은 거래를 하거나 거래소 계정에 연결하지 않습니다. 투자 조언이 아닙니다.",
"무료판은 5개까지 담을 수 있고 가격 알림 1개와 1일 차트를 쓸 수 있습니다. Pro는 10개까지 담을 수 있고 알림 무제한, 7일·30일 차트, 광고 없음이 더해집니다.",
"홈 화면 위젯도 두 가지 있습니다. 하나는 관심 목록 전체, 하나는 한 종목의 가격을 보여 줍니다. 앱 화면은 어두운 테마만 있습니다."]}],
"faq":[
{"q":"유튜브나 게임 위에서도 코인 시세를 볼 수 있나요?","a":"네. '다른 앱 위에 표시'를 허용하면 시세 표시줄이 다른 앱 위에 떠 있습니다."},
{"q":"시세는 실시간인가요?","a":"완전한 실시간은 아닙니다. 무료판은 30초마다, Pro는 10초마다 갱신하며 참고용입니다."}]},
EW:{"updated":D,
"desc":"작업하면서 보는 코인 시세를 확인하는 법. 모든 창 위의 얇은 시세 표시줄, 데스크톱 알림으로 오는 가격 알림, 1일부터 30일까지의 차트를 소개합니다.",
"intro":"거래소 탭을 열어 두면 시세를 볼 때마다 탭을 오가야 합니다. 플로팅 시세 표시줄은 보는 코인을 모든 창 위에 계속 보여 줍니다.",
"sections":[
{"h":"Windows용 FloatCrypto+ 설정하기","p":["Windows용 FloatCrypto+(저희 앱)는 모든 창 위에 얇은 시세 표시줄을 띄워 코인별 가격과 24시간 변동률을 보여 줍니다. 둘 가운데 하나만 보이게 할 수도 있습니다. 포커스를 빼앗지 않아 치던 자리에 커서가 그대로 있습니다."],"steps":[
"Microsoft Store에서 FloatCrypto+를 설치합니다. 시스템 트레이에 상주합니다.",
"바이낸스 거래쌍의 코인이나 금, 원유, 미국 주식 토큰을 골라 원하는 순서로 끌어 정렬합니다.",
"Ctrl+Alt+B를 눌러 시세 표시줄을 띄우고 원하는 곳에 둡니다. 불투명도와 글자 크기를 조절하거나, 화면 가장자리의 작은 아이콘으로 접어 둡니다.",
"현재가보다 위나 아래에 목표를 걸면 시세가 넘을 때 데스크톱 알림이 옵니다. 관심 목록에서 코인을 더블클릭하면 차트가 열립니다."]},
{"h":"알아 둘 점","p":[
"트레이 아이콘에 마우스를 올리면 시세표가 보이고, Ctrl+Alt+B로 표시줄을 띄우거나 숨길 수 있습니다. 단축키는 설정에서 바꿀 수 있습니다. 시세는 바이낸스 공개 시장 데이터이며, 받지 못하면 예비 자료로 자동 전환됩니다. 무료판은 30초마다, Pro는 10초마다 갱신합니다. 시세는 참고용이며 앱은 거래를 하거나 거래소 계정에 연결하지 않고, 투자 조언이 아닙니다.",
"무료판은 5개까지 담을 수 있고 가격 알림 1개와 1일 차트를 쓸 수 있습니다. Pro는 10개까지 담을 수 있고 알림 무제한과 7일·30일 차트가 더해집니다. 앱 화면은 어두운 테마만 있고 광고는 없습니다."]}],
"faq":[
{"q":"시세 표시줄이 작업을 방해하지 않나요?","a":"포커스를 빼앗지 않습니다. 무언가를 가리면 불투명도를 낮추거나, 작은 아이콘으로 접거나, Ctrl+Alt+B로 숨길 수 있습니다."},
{"q":"거래소 계정이 필요한가요?","a":"아니요. 공개 시장 데이터만 읽고, 거래를 하거나 자금을 보관하지 않습니다."}]}}}
def body(g):
    o=[g["intro"],""]
    for s in g["sections"]:
        o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
        if "table" in s:
            t=s["table"]; o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
        o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
    return o+["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
def md(d):
    o=[]
    for k,g in d["new"].items(): o+=[f"## {g['title']}",f"`{k}`","",g["desc"],""]+body(g)
    for k,g in d["edit"].items(): o+=[f"## (edit) `{k}`","",g["desc"],""]+body(g)
    return "\n".join(o)
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko)
for d in (en,ko):
    for g in d["new"].values():
        for s in g["sections"]:
            if "table" in s: assert all(len(r)==len(s["table"]["head"]) for r in s["table"]["rows"])
print("ok")
