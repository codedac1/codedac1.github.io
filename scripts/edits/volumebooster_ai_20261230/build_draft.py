# -*- coding: utf-8 -*-
"""초안 원본(영어·한국어) → en.json, ko.json, draft.md. 승인 전에는 사이트에 반영하지 않는다."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
A="compare-volume-booster-apps-android"; S="make-android-phone-louder"
D="2026-12-30"
en={"new":{A:{"app":"volumebooster","updated":D,
"title":"Volume booster apps for Android compared: 8 apps and what they can really do",
"desc":"Volume Booster GOODEV, EZ Booster, Music Volume EQ, Flat Equalizer, Precise Volume, Wavelet, VolumeBooster+ and Google's Sound Amplifier compared: boost, limiter, equalizer and ads.",
"intro":"If quiet videos or a weak phone speaker are the problem, choose an app made for boosting. Volume Booster GOODEV keeps it simple, and VolumeBooster+ adds a limiter and a color that warns you when the level gets high. If you mostly want better sound in headphones, an equalizer such as Wavelet or Music Volume EQ fits better. If speech is hard to follow through headphones, try Google's free Sound Amplifier first. No app can make a speaker play louder than its hardware allows.",
"sections":[
{"h":"Who wrote this","p":["We make VolumeBooster+, one of the apps below. The facts about the other apps come from their Google Play listings, checked on December 30, 2026. \"Not stated\" means the listing does not say. The order is by downloads, not by our preference."]},
{"h":"At a glance","p":[],"table":{"head":["App","Downloads","Made for","Stated maximum","Limiter","Cost"],"rows":[
["Sound Amplifier (Google)","100M+","Clearer speech and media, headphones needed","Not stated","Not stated","Free, no ads"],
["Volume Booster GOODEV","50M+","A simple boost for speaker or headphones","Not stated","Not stated","Free, with ads"],
["Volume Booster - Sound Booster (EZ Booster)","50M+","Boost with one-tap levels and music controls","200%","Not stated","Free with ads, in-app purchases"],
["Music Volume EQ","50M+","10-band equalizer with a loudness effect","Not stated","Yes","Free with ads, Premium by subscription or one-time"],
["Flat Equalizer","10M+","10-band equalizer with a volume slider","Not stated","Not stated","Free with ads, in-app purchases"],
["Precise Volume 2.0","5M+","Finer volume steps, equalizer and automation","Not stated","Yes","Free with ads, Pro without a subscription"],
["Wavelet","5M+","Headphone correction and equalizer","No volume boost in the listing","Yes","Free without ads, in-app purchases"],
["VolumeBooster+ (ours)","10K+","Boost with a limiter and safety colors","225% (+15 dB), full range in Pro","Yes, always on","Free with ads, Pro"]]}},
{"h":"Which one fits you","p":[
"Just louder, with as few controls as possible: Volume Booster GOODEV. Its listing also says plainly that some users have reported destroyed speakers and earphones, so raise it slowly.",
"Louder, with a warning before it gets too loud: VolumeBooster+. One tap raises your device volume and then adds the boost, and the level is marked Safe, Caution or Danger.",
"Adjusting the boost while a video or game is open: VolumeBooster+ has a floating panel. EZ Booster has a widget and notification controls.",
"Better headphone sound, not just more of it: Wavelet, with more than 5,000 AutoEq profiles, or Music Volume EQ and Flat Equalizer for a 10-band equalizer.",
"A different sound preset for each app: Music Volume EQ Premium, or the app automation in Precise Volume Pro.",
"The steps between two volume levels are too big: Precise Volume.",
"Speech is hard to follow in headphones: Sound Amplifier. It can reduce noise and boost quiet sounds, and it needs headphones."]},
{"h":"What a volume booster can and cannot do","p":[
"A booster makes the audio signal stronger before it reaches the speaker. It does not add power to the speaker itself. Quiet recordings, podcasts and dialogue gain the most, because they leave room to go up.",
"Sound that is already loud gains little. Android's own loudness effect compresses anything that would go past the maximum, so loud music can sound flat or even distort. A limiter keeps the peaks under control, but it cannot create more loudness than the phone can play.",
"The percentages are not a shared scale. 225% in one app is not necessarily louder than 200% in another."]},
{"h":"Look after your speaker and your hearing","p":[
"If you hear crackling or distortion, lower the level right away. It can mean the speaker is being pushed too hard.",
"The World Health Organization says you can listen at 80 dB for up to 40 hours a week, but at 90 dB only for about four hours. It also advises keeping the device volume at no more than 60% of maximum. With a booster and headphones, use the smallest boost that works and take breaks."]},
{"h":"Where VolumeBooster+ is weaker","p":["It has far fewer downloads than the other apps here. The free version shows ads, and the full 225% range and every AutoEQ headphone profile are part of Pro. The equalizer has 5 bands, while Music Volume EQ, Flat Equalizer and Precise Volume have 10. Wavelet lists more headphone profiles. It has no separate preset for each app. On phones that need compatibility mode, some video apps and browsers do not get louder. There is no iPhone version."]},
{"h":"How to start with VolumeBooster+","p":[],"steps":["Install VolumeBooster+ from Google Play and tap Start. Your device volume goes up and the boost turns on at 150%.","Play the video or song that was too quiet, and pick a lower or higher level while you watch the Safe, Caution and Danger colors.","If it is not louder, open the built-in help. It checks your device volume and can switch to compatibility mode."]}],
"faq":[
{"q":"What is the best volume booster app for Android?","a":"It depends on the problem. For a plain boost, Volume Booster GOODEV is simple and widely used. For a boost with a limiter, safety colors and a floating panel, choose VolumeBooster+. For headphone sound quality, choose Wavelet or Music Volume EQ."},
{"q":"Can a volume booster damage my phone speaker or my hearing?","a":"Yes, very loud sound can harm both. Raise the level in small steps, lower it as soon as the sound distorts, and avoid long listening at high volume in headphones. A limiter helps against distortion, but it does not make a loud level safe for your ears."},
{"q":"How can I make my Android phone louder without an app?","a":"Turn up the media volume while something is playing, and check that nothing covers the speaker. With Bluetooth headphones, also turn up the volume on the headphones. On a Samsung phone with headphones, check Settings > Sounds and vibration > Volume > More options > Media volume limit."},
{"q":"Do volume boosters make phone calls louder?","a":"Do not count on it. These apps are made for music, videos and games, and the GOODEV listing says it is not for calls. Raise the call volume with the volume buttons during the call instead."}]}},
"edit":{S:{"updated":D,
"intro":"If videos, music or games are too quiet, start with a few settings. Sometimes the phone or the headphones are simply set too low. If that isn't enough, a volume booster can raise the output further.",
"sections":[
{"h":"Check these first","p":[
"Make sure you are turning up the media volume, not the ringtone: press a volume button while a video is playing, or open the volume panel and raise the media slider. Also check whether a case is covering the speaker.",
"With headphones or a Bluetooth speaker, turn up the volume on that device too. Samsung phones have a limit for headphones and Bluetooth speakers: Settings > Sounds and vibration > Volume > More options > Media volume limit. It does not affect the phone's own speaker.",
"If your phone has an equalizer or sound effects such as Dolby Atmos, compare the sound with them on and off."]},
{"h":"Raise the output with VolumeBooster+","p":["VolumeBooster+ (our app) raises the system output rather than one app's volume, so most videos, music and games get louder. A boost only adds on top of your device volume, so its level buttons turn the device volume up first and then add the boost, and the main screen shows both."],
"steps":["Install VolumeBooster+ from Google Play and tap Start: your device volume goes up and the boost turns on at 150%.","Play something and pick another level if you need it, or fine-tune with the slider, watching the Safe, Caution and Danger colors.","Use the equalizer presets or AutoEQ for your headphones to make it clearer, not just louder.","If nothing gets louder, open the built-in help. It checks your device volume and can switch to compatibility mode."]},
{"h":"How loud it goes, and your hearing","p":[
"VolumeBooster+ boosts up to 225% (+15 dB). The full range is part of Pro; the free version stops lower. No app can make a speaker play louder than its hardware allows, so quiet recordings gain more than loud music.",
"The dB value is an estimate, and the app is not a medical device. If you notice ear pain or ringing, lower the volume."]}],
"faq":[
{"q":"Can a volume booster damage my speaker or hearing?","a":"Very high volume can. Raise the level gradually, keep an eye on the Safe, Caution and Danger colors, and lower it if sound distorts or your ears hurt."},
{"q":"How much louder can it go?","a":"Up to 225% (+15 dB) on top of your device volume with Pro. Actual loudness varies by device, headphones and content."}]}}}
ko={"new":{A:{"app":"volumebooster","updated":D,
"title":"안드로이드 볼륨 부스터 앱 8가지 비교: 실제로 어디까지 커지나",
"desc":"Volume Booster GOODEV, EZ Booster, Music Volume EQ, Flat Equalizer, Precise Volume, Wavelet, VolumeBooster+와 Google 청각 보조 기능를 비교했습니다. 증폭, 리미터, 이퀄라이저, 광고를 확인하세요.",
"intro":"영상 소리가 작거나 휴대폰 스피커가 약한 것이 문제라면 소리를 키우는 용도로 만든 앱을 고르세요. Volume Booster GOODEV는 구성이 단순하고, VolumeBooster+에는 리미터와 소리가 커지면 알려 주는 색 표시가 있습니다. 주로 헤드폰 음질을 좋게 하고 싶다면 Wavelet이나 Music Volume EQ 같은 이퀄라이저가 더 맞습니다. 헤드폰으로 말소리를 알아듣기 어렵다면 무료인 Google 청각 보조 기능부터 써 보세요. 어떤 앱도 스피커가 낼 수 있는 소리보다 더 크게 만들지는 못합니다.",
"sections":[
{"h":"누가 썼나요","p":["아래 앱 가운데 VolumeBooster+는 저희가 만든 앱입니다. 다른 앱에 관한 내용은 Google Play 소개 글에서 2026년 12월 30일에 확인했습니다. \"표시 없음\"은 소개 글에 나와 있지 않다는 뜻입니다. 순서는 추천순이 아니라 다운로드순입니다."]},
{"h":"한눈에 보기","p":[],"table":{"head":["앱","다운로드","용도","소개 글의 최대치","리미터","비용"],"rows":[
["청각 보조 기능 (Google)","1억+","말소리와 미디어를 또렷하게, 헤드폰 필요","표시 없음","표시 없음","무료, 광고 없음"],
["Volume Booster GOODEV","5000만+","스피커·헤드폰 소리를 단순하게 증폭","표시 없음","표시 없음","무료, 광고 있음"],
["Volume Booster - Sound Booster (EZ Booster)","5000만+","한 번 탭하는 단계별 증폭과 음악 조작","200%","표시 없음","무료(광고), 인앱 구매"],
["Music Volume EQ","5000만+","음량 효과가 있는 10밴드 이퀄라이저","표시 없음","있음","무료(광고), Premium 구독 또는 한 번 결제"],
["Flat Equalizer","1000만+","볼륨 슬라이더가 있는 10밴드 이퀄라이저","표시 없음","표시 없음","무료(광고), 인앱 구매"],
["Precise Volume 2.0","500만+","더 촘촘한 볼륨 단계, 이퀄라이저, 자동화","표시 없음","있음","무료(광고), 구독 없는 Pro"],
["Wavelet","500만+","헤드폰 음색 보정과 이퀄라이저","소개 글에 증폭 기능 없음","있음","무료(광고 없음), 인앱 구매"],
["VolumeBooster+ (저희 앱)","1만+","리미터와 안전 색 표시가 있는 증폭","225%(+15 dB), 전체 범위는 Pro","있음, 항상 켜짐","무료(광고), Pro"]]}},
{"h":"나에게 맞는 앱은","p":[
"조작은 적게, 소리만 키우고 싶다면: Volume Booster GOODEV. 스피커와 이어폰이 망가졌다는 사용자도 있었다고 소개 글에 분명히 적혀 있으니 천천히 올리세요.",
"너무 커지기 전에 알려 주는 앱을 원한다면: VolumeBooster+. 한 번 탭하면 기기 볼륨을 올린 뒤 증폭을 더하고, 지금 크기를 안전·주의·위험으로 표시합니다.",
"영상이나 게임을 켜 둔 채 증폭을 조절하고 싶다면: VolumeBooster+에 플로팅 패널이 있습니다. EZ Booster에는 위젯과 알림 조작이 있습니다.",
"크기보다 헤드폰 음질이 중요하다면: AutoEq 프로파일이 5,000개가 넘는 Wavelet, 10밴드 이퀄라이저를 원한다면 Music Volume EQ나 Flat Equalizer.",
"앱마다 다른 음색을 쓰고 싶다면: Music Volume EQ Premium, 또는 Precise Volume Pro의 앱 자동화.",
"볼륨 한 칸의 차이가 너무 크다면: Precise Volume.",
"헤드폰으로 말소리를 알아듣기 어렵다면: Google 청각 보조 기능. 소음을 줄이고 작은 소리를 키울 수 있으며 헤드폰이 필요합니다."]},
{"h":"볼륨 부스터가 할 수 있는 일과 없는 일","p":[
"볼륨 부스터는 스피커로 가기 전의 소리 신호를 키웁니다. 스피커 자체의 힘을 늘리지는 않습니다. 작게 녹음된 영상, 팟캐스트, 대사는 더 커질 여유가 있어서 효과가 가장 큽니다.",
"이미 큰 소리는 별로 커지지 않습니다. 안드로이드의 음량 효과는 최대치를 넘는 소리를 압축하기 때문에 큰 음악은 밋밋하게 들리거나 찢어질 수 있습니다. 리미터는 튀는 소리를 눌러 주지만, 휴대폰이 낼 수 있는 것보다 큰 소리를 만들지는 못합니다.",
"퍼센트는 앱마다 기준이 다릅니다. 한 앱의 225%가 다른 앱의 200%보다 꼭 더 크지는 않습니다."]},
{"h":"스피커와 귀를 지키려면","p":[
"지직거리거나 소리가 찢어지면 바로 낮추세요. 스피커에 무리가 가고 있다는 신호일 수 있습니다.",
"세계보건기구(WHO)는 80 dB라면 일주일에 40시간까지 들어도 되지만 90 dB라면 4시간 정도로 줄어든다고 안내합니다. 기기 볼륨은 최대의 60%를 넘기지 말라고도 권합니다. 헤드폰을 쓰면서 증폭할 때는 필요한 만큼만 조금 올리고 중간중간 쉬세요."]},
{"h":"VolumeBooster+가 부족한 점","p":["여기 있는 다른 앱보다 다운로드 수가 훨씬 적습니다. 무료판에는 광고가 있고, 225% 전체 범위와 모든 AutoEQ 헤드폰 프로파일은 Pro에 들어 있습니다. 이퀄라이저는 5밴드인데 Music Volume EQ, Flat Equalizer, Precise Volume은 10밴드입니다. 헤드폰 프로파일 수는 Wavelet이 더 많습니다. 앱마다 음색을 따로 저장하는 기능은 없습니다. 호환 모드가 필요한 휴대폰에서는 일부 영상 앱과 브라우저의 소리가 커지지 않습니다. 아이폰 버전은 없습니다."]},
{"h":"VolumeBooster+ 시작하기","p":[],"steps":["Google Play에서 VolumeBooster+를 설치하고 '시작하기'를 누릅니다. 기기 볼륨이 올라가고 150%로 증폭이 켜집니다.","소리가 작았던 영상이나 노래를 틀고, 안전·주의·위험 색을 보면서 단계를 낮추거나 높입니다.","그래도 커지지 않으면 앱 안의 도움말을 엽니다. 기기 볼륨을 확인해 주고 호환 모드로 바꿀 수 있습니다."]}],
"faq":[
{"q":"안드로이드 볼륨 부스터 앱은 무엇이 좋나요?","a":"무엇이 문제인지에 따라 다릅니다. 단순히 키우기만 하면 된다면 많이 쓰이는 Volume Booster GOODEV가 간단합니다. 리미터, 안전 색 표시, 플로팅 패널이 필요하면 VolumeBooster+를 고르세요. 헤드폰 음질이 목적이라면 Wavelet이나 Music Volume EQ가 맞습니다."},
{"q":"볼륨 부스터를 쓰면 스피커나 귀가 상하나요?","a":"아주 큰 소리는 둘 다 상하게 할 수 있습니다. 조금씩 올리고, 소리가 찢어지면 바로 낮추고, 헤드폰으로 크게 오래 듣지 마세요. 리미터는 소리가 찢어지는 것을 줄여 주지만 큰 소리를 귀에 안전하게 만들어 주지는 않습니다."},
{"q":"앱 없이 안드로이드 폰 소리를 키우려면 어떻게 하나요?","a":"소리를 재생하면서 미디어 볼륨을 올리고, 스피커를 가린 것이 없는지 확인하세요. 블루투스 이어폰이라면 이어폰 쪽 볼륨도 올리세요. 삼성 폰에서 이어폰 소리가 작다면 설정 > 소리 및 진동 > 음량 > 더보기(점 3개)에서 최대 미디어 음량 제한이 켜져 있는지 확인하세요."},
{"q":"볼륨 부스터로 통화 소리도 커지나요?","a":"기대하지 않는 편이 좋습니다. 이 앱들은 음악, 영상, 게임용이고 GOODEV 소개 글에도 통화용이 아니라고 적혀 있습니다. 통화 중에 볼륨 버튼으로 통화 음량을 올리세요."}]}},
"edit":{S:{"updated":D,
"intro":"영상·음악·게임 소리가 너무 작다면 먼저 몇 가지 설정을 확인해 보세요. 휴대폰이나 이어폰의 볼륨이 낮게 되어 있을 때가 있습니다. 그래도 부족하면 볼륨 부스터로 출력을 더 키울 수 있습니다.",
"sections":[
{"h":"먼저 확인할 것","p":[
"벨소리가 아니라 미디어 볼륨을 올리고 있는지 확인하세요. 영상을 재생하는 중에 볼륨 버튼을 누르거나, 볼륨 패널을 열어 미디어 막대를 올리면 됩니다. 케이스가 스피커를 가리고 있지 않은지도 확인하세요.",
"이어폰이나 블루투스 스피커를 쓴다면 그 기기의 볼륨도 올리세요. 삼성 폰에는 이어폰과 블루투스 스피커에만 적용되는 제한이 있습니다. 설정 > 소리 및 진동 > 음량 > 더보기(점 3개)에서 최대 미디어 음량 제한을 찾아보세요. 메뉴 이름은 기종에 따라 조금 다를 수 있습니다. 휴대폰 자체 스피커에는 영향을 주지 않습니다.",
"휴대폰에 이퀄라이저나 Dolby Atmos 같은 음향 효과가 있다면 켰을 때와 껐을 때를 비교해 보세요."]},
{"h":"VolumeBooster+로 출력 키우기","p":["VolumeBooster+(저희 앱)는 앱 하나가 아니라 시스템 출력을 키워 대부분의 영상·음악·게임 소리가 커집니다. 부스트는 기기 볼륨 위에 더해질 뿐이라서, 단계 버튼이 먼저 기기 볼륨을 올린 뒤 부스트를 더하고 메인 화면에 둘 다 보여 줍니다."],
"steps":["Google Play에서 VolumeBooster+를 설치하고 '시작하기'를 탭합니다. 기기 볼륨이 올라가고 부스트가 150%로 켜집니다.","소리를 재생하고 필요하면 다른 단계를 고르거나 슬라이더로 미세 조정하며 안전·주의·위험 색상을 확인합니다.","이퀄라이저 프리셋이나 헤드폰용 AutoEQ로 크기만이 아니라 선명함도 맞춰 보세요.","소리가 커지지 않으면 앱 안의 도움말을 엽니다. 기기 볼륨을 확인해 주고 호환 모드로 바꿀 수 있습니다."]},
{"h":"얼마나 커지나, 그리고 청력","p":[
"VolumeBooster+는 225%(+15 dB)까지 키웁니다. 전체 범위는 Pro에 들어 있고, 무료판의 최대치는 그보다 낮습니다. 어떤 앱도 스피커가 낼 수 있는 소리보다 더 크게 만들지는 못하므로, 이미 큰 음악보다 작게 녹음된 소리에서 효과가 큽니다.",
"dB 값은 추정치이며 앱은 의료 기기가 아닙니다. 귀가 아프거나 이명이 느껴지면 소리를 줄이세요."]}],
"faq":[
{"q":"볼륨 부스터가 스피커나 청력을 해칠 수 있나요?","a":"아주 큰 소리는 그럴 수 있습니다. 단계는 조금씩 올리고 안전·주의·위험 색상을 확인하며, 소리가 찢어지거나 귀가 아프면 낮추세요."},
{"q":"얼마나 더 커지나요?","a":"Pro에서는 기기 볼륨 위에 더해서 225%(+15 dB)까지입니다. 실제 크기는 기기·헤드폰·콘텐츠에 따라 다릅니다."}]}}}
#MD
def art(k,g,tag=""):
    o=[f"## {tag}{g.get('title',k)}",f"`{k}`",""]
    if "intro" in g: o+=[g["intro"],""]
    for s in g["sections"]:
        o+=[f"### {s['h']}",""]+["- "+x if len(s["p"])>2 else x+"\n" for x in s["p"]]
        if "table" in s:
            t=s["table"]; assert all(len(r)==len(t["head"]) for r in t["rows"])
            o+=["| "+" | ".join(t["head"])+" |","|"+"---|"*len(t["head"])]+["| "+" | ".join(r)+" |" for r in t["rows"]]
        o+=[f"{i}. {x}" for i,x in enumerate(s.get("steps",[]),1)]+[""]
    if "faq" in g: o+=["### FAQ",""]+[f"**{f['q']}**  \n{f['a']}\n" for f in g["faq"]]
    return o
def md(d): return "\n".join([x for k,g in d["new"].items() for x in art(k,g)]+[x for k,g in d["edit"].items() for x in art(k,g,"(edit) ")])
for l,d in (("en",en),("ko",ko)): json.dump(d,open(os.path.join(H,l+".json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
open(os.path.join(H,"draft.md"),"w",encoding="utf-8").write("# 한국어\n\n"+md(ko)+"\n\n---\n\n# English\n\n"+md(en))
def shape(a): return {k:shape(v) for k,v in a.items()} if isinstance(a,dict) else [shape(x) for x in a] if isinstance(a,list) else 0
assert shape(en)==shape(ko); print("ok")
