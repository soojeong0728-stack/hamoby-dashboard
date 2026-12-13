#!/usr/bin/env python3
"""Build index.html from src/index.template.html + data/dashboard-data.json.

The generated index.html fetches data/dashboard-data.json at runtime (that file
stays the single source of truth for automation). A minified copy of the same
JSON is inlined as a fallback so the page also renders when it is opened
straight from disk (file://), where browsers block fetch().

Usage:  python3 scripts/build.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "index.template.html"
DATA = ROOT / "data" / "dashboard-data.json"
OUT = ROOT / "index.html"

START = "/*__FALLBACK__*/"
END = "/*__END_FALLBACK__*/"


def main() -> int:
    if not TEMPLATE.exists() or not DATA.exists():
        print("missing template or data file", file=sys.stderr)
        return 1

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    # escape so the JSON cannot terminate the surrounding <script> block
    inline = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    inline = inline.replace("</", "<\\/")

    html = TEMPLATE.read_text(encoding="utf-8")
    pattern = re.escape(START) + r".*?" + re.escape(END)
    if not re.search(pattern, html, flags=re.S):
        print("fallback marker not found in template", file=sys.stderr)
        return 1
    html = re.sub(pattern, START + inline + END, html, count=1, flags=re.S)

    OUT.write_text(html, encoding="utf-8")
    kb = len(html.encode("utf-8")) / 1024
    print(f"wrote {OUT.relative_to(ROOT)} ({kb:.1f} KB) "
          f"· {len(payload.get('competitors', []))} competitors "
          f"· {len(payload.get('actions', []))} actions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
