# Deck build

`../Collections_agent.pptx` is the deliverable and is committed. These are the sources
that produced it, kept so the deck can be regenerated rather than hand-edited.

```bash
npm install pptxgenjs        # only dependency, and only for rebuilding the deck
node build_deck.js
python3 fix_charts.py ../Collections_agent.pptx
```

`fix_charts.py` is not optional. This pptxgenjs version writes three `<c:axId>` entries
into `<c:lineChart>` — a category axis, a value axis, and a third series-axis id that
is never declared anywhere. PowerPoint treats a plot referencing an undeclared axis as
corrupt and silently discards the chart. It reproduces with a bare `addChart(line, …)`
and no options, so it is a library defect rather than anything this deck asks for. The
script strips the orphan reference.
