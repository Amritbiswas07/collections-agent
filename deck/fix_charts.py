#!/usr/bin/env python3
"""Repair pptxgenjs line-chart axis declarations.

This pptxgenjs version emits three <c:axId> entries inside <c:lineChart> — the
category axis, the value axis, and a third series-axis id that belongs only to
3-D charts and is never declared as an axis element. PowerPoint treats a plot
referencing an undeclared axis as corrupt and silently discards the chart.

Reproducible with a bare `addChart(ChartType.line, ...)` and no options, so it
is a library defect rather than anything the deck asks for. This strips the
orphan reference. Pure stdlib string surgery: no XML parser is involved, which
also sidesteps the broken pyexpat in this machine's Python build.
"""
import re
import shutil
import sys
import zipfile
from pathlib import Path

PLOTS = ("lineChart", "barChart", "areaChart", "scatterChart", "radarChart")
AXES = ("catAx", "valAx", "dateAx", "serAx")


def fix(path: Path) -> int:
    src = zipfile.ZipFile(path)
    parts = {n: src.read(n) for n in src.namelist()}
    src.close()
    repaired = 0

    for name in [n for n in parts if re.fullmatch(r"ppt/charts/chart\d+\.xml", n)]:
        xml = parts[name].decode("utf-8")
        declared = {
            m.group(1)
            for tag in AXES
            for block in re.finditer(rf"<c:{tag}>.*?</c:{tag}>", xml, re.S)
            for m in re.finditer(r'<c:axId val="(\d+)"/>', block.group(0))
        }
        out = xml
        for tag in PLOTS:
            for block in re.finditer(rf"<c:{tag}>.*?</c:{tag}>", out, re.S):
                body = block.group(0)
                fixed = body
                for m in re.finditer(r'<c:axId val="(\d+)"/>', body):
                    if m.group(1) not in declared:
                        fixed = fixed.replace(m.group(0), "", 1)
                        repaired += 1
                if fixed != body:
                    out = out.replace(body, fixed, 1)
        if out != xml:
            parts[name] = out.encode("utf-8")

    if repaired:
        tmp = path.with_suffix(".tmp")
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
            for n, data in parts.items():
                z.writestr(n, data)
        shutil.move(tmp, path)
    return repaired


if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "Collections_agent.pptx")
    n = fix(target)
    print(f"{target.name}: removed {n} orphan axis reference(s)"
          if n else f"{target.name}: no orphan axis references")
