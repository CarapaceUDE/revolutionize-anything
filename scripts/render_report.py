#!/usr/bin/env python3
"""Render a revolutionize-anything report.

Usage:
    python3 scripts/render_report.py <report.json> <output.html> [--template templates/report.html]

Injects a run's report.json into the <script id="run-data" type="application/json">
block of templates/report.html. Zero dependencies; Python 3.8+.
"""
import argparse
import json
import re
import sys
from pathlib import Path

BLOCK = re.compile(
    r'(<script\s+id="run-data"\s+type="application/json"\s*>)(.*?)(</script>)',
    re.DOTALL,
)


def safe_json(data) -> str:
    """Serialize JSON so it cannot terminate or confuse the surrounding <script>."""
    text = json.dumps(data, ensure_ascii=False, indent=2)
    # "<" only ever appears inside JSON strings, so \u003c is an equivalent, inert escape.
    text = text.replace("<", "\\u003c")
    # Line/paragraph separators are valid in JSON but were illegal in older JS string literals.
    text = text.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return text


def render(report_path: Path, template_path: Path) -> str:
    data = json.loads(report_path.read_text(encoding="utf-8"))
    template = template_path.read_text(encoding="utf-8")
    matches = list(BLOCK.finditer(template))
    if len(matches) != 1:
        raise SystemExit(f"error: expected exactly one run-data block in {template_path}, found {len(matches)}")
    payload = safe_json(data)
    m = matches[0]
    return template[: m.start()] + m.group(1) + "\n" + payload + "\n" + m.group(3) + template[m.end():]


def main(argv=None) -> int:
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description="Inject report.json into templates/report.html.")
    ap.add_argument("report_json", type=Path)
    ap.add_argument("output_html", type=Path)
    ap.add_argument("--template", type=Path, default=here.parent / "templates" / "report.html")
    args = ap.parse_args(argv)

    try:
        html = render(args.report_json, args.template)
    except FileNotFoundError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as e:
        print(f"error: {args.report_json} is not valid JSON: {e}", file=sys.stderr)
        return 1

    args.output_html.parent.mkdir(parents=True, exist_ok=True)
    args.output_html.write_text(html, encoding="utf-8")

    # Verify: embedded JSON parses back to the same data.
    embedded = BLOCK.search(html).group(2)
    if json.loads(embedded) != json.loads(args.report_json.read_text(encoding="utf-8")):
        print("error: embedded JSON does not round-trip", file=sys.stderr)
        return 1
    print(f"wrote {args.output_html} ({len(html.encode('utf-8'))} bytes, embedded JSON valid)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
