# Deck build

`Presentation Deck.pdf` is the deliverable — six slides, exported from PowerPoint so it
opens anywhere without fonts or layout shifting.

The sources below regenerate the `.pptx` it was exported from, kept so the deck can be
rebuilt rather than hand-edited. The `.pptx` itself is a build intermediate and is not
committed.

```bash
npm install pptxgenjs        # only dependency, and only for rebuilding the deck
node build_deck.js           # writes Collections_agent.pptx
python3 fix_charts.py Collections_agent.pptx
# then export to PDF from PowerPoint to refresh Presentation Deck.pdf
```

`fix_charts.py` is not optional. This pptxgenjs version writes three `<c:axId>` entries
into `<c:lineChart>` — a category axis, a value axis, and a third series-axis id that
is never declared anywhere. PowerPoint treats a plot referencing an undeclared axis as
corrupt and silently discards the chart, which would cost the deck its one chart. It
reproduces with a bare `addChart(line, …)` and no options, so it is a library defect
rather than anything this deck asks for. The script strips the orphan reference.
