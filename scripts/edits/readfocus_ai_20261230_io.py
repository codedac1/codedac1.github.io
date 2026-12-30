# -*- coding: utf-8 -*-
import json
def load(p):
    raw = open(p, encoding="utf-8", newline="").read()
    return raw, json.loads(raw)

def save(p, raw, d):
    nl = "\r\n" if "\r\n" in raw else "\n"
    second = raw.replace("\r\n", "\n").split("\n")[1] if "\n" in raw else ""
    ind = len(second) - len(second.lstrip(" ")) or None
    out = json.dumps(d, ensure_ascii=False, indent=ind)
    if raw.endswith("\n"): out += "\n"
    open(p, "w", encoding="utf-8", newline="").write(out.replace("\n", nl))

