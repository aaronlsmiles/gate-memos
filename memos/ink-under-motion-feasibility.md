---
project: Ink Under Motion
memo: feasibility
gate: Gate C
filed: 2026-11-12
written: 2026-12-17
---

# Ink Under Motion: feasibility memo

**Question.** Does each video engine move a black-and-white ink drawing with motion that lasts while the drawing holds, and at what cost per usable shot? Then: is it better to colour before animating, or after?

**Why now.** A related benchmark's earlier Kling 4.0 scout (read before I drafted the criteria) gave motion that bursts and then settles, so I set up a separate test that pushes the motion. Kling 4.0's promotion was due to end on 30 Nov 2026, so its rounds had to run first.

**Sandbox.** In scope: a bench that caps every take against its own spend log; nine shot types, each with one stand-in drawing made with Nano Banana 2.1 (20 stills, £0.60); a page where I rate clips blind to the engine; Round 0 heats of ten engines through Runway's API, plus Midjourney by hand. Out of scope: statistical inference (verdicts describe this bench only); outside raters; a second engine from any family.

**Validation window.** About five working days over two weeks; £80 working, plus a £20 reserve on my go. Stop line: no batch is sent whose estimate plus the running total passes £80.

**Benchmarks** (threshold set on 12 Nov 2026):

| Benchmark | Threshold |
|---|---|
| Latency | n/a, because the question was keep rate and cost, not speed. |
| Cost per usable result | n/a, because no £-per-keeper target was set; it was to be measured. Forecast: £69–118 uncut, against £80, with the order of cuts fixed in advance. |
| Feasibility | *Use*: a keeper on at least 6 of 9 shot types. Heats: out with no keeps and *drawing holds* ≤ 2 of 5 on both shots. |
| Friction for the person using it | n/a, because this benchmarks engines, not a product with users. |
| Novelty | Prior-art scan (12 Nov, private record): I found no benchmark that asks whether a commercial video engine keeps an ink drawing. |

**Kill rule** (set on 12 Nov 2026): "an engine with no keeper on S1–S4 doesn't run S5–S9." (S1–S9 are the shot types.)

**Decision asked for.** Go: freeze the criteria, approve Round 0 at £9.85 (any batch over £5 needs my word), and set the money. Mine to decide, after an AI reviewer agent read the criteria twice.

**Sources.** https://studionephele.com/work/ink-under-motion/; doi:10.5281/zenodo.24686817 (criteria with every amendment, spend log; published 30 Nov 2026). No public repository.
