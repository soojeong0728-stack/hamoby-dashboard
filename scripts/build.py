#!/usr/bin/env python3
"""Build index.html from src/index.template.html + data/dashboard-data.json + assets/chart.umd.min.js.

The generated index.html is fully self-contained:
  - the dashboard JSON is inlined (window.__HAMOBY_FALLBACK__) so the page also
    renders when it is opened straight from disk (file://), where fetch() is blocked;
  - Chart.js is inlined from assets/ so no CDN is needed (offline-safe).

index.html still fetches data/dashboard-data.json at runtime when it can, so that
file stays the single source of truth for automation.

Usage:  python3 scripts/build.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "index.template.html"
DATA = ROOT / "data" / "dashboard-data.json"
CHARTJS = ROOT / "assets" / "chart.umd.min.js"
OUT = ROOT / "index.html"

DATA_START = "/*__FALLBACK__*/"
DATA_END = "/*__END_FALLBACK__*/"
CHART_MARK = "/*__CHARTJS__*/"


def guard(text: str) -> str:
    """Keep inlined JS/JSON from terminating the surrounding <script> block."""
    return text.replace("</script", "<\\/script").replace("<!--", "<\\!--")


def main() -> int:
    for path in (TEMPLATE, DATA, CHARTJS):
        if not path.exists():
            print(f"missing file: {path}", file=sys.stderr)
            return 1

    payload = json.loads(DATA.read_text(encoding="utf-8"))
    inline_json = guard(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
    inline_chart = guard(CHARTJS.read_text(encoding="utf-8"))

    html = TEMPLATE.read_text(encoding="utf-8")

    if CHART_MARK not in html:
        print("chart marker not found in template", file=sys.stderr)
        return 1
    html = html.replace(CHART_MARK, inline_chart, 1)

    pattern = re.escape(DATA_START) + r".*?" + re.escape(DATA_END)
    if not re.search(pattern, html, flags=re.S):
        print("fallback marker not found in template", file=sys.stderr)
        return 1
    html = re.sub(pattern, DATA_START + inline_json + DATA_END, html, count=1, flags=re.S)

    OUT.write_text(html, encoding="utf-8")
    kb = len(html.encode("utf-8")) / 1024
    print(f"wrote {OUT.relative_to(ROOT)} ({kb:.1f} KB, self-contained) "
          f"· {len(payload.get('competitors', []))} competitors "
          f"· {len(payload.get('actions', []))} actions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
