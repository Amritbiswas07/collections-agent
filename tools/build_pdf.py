#!/usr/bin/env python3
"""Render a Markdown document to PDF.

    python3 tools/build_pdf.py docs/DOCUMENTATION.md

No pandoc, no wkhtmltopdf, no Python packages — none of them are available here
and pip is externally managed on this machine. So: a small Markdown converter
covering the subset these documents actually use, a print stylesheet, and
headless Chrome for the PDF itself.

The intermediate HTML is written next to the source so relative image paths
resolve, then removed.
"""
from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

# --------------------------------------------------------------------- inline

_TOKEN = "\x00CODE%d\x00"


def inline(text: str) -> str:
    """Inline formatting. Code spans are extracted first so their contents are
    never treated as markup."""
    spans: list[str] = []

    def stash(m: re.Match[str]) -> str:
        spans.append(html.escape(m.group(1)))
        return _TOKEN % (len(spans) - 1)

    text = re.sub(r"`([^`]+)`", stash, text)
    text = html.escape(text)
    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img src="\2" alt="\1">', text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    for i, s in enumerate(spans):
        text = text.replace(_TOKEN % i, f"<code>{s}</code>")
    return text


# ---------------------------------------------------------------------- block

def convert(md: str) -> str:
    lines = md.split("\n")
    out: list[str] = []
    i, n = 0, len(lines)

    while i < n:
        line = lines[i]

        # fenced code
        if line.startswith("```"):
            j = i + 1
            body: list[str] = []
            while j < n and not lines[j].startswith("```"):
                body.append(lines[j])
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(body)) + "</code></pre>")
            i = j + 1
            continue

        # table: a header row followed by a delimiter row
        if (line.startswith("|") and i + 1 < n
                and re.fullmatch(r"\|[\s:|-]+\|", lines[i + 1].strip())):
            def cells(row: str) -> list[str]:
                return [c.strip() for c in row.strip().strip("|").split("|")]

            heads = cells(line)
            aligns = []
            for spec in cells(lines[i + 1]):
                aligns.append("right" if spec.endswith(":") and not spec.startswith(":")
                              else "center" if spec.startswith(":") and spec.endswith(":")
                              else "left")
            rows = []
            j = i + 2
            while j < n and lines[j].startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            t = ["<table><thead><tr>"]
            for k, h in enumerate(heads):
                a = aligns[k] if k < len(aligns) else "left"
                t.append(f'<th style="text-align:{a}">{inline(h)}</th>')
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>")
                for k, c in enumerate(r):
                    a = aligns[k] if k < len(aligns) else "left"
                    t.append(f'<td style="text-align:{a}">{inline(c)}</td>')
                t.append("</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            i = j
            continue

        # headings
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue

        # horizontal rule
        if re.fullmatch(r"-{3,}|\*{3,}", line.strip()):
            out.append("<hr>")
            i += 1
            continue

        # blockquote
        if line.startswith(">"):
            body = []
            while i < n and lines[i].startswith(">"):
                body.append(lines[i].lstrip(">").strip())
                i += 1
            para = " ".join(x for x in body if x)
            out.append(f"<blockquote><p>{inline(para)}</p></blockquote>")
            continue

        # lists (bullet or ordered), allowing wrapped continuation lines
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if m:
            ordered = not m.group(2) in ("-", "*")
            items: list[str] = []
            while i < n:
                mm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if mm:
                    items.append(mm.group(3))
                    i += 1
                elif lines[i].startswith("  ") and lines[i].strip() and items:
                    items[-1] += " " + lines[i].strip()
                    i += 1
                else:
                    break
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items)
                       + f"</{tag}>")
            continue

        # blank
        if not line.strip():
            i += 1
            continue

        # paragraph
        para = []
        while i < n and lines[i].strip() and not re.match(
                r"^(#{1,6}\s|```|\||>|\s*([-*]|\d+\.)\s|-{3,}$)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")

    return "\n".join(out)


CSS = """
@page { size: A4; margin: 16mm 15mm 16mm 15mm; }
*{box-sizing:border-box}
body{font:10.5pt/1.5 -apple-system,"Helvetica Neue",Arial,sans-serif;
     color:#1a1a18;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font-size:22pt;letter-spacing:-.02em;margin:0 0 4pt;font-weight:700}
h1+p{color:#6b6b66;font-size:11pt;margin-top:0}
h2{font-size:14pt;margin:20pt 0 7pt;padding-top:5pt;border-top:1px solid #e4e4e0;
   font-weight:700;break-after:avoid;letter-spacing:-.01em}
h3{font-size:11.5pt;margin:14pt 0 5pt;font-weight:700;break-after:avoid}
p{margin:0 0 7pt}
ul,ol{margin:0 0 8pt;padding-left:16pt}
li{margin:0 0 3pt}
code{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:9pt;
     background:#f2f2ef;padding:0.5px 3px;border-radius:3px}
pre{background:#f7f7f5;border:1px solid #e4e4e0;border-radius:5px;padding:8pt 10pt;
    margin:0 0 9pt;overflow:hidden;break-inside:avoid}
pre code{background:none;padding:0;font-size:8.5pt;line-height:1.45;white-space:pre-wrap}
table{width:100%;border-collapse:collapse;margin:0 0 10pt;font-size:9pt;break-inside:avoid}
th{text-align:left;font-weight:700;font-size:7.5pt;text-transform:uppercase;
   letter-spacing:.05em;color:#6b6b66;border-bottom:1px solid #d8d8d3;padding:4pt 6pt}
td{padding:4pt 6pt;border-bottom:1px solid #eeeeea;vertical-align:top}
tr:last-child td{border-bottom:none}
blockquote{margin:0 0 9pt;padding:6pt 0 6pt 11pt;border-left:2.5px solid #2f6f4f;
           color:#3a3a36;break-inside:avoid}
blockquote p{margin:0}
hr{border:0;border-top:1px solid #e4e4e0;margin:14pt 0}
hr + h2{border-top:none;padding-top:0;margin-top:10pt}
h1 + p + ul{margin-top:6pt}
img{max-width:100%;display:block;margin:6pt auto 10pt;break-inside:avoid}
a{color:#2f6f4f;text-decoration:none}
strong{font-weight:700}
"""


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if c and Path(c).exists():
            return c
    raise SystemExit("error: no Chrome/Chromium found for PDF rendering")


def main() -> int:
    if len(sys.argv) < 2:
        raise SystemExit("usage: build_pdf.py <file.md> [more.md ...]")
    chrome = find_chrome()
    for arg in sys.argv[1:]:
        src = Path(arg).resolve()
        if not src.exists():
            raise SystemExit(f"error: {src} not found")
        body = convert(src.read_text(encoding="utf-8"))
        title = html.escape(src.stem.replace("_", " ").title())
        page = (f"<!doctype html><meta charset='utf-8'><title>{title}</title>"
                f"<style>{CSS}</style>{body}")
        tmp = src.with_name(f".{src.stem}.build.html")   # beside the source: images resolve
        tmp.write_text(page, encoding="utf-8")
        pdf = src.with_suffix(".pdf")
        try:
            subprocess.run(
                [chrome, "--headless", "--disable-gpu", "--no-sandbox",
                 "--no-pdf-header-footer", f"--print-to-pdf={pdf}", str(tmp)],
                check=True, capture_output=True, timeout=120)
        finally:
            tmp.unlink(missing_ok=True)
        kb = pdf.stat().st_size / 1024
        print(f"  {src.name} -> {pdf.name}  ({kb:,.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
