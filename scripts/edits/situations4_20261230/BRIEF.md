Translate 1 website how-to guide from English into the languages you were given.
Folder: D:/CodeDAC/codedac1.github.io/scripts/edits/situations4_20261230/
- Source: en.json (slug -> guide). ko.json is the same text in Korean, for meaning only.
- UI labels as they really appear in the apps: gloss_<lang>.json. Use those exact strings whenever a guide names a button or setting. If a label is null, translate naturally.
- Tone, terms and quotation marks: match the existing guides open-app-automatically-after-reboot-android and compare-autostart-apps-android (the latter has the wording for screen lock None) in D:/CodeDAC/codedac1.github.io/i18n/guides/<lang>.json.
Write tr/<lang>.json with exactly the same structure (slugs, keys, array lengths). Keep "app" and "updated" unchanged. Translate title, desc, intro, sections h/p/steps, faq q/a.
Rules: natural, plain language, meaning over words; titles should read like what people type into search in that language. Keep app names, brand names and Pro unchanged. Use the local Android names for App info, Battery: Unrestricted, screen lock None and Stay awake. No em dashes. Add no facts, prices, ratings, or statements about free limits. Write UTF-8 with the Write tool, never PowerShell.
Finish: py -X utf8 check.py <your languages> in that folder; fix until "문제 0" and check each "용어 안 쓰임" line. Do not touch other files, git, or the site generator, and do not spawn agents. Report in 3 lines: check result and anything unsure.
