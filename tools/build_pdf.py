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

META = "Collections agent v1.0 &nbsp;·&nbsp; F/S technical exercise, Part 1"

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

def strip_tag(frag: str) -> str:
    """Unwrap a single <p>…</p> so the lede can be styled on its own."""
    m = re.fullmatch(r"\s*<p>(.*)</p>\s*", frag, re.S)
    return m.group(1) if m else frag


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
/* Pages are laid out by the paginator below, so Chrome prints each .page
   verbatim: zero page margin, all furniture drawn inside the page itself. */
@page { size: A4; margin: 0; }
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font:10.5pt/1.52 -apple-system,"Helvetica Neue",Arial,sans-serif;color:#1a1a18;
     -webkit-print-color-adjust:exact;print-color-adjust:exact}

.page{width:210mm;height:297mm;padding:16mm 16mm 14mm;position:relative;
      overflow:hidden;background:#fff;break-after:page;page-break-after:always}
.page:last-child{break-after:auto;page-break-after:auto}
.flow{height:100%;overflow:hidden}

.runhead{position:absolute;top:9mm;left:16mm;right:16mm;display:flex;
         justify-content:space-between;font-size:7.5pt;letter-spacing:.04em;
         color:#9a9a94;text-transform:uppercase}
.folio{position:absolute;bottom:8mm;left:16mm;right:16mm;display:flex;
       justify-content:space-between;font-size:8pt;color:#9a9a94;
       border-top:.5px solid #ececE8;padding-top:2.5mm}
.page.cover .runhead,.page.cover .folio{display:none}

/* title block */
.cover h1{font-size:27pt;letter-spacing:-.025em;margin:0 0 6pt;font-weight:700;line-height:1.1}
.cover .lede{font-size:12pt;color:#4a4a46;margin:0 0 3pt;line-height:1.45}
.cover .meta{font-size:8.5pt;color:#9a9a94;letter-spacing:.03em;
             border-top:1px solid #e4e4e0;padding-top:6pt;margin-top:14pt}
.cover .contents{margin-top:16pt;border-top:1px solid #e4e4e0;padding-top:12pt}
.cover .contents h2{font-size:8pt;letter-spacing:.09em;text-transform:uppercase;
                    color:#9a9a94;border:0;margin:0 0 9pt;padding:0}
.cover .contents ul{columns:2;column-gap:14mm;list-style:none;margin:0;padding:0}
.cover .contents li{margin:0 0 5pt;font-size:10pt;break-inside:avoid}
.cover .contents a{color:#1a1a18}

h1{font-size:20pt;letter-spacing:-.02em;margin:0 0 4pt;font-weight:700}
h2{font-size:13.5pt;margin:0 0 8pt;font-weight:700;letter-spacing:-.01em;
   break-after:avoid;color:#16161a}
h3{font-size:11pt;margin:13pt 0 5pt;font-weight:700;break-after:avoid}
p{margin:0 0 7pt;orphans:3;widows:3}
ul,ol{margin:0 0 8pt;padding-left:15pt}
li{margin:0 0 3.5pt;orphans:2;widows:2}

code{font-family:"SF Mono",Menlo,Consolas,monospace;font-size:8.8pt;
     background:#f2f2ef;padding:.5px 3px;border-radius:3px;white-space:nowrap}
pre{background:#f8f8f6;border:1px solid #e8e8e4;border-radius:5px;padding:8pt 10pt;
    margin:0 0 9pt;break-inside:avoid}
pre code{background:none;padding:0;font-size:8.4pt;line-height:1.5;white-space:pre-wrap}

table{width:100%;border-collapse:collapse;margin:0 0 10pt;font-size:8.8pt;
      break-inside:avoid}
th{text-align:left;font-weight:700;font-size:7.2pt;text-transform:uppercase;
   letter-spacing:.05em;color:#8a8a84;border-bottom:1px solid #d8d8d3;
   padding:4pt 7pt 4pt 0;white-space:nowrap}
td{padding:4.5pt 7pt 4.5pt 0;border-bottom:1px solid #f0f0ec;vertical-align:top;
   line-height:1.42}
tr:last-child td{border-bottom:none}

blockquote{margin:0 0 9pt;padding:1pt 0 1pt 11pt;border-left:2.5px solid #2f6f4f;
           color:#3a3a36;break-inside:avoid}
blockquote p{margin:0}
hr{display:none}
img{max-width:100%;display:block;margin:4pt auto 10pt}
a{color:#2f6f4f;text-decoration:none}
strong{font-weight:700}
"""


PAGINATOR = """
<script>
/* Lay the flow out into fixed A4 pages before Chrome prints.
   Chrome cannot draw running heads or page numbers from CSS alone, so the
   pages are built here and printed verbatim at zero page margin.

   Long tables are split across pages with the header repeated. Moving a tall
   table whole is what leaves a page two-thirds empty, which is worse to read
   than a table that continues overleaf. */
(function () {
  var src = document.getElementById('src');
  var pages = document.getElementById('pages');
  var DOC = document.body.getAttribute('data-doc') || '';
  var blocks = Array.prototype.slice.call(src.children)
                    .filter(function (e) { return e.tagName !== 'HR'; });
  var section = '';
  var pg, flow;

  function newPage() {
    pg = document.createElement('div');
    pg.className = 'page';
    pg.innerHTML =
      '<div class="runhead"><span>' + DOC + '</span><span class="sec"></span></div>' +
      '<div class="flow"></div>' +
      '<div class="folio"><span class="lbl"></span><span class="pn"></span></div>';
    pages.appendChild(pg);
    pg.querySelector('.sec').textContent = section;
    flow = pg.querySelector('.flow');
    return pg;
  }
  /* scrollHeight is clamped to clientHeight on an overflow:hidden box, so it
     reports neither overflow nor remaining space. Measure the last visible
     child's bottom edge instead. */
  function used() {
    var k = [], c = flow.children;
    for (var x = 0; x < c.length; x++)
      if (c[x].getBoundingClientRect().height > 0) k.push(c[x]);
    if (!k.length) return 0;
    return k[k.length - 1].getBoundingClientRect().bottom -
           flow.getBoundingClientRect().top;
  }
  function fits() { return used() <= flow.clientHeight; }
  function room() { return flow.clientHeight - used(); }

  /* A shell of the same table carrying a copy of the header row. */
  function shell(tbl) {
    var t = document.createElement('table');
    var th = tbl.querySelector('thead');
    if (th) t.appendChild(th.cloneNode(true));
    t.appendChild(document.createElement('tbody'));
    return t;
  }

  function placeTable(tbl) {
    flow.appendChild(tbl);
    if (fits()) return;
    flow.removeChild(tbl);

    var rows = Array.prototype.slice.call(tbl.querySelectorAll('tbody > tr'));
    /* Not worth splitting a short table, or one with almost no room left. */
    if (rows.length < 6 || room() < 150) {
      newPage();
      flow.appendChild(tbl);
      return;
    }
    var part = shell(tbl), tb = part.querySelector('tbody');
    flow.appendChild(part);
    for (var r = 0; r < rows.length; r++) {
      tb.appendChild(rows[r]);
      if (!fits()) {
        tb.removeChild(rows[r]);
        /* never strand a single row at the top or bottom of a split */
        if (tb.children.length === 1) { tb.removeChild(tb.children[0]); r -= 1; }
        if (tb.children.length === 0) part.parentNode.removeChild(part);
        newPage();
        part = shell(tbl); tb = part.querySelector('tbody');
        flow.appendChild(part);
        tb.appendChild(rows[r]);
      }
    }
  }

  newPage();
  for (var i = 0; i < blocks.length; i++) {
    var b = blocks[i], isHead = /^H[123]$/.test(b.tagName);

    /* Never strand a heading at the foot of a page. Probe for the heading plus
       a slice of what follows -- not the whole next block, or a heading before
       a large table would always be bumped. */
    if (isHead && blocks[i + 1]) {
      flow.appendChild(b);
      var probe = document.createElement('div');
      probe.style.height = '58px';
      flow.appendChild(probe);
      var ok = fits();
      flow.removeChild(probe);
      if (!ok && flow.children.length > 1) {
        flow.removeChild(b);
        newPage();
        flow.appendChild(b);
      }
    } else if (b.tagName === 'TABLE') {
      placeTable(b);
    } else {
      flow.appendChild(b);
      if (!fits() && flow.children.length > 1) {
        flow.removeChild(b);
        newPage();
        flow.appendChild(b);
      }
    }

    /* The running head names the section you are in when you land on the page,
       so it carries over and is only rewritten when the section actually
       starts at the top of that page. */
    if (b.tagName === 'H2') {
      section = b.textContent.trim();
      if (flow.children[0] === b) pg.querySelector('.sec').textContent = section;
    }
  }

  src.parentNode.removeChild(src);

  var all = pages.querySelectorAll('.page'), n = all.length;
  for (var j = 0; j < n; j++) {
    var pn = all[j].querySelector('.pn'), lbl = all[j].querySelector('.lbl');
    if (!pn) continue;
    pn.textContent = (j + 1) + ' of ' + n;
    lbl.textContent = DOC;
  }
})();
</script>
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

        # Split the title block off the flow: <h1>, the lede paragraph, and the
        # table of contents become a cover page; everything after is the body.
        cover, rest = "", body
        m = re.match(r"\s*(<h1>.*?</h1>)\s*(<p>.*?</p>)?\s*(<ul>.*?</ul>)?\s*",
                     body, re.S)
        if m and m.group(1):
            h1, lede, toc = m.group(1), m.group(2) or "", m.group(3) or ""
            rest = body[m.end():]
            contents = (f'<div class="contents"><h2>Contents</h2>{toc}</div>'
                        if toc else "")
            cover = (f'<section class="page cover">{h1}'
                     f'<div class="lede">{strip_tag(lede)}</div>'
                     f'<div class="meta">{META}</div>{contents}</section>')
        title = re.sub(r"<[^>]+>", "", re.search(r"<h1>(.*?)</h1>", body, re.S).group(1)) \
            if "<h1>" in body else src.stem

        page = (
            "<!doctype html><html><head><meta charset='utf-8'>"
            f"<title>{html.escape(title)}</title><style>{CSS}</style></head>"
            f"<body data-doc=\"{html.escape(title)}\">"
            f'<div id="pages">{cover}</div>'
            f'<div id="src">{rest}</div>'
            f"{PAGINATOR}</body></html>"
        )
        tmp = src.with_name(f".{src.stem}.build.html")   # beside the source: images resolve
        tmp.write_text(page, encoding="utf-8")
        pdf = src.with_suffix(".pdf")
        try:
            subprocess.run(
                [chrome, "--headless", "--disable-gpu", "--no-sandbox",
                 "--no-pdf-header-footer", "--virtual-time-budget=8000",
                 f"--print-to-pdf={pdf}", str(tmp)],
                check=True, capture_output=True, timeout=180)
        finally:
            tmp.unlink(missing_ok=True)
        kb = pdf.stat().st_size / 1024
        pages = len(re.findall(rb"/Type\s*/Page[^s]", pdf.read_bytes()))
        print(f"  {src.name} -> {pdf.name}  ({pages} pages, {kb:,.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
