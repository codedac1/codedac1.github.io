# Translation brief (one language per agent)
Goal: translate the English web-guide strings into your language so they read as if a native writer wrote them.
Input (this folder): `todo_<lang>.json` = {app: {id: {en, old_en?, old_tr?}}}; `gloss_<lang>.json` = {app: {English UI label: label in our app in your language}}. Split the reading of the todo file with offset/limit if it is long.
Output: one file per app, `tr/<lang>_<app>.json` = {id: translation}, UTF-8, valid JSON, every id of that app. Write with the Write tool. Then run `python -X utf8 check.py <lang>` and fix everything it reports until it prints OK (if a report is truly wrong for your language, leave it and tell me why).
Rules
- Translate all meaning; add nothing, drop nothing. No machine-like word order. Plain, friendly web-article style, consistent form of address. For the register, match the existing translations in `../readfocus_ai_20261230/<lang>.json`.
- Buttons, menus and modes of OUR apps (names ending in +): use the gloss value exactly when the English refers to that label. If a gloss entry has " | " alternatives, the first is Android, the second Windows. Gloss words used as ordinary words need not match. Android/Windows system menu names: use the official localized names.
- Keep unchanged: app/product/company names (competitors' too), keyboard keys, URLs, "10M+"-type facts, numbers. The date December 30, 2026 goes in local format. "(ours)" = "our app" in your language.
- `old_en`/`old_tr`: this sentence was edited; keep the wording of old_tr where the English did not change, and translate the change.
- Titles (first string of each article) and descriptions: keep concise, with the words people really search for.
- Never add prices, ratings, free-trial or daily-limit statements about our apps.
- Escape double quotes inside JSON strings, or use your language's typographic quotes.
- Do not touch any other file, do not use git, do not start other agents, do not call translation services. Translate yourself, not by script.
Final report: 3 lines at most (OK or not, anything uncertain).
