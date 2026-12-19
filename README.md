# Gate Memos

Real go and stop decisions from Studio Nephele's prototypes, published as the memos behind them: a feasibility memo from before each build, and a Go/No-Go memo from the gate.

- **What it explores:** whether a studio's private gate method (a feasibility memo before a build, a Go/No-Go memo after it, a kill rule frozen before any spend) reads as a programme when real memos are published, the stops included.
- **Why it matters:** most prototyping shows only what shipped. The decisions to stop, and what stopping saved, are where judgement shows.
- **What it suggests:** that a short, honest memo with a frozen kill rule is worth more than another demo, and that the same discipline can be offered on a client's brief.

Page: https://studionephele.com/work/gate-memos/ · All ten memos as one PDF: https://studionephele.com/gate-memos/gate-memos.pdf

## What is here

- `memos/`: ten one-page memos, a feasibility memo and a Go/No-Go memo for each of five decisions.
- `template/`: the blank memo template, in Markdown and PDF.
- `tools/build_pdf.py`: builds the PDF and fails if any memo runs past one A4 page.
- `THESIS.md`: what writing the memos showed (what it explores, why it matters, what it suggests).
- `LICENSE.md`: the memos, template and thesis are CC BY 4.0; the build script and tests are MIT.

Every memo is drawn from records as they were filed, with their dates. Nothing is backdated, and anything written later is marked with the day it was written.
