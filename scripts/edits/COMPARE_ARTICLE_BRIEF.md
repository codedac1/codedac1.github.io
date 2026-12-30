# 비교 글 초안 지침 (2026-12-30, ReadFocus·Clipboard·FloatNote 글과 같은 틀)
본보기: `scripts/edits/readfocus_ai_20261230/build_draft.py` (영·한 원본 + draft.md 생성). 새 앱은 `scripts/edits/<app>_ai_20261230/build_draft.py` 로 같은 구조를 만든다. JSON 은 `{"new":{slug:{app,updated,title,desc,intro,sections[{h,p[],table{head,rows},steps[]}],faq[{q,a}]}}, "edit":{기존slug:{바꿀 필드 전체}}}`. en 과 ko 의 구조(키·배열 길이)는 같아야 한다(assert).
## 글의 틀
1. intro: 첫 문단에서 바로 답(어떤 상황이면 어떤 앱). 우리 앱이 맞지 않는 상황도 솔직히.
2. "Who wrote this / 누가 썼나요": 우리 앱이 들어 있음을 밝힘, 출처(공식 스토어·사이트)와 확인일 December 30, 2026, "Not stated"의 뜻, 순서 기준(안드로이드=다운로드순, 윈도우=알파벳순).
3. "At a glance / 한눈에 보기" 표 (5~7개, 우리 앱은 "(ours) / (저희 앱)").
4. "Which one fits you / 나에게 맞는 앱은" 상황: 앱.
5. "Where <우리 앱> is weaker / 부족한 점".
6. (있으면) 사람들이 모르는 OS 제약·기본 기능 설명.
7. "How to start" 3단계.
8. faq 3~4개: 실제 AI 에게 묻는 말투의 질문.
## 규칙
- 경쟁 앱 사실은 오늘 읽은 공식 페이지(Play/MS Store/공식 사이트)만. 추측 금지, 모르면 "Not stated". 별점·리뷰 수는 쓰지 않는다.
- **우리 앱 무료판의 하루/세션 시간 제한, 광고 보고 푸는 패스, 무료 체험 기간은 절대 쓰지 않는다**(숫자 없는 표현도 안 됨). 기능 개수 한도(예: 동시에 1개)는 써도 된다. 비용은 "무료판과 유료 Pro".
- 가격 숫자 금지(우리·경쟁 앱 모두). 의료·법률·투자 효과 주장 금지. 과장("최고") 금지.
- 우리 앱 사실은 각 저장소 CLAUDE.md 와 지금 공개된 스토어 설명에서 확인. 미출시(커밋만 된) 기능은 쓰지 않는다: 스토어 설명·출시 노트(Data/release_notes)로 공개 여부 확인.
- 화면 용어(모드·메뉴 이름)는 앱 strings.xml / resx 의 표기 그대로.
- 쉬운 말. 한국어는 -합니다/해요 섞지 말고 기존 글 말투. 광고 문구·em dash 남용 금지.
- 기존 가이드(i18n/guides/en.json 의 그 앱 글)에 옛 정보·틀린 말이 있으면 edit 로 고친다.
- 고객 이름·내부 결정·매출은 쓰지 않는다. 사이트 i18n·생성 페이지·git 은 건드리지 않는다.
